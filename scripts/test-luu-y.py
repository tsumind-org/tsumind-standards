#!/usr/bin/env python3
"""Kiểm thử luu-y.py và phần nạp bảng của hook phase-context.py. Repo giả trong thư mục tạm, không mạng."""
import json
import os
import subprocess
import sys
import tempfile

O = os.path.dirname(os.path.abspath(__file__))
D, C = "<!-- LUU-Y:DAU -->", "<!-- LUU-Y:CUOI -->"
dat = tong = 0


def ca(ten, dk):
    global dat, tong
    tong += 1
    dat += bool(dk)
    print(("ĐẠT  " if dk else "TRƯỢT ") + ten)


with tempfile.TemporaryDirectory() as g:
    os.makedirs(g + "/logs/handover")
    os.makedirs(g + "/docs")
    subprocess.run(["git", "init", "-q", g], check=True)

    def ghi(t, s):
        with open(os.path.join(g, t), "w", encoding="utf-8") as f:
            f.write(s)

    def chay(*ts):
        r = subprocess.run([sys.executable, "-I", O + "/luu-y.py", *ts], cwd=g, capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def hook():
        r = subprocess.run([sys.executable, O + "/agent-hooks/phase-context.py"], capture_output=True, text=True,
                           input=json.dumps({"cwd": g, "source": "startup"}))
        return r.stdout

    ca("không có STATE => mã 2", chay("--kiem")[0] == 2)
    ghi("logs/STATE.md", "# S\n")
    ca("STATE chưa có bảng => --kiem đạt kèm LƯU Ý", chay("--kiem")[0] == 0 and "chưa có bảng" in chay("--kiem")[1])
    ca("hook: chưa có bảng => vẫn trỏ STATE như cũ", "- Trang thai: `logs/STATE.md`\n" in hook())
    ghi("logs/STATE.md", f"# S\n{D}\n\n- một\n- hai\n{C}\nCHU-CU\n")
    ca("in đúng bảng", chay() == (0, "- một\n- hai\n"))
    h = hook()
    ca("hook chèn bảng, không chèn phần còn lại", "- một" in h and "- hai" in h and "CHU-CU" not in h and "--tim" in h)
    ghi("logs/STATE.md", f"{D}\n- khoá\n{C}\n")
    r = subprocess.run([sys.executable, O + "/agent-hooks/phase-context.py"], capture_output=True, env={**os.environ, "PYTHONIOENCODING": "ascii"},
                       input=json.dumps({"cwd": g, "source": "startup"}).encode())
    ca("hook: đầu ra ASCII vẫn in đủ", "- khoá" in r.stdout.decode())
    ghi("logs/STATE.md", f"{D}\n" + "- x\n" * 7 + C)
    ca("quá 6 dòng => trượt", chay("--kiem")[0] == 1)
    ca("hook: bảng sai khuôn => báo, không chèn", "sai khuon" in hook() and "- x\n" not in hook())
    ghi("logs/STATE.md", f"{D}\n- " + "đ" * 299 + f"\n{C}")
    ca("301 ký tự => trượt", chay("--kiem")[0] == 1)
    ghi("logs/STATE.md", f"{D}\n- " + "đ" * 298 + f"\n{C}")
    ca("300 ký tự tiếng Việt => đạt", chay("--kiem")[0] == 0)
    ghi("logs/STATE.md", f"{D}\n- a\n  nối dòng\n{C}")
    ca("lưu ý xuống dòng => trượt", chay("--kiem")[0] == 1)
    ghi("logs/STATE.md", f"{D}\n- a\n")
    ca("thiếu dấu cuối => trượt", chay("--kiem")[0] == 1)
    ghi("logs/STATE.md", f"{D}\n{C}\n" + "x" * 61000)
    ca("STATE quá dài => LƯU Ý, không trượt", chay("--kiem")[0] == 0 and "STATE_LUU_TRU" in chay("--kiem")[1])
    ghi("logs/STATE_LUU_TRU.md", "xưa: Khoá Cũ\n")
    ghi("logs/handover/a.md", "nhắc khoá cũ\n")
    m, ra = chay("--tim", "KHOÁ CŨ")
    ca("tìm cả phần lưu trữ và phiếu", m == 0 and "STATE_LUU_TRU.md:1" in ra and "handover/a.md:1" in ra)
    os.makedirs(g + "/logs/state")
    ghi("logs/state/lm.md", "# lm\nkhoá cũ ở máy\n")
    ca("tìm cả nhật ký từng máy", "logs/state/lm.md:2" in chay("--tim", "khoá cũ")[1])
    ca("hook trỏ tới nhật ký từng máy", "`logs/state/lm.md`" in hook())
    ca("tìm không thấy => mã 1", chay("--tim", "zzz")[0] == 1)

print(f"{dat}/{tong} đạt")
sys.exit(dat != tong)
