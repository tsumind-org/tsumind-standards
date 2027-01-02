#!/usr/bin/env python3
r"""check-bo-cai.py - bộ cài Windows đúng chuẩn phẳng, tối đa 3 lần bấm (PACKAGING.md mục 3.3, ADR-0074, HD-0339).

Inno (*.iss có mục [Setup], kể cả phần kéo vào bằng #include "..." trong repo): đủ ảnh thuật sĩ, biểu tượng, tên và biểu tượng mục gỡ cài;
WizardStyle modern; không màn nào ngoài màn lối tắt, tiến độ, màn cuối; nút ở màn lối tắt ghi "Cài đặt"; màn cuối có ô mở phần mềm, chọn sẵn.
Tauri (tauri.conf.json gộp với tauri.windows.conf.json và từng tauri.*.conf.json cùng thư mục): đủ ảnh, chỉ tiếng Việt, hook bỏ màn thư mục.
NSIS tự viết (*.nsi dùng MUI): đủ ảnh, chỉ có màn tiến độ và màn cuối.
Hook NSIS (*.nsh): MAINBINARYNAME chỉ dùng trong thân !macro.
Chưa đọc Tauri.toml, tauri.conf.json5, #include có biến, mã Pascal tạo màn riêng.
Repo ngoài hệ TsuMIND (khách hàng, UBND) được bỏ qua. Chỉ đọc mã: không đếm được số lần bấm thật, không thay bước cài thử trên Windows.

Miễn trừ: dòng chú thích `BOCAI-MAY: <mã> - <lý do>` trong chính tệp đó; <mã> là tên khoá in trong dòng VI PHẠM. Tệp JSON không có chú thích nên không miễn được.

Dùng: python3 -I check-bo-cai.py [--root THƯ_MỤC] [--han YYYYMMDD]
Mã thoát: 0 đạt hoặc không có bộ cài; 1 vi phạm; 2 lỗi dùng; 3 có vi phạm nhưng chưa tới hạn.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

BO = re.compile(r"(^|/)(\.standards|node_modules|third[_-]party|vendor)/|^templates/bo-cai/")
MIEN = re.compile(r"(?m)^[ \t]*(?:;|#|//).*?BOCAI-MAY\s*:\s*([\w.]+)\s*-\s*(\S.{4,})")
TAURI = re.compile(r"(^|/)tauri\.([\w-]+\.)?conf\.json$")
TAURI_KHAC = re.compile(r"(^|/)tauri\.(linux|macos|android|ios)\.conf\.json$")
INCLUDE = re.compile(r'(?i)^\s*#include\s+"([^"{}]+)"\s*$')
MUC_INNO = {"setup", "languages", "messages", "custommessages", "langoptions", "types", "components", "tasks", "dirs", "files", "icons", "ini",
            "registry", "run", "uninstallrun", "installdelete", "uninstalldelete", "issigkeys", "code"}
CUA_HE = {"tsumind-org", "tsugamelabs", "tsutmylink", "tsumind-dev"}  # như check-ba-cum.py
PHAI_CO = ("SetupIconFile", "WizardImageFile", "WizardSmallImageFile", "UninstallDisplayName", "UninstallDisplayIcon")
# Màn phải tắt -> giá trị mặc định của Inno khi không khai
PHAI_TAT = {"DisableWelcomePage": "yes", "DisableDirPage": "auto", "DisableProgramGroupPage": "auto", "DisableReadyPage": "no"}
# Khoá làm hiện thêm màn khi có giá trị
THEM_MAN = {"LicenseFile": "giấy phép", "InfoBeforeFile": "thông tin trước khi cài", "InfoAfterFile": "thông tin sau khi cài", "Password": "mật khẩu"}


def doc(p: Path) -> str:
    raw = p.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", errors="replace")
    return raw.decode("utf-8-sig", errors="replace")


def trong_repo(p: Path, goc: Path) -> bool:
    try:
        return p.is_file() and p.resolve().is_relative_to(goc.resolve())
    except OSError:
        return False


def ghep(p: Path, goc: Path, sau: int = 0, dem: list | None = None) -> str:
    """Nội dung tệp Inno, thay #include "tệp" bằng chính tệp đó khi nó nằm trong repo; sâu tối đa 4 lớp, 200 lượt đọc, 2 triệu ký tự."""
    dem = [0] if dem is None else dem
    ra, dai = [], 0
    for d in doc(p).splitlines():
        m = INCLUDE.match(d) if sau < 4 else None
        q = p.parent / m.group(1).replace("\\", "/") if m else None
        if q and dem[0] < 200 and trong_repo(q, goc):
            dem[0] += 1
            d = ghep(q, goc, sau + 1, dem)
        dai += len(d)
        if dai > 2_000_000:
            break
        ra.append(d)
    return "\n".join(ra)


def inno(s: str) -> list[tuple[str, str]]:
    muc, khoa, run = "", {}, []  # khoa giữ MỌI giá trị: nhánh #ifdef/#else nào cũng phải đúng
    co, nut = set(), False
    for d in s.splitlines():
        d = d.strip()
        if not d or d.startswith((";", "//", "#")):
            continue
        m = re.fullmatch(r"\[(\w+)\]", d)
        if m and m.group(1).lower() in MUC_INNO:
            muc = m.group(1).lower()
            co |= {muc} & {"setup"}
            continue
        if muc in ("tasks", "components"):
            co.add(muc)
        if muc == "setup" and "=" in d:
            k, v = d.split("=", 1)
            khoa.setdefault(k.strip().lower(), []).append(v.strip())
        elif muc == "run":
            run.append(d)
        elif muc == "code" and ("msgbuttoninstall" in d.lower() or re.search(r"(?i)NextButton\.Caption\s*:=\s*'[^']*Cài đặt", d)):
            nut = True
    if "setup" not in co:
        return []  # tệp được #include, không phải bộ cài

    def gia_tri(k: str) -> list[str]:
        return khoa.get(k.lower(), [])

    def bat(k: str, mac_dinh: str) -> list[bool]:
        return [v.lower() in ("yes", "true", "1") for v in gia_tri(k) or [mac_dinh]]

    ra = [(k, "để trống" if gia_tri(k) else "chưa khai") for k in PHAI_CO if not gia_tri(k) or not all(gia_tri(k))]
    if not all("modern" in v.lower().split() for v in gia_tri("WizardStyle") or [""]):
        ra.append(("WizardStyle", "phải là modern"))
    # Không có màn lối tắt thì màn xác nhận là nơi duy nhất có nút Cài đặt: phải giữ
    tat = {k: v for k, v in PHAI_TAT.items() if k != "DisableReadyPage" or "tasks" in co}
    ra += [(k, "phải là yes để không hiện thêm màn") for k, mac_dinh in tat.items() if not all(bat(k, mac_dinh))]
    ra += [(k, f"thêm màn {ten}; điều khoản thì viết thành câu đồng ý kèm địa chỉ ở màn đầu") for k, ten in THEM_MAN.items() if any(gia_tri(k))]
    if any(bat("UserInfoPage", "no")):
        ra.append(("UserInfoPage", "thêm màn hỏi tên người dùng"))
    if any(bat("DisableFinishedPage", "no")):
        ra.append(("DisableFinishedPage", "mất màn cuối có ô mở phần mềm"))
    if "components" in co:
        ra.append(("Components", "thêm màn chọn thành phần"))
    if "tasks" not in co:
        if any(bat("DisableReadyPage", "no")):
            ra.append(("Tasks", "không còn màn nào có nút Cài đặt khi đã bỏ màn xác nhận"))
    elif not nut and all(bat("DisableReadyPage", "no")):
        ra.append(("ButtonInstall", 'nút ở màn lối tắt vẫn ghi "Tiếp theo"; thêm CurPageChanged như khuôn san-pham.iss'))
    mo = []
    for d in run:
        m = re.search(r"(?i)\bFlags\s*:\s*([^;]*)", d)
        flag = m.group(1).lower().split() if m else []
        if "postinstall" in flag:
            mo.append("unchecked" not in flag)
    if not any(mo):
        ra.append(("Run", "màn cuối thiếu ô mở phần mềm, hoặc ô đó không chọn sẵn"))
    return ra


def ma_nsis(s: str) -> str:
    """Bỏ chú thích khối và dòng chú thích; giữ nguyên số dòng."""
    ra, khoi = [], False
    for d in s.splitlines():
        if not khoi and d.lstrip().startswith("/*"):
            khoi, d = True, d.lstrip()[2:]
        if khoi:
            _, het, d = d.partition("*/")
            khoi = not het
        ra.append("" if d.lstrip().startswith((";", "#")) else d)
    return "\n".join(ra)


def than_hook_cai(ma: str) -> str:
    """Phần thân các macro NSIS_HOOK_PREINSTALL, NSIS_HOOK_POSTINSTALL."""
    ra, trong = [], False
    for d in ma.splitlines():
        if re.match(r"(?i)[ \t]*!macro[ \t]+NSIS_HOOK_(PRE|POST)INSTALL\b", d):
            trong = True
        elif re.match(r"(?i)[ \t]*!macroend\b", d):
            trong = False
        elif trong:
            ra.append(d)
    return "\n".join(ra)


def nsi(s: str) -> list[tuple[str, str]]:
    ma = ma_nsis(s)

    def khai(k: str) -> bool:
        return bool(re.search(rf"(?im)^[ \t]*!define[ \t]+(?:/\w+[ \t]+)*{k}\b", ma))

    def man(k: str) -> bool:
        return bool(re.search(rf"(?im)^[ \t]*!insertmacro[ \t]+{k}\b", ma))

    if not man("MUI_PAGE_INSTFILES"):
        return []
    ra = [(k, "chưa khai") for k in ("MUI_ICON", "MUI_HEADERIMAGE", "MUI_HEADERIMAGE_BITMAP", "MUI_WELCOMEFINISHPAGE_BITMAP", "MUI_FINISHPAGE_RUN")
          if not khai(k)]
    if khai("MUI_FINISHPAGE_RUN_NOTCHECKED"):
        ra.append(("MUI_FINISHPAGE_RUN_NOTCHECKED", "ô mở phần mềm phải chọn sẵn"))
    if not man("MUI_PAGE_FINISH"):
        ra.append(("MUI_PAGE_FINISH", "thiếu màn cuối có ô mở phần mềm"))
    ra += [(k, "bỏ màn này để không quá 3 lần bấm")
           for k in ("MUI_PAGE_WELCOME", "MUI_PAGE_DIRECTORY", "MUI_PAGE_LICENSE", "MUI_PAGE_COMPONENTS", "MUI_PAGE_STARTMENU",
                     "MULTIUSER_PAGE_INSTALLMODE") if man(k)]
    if re.search(r"(?im)^[ \t]*Page[ \t]+custom\b", ma):
        ra.append(("PageCustom", "màn tự tạo thêm một lần bấm"))
    return ra


def nsh(s: str) -> list[tuple[str, str]]:
    trong = False
    for i, d in enumerate(ma_nsis(s).splitlines(), 1):
        d = d.strip()
        if re.match(r"(?i)!macro\s", d):
            trong = True
        elif re.match(r"(?i)!macroend\b", d):
            trong = False
        elif "MAINBINARYNAME" in d and not trong and not re.match(r"(?i)!if(n?def)\b", d):
            return [("MAINBINARYNAME", f"dòng {i} dùng ngoài thân macro, lúc đó Tauri chưa định nghĩa biến này")]
    return []


def gop(a: dict, b: dict) -> dict:
    """Gộp cấu hình như Tauri (JSON Merge Patch, RFC 7396)."""
    ra = dict(a)
    for k, v in b.items():
        if v is None:
            ra.pop(k, None)
        elif isinstance(v, dict):
            ra[k] = gop(ra[k] if isinstance(ra.get(k), dict) else {}, v)
        else:
            ra[k] = v
    return ra


def tauri(d: dict, thu_muc: Path, goc: Path) -> list[tuple[str, str]]:
    def con(x: dict, k: str) -> dict:
        v = x.get(k)
        return v if isinstance(v, dict) else {}

    b = con(d, "bundle")
    n = con(con(b, "windows"), "nsis")
    dich = b.get("targets", "all" if b.get("active") is True else None)
    dich = dich if isinstance(dich, list) else [dich]
    if b.get("active") is False or not ("nsis" in dich or "all" in dich or (n and dich == [None])):
        return []
    ra = [(k, "chưa khai") for k in ("installerIcon", "headerImage", "sidebarImage") if not n.get(k)]
    if n.get("languages") != ["Vietnamese"]:
        ra.append(("languages", 'phải là ["Vietnamese"]'))
    if b.get("licenseFile"):
        ra.append(("licenseFile", "thêm màn giấy phép; viết thành câu đồng ý kèm địa chỉ ở màn đầu"))
    if n.get("installMode") == "both":
        ra.append(("installMode", "both thêm màn hỏi cài cho ai"))
    h = n.get("installerHooks")
    hook = thu_muc / h.replace("\\", "/") if isinstance(h, str) and h else None
    ma = ma_nsis(doc(hook)) if hook and trong_repo(hook, goc) else ""
    if n.get("startMenuFolder") and not re.search(r"(?im)^[ \t]*!macroundef[ \t]+MUI_PAGE_DIRECTORY\b", ma):
        ra.append(("installerHooks", "có startMenuFolder mà hook chưa bỏ màn thư mục nên phải bấm 4 lần; chép đoạn đầu khuôn tauri-hooks.nsh"))
    if not re.search(r"(?im)^[ \t]*SetAutoClose[ \t]+true\b", than_hook_cai(ma)):
        ra.append(("SetAutoClose", "chép xong phải bấm thêm một lần; thêm vào NSIS_HOOK_POSTINSTALL như khuôn tauri-hooks.nsh"))
    return ra


def owner(goc: Path) -> str:
    """Owner trên GitHub của repo, chữ thường; rỗng khi không biết (khi đó vẫn kiểm)."""
    if os.environ.get("GITHUB_REPOSITORY"):
        return os.environ["GITHUB_REPOSITORY"].split("/")[0].lower()
    r = subprocess.run(["git", "-C", str(goc), "remote", "get-url", "origin"], capture_output=True, text=True)
    m = re.search(r"github\.com[:/]+([^/]+)/", r.stdout)
    return m.group(1).lower() if m else ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--han", help="YYYYMMDD: trước ngày này vi phạm chỉ thoát 3")
    a = ap.parse_args()
    goc = Path(a.root)
    try:
        han = datetime.strptime(a.han, "%Y%m%d").date() if a.han else None
    except ValueError as e:
        print(f"lỗi: {e}")
        return 2
    r = subprocess.run(["git", "-C", str(goc), "ls-files", "-z"], capture_output=True)
    if r.returncode:
        print(f"lỗi git: {r.stderr.decode(errors='replace').strip()[:200]}")
        return 2
    chu = owner(goc)
    if chu and chu not in CUA_HE:
        print(f"Bỏ qua: repo của {chu}, không phải sản phẩm TsuMIND")
        return 0
    viec, cau_hinh = [], {}
    for tho in filter(None, r.stdout.split(b"\0")):
        ten = tho.decode("utf-8", errors="replace")
        p = goc / os.fsdecode(tho)
        if BO.search(ten) or p.is_symlink() or not p.is_file():
            continue
        if TAURI.search(ten) and not TAURI_KHAC.search(ten):
            cau_hinh.setdefault(p.parent, []).append((ten, p))
        elif ten.lower().endswith((".iss", ".nsi", ".nsh")):
            viec.append((ten, p))
    vp, mien_ds, so = 0, [], 0
    ket: list[tuple[str, list[tuple[str, str]], dict]] = []
    for ten, p in viec:
        duoi = p.suffix.lower()
        s = ghep(p, goc) if duoi == ".iss" else doc(p)
        mien = {m.group(1).lower(): m.group(2).strip() for m in MIEN.finditer(s)}
        ket.append((ten, {".iss": inno, ".nsi": nsi, ".nsh": nsh}[duoi](s), mien))
    thu_tu = {"tauri.conf.json": 0, "tauri.windows.conf.json": 1}
    for thu_muc, tep in cau_hinh.items():
        tep.sort(key=lambda x: (thu_tu.get(x[1].name, 2), x[1].name))
        if tep[0][1].name != "tauri.conf.json":
            continue  # tệp phụ không có tệp gốc cạnh nó: không biết bộ cài cuối ra sao
        # Nền = tệp gốc + tệp windows (Tauri tự gộp). Mỗi tệp phụ khác là một lần dựng riêng (--config): kiểm riêng, không để tệp này che tệp kia.
        nen: dict = {}
        da_bao: set = set()
        for i, (ten, p) in enumerate(tep):
            try:
                x = json.loads(doc(p))
                d = gop(nen, x) if isinstance(x, dict) else None
            except (ValueError, RecursionError):
                d = None
            if d is None:
                ket.append((ten, [("JSON", "không đọc được đối tượng JSON")], {}))
                continue
            if p.name in thu_tu:
                nen = d
                if i + 1 < len(tep) and tep[i + 1][1].name in thu_tu:
                    continue  # còn tệp windows, chờ gộp đủ nền
            loi = [x for x in tauri(d, thu_muc, goc) if x not in da_bao]
            da_bao.update(loi)
            ket.append((ten, loi, {}))
    for ten, loi, mien in ket:
        so += 1
        for k, vi_sao in loi:
            if k.lower() in mien:
                mien_ds.append(f"{ten} {k} ({mien[k.lower()][:80]})")
                continue
            vp += 1
            print(f"VI PHẠM {ten!r}: {k}: {vi_sao}")
    if mien_ds:
        print(f"LƯU Ý {len(mien_ds)} mục được miễn: " + "; ".join(mien_ds))
    if not vp:
        print(f"Đạt: {so} tệp bộ cài" if so else "Không có bộ cài Windows")
        return 0
    return 3 if han and date.today() < han else 1


if __name__ == "__main__":
    sys.exit(main())
