#!/usr/bin/env python3
"""giao-dien.py - dấu nhắc kiểu Kali chung cho mọi máy chạy agent (ADR-0068 mục 2 điểm 4).

  giao-dien.py --kiem       CHỈ ĐỌC: mở thử một cửa sổ mới, chưa hiện dấu nhắc chung thì in THIẾU, thoát 1
  giao-dien.py --ghi        đặt dòng nạp starship vào ~/.bashrc, chép starship.toml khi chưa có. Không tự cài starship
  giao-dien.py --hoan-mau   trả màu, phông, cỡ chữ của Windows Terminal về như trước khi bản cũ của lệnh này đổi

--kiem chạy bash đăng nhập với PATH mặc định của hệ thống, không dùng PATH của shell đang gọi: shell đang gọi có
thể đã thừa kế ~/.local/bin nên thấy starship trong khi cửa sổ mới không thấy.

Chỉ đổi ký tự của dấu nhắc. Không đặt màu, phông, cỡ chữ hay thiết lập nào khác của cửa sổ terminal.
"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

# Giá trị bản cũ (v13.200.0 - v14.1.0) từng ghi vào Windows Terminal; chỉ dùng để nhận ra và hoàn lại.
DA_GHI = {"colorScheme": "One Half Dark", "font": {"face": "JetBrainsMono NF", "size": 11}}
# ~/.profile của Ubuntu nạp ~/.bashrc TRƯỚC khi thêm ~/.local/bin vào PATH, nên dòng nạp phải tự thêm.
NAP = ('if [[ $- == *i* && ${TERM:-dumb} != dumb ]]; then [[ ":$PATH:" == *":$HOME/.local/bin:"* ]] || PATH="$HOME/.local/bin:$PATH"; '
       'command -v starship >/dev/null && eval "$(starship init bash)"; fi')
# Dòng của v13.200.0 - v14.2.0: không tự thêm PATH, cửa sổ mới vẫn hiện dấu nhắc cũ. --ghi thay bằng NAP.
NAP_CU = 'if [[ $- == *i* && ${TERM:-dumb} != dumb ]] && command -v starship >/dev/null; then eval "$(starship init bash)"; fi'
PATH_MAY = "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
MAU = Path(__file__).resolve().parent / "starship.toml"
NHA = Path(os.environ.get("TSU_NHA") or Path.home())
KIEU = Path(os.environ.get("TSU_CONFIG_DIR") or NHA / ".config") / "starship.toml"
O_C = Path(os.environ.get("TSU_O_C") or "/mnt/c")


def cua_so_moi_dat():
    """Cửa sổ mới có dấu nhắc starship không: hỏi chính bash đăng nhập, không dò chữ trong tệp."""
    moi = {"HOME": str(NHA), "USER": os.environ.get("USER", "u"), "TERM": "xterm-256color", "LANG": "C.UTF-8", "PATH": PATH_MAY}
    try:
        r = subprocess.run(["/bin/bash", "-lic", "declare -F starship_precmd >/dev/null"], env=moi, cwd=NHA, timeout=30,
                           stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    except (OSError, subprocess.TimeoutExpired):
        return False
    return r.returncode == 0


def kieu_dang(ghi):
    """Phần còn thiếu của tệp kiểu dáng; None khi trùng tệp chuẩn. Có starship mà thiếu tệp này thì ra dấu nhắc khác."""
    if ghi and not KIEU.exists() and not KIEU.is_symlink():
        KIEU.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(MAU, KIEU)
        print(f"ĐÃ GHI {KIEU}")
    try:
        if KIEU.read_bytes() == MAU.read_bytes():
            return None
    except OSError:
        return f"{KIEU}: chạy giao-dien.py --ghi"
    return f"{KIEU} khác tệp chuẩn: chạy cai-may.sh --de (có sao lưu)"


def ghi_nap():
    """Thay dòng nạp cũ bằng dòng mới; chưa có dòng nào thì nối vào cuối. Trả False khi dòng mới đã có sẵn."""
    tep = NHA / ".bashrc"
    nd = tep.read_bytes().decode("utf-8", "surrogateescape") if tep.exists() else ""
    dong = nd.splitlines()
    if NAP in dong:
        return False
    if NAP_CU in dong:
        nd = nd.replace(NAP_CU, NAP)
    else:
        nd += "\n# Dấu nhắc chung của hệ TsuMIND (ADR-0068)\n" + NAP + "\n"
    with open(tep, "r+b" if tep.exists() else "wb") as f:  # ghi tại chỗ: giữ quyền tệp và liên kết
        f.write(nd.encode("utf-8", "surrogateescape"))
        f.truncate()
    return True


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
    dat = cua_so_moi_dat()
    if not dat and not shutil.which("starship", path=f"{NHA}/.local/bin:{PATH_MAY}"):
        thieu.append("starship: cài theo scripts/terminal/README.md mục 1.1")
    if not dat and doi == ["--ghi"]:
        if ghi_nap():
            print("ĐÃ GHI dòng nạp starship vào ~/.bashrc. Cửa sổ đang mở: mở lại hoặc gõ exec bash -l")
        if not thieu and not cua_so_moi_dat():
            thieu.append("cửa sổ mới vẫn chưa hiện dấu nhắc chung: xem ~/.profile (hoặc ~/.bash_profile) có nạp ~/.bashrc không")
    elif not dat:
        thieu.append("dấu nhắc chung ở cửa sổ mới: chạy giao-dien.py --ghi")
    kieu = kieu_dang(doi == ["--ghi"])
    if kieu:
        thieu.append(kieu)
    for t in thieu:
        print("THIẾU  " + t)
    return 1 if thieu else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
