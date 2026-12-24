#!/usr/bin/env python3
"""Kiểm thử thu-muc-tam.py trong HOME tạm (không chạm máy thật, không gọi systemd)."""
import os
import pathlib
import subprocess
import sys
import tempfile
import time

SCRIPT = pathlib.Path(__file__).resolve().parent / "thu-muc-tam.py"
DAT = HONG = 0


def xem(ten, dk, them=""):
    global DAT, HONG
    DAT, HONG = DAT + bool(dk), HONG + (not dk)
    print("  %s   %s%s" % ("ĐẠT  " if dk else "TRƯỢT", ten, "" if dk else " | " + them[-300:]))


def main():
    # Không dùng /tmp: máy có /tmp là ổ RAM thì ca "đã cấu hình" sẽ trượt đúng theo thiết kế
    with tempfile.TemporaryDirectory(dir=pathlib.Path(__file__).resolve().parent) as g:
        nha, tam = pathlib.Path(g, "nha"), pathlib.Path(g, "tam")
        nha.mkdir()
        rc = nha / ".bashrc"
        rc.write_text("alias x=y")  # không có xuống dòng cuối
        env = dict(os.environ, HOME=str(nha), TMT_GOC_TAM=str(tam), TMT_KHONG_SYSTEMD="1")

        def chay(*a):
            r = subprocess.run([sys.executable, "-I", str(SCRIPT), *a], capture_output=True, text=True, env=env)
            return r.returncode, r.stdout + r.stderr

        ma, ra = chay("--kiem")
        xem("máy chưa cấu hình: mã 1, nêu thứ thiếu", ma == 1 and "TMPDIR" in ra and "CLAUDE_CODE_TMPDIR" in ra, ra)
        xem("--kiem không tạo gì", not (nha / ".cache").exists() and rc.read_text() == "alias x=y")
        ma, ra = chay("--cai")
        xem("--cai xong thì đạt", ma == 0, ra)
        mot = rc.read_text()
        xem("giữ nội dung .bashrc, dòng mới tách riêng", mot.startswith("alias x=y\n") and mot.count("export ") == 2, mot)
        chay("--cai")
        xem("chạy lại không nhân đôi", rc.read_text() == mot)
        (nha / ".cache/tmp-phien").rmdir()
        cu = os.umask(0o022)
        (nha / ".cache/tmp-phien").mkdir()  # người dùng tự tạo tay: quyền mặc định 0755
        os.umask(cu)
        ma, ra = chay("--kiem")
        xem("quyền rộng hơn 0700: báo", ma == 1 and "0700" in ra, ra)
        cf = nha / ".config/user-tmpfiles.d/tam-phien.conf"
        cf.write_text("# riêng\n")
        ma, ra = chay("--cai")
        xem("tệp cấu hình đã sửa tay: giữ nguyên, có báo", cf.read_text() == "# riêng\n" and "GIỮ" in ra, ra)
        ma, ra = chay("--kiem")
        xem("tam-phien.conf không có dòng dọn: báo", ma == 1 and "không có dòng dọn" in ra, ra)
        cf.unlink()
        rieng = pathlib.Path(g, "rieng")
        rieng.mkdir(mode=0o700)
        for kieu in ("export CLAUDE_CODE_TMPDIR={0} TMPDIR={0}\n", "CLAUDE_CODE_TMPDIR={0}\nTMPDIR={0}\nexport CLAUDE_CODE_TMPDIR TMPDIR\n",
                     "umask 022; export TMPDIR={0}; export CLAUDE_CODE_TMPDIR={0}\n"):
            rc.write_text(kieu.format(rieng))
            ma, ra = chay("--cai")
            xem("người dùng tự đặt kiểu khác: giữ nguyên, có báo", rc.read_text() == kieu.format(rieng) and "GIỮ" in ra, ra + rc.read_text())
        rc.write_text(". ~/.phu\n")
        (nha / ".phu").write_text("export TMPDIR=%s CLAUDE_CODE_TMPDIR=%s\n" % (rieng, rieng))
        ma, ra = chay("--cai")
        xem("đặt trong tệp .bashrc nạp vào: giữ nguyên, có báo", rc.read_text() == ". ~/.phu\n" and "GIỮ" in ra, ra + rc.read_text())
        rc.write_text("exit 0\n")
        ma, ra = chay("--kiem")
        xem(".bashrc tự thoát: báo không đo được", ma == 1 and "không đo được" in ra, ra)
        ma, ra = chay("--cai")
        xem(".bashrc tự thoát: --cai dừng, không chen dòng", ma == 1 and rc.read_text() == "exit 0\n", ra)
        (nha / ".bash_history").write_text("a\n" * 50)
        rc.write_text("HISTFILESIZE=5\necho rac\nsleep 12 &\n" + mot)
        cf.unlink(missing_ok=True)
        os.chmod(nha / ".cache/tmp-phien", 0o700)
        bd = time.monotonic()
        ma, ra = chay("--cai")
        xem("tiến trình nền trong .bashrc: không chờ, không lẫn chữ, giữ lịch sử lệnh",
            ma == 0 and time.monotonic() - bd < 8 and len((nha / ".bash_history").read_text().split()) == 50, ra)
        rc.write_text("# TMPDIR đặt ở đâu đó\n")
        chay("--cai")
        xem("chỉ nhắc trong chú thích: vẫn thêm", rc.read_text().count("export ") == 2, rc.read_text())
        rc.write_text("return\n" + mot)
        ma, ra = chay("--kiem")
        xem("dòng nằm sau `return`: báo chưa có tác dụng", ma == 1 and "terminal mới không có" in ra, ra)
        os.chmod(nha / ".cache/tmp-phien", 0o700)
        rc.write_text('export CLAUDE_CODE_TMPDIR="$HOME/.cache/claude-tmp"\nexport TMPDIR=/tmp\n')
        ma, ra = chay("--kiem")
        xem("TMPDIR trỏ /tmp dùng chung: báo", ma == 1 and "/tmp phải là thư mục riêng" in ra, ra)
        rc.write_text(mot)
        ma, ra = chay("--kiem")
        xem("cấu hình đúng: đạt", ma == 0, ra)
        a, b = tam / ("claude-%d/s/aaa" % os.getuid()), tam / ("claude-%d/s/bbb" % os.getuid())
        for d in (a, b):
            d.mkdir(parents=True)
            with open(d / "nang", "wb") as f:
                f.write(b"x" * (110 * 1024 * 1024))
        cu = os.stat(b / "nang").st_mtime - 3 * 3600
        os.utime(b / "nang", (cu, cu))
        os.utime(b, (cu, cu))
        with open(a / "nang", "rb"):
            ma, ra = chay("--liet-ke")
        dong = {k: next((x for x in ra.splitlines() if x.endswith(k)), "") for k in ("aaa", "bbb")}
        xem("liệt kê đúng phiên đang dùng và không dùng", "ĐANG DÙNG" in dong["aaa"] and "không thấy tiến trình" in dong["bbb"], ra)
        os.utime(b)
        ma, ra = chay("--liet-ke")
        xem("không giữ tệp nhưng vừa ghi: báo VỪA GHI", all("VỪA GHI" in x for x in ra.splitlines() if x.endswith("bbb")) and "bbb" in ra, ra)
        xem("liệt kê không xoá gì", (a / "nang").exists() and (b / "nang").exists())
        xem("cờ lạ: mã 2", chay("--xoa")[0] == 2)
    print("Kết quả: %d đạt, %d hỏng" % (DAT, HONG))
    return 1 if HONG else 0


if __name__ == "__main__":
    sys.exit(main())
