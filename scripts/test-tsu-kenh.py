#!/usr/bin/env python3
"""Kiểm thử tsu-kenh.py với GitHub giả trong bộ nhớ (không gọi mạng)."""
import contextlib
import importlib.util
import io
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("tsu_kenh", Path(__file__).with_name("tsu-kenh.py"))
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)


class GitHubGia:
    def __init__(self):
        self.issues, self.bl, self.id, self.etag, self.goi_304 = {}, {}, 100, 0, 0
        self.user = "tsumind-dev"

    def __call__(self, phuong, duong, du_lieu=None, dau=(), han=20):
        if phuong != "GET":
            self.etag += 1
        d = duong.split("?")[0]
        if d.endswith("/issues"):
            if phuong == "POST":
                so = len(self.issues) + 1
                self.issues[so] = {"number": so, "title": du_lieu["title"], "body": du_lieu["body"], "state": "open", "html_url": f"u/{so}",
                                   "user": {"login": self.user}, "labels": [{"name": n} for n in du_lieu["labels"]], "comments": 0}
                self.bl[so] = []
                return 201, {}, self.issues[so]
            if f"If-None-Match: {self.etag}" in dau:
                self.goi_304 += 1
                return 304, {}, None
            return 200, {"etag": str(self.etag)}, [dict(i) for i in self.issues.values() if i["state"] == "open" or "state=all" in duong]
        m = re.search(r"/issues/(\d+)(/.*)?$", d)
        so, duoi = int(m[1]), m[2] or ""
        i = self.issues[so]
        if duoi == "/comments":
            if phuong == "POST":
                self.id += 1
                self.bl[so].append({"id": self.id, "body": du_lieu["body"], "user": {"login": self.user}})
                i["comments"] += 1
                return 201, {}, {}
            return 200, {}, list(self.bl[so])
        if duoi == "/labels":
            i["labels"] = i["labels"] + [{"name": n} for n in du_lieu["labels"] if n not in k.nhan(i)]
            return 200, {}, []
        if duoi.startswith("/labels/"):
            i["labels"] = [n for n in i["labels"] if n["name"] != duoi[8:]]
            return 200, {}, []
        if phuong == "PATCH":
            i.update(du_lieu)
        return 200, {}, dict(i)


class TestKenh(unittest.TestCase):
    def setUp(self):
        self.tam = tempfile.TemporaryDirectory()
        self.addCleanup(self.tam.cleanup)
        self.g = GitHubGia()
        self.quet = mock.Mock()
        for p in (mock.patch.object(k, "gh", self.g), mock.patch.object(k, "quet_bi_mat", self.quet), mock.patch.object(k.time, "sleep")):
            p.start()
            self.addCleanup(p.stop)

    def chay(self, may, *a, vao="nội dung"):
        ra, loi = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, {"TSU_KENH_MAY": may}), mock.patch.object(k, "TT", Path(self.tam.name) / may), \
                mock.patch.object(sys, "stdin", io.StringIO(vao)), contextlib.redirect_stdout(ra), contextlib.redirect_stderr(loi):
            ma = k.main(list(a))
        return ma, ra.getvalue() + loi.getvalue()

    def gui(self, tu="lm", den="vp", vao="xin chào", *them):
        return self.chay(tu, "gui", "--den", den, "--repo", "tsumind-org/x", "--chu-de", "thử", *them, vao=vao)

    def test_gui_doc_tra_loi_dong(self):
        self.assertEqual(self.gui()[0], 0)
        self.assertIn("1 phiếu chưa đọc", self.chay("vp", "xem")[1])
        self.assertIn("0 phiếu", self.chay("dell", "xem")[1])
        self.assertIn("0 phiếu", self.chay("lm", "xem")[1])
        ma, ra = self.chay("vp", "doc", "1")
        self.assertIn("xin chào", ra)
        self.assertIn("không mang uỷ quyền", ra)
        self.assertIn("doc:vp", k.nhan(self.g.issues[1]))
        self.assertIn("0 phiếu", self.chay("vp", "xem")[1])
        self.assertEqual(self.chay("vp", "tra-loi", "1", vao="đã xong")[0], 0)
        self.assertIn("0 phiếu", self.chay("vp", "xem")[1])
        self.assertIn("1 phiếu", self.chay("lm", "xem")[1])
        ra = self.chay("lm", "doc", "1")[1]
        self.assertIn("đã xong", ra)
        self.assertNotIn("xin chào", ra)
        self.assertEqual(self.chay("lm", "tra-loi", "1", "--dong")[0], 0)
        self.assertEqual(self.g.issues[1]["state"], "closed")
        self.assertIn("1 phiếu", self.chay("vp", "xem")[1])  # trả lời kèm đóng vẫn phải tới bên kia

    def test_phieu_dong_khi_chua_doc_thi_bo_qua(self):
        self.gui()
        self.gui("lm", "vp", "mới", "--thay", "1")
        ra = self.chay("vp", "xem")[1]
        self.assertIn("#2", ra)
        self.assertNotIn("#1", ra)

    def test_doc_truoc_tra_loi_sau(self):
        self.gui()
        self.assertEqual(self.chay("vp", "tra-loi", "1")[0], 1)
        self.assertEqual(self.gui("vp", "lm")[0], 1)
        self.assertEqual(self.gui("vp", "dell")[0], 0)  # phiếu của lm không chặn gửi cho dell
        self.chay("vp", "doc", "1")
        self.assertEqual(self.gui("vp", "lm")[0], 0)

    def test_tra_loi_xoa_bien_nhan_may_kia(self):
        self.gui()
        self.chay("vp", "doc", "1")
        self.chay("vp", "tra-loi", "1")
        self.chay("lm", "doc", "1")
        self.chay("lm", "tra-loi", "1")
        self.assertNotIn("doc:vp", k.nhan(self.g.issues[1]))
        self.assertIn("doc:lm", k.nhan(self.g.issues[1]))

    def test_binh_luan_xen_giua_khong_bi_nuot(self):
        self.gui(den="vp,dell")
        for m in ("vp", "dell"):
            self.chay(m, "doc", "1")
        self.chay("dell", "tra-loi", "1", vao="của dell")
        self.assertEqual(self.chay("vp", "tra-loi", "1")[0], 1)
        self.assertIn("của dell", self.chay("vp", "doc", "1")[1])
        self.assertEqual(self.chay("vp", "tra-loi", "1")[0], 0)

    def test_thay_the(self):
        self.gui()
        self.assertEqual(self.gui("dell", "vp", "x", "--thay", "1")[0], 1)
        self.assertEqual(self.gui("lm", "vp", "mới", "--thay", "1")[0], 0)
        self.assertEqual(self.g.issues[1]["state"], "closed")
        self.assertIn("Thay thế: #1", self.g.issues[2]["body"])

    def test_tai_khoan_la_bi_an(self):
        self.g.user = "nguoi-la"
        self.gui()
        self.assertIn("TÀI KHOẢN LẠ", self.chay("vp", "xem")[1])
        ra = self.chay("vp", "doc", "1")[1]
        self.assertNotIn("xin chào", ra)
        self.assertIn("ẨN", ra)

    def test_dau_vao_sai(self):
        for a in (("vp", "vp"), ("vp", "pc"), ("vp", "")):
            self.assertEqual(self.gui(*a)[0], 1)
        self.assertEqual(self.gui(vao="  ")[0], 1)
        self.assertEqual(self.gui(vao="a \u2014 b")[0], 1)
        self.assertEqual(self.chay("may-la", "xem")[0], 2)
        self.assertEqual(self.chay("lm", "gui", "--den", "vp", "--repo", "x", "--chu-de", "a")[0], 1)
        self.assertFalse(self.g.issues)

    def test_bi_mat_chan_gui(self):
        self.quet.side_effect = k.Loi("bí mật")
        self.assertEqual(self.gui()[0], 1)
        self.assertFalse(self.g.issues)

    def test_ky_tu_dieu_khien_bi_bo(self):
        self.gui(vao="a\x1b[31mb\u202ec")
        ra = self.chay("vp", "doc", "1")[1]
        self.assertNotIn("\x1b", ra)
        self.assertNotIn("\u202e", ra)

    def test_nghe(self):
        self.assertEqual(self.chay("vp", "nghe", "--toi-da", "0")[0], 3)
        self.gui()
        ma, ra = self.chay("vp", "nghe")
        self.assertEqual(ma, 0)
        self.assertIn("#1 từ lm", ra)
        self.assertIn("nhan:vp", k.nhan(self.g.issues[1]))
        self.chay("vp", "doc", "1")
        lan = [0]

        def ngu(_):
            lan[0] += 1
            if lan[0] == 3:
                self.gui(vao="tới muộn")
        k.time.sleep.side_effect = ngu
        self.assertEqual(self.chay("vp", "nghe")[0], 0)
        self.assertEqual(self.g.goi_304, 2)

    def test_nghe_hong_mang(self):
        with mock.patch.object(k, "gh", side_effect=k.Loi("mạng", 2)):
            self.assertEqual(self.chay("vp", "nghe")[0], 2)
            self.assertEqual(self.chay("vp", "dem"), (2, ""))

    def test_trang_thai_hong_khong_im_lang(self):
        d = Path(self.tam.name) / "vp"
        d.mkdir()
        (d / "da-doc.json").write_text("{hỏng")
        self.assertEqual(self.chay("vp", "xem")[0], 2)

    def test_dem(self):
        self.assertEqual(self.chay("vp", "dem"), (0, ""))
        self.gui()
        ra = self.chay("vp", "dem")[1]
        self.assertIn("1 phiếu chưa đọc", ra)
        self.assertNotIn("thử", ra)


class TestQuet(unittest.TestCase):
    def test_thieu_gitleaks_thi_khong_gui(self):
        with mock.patch.object(k.shutil, "which", return_value=None), self.assertRaises(k.Loi) as e:
            k.quet_bi_mat("x")
        self.assertEqual(e.exception.ma, 2)

    @unittest.skipUnless(k.shutil.which("gitleaks"), "máy không có gitleaks")
    def test_quet_that(self):
        k.quet_bi_mat("chữ thường")
        with self.assertRaises(k.Loi):
            k.quet_bi_mat("token = gh" + "p_" + "a8Kd93LmQ0zXw7RtYb2VnC5sHj1Ue4PfGi6T")


if __name__ == "__main__":
    unittest.main()
