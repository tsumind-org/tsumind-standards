#!/usr/bin/env python3
"""Kiểm thử phần kiểm danh sách của trinh-duyet-may.ps1 (HD-0260, HD-0262). Dữ liệu giả, không chạm trình duyệt.

Cần `pwsh` (CI) hoặc `powershell.exe` (WSL). Máy không có cả hai: chỉ chạy phần kiểm tĩnh và nói rõ; trên CI thì coi là trượt.
"""
import concurrent.futures
import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

O = os.path.dirname(os.path.abspath(__file__))
PS1 = os.path.join(O, "trinh-duyet-may.ps1")
dat = tong = 0


def ca(ten, dk, them=""):
    global dat, tong
    tong += 1
    dat += bool(dk)
    print(("ĐẠT   " if dk else "TRƯỢT ") + ten + ("" if dk else f"\n      {them}"))


tho = open(PS1, "rb").read()
nd = tho.decode("utf-8-sig")
ca("tệp có UTF-8 BOM (PowerShell 5.1 đọc sai dấu nếu thiếu)", tho.startswith(b"\xef\xbb\xbf"))
ca("không chứa email", not re.search(r"[\w.+-]+@[\w-]+\.\w+", nd))
ca("không mở hồ sơ bằng --user-data-dir (SECURITY_BASELINE 12.14)",
   all("-notmatch '--user-data-dir'" in d for d in nd.splitlines() if "--user-data-dir" in d))
goc = os.path.dirname(O)
theo_doi = subprocess.run(["git", "-C", goc, "ls-files"], capture_output=True, text=True).stdout.splitlines()
ca("repo công khai không có danh sách tài khoản hay ảnh đại diện",
   not [t for t in theo_doi if os.path.basename(t) == "danh-sach.json" or "trinh-duyet/anh/" in t])

MAU = {"ho_so": [
    {"ma": "lam-viec", "ten": "Lam viec - Edge", "trinh_duyet": "edge", "thu_muc": "Default", "tai_khoan": "a", "mau": "0F766E", "chu": "LV"},
    {"ma": "thu", "ten": "Thu nghiem", "trinh_duyet": "firefox", "thu_muc": "thu", "tai_khoan": "b", "mau": "B45309", "chu": "TN",
     "bieu_tuong": "E77B"}], "may": {"MAY-GIA": ["lam-viec", "thu"], "MAY-MOT": ["thu"], "MAY-LA": ["thu", "khong-co"]}}


def bien(i, **kw):
    d = copy.deepcopy(MAU)
    for k, v in kw.items():
        if v is None:
            d["ho_so"][i].pop(k, None)
        else:
            d["ho_so"][i][k] = v
    return d


CA = [("danh sách đúng", MAU, "MAY-GIA", 0, "2 ho so"),
      ("chỉ lấy hồ sơ của máy đang chạy", MAU, "MAY-MOT", 0, "1 ho so"),
      ("không có `bieu_tuong` vẫn đạt", bien(1, bieu_tuong=None), "MAY-GIA", 0, "2 ho so"),
      ("máy chưa khai", MAU, "MAY-KHAC", 2, "chua co trong muc"),
      ("máy cần hồ sơ chưa khai", MAU, "MAY-LA", 2, "khong-co"),
      ("`chu` 3 ký tự", bien(0, chu="ABC"), "MAY-GIA", 2, "o: chu"),
      ("`chu` chữ thường", bien(0, chu="lv"), "MAY-GIA", 2, "o: chu"),
      ("thiếu `chu`", bien(0, chu=None), "MAY-GIA", 2, "o: chu"),
      ("`bieu_tuong` không phải hex", bien(1, bieu_tuong="E77G"), "MAY-GIA", 2, "o: bieu_tuong"),
      ("`bieu_tuong` 5 ký tự", bien(1, bieu_tuong="E77B0"), "MAY-GIA", 2, "o: bieu_tuong"),
      ("`ten` có dấu tiếng Việt", bien(0, ten="Làm việc"), "MAY-GIA", 2, "o: ten"),
      ("`thu_muc` chèn tham số", bien(0, thu_muc='x" --user-data-dir="y'), "MAY-GIA", 2, "o: thu_muc"),
      ("`thu_muc` là mảng", bien(0, thu_muc=["Default", "-Force"]), "MAY-GIA", 2, "o: thu_muc"),
      ("`tai_khoan` không phải chuỗi", bien(0, tai_khoan=["a"]), "MAY-GIA", 2, "o: tai_khoan"),
      ("`mau` sai", bien(0, mau="0F766"), "MAY-GIA", 2, "o: mau"),
      ("trình duyệt lạ", bien(0, trinh_duyet="chrome"), "MAY-GIA", 2, "o: trinh_duyet"),
      ("hai hồ sơ trùng màu", bien(1, mau="0f766e"), "MAY-GIA", 2, "trung mau"),
      ("hai hồ sơ trùng chữ", bien(1, chu="LV"), "MAY-GIA", 2, "trung chu"),
      ("hai hồ sơ trùng thư mục", bien(1, trinh_duyet="edge", thu_muc="default"), "MAY-GIA", 2, "trung thu_muc")]

pw = shutil.which("pwsh")
win = None if pw else shutil.which("powershell.exe")
if not pw and not win:
    if os.environ.get("CI"):
        ca("CI phải có pwsh để chạy phần kiểm danh sách", False)
    else:
        print(f"LƯU Ý: máy này không có PowerShell, BỎ QUA {len(CA)} ca kiểm danh sách (CI vẫn chạy)")
else:
    T = tempfile.mkdtemp(prefix="trinh-duyet-")

    def duong(p):
        return p if pw else subprocess.run(["wslpath", "-w", p], capture_output=True, text=True, check=True).stdout.strip()

    def chay(i):
        p = os.path.join(T, f"{i}.json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump(CA[i][1], f, ensure_ascii=False)
        r = subprocess.run([pw or win, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", duong(PS1), "-DanhSach", duong(p), "-May", CA[i][2],
                            "-ChiKiemDanhSach"], capture_output=True, timeout=120, stdin=subprocess.DEVNULL)
        return r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace")

    try:
        with concurrent.futures.ThreadPoolExecutor(3) as nhom:
            for (ten, _, _, ma, chu), (rc, ra) in zip(CA, nhom.map(chay, range(len(CA)))):
                ca(ten, rc == ma and chu in ra, f"mã {rc}: {ra[:300]}")
    finally:
        shutil.rmtree(T, ignore_errors=True)

print(f"{dat}/{tong} đạt")
sys.exit(dat != tong)
