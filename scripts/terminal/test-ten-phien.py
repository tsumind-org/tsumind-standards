#!/usr/bin/env python3
"""Kiểm ten-phien trên repo git tạm, không mạng."""
import os
import re
import subprocess
import sys
import tempfile
import unittest

O = os.path.dirname(os.path.abspath(__file__))
LENH = os.path.join(O, "ten-phien")


def noi_dung(tep):
    with open(tep, encoding="utf-8") as f:
        return f.read()


class T(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.d = t.name
        self.moi = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
        self.git("init", "-q")

    def git(self, *a):
        subprocess.run(["git", "-C", self.d, *a], check=True, env=self.moi, capture_output=True)

    def dat(self, may, url):
        self.git("config", "tsumind.may", may)
        self.git("config", "remote.origin.url", url)

    def chay(self, *a):
        r = subprocess.run([sys.executable, LENH, *a], cwd=self.d, env=self.moi, capture_output=True, encoding="utf-8")
        return r.returncode, r.stdout.strip()

    def test_ten(self):
        for may, url, a, mong in (
            ("dell", "https://github.com/tsumind-org/tsumind-standards.git", ["dieu-phoi"], "Điều phối TsuMIND DELL"),
            ("vp", "git@github.com:xanuicam/ubnd.git", ["dieu-phoi"], "Điều phối UBND DEV"),
            ("asus", "https://github.com/xanuicam/ubnd", ["thi-cong", "TK1E"], "Thi công UBND ASUS TK1E"),
            ("lm", "https://github.com/TsuGameLabs/game-kit.git", ["ra-soat"], "Rà soát game-kit LM"),
        ):
            self.dat(may, url)
            self.assertEqual(self.chay(*a), (0, mong))

    def test_dang_remote(self):
        for url in ("git@github.com:/a/b.git", "github-phu:a/b.git", "HTTPS://github.com/a/b", "http://github.com/a/b.git", "git://github.com/a/b.git",
                    "ssh://git@github.com:22/a/b.git", "https://ten:gia@github.com/a/b.git"):
            self.dat("dell", url)
            self.assertEqual(self.chay("thi-cong"), (0, "Thi công b DELL"), url)

    def test_loi_mo(self):
        self.dat("asus", "https://github.com/tsumind-org/tsumind.git")
        ma, ra = self.chay("thi-cong", "W1", "--mo", "64")
        self.assertEqual(ma, 0)
        for x in ("`Thi công Website TsuMIND ASUS W1`", "tsu-kenh doc 64 --het", "logs/state/asus.md", "không thêm quyền", "tsu-phoi xem", "hỏi nơi giao", "trả lời `đã nhận`", "không chạy `tsu-phoi nhan`", "hooks/kiem-mot-may.py", "origin/main"):
            self.assertIn(x, ra)
        ma, ra = self.chay("thi-cong", "--mo")
        self.assertEqual(ma, 0)
        self.assertNotIn("tsu-kenh doc", ra)
        ra = self.chay("ra-soat", "--mo", "64")[1]
        self.assertIn("không sửa tệp", ra)
        self.assertNotIn("4. Nhận vùng", ra)
        self.dat("asus", "https://github.com/xanuicam/ubnd.git")
        ra = self.chay("thi-cong", "--mo", "63")[1]
        self.assertIn("./agents.sh dp", ra)
        self.assertNotIn("tsu-phoi", ra)
        self.assertIn("ghi trong `AGENTS.md`", ra)
        self.assertNotIn("logs/", ra)  # repo này không có logs/STATE.md
        for a in (["--mo"], ["thi-cong", "--mo", ""], ["thi-cong", "--mo", "0"], ["thi-cong", "--mo", "$(id)"], ["thi-cong", "--mo", "1", "2"], ["thi-cong", "--mo", "1\n"]):
            self.assertEqual(self.chay(*a), (2, ""), a)

    def test_nhac_tmux(self):
        self.dat("dell", "https://github.com/a/b.git")
        for vai, tmux, nhac in (("dieu-phoi", "", True), ("dieu-phoi", "/tmp/x,1,0", False), ("thi-cong", "", False)):
            r = subprocess.run([sys.executable, LENH, vai], cwd=self.d, env={**self.moi, "TMUX": tmux}, capture_output=True, encoding="utf-8")
            self.assertEqual((r.returncode, "ADR-0068" in r.stderr), (0, nhac), (vai, tmux))

    def test_tu_choi(self):
        self.dat("dell", "https://github.com/a/b.git")
        for a in ([], ["sep"], ["thi-cong", "x y"], ["thi-cong", "$(id)"], ["thi-cong", "A", "B"]):
            self.assertEqual(self.chay(*a), (2, ""), a)
        self.git("config", "tsumind.may", "may-la")
        self.assertEqual(self.chay("dieu-phoi"), (2, ""))
        for url in ("/tmp", "../x/y", "/home/u/a/b", "C:/a/b", "file:///a/b", "file:/a/b", "https:/a/b", "https://github.com/a/b\x1b[1m", b"https://github.com/a/b\xff", "github.com:x/a/b", "https://github.com/a/..", "https://github.com/a/-rf",
                    "https://github.com/a/.git", "https://github.com/a/$(id)"):
            self.dat("dell", url)
            self.assertEqual(self.chay("dieu-phoi"), (2, ""), url)

    def test_locale_ascii(self):
        self.dat("dell", "https://github.com/TSUMIND-ORG/Tsumind-Standards.git")
        self.moi.update(LC_ALL="C", PYTHONUTF8="0", PYTHONCOERCECLOCALE="0")
        self.assertEqual(self.chay("dieu-phoi"), (0, "Điều phối TsuMIND DELL"))

    def test_nhan_khop_cac_cong_cu(self):
        def doc(tep, ten):
            return re.search(rf"^{ten} = (.+)$", noi_dung(os.path.join(O, "..", tep)), re.M)[1]
        ten = noi_dung(LENH)
        nhan = set(re.findall(r'"(\w+)"', doc("tsu-kenh.py", "MAY")))
        self.assertEqual(set(re.findall(r'"(\w+)":', re.search(r"^MAY = (.+)$", ten, re.M)[1])), nhan)
        self.assertEqual(re.search(r"^MAY_THEO_TEN = (.+)$", ten, re.M)[1], doc("tsu-kenh.py", "MAY_THEO_TEN"))


if __name__ == "__main__":
    unittest.main()
