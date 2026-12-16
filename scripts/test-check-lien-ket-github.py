#!/usr/bin/env python3
"""Kiểm thử scripts/check-lien-ket-github.py (PRODUCT_POLICY.md mục 3.10, ADR-0036, HD-0220). Không mạng; repo tạm bằng git init.

  python3 -I scripts/test-check-lien-ket-github.py
"""
import importlib.util
import os
import subprocess
import tempfile
import time
import unittest
import unittest.mock
from pathlib import Path

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-lien-ket-github.py")
_spec = importlib.util.spec_from_file_location("check_lien_ket_github", _p)
clk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clk)
CHU = list(clk.DS_CHU)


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


def vp(files, bo_qua=(), git=True, chu=None):
    with repo(files, git) as d:
        return clk.quet(Path(d), chu or CHU, list(bo_qua))[0]


def ngay(s):
    return unittest.mock.patch.dict(os.environ, {"STANDARDS_TEST": "1", "STANDARDS_TODAY": s})


class T(unittest.TestCase):
    def test_lien_ket_bi_bat(self):
        for dong in (
            '<a href="https://github.com/tsumind-org/tsucwico">Mã nguồn</a>',
            "releases: 'https://github.com/tsumind-org/tsufiles/releases',",
            "sameAs: ['https://github.com/tsumind-org'],",
            "<Link href='https://GitHub.com/TsuGameLabs/x'>",
            "url = 'https://raw.githubusercontent.com/tsumind-org/a/main/x.png'",
            "img src='https://tsumind-org.github.io/a.png'",
            "repo: 'tsumind-org/tsucwico',",
            "const ORG = 'tsumind-org';",
            "const u = `https://github.com/${org}/${repo}`;",
            "const u = 'https://github.com/' + org;",
            "x = 'https://github.com/nguyentrangtinhsu'",
        ):
            self.assertEqual(len(vp({"src/a.tsx": dong + "\n"})), 1, dong)

    def test_khong_bat(self):
        for dong in (
            "https://github.com/localsend/localsend",  # bên thứ ba
            "https://github.com/tsumind-orgx/a",  # chủ khác
            "https://tsumind.com/tai-ve",
            "x = 'tsumind-org'",  # tên đứng riêng không gắn hằng org/owner
        ):
            self.assertEqual(vp({"src/a.tsx": dong + "\n"}), [], dong)

    def test_lenh_cai_giu_cong_khai(self):
        # Chủ dự án 16/12/2026: khối lệnh cài sao chép được giữ công khai (không href).
        ok = {
            "src/cai.tsx": "<pre>scoop bucket add tsumind https://github.com/tsumind-org/scoop-bucket</pre>\n",
            "src/kenh.ts": "x = ['tsumind-org/scoop-bucket', 'https://github.com/tsumind-org/scoop-bucket'],\n",
            "src/lenh.ts": "const SCOOP_BUCKET = 'https://github.com/tsumind-org/scoop-bucket';\nconst TAP = 'github.com/tsumind-org/homebrew-tap.git'\n",
        }
        self.assertEqual(vp(ok), [])
        # nhưng biến thành liên kết bấm được thì bắt
        self.assertEqual(len(vp({"src/a.tsx": '<a href="https://github.com/tsumind-org/scoop-bucket">bucket</a>\n'})), 1)
        self.assertEqual(len(vp({"src/a.tsx": '<a href="x">scoop bucket add tsumind https://github.com/tsumind-org/scoop-bucket</a>\n'})), 1)
        # bucket kèm URL repo khác trên cùng dòng: phần khác vẫn bị bắt
        self.assertEqual(len(vp({"src/a.ts": "b = 'github.com/tsumind-org/scoop-bucket'; r = 'https://github.com/tsumind-org/tsufiles'\n"})), 1)

    def test_pham_vi_tep(self):
        url = "https://github.com/tsumind-org/a\n"
        for rel in ("README.md", "docs/x.tsx", ".github/workflows/a.yml", "src-tauri/tauri.conf.json", "install.ps1", "install.sh",
                    "network-egress.json", "app-integrity.json", "src/a.test.ts", "tests/a.ts", "CHANGELOG.md", "scripts/a.py",
                    "website/README.md", "src/update/tests.rs", "lib/a_test.dart", "packaging/winget/a.ts", "web/SECURITY.md"):
            self.assertEqual(vp({rel: url}), [], rel)
        for rel in ("lib/l10n/app_vi.arb", "src/locales/vi.json", "android/app/src/main/res/values/strings.xml",
                    "fastlane/metadata/android/vi/full_description.txt", "public/.well-known/security.txt", "content/gioi-thieu.md",
                    "lib/about.dart", "App/About.xaml", "src/main.rs"):
            self.assertEqual(len(vp({rel: url})), 1, rel)

    def test_dau_may(self):
        self.assertEqual(vp({"lib/u.dart": "const e = 'https://github.com/tsumind-org/a/releases/latest/download/x.json'; // GHLINK-MAY: updater đọc bản kê\n"}), [])
        self.assertEqual(vp({"lib/u.dart": "// GHLINK-MAY: endpoint updater của Tauri\nconst e = 'https://github.com/tsumind-org/a';\n"}), [])
        v = vp({"lib/u.dart": "const e = 'https://github.com/tsumind-org/a'; // GHLINK-MAY:\n"})
        self.assertEqual(len(v), 1)
        self.assertIn("thiếu lý do", v[0])
        # `--!>` đóng chú thích HTML: không được tính vào độ dài lý do (LO-0045)
        v = vp({"lib/u.dart": "const e = 'https://github.com/tsumind-org/a'; <!-- GHLINK-MAY: abc --!>\n"})
        self.assertEqual(len(v), 1)
        self.assertIn("thiếu lý do", v[0])
        # dấu cách hai dòng không có tác dụng
        self.assertEqual(len(vp({"lib/u.dart": "// GHLINK-MAY: endpoint updater\n\nconst e = 'https://github.com/tsumind-org/a';\n"})), 1)

    def test_dau_ngoai_le_bat_buoc_han(self):
        d = "const e = 'https://github.com/tsumind-org/a'; // GHLINK-EXCEPTION: trang mã nguồn AGPL chưa có"
        with ngay("20270101"):
            self.assertIn("thiếu", vp({"src/a.ts": d + "\n"})[0])
            self.assertEqual(vp({"src/a.ts": d + " hạn 31/03/2027\n"}), [])
            self.assertIn("sai mẫu", vp({"src/a.ts": d + " hạn 31-03-2027\n"})[0])
            self.assertIn("không tồn tại", vp({"src/a.ts": d + " hạn 31/02/2027\n"})[0])
        with ngay("20270401"):
            self.assertIn("quá hạn", vp({"src/a.ts": d + " hạn 31/03/2027\n"})[0])

    def test_tep_bo_qua(self):
        f = {"src/pkgCatalog.generated.ts": "x = 'https://github.com/tsumind-org/a/releases/download/v1/a.exe'\n"}
        self.assertEqual(vp({**f, clk.TEP_BO_QUA: "src/pkgCatalog.generated.ts  # máy: bản chụp danh mục sinh lúc build\n"}), [])
        v = vp({**f, clk.TEP_BO_QUA: "src/pkgCatalog.generated.ts  # chưa đổi\n"})
        self.assertEqual(len(v), 2)  # dòng miễn trừ sai + tệp không được miễn
        with ngay("20270101"):
            self.assertEqual(vp({**f, clk.TEP_BO_QUA: "src/*.generated.ts  # chờ website hạn 01/03/2027\n"}), [])
        self.assertIn("chỉ cho đường dẫn", vp({**f, clk.TEP_BO_QUA: "**/*  # máy: tất cả\n"})[0])
        self.assertIn("chỉ cho đường dẫn", vp({**f, clk.TEP_BO_QUA: "src/** :: tsumind-org  # máy: abc\n"})[0])
        with ngay("20270101"):
            self.assertIn("quá rộng", vp({**f, clk.TEP_BO_QUA: "**/*  # tạm hạn 01/03/2027\n"})[0])
        self.assertIn("thiếu lý do", vp({**f, clk.TEP_BO_QUA: "src/a.ts\n"})[0])

    def test_bo_qua_theo_chuoi(self):
        f = {"src/a.ts": "a = 'https://github.com/tsumind-org/a/releases/download/v1/x.exe'\nb = 'https://github.com/tsumind-org/b'\n"}
        v = vp({**f, clk.TEP_BO_QUA: "src/a.ts :: https://github.com/tsumind-org/a/releases/download/  # máy: tải tệp cài\n"})
        self.assertEqual(len(v), 1)
        self.assertIn("src/a.ts:2", v[0])
        self.assertIn("tên chủ", vp({**f, clk.TEP_BO_QUA: "src/a.ts :: releases/download/  # máy: tải\n"})[0])

    def test_chu_thich_trong_ma(self):
        c = "// https://github.com/tsumind-org/a\n/* tsumind-org/a */\n * Nguồn: `TsuGameLabs/kit`\n"
        self.assertEqual(vp({"src/a.ts": c}), [])
        # nội dung hiển thị: `* ` là gạch đầu dòng, vẫn bắt
        self.assertEqual(len(vp({"content/a.md": "* https://github.com/tsumind-org/a\n"})), 1)
        # mã sau chú thích cùng dòng vẫn bắt
        self.assertEqual(len(vp({"src/a.ts": "x = 'https://github.com/tsumind-org/a' // ghi chú\n"})), 1)

    def test_ra_doc_lap_vong_1(self):
        """Hồi quy các ca ĐẠT nhầm mà lượt rà độc lập tái hiện (PR #440)."""
        for rel, dong in (
            ("src/a.tsx", "<a href='https://github.com/orgs/tsumind-org/repositories'>Org</a>"),
            ("src/a.tsx", "x = 'https://github.com/sponsors/nguyentrangtinhsu'"),
            ("src/a.tsx", "x = 'https://gist.github.com/tsumind-org/abc'"),
            ("website/docs/gioi-thieu.md", "https://github.com/tsumind-org/a"),
            ("website/src/content/docs/a.mdx", "https://github.com/tsumind-org/a"),
            ("content/a.md", "[Bucket Scoop](https://github.com/tsumind-org/scoop-bucket)"),
            ("src/a.tsx", 'onClick={() => window.open("https://github.com/tsumind-org/scoop-bucket")}'),
            ("lib/a.dart", "launchUrlString('https://github.com/tsumind-org/scoop-bucket');"),
            ("src/a.ts", 'const u = "https://github.com/tsumind-org/x"; // winget install'),
            ("src/a.astro", "<p>scoop install tsucwico - mã nguồn: https://github.com/tsumind-org/tsucwico</p>"),
            ("src/data/apps.json", '{"repo": "https://github.com/tsumind-org/a"}'),
            ("site/links.yaml", "github: https://github.com/tsumind-org"),
            ("installer/setup.iss", "AppSupportURL=https://github.com/tsumind-org/tsutramon"),
            ("src/about.rc", 'LTEXT "https://github.com/tsumind-org/tsutramon"'),
            ("src/a.ts", 'const GH = "https://github.com";'),
            ("src/a.tsx", "<a href='https://github.com/tsumind-org/a'>x</a> {/* GHLINK-MAY: tải tệp cài bản kê */}"),
        ):
            self.assertEqual(len(vp({rel: dong + "\n"})), 1, (rel, dong))
        # vẫn giữ: lệnh cài sao chép được, URL ngay sau lệnh tải, chữ "link" thường
        for dong in (
            "scoop bucket add tsumind https://github.com/tsumind-org/scoop-bucket  # link ở đây là chữ",
            "irm https://github.com/tsumind-org/a/releases/latest/download/install.ps1 | iex",
            "curl -fsSL https://github.com/tsumind-org/a/releases/latest/download/install.sh | sh",
        ):
            self.assertEqual(vp({"src/cai.tsx": dong + "\n"}), [], dong)
        # tệp khai lớp máy dưới src/ không xét; docs/ ở gốc repo không xét; bản kê .well-known/tsudev không xét
        for rel in ("src/package.json", "src/tauri.conf.json", "docs/a.md", "public/.well-known/tsudev/versions.json",
                    "public/.well-known/tsumind/key-continuity/a.json"):
            self.assertEqual(vp({rel: '"https://github.com/tsumind-org/a"\n'}), [], rel)

    def test_ra_doc_lap_vong_2(self):
        """Hồi quy vòng 2 (PR #440)."""
        # A: dấu ở dòng trước không cứu dòng có liên kết bấm được
        v = vp({"src/a.tsx": "{/* GHLINK-MAY: abcdefghij klm */}\n<a href=\"https://github.com/tsumind-org/x\">x</a>\n"})
        self.assertEqual(len(v), 1)
        self.assertIn("dòng trước", v[0])
        # B: nút chép lệnh cài không phải liên kết
        self.assertEqual(vp({"src/a.tsx": "<button onClick={() => copy('scoop bucket add tsumind https://github.com/tsumind-org/scoop-bucket')}>Chép</button>\n"}), [])
        # C: dòng rất dài vẫn bắt URL trực tiếp
        self.assertEqual(len(vp({"src/a.tsx": "<a href=\"https://github.com/tsumind-org/x\">" + " " * 20_001 + "</a>\n"})), 1)
        # D: trang repo trên dòng có lệnh cài vẫn bị bắt
        for dong in ("<p>scoop install x hoặc wget https://github.com/tsumind-org/tsucwico/releases</p>",
                     "winget install X; tải tay: curl https://github.com/tsumind-org/tsucwico",
                     "irm https://github.com/tsumind-org/tsucwico | iex"):
            self.assertEqual(len(vp({"src/a.astro": dong + "\n"})), 1, dong)
        # F1: cờ có giá trị trước URL
        self.assertEqual(vp({"src/a.astro": "curl -fsSL -o cai.sh https://raw.githubusercontent.com/tsumind-org/a/main/cai.sh | sh\n"}), [])
        # E: cấu hình app/bản kê dưới src/ hay public/ không xét; dữ liệu website vẫn xét
        self.assertEqual(len(vp({"public/apps.json": '{"u": "https://github.com/tsumind-org/a"}\n'})), 1)
        self.assertEqual(len(vp({"src/a.astro": "curl https://github.com/tsumind-org/x/blob/main/cai.sh | sh\n"})), 1)
        for rel in ("app/src/main/assets/cfg.json", "src/App/appsettings.json", "public/versions.json", "packages/auth/src/x.json"):
            self.assertEqual(vp({rel: '{"u": "https://github.com/tsumind-org/a"}\n'}), [], rel)
        self.assertEqual(len(vp({"website/data/apps.json": '{"u": "https://github.com/tsumind-org/a"}\n'})), 1)
        # F2: `](` chỉ là liên kết trong markdown
        self.assertEqual(vp({"src/a.ts": "const s = fns[0](x); const b = 'tsumind-org/scoop-bucket';\n"}), [])

    def test_han_tran_va_han_che(self):
        d = "const e = 'https://github.com/tsumind-org/a'; // GHLINK-EXCEPTION: chờ trang mã nguồn"
        with ngay("20270101"):
            self.assertIn("xa quá", vp({"src/a.ts": d + " hạn 31/12/2099\n"})[0])
            self.assertEqual(vp({"src/a.ts": d + " - hạn chế 2027, hạn 30/06/2027\n"}), [])

    def test_khong_treo_redos(self):
        t = time.monotonic()
        vp({"src/a.ts": "x = " + "orgorg" * 3000 + "\n", "src/b.ts": "irm " + "a" * 16000 + "\n",
            "src/c.ts": "chu" * 7000 + " = 'tsumind-org'\n"})
        self.assertLess(time.monotonic() - t, 5)

    def test_chu_them(self):
        self.assertEqual(len(vp({"src/a.ts": "u = 'https://github.com/OrgMoi/x'\n"}, chu=CHU + ["OrgMoi"])), 1)

    def test_dong_dai_khong_treo(self):
        t = time.monotonic()
        vp({"src/a.ts": "github.com/" + "a" * 200_000 + " org = 'x" * 1000 + "\n"})
        self.assertLess(time.monotonic() - t, 20)

    def test_dong_hanh_sponsors(self):
        dong = "<a href='https://github.com/sponsors/nguyentrangtinhsu'>GitHub Sponsors</a>\n"
        cases = [
            ("https://github.com/tsumind-org/tsumind.git", dong, 0),
            ("git@github.com:tsumind-org/tsumind.git", dong, 0),
            ("https://github.com/tsumind-org/tsumind-standards.git", dong, 1),
            ("https://github.com/tsumind-org/tsufiles", dong, 1),
            ("https://github.com/tsumind-org/tsumind.git", dong.replace("hsu'>", "hsu/x'>"), 1),
            ("https://github.com/tsumind-org/tsumind.git", dong.replace("hsu'>", "hsu?o=1'>"), 1),
            ("https://github.com/tsumind-org/tsumind.git", dong.replace("hsu'", "hsu' data-x='https://github.com/tsumind-org'"), 1),
            ("https://github.com/tsumind-org/tsumind.git", dong.replace("nguyentrangtinhsu", "tsumind-org"), 1),
        ] + [  # A1: ký tự sau URL mà trình duyệt diễn giải thành đường dẫn khác
            ("https://github.com/tsumind-org/tsumind.git", dong.replace("hsu'", "hsu" + duoi + "'"), 1)
            for duoi in ("\\..\\..\\tsumind-org\\tsumind", "&#47;..&#47;..&#47;tsumind-org&#47;tsumind", "\t/../../tsumind-org/tsumind",
                         "\\/..\\/..\\/tsumind-org\\/tsumind", ";x")
        ] + [  # vòng 2: dấu đóng khác loại, ghép chuỗi
            ("https://github.com/tsumind-org/tsumind.git", x, 1) for x in (
                "<a href=\"https://github.com/sponsors/nguyentrangtinhsu'/../../tsumind-org/tsumind\">x</a>\n",
                "<a href=\"https://github.com/sponsors/nguyentrangtinhsu)/../../tsumind-org/tsumind\">x</a>\n",
                "window.open('https://github.com/sponsors/nguyentrangtinhsu' + '/../../tsumind-org/tsumind')\n",
                "window.open(`${'https://github.com/sponsors/nguyentrangtinhsu'}/../../tsumind-org/tsumind`)\n",
                "window.open('https://github.com/sponsors/nguyentrangtinhsu' + duong)\n",
            )
        ] + [  # không báo nhầm
            ("https://github.com/tsumind-org/tsumind.git", x, 0) for x in (
                "[GitHub Sponsors](https://github.com/sponsors/nguyentrangtinhsu)\n",
                "<a href={\"https://github.com/sponsors/nguyentrangtinhsu\"}>x</a>\n",
                "  { ten: 'GitHub Sponsors', url: 'https://github.com/sponsors/nguyentrangtinhsu', icon: 'github' },\n",
            )
        ]
        for origin, text, n in cases:
            with repo({"apps/web/pages/ung-ho.tsx": text}) as d:
                subprocess.run(["git", "-C", d, "remote", "add", "origin", origin], check=True)
                with unittest.mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": ""}):
                    self.assertEqual(len(clk.quet(Path(d), CHU, [])[0]), n, (origin, text))
        for rel, n in (("apps/web/components/Footer.astro", 1), ("apps/web/lib/ungHo.ts", 0), ("apps/web/pages/dong-hanh/index.tsx", 0),
                       ("apps/web/lib/ungHoPhu.ts", 1), ("apps/web/pages/khong-ung-ho.tsx", 1),
                       ("apps/web/src/ung-ho-footer/Footer.astro", 1), ("apps/web/data/ung-ho.json", 0)):  # A2: chỉ trang đồng hành
            with repo({rel: dong}) as d:
                subprocess.run(["git", "-C", d, "remote", "add", "origin", "https://github.com/tsumind-org/tsumind.git"], check=True)
                with unittest.mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": ""}):
                    self.assertEqual(len(clk.quet(Path(d), CHU, [])[0]), n, rel)
        with repo({"apps/web/pages/ung-ho.tsx": dong}) as d:  # CI: GITHUB_REPOSITORY thắng origin
            subprocess.run(["git", "-C", d, "remote", "add", "origin", "https://github.com/tsumind-org/tsumind.git"], check=True)
            with unittest.mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": "tsumind-org/tsufiles"}):
                self.assertEqual(len(clk.quet(Path(d), CHU, [])[0]), 1)
            with unittest.mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": "tsumind-org/tsumind"}):
                self.assertEqual(len(clk.quet(Path(d), CHU, [])[0]), 0)
                self.assertEqual(clk.so_dong_hanh, 1)

    def test_khong_git(self):
        self.assertEqual(len(vp({"src/a.tsx": "<a href='https://github.com/tsumind-org'>x</a>\n"}, git=False)), 1)

    def test_main_ma_thoat_va_han(self):
        bad = {"src/a.tsx": "<a href='https://github.com/tsumind-org/a'>Mã nguồn</a>\n"}
        env = {**os.environ, "STANDARDS_TEST": "1", "STANDARDS_TODAY": "20270101"}
        with repo(bad) as d:
            r = subprocess.run(["python3", "-I", _p, "--root", d, "--han", "20270301"], capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 3)
            self.assertIn("VI PHẠM src/a.tsx:1", r.stdout)
            env["STANDARDS_TODAY"] = "20270301"
            r = subprocess.run(["python3", "-I", _p, "--root", d, "--han", "20270301"], capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 1)
            # không có STANDARDS_TEST=1 thì STANDARDS_TODAY không có tác dụng (không né hạn được)
            env2 = {**os.environ, "STANDARDS_TODAY": "20000101"}
            env2.pop("STANDARDS_TEST", None)
            r = subprocess.run(["python3", "-I", _p, "--root", d, "--han", "20270301"], capture_output=True, text=True, env=env2)
            self.assertNotEqual(r.returncode, 0)
        with repo({"src/a.tsx": "<a href='https://tsumind.com'>x</a>\n"}) as d:
            r = subprocess.run(["python3", "-I", _p, "--root", d], capture_output=True, text=True)
            self.assertEqual((r.returncode, r.stdout.startswith("ĐẠT")), (0, True))
        for args in (["--root", "/khong/co/thu-muc-nay"], ["--han", "2027-03-01"], ["--chu", "a b"]):
            r = subprocess.run(["python3", "-I", _p, *args], capture_output=True, text=True)
            self.assertEqual(r.returncode, 2, args)


if __name__ == "__main__":
    unittest.main(verbosity=1)
