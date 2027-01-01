#!/usr/bin/env python3
"""Kiểm thử check-ba-cum.py: mẫu, phạm vi, miễn trừ, owner, hạn, chạy thật trên repo git tạm."""
import importlib.util
import os
import subprocess
import sys
import tempfile
import time
import unicodedata
import unittest
from pathlib import Path

CONG = Path(__file__).resolve().parent / "check-ba-cum.py"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("c", CONG)
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)


class Mau(unittest.TestCase):
    def test_bat(self):
        for d in ("Mã nguồn mở AGPL-3.0", "phần mềm nguồn mở", "Open source, AGPL-3.0", "a free, open-source app", "opensource app", "Không quảng cáo",
                  "không có quảng cáo", "không chứa bất kỳ quảng cáo", "No ads, no tracking", "ad-free", "MIỄN PHÍ", "Sao lưu ra tệp (miễn phí)", "free of charge",
                  "100% free", "get it for free", "Download for free now", "Miễn&#xa0;phí", "for free on Windows", "Miễn&nbsp;phí", "không hề có quảng cáo", "không bao giờ hiện quảng cáo", "không hiển thị quảng cáo",
                  '"offers": {"price": 0, "priceCurrency": "VND"}', "isAccessibleForFree: true", "offers: { price: '0' }", '"price": "0.00"', unicodedata.normalize("NFD", "miễn phí")):
            self.assertTrue(c.vi_pham(d), d)

    def test_khong_bat(self):
        for d in ("Giấy phép AGPL-3.0", "Không thu tiền", "https://opensource.org/licenses/MIT", "nguồn mở rộng", "nguồn mở tệp", "quảng cáo có thưởng", "chi phí",
                  "Permission is hereby granted, free of charge, to any person", r'"C:\\100% Free\\App"', 'price: "10"', "no address", "load-free", "Waiting for free slot", "bật nguồn mở máy", "trang không có quảng cáo độc hại", '"price": 0,', "mã nguồn công khai"):
            self.assertFalse(c.vi_pham(d), d)

    def test_giay_phep_khong_che_loi_khac(self):
        self.assertTrue(c.vi_pham("Permission is hereby granted, free of charge. Miễn phí"))


class ChayThat(unittest.TestCase):
    def chay(self, tep, *them, remote=None, moi_truong=None):
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(["git", "init", "-q", t], check=True)
            if remote:
                subprocess.run(["git", "-C", t, "remote", "add", "origin", remote], check=True)
            for ten, nd in tep.items():
                p = Path(t, ten)
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(nd, encoding="utf-8")
            subprocess.run(["git", "-C", t, "add", "-A"], check=True)
            mt = {k: v for k, v in os.environ.items() if k != "GITHUB_REPOSITORY"} | (moi_truong or {})
            r = subprocess.run([sys.executable, "-I", str(CONG), "--root", t, *them], capture_output=True, text=True, env=mt)
            return r.returncode, r.stdout

    def test_sach_va_vi_pham(self):
        self.assertEqual(self.chay({"src/a.ts": "x"})[0], 0)
        ds = ("src/a.ts", "README.md", "PRIVACY.md", "l10n/ứng-dụng.arb", "docs/store/play.md", "website/src/pages/index.astro", ".github/profile/README.md")
        ma, ra = self.chay({ten: "Miễn phí" for ten in ds})
        self.assertEqual(ma, 1)
        for ten in ds:
            self.assertIn(f"VI PHẠM {ten}:1:", ra)

    def test_ngoai_pham_vi(self):
        ds = ("LICENSE", "NOTICE.md", "assets/OFL-Inter.txt", "assets/Inter-LICENSE.txt", "assets/giay-phep/a.txt", "packaging/signpath/APPLICATION.md", "SECURITY.md",
                    "docs/store/antivirus.md", "docs/adr/1.md", "logs/a.md", ".github/ISSUE_TEMPLATE/a.yml", ".github/dependabot.yml", "ios/PrivacyInfo.xcprivacy", "test/a.dart",
                    "src/a.test.ts", "CHANGELOG.md", ".standards/a.md")
        self.assertEqual(self.chay({ten: "Miễn phí" for ten in ds}), (0, ""))

    def test_trang_giao_dien_trung_ten_giay_phep(self):
        ds = ("src/components/NoticeBanner.astro", "src/pages/license.astro", "src/pages/giay-phep/index.astro")
        ma, ra = self.chay({ten: "Miễn phí" for ten in ds})
        self.assertEqual((ma, ra.count("VI PHẠM")), (1, 3))

    def test_ten_tep_xuong_dong(self):
        self.assertIn("VI PHẠM a?b.md:1:", self.chay({"a\nb.md": "Miễn phí"})[1])

    def test_khong_cham_bac_hai(self):
        dau = time.monotonic()
        c.vi_pham("a:\\" * 20000)
        self.assertLess(time.monotonic() - dau, 5)

    def test_chu_thich_va_bang(self):
        self.assertEqual(self.chay({"a.ts": "// miễn phí", "b.ps1": "  # miễn phí", "docs/store/p.md": "| Giá | Miễn phí |"})[0], 0)
        self.assertEqual(self.chay({"README.md": "# Miễn phí"})[0], 1)  # tiêu đề Markdown không phải chú thích
        self.assertEqual(self.chay({"README.md": "| Giá | Miễn phí |"})[0], 1)
        self.assertEqual(self.chay({"b.ps1": "Write-Host 'miễn phí' # x"})[0], 1)

    def test_mien(self):
        self.assertEqual(self.chay({"a.ts": "'miễn phí' // BACUM-MAY: từ khoá tìm kiếm"})[0], 0)
        self.assertEqual(self.chay({"a.ts": "'miễn phí' // BACUM-MAY:"})[0], 1)
        ma, ra = self.chay({"i18n/de.json": "open-source", ".standards-ba-cum-bo-qua": "i18n/de.json  # bản dịch của upstream\n"})
        self.assertEqual(ma, 0)
        self.assertIn("LƯU Ý 1 dòng", ra)
        self.assertEqual(self.chay({"i18n/de.json": "x", ".standards-ba-cum-bo-qua": "i18n/de.json\n"})[0], 2)  # thiếu lý do

    def test_owner(self):
        tep = {"README.md": "Miễn phí"}
        self.assertEqual(self.chay(tep, remote="https://github.com/xanuicam/ubnd.git")[0], 0)
        self.assertEqual(self.chay(tep, remote="git@github.com:tsumind-org/tsuscan.git")[0], 1)
        self.assertEqual(self.chay(tep, remote="https://github.com/TsuGameLabs/x")[0], 1)
        self.assertEqual(self.chay(tep, moi_truong={"GITHUB_REPOSITORY": "TsuGameLabs/x"})[0], 1)
        self.assertEqual(self.chay(tep)[0], 1)  # không biết owner thì vẫn kiểm

    def test_han(self):
        self.assertEqual(self.chay({"README.md": "Miễn phí"}, "--han", "29990101")[0], 3)
        self.assertEqual(self.chay({"README.md": "Miễn phí"}, "--han", "20200101")[0], 1)
        self.assertEqual(self.chay({"README.md": "x"}, "--han", "bậy")[0], 2)


if __name__ == "__main__":
    unittest.main()
