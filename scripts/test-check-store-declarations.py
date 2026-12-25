#!/usr/bin/env python3
"""Kiểm thử check-store-declarations.py: chạy thật trên repo git tạm, máy chủ HTTP giả thay bằng hàm."""
import contextlib
import importlib.util
import io
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest import mock

CONG = Path(__file__).resolve().parent / "check-store-declarations.py"
_s = importlib.util.spec_from_file_location("cong", CONG)
cong = importlib.util.module_from_spec(_s)
_s.loader.exec_module(cong)

MF = """<manifest xmlns:android="http://schemas.android.com/apk/res/android" xmlns:tools="http://schemas.android.com/tools"%s>
<uses-permission android:name="android.permission.INTERNET"/>
<uses-permission android:name="android.permission.CAMERA" tools:node="remove"/>%s
</manifest>"""
THEM = '<uses-permission android:name="android.permission.RECORD_AUDIO"/>'


def ngay(lui=0):
    return (date.today() - timedelta(days=lui)).strftime("%d/%m/%Y")


def ho_so(d=None, gia="Thu", ten="Thu", ngan="Ngắn", quyen="INTERNET", goi="com.tsumind.thu", url="https://tsumind.com/privacy/thu"):
    d = ngay() if d is None else d
    return f"""# Play
| Trang | Tên trường | Giá trị | Nguồn | Ngày đối chiếu chính sách |
| --- | --- | --- | --- | --- |
| Tạo ứng dụng | Tên ứng dụng | `{ten}` | IDENTITY | {d} |
| Cửa hàng | Mô tả ngắn | `{ngan}` | IDENTITY | {d} |
| Tạo ứng dụng | Tên gói | `{goi}` | Gradle | {d} |
| Nội dung | Chính sách quyền riêng tư | `{url}` | web | {d} |
| Nội dung | Quyền | `{quyen}` | manifest | {d} |
| Nội dung | Quảng cáo | {gia} | mã | {d} |
"""


class Thu(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        self.r = Path(self._t.name)
        self.ghi("app/android/app/build.gradle.kts", 'android {\n    applicationId = "com.tsumind.thu"\n}\n')
        self.ghi("app/android/app/src/main/AndroidManifest.xml", MF % ("", ""))

    def ghi(self, p, s):
        f = self.r / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(s, encoding="utf-8")

    def chay(self, *a, http=200):
        subprocess.run(["git", "init", "-q", str(self.r)], check=True)
        subprocess.run(["git", "-C", str(self.r), "add", "-A"], check=True)
        ra = io.StringIO()
        with mock.patch.object(cong, "ma_http", return_value=http), mock.patch.object(sys, "argv", ["x", "--root", str(self.r), *a]), \
                contextlib.redirect_stdout(ra):
            ma = cong.main()
        return ma, ra.getvalue()

    def play(self, *a, **k):
        self.ghi("docs/store/google-play.md", ho_so(**k))

    def lech(self, chu, *a, http=200):
        ma, ra = self.chay(*a, http=http)
        self.assertEqual(ma, 1, ra)
        self.assertIn(chu, ra)

    def test_khong_co_ho_so(self):
        self.assertEqual(self.chay()[0], 0)
        self.assertEqual(self.chay("--truoc-khi-gui")[0], 1)

    def test_dat(self):
        self.play()
        for a in ((), ("--truoc-khi-gui",)):
            ma, ra = self.chay(*a)
            self.assertEqual(ma, 0, ra)

    def test_ten_goi_lech(self):
        self.play(goi="com.tsumind.thu2")
        self.lech("com.tsumind.thu`")

    def test_qua_gioi_han(self):
        self.play(ten="x" * 31)
        self.lech("giới hạn 30")
        self.play(ngan="x" * 81)
        self.lech("giới hạn 80")
        self.play(ten="x" * 30, ngan="x" * 80)
        self.assertEqual(self.chay()[0], 0)

    def test_mo_ta_day_du(self):
        self.ghi("docs/store/google-play.md", ho_so() + "\n### Mô tả đầy đủ\n\n```\n" + "x" * 4001 + "\n```\n")
        self.lech("giới hạn 4000")

    def test_quyen_chua_khai(self):
        self.play()
        self.ghi("app/android/app/src/main/AndroidManifest.xml", MF % ("", THEM))
        self.lech("RECORD_AUDIO")

    def test_quyen_da_go_khong_bat(self):
        self.play()
        self.assertNotIn("CAMERA", self.chay()[1])

    def test_manifest_goi_that(self):
        self.play()
        g = self.r / "gop.xml"
        g.write_text(MF % (' package="com.tsumind.thu"', ""), encoding="utf-8")
        self.assertEqual(self.chay("--manifest", str(g))[0], 0)
        g.write_text(MF % (' package="com.tsumind.thu"', THEM), encoding="utf-8")
        self.lech("gói sắp gửi", "--manifest", str(g))
        g.write_text(MF % (' package="com.khac"', ""), encoding="utf-8")
        self.lech("com.khac", "--manifest", str(g))
        g.write_text(MF % ("", ""), encoding="utf-8")
        self.lech("thiếu tên gói", "--manifest", str(g))
        self.assertEqual(self.chay("--manifest", str(self.r / "khong-co"))[0], 2)

    def test_ngay_doi_chieu(self):
        for d, chu in (("", "chưa ghi ngày"), (ngay(8), "đã 8 ngày"), (ngay(-1), "tương lai"), ("31/02/2026", "không hợp lệ")):
            self.play(d=d)
            self.assertEqual(self.chay()[0], 0)
            self.lech(chu, "--truoc-khi-gui")
        self.play(d=ngay(7))
        self.assertEqual(self.chay("--truoc-khi-gui")[0], 0)

    def test_o_gia_tri_trong(self):
        self.play(gia="")
        self.lech("ô giá trị trống", "--truoc-khi-gui")

    def test_trang_quyen_rieng_tu(self):
        self.play()
        self.lech("trả 404", "--truoc-khi-gui", http=404)
        self.lech("lỗi kết nối", "--truoc-khi-gui", http=0)
        self.play(url="http://tsumind.com/privacy/thu")
        self.lech("không phải https", "--truoc-khi-gui")
        self.play(url="chưa có")
        self.lech("không có địa chỉ", "--truoc-khi-gui")


if __name__ == "__main__":
    unittest.main()
