#!/usr/bin/env python3
"""Kiểm thử quet-lien-ket-web.py (ADR-0046 mục 2.2). Không gọi mạng."""
import importlib.util
import time
import unittest
import unittest.mock
from pathlib import Path

_p = Path(__file__).with_name("quet-lien-ket-web.py")
_s = importlib.util.spec_from_file_location("qlw", _p)
qlw = importlib.util.module_from_spec(_s)
_s.loader.exec_module(qlw)


def web(trang):
    return unittest.mock.patch.object(qlw, "tai", lambda u: trang.get(u, (404, "")))


class T(unittest.TestCase):
    def test_tim(self):
        for t, dung in (
            ('<a href="https://github.com/tsumind-org/x/releases">x</a>', [("bam", "github.com/tsumind-org/x/releases")]),
            ("<a href='//github.com/TsuGameLabs'>x</a>", [("bam", "github.com/TsuGameLabs")]),
            ('<a href="https:&#x2F;&#x2F;github.com/tsumind-org/x">x</a>', [("bam", "github.com/tsumind-org/x")]),
            ('{"u":"https:\\/\\/github.com\\/tsumind-org\\/x"}', [("chu", "github.com/tsumind-org/x")]),
            ('<a href="https://github.com/sponsors/nguyentrangtinhsu">x</a>', [("bam", "github.com/sponsors/nguyentrangtinhsu")]),
            ("scoop bucket add tsumind https://github.com/tsumind-org/scoop-bucket</code>", [("kho", "github.com/tsumind-org/scoop-bucket")]),
            ('<a href="https://github.com/tsumind-org/scoop-bucket">x</a>', [("bam", "github.com/tsumind-org/scoop-bucket")]),
            ("https://raw.githubusercontent.com/tsumind-org/x/main/a.sh", [("chu", "raw.githubusercontent.com/tsumind-org/x/main/a.sh")]),
            ('{"u":"https:\\u002F\\u002Fgithub.com\\u002Ftsumind-org\\u002Fx"}', [("chu", "github.com/tsumind-org/x")]),
            ("kho tsumind-org/tsudisk nhé", [("chu", "tsumind-org/tsudisk")]),
            ("brew install --cask tsumind-org/tap/tsufiles; npm i @tsumind-org/ui", []),
            ('<a href="https://github.com/localsend/localsend">x</a> github.com/tsumind-orgx/y', []),
        ):
            self.assertEqual(qlw.tim(t), dung, t)

    def test_theo_lien_ket_va_ma_thoat(self):
        g = "https://a.vn"
        sach = {g + "/": (200, '<a href="/b/">b</a>'), g + "/b/": (200, "ok")}
        with web(sach):
            self.assertEqual(qlw.main(["a.vn"]), 0)
        with web({**sach, g + "/b/": (200, '<a href="https://github.com/tsumind-org/x">x</a>')}):
            self.assertEqual(qlw.main(["a.vn"]), 1)
        with web({**sach, g + "/.well-known/security.txt": (200, "Contact: https://github.com/tsumind-org/x/security/advisories/new")}):
            self.assertEqual(qlw.main(["a.vn"]), 1)

    def test_loi_mang_khong_la_dat(self):
        g = "https://a.vn"
        with web({}):
            self.assertEqual(qlw.main(["a.vn"]), 2)
        with web({g + "/": (200, '<a href="/b/">b</a>'), g + "/b/": (-1, "")}):
            self.assertEqual(qlw.main(["a.vn"]), 2)

    def test_trang_khong_doc_duoc_khong_la_dat(self):
        g = "https://a.vn"
        for ma, dung in ((403, 2), (429, 2), (500, 2), (-2, 2), (404, 0)):
            with web({g + "/": (200, '<a href="/b/">b</a>'), g + "/b/": (ma, "")}):
                self.assertEqual(qlw.main(["a.vn"]), dung, ma)

    def test_chuyen_huong(self):
        g = "https://a.vn"
        for dich, dung in (("https://github.com/tsumind-org/x", 1), ("https://github.com/tsumind-org/x/releases/download/v1/x.exe", 0),
                           ("https://github.com/tsumind-org/scoop-bucket", 0), ("https://tsumind.com/", 0)):
            with web({g + "/": (200, "<a href=/b>b</a>"), g + "/b": (302, dich)}):
                self.assertEqual(qlw.main(["a.vn"]), dung, dich)

    def test_sitemap_con(self):
        g = "https://a.vn"
        with web({g + "/": (200, "x"), g + "/sitemap.xml": (200, f"<loc>{g}/sitemap-pages.xml</loc>"),
                  g + "/sitemap-pages.xml": (200, f"<loc>{g}/an/</loc>"), g + "/an/": (200, "https://github.com/tsumind-org/x")}):
            self.assertEqual(qlw.main(["a.vn"]), 1)

    def test_bo_qua(self):
        g, x = "https://a.vn", "github.com/tsumind-org/x"
        with web({g + "/": (200, f"https://{x}")}):
            self.assertEqual(qlw.main(["--bo-qua", x + "=giấy phép AGPL buộc chỉ nguồn", "a.vn"]), 0)
            self.assertEqual(qlw.main(["--bo-qua", x + "/y=giấy phép AGPL buộc chỉ nguồn", "a.vn"]), 1)
            self.assertEqual(qlw.main(["--bo-qua", x, "a.vn"]), 2)

    def test_khong_treo(self):
        t = time.monotonic()
        for chuoi in ("a" * 1_000_000, "a." * 500_000, "a-" * 500_000):
            qlw.tim(chuoi)
        self.assertLess(time.monotonic() - t, 10)

    def test_cham_tran_co_luu_y(self):
        g = "https://a.vn"
        with web({g + "/": (200, "".join(f'<a href="/{i}/">x</a>' for i in range(9)))}):
            _, dong = qlw.quet_mien("a.vn", 3)
        self.assertTrue(any("chạm trần" in d for d in dong))

    def test_tham_so(self):
        self.assertEqual(qlw.main(["khong hop le"]), 2)
        self.assertEqual(qlw.main(["127.0.0.1"]), 2)
        self.assertEqual(qlw.main([]), 2)


if __name__ == "__main__":
    unittest.main()
