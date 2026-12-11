#!/usr/bin/env python3
"""Kiểm thử check-logo-nen.py (BRAND_ASSETS.md mục 15.1-15.2, HD-0092, HD-0137). Chỉ thư viện chuẩn: tự sinh PNG/SVG trong thư mục tạm."""
from __future__ import annotations

import contextlib
import io
import struct
import subprocess
import sys
import tempfile
import zlib
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("cln", Path(__file__).resolve().parent / "check-logo-nen.py")
cln = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cln)

DAT = 0
TRUOT = 0


def png(rong: int, cao: int, px, kieu: int = 6, sau: int = 8, plte: bytes = b"", trns: bytes = b"", loc: int = 0) -> bytes:
    """px(x, y) trả tuple mẫu theo kieu (RGBA cho 6, RGB cho 2, chỉ số cho 3, xám cho 0)."""
    kenh = {0: 1, 2: 3, 3: 1, 6: 4}[kieu]
    dong_tho = bytearray()
    for y in range(cao):
        mau = []
        for x in range(rong):
            v = px(x, y)
            mau += list(v) if isinstance(v, tuple) else [v]
        if sau == 8:
            hang = bytes(mau)
        else:  # đóng gói bit
            bits = "".join(format(v, f"0{sau}b") for v in mau)
            bits += "0" * (-len(bits) % 8)
            hang = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8))
        if loc == 1:
            bpp = max(1, kenh * sau // 8)
            hang = bytes((hang[i] - (hang[i - bpp] if i >= bpp else 0)) & 0xFF for i in range(len(hang)))
        dong_tho += bytes([loc]) + hang

    def chunk(t: bytes, d: bytes) -> bytes:
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    out = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", rong, cao, sau, kieu, 0, 0, 0))
    if plte:
        out += chunk(b"PLTE", plte)
    if trns:
        out += chunk(b"tRNS", trns)
    return out + chunk(b"IDAT", zlib.compress(bytes(dong_tho))) + chunk(b"IEND", b"")


def chay(*args: str) -> tuple[int, str]:
    buf = io.StringIO()
    with redirect_stdout(buf):
        ma = cln.main(list(args))
    return ma, buf.getvalue()


def ca(ten: str, dieu_kien: bool, ghi_chu: str = "") -> None:
    global DAT, TRUOT
    if dieu_kien:
        DAT += 1
    else:
        TRUOT += 1
        print(f"TRƯỢT: {ten}\n{ghi_chu}")


with tempfile.TemporaryDirectory() as tam:
    d = Path(tam)

    def ghi(ten: str, du_lieu) -> str:
        p = d / ten
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(du_lieu if isinstance(du_lieu, bytes) else du_lieu.encode())
        return str(p)

    tron = lambda x, y: (40, 120, 220, 255) if 200 < x < 312 and 200 < y < 312 else (0, 0, 0, 0)  # noqa: E731
    nen = lambda x, y: (40, 120, 220, 255) if 200 < x < 312 and 200 < y < 312 else (15, 23, 42, 255)  # noqa: E731

    p = ghi("a/trong-suot.png", png(512, 512, tron))
    ma, o = chay(p)
    ca("PNG RGBA trong suốt 512 đạt", ma == 0, o)

    p = ghi("a/co-nen.png", png(512, 512, nen))
    ma, o = chay(p)
    ca("PNG RGBA nền đục cùng màu trượt", ma == 1 and "#0f172a" in o, o)

    p = ghi("a/nen-loc-sub.png", png(512, 512, nen, loc=1))
    ma, o = chay(p)
    ca("PNG bộ lọc Sub vẫn dò ra nền", ma == 1 and "#0f172a" in o, o)

    p = ghi("a/rgb.png", png(512, 512, lambda x, y: (255, 255, 255), kieu=2))
    ma, o = chay(p)
    ca("PNG RGB không alpha nền trắng trượt", ma == 1 and "#ffffff" in o, o)

    p = ghi("a/rgb-trns.png", png(512, 512, lambda x, y: (255, 255, 255), kieu=2, trns=struct.pack(">HHH", 255, 255, 255)))
    ma, o = chay(p)
    ca("PNG RGB có tRNS trùng màu góc đạt", ma == 0, o)

    p = ghi("a/goc-khac-mau.png", png(512, 512, lambda x, y: (x // 2, y // 2, 128, 255)))
    ma, o = chay(p)
    ca("PNG ảnh tràn khung chuyển sắc mạnh (góc khác màu) không bị coi là nền, nhưng chạm mép",
       ma == 1 and "còn nền" not in o and "chạm mép" in o, o)

    def o_bo_goc(x, y, n=512, r=110):
        cx = min(max(x, r), n - 1 - r)
        cy = min(max(y, r), n - 1 - r)
        if (x - cx) ** 2 + (y - cy) ** 2 > r * r:
            return (0, 0, 0, 0)
        return (255, 255, 255, 255) if 220 < x < 292 and 220 < y < 292 else (17, 40, 68, 255)

    p = ghi("a/o-bo-goc.png", png(512, 512, o_bo_goc))
    ma, o = chay(p)
    ca("PNG ô nền bo góc (góc trong suốt, ca TsuScan) trượt", ma == 1 and "ô nền" in o and "#112844" in o, o)

    def vong(x, y):
        d2 = (x - 256) ** 2 + (y - 256) ** 2
        return (40, 120, 220, 255) if 150 * 150 < d2 < 200 * 200 else (0, 0, 0, 0)

    p = ghi("a/vong-tron.png", png(512, 512, vong))
    ma, o = chay(p)
    ca("PNG logo hình vòng (không ô nền) đạt", ma == 0, o)

    p = ghi("a/nho.png", png(256, 256, lambda x, y: (0, 0, 0, 0)))
    ma, o = chay(p)
    ca("PNG 256 px trượt vì nhỏ hơn 512", ma == 1 and "nhỏ hơn 512" in o, o)
    ma, o = chay("--min-px", "128", p)
    ca("--min-px 128 cho ảnh 256 đạt", ma == 0, o)

    plte = bytes([0, 0, 0, 30, 60, 90])
    p = ghi("a/bang-mau-4bit.png", png(512, 512, lambda x, y: 1, kieu=3, sau=4, plte=plte))
    ma, o = chay(p)
    ca("PNG bảng màu 4 bit nền đục trượt", ma == 1 and "#1e3c5a" in o, o)
    p = ghi("a/bang-mau-trns.png", png(512, 512, lambda x, y: 0, kieu=3, sau=1, plte=plte, trns=b"\x00"))
    ma, o = chay(p)
    ca("PNG bảng màu 1 bit có tRNS trong suốt đạt", ma == 0, o)

    p = ghi("a/xam.png", png(512, 512, lambda x, y: 200, kieu=0))
    ma, o = chay(p)
    ca("PNG xám nền đục trượt", ma == 1, o)

    p = ghi("a/hong.png", b"\x89PNG\r\n\x1a\nrac")
    ma, o = chay(p)
    ca("PNG hỏng ⇒ mã 2", ma == 2 and "không đọc được" in o, o)

    # SVG
    p = ghi("s/sach.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M10 10 C20 0 40 0 54 10 L32 60 Z" fill="#2563eb"/></svg>')
    ma, o = chay(p)
    ca("SVG sạch đạt", ma == 0, o)

    p = ghi("s/chu.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="20"/><text x="0" y="60">TsuScan</text></svg>')
    ma, o = chay(p)
    ca("SVG có <text> trượt", ma == 1 and "có chữ" in o, o)

    p = ghi("s/nen-rect.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#0f172a"/><circle cx="32" cy="32" r="20" fill="#fff"/></svg>')
    ma, o = chay(p)
    ca("SVG rect nền phủ khung trượt", ma == 1 and "còn nền" in o, o)

    p = ghi("s/nen-100.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><g><rect width="100%" height="100%" style="fill:#111"/></g><circle cx="32" cy="32" r="20" fill="#fff"/></svg>')
    ma, o = chay(p)
    ca("SVG rect 100% trong <g> style fill trượt", ma == 1 and "còn nền" in o, o)

    p = ghi("s/nen-path.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M0 0 H64 V64 H0 Z" fill="#000"/><circle cx="32" cy="32" r="20" fill="#fff"/></svg>')
    ma, o = chay(p)
    ca("SVG path vuông phủ khung (kiểu vtracer) trượt", ma == 1 and "còn nền" in o, o)

    p = ghi("s/rect-none.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="none"/><circle cx="32" cy="32" r="20"/></svg>')
    ma, o = chay(p)
    ca("SVG rect fill=none (khung vô hình) đạt", ma == 0, o)

    p = ghi("s/rect-nho.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect x="16" y="16" width="32" height="32" fill="#000"/></svg>')
    ma, o = chay(p)
    ca("SVG rect nhỏ là hình logo, không phải nền - đạt", ma == 0, o)

    p = ghi("s/image.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><image href="data:image/png;base64,AAAA" width="64" height="64"/></svg>')
    ma, o = chay(p)
    ca("SVG nhúng <image> trượt", ma == 1 and "raster" in o, o)

    p = ghi("s/entity.svg", '<?xml version="1.0"?><!DOCTYPE svg [<!ENTITY a "aaaa">]><svg xmlns="http://www.w3.org/2000/svg">&a;</svg>')
    ma, o = chay(p)
    ca("SVG khai ENTITY bị từ chối (mã 2)", ma == 2, o)

    # Đầu vào hỏng/độc (rà opus PR #374)
    import struct as _st
    hong_ihdr = b"\x89PNG\r\n\x1a\n" + _st.pack(">I", 5) + b"IHDR" + b"\x00" * 5 + b"\x00" * 4
    ma, o = chay(ghi("x/ihdr.png", hong_ihdr))
    ca("IHDR sai độ dài ⇒ mã 2", ma == 2, o)

    bom = png(1, 1, lambda x, y: (0, 0, 0, 0))
    idat_bom = zlib.compress(b"\x00" * 5_000_000)
    def chunk(t, d):
        return _st.pack(">I", len(d)) + t + d + _st.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    bom = bom[:33] + chunk(b"IDAT", idat_bom) + chunk(b"IEND", b"")
    ma, o = chay(ghi("x/bom.png", bom))
    ca("Bom nén IDAT ⇒ mã 2, không nổ bộ nhớ", ma == 2 and "bom" in o, o)

    ma, o = chay(ghi("x/vb.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 a b"><circle r="1"/></svg>'))
    ca("viewBox không phải số ⇒ mã 2", ma == 2, o)

    sau = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8">' + "<g>" * 3000 + "<circle r='1'/>" + "</g>" * 3000 + "</svg>"
    ma, o = chay(ghi("x/sau.svg", sau))
    ca("SVG lồng 3000 <g> không traceback", ma in (0, 2), o)

    ma, o = chay(ghi("x/doctype.svg", '<?xml version="1.0"?><!DOCTYPE svg><svg xmlns="http://www.w3.org/2000/svg"/>'))
    ca("SVG có DOCTYPE (không ENTITY) ⇒ mã 2", ma == 2 and "DOCTYPE" in o, o)

    ma, o = chay(ghi("s/nen-tuong-doi.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path d="m0 0h512v512H0z" fill="#000"/><circle cx="9" cy="9" r="3" fill="#fff"/></svg>'))
    ca("SVG path nền lệnh tương đối (kiểu Inkscape) trượt", ma == 1 and "còn nền" in o, o)

    ma, o = chay(ghi("s/class.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><style>.bg{fill:none}</style><rect class="bg" width="64" height="64"/><circle cx="32" cy="32" r="9"/></svg>'))
    ca("SVG rect màu từ class - không kết luận, đạt", ma == 0, o)

    ma, o = chay(ghi("s/g-none.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><g fill="none"><rect width="64" height="64"/></g><circle cx="32" cy="32" r="9"/></svg>'))
    ca("SVG rect kế thừa fill=none từ <g> đạt", ma == 0, o)

    import os as _os
    _os.symlink("/dev/zero", d / "x" / "zero.png")
    ma, o = chay(str(d / "x" / "zero.png"))
    ca("Symlink bị bỏ qua có LƯU Ý", ma == 0 and "Đã kiểm 0 logo" in o and "1 symlink" in o, o)

    ma, o = chay(ghi("s/sketch.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><g fill="none" fill-rule="evenodd"><rect fill="#123456" width="512" height="512"/><circle cx="9" cy="9" r="3" fill="#fff"/></g></svg>'))
    ca("SVG kiểu Sketch <g fill=none> + rect tô màu phủ khung trượt", ma == 1 and "còn nền" in o, o)

    ma, o = chay(ghi("s/g-mo.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><g opacity="0.2"><rect width="64" height="64" fill="#000"/></g></svg>'))
    ca("SVG nền nằm trong <g opacity=0.2> - không kết luận, đạt", ma == 0, o)

    ma, o = chay(ghi("s/z-tuong-doi.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path d="M40 40 h20 v20 h-20 z m0 0 h1 v1 z" fill="#000"/></svg>'))
    ca("Path nhiều đường con: z đưa điểm về đầu đường con, không phình hộp", ma == 0, o)

    # Ngoại lệ + quét thư mục
    ghi("t/public/favicon-32x32.png", png(32, 32, nen))
    ghi("t/public/mstile-150x150.png", png(150, 150, nen))
    ghi("t/public/apple-touch-icon.png", png(180, 180, nen))
    ghi("t/android/mipmap-xxhdpi/ic_launcher.png", png(144, 144, nen))
    ghi("t/res/mipmap-hdpi/khac.png", png(72, 72, nen))
    for ten in ("tsufiles-warning-48", "tsufiles-warning-hc-128", "tsufiles-critical-16", "tsufiles-critical-hc-256"):
        ghi(f"t/badge/{ten}.png", png(48, 48, nen))
    ghi("t/node_modules/x/logo.png", png(16, 16, nen))
    ghi("t/public/logo.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8"><circle cx="4" cy="4" r="3"/></svg>')
    ma, o = chay(str(d / "t"))
    ca("Quét thư mục: icon OS + mipmap bỏ qua, node_modules không quét", ma == 0 and "bỏ qua 9 tệp" in o and "Đã kiểm 1 logo" in o, o)

    ghi("u/public/eco/scan.png", png(512, 512, nen))
    ma, o = chay(str(d / "u"))
    ca("Quét thư mục có logo nền ⇒ trượt", ma == 1, o)
    ma, o = chay("--bo-qua", "*eco/scan.png", str(d / "u"))
    ca("--bo-qua theo glob đường dẫn", ma == 0 and "bỏ qua 1 tệp" in o, o)

    # XD-0052: đầu ra ghep-huy-hieu.mjs bỏ qua, nhưng tên na ná ngoài khuôn vẫn bị kiểm
    ghi("v/badge/tsufiles-warning-48.png", png(48, 48, nen))
    ghi("v/badge/tsufiles-warning-hc-128.png", png(128, 128, nen))
    ma, o = chay(str(d / "v"))
    ca("Đầu ra huy hiệu cập nhật (-warning[-hc]-<n>) bỏ qua", ma == 0 and "bỏ qua 2 tệp" in o, o)
    ghi("w/logo-warning.png", png(48, 48, nen))
    ma, o = chay(str(d / "w"))
    ca("logo-warning.png (không có hậu tố cỡ) vẫn bị kiểm", ma == 1, o)
    ghi("w2/icon-warning-64.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8"><text>x</text></svg>')
    ma, o = chay(str(d / "w2"))
    ca("SVG tên giống huy hiệu (-warning-64.svg) vẫn bị kiểm", ma == 1, o)

    ma, o = chay(str(d / "khong-co"))
    ca("Đường dẫn không có ⇒ mã 2", ma == 2, o)

    # HD-0137 mục 15.2: chạm mép (ô cắt phóng vào hình)
    cat_tai = lambda x, y: (40, 120, 220, 255) if y < 300 and 100 < x < 412 else (0, 0, 0, 0)  # noqa: E731
    p = ghi("m/mark-cat.png", png(512, 512, cat_tai))
    ma, o = chay(p)
    ca("PNG logo chạm mép trên (ô cắt mất tai) trượt", ma == 1 and "chạm mép" in o, o)
    sat = lambda x, y: (40, 120, 220, 255) if 180 ** 2 < (x - 255.5) ** 2 + (y - 255.5) ** 2 < 249 ** 2 else (0, 0, 0, 0)  # noqa: E731
    p = ghi("m/mark-le-6px.png", png(512, 512, sat))
    ma, o = chay(p)
    ca("PNG logo chừa lề 6 px (> 0,5%) đạt", ma == 0, o)
    vien_mo = lambda x, y: (40, 120, 220, 60) if x == 0 else (0, 0, 0, 0)  # noqa: E731
    p = ghi("m/vien-mo.png", png(512, 512, vien_mo))
    ma, o = chay(p)
    ca("PNG chỉ có điểm mờ (alpha 60) ở mép đạt", ma == 0, o)
    ma, o = chay(ghi("m/co-nen-va-mep.png", png(512, 512, nen)))
    ca("Logo còn nền chỉ báo nền, không báo thêm chạm mép", ma == 1 and "còn nền" in o and "chạm mép" not in o, o)

    # Vùng an toàn maskable / Android adaptive
    def maskable(r_noi):
        def f(x, y, n=192):
            d2 = (x - 95.5) ** 2 + (y - 95.5) ** 2
            return (255, 255, 255, 255) if d2 < (r_noi * n) ** 2 else (17, 40, 68, 255)
        return f

    p = ghi("v/icon-maskable-192.png", png(192, 192, maskable(0.36)))
    ma, o = chay(p)
    ca("maskable nội dung trong 40% đạt (không bị coi là ngoại lệ bỏ qua)", ma == 0 and "1 icon có mặt nạ" in o, o)
    p = ghi("v/icon-maskable-to.png", png(192, 192, maskable(0.47)))
    ma, o = chay(p)
    ca("maskable nội dung ra 47% trượt", ma == 1 and "vùng an toàn 40.0%" in o, o)
    p = ghi("v/x-maskable-trong.png", png(192, 192, tron))
    ma, o = chay(p)
    ca("maskable góc trong suốt trượt", ma == 1 and "phủ kín nền" in o, o)
    chuyen = lambda x, y: (x, 40, 200 - x // 2, 255)  # noqa: E731
    p = ghi("v/nen-chuyen-sac-maskable.png", png(192, 192, chuyen))
    ma, o = chay(p)
    ca("maskable nền chuyển sắc mịn, không nội dung ngoài vùng đạt", ma == 0, o)

    def fg(r_noi, n=432):
        c = (n - 1) / 2
        return lambda x, y: (255, 255, 255, 255) if (x - c) ** 2 + (y - c) ** 2 < (r_noi * n) ** 2 else (0, 0, 0, 0)

    p = ghi("v/mipmap-xxxhdpi/ic_launcher_foreground.png", png(432, 432, fg(0.28)))
    ma, o = chay(p)
    ca("Android foreground trong 33/108 đạt", ma == 0, o)
    p = ghi("v/mipmap-xxxhdpi/ic_launcher_monochrome.png", png(432, 432, fg(0.40)))
    ma, o = chay(p)
    ca("Android monochrome ra 40% trượt", ma == 1 and "Android adaptive" in o, o)
    ma, o = chay("--bo-qua", "*monochrome*", p)
    ca("--bo-qua bỏ được cả kiểm vùng an toàn", ma == 0 and "bỏ qua 1 tệp" in o, o)

    # CSS bo/cắt logo
    p = ghi("c/site.css", "/* .thuong-hieu img { clip-path: circle() } */\n"
            ".thuong-hieu img { border-radius: 22%; width: 40px }\n.nut { border-radius: 8px }\n")
    ma, o = chay("--css", p)
    ca("CSS .thuong-hieu img bo góc trượt (ca TsuTramon), chú thích không tính", ma == 1 and o.count("LỖI") == 1
       and "border-radius" in o and "1 tệp CSS" in o, o)
    p = ghi("c/ok.css", ".brand-card { border-radius: 12px }\n.logo { border-radius: 4px }\n"
            ".site-logo img { border-radius: 0 }\n@media (min-width: 40em) { .header .logo { width: 48px } }\n")
    ma, o = chay("--css", p)
    ca("CSS bo góc thẻ chứa / lớp logo không overflow / radius 0 đạt", ma == 0, o)
    p = ghi("c/xau.scss", "@media (prefers-color-scheme: dark) {\n  .brand-mark { border-radius: 50%; overflow: hidden }\n}\n"
            ".logo-wrap > picture { object-fit: cover }\n#app-logo { -webkit-mask-image: url(m.svg) }\n")
    ma, o = chay("--css", p)
    ca("CSS lớp mark overflow hidden, object-fit cover, mask trượt (3 lỗi)", ma == 1 and o.count("LỖI") == 3, o)
    p = ghi("c/Header.astro", "<img class='logo' src='/l.svg'>\n<style>\n  .header .logo-mark svg { border-radius: var(--r) }\n</style>\n")
    ma, o = chay("--css", str(d / "c" / "Header.astro"))
    ca("Khối <style> trong .astro được quét, var() coi như khác 0", ma == 1 and "border-radius" in o, o)
    p = ghi("c/am-tinh.css", ".markdown-body img { border-radius: 6px }\n.logout img { border-radius: 50% }\n"
            ".bookmark { border-radius: 4px; overflow: hidden }\n.watermark img { clip-path: inset(0) }\n")
    ma, o = chay("--css", p)
    ca("CSS markdown-body/logout/bookmark/watermark không bị coi là logo (rà opus #383)", ma == 0, o)
    p = ghi("c/longhand.css", ".site-logo img { border-top-left-radius: 8px }\n.brand_mark { border-radius: 9px; overflow-x: hidden }\n"
            ".logo { clip: rect(0 10px 10px 0) }\n")
    ma, o = chay("--css", p)
    ca("CSS longhand radius, overflow-x, clip trượt (3 lỗi)", ma == 1 and o.count("LỖI") == 3, o)
    import time  # noqa: E402
    for ten, noi_dung in (("redos-chon.css", "a" + "A" * 400000 + ";x{}"), ("redos-cmt.css", "/*" * 20000),
                          ("redos-style.html", "<style>" * 20000)):
        p = ghi("r/" + ten, noi_dung)
        t0 = time.monotonic()
        ma, o = chay("--css", p)
        ca(f"CSS xấu {ten} quét tuyến tính (< 5 giây)", ma == 0 and time.monotonic() - t0 < 5, o)
    ma, o = chay(str(d / "t"))
    ca("mipmap ic_launcher.png (không phải foreground) vẫn bỏ qua", ma == 0 and "bỏ qua 9 tệp" in o, o)

    try:
        with redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            cln.main([])
        ca("Không đường dẫn, không --css ⇒ lỗi dùng", False)
    except SystemExit as e:
        ca("Không đường dẫn, không --css ⇒ lỗi dùng", e.code == 2)

    # Chạy như lệnh (python3 -I)
    r = subprocess.run([sys.executable, "-I", str(Path(__file__).resolve().parent / "check-logo-nen.py"), str(d / "t")],
                       capture_output=True, text=True)
    ca("Chạy độc lập bằng python3 -I", r.returncode == 0, r.stdout + r.stderr)

print(f"test-check-logo-nen: {DAT}/{DAT + TRUOT} đạt")
sys.exit(1 if TRUOT else 0)
