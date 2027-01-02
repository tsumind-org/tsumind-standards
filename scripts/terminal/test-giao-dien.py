#!/usr/bin/env python3
"""Kiểm thử giao-dien.py trên thư mục tạm, không đụng ~/.bashrc hay Windows Terminal thật."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LENH = Path(__file__).resolve().parent / "giao-dien.py"
CU = {"colorScheme": "One Half Dark", "font": {"face": "JetBrainsMono NF", "size": 11}}


class GiaoDien(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.t = Path(t.name)
        for d in ("nha", "bin"):
            (self.t / d).mkdir()
        self.wt = self.t / "c/Users/u/AppData/Local/Packages/Microsoft.WindowsTerminal_x/LocalState/settings.json"
        self.wt.parent.mkdir(parents=True)
        self.bashrc = self.t / "nha/.bashrc"
        self.bashrc.write_text("# cũ\n")
        # đúng thứ tự của Ubuntu: nạp .bashrc trước, thêm ~/.local/bin sau
        (self.t / "nha/.profile").write_text('. "$HOME/.bashrc"\nPATH="$HOME/.local/bin:$PATH"\n')
        self.dat(self.wt, {})

    def dat(self, tep, goc):
        tep.write_text(json.dumps({"actions": [{"keys": "ctrl+c"}], "profiles": {"defaults": goc, "list": []}}))

    def sao(self, goc, gio="20270102-010000"):
        self.dat(self.wt.with_name("settings.json.bak-" + gio), goc)

    def goc(self):
        return json.loads(self.wt.read_text())["profiles"]["defaults"]

    def kieu(self, nd=None):
        p = self.t / "nha/.config/starship.toml"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes((LENH.parent / "starship.toml").read_bytes() if nd is None else nd)
        return p

    def co_starship(self):
        p = self.t / "nha/.local/bin/starship"
        p.parent.mkdir(parents=True)
        p.write_text("#!/bin/sh\necho 'starship_precmd() { :; }'\n")
        p.chmod(0o755)

    def chay(self, *a):
        r = subprocess.run([sys.executable, "-I", str(LENH), *a], capture_output=True, text=True,
                           env={"TSU_NHA": str(self.t / "nha"), "TSU_O_C": str(self.t / "c"), "PATH": str(self.t / "bin")})
        return r.returncode, r.stdout + r.stderr

    def test_kiem_chi_doc(self):
        cu = self.wt.read_bytes(), self.bashrc.read_bytes()
        ma, ra = self.chay("--kiem")
        self.assertEqual((ma, ra.count("THIẾU")), (1, 3), ra)
        self.assertEqual(cu, (self.wt.read_bytes(), self.bashrc.read_bytes()))

    def test_ghi_khong_dung_cua_so(self):
        self.co_starship()
        self.dat(self.wt, {"colorScheme": "Campbell", "font": {"size": 14}, "opacity": 90})
        cu = self.wt.read_bytes()
        self.assertEqual(self.chay("--kiem")[0], 1)
        self.assertEqual(self.chay("--ghi")[0], 0)
        self.assertEqual(self.chay("--kiem"), (0, ""))
        nd = self.bashrc.read_text()
        self.assertEqual(self.chay("--ghi"), (0, ""))  # lần hai không ghi gì thêm
        self.assertEqual(self.bashrc.read_text(), nd)
        self.assertEqual(subprocess.run(["bash", "-n", str(self.bashrc)]).returncode, 0)
        self.assertEqual(self.wt.read_bytes(), cu)
        self.assertEqual(len(list(self.wt.parent.iterdir())), 1)

    def test_hoan_ve_trong(self):
        self.sao({})
        self.dat(self.wt, {**CU, "opacity": 90})  # opacity đặt sau bản sao lưu: phải giữ
        self.assertEqual(self.chay("--hoan-mau")[0], 0)
        self.assertEqual(self.goc(), {"opacity": 90})
        self.assertEqual(json.loads(self.wt.read_text())["actions"], [{"keys": "ctrl+c"}])
        nd = self.wt.read_bytes()
        self.assertEqual(self.chay("--hoan-mau")[0], 0)
        self.assertEqual(self.wt.read_bytes(), nd)

    def test_hoan_ve_gia_tri_cu_nhat(self):
        self.sao({"colorScheme": "Campbell", "font": {"weight": "bold", "size": 9}})
        self.sao(CU, "20270102-020000")
        self.dat(self.wt, {"colorScheme": CU["colorScheme"], "font": {"weight": "bold", **CU["font"]}})
        self.chay("--hoan-mau")
        self.assertEqual(self.goc(), {"colorScheme": "Campbell", "font": {"weight": "bold", "size": 9}})

    def test_nguoi_dung_da_doi_thi_giu(self):
        self.sao({})
        self.dat(self.wt, {"colorScheme": "Tango Dark", "font": {"face": "Consolas", "size": 11}})
        self.chay("--hoan-mau")
        self.assertEqual(self.goc(), {"colorScheme": "Tango Dark", "font": {"face": "Consolas"}})

    def test_von_da_chon_mau_do_thi_giu(self):
        self.sao({"colorScheme": "One Half Dark"})
        self.dat(self.wt, CU)
        self.chay("--hoan-mau")
        self.assertEqual(self.goc(), {"colorScheme": "One Half Dark"})

    def test_khong_co_sao_luu_thi_giu(self):
        self.dat(self.wt, CU)
        self.dat(self.wt.with_name("settings.json.bak-20261222"), {})  # không phải do lệnh này tạo
        nd = self.wt.read_bytes()
        self.assertEqual(self.chay("--hoan-mau")[0], 0)
        self.assertEqual(self.wt.read_bytes(), nd)

    def test_json_co_chu_thich_thi_khong_dung(self):
        self.sao({})
        self.wt.write_text('{ // chú thích\n "profiles": {}}')
        cu = self.wt.read_bytes()
        ma, ra = self.chay("--hoan-mau")
        self.assertEqual(ma, 1)
        self.assertIn("sửa tay", ra)
        self.assertEqual(self.wt.read_bytes(), cu)

    def test_nua_cap_ky_tu_va_lien_ket(self):
        that = self.t / "that.json"
        that.write_text(json.dumps({"ten": "\ud83d", "profiles": {"defaults": CU, "list": []}}))
        self.dat(self.t / "settings.json.bak-20270102-010000", {})
        self.wt.unlink()
        self.wt.symlink_to(that)
        self.assertEqual(self.chay("--hoan-mau")[0], 0)
        self.assertTrue(self.wt.is_symlink())
        d = json.loads(that.read_text())
        self.assertEqual((d["ten"], d["profiles"]["defaults"]), ("\ud83d", {}))

    def test_dong_nap_cu_duoc_thay(self):
        """Dòng nạp cũ nằm sẵn trong tệp nhưng cửa sổ mới không thấy starship: phải báo THIẾU và thay được."""
        self.co_starship()
        d = {}
        exec("\n".join(x for x in LENH.read_text(encoding="utf-8").splitlines() if x.startswith("NAP_CU = ")), d)
        self.bashrc.write_bytes(b"# tr\xff\n" + d["NAP_CU"].encode() + b"\n# sau\n")
        self.bashrc.chmod(0o600)
        self.assertEqual(self.chay("--kiem")[0], 1)
        self.assertEqual(self.chay("--ghi")[0], 0)
        self.assertEqual(self.chay("--kiem"), (0, ""))
        nd = self.bashrc.read_bytes()
        self.assertEqual(nd.count(b"starship init bash"), 1)
        self.assertTrue(nd.startswith(b"# tr\xff\n") and nd.endswith(b"\n# sau\n"))
        self.assertEqual(self.bashrc.stat().st_mode & 0o777, 0o600)

    def test_kieu_dang_khac_tep_chuan(self):
        """Có starship nhưng kiểu dáng khác thì cửa sổ vẫn không giống máy khác: báo, không tự đè."""
        self.co_starship()
        self.assertEqual(self.chay("--ghi")[0], 0)
        p = self.kieu(b"# sua tay\n")
        for lenh in ("--kiem", "--ghi"):
            ma, ra = self.chay(lenh)
            self.assertEqual(ma, 1)
            self.assertIn("khác tệp chuẩn", ra)
        self.assertEqual(p.read_bytes(), b"# sua tay\n")
        p.unlink()
        self.assertEqual(self.chay("--kiem")[0], 1)
        self.assertEqual(self.chay("--ghi")[0], 0)
        self.assertEqual(self.chay("--kiem"), (0, ""))

    def test_khong_nap_bashrc_thi_bao(self):
        self.co_starship()
        (self.t / "nha/.profile").write_text("")
        for _ in range(2):
            ma, ra = self.chay("--ghi")
            self.assertEqual(ma, 1)
            self.assertIn(".profile", ra)
        self.assertEqual(self.bashrc.read_text().count("starship init bash"), 1)

    def test_dong_nap(self):
        self.co_starship()
        self.bashrc.write_text('# eval "$(starship init bash)"\n')
        self.assertEqual(self.chay("--kiem")[0], 1)
        p = self.t / "nha/.config/dev/interactive.sh"
        p.parent.mkdir(parents=True)
        self.kieu()
        p.write_text('PATH="$HOME/.local/bin:$PATH"; eval "$(starship init bash)"\n')
        self.bashrc.write_text('. "$HOME/.config/dev/interactive.sh"\n')
        self.assertEqual(self.chay("--kiem"), (0, ""))

    def test_doi_so_la(self):
        self.assertEqual(self.chay()[0], 2)
        self.assertEqual(self.chay("--xoa")[0], 2)

    def test_mau_khong_dung_ky_tu_rieng_cua_nerd_font(self):
        nd = (LENH.parent / "starship.toml").read_text(encoding="utf-8")
        self.assertFalse([c for c in nd if "\ue000" <= c <= "\uf8ff" or ord(c) >= 0xF0000])

    @unittest.skipUnless(shutil.which("starship"), "máy không có starship")
    def test_dau_nhac_kieu_kali(self):
        d = self.t / "thu"
        d.mkdir()
        moi = {**os.environ, "PWD": str(d), "STARSHIP_CONFIG": str(LENH.parent / "starship.toml"), "STARSHIP_CACHE": str(self.t), "TERM": "xterm"}
        r = subprocess.run(["starship", "prompt"], cwd=d, env=moi, capture_output=True, text=True)
        dong = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", r.stdout).strip("\n").split("\n")
        self.assertEqual(r.stderr, "")
        self.assertRegex(dong[0], r"^┌──\([^()]+㉿[^()]+\)-\[.*thu\]$")
        self.assertEqual(dong[1].rstrip(), "└─$")


if __name__ == "__main__":
    unittest.main()
