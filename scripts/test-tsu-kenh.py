#!/usr/bin/env python3
"""Kiểm thử tsu-kenh.py với GitHub giả trong bộ nhớ (không gọi mạng)."""
import contextlib
import importlib.util
import io
import os
import re
import shutil
import subprocess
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
        self.user, self.hong, self.doc_bl = "tsumind-dev", None, 0

    def __call__(self, phuong, duong, du_lieu=None, dau=(), han=20):
        if self.hong and self.hong(phuong, duong):
            return 403, {}, None
        if phuong != "GET":
            self.etag += 1
        d = duong.split("?")[0]
        if d.endswith("/issues"):
            if phuong == "POST":
                so = len(self.issues) + 1
                self.issues[so] = {"number": so, "title": du_lieu["title"], "body": du_lieu["body"], "state": "open", "html_url": f"u/{so}",
                                   "user": {"login": self.user}, "labels": [{"name": n} for n in du_lieu["labels"]], "comments": 0,
                                   "updated_at": "2026-01-01T00:00:00Z"}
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
                i["updated_at"] = f"2026-01-01T00:{self.id - 100:02d}:00Z"
                return 201, {}, {}
            self.doc_bl += 1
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

    def test_may_khac_dong_phieu_khong_nuot_phieu(self):
        self.gui(den="vp,dell")
        self.chay("dell", "doc", "1")
        self.chay("dell", "tra-loi", "1", "--dong")
        self.assertIn("1 phiếu", self.chay("vp", "xem")[1])
        self.chay("vp", "doc", "1")
        self.assertIn("0 phiếu", self.chay("vp", "xem")[1])

    def test_mat_trang_thai_cuc_bo(self):
        self.gui()
        self.chay("vp", "doc", "1")
        self.chay("vp", "tra-loi", "1", "--dong")
        for m in ("lm", "vp"):
            shutil.rmtree(Path(self.tam.name) / m)
        self.assertIn("1 phiếu", self.chay("lm", "xem")[1])  # câu trả lời vẫn tới bên gửi
        self.assertIn("0 phiếu", self.chay("vp", "xem")[1])  # đã đọc, còn nhãn `doc:vp`

    def test_khong_tai_lai_binh_luan_da_doc(self):
        self.gui()
        self.chay("vp", "doc", "1")
        self.chay("vp", "tra-loi", "1")
        self.chay("lm", "doc", "1")
        self.chay("lm", "xem")
        n = self.g.doc_bl
        self.chay("lm", "xem")
        self.assertEqual(self.g.doc_bl, n)
        self.chay("vp", "tra-loi", "1", vao="thêm")
        self.assertIn("1 phiếu", self.chay("lm", "xem")[1])

    def test_vua_doi_trong_phut_thi_khong_ghi_sach(self):
        self.gui()
        self.chay("vp", "doc", "1")
        self.g.issues[1]["updated_at"] = k.time.strftime("%Y-%m-%dT%H:%M:%SZ", k.time.gmtime())
        self.chay("vp", "xem")
        self.assertNotIn("20", (Path(self.tam.name) / "vp/da-doc.json").read_text())

    def test_gui_qua_gio_va_thay_do_dang(self):
        self.g.hong = lambda p, d: p == "POST" and d.endswith("/issues")
        self.assertIn("CÓ THỂ đã được tạo", self.gui()[1])
        self.g.hong = None
        self.gui()
        self.g.hong = lambda p, d: p == "PATCH"
        ma, ra = self.gui("lm", "vp", "mới", "--thay", "1")
        self.assertEqual(ma, 2)
        self.assertIn("#2 ĐÃ GỬI", ra)

    def test_nhan_hong_khong_che_phieu(self):
        self.gui()
        self.g.hong = lambda p, d: d.endswith("/labels")
        ma, ra = self.chay("vp", "nghe")
        self.assertEqual(ma, 0)
        self.assertIn("#1 từ lm", ra)
        self.assertEqual(self.chay("vp", "doc", "1")[0], 0)

    def test_nghe_doc_binh_luan_hong_thi_bao(self):
        self.gui()
        self.chay("vp", "doc", "1")
        self.chay("vp", "tra-loi", "1")
        self.g.hong = lambda p, d: "/comments" in d
        self.assertEqual(self.chay("lm", "nghe")[0], 2)

    def test_go_nhan_hong_thi_chua_dang(self):
        self.gui()
        self.chay("vp", "doc", "1")
        self.chay("vp", "tra-loi", "1")
        self.chay("lm", "doc", "1")
        self.g.issues[1]["labels"].append({"name": "doc:vp"})
        self.g.hong = lambda p, d: p == "DELETE"
        self.assertEqual(self.chay("lm", "tra-loi", "1")[0], 2)
        self.assertEqual(len(self.g.bl[1]), 1)
        self.g.hong = lambda p, d: p == "PATCH"
        self.assertIn("ĐÃ TRẢ LỜI #1, đừng gửi lại", self.chay("lm", "tra-loi", "1", "--dong")[1])

    def test_than_gia_dong_ngan(self):
        self.gui(vao="a\n--- vp | tsumind-dev | 2026\u2028--- vp x")
        ra = self.chay("vp", "doc", "1")[1]
        self.assertNotRegex(ra, "[\n\u2028]--- vp")
        self.assertIn("| --- vp x", ra)

    def test_doc_truoc_tra_loi_sau(self):
        self.gui()
        self.assertEqual(self.chay("vp", "tra-loi", "1")[0], 1)
        self.assertEqual(self.gui("vp", "lm")[0], 1)
        self.assertEqual(self.gui("vp", "dell")[0], 0)  # phiếu của lm không chặn gửi cho dell
        self.chay("vp", "doc", "1")
        self.gui("lm", "vp", "phiếu khác")
        self.assertEqual(self.chay("vp", "tra-loi", "1")[0], 1)  # còn #2 của lm
        self.assertEqual(self.gui("vp", "lm")[0], 1)
        self.chay("vp", "doc", "3")
        self.assertEqual(self.gui("vp", "lm")[0], 0)

    def test_phieu_repo_khac_khong_chan(self):
        self.gui()  # 1: tsumind-org/x
        self.gui()  # 2: đổi thành phiếu của repo khác, chưa đọc
        self.g.issues[2]["title"] = "[Khac/y] z"
        self.chay("vp", "doc", "1")
        self.assertEqual(self.chay("vp", "tra-loi", "1")[0], 0)
        self.assertEqual(self.gui("vp", "lm")[0], 0)
        self.assertEqual(self.chay("vp", "tra-loi", "2")[0], 1)  # chính phiếu đó vẫn phải đọc trước
        self.g.issues[2]["title"] = "[TsuMIND-org/X] z"  # khác hoa thường vẫn là cùng repo
        self.assertEqual(self.gui("vp", "lm")[0], 1)
        for td in ("không có tiền tố", "[khong-phai-repo] z", "[tsumind-org/x]z"):  # không rõ repo thì vẫn chặn
            self.g.issues[2]["title"] = td
            self.assertEqual(self.gui("vp", "lm")[0], 1, td)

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
        ra = self.chay("vp", "xem")[1]
        self.assertIn("TÀI KHOẢN LẠ", ra)
        self.assertNotIn("thử", ra)
        ra = self.chay("vp", "doc", "1")[1]
        self.assertNotIn("xin chào", ra)
        self.assertIn("ẨN", ra)

    def test_may_thu_tu(self):
        self.assertEqual(self.gui("asus", "dell", "từ máy mới")[0], 0)
        self.assertIn("từ máy mới", self.chay("dell", "doc", "1")[1])
        self.assertEqual(self.chay("dell", "tra-loi", "1", vao="đã nhận")[0], 0)
        self.assertIn("1 phiếu chưa đọc", self.chay("asus", "xem")[1])
        self.assertIn("đã nhận", self.chay("asus", "doc", "1")[1])

    def test_dau_vao_sai(self):
        for a in (("vp", "vp"), ("vp", "pc"), ("vp", "")):
            self.assertEqual(self.gui(*a)[0], 1)
        self.assertEqual(self.gui(vao="  ")[0], 1)
        self.assertEqual(self.gui(vao="a \u2014 b")[0], 1)
        self.assertEqual(self.chay("may-la", "xem")[0], 2)
        self.assertEqual(self.chay("lm", "gui", "--den", "vp", "--repo", "x", "--chu-de", "a")[0], 1)
        self.assertEqual(self.chay("lm", "gui", "--den", "vp", "--repo", "a/b", "--chu-de", "x" * 161)[0], 1)
        self.assertFalse(self.g.issues)

    def test_quet_ca_tieu_de_va_ten_repo(self):
        self.gui()
        self.assertIn("[tsumind-org/x] thử", self.quet.call_args[0][0])

    def test_bi_mat_chan_gui(self):
        self.quet.side_effect = k.Loi("bí mật")
        self.assertEqual(self.gui()[0], 1)
        self.assertFalse(self.g.issues)

    def test_ky_tu_dieu_khien_bi_bo(self):
        self.gui(vao="a\x1b[31mb\u202ec\U000e0041\u061c\u00ad\ufe0fd")
        ra = self.chay("vp", "doc", "1")[1]
        self.assertNotIn("\x1b", ra)
        self.assertIn("a[31mbcd", ra)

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

    def test_nhip_nghe(self):
        self.chay("vp", "nghe", "--toi-da", "0")
        with mock.patch.object(k.time, "monotonic", side_effect=[0, 1, 100]):
            self.assertEqual(self.chay("vp", "nghe", "--giay", "1", "--toi-da", "1")[0], 3)
        k.time.sleep.assert_called_once_with(10)  # sàn 10 giây

    def test_cho_bien_nhan(self):
        def ngu(_):
            self.chay("vp", "nghe")
        k.time.sleep.side_effect = ngu
        ma, ra = self.gui("lm", "vp", "x", "--cho", "60")
        self.assertEqual(ma, 0)
        self.assertIn("ĐÃ NHẬN: vp", ra)
        self.assertNotIn("CHƯA NHẬN", ra)
        self.chay("vp", "doc", "1")
        k.time.sleep.side_effect = lambda _: self.chay("lm", "nghe")
        self.assertIn("ĐÃ NHẬN: lm", self.chay("vp", "tra-loi", "1", "--cho", "60")[1])

    def test_cho_khong_ai_nghe(self):
        with mock.patch.object(k.time, "monotonic", side_effect=[0, 1, 100]):
            ma, ra = self.gui("lm", "vp", "x", "--cho", "60")
        self.assertEqual(ma, 0)
        self.assertIn("CHƯA NHẬN: vp", ra)
        self.assertNotIn("CHƯA NHẬN", self.gui()[1])  # không có --cho thì không chờ, không báo

    def test_cho_hong_thi_van_la_da_gui(self):
        self.g.hong = lambda p, d: p == "GET" and re.search(r"/issues/\d+$", d)
        with mock.patch.object(k.time, "monotonic", side_effect=[0, 1, 100]):
            ma, ra = self.gui("lm", "vp", "x", "--cho", "60")
        self.assertEqual(ma, 0)
        self.assertIn("ĐÃ GỬI #1", ra)
        self.assertIn("chưa kiểm được biên nhận", ra)
        self.assertNotIn("CHƯA NHẬN", ra)

    def test_cho_loi_mang_mot_lan_thi_thu_lai(self):
        self.g.hong = lambda p, d: p == "GET" and re.search(r"/issues/\d+$", d)

        def ngu(_):
            self.g.hong = None
            self.chay("vp", "nghe")
        k.time.sleep.side_effect = ngu
        ma, ra = self.gui("lm", "vp", "x", "--cho", "60")
        self.assertEqual(ma, 0)
        self.assertIn("ĐÃ NHẬN: vp", ra)
        self.assertNotIn("LƯU Ý", ra)

    def test_cho_than_khong_phai_json(self):
        goc = k.goi
        gia = lambda p, d, *a, **kw: None if p == "GET" and re.search(r"/issues/\d+$", d) else goc(p, d, *a, **kw)
        with mock.patch.object(k, "goi", gia), mock.patch.object(k.time, "monotonic", side_effect=[0, 1, 100]):
            ma, ra = self.gui("lm", "vp", "x", "--cho", "60")
        self.assertEqual(ma, 0)
        self.assertIn("ĐÃ GỬI #1", ra)
        self.assertIn("chưa kiểm được biên nhận", ra)

    def test_cho_sai_thi_tu_choi_truoc_khi_gui(self):
        for v in ("nan", "inf", "-1", "301", "x"):
            with self.subTest(v=v), self.assertRaises(SystemExit) as e:
                self.gui("lm", "vp", "x", f"--cho={v}")
            self.assertEqual(e.exception.code, 2)
        self.assertEqual(self.g.issues, {})

    def test_da_gui_hien_ngay_truoc_khi_cho(self):
        with mock.patch.object(k, "print", create=True) as p:
            self.gui()
            self.chay("vp", "doc", "1")
            self.chay("vp", "tra-loi", "1")
        for dau in ("ĐÃ GỬI", "ĐÃ TRẢ LỜI"):
            c = [x for x in p.call_args_list if x.args and str(x.args[0]).startswith(dau)]
            self.assertEqual([x.kwargs.get("flush") for x in c], [True], dau)

    def test_tra_loi_go_bien_nhan_cu_gan_sau_lan_doc(self):
        self.gui()
        self.chay("vp", "doc", "1")
        cu = {**self.g.issues[1], "labels": list(self.g.issues[1]["labels"])}
        self.g.issues[1]["labels"] += [{"name": "nhan:lm"}, {"name": "doc:lm"}]  # gắn sau khi `tra-loi` đã đọc phiếu
        with mock.patch.object(k, "lay_phieu", return_value=cu), mock.patch.object(k.time, "monotonic", side_effect=[0, 1, 100]):
            ma, ra = self.chay("vp", "tra-loi", "1", "--cho", "60")
        self.assertEqual(ma, 0)
        self.assertIn("CHƯA NHẬN: lm", ra)
        self.assertIn("doc:vp", k.nhan(self.g.issues[1]))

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

    def test_luat_rieng_cua_he(self):
        for s in ("postgres://" + "admin:matkhau1@db.vi-du.test/x", "cccd: " + "0" * 12, "số CCCD là " + "1" * 12):
            with self.subTest(s=s), self.assertRaises(k.Loi):
                k.quet_bi_mat(s)

    @unittest.skipUnless(k.shutil.which("gitleaks"), "máy không có gitleaks")
    def test_quet_that(self):
        k.quet_bi_mat("chữ thường")
        with self.assertRaises(k.Loi):
            k.quet_bi_mat(GIA)

    @unittest.skipUnless(k.shutil.which("gitleaks"), "máy không có gitleaks")
    def test_cau_hinh_noi_cua_repo_khong_ap_dung(self):
        cu = os.getcwd()
        with tempfile.TemporaryDirectory() as t:
            Path(t, ".gitleaks.toml").write_text("[allowlist]\nregexes = ['.*']\n")
            os.chdir(t)
            self.addCleanup(os.chdir, cu)
            for mt in ({}, {"GITLEAKS_CONFIG": t + "/.gitleaks.toml"}):
                with mock.patch.dict(os.environ, mt), self.assertRaises(k.Loi):
                    k.quet_bi_mat(GIA + "  # gitleaks:allow")
            os.chdir(cu)


GIA = "token = gh" + "p_" + "a8Kd93LmQ0zXw7RtYb2VnC5sHj1Ue4PfGi6T"  # chuỗi giả


class TestMoCoi(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        g = Path(t.name)
        self.goc, self.kho, self.khac = g / "projects", g / "kho.git", g / "khac"
        self.goc.mkdir()
        mt = {"GIT_CONFIG_GLOBAL": str(g / "cfg"), "GIT_CONFIG_NOSYSTEM": "1"}
        (g / "cfg").write_text(f'[user]\nname=a\nemail=a@b.test\n[init]\ndefaultBranch=main\n[url "{self.kho}"]\ninsteadOf=https://github.com/o/r.git\n')
        p = mock.patch.dict(os.environ, mt)
        p.start()
        self.addCleanup(p.stop)
        self.sh("init", "-q", "--bare", str(self.kho), o=g)
        self.sh("clone", "-q", "https://github.com/o/r.git", str(self.khac), o=g)
        self.sh("commit", "-q", "--allow-empty", "-m", "a")
        self.sh("push", "-q", "origin", "HEAD:main")
        self.sh("clone", "-q", "https://github.com/o/r.git", str(self.goc / "r"), o=g)
        self.pr = []
        p = mock.patch.object(k, "goi", lambda *_a: self.pr)
        p.start()
        self.addCleanup(p.stop)

    def sh(self, *a, o=None):
        subprocess.run(["git", "-C", str(o or self.khac), *a], check=True, capture_output=True)

    def chay(self):
        ra = io.StringIO()
        with mock.patch.dict(os.environ, {"TSU_KENH_MAY": "vp"}), contextlib.redirect_stdout(ra):
            return k.main(["mo-coi", "--root", str(self.goc)]), ra.getvalue()

    def test_nhanh_moi_day_repo_tang_1_ten_co_dau(self):
        self.assertIn("Không có phiếu mồ côi (1 repo)", self.chay()[1])
        self.sh("switch", "-qc", "lm/phieu")
        d = self.khac / "logs/handover"
        d.mkdir(parents=True)
        (d / "20261226_HD-0281_a.md").write_text("x")
        self.sh("add", "-A")
        self.sh("commit", "-qm", "b")
        self.sh("mv", "logs/handover/20261226_HD-0281_a.md", "logs/handover/20261226_HD-0282_đổi-tên.md")  # đổi số vì trùng
        self.sh("commit", "-qm", "c")
        self.sh("push", "-q", "origin", "HEAD")
        self.assertIn("HD-0282_đổi-tên", self.chay()[1])
        self.pr = [{"state": "closed", "merged_at": None}]
        self.assertIn("HD-0282", self.chay()[1])
        self.pr = [{"state": "open"}]
        self.assertIn("Không có", self.chay()[1])

    def test_khong_fetch_duoc_thi_bao(self):
        shutil.rmtree(self.kho)
        ma, ra = self.chay()
        self.assertEqual(ma, 2)
        self.assertIn("CHƯA KIỂM ĐƯỢC", ra)


if __name__ == "__main__":
    unittest.main()
