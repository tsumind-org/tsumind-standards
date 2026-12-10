#!/usr/bin/env python3
"""Kiểm thử check-nen-tang-dung.py (PRODUCT_POLICY.md mục 5.1 điểm 4a, HD-0151). Chỉ thư viện chuẩn."""
from __future__ import annotations

import importlib.util
import io
import subprocess
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

GOC = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("cntd", GOC / "check-nen-tang-dung.py")
cntd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cntd)

DAT = TRUOT = 0


def chay(*args: str) -> tuple[int, str]:
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        ma = cntd.main(list(args))
    return ma, buf.getvalue()


def ca(ten: str, dieu_kien: bool, ghi_chu: str = "") -> None:
    global DAT, TRUOT
    if dieu_kien:
        DAT += 1
    else:
        TRUOT += 1
        print(f"TRƯỢT: {ten}\n{ghi_chu}")


with tempfile.TemporaryDirectory() as tam:
    d = Path(tam)

    def ghi(ten: str, noi_dung: str) -> str:
        p = d / ten
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(noi_dung, encoding="utf-8")
        return str(p)

    ma, o = chay(ghi("a/TaiVe.astro", "<h2>Windows</h2>\n<p>Tải bản .exe hoặc winget install TsuMIND.X</p>\n<p>Android: sắp có</p>\n"))
    ca("Trang chỉ có Windows + Android sắp có đạt", ma == 0, o)

    ma, o = chay(ghi("b/tai-ve.astro", "<p>Linux, macOS, iOS: Tạm dừng phát triển</p>\n"))
    ca("Dòng 'Tạm dừng phát triển' trượt (hoa thường)", ma == 1 and ":1:" in o, o)

    ma, o = chay(ghi("c/noi-dung.ts", "export const nenTang = [{ ten: 'macOS', trangThai: 'sắp có' }];\n"))
    ca("macOS + 'sắp có' cùng dòng trượt", ma == 1, o)

    ma, o = chay(ghi("d/data.ts", "{ label: 'Linux, macOS, iOS', status: 'paused' },\n"))
    ca("Dữ liệu thẻ nền tảng status paused trượt", ma == 1, o)

    p = ghi("e/lotus.astro", "<p>Linux: sắp có</p>\n")
    ma, o = chay(p)
    ca("Linux sắp có trượt khi không cho phép", ma == 1, o)
    ma, o = chay("--cho-phep", "linux", p)
    ca("--cho-phep linux (Lotus Share) đạt", ma == 0, o)
    ma, o = chay("--cho-phep", "linux", ghi("e2/x.astro", "<p>Linux sắp có, macOS tạm dừng</p>\n"))
    ca("--cho-phep linux vẫn bắt macOS tạm dừng", ma == 1, o)

    ma, o = chay(ghi("f/a.md", "Ứng dụng chạy tốt trên Windows; thư viện lõi viết bằng Rust biên dịch được cho Linux.\n"))
    ca("Nhắc Linux không kèm trạng thái đạt", ma == 0, o)
    ma, o = chay(ghi("f2/ios.ts", "const bios = 'paused';\nconst iosx = 1;\n"))
    ca("Chuỗi chứa 'ios' trong từ khác (bios) không báo", ma == 0, o)

    ma, o = chay(ghi("i/min.html", "<li>Android: sắp có</li><li>Windows</li><li>Hỗ trợ Linux qua WSL</li>\n"))
    ca("Dòng gộp: 'sắp có' của Android không gán cho Linux (rà opus #384)", ma == 0, o)
    ma, o = chay(ghi("i/App.xaml", '<TextBlock Text="macOS - đang dừng"/>\n'))
    ca("Đuôi .xaml được quét, 'đang dừng' trượt", ma == 1, o)
    import unicodedata
    ma, o = chay(ghi("i/nfd.md", unicodedata.normalize("NFD", "Tạm dừng phát triển\n")))
    ca("Văn bản NFD vẫn bắt được", ma == 1, o)
    (d / "i/app.rc").write_bytes("iPhone: sắp có\r\n".encode("utf-16"))
    ma, o = chay(str(d / "i/app.rc"))
    ca("Tệp .rc UTF-16 được giải mã", ma == 1, o)

    ghi("g/site/CHANGELOG.md", "## 1.0 - macOS tạm dừng phát triển\n")
    ghi("g/site/public/versions.json", '{"macos": {"paused": true}}\n')
    ghi("g/site/test/x.test.ts", "expect('Linux tạm dừng').toBe(1)\n")
    ghi("g/site/node_modules/y/index.js", "// macOS tạm dừng phát triển\n")
    ghi("g/site/src/ok.astro", "<p>Windows</p>\n")
    ma, o = chay(str(d / "g"))
    ca("Bỏ CHANGELOG, bản kê versions, test, node_modules", ma == 0 and "Đã kiểm 1 tệp" in o and "bỏ qua 2 tệp" in o, o)

    p = ghi("h/src/ghi-chu.ts", "// macOS tạm dừng phát triển (ghi chú nội bộ)\n")
    ma, o = chay("--bo-qua", "*ghi-chu.ts", str(d / "h"))
    ca("--bo-qua theo glob", ma == 0 and "bỏ qua 1 tệp" in o, o)

    ma, o = chay(str(d / "khong-co"))
    ca("Đường dẫn không có ⇒ mã 2", ma == 2, o)

    r = subprocess.run([sys.executable, "-I", str(GOC / "check-nen-tang-dung.py"), str(d / "a")], capture_output=True, text=True)
    ca("Chạy độc lập bằng python3 -I", r.returncode == 0, r.stdout + r.stderr)

print(f"test-check-nen-tang-dung: {DAT}/{DAT + TRUOT} đạt")
sys.exit(1 if TRUOT else 0)
