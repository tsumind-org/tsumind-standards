#!/usr/bin/env python3
"""Kiểm thử viec-trung.py bằng `gh` giả trong thư mục tạm, không mạng."""
import json
import os
import subprocess
import sys
import tempfile

O = os.path.dirname(os.path.abspath(__file__))
dat = tong = 0


def ca(ten, dk):
    global dat, tong
    tong += 1
    dat += bool(dk)
    print(("ĐẠT  " if dk else "TRƯỢT ") + ten)


def pr(so, nhanh, *tep, them=0, nhap=False, fork=False, kieu="MODIFIED"):
    return {"number": so, "title": f"việc {so}", "headRefName": nhanh, "isDraft": nhap, "changedFiles": len(tep) + them,
            "isCrossRepository": fork, "files": [{"path": t, "changeType": kieu} for t in tep]}


with tempfile.TemporaryDirectory() as g:
    subprocess.run(["git", "init", "-q", "-b", "vp/feat/toi", g], check=True)
    os.mkdir(g + "/bin")

    def chay(prs, *ts, ma=0, o="."):
        with open(g + "/prs", "w", encoding="utf-8") as f:
            f.write(prs if isinstance(prs, str) else json.dumps(prs))
        with open(g + "/bin/gh", "w", encoding="utf-8") as f:
            f.write(f"#!/bin/sh\ncat '{g}/prs'\nexit {ma}\n")
        os.chmod(g + "/bin/gh", 0o700)
        r = subprocess.run([sys.executable, "-I", O + "/viec-trung.py", *ts], cwd=os.path.join(g, o), capture_output=True, text=True,
                           env={**os.environ, "PATH": g + "/bin:" + os.environ["PATH"]})
        return r.returncode, r.stdout + r.stderr

    A = pr(1, "lm/feat/a", "src/a/x.py", "logs/STATE.md", nhap=True)
    m, ra = chay([A], "src/a")
    ca("trùng thư mục => mã 1, nêu PR nháp và tệp", m == 1 and "#1 (nháp)" in ra and "src/a/x.py" in ra)
    ca("trùng đúng tệp", chay([A], "./src/a/x.py")[0] == 1)
    ca("thư mục cùng tiền tố tên không tính", chay([pr(1, "x", "src/ab/x.py")], "src/a")[0] == 0)
    ca("không trùng => mã 0", chay([A], "docs")[0] == 0)
    ca("nhánh của chính mình => bỏ qua", chay([pr(2, "vp/feat/toi", "src/a/x.py")], "src/a")[0] == 0)
    ca("cả repo: bỏ qua tệp dùng chung", chay([pr(3, "x", "VERSION", "logs/STATE.md")], ".")[0] == 0)
    ca("cả repo: tệp thường vẫn trùng", chay([A], ".")[0] == 1)
    ca("tệp dùng chung nêu đích danh => trùng", chay([A], "logs/STATE.md")[0] == 1)
    m, ra = chay([pr(4, "x", "b", them=5)], "src")
    ca("GitHub trả thiếu tệp => không coi là sạch", m == 1 and "quá lớn" in ra)
    os.makedirs(g + "/apps/web")
    W = [pr(5, "x", "apps/web/src/x.ts")]
    ca("chạy từ thư mục con => tính theo thư mục đang đứng", chay(W, "src", o="apps/web")[0] == 1 and chay(W, "src")[0] == 0)
    ca("../ còn trong repo => đúng", chay(W, "../web/src", o="apps/web")[0] == 1)
    m, ra = chay([pr(6, "x", "src/moi/x.ts", kieu="RENAMED")], "src/cu")
    ca("PR dời tệp => không coi là sạch", m == 1 and "dời chỗ" in ra)
    ca("PR từ fork trùng tên nhánh => vẫn tính", chay([pr(7, "vp/feat/toi", "src/a/x.py", fork=True)], "src/a")[0] == 1)
    with tempfile.TemporaryDirectory() as k:
        ca("ngoài repo git => mã 2", chay([A], "src", o=k)[0] == 2)
    ca("gh lỗi => mã 2", chay("", "src", ma=1)[0] == 2)
    ca("gh trả rác => mã 2", chay("không phải json", "src")[0] == 2)
    ca("200 PR => mã 2", chay([pr(i, "x") for i in range(200)], "src")[0] == 2)
    ca("đường dẫn ngoài repo => mã 2", chay([A], "../b")[0] == 2 and chay([A], "/etc")[0] == 2)
    ca("không tham số => mã 2", chay([A])[0] == 2)

print(f"{dat}/{tong} đạt")
sys.exit(dat != tong)
