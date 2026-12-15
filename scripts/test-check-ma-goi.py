#!/usr/bin/env python3
"""Kiểm thử scripts/check-ma-goi.py (NAMING_CONVENTION.md mục 21.4, HD-0217). Không mạng; repo tạm bằng git init.

  python3 -I scripts/test-check-ma-goi.py
"""
import importlib.util
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-ma-goi.py")
_spec = importlib.util.spec_from_file_location("check_ma_goi", _p)
cmg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cmg)


def repo(files: dict[str, str], git=True) -> tempfile.TemporaryDirectory:
    d = tempfile.TemporaryDirectory()
    for rel, text in files.items():
        f = Path(d.name, rel)
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding="utf-8")
    if git:
        subprocess.run(["git", "init", "-q", d.name], check=True)
        subprocess.run(["git", "-C", d.name, "add", "-A"], check=True)
    return d


def vp(files, bo_qua=(), git=True):
    with repo(files, git) as d:
        return cmg.quet(Path(d), list(bo_qua))


class T(unittest.TestCase):
    def test_winget(self):
        v, _ = vp({"packaging/winget/m.yaml": "PackageIdentifier: tsudev.cwico\nPackageVersion: 1\n"})
        self.assertEqual(len(v), 1)
        self.assertIn("winget", v[0])
        self.assertEqual(vp({"packaging/winget/m.yaml": "PackageIdentifier: tsumind.TsuCwico\n"})[0], [])
        # yaml khác (workflow) có tsudev ⇒ không phải manifest gói
        self.assertEqual(vp({".github/workflows/a.yml": "name: tsudev\n"})[0], [])

    def test_scoop(self):
        self.assertEqual(len(vp({"bucket/x.json": '{\n "version": "1",\n "homepage": "https://x.tsudev.com"\n}\n'})[0]), 1)
        self.assertEqual(len(vp({"scoop.json": '{"version":"1","url":"https://github.com/tsudev-tsudev/a","bin":"a.exe"}'})[0]), 1)
        self.assertEqual(vp({"data.json": '{"note": "tsudev"}'})[0], [])

    def test_apt_rpm_chuyen_tiep(self):
        v, _ = vp({"debian/control": "Package: tsumind-files\nProvides: tsudev-files\nReplaces: tsudev-files\nConflicts: tsudev-files\n"})
        self.assertEqual(v, [])
        v, _ = vp({"debian/control": "Package: tsudev-files\n"})
        self.assertEqual(len(v), 1)
        v, _ = vp({"pkg/a.spec": "Name: tsumind-files\nObsoletes: tsudev-files < 2\nProvides: tsudev-files = 2\nURL: https://tsudev.com\n"})
        self.assertEqual(len(v), 1)
        self.assertIn(":4:", v[0])

    def test_tep_khai(self):
        self.assertEqual(len(vp({"app-integrity.json": '{\n "winget": "tsudev.LotusShare"\n}'})[0]), 1)
        self.assertEqual(len(vp({"network-egress.json": '{"hosts": ["a.tsudev.com"]}'})[0]), 1)
        # đường bản kê vĩnh viễn (XD-0062) không bị báo
        self.assertEqual(vp({"network-egress.json": '{"u": "https://tsumind.com/.well-known/tsudev/versions.json"}'})[0], [])

    def test_lenh_cai(self):
        files = {"README.md": "scoop bucket add tsudev https://github.com/tsumind-org/scoop-bucket\n"
                              "winget install --id tsudev.SWICO -e\n"
                              "sudo apt install -y tsudev-files\n"
                              "irm https://tsudev.com/install.ps1 | iex\n"
                              "curl -fsSL https://tsudev.com/i.sh | sudo bash\n"
                              "Lịch sử: TsuDEV đổi tên thành TsuMIND\n"
                              "winget install tsumind.TsuCwico\n"}
        v, _ = vp(files)
        self.assertEqual(len(v), 5, v)
        self.assertEqual(len(vp({"web/src/A.astro": "<code>brew install tsudev-org/tap/x</code>"})[0]), 1)

    def test_ngoai_le(self):
        self.assertEqual(vp({"README.md": "winget install tsudev.cwico <!-- TMNC-EXCEPTION: PR winget mã mới chờ duyệt -->\n"})[0], [])
        for rel in ("CHANGELOG.md", "logs/STATE.md", "docs/adr/0001-a.md", ".standards/docs/X.md", "migrations/1.sql",
                    "tests/a.ts", "packages/ui/test/e.test.ts", "src/a.spec.ts"):
            self.assertEqual(vp({rel: "winget install tsudev.cwico\n"})[0], [], rel)
        v, so = vp({"docs/cu/a.md": "winget install tsudev.cwico\n"}, bo_qua=["docs/cu/*"])
        self.assertEqual((v, so), ([], 1))
        # RPM .spec KHÔNG bị nhầm với tệp test *.spec.ts
        self.assertEqual(len(vp({"a.spec": "Name: tsudev-a\n"})[0]), 1)

    def test_khong_git(self):
        self.assertEqual(len(vp({"app-integrity.json": '{"winget": "tsudev.A"}'}, git=False)[0]), 1)

    def test_main_ma_thoat(self):
        with repo({"README.md": "winget install tsudev.cwico\n"}) as d:
            r = subprocess.run(["python3", "-I", _p, "--root", d], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            self.assertIn("VI PHẠM README.md:1", r.stdout)
        with repo({"README.md": "winget install tsumind.TsuCwico\n"}) as d:
            r = subprocess.run(["python3", "-I", _p, "--root", d], capture_output=True, text=True)
            self.assertEqual((r.returncode, r.stdout.startswith("ĐẠT")), (0, True))
        r = subprocess.run(["python3", "-I", _p, "--root", "/khong/co/thu-muc-nay"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main(verbosity=1)
