#!/usr/bin/env python3
"""Kiểm thử scripts/check-ma-goi.py (NAMING_CONVENTION.md mục 21.4, HD-0217). Không mạng; repo tạm bằng git init.

  python3 -I scripts/test-check-ma-goi.py
"""
import importlib.util
import os
import subprocess
import tempfile
import time
import unittest
import unittest.mock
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

    def test_tep_bo_qua(self):
        bq = ".standards-ma-goi-bo-qua"
        files = {"bucket/tsucwico.json": '{\n "version": "1",\n "url": "https://github.com/x/releases/download/tsudev-cwico-v1/a.zip"\n}\n',
                 "debian/control": "Package: tsudev-files\nDepends: tsumind-files\n",
                 bq: "# thẻ phát hành cũ không đổi được\nbucket/tsucwico.json  # thẻ tsudev-cwico-v* bất biến\n"
                     "debian/control   # gói chuyển tiếp tsudev-files trỏ sang tsumind-files\n"}
        self.assertEqual(vp(files), ([], 2))
        # thiếu lý do ⇒ vi phạm, và glob đó KHÔNG được áp
        files[bq] = "bucket/tsucwico.json\ndebian/control  # gói chuyển tiếp\n"
        v, so = vp(files)
        self.assertEqual(so, 1)
        self.assertTrue(any(bq + ":1: miễn trừ thiếu lý do" in x for x in v), v)
        self.assertTrue(any(x.startswith("bucket/tsucwico.json:3:") for x in v), v)
        with repo({"bucket/a.json": '{"version":"1","url":"https://tsudev.com/a"}', bq: "bucket/*  # URL cũ\n"}) as d:
            r = subprocess.run(["python3", "-I", _p, "--root", d], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("LƯU Ý 1 tệp được miễn", r.stdout)

    def test_glob_qua_rong(self):
        bq = ".standards-ma-goi-bo-qua"
        for g in ("*", "**/*", "*/*", "./**"):
            v, so = vp({"README.md": "winget install tsudev.cwico\n", bq: f"{g}  # lười\n"})
            self.assertEqual(so, 0, g)
            self.assertTrue(any("glob quá rộng" in x for x in v), (g, v))
            self.assertTrue(any(x.startswith("README.md:1:") for x in v), (g, v))

    def test_khong_canh_bao_bien_dich(self):
        # cảnh báo = lỗi: docstring/regex không được sinh SyntaxWarning (vd. "\`" không phải chuỗi thoát hợp lệ)
        r = subprocess.run(["python3", "-I", "-W", "error", "-c",
                            "import sys; compile(open(sys.argv[1], encoding='utf-8').read(), sys.argv[1], 'exec')", _p],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_iwr_iex(self):
        v, _ = vp({"README.md": "iwr https://tsudev.com/i.ps1 -useb | iex\nInvoke-WebRequest https://tsudev.com/i.ps1 | iex\n"
                                "Invoke-RestMethod https://tsumind.com/i.ps1 | iex\n"})
        self.assertEqual(len(v), 2, v)

    def test_han(self):
        """--han: trước hạn ⇒ 3 (LƯU Ý), từ hạn ⇒ 1 (TRƯỢT); STANDARDS_TODAY chỉ nhận khi STANDARDS_TEST=1."""
        from datetime import date

        def chay(d, env):
            e = {k: v for k, v in os.environ.items() if not k.startswith("STANDARDS_")}
            e.update(env)
            return subprocess.run(["python3", "-I", _p, "--root", d, "--han", "20270201"], capture_output=True, text=True,
                                  env=e).returncode
        with repo({"README.md": "winget install tsudev.cwico\n"}) as d:
            self.assertEqual(chay(d, {"STANDARDS_TEST": "1", "STANDARDS_TODAY": "20270131"}), 3)
            self.assertEqual(chay(d, {"STANDARDS_TEST": "1", "STANDARDS_TODAY": "20270201"}), 1)
            # thiếu STANDARDS_TEST=1 ⇒ bỏ ngày giả, dùng ngày thật
            that = 3 if date.today().strftime("%Y%m%d") < "20270201" else 1
            self.assertEqual(chay(d, {"STANDARDS_TODAY": "20260101"}), that)
        with repo({"README.md": "winget install tsumind.TsuCwico\n"}) as d:
            self.assertEqual(chay(d, {"STANDARDS_TEST": "1", "STANDARDS_TODAY": "20270201"}), 0)
        with repo({"README.md": "x\n"}) as d:
            r = subprocess.run(["python3", "-I", _p, "--root", d, "--han", "2027-02-01"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)

    def test_tep_dong_goi(self):
        pk = ('{"name": "tsudev-x", "winget": "tsudev.X", "release": {"legacyTagPrefix": "tsudev-x", "tagRegex": "^tsudev-x-v", '
              '"version": {"rule": "tag cũ tsudev-x-v1"}}, "linux": {"command": "tsudev-x", "formerNames": ["tsudev-x"]}}')
        v, _ = vp({"packaging/package.json": pk})
        self.assertEqual([x.split(": ")[0] for x in v],
                         ["packaging/package.json:name", "packaging/package.json:winget", "packaging/package.json:linux.command"], v)
        # package.json của npm (không ở packaging/) không phải tệp khai đóng gói
        self.assertEqual(vp({"web/package.json": '{"name": "tsudev-web"}'})[0], [])
        # JSON hỏng ⇒ vẫn bắt theo dòng
        self.assertEqual(len(vp({"packaging/package.json": '{"name": "tsudev-x",\n'})[0]), 1)

    def test_tauri(self):
        t = '{"productName": "tsudev-x", "identifier": "com.tsudev.x", "plugins": {"updater": {"endpoints": ["https://tsumind.com/.well-known/tsudev/v.json"]}}}'
        for rel in ("src-tauri/tauri.conf.json", "app/src-tauri/tauri.windows.conf.json"):
            self.assertEqual(len(vp({rel: t})[0]), 2, rel)
        # tên khoá trùng KHOA_CU chỉ được miễn ở package.json
        self.assertEqual(len(vp({"src-tauri/tauri.conf.json": '{"note": "tsudev-x"}'})[0]), 1)

    def test_mien_theo_chuoi(self):
        bq = ".standards-ma-goi-bo-qua"
        files = {"src-tauri/tauri.conf.json": '{"identifier": "com.tsudev.x", "publisher": "TsuDEV"}',
                 bq: "src-tauri/tauri.conf.json :: com.tsudev.x  # đổi kèm bước chép dữ liệu\n"}
        v, so = vp(files)
        self.assertEqual((len(v), so), (1, 1), v)
        self.assertIn("publisher", v[0])
        # nhiều chuỗi tsudev trong một dòng: chỉ chuỗi khai được miễn
        v, _ = vp({"bucket/a.json": '{"url": "https://tsudev.com/tsudev-a-v1.zip"}', bq: "bucket/a.json :: tsudev-a-v1  # thẻ cũ\n"})
        self.assertEqual(len(v), 1, v)
        for xau in ("a.json :: tsudev", "a.json :: ", "a.json :: com.khac", " :: tsudev-a", "* :: tsudev-a"):
            self.assertEqual(len(vp({bq: f"{xau}  # lý do\n"})[0]), 1, xau)

    def test_hang_goi(self):
        bat = ("const WINGET_CWICO = 'tsudev.cwico'", "  winget: 'tsudev.cwico',", '  "wingetId": "tsudev.X",', "$AptPkg = 'tsudev-files'",
               "const APT_FILES: string = `tsudev-files`", "linuxPkg: 'tsudev-files'")
        for d in bat:
            self.assertEqual(len(vp({"src/a.ts": d + "\n"})[0]), 1, d)
        bo = ("repo: 'tsudev-cwico'", "pkg: 'tsudev-org/tsucwico'", "caption: 'tsudev-a'", "chapter = 'tsudev-a'", "CHAPTER = 'tsudev-a'",
              "adapter: 'tsudev-a'", "id: 'tsudev.a'", "winget: 'tsumind.X'")
        for d in bo:
            self.assertEqual(vp({"src/a.ts": d + "\n"})[0], [], d)

    def test_han_mien_tru(self):
        bq = ".standards-ma-goi-bo-qua"

        def tai(ngay):
            return unittest.mock.patch.dict(os.environ, {"STANDARDS_TEST": "1", "STANDARDS_TODAY": ngay})
        dong = {"a.ts": "winget: 'tsudev.X' // TMNC-EXCEPTION: kênh mới chưa có, hạn 31/01/2027\n"}
        tep = {"bucket/a.json": '{"u": "tsudev.com"}', bq: "bucket/a.json  # chờ bản kế, hạn 31/01/2027\n"}
        with tai("20270131"):
            self.assertEqual(vp(dong)[0], [])
            self.assertEqual(vp(tep), ([], 1))
        with tai("20270201"):
            self.assertEqual(len(vp(dong)[0]), 1)
            v, so = vp(tep)
            self.assertEqual((len(v), so), (2, 0), v)
            self.assertTrue(any("quá hạn" in x for x in v), v)
            # không ghi hạn ⇒ miễn không thời hạn; ngày đứng trước nhãn không phải hạn miễn trừ
            self.assertEqual(vp({"a.ts": "winget: 'tsudev.X' // hạn 01/01/2020 TMNC-EXCEPTION: tên cũ vĩnh viễn\n"})[0], [])
        self.assertEqual(len(vp({"a.ts": "winget: 'tsudev.X' // TMNC-EXCEPTION: x, hạn 31/02/2099\n"})[0]), 1)

    def test_han_sai_mau(self):
        for h in ("hạn chót 31/01/2099", "hạn tới 31/01/2099", "hạn 31-01-2099", "hạn 2099-01-31", "hạn 31.01.2099", "hạn 31/01/99",
                  "hạn **31/01/2099**", "han 31/01/2099", "hạn 2099", "hạn 31/01/20991"):
            self.assertEqual(len(vp({"a.ts": f"winget: 'tsudev.X' // TMNC-EXCEPTION: x, {h}\n"})[0]), 1, h)
        for h in ("giới hạn 10/20 ký tự", "vô thời hạn", "định danh vĩnh viễn", "hạn 31/01/2099", "Hạn: 31/01/2099, xem ADR-0031"):
            self.assertEqual(vp({"a.ts": f"winget: 'tsudev.X' // TMNC-EXCEPTION: {h}\n"})[0], [], h)

    def test_dau_thang_trong_chuoi(self):
        bq = ".standards-ma-goi-bo-qua"
        tep = {"bucket/a.json": '{"url": "https://x/tsudev-a.exe#/tsudev-b.exe"}'}
        v, so = vp({**tep, bq: "bucket/a.json :: tsudev-a.exe#/tsudev-b.exe\n"})
        self.assertEqual((len(v), so), (2, 0), v)
        self.assertTrue(any("thiếu lý do" in x for x in v), v)
        self.assertEqual(vp({**tep, bq: "bucket/a.json :: tsudev-a.exe#/tsudev-b.exe  # thẻ cũ\n"}), ([], 1))
        # chuỗi không bị cắt ở '#': miễn phần đầu không che phần sau
        self.assertEqual(len(vp({**tep, bq: "bucket/a.json :: tsudev-a.exe  # thẻ cũ\n"})[0]), 1)

    def test_tep_dong_goi_theo_dong(self):
        for rel in ("Casks/a.rb", "Formula/b/a.rb", "packaging/msix/AppxManifest.xml", "x/Package.appxmanifest", "linux/a.desktop",
                    "app/linux/packaging/deb/make_config.yaml"):
            self.assertEqual(len(vp({rel: "Name: com.tsudev.a\n"})[0]), 1, rel)
        self.assertEqual(vp({"packaging/rpm/make_config.yaml": "obsoletes: tsudev-a\n", "lib/a.rb": "x = 'tsudev'\n"})[0], [])

    def test_khoa_cu_long_nhau(self):
        self.assertEqual(len(vp({"packaging/package.json": '{"note": {"winget": "tsudev.X"}, "rule": [{"command": "tsudev-x"}]}'})[0]), 2)

    def test_dong_dai_khong_treo(self):
        t = time.monotonic()
        vp({"a.ts": "_pkg" * 100_000 + " tsudev\n"})
        self.assertLess(time.monotonic() - t, 20)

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
