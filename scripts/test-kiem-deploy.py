#!/usr/bin/env python3
"""Kiểm thử kiem-deploy.py với máy chủ HTTP cục bộ."""
import http.server
import pathlib
import subprocess
import sys
import tempfile
import threading

SCRIPT = pathlib.Path(__file__).resolve().parent / "kiem-deploy.py"
DAT = HONG = 0
TRANG = {"index.html": b"<h1>moi</h1>", "tai-ve/index.html": b"tai ve", "lien-he.html": b"lien he", "404.html": b"khong co",
         "theme.js": b"moi()", "_headers": b"/*", "version.json": b'{"commit":"b"}'}


def xem(ten, dk, them=""):
    global DAT, HONG
    DAT, HONG = DAT + bool(dk), HONG + (not dk)
    print("  %s   %s%s" % ("ĐẠT  " if dk else "TRƯỢT", ten, "" if dk else " | " + them[-300:]))


def may_chu(tra_loi):
    class X(http.server.BaseHTTPRequestHandler):
        dem = 0

        def do_GET(self):
            X.dem += 1
            ma, than, dau = tra_loi(self.path, X.dem)
            self.send_response(ma)
            for k, v in dau.items():
                self.send_header(k, v)
            self.send_header("Content-Length", str(len(than)))
            self.end_headers()
            self.wfile.write(than)

        def log_message(self, *a):
            pass

    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), X)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


MOI = {"/": TRANG["index.html"], "/tai-ve/": TRANG["tai-ve/index.html"], "/lien-he": TRANG["lien-he.html"], "/theme.js": TRANG["theme.js"],
       "/version.json": TRANG["version.json"]}


def dung(p, n):
    return (200, MOI[p], {}) if p in MOI else (404, b"", {})


def main():
    with tempfile.TemporaryDirectory() as g:
        d = pathlib.Path(g)
        for t, s in TRANG.items():
            (d / t).parent.mkdir(exist_ok=True)
            (d / t).write_bytes(s)

        def chay(tra_loi, *them, dist=d):
            s = may_chu(tra_loi)
            r = subprocess.run([sys.executable, "-I", str(SCRIPT), "--dist", str(dist), "--url", "http://127.0.0.1:%d" % s.server_port, *(them or ("--cho", "0"))],
                               capture_output=True, text=True)
            s.shutdown()
            return r.returncode, r.stdout + r.stderr

        ma, ra = chay(dung)
        xem("bản mới đang chạy: xanh, 404.html và _headers không tính", ma == 0 and "5/5" in ra and "LƯU Ý" not in ra, ra)
        ma, ra = chay(lambda p, n: (200, b"<h1>cu</h1>", {}) if p == "/" else dung(p, n))
        xem("bản cũ còn phục vụ với mã 200: đỏ", ma == 1 and "nội dung khác" in ra and "4/5" in ra, ra)
        ma, ra = chay(lambda p, n: (200, b"cu()", {}) if p == "/theme.js" else dung(p, n))
        xem("chỉ tệp JS không băm còn cũ: đỏ", ma == 1 and "/theme.js" in ra, ra)
        ma, ra = chay(lambda p, n: (200, b'{"commit":"a"}', {}) if p == "/version.json" else dung(p, n))
        xem("chỉ dấu bản dựng khác (đổi _headers, Worker): đỏ", ma == 1 and "/version.json" in ra, ra)
        dem = {}

        def lat(p, n):
            dem[p] = dem.get(p, 0) + 1
            return (200, b"cu", {}) if (p, dem[p]) in (("/theme.js", 1), ("/", 2)) else dung(p, n)
        ma, ra = chay(lat, "--cho", "20")
        xem("khớp rồi lại ra bản cũ: lượt kiểm cuối bắt được, chờ tới khi ổn định", ma == 0 and dem["/"] >= 3, ra + str(dem))
        dem.clear()

        def sat_han(p, n):
            dem[p] = dem.get(p, 0) + 1
            return (200, b"cu", {}) if (p == "/theme.js" and dem[p] == 1) or (p == "/" and dem[p] >= 2) else dung(p, n)
        ma, ra = chay(sat_han, "--cho", "3")
        xem("hết giờ đúng lúc phần thử lại vừa khớp: vẫn kiểm toàn bộ, đỏ", ma == 1 and "nội dung khác" in ra, ra + str(dem))
        (d / "version.json").rename(d / "v.txt")
        ma, ra = chay(dung, "--cho", "0", "--bat-buoc-dau")
        xem("--bat-buoc-dau: thiếu version.json là lỗi", ma == 2 and "version.json" in ra, ra)
        (d / "v.txt").rename(d / "version.json")
        ma, ra = chay(lambda p, n: (404, b"", {}) if p in ("/theme.js",) else dung(p, n), "--cho", "0", "--bo-qua", "theme.js")
        xem("--bo-qua cộng thêm vào mặc định", ma == 0 and "4/4" in ra, ra)
        ma, ra = chay(lambda p, n: (404, b"", {}) if p == "/lien-he" else dung(p, n))
        xem("thiếu một trang: đỏ", ma == 1 and "HTTP 404" in ra, ra)
        ma, ra = chay(lambda p, n: (200, b"cu", {}) if n <= 5 else dung(p, n), "--cho", "10")
        xem("bản mới lan chậm: thử lại rồi xanh", ma == 0, ra)
        ma, ra = chay(lambda p, n: (301, b"", {"Location": "/lien-he/"}) if p == "/lien-he" else (200, MOI["/lien-he"], {}) if p == "/lien-he/" else dung(p, n))
        xem("chuyển hướng cùng host: theo", ma == 0, ra)
        ma, ra = chay(lambda p, n: (302, b"", {"Location": "http://localhost:1/"}) if p == "/" else dung(p, n))
        xem("chuyển hướng sang host khác: đỏ, không theo", ma == 1 and "ra ngoài" in ra, ra)
        thu = b'<p><a href="mailto:a@b.vn">a@b.vn</a></p></body>'
        (d / "lien-he.html").write_bytes(thu)
        ma_hoa = "7b" + bytes(x ^ 0x7B for x in b"a@b.vn").hex()
        cf = ('<p><a href="/cdn-cgi/l/email-protection#%s"><span class="__cf_email__" data-cfemail="%s">[email&#160;protected]</span></a></p>'
              '<script data-cfasync="false" src="/cdn-cgi/scripts/5c5dd728/cloudflare-static/email-decode.min.js"></script></body>' % (ma_hoa, ma_hoa)).encode()
        ma, ra = chay(lambda p, n: (200, cf, {}) if p == "/lien-he" else dung(p, n))
        xem("Cloudflare che email: khớp, có LƯU Ý", ma == 0 and "LƯU Ý" in ra and "/lien-he" in ra, ra)
        khac = cf.replace(b"<p>", b"<p>cu ")
        ma, ra = chay(lambda p, n: (200, khac, {}) if p == "/lien-he" else dung(p, n))
        xem("che email mà nội dung khác: vẫn đỏ", ma == 1, ra)
        (d / "lien-he.html").write_bytes(TRANG["lien-he.html"])
        (d / "trong").mkdir()
        ma, ra = chay(dung, dist=d / "trong")
        xem("thư mục dựng rỗng: lỗi dùng, không xanh giả", ma == 2, ra)
        r = subprocess.run([sys.executable, "-I", str(SCRIPT), "--dist", str(d), "--url", "http://tsumind.com"], capture_output=True, text=True)
        xem("http tới máy ngoài: từ chối", r.returncode == 2, r.stderr)
    print("Kết quả: %d đạt, %d hỏng" % (DAT, HONG))
    return 1 if HONG else 0


if __name__ == "__main__":
    sys.exit(main())
