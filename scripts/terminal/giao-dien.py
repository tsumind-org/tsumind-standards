#!/usr/bin/env python3
"""giao-dien.py - giao diện terminal chung cho mọi máy chạy agent (ADR-0068 mục 2 điểm 4).

  giao-dien.py --kiem   CHỈ ĐỌC: in THIẾU từng phần, thoát 1 nếu còn thiếu
  giao-dien.py --ghi    đặt dòng nạp starship vào ~/.bashrc và màu, phông, cỡ chữ vào Windows Terminal
                        (sao lưu settings.json trước khi ghi). Không tự cài starship hay phông.

Máy Linux không phải WSL: chỉ kiểm starship và dòng nạp; màu, phông đặt trong terminal đang dùng.
"""
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path

MUON = {"colorScheme": "One Half Dark", "font": {"face": "JetBrainsMono NF", "size": 11}}
NAP = 'if [[ $- == *i* && ${TERM:-dumb} != dumb ]] && command -v starship >/dev/null; then eval "$(starship init bash)"; fi'
TEP_PHONG = "JetBrainsMonoNerdFont-Regular.ttf"
NHA = Path(os.environ.get("TSU_NHA") or Path.home())
O_C = Path(os.environ.get("TSU_O_C") or "/mnt/c")


def la_wsl():
    return "TSU_O_C" in os.environ or bool(os.environ.get("WSL_DISTRO_NAME")) or "microsoft" in os.uname().release.lower()


def dong_nap():
    """Tệp đang nạp starship; bỏ qua dòng chú thích."""
    for t in (".bashrc", ".config/dev/interactive.sh"):
        try:
            nd = (NHA / t).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if any("starship init bash" in d and not d.lstrip().startswith("#") for d in nd.splitlines()):
            return t
    return None


def cau_hinh_wt():
    return sorted((O_C / "Users").glob("*/AppData/Local/Packages/Microsoft.WindowsTerminal*/LocalState/settings.json"))


def co_phong():
    ten = [O_C / "Windows/Fonts" / TEP_PHONG, *(O_C / "Users").glob("*/AppData/Local/Microsoft/Windows/Fonts/" + TEP_PHONG)]
    return any(p.is_file() for p in ten)


def doc_wt(tep):
    """(dữ liệu, lỗi). Tệp có chú thích // thì không tự sửa: ghi lại sẽ mất chú thích."""
    try:
        d = json.loads(tep.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return None, "không đọc được (JSON có chú thích hoặc hỏng), sửa tay profiles.defaults"
    if not isinstance(d, dict) or not isinstance(d.get("profiles"), dict) or not isinstance(d["profiles"].get("defaults", {}), dict):
        return None, "profiles không đúng khuôn, sửa tay"
    return d, None


def lech_wt(d):
    """Khoá còn sai, xét cả hồ sơ Linux riêng vì nó thắng defaults."""
    goc = d["profiles"].get("defaults", {})
    hs = [goc] + [p for p in (d["profiles"].get("list") or []) if isinstance(p, dict) and not p.get("hidden")
                  and re.search("wsl|canonical", f"{p.get('source', '')} {p.get('commandline', '')}".lower())]
    sai = []
    for i, p in enumerate(hs):
        phong = p.get("font") if isinstance(p.get("font"), dict) else {}
        for k, co, muon in (("colorScheme", p.get("colorScheme"), MUON["colorScheme"]), ("font.face", phong.get("face"), MUON["font"]["face"]),
                            ("font.size", phong.get("size"), MUON["font"]["size"])):
            if co != muon and (i == 0 or co is not None):
                sai.append(k if i == 0 else f"{p.get('name', '?')}: {k}")
    return sai


def ghi_wt(tep, d):
    goc = d["profiles"].setdefault("defaults", {})
    goc["colorScheme"] = MUON["colorScheme"]
    goc["font"] = {**(goc["font"] if isinstance(goc.get("font"), dict) else {}), **MUON["font"]}
    tep = tep.resolve()  # là liên kết thì ghi vào tệp thật, không thay mất liên kết
    try:
        nd = (json.dumps(d, ensure_ascii=False, indent=4) + "\n").encode("utf-8")
    except UnicodeEncodeError:  # có nửa cặp ký tự thay thế
        nd = (json.dumps(d, indent=4) + "\n").encode("ascii")
    sao = tep.with_name(f"{tep.name}.bak-{time.strftime('%Y%m%d-%H%M%S')}")
    shutil.copyfile(tep, sao)
    tam = tep.with_name(tep.name + ".tsu-tam")
    try:
        tam.write_bytes(nd)
        os.replace(tam, tep)
    except OSError:
        tam.unlink(missing_ok=True)
        raise
    print(f"ĐÃ GHI {tep} (sao lưu {sao.name})")


def main(doi):
    if doi not in (["--kiem"], ["--ghi"]):
        print(__doc__)
        return 0 if doi in (["-h"], ["--help"]) else 2
    sys.stdout.reconfigure(errors="backslashreplace")  # tên hồ sơ có thể chứa ký tự không in được
    ghi = doi == ["--ghi"]
    thieu = []
    if not shutil.which("starship"):
        thieu.append("starship: cài theo scripts/terminal/README.md mục 1.1")
    if not dong_nap():
        if ghi:
            with open(NHA / ".bashrc", "a", encoding="utf-8") as f:
                f.write("\n# Dấu nhắc chung của hệ TsuMIND (ADR-0068)\n" + NAP + "\n")
            print("ĐÃ GHI dòng nạp starship vào ~/.bashrc")
        else:
            thieu.append("dòng nạp starship trong ~/.bashrc: chạy giao-dien.py --ghi")
    if la_wsl():
        if not co_phong():
            thieu.append("phông JetBrainsMono Nerd Font phía Windows: cài theo scripts/terminal/README.md mục 1.1")
        ds = cau_hinh_wt()
        if not ds:
            thieu.append("Windows Terminal: không thấy settings.json (chưa cài hoặc chưa mở lần nào)")
        for tep in ds:
            d, loi = doc_wt(tep)
            if loi:
                thieu.append(f"Windows Terminal: {loi}")
                continue
            if ghi and lech_wt({"profiles": {"defaults": d["profiles"].get("defaults", {})}}):
                try:
                    ghi_wt(tep, d)
                except OSError as e:
                    thieu.append(f"Windows Terminal: không ghi được {tep} ({e.strerror})")
                    continue
            sai = lech_wt(d)
            if sai:
                thieu.append("Windows Terminal chưa đúng " + ", ".join(sai) + ("" if ghi else ": chạy giao-dien.py --ghi"))
    for t in thieu:
        print("THIẾU  " + t)
    return 1 if thieu else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
