#!/usr/bin/env python3
"""Kiểm thử scripts/nang-ban-ke.py (APP_INTEGRITY.md 2.1.2-2.1.3, KN-0050). Không mạng: http giả.

  python3 -I scripts/test-nang-ban-ke.py
"""
import contextlib
import importlib.util
import io
import json
import os
import socket
import threading
import unittest
import urllib.request

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nang-ban-ke.py")
_spec = importlib.util.spec_from_file_location("nang_ban_ke", _p)
nbk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(nbk)

TOKEN = "test-token-not-real-0123456789abcdef"
RAW = {
    "product": "tsudisk",
    "channels": ["github", "scoop", "winget", "play"],
    "version_raise": {
        "environment": "versions", "workflow": ".github/workflows/kenh-phat-hanh.yml",
        "winget": "tsumind.TsuDisk", "scoop": {"manifest": "tsudisk", "asset": "tsudisk_{version}_windows-x64-portable.exe"},
    },
}
CFG = nbk.load_config(RAW, "tsumind-org/tsudisk")
MANIFEST = nbk.MANIFEST_URL
EP = "https://tsumind.com/api/versions/raise/tsudisk/github"
EP_OIDC = "https://tsumind.com/api/versions/raise-oidc/"
REL = "https://api.github.com/repos/tsumind-org/tsudisk/releases/tags/v26.12.0101"
URL = "https://github.com/tsumind-org/tsudisk/releases/tag/v26.12.0101"
LATEST = "https://api.github.com/repos/tsumind-org/tsudisk/releases/latest"
REPO = "https://api.github.com/repos/tsumind-org/tsudisk"
RELS = "https://api.github.com/repos/tsumind-org/tsudisk/releases?"
PRE_V = "26.12.1501-beta.2"
REL_PRE = "https://api.github.com/repos/tsumind-org/tsudisk/releases/tags/v" + PRE_V
URL_PRE = "https://github.com/tsumind-org/tsudisk/releases/tag/v" + PRE_V


@contextlib.contextmanager
def tam_cfg():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "app-integrity.json")
        with open(f, "w", encoding="utf-8") as h:
            json.dump(RAW, h)
        yield f


class Gia:
    """http giả: bảng tiền tố URL -> (status, body) hoặc hàm; ghi lượt gọi."""

    def __init__(self, routes):
        self.routes, self.calls = routes, []

    def __call__(self, method, url, headers=None, body=None):
        self.calls.append((method, url, headers or {}, body))
        for k, v in self.routes.items():
            if url.startswith(k):
                v = v() if callable(v) else v
                return v[0], v[1] if isinstance(v[1], str) else json.dumps(v[1])
        raise nbk.Loi(f"không có route: {url}")


def ban_ke(latest):
    return (200, {"products": {"tsudisk": {"channels": {"github": {"latest": latest}}}}})


def _cam_mang(*a, **k):
    raise AssertionError("test không được gọi mạng thật")


_HTTP_THAT = nbk.http  # chỉ dùng với máy chủ giả ở 127.0.0.1
nbk.http = _cam_mang
for _f in (nbk.latest_release, nbk.latest_prerelease, nbk.current_latest, nbk.resolve_channel_url, nbk.raise_latest, nbk.run_channel,
           nbk.ban_ke_cong_khai, nbk.kiem_da_noi, nbk.kiem_sau):
    if _f.__defaults__:
        _f.__defaults__ = tuple(_cam_mang if d is _f.__globals__["http"] else d for d in _f.__defaults__)


class T(unittest.TestCase):
    def test_load_config(self):
        self.assertEqual(CFG["repo"], "tsumind-org/tsudisk")
        bad = [
            ({**RAW, "version_raise": None}, "version_raise"),
            ({**RAW, "version_raise": {"na": "chỉ cửa hàng"}}, "na"),
            ({**RAW, "product": "Tsu Disk"}, "product"),
            ({**RAW, "version_raise": {**RAW["version_raise"], "winget": "x"}}, "winget"),
            ({**RAW, "version_raise": {**RAW["version_raise"], "scoop": {"manifest": "x", "asset": "x.exe"}}}, "version"),
        ]
        for raw, m in bad:
            with self.assertRaisesRegex(nbk.Loi, m):
                nbk.load_config(raw, "a/b")
        with self.assertRaisesRegex(nbk.Loi, "repo"):
            nbk.load_config(RAW, None)
        self.assertEqual(nbk.load_config({**RAW, "version_raise": {**RAW["version_raise"], "repo": "TsuGameLabs/x"}}, "a/b")["repo"], "TsuGameLabs/x")

    def test_tien_ich(self):
        self.assertGreater(nbk.cmp_version("26.12.0101", "26.11.2501"), 0)
        self.assertLess(nbk.cmp_version("26.9.0101", "26.12.0101"), 0)
        self.assertEqual(nbk.cmp_version("26.12.0101", "26.12.0101"), 0)
        for u, m in [("https://github.com/o/x/releases/latest", "releases/latest"), ("https://evil.example/x", "ngoài"), ("http://github.com/x", "ngoài")]:
            with self.assertRaisesRegex(nbk.Loi, m):
                nbk.assert_allowed_url(u)
        self.assertEqual(nbk.winget_dir("tsumind.TsuDisk"), "manifests/t/tsumind/TsuDisk")
        self.assertEqual(nbk.che_bang(TOKEN)(f"a {TOKEN} b"), "a *** b")

    def test_scoop_url(self):
        ok = "https://github.com/tsumind-org/tsudisk/releases/download/v26.12.0101/tsudisk_26.12.0101_windows-x64-portable.exe"
        self.assertEqual(nbk.scoop_download_url({"version": "26.12.0101", "architecture": {"64bit": {"url": ok + "#/tsudisk.exe"}}}, CFG, "26.12.0101"), ok)
        self.assertIsNone(nbk.scoop_download_url({"version": "26.11.2501", "url": ok}, CFG, "26.12.0101"))
        self.assertIsNone(nbk.scoop_download_url({"version": "26.12.0101", "url": "https://github.com/tsumind-org/tsudisk/releases/latest/download/x.exe"}, CFG, "26.12.0101"))

    def test_raise_200(self):
        g = Gia({EP: (200, {"ok": True})})
        self.assertEqual(nbk.raise_latest(CFG, "github", "26.12.0101", URL, TOKEN, g), ("raised", None))
        _, _, h, body = g.calls[0]
        self.assertEqual(h["x-versions-token"], TOKEN)
        self.assertEqual(json.loads(body), {"latest": "26.12.0101", "url": URL})

    def test_raise_loi(self):
        with self.assertRaisesRegex(nbk.Loi, "chuyển hướng"):
            nbk.raise_latest(CFG, "github", "26.12.0101", URL, TOKEN, Gia({EP: (302, "")}))
        self.assertEqual(nbk.raise_latest(CFG, "github", "26.12.0101", URL, TOKEN, Gia({EP: (409, {"error": "version_not_newer", "current": "26.12.0201"})})), ("higher", "26.12.0201"))
        with self.assertRaises(nbk.Loi) as c:
            nbk.raise_latest(CFG, "github", "26.12.0101", URL, TOKEN, Gia({EP: (401, f"bad {TOKEN}")}))
        self.assertNotIn(TOKEN, str(c.exception))
        self.assertIn("401", str(c.exception))
        with self.assertRaisesRegex(nbk.Loi, "TSU_VERSIONS_TOKEN"):
            nbk.raise_latest(CFG, "github", "26.12.0101", URL, "", Gia({}))

    def _oidc(self, url="https://oidc.gia.example/xin?v=1"):
        goc = {k: os.environ.get(k) for k in ("ACTIONS_ID_TOKEN_REQUEST_URL", "ACTIONS_ID_TOKEN_REQUEST_TOKEN")}

        def tra():
            for k, v in goc.items():
                os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)
        self.addCleanup(tra)
        os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"], os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"] = url, "yeu-cau-gia-not-real"

    def test_oidc_raise(self):
        self._oidc()
        so, dem = [0], [0]

        def cap():
            so[0] += 1
            return 200, {"value": f"oidc-gia-not-real-{so[0]}"}

        def nhan():
            dem[0] += 1
            return (503, {"error": "oidc_keys_unavailable"}) if dem[0] == 1 else (200, {})
        g = Gia({"https://oidc.gia.example/": cap, EP_OIDC: nhan})
        self.assertEqual(nbk.raise_latest(CFG, "github", "26.12.0101", URL, nbk.OIDC, g, sleep=lambda x: None), ("raised", None))
        xin = [c for c in g.calls if c[0] == "GET"]
        post = [c for c in g.calls if c[0] == "POST"]
        self.assertTrue(xin[0][1].endswith("&audience=https%3A%2F%2Ftsumind.com%2Fapi%2Fversions%2Fraise-oidc"))
        self.assertEqual([c[2]["x-versions-oidc"] for c in post], ["oidc-gia-not-real-1", "oidc-gia-not-real-2"])  # token mới mỗi lượt
        self.assertFalse([c for c in post if "x-versions-token" in c[2] or "authorization" in c[2]])
        self.assertTrue(all(c[1].startswith(EP_OIDC) for c in post))
        # máy chủ dội lại token ⇒ che
        with self.assertRaises(nbk.Loi) as c:
            nbk.raise_latest(CFG, "github", "26.12.0101", URL, nbk.OIDC, Gia({"https://oidc.gia.example/": cap, EP_OIDC: lambda: (401, f"bad oidc-gia-not-real-{so[0]}")}))
        self.assertNotIn("oidc-gia-not-real", str(c.exception))
        # GitHub từ chối hoặc trả thứ lạ ⇒ lỗi chỉ có mã, không có thân, không POST
        for tra_loi in ((403, "than-tra-loi-bi-mat"), (200, {"value": ""}), (200, [1]), (200, {"value": "a b\nc"})):
            g = Gia({"https://oidc.gia.example/": tra_loi})
            with self.assertRaisesRegex(nbk.Loi, "không cấp token OIDC") as c:
                nbk.raise_latest(CFG, "github", "26.12.0101", URL, nbk.OIDC, g, sleep=lambda x: self.fail("lỗi cố định không được chờ thử lại"))
            self.assertNotIn("bi-mat", str(c.exception))
            self.assertFalse([x for x in g.calls if x[0] == "POST"])
        # 409 dội lại token ở `current` cũng phải che
        tra = nbk.raise_latest(CFG, "github", "26.12.0101", URL, nbk.OIDC,
                               Gia({"https://oidc.gia.example/": cap, EP_OIDC: lambda: (409, {"error": "version_not_newer", "current": f"oidc-gia-not-real-{so[0]}"})}))
        self.assertEqual(tra[0], "higher")
        self.assertNotIn("oidc-gia-not-real", tra[1])
        # GitHub lỗi tạm ⇒ thử lại
        lan = [0]

        def cap_cham():
            lan[0] += 1
            return (503, "") if lan[0] == 1 else (200, {"value": "oidc-gia-not-real-9"})
        self.assertEqual(nbk.raise_latest(CFG, "github", "26.12.0101", URL, nbk.OIDC,
                                          Gia({"https://oidc.gia.example/": cap_cham, EP_OIDC: (200, {})}), sleep=lambda x: None), ("raised", None))
        self._oidc("http://khong-https.example/?v=1")
        self.assertFalse(nbk.oidc_san_sang())

    def test_oidc_chon_cach_xac_thuc(self):
        """main: có bí mật riêng thì dùng nó; không có mà job có id-token thì OIDC; không có gì thì lỗi."""
        ok = {MANIFEST: (200, {"products": {}}), REL: (200, {"tag_name": "v26.12.0101", "draft": False, "prerelease": False}), EP: (200, {}), EP_OIDC: (200, {}),
              "https://oidc.gia.example/": (200, {"value": "oidc-gia-not-real-1"})}
        a = ["--channel", "github", "--version", "26.12.0101"]
        self._oidc()
        g = Gia(ok)
        self.assertEqual(self._main(a, g)[0], 0)
        self.assertEqual([c[1].startswith(EP) for c in g.calls if c[0] == "POST"], [True])
        g = Gia(ok)
        rc, out = self._main(a, g, token=None)
        self.assertEqual(rc, 0, out)
        self.assertEqual([c[1].startswith(EP_OIDC) for c in g.calls if c[0] == "POST"], [True])
        self.assertNotIn("not-real", out)
        del os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]
        rc, out = self._main(a, Gia(ok), token=None)
        self.assertEqual(rc, 1)
        self.assertIn("id-token: write", out)

    def test_raise_thu_lai(self):
        n = [0]

        def r():
            n[0] += 1
            return (409, {"error": "download_unverified"}) if n[0] < 3 else (200, {})
        self.assertEqual(nbk.raise_latest(CFG, "github", "26.12.0101", URL, TOKEN, Gia({EP: r}), sleep=lambda s: None)[0], "raised")
        self.assertEqual(n[0], 3)

    def test_lo0114_loi_tam_thu_lai(self):
        nhat_ky = []

        def chay(*luot, retries=3, ban="26.12.0101", url=URL):
            it, cho = iter(luot), []

            def r():
                v = next(it)
                if isinstance(v, Exception):
                    raise v
                return v
            g = Gia({EP: r})
            try:
                kq = nbk.raise_latest(CFG, "github", ban, url, TOKEN, g, retries=retries, log=nhat_ky.append, sleep=cho.append)
            except nbk.Loi as e:
                kq = str(e)
            return kq, len(g.calls), len(cho)
        ok = (200, {})
        for tam in ((429, {}), (429, "Too Many Requests"), (502, {"error": "upstream_unavailable"}), (503, ""), (504, "<html>"), (429, "null"), (503, "[]"), nbk.Loi("lỗi mạng: timed out")):
            self.assertEqual(chay(tam, ok), (("raised", None), 2, 1), tam)
        # Hết lượt thì vẫn thất bại, không che lỗi, không lộ token.
        kq, goi, _ = chay(*[(429, {})] * 3, retries=2)
        self.assertIn("429", kq)
        self.assertEqual(goi, 3)
        kq, goi, _ = chay(*[nbk.Loi(f"lỗi mạng {TOKEN}")] * 2, retries=1)
        self.assertNotIn(TOKEN, kq)
        self.assertEqual(goi, 2)
        chay((429, "x" * 295 + TOKEN), ok)  # token nằm ngay chỗ cắt 300 ký tự
        self.assertNotIn("x" * 295 + TOKEN[:3], "".join(nhat_ky))
        self.assertNotIn(TOKEN, "".join(nhat_ky))
        self.assertIn("409", chay((409, "null"))[0])
        self.assertEqual(chay((429, {}), ok, ban=PRE_V, url=URL_PRE), (("raised", None), 2, 1))
        # Máy chủ tự từ chối: báo ngay, không thử lại.
        for that in ((503, {"error": "versions_raise_not_configured"}), (429, {"error": "rate_limited"}), (401, {"error": "invalid_versions_token"}), (500, {})):
            self.assertEqual(chay(that)[1:], (1, 0), that)
        # Lượt đầu đã ghi nhưng mất câu trả lời: 409 cùng số bản là đã nâng, không phải "cao hơn".
        cung = (409, {"error": "version_not_newer", "current": "26.12.0101"})
        self.assertEqual(chay((504, ""), cung)[0], ("raised", None))
        self.assertEqual(chay(cung)[0], ("higher", "26.12.0101"))

    def test_khong_theo_chuyen_huong_that(self):
        # Bộ mở urllib thật: handler trả None ⇒ 3xx thành HTTPError, không có lượt gọi thứ hai.
        h = nbk._KhongChuyenHuong()
        self.assertIsNone(h.redirect_request(urllib.request.Request("https://tsumind.com/x"), None, 302, "Found", {}, "https://evil.example/"))

    def test_tra_loi_dut_giua_chung(self):
        """Thân ngắn hơn Content-Length hoặc dòng trạng thái hỏng là lỗi tạm (Loi), không văng traceback."""
        for tra in (b"HTTP/1.1 200 OK\r\nContent-Length: 50\r\n\r\n{", b"gia-tri-giu-kin\r\n\r\n",
                    b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n\r\n32\r\n{"):
            with self.subTest(tra=tra), socket.create_server(("127.0.0.1", 0)) as s:
                def phuc_vu():
                    c, _ = s.accept()
                    with c:
                        c.recv(65536)
                        c.sendall(tra)
                t = threading.Thread(target=phuc_vu, daemon=True)
                t.start()
                with self.assertRaises(nbk.Loi) as loi:
                    _HTTP_THAT("GET", f"http://127.0.0.1:{s.getsockname()[1]}/", timeout=5)
                t.join(5)
                self.assertNotIn("giu-kin", str(loi.exception))

    def test_latest_release_than_rong(self):
        """200 mà thân rỗng là lỗi, không phải 'chưa có bản chính thức' (cổng không được đạt nhầm)."""
        loi, _ = nbk.kiem_da_noi(CFG, "26.12.0101", http_fn=lambda *a, **k: (200, ""))
        self.assertTrue(any("không có tag_name" in x for x in loi), loi)

    def test_github_tra_loi_hong(self):
        """Thân rỗng, không phải JSON hay sai kiểu là lỗi, không phải 'chưa có bản nào'."""
        for than in ("", "<html>", "null"):
            with self.subTest(than=than), self.assertRaisesRegex(nbk.Loi, "không phải danh sách"):
                nbk.latest_prerelease(CFG, http_fn=lambda *a, **k: (200, than))
        for than in ("[]", "null", "1"):
            with self.subTest(than=than), self.assertRaisesRegex(nbk.Loi, "không có tag_name"):
                nbk.latest_release(CFG, http_fn=lambda *a, **k: (200, than))
        for than in ("", "<html>", "{}", "null", "[]", "1", '{"tag_name": "v1.0"}'):
            with self.subTest(than=than), self.assertRaisesRegex(nbk.Loi, "không có tag_name"):
                nbk.resolve_channel_url(CFG, "github", "26.12.0101", http_fn=lambda *a, **k: (200, than))
        for than in ("", "<html>", "{}", "null", "[]", "1"):
            with self.subTest(than=than), self.assertRaisesRegex(nbk.Loi, "không phải manifest"):
                nbk.resolve_channel_url(CFG, "scoop", "26.12.0101", http_fn=lambda *a, **k: (200, than))

    def test_run_github(self):
        g = Gia({MANIFEST: ban_ke("26.12.0101")})
        self.assertRegex(nbk.run_channel(CFG, "github", "26.12.0101", TOKEN, http_fn=g), r"bỏ qua github: bản kê đang ở 26\.12\.0101")
        self.assertEqual(len(g.calls), 1)
        self.assertRegex(nbk.run_channel(CFG, "github", "26.12.0101", TOKEN, http_fn=Gia({MANIFEST: ban_ke("26.11.2501"), REL: (200, {"tag_name": "v26.12.0101", "draft": True})})), "nháp")
        g = Gia({MANIFEST: ban_ke("26.11.2501"), REL: (200, {"tag_name": "v26.12.0101", "draft": False}), EP: (200, {})})
        self.assertRegex(nbk.run_channel(CFG, "github", "26.12.0101", TOKEN, http_fn=g), "đã nâng github")
        self.assertIn(b"releases/tag/v26.12.0101", g.calls[-1][3])

    def test_run_ban_ke_loi_van_goi(self):
        def hong():
            raise nbk.Loi("mạng")
        g = Gia({MANIFEST: hong, REL: (200, {"tag_name": "v26.12.0101"}), EP: (200, {})})
        self.assertRegex(nbk.run_channel(CFG, "github", "26.12.0101", TOKEN, http_fn=g), "đã nâng")

    def test_run_kenh_khac(self):
        w = Gia({MANIFEST: ban_ke(None), "https://api.github.com/repos/microsoft/winget-pkgs/contents/manifests/t/tsumind/TsuDisk/26.12.0101": (404, "")})
        self.assertRegex(nbk.run_channel(CFG, "winget", "26.12.0101", TOKEN, http_fn=w), "PR chưa gộp")
        s = Gia({MANIFEST: ban_ke(None), "https://api.github.com/repos/tsumind-org/scoop-bucket/contents/bucket/tsudisk.json": (200, {"version": "26.11.2501"})})
        self.assertRegex(nbk.run_channel(CFG, "scoop", "26.12.0101", TOKEN, http_fn=s), r"chưa phải 26\.12\.0101")
        self.assertRegex(nbk.run_channel(CFG, "play", "26.12.0101", TOKEN, http_fn=Gia({})), "cửa hàng")
        lone = nbk.load_config({**RAW, "channels": ["github"]}, "tsumind-org/tsudisk")
        with self.assertRaisesRegex(nbk.Loi, "không có trong"):
            nbk.run_channel(lone, "scoop", "26.12.0101", TOKEN, http_fn=Gia({}))

    def test_latest_release(self):
        u = "https://api.github.com/repos/tsumind-org/tsudisk/releases/latest"
        self.assertEqual(nbk.latest_release(CFG, http_fn=Gia({u: (200, {"tag_name": "v26.12.0101"})})), "26.12.0101")
        with self.assertRaisesRegex(nbk.Loi, "chính thức"):
            nbk.latest_release(CFG, http_fn=Gia({u: (200, {"tag_name": "v1.2.3"})}))

    def test_lo0030_token_xuong_dong(self):
        gia = "test-token-not-real-0030"
        for xau in (gia + "\x07x", "a\nb" + gia, "\t" + gia + "\r\nz"):
            os.environ["TSU_VERSIONS_TOKEN"] = xau
            loi = io.StringIO()
            with contextlib.redirect_stderr(loi), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(nbk.main(["--version", "26.12.0101", "--channel", "github"]), 1)
            self.assertNotIn(gia, loi.getvalue())
            self.assertIn("không in được", loi.getvalue())
        os.environ["TSU_VERSIONS_TOKEN"] = gia + "\n"
        self.assertEqual(nbk.token_sach("TSU_VERSIONS_TOKEN"), gia)
        del os.environ["TSU_VERSIONS_TOKEN"]
        che = nbk.che_bang(gia + "\n")
        self.assertNotIn(gia, che(repr((gia + "\n").encode())) + che(json.dumps(gia + "\n")) + che(repr(gia + "\n")))

    def test_lo0030_fullmatch_va_release_thieu(self):
        self.assertIsNone(nbk.VERSION_RE.fullmatch("26.12.0101\n"))
        with self.assertRaisesRegex(nbk.Loi, "sai khuôn"):
            nbk.raise_latest(CFG, "github", "26.12.0101\n", URL, "test-token-not-real")
        g = Gia({MANIFEST: (200, ban_ke("26.12.0100")), REL: (404, {})})
        self.assertIn("bỏ qua", nbk.run_channel(CFG, "github", "26.12.0101", "test-token-not-real", http_fn=g))
        cho = []
        with self.assertRaisesRegex(nbk.Loi, "kiểm lại số bản"):
            nbk.run_channel(CFG, "github", "26.12.0101", "test-token-not-real", http_fn=g, bat_buoc_release=True, sleep=cho.append)
        self.assertEqual(len(cho), 2)

    def test_lo0031_ma_may_doc_khong_phu_thuoc_cau_chu(self):
        g = Gia({MANIFEST: (200, ban_ke("26.12.0100")), REL: (404, {})})
        self.assertEqual(nbk.resolve_channel_url(CFG, "github", "26.12.0101", http_fn=g)["ma"], nbk.MA_THIEU_RELEASE)
        nhap = Gia({REL: (200, {"tag_name": "v26.12.0101", "draft": True})})
        self.assertEqual(nbk.resolve_channel_url(CFG, "github", "26.12.0101", http_fn=nhap)["ma"], nbk.MA_RELEASE_NHAP)
        goc = nbk.resolve_channel_url

        def doi_chu(*a, **k):
            r = goc(*a, **k)
            if "skip" in r:
                r["skip"] = "câu chữ đã đổi hoàn toàn"
            return r
        nbk.resolve_channel_url = doi_chu
        try:
            cho = []
            with self.assertRaisesRegex(nbk.Loi, "câu chữ đã đổi"):
                nbk.run_channel(CFG, "github", "26.12.0101", "test-token-not-real", http_fn=g, bat_buoc_release=True, sleep=cho.append)
            self.assertEqual(len(cho), 2)
            # Release nháp: không phải "thiếu Release" ⇒ không thử lại, không lỗi, chỉ bỏ qua
            g2 = Gia({MANIFEST: (200, ban_ke("26.12.0100")), REL: (200, {"tag_name": "v26.12.0101", "prerelease": True})})
            cho2 = []
            self.assertIn("bỏ qua", nbk.run_channel(CFG, "github", "26.12.0101", "test-token-not-real", http_fn=g2,
                                                    bat_buoc_release=True, sleep=cho2.append))
            self.assertEqual(cho2, [])
        finally:
            nbk.resolve_channel_url = goc

    def test_lo0037_chua_co_release_chinh_thuc(self):
        g = Gia({LATEST: (404, {"message": "Not Found"}), RELS: (200, []), REPO: (200, {})})
        self.assertIsNone(nbk.latest_release(CFG, http_fn=g))
        goc, goc_pre = nbk.latest_release, nbk.latest_prerelease
        nbk.latest_release = lambda cfg, gh_token="", http_fn=None: goc(cfg, gh_token, g)
        nbk.latest_prerelease = lambda cfg, gh_token="", http_fn=None: goc_pre(cfg, gh_token, g)
        os.environ["TSU_VERSIONS_TOKEN"] = TOKEN
        os.environ["GITHUB_REPOSITORY"] = "tsumind-org/tsudisk"
        ra = io.StringIO()
        try:
            with tam_cfg() as f, contextlib.redirect_stdout(ra), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(nbk.main(["--config", f, "--channel", "tu-dong", "--version", "tu-release"]), 0)
        finally:
            nbk.latest_release, nbk.latest_prerelease = goc, goc_pre
            del os.environ["TSU_VERSIONS_TOKEN"]
        self.assertIn("chưa có Release chính thức", ra.getvalue())
        self.assertFalse([c for c in g.calls if c[0] == "POST"])
        # 404 mà repo cũng không đọc được (riêng tư/sai tên) ⇒ lỗi, không coi là "chưa có Release" (đóng an toàn)
        with self.assertRaisesRegex(nbk.Loi, "repo không đọc được"):
            nbk.latest_release(CFG, http_fn=Gia({LATEST: (404, {}), REPO: (404, {})}))
        self.assertTrue(nbk.kiem_da_noi(CFG, "26.12.0201", http_fn=Gia({LATEST: (404, {}), REPO: (404, {})}))[0])
        # chạy lại cùng phiên bản ⇒ lưu ý riêng, không nói "bản đầu tiên"
        loi, ly = nbk.kiem_da_noi(CFG, "26.12.0101", http_fn=Gia({LATEST: (200, {"tag_name": "v26.12.0101"})}))
        self.assertEqual(loi, [])
        self.assertTrue(any("chạy lại cùng phiên bản" in m for m in ly))
        # lỗi khác 404 vẫn là lỗi
        with self.assertRaises(nbk.Loi):
            nbk.latest_release(CFG, http_fn=Gia({LATEST: (500, {})}))

    def test_hd0211_kiem_da_noi(self):
        rel = (200, {"tag_name": "v26.12.0101"})
        # bản kê github = Release mới nhất ⇒ đạt; scoop/winget thiếu chỉ lưu ý
        loi, ly = nbk.kiem_da_noi(CFG, "26.12.0201", http_fn=Gia({LATEST: rel, MANIFEST: ban_ke("26.12.0101")}))
        self.assertEqual(loi, [])
        self.assertTrue(any("scoop" in m for m in ly) and any("winget" in m for m in ly))
        # bản kê thiếu sản phẩm (lỗi tsuscan) ⇒ trượt
        loi, _ = nbk.kiem_da_noi(CFG, "26.12.0201", http_fn=Gia({LATEST: rel, MANIFEST: (200, {"products": {}})}))
        self.assertTrue(any("CHƯA BAO GIỜ" in m for m in loi))
        # bản kê thấp hơn Release mới nhất ⇒ trượt
        loi, _ = nbk.kiem_da_noi(CFG, "26.12.0201", http_fn=Gia({LATEST: rel, MANIFEST: ban_ke("26.11.3001")}))
        self.assertTrue(any("chưa được nâng" in m for m in loi))
        # không đọc được bản kê ⇒ trượt (đóng an toàn)
        loi, _ = nbk.kiem_da_noi(CFG, "26.12.0201", http_fn=Gia({LATEST: rel, MANIFEST: (503, "")}))
        self.assertTrue(loi)
        # bản chính thức đầu tiên (404) ⇒ đạt, không đọc bản kê
        g = Gia({LATEST: (404, {}), REPO: (200, {})})
        self.assertEqual(nbk.kiem_da_noi(CFG, "26.12.0201", http_fn=g)[0], [])
        self.assertFalse([c for c in g.calls if c[1].startswith(MANIFEST)])
        # Release mới nhất khuôn thẻ cũ ⇒ coi như chưa có bản chính thức, lưu ý
        loi, ly = nbk.kiem_da_noi(CFG, "26.12.0201", http_fn=Gia({LATEST: (200, {"tag_name": "tsudev-cwico-v26.11.10.2"})}))
        self.assertEqual(loi, [])
        self.assertTrue(any("không phải bản chính thức" in m for m in ly))
        # GitHub API lỗi ⇒ trượt
        self.assertTrue(nbk.kiem_da_noi(CFG, "26.12.0201", http_fn=Gia({LATEST: (500, {})}))[0])

    def test_hd0211_kiem_sau(self):
        self.assertIn("26.12.0101", nbk.kiem_sau(CFG, "26.12.0101", http_fn=Gia({MANIFEST: ban_ke("26.12.0101")})))
        self.assertIn("26.12.0102", nbk.kiem_sau(CFG, "26.12.0101", http_fn=Gia({MANIFEST: ban_ke("26.12.0102")})))
        cho = []
        with self.assertRaisesRegex(nbk.Loi, "chưa thấy"):
            nbk.kiem_sau(CFG, "26.12.0101", http_fn=Gia({MANIFEST: ban_ke("26.12.0100")}), retries=2, sleep=cho.append)
        self.assertEqual(len(cho), 2)
        # CDN chậm: lượt đầu cũ, lượt sau mới ⇒ đạt
        luot = iter([ban_ke("26.12.0100"), ban_ke("26.12.0101")])
        self.assertIn("26.12.0101", nbk.kiem_sau(CFG, "26.12.0101", http_fn=Gia({MANIFEST: lambda: next(luot)}), sleep=lambda x: None))

    def test_hd0211_main_kiem_khong_can_token(self):
        os.environ.pop("TSU_VERSIONS_TOKEN", None)
        os.environ["GITHUB_REPOSITORY"] = "tsumind-org/tsudisk"
        goc = nbk.latest_release
        g = Gia({LATEST: (404, {}), REPO: (200, {})})
        nbk.latest_release = lambda cfg, gh_token="", http_fn=None: goc(cfg, gh_token, g)
        try:
            with tam_cfg() as f, contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(nbk.main(["--kiem-da-noi", "--config", f, "--version", "26.12.0101-beta.1"]), 0)
            with tam_cfg() as f, contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(nbk.main(["--kiem-sau", "--config", f, "--version", "26.12.0101-rc.1"]), 0)
                self.assertEqual(nbk.main(["--kiem-da-noi", "--config", f, "--version", "26.12.0101\n"]), 1)
        finally:
            nbk.latest_release = goc
        self.assertTrue(g.calls)

    # ---- HD-0212: latest_pre (máy chủ hỗ trợ từ 15/12/2026) ----
    def test_hd0212_khuon_va_so_sanh(self):
        for v in ("26.12.1501-beta.1", "26.12.1501-beta.999"):
            self.assertTrue(nbk.PRE_RE.fullmatch(v), v)
        for v in ("26.12.1501-beta.0", "26.12.1501-beta.01", "26.12.1501-beta.1000", "26.12.1501-rc.1", "26.12.1501-beta.1\n"):
            self.assertFalse(nbk.PRE_RE.fullmatch(v), v)
        self.assertEqual(nbk.cmp_pre("26.12.1501-beta.10", "26.12.1501-beta.9"), 1)
        self.assertEqual(nbk.cmp_pre("26.12.1501-beta.1", "26.12.1601-beta.1"), -1)
        self.assertEqual(nbk.cmp_pre("26.12.1501-beta.3", "26.12.1501-beta.3"), 0)

    def test_hd0212_raise_pre_2xx_than_dung(self):
        g = Gia({EP: (201, {})})
        self.assertEqual(nbk.raise_latest(CFG, "github", PRE_V, URL_PRE, TOKEN, g)[0], "raised")
        body = json.loads(g.calls[0][3])
        self.assertEqual(body, {"latest_pre": PRE_V, "url": URL_PRE})  # KHÔNG kèm latest

    def test_hd0212_raise_pre_loi(self):
        # 400 ambiguous_version ⇒ lỗi, không lộ token
        with self.assertRaises(nbk.Loi) as c:
            nbk.raise_latest(CFG, "github", PRE_V, URL_PRE, TOKEN, Gia({EP: (400, {"error": "ambiguous_version", "echo": TOKEN})}))
        self.assertNotIn(TOKEN, str(c.exception))
        # 409 version_not_newer ⇒ bản kê đang cao hơn
        self.assertEqual(nbk.raise_latest(CFG, "github", PRE_V, URL_PRE, TOKEN,
                                          Gia({EP: (409, {"error": "version_not_newer", "current": "26.12.1501-beta.5"})})),
                         ("higher", "26.12.1501-beta.5"))
        # 409 download_unverified ⇒ thử lại rồi đạt
        luot = iter([(409, {"error": "download_unverified", "reason": "hết lượt gọi"}), (200, {})])
        cho = []
        self.assertEqual(nbk.raise_latest(CFG, "github", PRE_V, URL_PRE, TOKEN, Gia({EP: lambda: next(luot)}), retry_delay=3600,
                                          sleep=cho.append)[0], "raised")
        self.assertEqual(cho, [3600])
        # kênh khác github ⇒ từ chối TRƯỚC khi gọi máy chủ
        g = Gia({})
        with self.assertRaisesRegex(nbk.Loi, "chỉ nâng kênh github"):
            nbk.raise_latest(CFG, "scoop", PRE_V, URL_PRE, TOKEN, g)
        with self.assertRaisesRegex(nbk.Loi, "chỉ nâng kênh github"):
            nbk.run_channel(CFG, "winget", PRE_V, TOKEN, http_fn=g)
        self.assertEqual(g.calls, [])
        # khuôn sai ⇒ lỗi, không gọi
        for v in ("26.12.1501-beta.0", "26.12.1501-beta.01"):
            with self.assertRaisesRegex(nbk.Loi, "sai khuôn"):
                nbk.raise_latest(CFG, "github", v, URL_PRE, TOKEN, g)
        self.assertEqual(g.calls, [])

    def test_hd0212_run_channel_pre(self):
        bk_pre = lambda pre: (200, {"products": {"tsudisk": {"channels": {"github": {"latest_pre": pre, "url_pre": URL_PRE}}}}})
        # kênh chỉ có latest_pre (chưa có bản chính thức), thấp hơn ⇒ kiểm Release pre-release ⇒ nâng
        g = Gia({MANIFEST: bk_pre("26.12.1501-beta.1"), REL_PRE: (200, {"tag_name": "v" + PRE_V, "draft": False, "prerelease": True}), EP: (200, {})})
        self.assertIn("đã nâng github latest_pre", nbk.run_channel(CFG, "github", PRE_V, TOKEN, http_fn=g))
        # bản kê đã >= ⇒ bỏ qua, không POST (beta.10 > beta.2 theo số)
        g = Gia({MANIFEST: bk_pre("26.12.1501-beta.10")})
        self.assertIn("bỏ qua github", nbk.run_channel(CFG, "github", PRE_V, TOKEN, http_fn=g))
        self.assertFalse([c for c in g.calls if c[0] == "POST"])
        # Release không đánh dấu pre-release ⇒ bỏ qua với mã riêng; còn nháp ⇒ bỏ qua
        g = Gia({MANIFEST: (200, {"products": {}}), REL_PRE: (200, {"tag_name": "v" + PRE_V, "draft": False, "prerelease": False})})
        self.assertEqual(nbk.resolve_channel_url(CFG, "github", PRE_V, http_fn=g)["ma"], nbk.MA_KHONG_PHAI_THU)
        g = Gia({REL_PRE: (200, {"tag_name": "v" + PRE_V, "draft": True, "prerelease": True})})
        self.assertEqual(nbk.resolve_channel_url(CFG, "github", PRE_V, http_fn=g)["ma"], nbk.MA_RELEASE_NHAP)
        # bản chính thức không bị ảnh hưởng bởi latest_pre trên bản kê
        g = Gia({MANIFEST: bk_pre("26.12.1501-beta.9"), REL: (200, {"tag_name": "v26.12.0101", "draft": False, "prerelease": False}), EP: (200, {})})
        self.assertIn("đã nâng github", nbk.run_channel(CFG, "github", "26.12.0101", TOKEN, http_fn=g))
        self.assertEqual(json.loads([c for c in g.calls if c[0] == "POST"][0][3])["latest"], "26.12.0101")

    def test_hd0212_ban_ke_chi_co_latest_pre(self):
        bk = {"products": {"tsudisk": {"channels": {"github": {"latest_pre": PRE_V, "url_pre": URL_PRE}}}}}
        self.assertIsNone(nbk.latest_tren_ban_ke(bk, CFG, "github"))
        self.assertEqual(nbk.truong_tren_ban_ke(bk, CFG, "github", "latest_pre"), PRE_V)
        self.assertIsNone(nbk.current_latest(CFG, "github", Gia({MANIFEST: (200, bk)})))
        self.assertEqual(nbk.current_latest(CFG, "github", Gia({MANIFEST: (200, bk)}), "latest_pre"), PRE_V)
        # --kiem-sau bản thử đọc latest_pre
        self.assertIn(PRE_V, nbk.kiem_sau(CFG, PRE_V, http_fn=Gia({MANIFEST: (200, bk)})))
        with self.assertRaisesRegex(nbk.Loi, "latest_pre"):
            nbk.kiem_sau(CFG, "26.12.1501-beta.3", http_fn=Gia({MANIFEST: (200, bk)}), retries=0)
        # --kiem-da-noi: chỉ có pre-release (releases/latest 404) ⇒ đạt kèm lưu ý
        self.assertEqual(nbk.kiem_da_noi(CFG, PRE_V, http_fn=Gia({LATEST: (404, {}), REPO: (200, {})}))[0], [])

    def test_hd0212_latest_prerelease(self):
        ds = [
            {"tag_name": "v26.12.1501-beta.9", "draft": True, "prerelease": True},
            {"tag_name": "v26.12.1501-beta.2", "draft": False, "prerelease": True},
            {"tag_name": "v26.12.1501-beta.10", "draft": False, "prerelease": True},
            {"tag_name": "v26.12.1601-rc.1", "draft": False, "prerelease": True},
            {"tag_name": "v26.12.1701", "draft": False, "prerelease": False},
        ]
        self.assertEqual(nbk.latest_prerelease(CFG, http_fn=Gia({RELS: (200, ds)})), "26.12.1501-beta.10")
        self.assertIsNone(nbk.latest_prerelease(CFG, http_fn=Gia({RELS: (200, [])})))
        with self.assertRaises(nbk.Loi):
            nbk.latest_prerelease(CFG, http_fn=Gia({RELS: (403, {"message": "rate limit"})}))
        with self.assertRaisesRegex(nbk.Loi, "không phải danh sách"):
            nbk.latest_prerelease(CFG, http_fn=Gia({RELS: (200, {"message": "x"})}))

    def _main(self, argv, g, token=TOKEN):
        goc, goc_pre = nbk.latest_release, nbk.latest_prerelease
        goc_run = nbk.run_channel
        nbk.latest_release = lambda cfg, gh_token="", http_fn=None: goc(cfg, gh_token, g)
        nbk.latest_prerelease = lambda cfg, gh_token="", http_fn=None: goc_pre(cfg, gh_token, g)
        nbk.run_channel = lambda *a, **k: goc_run(*a, **{**k, "http_fn": g, "sleep": lambda x: None})
        os.environ["TSU_VERSIONS_TOKEN"] = token or ""
        os.environ["GITHUB_REPOSITORY"] = "tsumind-org/tsudisk"
        ra, loi = io.StringIO(), io.StringIO()
        try:
            with tam_cfg() as f, contextlib.redirect_stdout(ra), contextlib.redirect_stderr(loi):
                rc = nbk.main(["--config", f] + argv)
        finally:
            nbk.latest_release, nbk.latest_prerelease, nbk.run_channel = goc, goc_pre, goc_run
            del os.environ["TSU_VERSIONS_TOKEN"]
        self.assertNotIn(TOKEN, ra.getvalue() + loi.getvalue())
        return rc, ra.getvalue() + loi.getvalue()

    def test_hd0212_main(self):
        ok = {MANIFEST: (200, {"products": {}}), REL_PRE: (200, {"tag_name": "v" + PRE_V, "draft": False, "prerelease": True}), EP: (200, {})}
        # tu-dong + bản thử ⇒ chỉ github, kênh khác in "bỏ qua", không gọi máy chủ cho chúng
        g = Gia(dict(ok))
        rc, out = self._main(["--channel", "tu-dong", "--version", PRE_V], g)
        self.assertEqual(rc, 0, out)
        self.assertIn("đã nâng github latest_pre", out)
        self.assertEqual([c[1] for c in g.calls if c[0] == "POST"], [EP])
        # --channel scoop + bản thử ⇒ lỗi trước khi gọi
        g = Gia({})
        rc, out = self._main(["--channel", "scoop", "--version", PRE_V], g)
        self.assertEqual((rc, g.calls), (1, []))
        # khuôn sai ⇒ lỗi; -rc.N ⇒ bỏ qua mã 0
        for v, mong in (("26.12.1501-beta.0", 0), ("26.12.1501-beta.01", 0), ("26.12.1501-beta.1000", 0), ("26.12.1501-alpha.1", 1),
                        ("26.12.1501-rc.1", 0), ("26.12.1501-beta.1\n", 1)):
            g = Gia({})
            self.assertEqual(self._main(["--channel", "github", "--version", v], g)[0], mong, v)
            self.assertEqual(g.calls, [])
        # tu-release, repo chỉ có pre-release ⇒ chọn pre-release mới nhất và nâng latest_pre
        g = Gia({LATEST: (404, {}), RELS: (200, [{"tag_name": "v" + PRE_V, "draft": False, "prerelease": True}]), **ok, REPO: (200, {})})
        rc, out = self._main(["--channel", "tu-dong", "--version", "tu-release"], g)
        self.assertEqual(rc, 0, out)
        self.assertIn("chọn pre-release mới nhất", out)
        self.assertEqual(json.loads([c for c in g.calls if c[0] == "POST"][0][3]), {"latest_pre": PRE_V, "url": URL_PRE})
        # --pre với bản chính thức ⇒ lỗi
        self.assertEqual(self._main(["--channel", "github", "--version", "26.12.0101", "--pre"], Gia({}))[0], 1)
        # tu-release --pre, đã có bản chính thức CŨ hơn beta ⇒ nâng latest_pre
        rel_moi = (200, [{"tag_name": "v" + PRE_V, "draft": False, "prerelease": True}])
        g = Gia({LATEST: (200, {"tag_name": "v26.12.0101"}), RELS: rel_moi, **ok})
        rc, out = self._main(["--channel", "github", "--version", "tu-release", "--pre"], g)
        self.assertEqual(rc, 0, out)
        self.assertEqual(len([c for c in g.calls if c[0] == "POST"]), 1)
        # tu-release --pre, beta còn sót có gốc <= bản chính thức ⇒ bỏ qua, không POST
        g = Gia({LATEST: (200, {"tag_name": "v26.12.1701"}), RELS: rel_moi, **ok})
        rc, out = self._main(["--channel", "github", "--version", "tu-release", "--pre"], g)
        self.assertEqual(rc, 0, out)
        self.assertIn("không mới hơn bản chính thức", out)
        self.assertFalse([c for c in g.calls if c[0] == "POST"])
        # tu-release --pre, không có pre-release nào ⇒ bỏ qua mã 0
        g = Gia({LATEST: (200, {"tag_name": "v26.12.0101"}), RELS: (200, []), **ok})
        rc, out = self._main(["--channel", "github", "--version", "tu-release", "--pre"], g)
        self.assertEqual(rc, 0, out)
        self.assertIn("bỏ qua", out)
        self.assertFalse([c for c in g.calls if c[0] == "POST"])
        # tu-dong + bản thử mà channels không có github ⇒ lỗi trước khi gọi
        goc_cfg = nbk.load_config
        nbk.load_config = lambda raw, env: {**goc_cfg(raw, env), "channels": ["scoop", "winget"]}
        try:
            g = Gia({})
            self.assertEqual(self._main(["--channel", "tu-dong", "--version", PRE_V], g)[0], 1)
            self.assertEqual(g.calls, [])
        finally:
            nbk.load_config = goc_cfg

if __name__ == "__main__":
    unittest.main(verbosity=1)
