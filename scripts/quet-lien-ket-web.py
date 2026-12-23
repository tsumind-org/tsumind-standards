#!/usr/bin/env python3
"""quet-lien-ket-web.py - tải HTML thật của website và dò liên kết/địa chỉ tới GitHub CỦA HỆ (ADR-0046 mục 2.2, HD-0248).

Bổ sung cho check-lien-ket-github.py: cổng đó chỉ đọc mã nguồn nên không thấy URL lấy từ dữ liệu lúc build hay từ cơ sở dữ liệu.

Cách dùng:  python3 -I quet-lien-ket-web.py [--toi-da N] <tên miền> [<tên miền> ...]

Đi từ trang chủ, sitemap và security.txt theo liên kết cùng tên miền, tối đa N trang mỗi miền (mặc định 80, chạm trần thì in LƯU Ý).
Địa chỉ kho gói (scoop-bucket, homebrew-tap) dạng chữ chỉ là LƯU Ý: lệnh cài cũ được giữ tới khi tsumind.com/git chạy.
Chỉ xem HTML máy chủ trả về, không chạy JavaScript: nội dung do script dựng ở trình duyệt phải kiểm bằng tay.

Mã thoát: 0 đạt, 1 còn liên kết, 2 lỗi dùng hoặc không tải được trang chủ (KHÔNG coi là đạt).
"""
from __future__ import annotations

import argparse
import html
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

CHU = r"(?:tsumind-org|tsudev-org|tsudev-tsudev|tsumind-tsudev|nguyentrangtinhsu|TsuGameLabs|TsuTmyLINK)"
GH = re.compile(rf"(?:[\w-]+\.)*github(?:usercontent)?\.com/(?:orgs/|sponsors/|users/|repos/)?{CHU}(?![\w-])[\w./%-]*|(?<![\w-]){CHU}\.github\.io", re.I)
KHO_GOI = re.compile(rf"github\.com/{CHU}/(?:scoop-bucket|homebrew-tap)(?:\.git)?/?$", re.I)
TRUOC_HREF = re.compile(r"""href\s*=\s*["']?\s*(?:https?:)?(?://)?$""", re.I)
HREF = re.compile(r"""href\s*=\s*["']([^"'#]+)""", re.I)
KHONG_PHAI_TRANG = re.compile(r"\.(?!html?$)[a-z0-9]{2,12}$", re.I)
TEN_MIEN = re.compile(r"(?=.{4,253}$)[a-z0-9-]+(\.[a-z0-9-]+)+", re.I)


def tim(noi_dung: str) -> list[tuple[str, str]]:
    """[(loại, địa chỉ)]: `bam` = bấm được, `chu` = dạng chữ, `kho` = địa chỉ kho gói trong lệnh cài."""
    t = html.unescape(noi_dung).replace("\\/", "/")
    kq = []
    for m in GH.finditer(t):
        url = m.group(0).rstrip(".")
        if TRUOC_HREF.search(t[max(0, m.start() - 40):m.start()]):
            kq.append(("bam", url))
        else:
            kq.append(("kho" if KHO_GOI.search(url) else "chu", url))
    return kq


def tai(url: str) -> tuple[int, str]:
    yc = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; link-audit)"})
    for lan in (1, 2):
        try:
            with urllib.request.urlopen(yc, timeout=12) as r:
                if urllib.parse.urlsplit(r.geturl()).hostname != urllib.parse.urlsplit(url).hostname:
                    return 0, ""
                return r.status, r.read(3_000_000).decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            return e.code, ""
        except (OSError, ValueError):
            if lan == 2:
                return -1, ""
    return -1, ""


def quet_mien(mien: str, toi_da: int) -> tuple[int, list[str]]:
    goc = f"https://{mien}"
    ma, trang_chu = tai(goc + "/")
    if ma != 200:
        return 2, [f"LỖI {mien}: trang chủ trả {ma}"]
    noi_dung = {goc + "/": trang_chu}
    da_thay, cho, loi = {goc + "/"}, [], []

    def them(url: str) -> None:
        url = url.split("#")[0].split("?")[0]
        p = urllib.parse.urlsplit(url)
        if p.scheme == "https" and p.hostname == mien and url not in da_thay and not KHONG_PHAI_TRANG.search(p.path):
            da_thay.add(url)
            cho.append(url)

    def lay_lien_ket(url: str, t: str) -> None:
        for h in HREF.findall(t):
            try:
                them(urllib.parse.urljoin(url, html.unescape(h.strip())))
            except ValueError:
                continue

    with ThreadPoolExecutor(8) as ex:
        ban_do = ["/sitemap.xml", "/sitemap-index.xml", "/sitemap-0.xml"]
        for _, t in ex.map(tai, [goc + x for x in ban_do]):
            for u in re.findall(r"<loc>\s*([^<\s]+)", t):
                them(html.unescape(u))
        lay_lien_ket(goc + "/", trang_chu)
        st = goc + "/.well-known/security.txt"
        m2, t = tai(st)
        if m2 == 200:
            noi_dung[st] = t
        while cho and len(noi_dung) < toi_da:
            lo = [cho.pop(0) for _ in range(min(len(cho), toi_da - len(noi_dung), 24))]
            for u, (m2, t) in zip(lo, ex.map(tai, lo)):
                if m2 == -1:
                    loi.append(u)
                noi_dung[u] = t
                lay_lien_ket(u, t)

    gop: dict[tuple[str, str], list[str]] = {}
    for u, t in noi_dung.items():
        for k in set(tim(t)):
            gop.setdefault(k, []).append(u[len(goc):])
    ra, vi_pham = [], 0
    for (loai, dia_chi), ds in sorted(gop.items()):
        nhan = {"bam": "VI PHẠM liên kết bấm được", "chu": "VI PHẠM địa chỉ dạng chữ", "kho": "LƯU Ý lệnh cài còn địa chỉ GitHub"}[loai]
        vi_pham += loai != "kho"
        ra.append(f"{nhan}: {mien}{ds[0]} ({len(ds)} trang): {dia_chi}")
    if cho:
        ra.append(f"LƯU Ý {mien}: chạm trần {toi_da} trang, còn {len(cho)} trang chưa quét")
    if loi:
        ra.append(f"LỖI {mien}: {len(loi)} trang không tải được, vd. {loi[0]}")
    ra.append(f"{'TRƯỢT' if vi_pham else 'LỖI' if loi else 'ĐẠT'} {mien}: {len(noi_dung)} trang, {vi_pham} địa chỉ vi phạm")
    return (1 if vi_pham else 2 if loi else 0), ra


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Dò liên kết GitHub của hệ trên website đang chạy (ADR-0046)")
    ap.add_argument("--toi-da", type=int, default=80)
    ap.add_argument("mien", nargs="+")
    try:
        a = ap.parse_args(argv)
    except SystemExit as e:
        return 0 if e.code == 0 else 2
    ds = [re.sub(r"^https?://|/.*$", "", m).lower() for m in a.mien]
    sai = [m for m in ds if not TEN_MIEN.fullmatch(m)]
    if sai or a.toi_da < 1:
        print(f"LỖI: tham số không hợp lệ {sai}", file=sys.stderr)
        return 2
    with ThreadPoolExecutor(6) as ex:
        kq = list(ex.map(lambda m: quet_mien(m, a.toi_da), ds))
    for _, dong in kq:
        print("\n".join(dong))
    ma = [m for m, _ in kq]
    return 1 if 1 in ma else 2 if 2 in ma else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
