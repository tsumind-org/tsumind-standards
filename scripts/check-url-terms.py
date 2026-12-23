#!/usr/bin/env python3
"""check-url-terms.py - kiểm đường dẫn trang website và nhãn giao diện (docs/URL_AND_UI_TERMS.md, ADR-0045).

Cách dùng:
    python3 -I check-url-terms.py [--trang THƯ_MỤC]... [--chuoi TỆP]... [--bo-qua MẪU]...

--trang : thư mục trang kiểu Astro (website/src/pages). Mỗi phần đường dẫn phải là kebab-case chữ thường và không trùng tên cũ.
--chuoi : tệp chuỗi tiếng Việt (.arb, .json, .resx, .xml, .ts, .dart...). Chuỗi đúng bằng một nhãn bị cấm là LỖI.
--bo-qua: glob so với đường dẫn như in ra.

Mã thoát: 0 đạt, 1 có vi phạm, 2 lỗi dùng (thiếu thư mục, tệp, hoặc không kiểm được gì).
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
import unicodedata
from pathlib import Path

DUOI_TRANG = {".astro", ".md", ".mdx", ".html", ".ts", ".js"}
TEN_CU = {
    "tai-ve": "download", "huong-dan": "docs", "nhat-ky": "changelog", "bao-mat": "security", "an-toan": "security",
    "kien-truc": "architecture", "quyen-rieng-tu": "privacy", "dieu-khoan": "terms", "ban-quyen": "license",
    "chinh-sach-ky-ma": "code-signing-policy", "dong-lenh": "cli", "gop-y": "feedback", "ung-ho": "https://tsumind.com/ung-ho",
}
KHUON = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
CHUOI = re.compile(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'|>([^<>\n]+)<')
BANG = Path(__file__).resolve().parent.parent / "templates" / "ui-terms.vi.json"


def bo_qua(p: Path, mau: list[str]) -> bool:
    return any(fnmatch.fnmatch(p.as_posix(), m) for m in mau)


def kiem_trang(goc: Path, mau: list[str]) -> tuple[int, list[str]]:
    dem, loi = 0, []
    for p in sorted(goc.rglob("*")):
        if not p.is_file() or p.suffix not in DUOI_TRANG or bo_qua(p, mau):
            continue
        phan = list(p.relative_to(goc).parts)
        if any(x.startswith("_") for x in phan):  # Astro không sinh trang cho tên bắt đầu bằng _
            continue
        dem += 1
        phan[-1] = phan[-1][: -len(p.suffix)]
        if p.suffix in {".ts", ".js"} and "." in phan[-1]:  # sitemap.xml.ts: tên tệp công bố giữ nguyên, chỉ kiểm phần gốc
            phan[-1] = phan[-1].split(".")[0]
        for x in phan:
            if x.startswith("["):  # tham số động
                continue
            if x in TEN_CU:
                loi.append(f"{p}: '{x}' là tên cũ, dùng '{TEN_CU[x]}' và chuyển 301")
            elif not KHUON.fullmatch(x):
                loi.append(f"{p}: '{x}' không phải kebab-case chữ thường ASCII")
    return dem, loi


def bang_cam() -> dict[str, str]:
    du_lieu = json.loads(BANG.read_text(encoding="utf-8"))
    return {unicodedata.normalize("NFC", s).casefold(): t["label"] for t in du_lieu["terms"].values() for s in t["avoid"]}


def kiem_chuoi(p: Path, cam: dict[str, str]) -> list[str]:
    loi = []
    tho = p.read_bytes()
    ma = "utf-16" if tho[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    for so, dong in enumerate(unicodedata.normalize("NFC", tho.decode(ma, errors="replace")).splitlines(), 1):
        for m in CHUOI.finditer(dong):
            if re.match(r"\s*:", dong[m.end():]) and m.group(3) is None:  # khoá JSON/ARB, không phải nhãn
                continue
            s = next(g for g in m.groups() if g is not None).strip()
            if s.casefold() in cam:
                loi.append(f"{p}:{so}: nhãn '{s}' - dùng '{cam[s.casefold()]}'")
    return loi


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Kiểm đường dẫn trang và nhãn giao diện (URL_AND_UI_TERMS.md).")
    ap.add_argument("--trang", action="append", default=[], metavar="THƯ_MỤC")
    ap.add_argument("--chuoi", action="append", default=[], metavar="TỆP")
    ap.add_argument("--bo-qua", action="append", default=[], metavar="MẪU")
    a = ap.parse_args(argv)
    if not a.trang and not a.chuoi:
        ap.error("cần --trang hoặc --chuoi")
    loi: list[str] = []
    dem_trang = dem_chuoi = 0
    for t in a.trang:
        if not Path(t).is_dir():
            print(f"LỖI: không có thư mục {t}", file=sys.stderr)
            return 2
        n, l = kiem_trang(Path(t), a.bo_qua)
        if not n:
            print(f"LỖI: không thấy trang nào trong {t}", file=sys.stderr)
            return 2
        dem_trang += n
        loi += l
    cam = bang_cam() if a.chuoi else {}
    for c in a.chuoi:
        p = Path(c)
        if not p.is_file():
            print(f"LỖI: không có tệp {c}", file=sys.stderr)
            return 2
        if bo_qua(p, a.bo_qua):
            print(f"LƯU Ý: bỏ qua {c} (--bo-qua)")
            continue
        dem_chuoi += 1
        loi += kiem_chuoi(p, cam)
    for x in loi:
        print(f"LỖI {x}")
    print(f"Đã kiểm {dem_trang} trang, {dem_chuoi} tệp chuỗi: {len(loi)} vi phạm (URL_AND_UI_TERMS.md).")
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
