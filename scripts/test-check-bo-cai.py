#!/usr/bin/env python3
"""Kiểm thử check-bo-cai.py trên repo git tạm, và chính các khuôn ở templates/bo-cai/."""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

DAY = Path(__file__).resolve().parent
KHUON = DAY.parent / "templates" / "bo-cai"
ISS = (KHUON / "san-pham.iss").read_text(encoding="utf-8-sig")
HOOK = (KHUON / "tauri-hooks.nsh").read_text(encoding="utf-8-sig")
CAU_HINH = json.loads((KHUON / "tauri-nsis.json").read_text(encoding="utf-8"))
NSI = """!define MUI_ICON "a.ico"
!define MUI_HEADERIMAGE_BITMAP "h.bmp"
!define MUI_WELCOMEFINISHPAGE_BITMAP "s.bmp"
!define MUI_FINISHPAGE_RUN "$INSTDIR\\a.exe"
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
"""


class T(unittest.TestCase):
    def chay(self, tep: dict, *them: str, chu: str = ""):
        with tempfile.TemporaryDirectory() as t:
            for ten, nd in tep.items():
                p = Path(t, ten)
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(nd if isinstance(nd, bytes) else nd.encode("utf-8"))
            subprocess.run(["git", "init", "-q", t], check=True)
            subprocess.run(["git", "-C", t, "add", "-A"], check=True)
            mt = {k: v for k, v in os.environ.items() if k != "GITHUB_REPOSITORY"}
            if chu:
                mt["GITHUB_REPOSITORY"] = f"{chu}/x"
            r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(DAY / "check-bo-cai.py"), "--root", t, *them],
                               capture_output=True, text=True, encoding="utf-8", env=mt)
            return r.returncode, r.stdout + r.stderr

    def loi(self, tep: dict) -> set:
        ma, ra = self.chay(tep)
        khoa = set(re.findall(r"^VI PHẠM '.*?': (\w+):", ra, re.M))
        self.assertEqual(ma, 1 if khoa else 0, ra)
        return khoa

    def test_khuon_dat(self):
        self.assertEqual(self.loi({"a.iss": ISS, "b/hooks.nsh": HOOK, "b/tauri.conf.json": json.dumps(CAU_HINH), "c.nsi": NSI}), set())

    def test_khong_co_bo_cai(self):
        ma, ra = self.chay({"a.txt": "x"})
        self.assertEqual((ma, ra.strip()), (0, "Không có bộ cài Windows"))

    def test_inno_thieu_tung_khoa(self):
        for k in ("SetupIconFile", "WizardImageFile", "WizardSmallImageFile", "UninstallDisplayName", "UninstallDisplayIcon", "WizardStyle",
                  "DisableDirPage", "DisableProgramGroupPage", "DisableReadyPage"):
            with self.subTest(k):
                self.assertEqual(self.loi({"a.iss": re.sub(rf"(?m)^{k}=.*$", f"; {k}=yes", ISS)}), {k})

    def test_inno_khac(self):
        self.assertEqual(self.loi({"a.iss": ISS.replace("DisableWelcomePage=yes", "DisableWelcomePage=no")}), {"DisableWelcomePage"})
        self.assertEqual(self.loi({"a.iss": re.sub(r"(?m)^DisableWelcomePage=.*\n", "", ISS)}), set())  # mặc định của Inno là yes
        self.assertEqual(self.loi({"a.iss": ISS.replace("WizardStyle=modern", "WizardStyle=classic")}), {"WizardStyle"})
        self.assertEqual(self.loi({"a.iss": ISS.replace("WizardStyle=modern", "wizardstyle = modern dynamic")}), set())
        self.assertEqual(self.loi({"a.iss": ISS.replace("postinstall skipifsilent", "postinstall skipifsilent unchecked")}), {"Run"})
        self.assertEqual(self.loi({"a.iss": ISS.replace("nowait postinstall", "nowait")}), {"Run"})
        self.assertEqual(self.loi({"a.iss": ISS.encode("utf-16")}), set())
        self.assertEqual(self.loi({"chung.iss": "#define A 1\n"}), set())  # tệp được #include

    def test_mien_phai_co_ly_do(self):
        co = ISS.replace("[Languages]", "{}LicenseFile=LICENSE\n[Languages]", 1)
        self.assertEqual(self.loi({"a.iss": co.replace("{}LicenseFile", "LicenseFile")}), {"LicenseFile"})
        self.assertEqual(self.loi({"a.iss": co.replace("{}LicenseFile", "; BOCAI-MAY: LicenseFile - x\nLicenseFile")}), {"LicenseFile"})
        ma, ra = self.chay({"a.iss": co.replace("{}LicenseFile", "; BOCAI-MAY: LicenseFile - giấy phép gốc buộc hiện\nLicenseFile")})
        self.assertEqual(ma, 0, ra)
        self.assertIn("LƯU Ý 1 mục được miễn", ra)

    def test_nsi(self):
        self.assertEqual(self.loi({"a.nsi": NSI + "!insertmacro MUI_PAGE_WELCOME\n!insertmacro MUI_PAGE_DIRECTORY\n"}), {"MUI_PAGE_WELCOME", "MUI_PAGE_DIRECTORY"})
        self.assertEqual(self.loi({"a.nsi": NSI.replace("!define MUI_HEADERIMAGE_BITMAP", ";")}), {"MUI_HEADERIMAGE_BITMAP"})

    def test_hook_ngoai_macro(self):
        self.assertEqual(self.loi({"h.nsh": 'Function A\n  Exec "$INSTDIR\\${MAINBINARYNAME}.exe"\nFunctionEnd\n'}), {"MAINBINARYNAME"})
        self.assertEqual(self.loi({"h.nsh": "; ${MAINBINARYNAME}\n!macro NSIS_HOOK_PREINSTALL\n!macroend\n"}), set())

    def test_tauri(self):
        self.assertEqual(self.loi({"tauri.conf.json": json.dumps({"bundle": {"targets": ["nsis"]}})}), {"installerIcon", "headerImage", "sidebarImage", "languages"})
        self.assertEqual(self.loi({"tauri.conf.json": json.dumps({"bundle": {"targets": ["deb"]}}), "tauri.bundle.conf.json": '{"bundle": {"resources": {}}}'}), set())
        self.assertEqual(self.chay({"tauri.conf.json": "{"})[0], 2)

    def test_bo_qua_va_han(self):
        xau = "[Setup]\nAppName=A\n"
        self.assertEqual(self.chay({".standards/a.iss": xau, "templates/bo-cai/b.iss": xau})[0], 0)
        self.assertEqual(self.chay({"a.iss": xau}, "--han", (date.today() + timedelta(1)).strftime("%Y%m%d"))[0], 3)
        self.assertEqual(self.chay({"a.iss": xau}, "--han", date.today().strftime("%Y%m%d"))[0], 1)
        self.assertEqual(self.chay({}, "--han", "abc")[0], 2)
        self.assertEqual(self.chay({"a.iss": xau}, chu="xanuicam")[0], 0)
        self.assertEqual(self.chay({"a.iss": xau}, chu="TsuGameLabs")[0], 1)


if __name__ == "__main__":
    unittest.main()
