#!/usr/bin/env python3
"""Kiểm thử check-ung-ho.py: mẫu, miễn trừ, hạn, chạy thật trên repo git tạm."""
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CONG = Path(__file__).resolve().parent / "check-ung-ho.py"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("c", CONG)
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)


class Mau(unittest.TestCase):
    def test_bat(self):
        for d in ("Ủng hộ TsuMIND", "tuỳ chọn để ủng hộ tác giả", '"about.sponsor": "Đồng hành"', "Mở trang đồng hành", "Mời tác giả ly cà phê",
                  "https://tsumind.com/ung-ho?app=x", "const UNG_HO_URL = 1", "class UngHoDialog", "final ungHoUrl", "/dong-hanh/", "DONATE_URL",
                  "openDonatePage()", "donation page", "https://github.com/sponsors/abc", "TsuSupportDialog.show()", "ko-fi.com/x", "paypal.me/x", "Nhà tài trợ", "hỗ trợ tác giả", "Support the author"):
            self.assertTrue(c.vi_pham(d), d)

    def test_khong_bat(self):
        for d in ("Ứng dụng đồng hành tùy chọn", "Quét mã VietQR của người nhận", "paypal", "mẫu UNG_HO_VA_MO_NGOAI_APP.md mục 3", "hỗ trợ kỹ thuật",
                  "TsuSupportPage", "https://tsumind.com/hop-tac/x", "sponsored link", "tung-hoanh", ".dong-ho__muc", "LECH_DONG_HO_MS", "mo_lai_kho_dong_ho", "hỗ trợ kỹ thuật", "Khung hồ sơ", "đồng hành cùng dữ liệu"):
            self.assertFalse(c.vi_pham(d), d)


class ChayThat(unittest.TestCase):
    def chay(self, tep, *them):
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(["git", "init", "-q", t], check=True)
            for ten, nd in tep.items():
                p = Path(t, ten)
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(nd, encoding="utf-8")
            subprocess.run(["git", "-C", t, "add", "-A"], check=True)
            r = subprocess.run([sys.executable, "-I", str(CONG), "--root", t, *them], capture_output=True, text=True)
            return r.returncode, r.stdout

    def test_sach_va_vi_pham(self):
        self.assertEqual(self.chay({"src/a.ts": "x"})[0], 0)
        self.assertEqual(self.chay({"src/a.ts": "Ủng hộ"})[0], 1)
        self.assertEqual(self.chay({".github/FUNDING.yml": "github: x"})[0], 1)

    def test_ban_sao_cong_kiem(self):
        s = "# 5s. Không donate/ủng hộ\n"
        self.assertEqual(self.chay({"scripts/check-standards.sh": s, ".standards/scripts/check-standards.sh": s})[0], 0)
        self.assertEqual(self.chay({"scripts/check-standards.sh": s + "echo Ủng hộ\n", ".standards/scripts/check-standards.sh": s})[0], 1)  # đã sửa trộm
        self.assertEqual(self.chay({"scripts/check-standards.sh": s})[0], 1)
        self.assertEqual(self.chay({"scripts/a.sh": s, ".standards/scripts/a.sh": s})[0], 1)  # chỉ đúng tệp cổng kiểm

    def test_bo_qua_lich_su(self):
        tep = {k: "Ủng hộ" for k in ("logs/a.md", "docs/adr/1.md", ".standards/x.md", "CHANGELOG.md", "NOTICE", "db/migrations/1.sql", "ui/package-lock.json",
                                      "test/a.dart", "src/a.test.ts", ".github/workflows/ci.yml")}
        self.assertEqual(self.chay(tep)[0], 0)
        self.assertEqual(self.chay({"website/docs/a.md": "Ủng hộ"})[0], 1)
        self.assertEqual(self.chay({"docs/store/play.md": "Ủng hộ"})[0], 1)

    def test_ten_tep(self):
        for ten in ("src/pages/ung-ho.astro", "public/ung-ho/a.svg"):
            self.assertEqual(self.chay({ten: "sạch"})[0], 1, ten)
        for ten in ("src/dong-ho.ts", "src/lib/vietqr.ts", "test/ung-ho.test.ts", "src/a.ts"):
            self.assertEqual(self.chay({ten: "sạch"})[0], 0, ten)

    def test_chu_thich(self):
        self.assertEqual(self.chay({"a.dart": "  /// Trang Ủng hộ"})[0], 0)
        self.assertEqual(self.chay({"a.dart": "f(); // Trang Ủng hộ"})[0], 1)
        self.assertEqual(self.chay({"README.md": "* Ủng hộ tại đây"})[0], 1)
        self.assertEqual(self.chay({"a.xaml": "<!-- Trang Ủng hộ -->"})[0], 0)
        self.assertEqual(self.chay({"a.tsx": "  {/* Trang Ủng hộ */}"})[0], 0)
        self.assertEqual(self.chay({"a.xaml": "<!-- x --> Ủng hộ <!-- y -->"})[0], 1)

    def test_han(self):
        self.assertEqual(self.chay({"a.ts": "Ủng hộ"}, "--han", "29990101")[0], 3)
        self.assertEqual(self.chay({"a.ts": "Ủng hộ"}, "--han", "20200101")[0], 1)
        self.assertEqual(self.chay({"a.ts": "x"}, "--han", "sai")[0], 2)

    def test_mien(self):
        self.assertEqual(self.chay({"_redirects": "/ung-ho / 301 # UNGHO-MAY: app đã cài còn gọi"})[0], 0)
        self.assertEqual(self.chay({"_redirects": "/ung-ho / 301 # UNGHO-MAY:"})[0], 1)
        f = c.TEP_MIEN
        self.assertEqual(self.chay({"i18n/ar.json": '"donate": 1', f: "i18n/*.json  # bản dịch kế thừa từ dự án gốc"})[0], 0)
        self.assertEqual(self.chay({"i18n/ar.json": '"donate": 1\nỦng hộ', f: 'i18n/*.json :: "donate"  # khoá của dự án gốc'})[0], 1)
        self.assertEqual(self.chay({"a.ts": "x", f: "i18n/*.json"})[0], 2)
        for m in ("*", "**", "**/*", "*.*", "**/*.*", "?*", "[!.]*", "src/*", "src/**", "*.ts"):
            self.assertEqual(self.chay({"a.ts": "x", f: f"{m}  # bỏ qua tất cả"})[0], 2, m)


if __name__ == "__main__":
    unittest.main()
