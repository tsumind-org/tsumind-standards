#!/usr/bin/env python3
"""Kiểm thử check-bo-cai.py trên repo git tạm, và chính các khuôn ở templates/bo-cai/."""
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import date, timedelta
from pathlib import Path

DAY = Path(__file__).resolve().parent
KHUON = DAY.parent / "templates" / "bo-cai"
ISS = (KHUON / "san-pham.iss").read_text(encoding="utf-8-sig")
HOOK = (KHUON / "tauri-hooks.nsh").read_text(encoding="utf-8-sig")
CAU_HINH = json.loads((KHUON / "tauri-nsis.json").read_text(encoding="utf-8"))
NSI = """!define MUI_ICON "a.ico"
!define MUI_HEADERIMAGE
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
        self.assertEqual(self.loi({"a.iss": ISS, "b/installer/hooks.nsh": HOOK, "b/tauri.conf.json": json.dumps(CAU_HINH), "c.nsi": NSI}), set())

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
        self.assertEqual(self.loi({"a.iss": ISS.replace("WizardStyle=modern", "wizardstyle = dynamic modern")}), set())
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

    def test_inno_them_man(self):
        for k, v in (("InfoBeforeFile", "a.txt"), ("InfoAfterFile", "a.txt"), ("Password", "x"), ("UserInfoPage", "yes"), ("DisableFinishedPage", "yes")):
            with self.subTest(k):
                self.assertEqual(self.loi({"a.iss": ISS.replace("[Languages]", f"{k}={v}\n[Languages]", 1)}), {k})
        self.assertEqual(self.loi({"a.iss": ISS.replace("[Files]", '[Components]\nName: "a"; Description: "A"\n[Files]', 1)}), {"Components"})
        self.assertEqual(self.loi({"a.iss": re.sub(r"(?m)^Name: \"desktopicon\".*\n", "", ISS)}), {"Tasks"})
        self.assertEqual(self.loi({"a.iss": ISS[:ISS.index("[Code]")]}), {"ButtonInstall"})
        # nhánh #else sai cũng bị bắt
        self.assertEqual(self.loi({"a.iss": ISS.replace("DisableDirPage=yes", "#ifdef A\nDisableDirPage=yes\n#else\nDisableDirPage=no\n#endif")}), {"DisableDirPage"})

    def test_inno_khong_co_man_loi_tat(self):
        gon = re.sub(r"(?m)^Name: \"desktopicon\".*\n", "", ISS[:ISS.index("[Code]")])
        self.assertEqual(self.loi({"a.iss": gon.replace("DisableReadyPage=yes", "DisableReadyPage=no")}), set())
        self.assertEqual(self.loi({"a.iss": re.sub(r"(?m)^DisableReadyPage=.*\n", "", gon)}), set())
        nut = ISS[:ISS.index("[Code]")] + "[Code]\nprocedure CurPageChanged(P: Integer);\nbegin\n  WizardForm.NextButton.Caption := 'Cài đặt';\nend;\n"
        self.assertEqual(self.loi({"a.iss": nut}), set())

    def test_tep_xau_khong_treo(self):
        tep = {f"{i}.iss": f'#include "{i + 1}.iss"\n' * 40 for i in range(4)}
        dau = time.monotonic()
        self.loi({**tep, "4.iss": "", "a.nsi": NSI + "\n" * 50000, "b.nsi": NSI + "/*\n" * 50000, "c.nsi": NSI + " \n" * 50000})
        self.assertLess(time.monotonic() - dau, 10)

    def test_inno_nhan_dung_tep(self):
        self.assertEqual(self.loi({"a.iss": "; xem [Setup] ở tệp chính\n[Files]\n"}), set())
        self.assertEqual(self.loi({"a.iss": ISS + "// x\nLicenseFile=a\n"}), set())  # trong [Code]
        dau, cuoi = ISS[:ISS.index("[Code]")], ISS[ISS.index("[Code]"):]
        self.assertEqual(self.loi({"a.iss": dau + '#include "chung\\nut.iss"\n', "chung/nut.iss": cuoi}), set())
        self.assertEqual(self.loi({"a.iss": ISS + '#include "a.iss"\n'}), set())  # tự gọi mình: dừng
        self.assertEqual(self.loi({"build/a.iss": "[Setup]\nAppName=A\n"}) >= {"SetupIconFile"}, True)

    def test_mien_chi_trong_chu_thich(self):
        co = ISS.replace("[Languages]", "LicenseFile=L\nAppComments=BOCAI-MAY: LicenseFile - không phải chú thích\n[Languages]", 1)
        self.assertEqual(self.loi({"a.iss": co}), {"LicenseFile"})

    def test_nsi_them(self):
        self.assertEqual(self.loi({"a.nsi": NSI + "!define MUI_FINISHPAGE_RUN_NOTCHECKED\n"}), {"MUI_FINISHPAGE_RUN_NOTCHECKED"})
        self.assertEqual(self.loi({"a.nsi": NSI.replace("!insertmacro MUI_PAGE_FINISH\n", "")}), {"MUI_PAGE_FINISH"})
        self.assertEqual(self.loi({"a.nsi": NSI.replace("!define MUI_HEADERIMAGE\n", "")}), {"MUI_HEADERIMAGE"})
        self.assertEqual(self.loi({"a.nsi": NSI + "!insertmacro MUI_PAGE_COMPONENTS\n!insertmacro MUI_PAGE_STARTMENU A $B\n"}), {"MUI_PAGE_COMPONENTS", "MUI_PAGE_STARTMENU"})
        self.assertEqual(self.loi({"a.nsi": NSI + "/*\n!insertmacro MUI_PAGE_WELCOME\n*/\n"}), set())

    def test_nsi_man_tu_tao(self):
        self.assertEqual(self.loi({"a.nsi": NSI + "Page custom A B\n!insertmacro MULTIUSER_PAGE_INSTALLMODE\n"}), {"PageCustom", "MULTIUSER_PAGE_INSTALLMODE"})
        self.assertEqual(self.loi({"a.nsi": "/* x */ !define A 1\n" + NSI}), set())

    def test_hook_ngoai_macro(self):
        self.assertEqual(self.loi({"h.nsh": 'Function A\n  Exec "$INSTDIR\\${MAINBINARYNAME}.exe"\nFunctionEnd\n'}), {"MAINBINARYNAME"})
        self.assertEqual(self.loi({"h.nsh": "; ${MAINBINARYNAME}\n/* ${MAINBINARYNAME}\n*/\n!ifndef MAINBINARYNAME\n!endif\n!macro NSIS_HOOK_PREINSTALL\n!macroend\n"}), set())

    def test_tauri(self):
        anh = {"installerIcon", "headerImage", "sidebarImage", "languages"}
        self.assertEqual(self.loi({"tauri.conf.json": json.dumps({"bundle": {"targets": ["nsis"]}})}), anh | {"SetAutoClose"})
        self.assertEqual(self.loi({"tauri.conf.json": json.dumps({"bundle": {"active": True}})}), anh | {"SetAutoClose"})  # mặc định "all"
        self.assertEqual(self.loi({"tauri.conf.json": json.dumps({"bundle": {"targets": ["deb"]}}), "tauri.bundle.conf.json": '{"bundle": {"resources": {}}}'}), set())
        self.assertEqual(self.loi({"tauri.conf.json": json.dumps({"bundle": {"active": False, "targets": "all"}})}), set())
        for xau in ("{", "[]", "[" * 200000):
            self.assertEqual(self.loi({"tauri.conf.json": xau}), {"JSON"})
        self.assertEqual(self.loi({"tauri.conf.json": json.dumps({"bundle": {"active": True, "targets": ["msi"], "windows": {"nsis": {"languages": ["English"]}}}})}), set())

    def test_tauri_gop_tep(self):
        goc = json.dumps({"bundle": {"active": True, "targets": ["nsis"]}})
        h = {"installer/hooks.nsh": HOOK}
        self.assertEqual(self.loi({"tauri.conf.json": goc, "tauri.windows.conf.json": json.dumps(CAU_HINH), **h}), set())
        self.assertEqual(self.loi({"tauri.conf.json": json.dumps(CAU_HINH), "tauri.linux.conf.json": '{"bundle": {"targets": ["nsis"], "windows": null}}', **h}), set())
        self.assertEqual(self.loi({"tauri.release.conf.json": goc}), set())
        # tệp phụ không che được lỗi của tệp gốc, và lỗi riêng của tệp phụ vẫn bị bắt
        sai = self.loi({"tauri.conf.json": goc})
        for phu in ('{"bundle": {"active": false}}', '{"bundle": {"targets": ["msi"], "windows": {"nsis": null}}}'):
            self.assertEqual(self.loi({"tauri.conf.json": goc, "tauri.dev.conf.json": phu}), sai)
        self.assertEqual(self.loi({"tauri.conf.json": json.dumps(CAU_HINH), "tauri.a.conf.json": '{"bundle": {"licenseFile": "L"}}', "tauri.b.conf.json": '{"bundle": {"licenseFile": null}}', **h}), {"licenseFile"})

    def test_tauri_so_lan_bam(self):
        ch = json.dumps(CAU_HINH)
        self.assertEqual(self.loi({"tauri.conf.json": ch}), {"installerHooks", "SetAutoClose"})
        self.assertEqual(self.loi({"tauri.conf.json": ch, "installer/hooks.nsh": HOOK.replace("!macroundef", "; ")}), {"installerHooks"})
        self.assertEqual(self.loi({"tauri.conf.json": ch, "installer/hooks.nsh": HOOK.replace("NSIS_HOOK_POSTINSTALL", "KHAC")}), {"SetAutoClose"})
        them = json.loads(ch)
        them["bundle"]["licenseFile"] = "L"
        them["bundle"]["windows"]["nsis"]["installMode"] = "both"
        self.assertEqual(self.loi({"tauri.conf.json": json.dumps(them), "installer/hooks.nsh": HOOK}), {"licenseFile", "installMode"})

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
