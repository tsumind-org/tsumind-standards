#!/usr/bin/env python3
r"""check-bo-cai.py - bộ cài Windows đúng chuẩn phẳng, tối đa 3 lần bấm (PACKAGING.md mục 3.3, ADR-0074, HD-0339).

Inno (*.iss có [Setup]): đủ ảnh thuật sĩ, biểu tượng, tên và biểu tượng mục gỡ cài; WizardStyle modern; bỏ màn chào, thư mục, nhóm Start, xác nhận;
không có màn giấy phép; màn cuối có ô mở phần mềm, chọn sẵn.
Tauri (tauri*.json khai bundle.windows.nsis hoặc targets có nsis): đủ ảnh, chỉ tiếng Việt.
NSIS tự viết (*.nsi dùng MUI): đủ ảnh, không màn chào, không màn thư mục.
Hook NSIS (*.nsh): MAINBINARYNAME chỉ dùng trong thân !macro NSIS_HOOK_*.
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

BO = re.compile(r"(^|/)(\.standards|node_modules|target|build|third[_-]party|vendor)/|^templates/bo-cai/")
MIEN = re.compile(r"BOCAI-MAY\s*:\s*([\w.]+)\s*-\s*(\S.{4,})")
TAURI = re.compile(r"(^|/)tauri[\w.-]*\.conf\.json$|(^|/)tauri\.conf\.json$")
CUA_HE = {"tsumind-org", "tsugamelabs", "tsutmylink", "tsumind-dev"}  # như check-ba-cum.py
PHAI_CO = ("SetupIconFile", "WizardImageFile", "WizardSmallImageFile", "UninstallDisplayName", "UninstallDisplayIcon")
# Màn phải tắt -> giá trị mặc định của Inno khi không khai
PHAI_TAT = {"DisableWelcomePage": "yes", "DisableDirPage": "auto", "DisableProgramGroupPage": "auto", "DisableReadyPage": "no"}


def doc(p: Path) -> str:
    raw = p.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", errors="replace")
    return raw.decode("utf-8-sig", errors="replace")


def inno(s: str) -> list[tuple[str, str]]:
    muc, khoa, run = "", {}, []
    for d in s.splitlines():
        d = d.strip()
        if not d or d.startswith((";", "//", "#")):
            continue
        m = re.fullmatch(r"\[(\w+)\]", d)
        if m:
            muc = m.group(1).lower()
        elif muc == "setup" and "=" in d:
            k, v = d.split("=", 1)
            khoa[k.strip().lower()] = v.strip()
        elif muc == "run":
            run.append(d)
    if "[setup]" not in s.lower():
        return []  # tệp được #include, không phải bộ cài
    ra = [(k, "chưa khai" if k.lower() not in khoa else "để trống") for k in PHAI_CO if not khoa.get(k.lower())]
    if not khoa.get("wizardstyle", "").lower().startswith("modern"):
        ra.append(("WizardStyle", "phải là modern"))
    for k, mac_dinh in PHAI_TAT.items():
        if khoa.get(k.lower(), mac_dinh).lower() not in ("yes", "true", "1"):
            ra.append((k, "phải là yes để không hiện thêm màn"))
    if khoa.get("licensefile"):
        ra.append(("LicenseFile", "màn giấy phép tốn 2 lần bấm; chuyển thành câu đồng ý kèm liên kết ở màn đầu"))
    mo = []
    for d in run:
        m = re.search(r"(?i)\bFlags\s*:\s*([^;]*)", d)
        co = m.group(1).lower().split() if m else []
        if "postinstall" in co:
            mo.append("unchecked" not in co)
    if not any(mo):
        ra.append(("Run", "màn cuối thiếu ô mở phần mềm, hoặc ô đó không chọn sẵn"))
    return ra


def nsi(s: str) -> list[tuple[str, str]]:
    ma = "\n".join(d for d in s.splitlines() if not d.lstrip().startswith((";", "#")))
    if not re.search(r"(?i)!insertmacro\s+MUI_PAGE_INSTFILES\b", ma):
        return []
    ra = []
    for k in ("MUI_ICON", "MUI_HEADERIMAGE_BITMAP", "MUI_WELCOMEFINISHPAGE_BITMAP", "MUI_FINISHPAGE_RUN"):
        if not re.search(rf"(?i)!define\s+(?:/\w+\s+)*{k}\b", ma):
            ra.append((k, "chưa khai"))
    for k in ("MUI_PAGE_WELCOME", "MUI_PAGE_DIRECTORY", "MUI_PAGE_LICENSE"):
        if re.search(rf"(?i)!insertmacro\s+{k}\b", ma):
            ra.append((k, "bỏ màn này để không quá 3 lần bấm"))
    return ra


def nsh(s: str) -> list[tuple[str, str]]:
    trong = ""
    for i, d in enumerate(s.splitlines(), 1):
        d = d.strip()
        if d.startswith((";", "#")):
            continue
        m = re.match(r"(?i)!macro\s+(\S+)", d)
        if m:
            trong = m.group(1)
        elif re.match(r"(?i)!macroend\b", d):
            trong = ""
        elif "MAINBINARYNAME" in d and not trong:
            return [("MAINBINARYNAME", f"dòng {i} dùng ngoài thân macro, lúc đó Tauri chưa định nghĩa biến này")]
    return []


def tauri(s: str) -> list[tuple[str, str]]:
    d = json.loads(s)
    b = d.get("bundle") if isinstance(d, dict) else None
    b = b if isinstance(b, dict) else {}
    w = b.get("windows")
    n = w.get("nsis") if isinstance(w, dict) else None
    dich = b.get("targets")
    if not isinstance(n, dict):
        if "nsis" not in (dich if isinstance(dich, list) else [dich]) and dich != "all":
            return []
        n = {}
    ra = [(k, "chưa khai") for k in ("installerIcon", "headerImage", "sidebarImage") if not n.get(k)]
    if n.get("languages") != ["Vietnamese"]:
        ra.append(("languages", 'phải là ["Vietnamese"]'))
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
    vp, mien_ds, so = 0, [], 0
    for tho in filter(None, r.stdout.split(b"\0")):
        ten = tho.decode("utf-8", errors="replace")
        duoi = ten.lower().rsplit(".", 1)[-1]
        la_tauri = bool(TAURI.search(ten))
        if BO.search(ten) or not (duoi in ("iss", "nsi", "nsh") or la_tauri):
            continue
        p = goc / os.fsdecode(tho)
        if p.is_symlink() or not p.is_file():
            continue
        so += 1
        s = doc(p)
        try:
            loi = tauri(s) if la_tauri else {"iss": inno, "nsi": nsi, "nsh": nsh}[duoi](s)
        except ValueError:
            print(f"lỗi: {ten!r} không phải JSON hợp lệ")
            return 2
        mien = {} if la_tauri else {m.group(1).lower(): m.group(2).strip() for m in map(MIEN.search, s.splitlines()) if m}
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
