#!/usr/bin/env python3
"""Kiểm thử thay-doi.py trên kho git tạm: gộp song song không xung đột, gom đúng số, cổng PR không bỏ lọt."""
import importlib.util
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

SC = pathlib.Path(__file__).resolve().with_name("thay-doi.py")
MT = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
      "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"}
CHO = "v" + "@BAN_KE@"


class ThayDoi(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        self.g = pathlib.Path(self._t.name)
        self.git("init", "-q", "-b", "main")
        self.viet("VERSION", "1.2.3\n")
        self.viet("CHANGELOG.md", "# CHANGELOG\n\n---\n\n## 1.2.3 - 01/01/2026\n\n- cũ\n")
        self.viet("docs/a.md", "a\n")
        self.luu("goc")

    def git(self, *a, ma=0):
        r = subprocess.run(["git", *a], cwd=self.g, env=MT, capture_output=True, text=True)
        if ma is not None:
            self.assertEqual(r.returncode, ma, r.stdout + r.stderr)
        return r.stdout

    def viet(self, t, s):
        p = self.g / t
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(s, "utf-8")

    def doc(self, t):
        return (self.g / t).read_text("utf-8")

    def luu(self, m):
        self.git("add", "-A")
        self.git("commit", "-qm", m)

    def chay(self, *a, ma=0):
        r = subprocess.run([sys.executable, "-I", str(SC), *a], cwd=self.g, env=MT, capture_output=True, text=True)
        self.assertEqual(r.returncode, ma, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def nhanh(self, ten, muc, tep, chu="- đổi"):
        self.git("switch", "-q", "-c", ten, "main")
        self.viet(tep, "moi %s\n" % CHO)
        self.chay("moi", "--muc", muc, chu)
        self.luu(ten)
        self.chay("kiem", "--goc", "main")

    def test_bon_nhanh_gop_khong_xung_dot_roi_gom(self):
        for i, (may, muc) in enumerate([("dell", "patch"), ("vp", "minor"), ("lm", "patch"), ("asus", "patch")]):
            self.nhanh("%s/feat/viec-%d" % (may, i), muc, "docs/m%d.md" % i, "việc %d" % i)
        self.git("switch", "-q", "main")
        for i, may in enumerate(["dell", "vp", "lm", "asus"]):
            self.git("merge", "-q", "--no-edit", "%s/feat/viec-%d" % (may, i))
        self.viet("docs/00-INDEX.md", "mục lục %s\n" % CHO)
        self.luu("muc luc")
        self.git("switch", "-q", "-c", "ban-ke")
        self.assertIn("1.2.3 -> 1.3.0", self.chay("gom", "--xem"))
        self.assertEqual(self.doc("VERSION"), "1.2.3\n")
        ra = self.chay("gom", "--ghi")
        self.assertIn('--vung "docs/m0.md,docs/m1.md,docs/m2.md,docs/m3.md"', ra)  # mục lục là tệp dùng chung, không nhận riêng
        self.assertEqual(self.doc("docs/00-INDEX.md"), "mục lục v1.3.0\n")
        self.assertEqual(self.doc("VERSION"), "1.3.0\n")
        cl = self.doc("CHANGELOG.md")
        self.assertLess(cl.index("## 1.3.0 - "), cl.index("## 1.2.3 - "))
        for i in range(4):
            self.assertEqual(cl.count("- việc %d" % i), 1)
            self.assertEqual(self.doc("docs/m%d.md" % i), "moi v1.3.0\n")
        self.assertEqual(list((self.g / "changes").glob("*.md")) if (self.g / "changes").exists() else [], [])
        self.luu("phat hanh")
        self.chay("kiem", "--goc", "main")
        self.chay("gom", "--xem", ma=3)

    def test_pr_thieu_mau(self):
        self.git("switch", "-q", "-c", "x")
        self.viet("docs/a.md", "b\n")
        self.luu("x")
        self.assertIn("chưa có mẩu", self.chay("kiem", "--goc", "main", ma=1))

    def test_pr_chi_so_phien_khong_can_mau(self):
        self.git("switch", "-q", "-c", "x")
        self.viet("logs/state/dell.md", "b\n")
        self.luu("x")
        self.chay("kiem", "--goc", "main")

    def test_pr_thuong_sua_so_sach(self):
        self.nhanh("x", "patch", "docs/b.md")
        self.viet("VERSION", "1.2.4\n")
        self.luu("y")
        self.assertIn("còn 1 mẩu", self.chay("kiem", "--goc", "main", ma=1))

    def test_version_khong_tang(self):
        self.git("switch", "-q", "-c", "x")
        self.viet("VERSION", "1.2.2\n")
        self.luu("x")
        self.assertIn("không có mẩu nào để phát hành", self.chay("kiem", "--goc", "main", ma=1))

    def main_co_mau(self, muc="minor"):
        """main có một mẩu chờ, đứng ở nhánh mới `y`."""
        self.nhanh("x", muc, "docs/b.md", "việc x")
        self.git("switch", "-q", "main")
        self.git("merge", "-q", "x")
        self.git("switch", "-q", "-c", "y")

    def test_lach_bang_changelog_va_xoa_mau(self):
        self.main_co_mau()
        self.viet("CHANGELOG.md", self.doc("CHANGELOG.md") + "\n")
        self.git("rm", "-q", "changes/x.md")
        self.viet("scripts/a.sh", "x\n")
        self.luu("y")
        ra = self.chay("kiem", "--goc", "main", ma=1)
        self.assertIn("chưa có mẩu", ra)
        self.assertIn("không được xoá", ra)

    def test_lach_bang_nang_version(self):
        self.main_co_mau()
        self.viet("VERSION", "1.2.4\n")
        self.git("rm", "-q", "changes/x.md")
        self.viet("scripts/a.sh", "x\n")
        self.luu("y")
        ra = self.chay("kiem", "--goc", "main", ma=1)
        for chu in ("phải là 1.3.0", "CHANGELOG.md thiếu", "không kèm thay đổi khác: scripts/a.sh"):
            self.assertIn(chu, ra)

    def test_lach_khi_het_mau(self):
        self.git("switch", "-q", "-c", "y")
        self.viet("CHANGELOG.md", self.doc("CHANGELOG.md").replace("- cũ", "- cu"))
        self.luu("chi sua chu")
        self.chay("kiem", "--goc", "main")
        self.viet("scripts/a.sh", "x\n")
        self.luu("y")
        self.assertIn("chưa có mẩu", self.chay("kiem", "--goc", "main", ma=1))

    def test_phat_hanh_kem_sua_ngam(self):
        self.main_co_mau()
        self.chay("gom", "--ghi")
        self.viet("MANIFEST.sha256", "m\n")
        self.viet("logs/STATE.md", "s\n")
        self.luu("phat hanh")
        self.chay("kiem", "--goc", "main")
        cl = self.doc("CHANGELOG.md")
        for tep, chu, mong in [
                ("docs/b.md", self.doc("docs/b.md") + "thêm\n", "khác: docs/b.md"),
                (".github/workflows/a.yml", "x\n", "khác: .github/workflows/a.yml"),
                ("proposals/a.md", "x\n", "khác: proposals/a.md"),
                ("CHANGELOG.md", cl[:cl.index("## 1.2.3")], "khác kết quả"),
                ("CHANGELOG.md", cl.replace("- cũ", "- cũ\n- bịa"), "khác kết quả"),
                ("CHANGELOG.md", re.sub(r"\d{2}/\d{2}/\d{4}", "31/02/2027", cl, count=1), "ngày hợp lệ"),
                ("CHANGELOG.md", cl.replace("\n## 1.2.3", "- bịa\n\n## 1.2.3"), "khác kết quả")]:
            with self.subTest(tep=tep, mong=mong):
                self.viet(tep, chu)
                self.luu("kem")
                self.assertIn(mong, self.chay("kiem", "--goc", "main", ma=1))
                self.git("reset", "-q", "--hard", "HEAD~1")
        (self.g / "docs/a.md").chmod(0o755)
        self.luu("quyen")
        self.assertIn("không đổi quyền", self.chay("kiem", "--goc", "main", ma=1))

    def test_pr_thuong_sua_manifest_hoac_them_muc(self):
        self.nhanh("x", "patch", "docs/b.md")
        self.viet("MANIFEST.sha256", "m\n")
        self.viet("CHANGELOG.md", "# CHANGELOG\n\n## 1.2.4 - x\n\n## 1.2.3 - 01/01/2026\n\n- cũ\n")
        self.luu("y")
        ra = self.chay("kiem", "--goc", "main", ma=1)
        self.assertIn("MANIFEST", ra)
        self.assertIn("thêm, bớt mục", ra)

    def test_sua_mau_cu_khong_thay_duoc_mau_moi(self):
        self.main_co_mau()
        self.viet("changes/x.md", "muc: patch\n\n- việc x\n")
        self.viet("docs/c.md", "x\n")
        self.luu("y")
        ra = self.chay("kiem", "--goc", "main", ma=1)
        self.assertIn("chưa có mẩu", ra)
        self.assertIn("sửa mẩu đã gộp", ra)

    def test_plan_can_mau(self):
        self.git("switch", "-q", "-c", "x")
        self.viet("docs/PLAN.md", "b\n")
        self.luu("x")
        self.assertIn("docs/PLAN.md", self.chay("kiem", "--goc", "main", ma=1))

    def test_major_moi_tao_phai_dien(self):
        self.git("switch", "-q", "-c", "x")
        self.assertIn("điền các bước", self.chay("moi", "--muc", "major", "phá"))
        self.assertIn("bước cụ thể", self.chay("kiem", ma=1))
        self.viet("changes/x.md", self.doc("changes/x.md").replace("1. ", "1. Chạy lại"))
        self.chay("kiem")

    def test_khoi_ma_va_tieu_de(self):
        self.viet("changes/a.md", "muc: patch\n\n- một\n\n### Thêm\n\n- ba\n\n```bash\n# chú thích\n### sâu\n```\n")
        self.viet("changes/b.md", "muc: patch\n\n- hai\n\n### Thêm\n\n- bốn\n")
        self.luu("x")
        self.chay("gom", "--ghi")
        cl = self.doc("CHANGELOG.md")
        self.assertEqual(cl.count("### Thêm"), 1)
        vt = [cl.index(x) for x in ("- một", "- hai", "### Thêm", "- ba", "### sâu", "- bốn", "## 1.2.3")]
        self.assertEqual(vt, sorted(vt))

    def test_xoa_mau_cua_pr_khac(self):
        self.nhanh("x", "patch", "docs/b.md")
        self.git("switch", "-q", "main")
        self.git("merge", "-q", "x")
        self.nhanh("y", "patch", "docs/c.md")
        self.git("rm", "-q", "changes/x.md")
        self.luu("xoa")
        self.assertIn("không được xoá", self.chay("kiem", "--goc", "main", ma=1))

    def test_ten_co_dau_va_khoang_trang(self):
        self.git("switch", "-q", "-c", "x")
        self.viet("docs/tệp mới.md", "b\n")
        self.luu("x")
        self.assertIn("tệp mới.md", self.chay("kiem", "--goc", "main", ma=1))

    def test_khuon_sai(self):
        for ten, s in [("a.md", "- thiếu mức\n"), ("a.md", "muc: to\n\n- x\n"), ("a.md", "muc: patch\n\nkhông gạch\n"),
                       ("a.md", "muc: patch\n\n## 9.9.9\n- x\n"), ("a.md", "muc: patch\n\n# 9\n- x\n"), ("a.md", "muc: patch\n\n- x\n```\n"),
                       ("a.md", "muc: patch\n\n- x\n```\n## 9\n```\n"), ("a.md", "muc: major\n\n- x ### Hướng dẫn nâng cấp\n"), ("a.md", "muc: major\n\n- x\n"), ("a.txt", "muc: patch\n\n- x\n"),
                       ("a/b.md", "muc: patch\n\n- x\n"), ("a.md", "muc: patch\n\n- a\rb\n"), ("a.md", "muc: patch\n\n- x\n<<<<<<< HEAD\n")]:
            with self.subTest(s=s, ten=ten):
                self.viet("changes/" + ten, s)
                self.chay("kiem", ma=1)
                self.git("clean", "-qfd", "changes")

    def test_major_don_huong_dan_xuong_cuoi(self):
        self.viet("changes/a.md", "muc: major\n\n- phá\n\n### Hướng dẫn nâng cấp\n\n1. làm\n")
        self.viet("changes/b.md", "muc: patch\n\n- nhỏ\n")
        self.luu("x")
        self.chay("gom", "--ghi")
        cl = self.doc("CHANGELOG.md")
        self.assertEqual(self.doc("VERSION"), "2.0.0\n")
        self.assertLess(cl.index("- nhỏ"), cl.index("### Hướng dẫn nâng cấp"))

    def test_cay_ban_thi_khong_ghi(self):
        self.viet("changes/a.md", "muc: patch\n\n- x\n")
        self.luu("x")
        self.viet("docs/a.md", "ban\n")
        self.assertIn("chưa sạch", self.chay("gom", "--ghi", ma=1))
        self.assertEqual(self.doc("VERSION"), "1.2.3\n")

    def test_moi_tren_main(self):
        self.assertIn("tách nhánh", self.chay("moi", "--muc", "patch", "x", ma=1))

    def test_lenh_nhan_vung_bo_tep_khoa(self):
        for t in ("app/uv.lock", "app/b.md"):
            self.viet(t, "x %s\n" % CHO)
        self.viet("changes/a.md", "muc: patch\n\n- x\n")
        self.luu("x")
        lenh = [d for d in self.chay("gom", "--ghi").splitlines() if "tsu-phoi nhan" in d]
        self.assertEqual(len(lenh), 1)
        self.assertIn('"app/b.md"', lenh[0])

    def test_danh_sach_dung_chung_khop_tsu_phoi(self):
        def nap(ten):
            spec = importlib.util.spec_from_file_location(ten.replace("-", "_"), SC.with_name(ten + ".py"))
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            return m

        phoi, td = nap("tsu-phoi"), nap("thay-doi")
        mau = phoi.THEO_THE + phoi.NONG + phoi.TU_DO
        # Mỗi mẫu của tsu-phoi thành tệp ví dụ ở gốc và ở thư mục con; tệp nào tsu-phoi từ chối thì thay-doi phải lọc.
        vi_du = {g.replace("**/", d).replace("**", "x.md") for g in mau for d in ("", "a/b/")}
        for t in sorted(vi_du):
            if phoi.khop(t, mau):
                with self.subTest(tep=t):
                    self.assertTrue(t in td.SO_SACH or t.startswith(td.DUNG_CHUNG) or t.rsplit("/", 1)[-1] in td.TEP_KHOA)


if __name__ == "__main__":
    unittest.main()
