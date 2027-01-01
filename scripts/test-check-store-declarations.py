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
        self.ghi("docs/store/IDENTITY.md", "# IDENTITY\n\nGói `com.tsumind.thu`.\n")
        self.ghi("gop.xml", MF % (' package="com.tsumind.thu"', ""))

    def ghi(self, p, s):
        f = self.r / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(s, encoding="utf-8")

    def chay(self, *a, http=200):
        if "--truoc-khi-gui" in a and "--manifest" not in a:
            a = (*a, "--manifest", str(self.r / "gop.xml"))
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

    def test_nhac_o_ve_phu_dinh_khong_tinh_la_khai(self):
        self.ghi("app/android/app/src/main/AndroidManifest.xml", MF % ("", THEM))
        for chu in ("Đã gỡ `CAMERA`, `RECORD_AUDIO`.", "Bản này không xin RECORD_AUDIO", "| `RECORD_AUDIO` | **Không** | bản khác |",
                    "Bản nộp Play `MUST NOT` có `RECORD_AUDIO`", "Không có quyền nhạy cảm nào (`CAMERA`, `RECORD_AUDIO`)",
                    "- Đã gỡ: `CAMERA`, `RECORD_AUDIO`", "- Đã gỡ: `CAMERA`,\n  `RECORD_AUDIO`",
                    "| `RECORD_AUDIO` | Có | **Không** (quyền bị Play giới hạn) |"):
            self.ghi("docs/store/google-play.md", ho_so() + "\n" + chu + "\n")
            self.lech("RECORD_AUDIO")
        for chu in ("| `RECORD_AUDIO` | Có | ghi chú bằng giọng nói |", "Không quảng cáo; xin RECORD_AUDIO để ghi âm",
                    "Không quảng cáo.\n\nQuyền: `RECORD_AUDIO`", "| `RECORD_AUDIO` | Có | Không gửi âm thanh đi đâu |",
                    "Quyền ghi âm (không bắt buộc) `RECORD_AUDIO`"):
            self.ghi("docs/store/google-play.md", ho_so() + "\n" + chu + "\n")
            self.assertEqual(self.chay()[0], 0, chu)

    def test_khong_co_gi_de_so_thi_truot(self):
        self.play()
        self.ghi("app/android/app/build.gradle.kts", "applicationId = appId\n")
        self.lech("applicationId")
        self.ghi("app/android/app/build.gradle.kts", 'applicationId = "com.tsumind.thu"\n')
        (self.r / "app/android/app/src/main/AndroidManifest.xml").unlink()
        self.lech("không thấy src/main/AndroidManifest.xml")

    def test_truoc_khi_gui_can_manifest_va_identity(self):
        self.play()
        with mock.patch.object(sys, "argv", ["x", "--root", str(self.r), "--truoc-khi-gui"]), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cong.main(), 2)
        self.ghi("la.xml", '<html package="com.tsumind.thu"/>')
        self.assertEqual(self.chay("--manifest", str(self.r / "la.xml"))[0], 2)
        (self.r / "docs/store/IDENTITY.md").unlink()
        self.lech("IDENTITY.md", "--truoc-khi-gui")

    def test_quyen_tu_khai_cua_app(self):
        self.play()
        self.ghi("gop.xml", MF % (' package="com.tsumind.thu"',
                 '<uses-permission android:name="com.tsumind.thu.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION"/>'))
        self.assertEqual(self.chay("--truoc-khi-gui")[0], 0)

    def test_gia_tri_khong_dau_bao(self):
        self.ghi("docs/store/google-play.md", ho_so().replace("`Thu`", "x" * 31 + " (31 ký tự)"))
        self.lech("dài 31 ký tự")
        self.ghi("docs/store/google-play.md", ho_so().replace("`Thu`", "x" * 30 + " (30 ký tự)"))
        self.assertEqual(self.chay()[0], 0)

    def test_thieu_bang_dung_mau(self):
        self.ghi("docs/store/google-play.md", ho_so().replace("Ngày đối chiếu chính sách", "Ghi chú") + f"\nNgày đối chiếu: {ngay()}\n")
        self.lech("đúng mẫu", "--truoc-khi-gui")

    def test_ngay_doi_chieu(self):
        for d, chu in (("", "chưa ghi ngày"), (ngay(8), "đã 8 ngày"), (ngay(-1), "tương lai"), ("31/02/2026", "không hợp lệ")):
            self.play(d=d)
            self.assertEqual(self.chay()[0], 0)
            self.lech(chu, "--truoc-khi-gui")
        self.play(d=ngay(7))
        self.assertEqual(self.chay("--truoc-khi-gui")[0], 0)

    def test_o_gia_tri_trong(self):
        for g in ("", "chưa có", "**chưa có**", "TODO", "-", "..."):
            self.play(gia=g)
            self.lech("ô giá trị trống", "--truoc-khi-gui")

    def test_trang_quyen_rieng_tu(self):
        self.play()
        self.lech("trả 404", "--truoc-khi-gui", http=404)
        self.lech("lỗi kết nối", "--truoc-khi-gui", http=0)
        self.play(url="http://tsumind.com/privacy/thu")
        self.lech("không phải https", "--truoc-khi-gui")
        self.play(url="chưa có")
        self.lech("không có địa chỉ", "--truoc-khi-gui")

    def test_ban_khai_mang_khop_to_du_lieu(self):
        def dong(nhan, gia):
            self.ghi("docs/store/google-play.md", ho_so() + f"| {nhan} | {gia} | mã | {ngay()} |\n")
        vi = "An toàn dữ liệu | Có thu thập hoặc chia sẻ loại dữ liệu bắt buộc khai báo"
        gop = "Nội dung | An toàn dữ liệu - thu thập hoặc chia sẻ loại dữ liệu bắt buộc nào không"
        anh = "Data safety | Does your app collect or share any of the required user data types?"
        mot = "App có thu thập hoặc chia sẻ dữ liệu người dùng không?"
        for k in cong.KENH_DU_LIEU:
            self.ghi("network-egress.json", '{"v": 1, "%s": {"hosts": ["a.tsumind.com"]}}' % k)
            for nhan, gia in ((vi, "`Không`"), (gop, "**Không** (mọi loại)"), (anh, "**No** (đề xuất)"), (mot, "**Không**"),
                              ("Thu thập và chia sẻ dữ liệu | Có thu thập hoặc chia sẻ dữ liệu không", "Không"), (vi, "_Không_"), (vi, "❌ Không"),
                              (vi, "Không có thu thập dữ liệu"), (vi, "Không (app không có thu thập gì)"), ("Tờ khai", "Không thu thập, không chia sẻ dữ liệu; chỉ gọi bản kê")):
                dong(nhan, gia)
                self.lech(k)
            for nhan, gia in ((vi, "`Có`"), (anh, "Yes"), (mot, "Không chia sẻ; có thu thập vị trí gần đúng"),
                              ("Nội dung ứng dụng > An toàn dữ liệu | Có thu thập hoặc chia sẻ dữ liệu người dùng", "Có"),
                              (vi, "Có | Không thu thập dữ liệu vị trí chính xác")):
                dong(nhan, gia)
                f = self.r / "docs/store/google-play.md"  # dòng riêng từng loại dữ liệu không phải câu hỏi chung
                f.write_text(f.read_text(encoding="utf-8") + "| An toàn dữ liệu > Danh bạ | Có thu thập hoặc chia sẻ dữ liệu danh bạ | `Không` | mã | x |\n"
                             "| ATDL | Có thu thập hoặc chia sẻ dữ liệu danh bạ | `Không` | mã | x |\n| ATDL | Có thu thập dữ liệu vị trí chính xác | Không | mã | x |\n"
                             "| ATDL | Yêu cầu xoá dữ liệu đã thu thập | Không | mã | x |\n| Danh bạ | Thu thập hoặc chia sẻ dữ liệu này | `Không` | mã | x |\n| IARC | Chia sẻ vị trí | `Không` | mã | x |\n", encoding="utf-8")
                self.assertEqual(self.chay()[0], 0, nhan)
            for nhan, gia in (("ATDL | Dữ liệu thu thập có mã hoá khi truyền", "Có"), (vi, "xem ghi chú")):
                dong(nhan, gia)
                self.lech("không thấy câu trả lời")
        dong(vi, "Có")
        self.ghi("docs/store/IDENTITY.md", "Gói `com.tsumind.thu`.\n\n| Mục | Khai |\n| --- | --- |\n| Tờ khai dữ liệu | Không thu thập, không chia sẻ dữ liệu; x |\n")
        self.lech("IDENTITY.md:5")
        dong(vi, "`Không`")
        for m in ('{"v": 1, "update_hosts": ["tsumind.com"]}', '{"map_tiles": null}'):
            self.ghi("network-egress.json", m)
            self.assertEqual(self.chay()[0], 0, m)
        self.ghi("network-egress.json", '{"v": 1, "rewarded_ads": {"dir": "app-quoc-te"}}')  # bản Việt Nam khai "Không" đúng, bản quốc tế phải "Có"
        (self.r / "docs/store/IDENTITY.md").write_text("Gói `com.tsumind.thu`.\n", encoding="utf-8")
        self.lech("rewarded_ads")
        f = self.r / "docs/store/google-play.md"
        f.write_text(f.read_text(encoding="utf-8") + f"| Bản quốc tế, {vi} | Có | mã | {ngay()} |\n", encoding="utf-8")
        self.assertEqual(self.chay()[0], 0, "rewarded_ads")
        for m in ("{", "[]"):
            self.ghi("network-egress.json", m)
            self.lech("network-egress.json: không đọc được")


if __name__ == "__main__":
    unittest.main()
