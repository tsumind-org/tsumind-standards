#!/usr/bin/env python3
"""Kiểm thử giao-dien.py trên thư mục tạm, không đụng ~/.bashrc hay Windows Terminal thật."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LENH = Path(__file__).resolve().parent / "giao-dien.py"
DUNG = {"colorScheme": "One Half Dark", "font": {"face": "JetBrainsMono NF", "size": 11}}


class GiaoDien(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.t = Path(t.name)
        for d in ("nha", "bin", "c/Windows/Fonts"):
            (self.t / d).mkdir(parents=True)
        self.wt = self.t / "c/Users/u/AppData/Local/Packages/Microsoft.WindowsTerminal_x/LocalState/settings.json"
        self.wt.parent.mkdir(parents=True)
        self.bashrc = self.t / "nha/.bashrc"
        self.bashrc.write_text("# cũ\n")
        self.dat_wt({})

    def dat_wt(self, goc, ds=()):
        self.wt.write_text(json.dumps({"actions": [{"keys": "ctrl+c"}], "profiles": {"defaults": goc, "list": list(ds)}}))

    def du_phan_mem(self):
        p = self.t / "bin/starship"
        p.write_text("#!/bin/sh\n")
        p.chmod(0o755)
        (self.t / "c/Windows/Fonts/JetBrainsMonoNerdFont-Regular.ttf").write_text("x")

    def chay(self, *a):
        r = subprocess.run([sys.executable, "-I", str(LENH), *a], capture_output=True, text=True,
                           env={"TSU_NHA": str(self.t / "nha"), "TSU_O_C": str(self.t / "c"), "PATH": str(self.t / "bin")})
        return r.returncode, r.stdout + r.stderr

    def test_kiem_chi_doc(self):
        cu = self.wt.read_bytes(), self.bashrc.read_bytes()
        ma, ra = self.chay("--kiem")
        self.assertEqual((ma, ra.count("THIẾU")), (1, 4), ra)
        self.assertEqual(cu, (self.wt.read_bytes(), self.bashrc.read_bytes()))

    def test_ghi_roi_kiem(self):
        self.du_phan_mem()
        self.dat_wt({"font": {"weight": "bold"}, "opacity": 90})
        cu = self.wt.read_bytes()
        self.assertEqual(self.chay("--ghi")[0], 0)
        self.assertEqual(self.chay("--kiem"), (0, ""))
        d = json.loads(self.wt.read_text())
        self.assertEqual(d["profiles"]["defaults"], {"font": {"weight": "bold", **DUNG["font"]}, "opacity": 90, "colorScheme": "One Half Dark"})
        self.assertEqual(d["actions"], [{"keys": "ctrl+c"}])
        sao = list(self.wt.parent.glob("*.bak-*"))
        self.assertEqual([p.read_bytes() for p in sao], [cu])
        nd = self.bashrc.read_text()
        self.assertEqual(self.chay("--ghi"), (0, ""))  # lần hai không ghi gì thêm
        self.assertEqual(self.bashrc.read_text(), nd)
        self.assertEqual(len(list(self.wt.parent.iterdir())), 2)
        self.assertEqual(subprocess.run(["bash", "-n", str(self.bashrc)]).returncode, 0)

    def test_json_co_chu_thich_thi_khong_dung(self):
        self.du_phan_mem()
        self.wt.write_text('{ // chú thích\n "profiles": {}}')
        cu = self.wt.read_bytes()
        ma, ra = self.chay("--ghi")
        self.assertEqual(ma, 1)
        self.assertIn("sửa tay", ra)
        self.assertEqual(self.wt.read_bytes(), cu)

    def test_ho_so_wsl_de_defaults(self):
        self.du_phan_mem()
        self.bashrc.write_text('eval "$(starship init bash)"\n')
        an = {"name": "Cũ", "source": "Windows.Terminal.Wsl", "hidden": True, "colorScheme": "Campbell"}
        self.dat_wt(DUNG, [an, {"name": "cmd", "commandline": "cmd.exe", "colorScheme": "Campbell"}])
        self.assertEqual(self.chay("--kiem"), (0, ""))
        self.dat_wt(DUNG, [{"name": "Ubuntu", "source": "Windows.Terminal.Wsl", "colorScheme": "Campbell"}])
        ma, ra = self.chay("--kiem")
        self.assertEqual(ma, 1)
        self.assertIn("Ubuntu: colorScheme", ra)

    def test_nguon_canonical_va_list_rong(self):
        self.du_phan_mem()
        self.bashrc.write_text('eval "$(starship init bash)"\n')
        self.dat_wt(DUNG, [{"name": "Ubuntu", "source": "CanonicalGroupLimited.Ubuntu_x", "colorScheme": "Campbell"}])
        self.assertIn("Ubuntu: colorScheme", self.chay("--kiem")[1])
        self.wt.write_text(json.dumps({"profiles": {"defaults": DUNG, "list": None}}))
        self.assertEqual(self.chay("--kiem"), (0, ""))

    def test_nua_cap_ky_tu_va_lien_ket(self):
        self.du_phan_mem()
        that = self.t / "that.json"
        that.write_text('{"ten": "\\ud83d", "profiles": {"defaults": {}, "list": []}}')
        self.wt.unlink()
        self.wt.symlink_to(that)
        self.assertEqual(self.chay("--ghi")[0], 0)
        self.assertTrue(self.wt.is_symlink())
        d = json.loads(that.read_text())
        self.assertEqual((d["ten"], d["profiles"]["defaults"]["colorScheme"]), ("\ud83d", "One Half Dark"))

    def test_dong_nap(self):
        self.du_phan_mem()
        self.dat_wt(DUNG)
        self.bashrc.write_text('# eval "$(starship init bash)"\n')
        self.assertEqual(self.chay("--kiem")[0], 1)
        p = self.t / "nha/.config/dev/interactive.sh"
        p.parent.mkdir(parents=True)
        p.write_text('eval "$(starship init bash)"\n')
        self.assertEqual(self.chay("--kiem"), (0, ""))

    def test_doi_so_la(self):
        self.assertEqual(self.chay()[0], 2)
        self.assertEqual(self.chay("--xoa")[0], 2)


if __name__ == "__main__":
    unittest.main()
