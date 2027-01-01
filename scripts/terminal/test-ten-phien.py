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
        r = subprocess.run([sys.executable, "-I", LENH, *a], cwd=self.d, env=self.moi, capture_output=True, text=True)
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

    def test_tu_choi(self):
        self.dat("dell", "https://github.com/a/b.git")
        for a in ([], ["sep"], ["thi-cong", "x y"], ["thi-cong", "$(id)"], ["thi-cong", "A", "B"]):
            self.assertEqual(self.chay(*a), (2, ""), a)
        self.git("config", "tsumind.may", "may-la")
        self.assertEqual(self.chay("dieu-phoi"), (2, ""))
        self.dat("dell", "/tmp")
        self.assertEqual(self.chay("dieu-phoi"), (2, ""))

    def test_nhan_khop_cac_cong_cu(self):
        def doc(tep, ten):
            return re.search(rf"^{ten} = (.+)$", noi_dung(os.path.join(O, "..", tep)), re.M)[1]
        ten = noi_dung(LENH)
        nhan = set(re.findall(r'"(\w+)"', doc("tsu-kenh.py", "MAY")))
        self.assertEqual(set(re.findall(r'"(\w+)":', re.search(r"^MAY = (.+)$", ten, re.M)[1])), nhan)
        self.assertEqual(re.search(r"^MAY_THEO_TEN = (.+)$", ten, re.M)[1], doc("tsu-kenh.py", "MAY_THEO_TEN"))


if __name__ == "__main__":
    unittest.main()
