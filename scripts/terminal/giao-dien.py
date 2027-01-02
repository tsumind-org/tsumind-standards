#!/usr/bin/env python3
"""giao-dien.py - dấu nhắc kiểu Kali chung cho mọi máy chạy agent (ADR-0068 mục 2 điểm 4).

  giao-dien.py --kiem       CHỈ ĐỌC: in THIẾU từng phần, thoát 1 nếu còn thiếu
  giao-dien.py --ghi        đặt dòng nạp starship vào ~/.bashrc. Không tự cài starship
  giao-dien.py --hoan-mau   trả màu, phông, cỡ chữ của Windows Terminal về như trước khi bản cũ của lệnh này đổi

Chỉ đổi ký tự của dấu nhắc. Không đặt màu, phông, cỡ chữ hay thiết lập nào khác của cửa sổ terminal.
"""
import json
import os
import shutil
import sys
import time
from pathlib import Path

# Giá trị bản cũ (v13.200.0 - v14.1.0) từng ghi vào Windows Terminal; chỉ dùng để nhận ra và hoàn lại.
DA_GHI = {"colorScheme": "One Half Dark", "font": {"face": "JetBrainsMono NF", "size": 11}}
NAP = 'if [[ $- == *i* && ${TERM:-dumb} != dumb ]] && command -v starship >/dev/null; then eval "$(starship init bash)"; fi'
NHA = Path(os.environ.get("TSU_NHA") or Path.home())
O_C = Path(os.environ.get("TSU_O_C") or "/mnt/c")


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


def doc_wt(tep):
    """(dữ liệu, lỗi). Tệp có chú thích // thì không tự sửa: ghi lại sẽ mất chú thích."""
    try:
        d = json.loads(tep.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return None, "không đọc được (JSON có chú thích hoặc hỏng), sửa tay profiles.defaults"
    if not isinstance(d, dict) or not isinstance(d.get("profiles"), dict) or not isinstance(d["profiles"].get("defaults", {}), dict):
        return None, "profiles không đúng khuôn, sửa tay"
    return d, None


def ban_truoc(tep):
    """profiles.defaults ở bản sao lưu cũ nhất do lệnh này tạo; None khi lệnh chưa từng ghi trên máy này."""
    for sao in sorted(tep.resolve().parent.glob("settings.json.bak-" + "[0-9]" * 8 + "-" + "[0-9]" * 6)):
        d, loi = doc_wt(sao)
        return None if loi else d["profiles"].get("defaults", {})
    return None


def hoan(goc, cu):
    """Trả lại từng khoá còn đúng giá trị lệnh cũ đã ghi; khoá người dùng đã đổi sau đó thì để nguyên."""
    doi = []

    def mot(dich, nguon, khoa, da_ghi, ten):
        if dich.get(khoa) != da_ghi or nguon.get(khoa) == da_ghi:
            return
        if khoa in nguon:
            dich[khoa] = nguon[khoa]
        else:
            del dich[khoa]
        doi.append(ten)

    mot(goc, cu, "colorScheme", DA_GHI["colorScheme"], "màu")
    if isinstance(goc.get("font"), dict):
        phong_cu = cu["font"] if isinstance(cu.get("font"), dict) else {}
        mot(goc["font"], phong_cu, "face", DA_GHI["font"]["face"], "phông")
        mot(goc["font"], phong_cu, "size", DA_GHI["font"]["size"], "cỡ chữ")
        if not goc["font"] and "font" not in cu:
            del goc["font"]
    return doi


def ghi_wt(tep, d):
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


def hoan_mau():
    hong = 0
    for tep in cau_hinh_wt():
        cu = ban_truoc(tep)
        if cu is None:
            print(f"Không có bản sao lưu đọc được do lệnh này tạo, để nguyên: {tep}")
            continue
        d, loi = doc_wt(tep)
        doi = [] if loi else hoan(d["profiles"].get("defaults", {}), cu)
        if doi:
            try:
                ghi_wt(tep, d)
                print("ĐÃ HOÀN LẠI " + ", ".join(doi))
            except OSError as e:
                loi = f"không ghi được {tep} ({e.strerror})"
        elif not loi:
            print(f"Không còn gì phải hoàn lại: {tep}")
        if loi:
            print(f"LỖI  Windows Terminal: {loi}")
            hong = 1
    return hong


def main(doi):
    if doi not in (["--kiem"], ["--ghi"], ["--hoan-mau"]):
        print(__doc__)
        return 0 if doi in (["-h"], ["--help"]) else 2
    if doi == ["--hoan-mau"]:
        return hoan_mau()
    thieu = []
    if not shutil.which("starship"):
        thieu.append("starship: cài theo scripts/terminal/README.md mục 1.1")
    if not dong_nap():
        if doi == ["--ghi"]:
            with open(NHA / ".bashrc", "a", encoding="utf-8") as f:
                f.write("\n# Dấu nhắc chung của hệ TsuMIND (ADR-0068)\n" + NAP + "\n")
            print("ĐÃ GHI dòng nạp starship vào ~/.bashrc")
        else:
            thieu.append("dòng nạp starship trong ~/.bashrc: chạy giao-dien.py --ghi")
    for t in thieu:
        print("THIẾU  " + t)
    return 1 if thieu else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
