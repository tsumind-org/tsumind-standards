#!/usr/bin/env python3
r"""check-ba-cum.py - nội dung giới thiệu không dùng "mã nguồn mở", "không quảng cáo", "miễn phí" (PRODUCT_POLICY.md mục 3.7.4).

Bắt: mã nguồn mở, nguồn mở, open source, opensource; không (có, chứa, hiện) quảng cáo, no ads, ad-free; miễn phí, free of charge, for free;
dữ liệu có cấu trúc khai giá 0 (`isAccessibleForFree`, `price: "0"`) vì máy tìm kiếm hiện thành "Miễn phí".
Phạm vi quét, chú thích trong mã và cách bỏ qua lịch sử: dùng chung check-ung-ho.py. Khác ở chỗ: dòng bảng trong `docs/store/` được bỏ qua, vì đó là tờ khai
của cửa hàng (giá, có chứa quảng cáo hay không) chứ không phải lời giới thiệu.
Văn bản giấy phép, hồ sơ SignPath/antivirus và tài liệu cho người làm dự án không xét. Repo của owner ngoài hệ TsuMIND không xét.
Chỉ nói về câu chữ: chính sách không gắn quảng cáo, không bán gì và nghĩa vụ ghi giấy phép giữ nguyên.
Miễn trừ, đều BẮT BUỘC có lý do:
  - theo dòng: `BACUM-MAY: <lý do>`;
  - theo tệp: `.standards-ba-cum-bo-qua` ở gốc repo, mỗi dòng `<glob>[ :: <chuỗi có trong dòng>]  # <lý do>`.

Dùng: python3 -I check-ba-cum.py [--root THƯ_MỤC] [--han YYYYMMDD]
Mã thoát: 0 đạt; 1 vi phạm; 2 lỗi dùng hoặc tệp miễn trừ sai; 3 có vi phạm nhưng chưa tới hạn.
"""
from __future__ import annotations

import argparse
import fnmatch
import importlib.util
import os
import re
import subprocess
import sys
import unicodedata
from datetime import date, datetime
from pathlib import Path

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("check_ung_ho", Path(__file__).resolve().parent / "check-ung-ho.py")
chung = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chung)

TEP_MIEN = ".standards-ba-cum-bo-qua"
chung.TEP_MIEN = TEP_MIEN
MAU = re.compile(
    r"(?i:\bnguồn\s+mở\b(?!\s+(?:rộng|khoá|khóa|tệp|file|máy)))|(?i:\bopen[\s-]?source\b(?!\.org))"
    r"|(?i:\bkhông\s+(?:(?:hề|bao\s+giờ)\s+)?(?:(?:có|chứa|hiện|hiển\s+thị|gắn|chèn|kèm)\s+)?(?:bất\s+kỳ\s+)?quảng\s+cáo\b(?!\s+độc\s+hại))|(?i:\b(?:no|without)\s+ads\b|\bad[\s-]free\b)"
    r"|(?i:\bmiễn\s+phí\b)|(?i:\bfree\s+of\s+charge\b|\b(?:completely|100%)\s+free\b|\bfor\s+free\b(?!\s+(?!(?:and|at|forever|from|in|now|on|to|today|with)\b)[a-z]))"
    r"|\bisAccessibleForFree\b|(?i:[\"']?\bprice[\"']?\s*:\s*[\"']0(?:\.0+)?[\"'])"
    r"|(?i:[\"']price[\"']\s*:\s*0(?:\.0+)?\s*[,}].{0,300}?priceCurrency|priceCurrency.{0,300}?[\"']price[\"']\s*:\s*0(?:\.0+)?\s*(?:[,}]|$))"
)
MAY = re.compile(r"BACUM-MAY\s*:\s*(\S.*)?")
BO_THEM = re.compile(
    r"(^|/)(check-ba-cum\.py|\.standards-ba-cum-bo-qua|\.standards-ung-ho-bo-qua)$"
    r"|(^|/)third[_-]party[^/]*(/|$)|(^|/)oss_licenses\.dart$"
    # hồ sơ gửi hãng, tài liệu cho người làm dự án, tờ khai quyền riêng tư của Apple: không phải lời giới thiệu sản phẩm
    r"|(^|/)signpath/|^docs/store/antivirus\.md$|(^|/)(SECURITY|CONTRIBUTING|QUYET_DINH)\.md$|^\.github/(?!profile/)|(^|/)\.gitleaks\.toml$|\.xcprivacy$", re.I)
# Văn bản giấy phép và ghi công: giữ nguyên văn. Trang giao diện trùng tên (src/pages/license.astro) thì vẫn kiểm.
BO_GIAY_PHEP = re.compile(r"(^|/)(giay-phep|licen[sc]es?)/|(^|/)[^/]*(licen[sc]e|notice|copying|ghi-cong|giay-phep)[^/]*$|(^|/)OFL[^/]*$", re.I)
GIAO_DIEN = re.compile(r"\.(astro|[cm]?[jt]sx?|mdx|vue|svelte|html?|dart|kt|cs|rs|xaml|xml|arb)$", re.I)
CAU_GIAY_PHEP = re.compile(r"(?i)permission is hereby granted,? free of charge|[a-z]:\\+[^\"']{0,300}100% free")
DIEU_KHIEN = re.compile(r"[\x00-\x1f\x7f]")  # tên tệp có xuống dòng không được làm vỡ báo cáo
CHU_THICH_THANG = {".ps1", ".sh", ".toml", ".yml", ".yaml", ".py"}
OWNER_HE = {"tsumind-org", "tsugamelabs", "tsutmylink", "tsumind-dev"}


def vi_pham(dong: str) -> bool:
    return bool(MAU.search(CAU_GIAY_PHEP.sub("", unicodedata.normalize("NFC", re.sub(r"&nbsp;|&#160;|&#[xX][aA]0;", " ", dong)))))


def owner(goc: Path) -> str:
    """Owner trên GitHub của repo, chữ thường; rỗng khi không biết (khi đó vẫn kiểm)."""
    if os.environ.get("GITHUB_REPOSITORY"):
        return os.environ["GITHUB_REPOSITORY"].split("/")[0].lower()
    r = subprocess.run(["git", "-C", str(goc), "remote", "get-url", "origin"], capture_output=True, text=True)
    m = re.search(r"github\.com[:/]+([^/]+)/", r.stdout)
    return m.group(1).lower() if m else ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--han", help="YYYYMMDD: trước ngày này vi phạm chỉ thoát 3")
    a = ap.parse_args()
    goc = Path(a.root)
    try:
        han = datetime.strptime(a.han, "%Y%m%d").date() if a.han else None
        mien = chung.doc_mien(goc)
    except ValueError as e:
        print(f"lỗi: {e}")
        return 2
    r = subprocess.run(["git", "-C", str(goc), "ls-files", "-z"], capture_output=True)
    if r.returncode:
        print(f"lỗi git: {r.stderr.decode(errors='replace').strip()[:200]}")
        return 2
    chu = owner(goc)
    if chu and chu not in OWNER_HE:  # dịch vụ của khách hàng: "miễn phí" có thể là thông tin dịch vụ công
        print(f"Bỏ qua: repo của `{chu}`, quy tắc chỉ áp cho sản phẩm TsuMIND")
        return 0
    vp = 0
    so_mien: dict[str, int] = {}
    for tho in filter(None, r.stdout.split(b"\0")):
        p = goc / os.fsdecode(tho)
        ten = tho.decode("utf-8", errors="replace")
        cua_hang = ten.startswith(chung.VAN_QUET)
        if ((ten.startswith(chung.BO_GOC) and not cua_hang) or chung.BO_MOI_CAP.search(ten) or BO_THEM.search(ten)
                or ((chung.BO_TEN.search(ten) or BO_GIAY_PHEP.search(ten)) and not (BO_GIAY_PHEP.search(ten) and GIAO_DIEN.search(ten)))
                or p.is_symlink() or not p.is_file() or chung.la_ban_sao_quy_uoc(goc, ten)):
            continue
        raw = p.read_bytes()
        if b"\0" in raw[:8192]:
            continue
        cua_tep = [c for m, c in mien if fnmatch.fnmatchcase(ten, m)]
        for i, d in enumerate(raw.decode("utf-8", errors="replace").splitlines(), 1):
            duoi = p.suffix.lower()
            chu_thich = (duoi in chung.DUOI_MA and chung.la_chu_thich(d)) or (duoi in CHU_THICH_THANG and d.lstrip().startswith("#"))
            if not vi_pham(d) or chu_thich or (cua_hang and d.lstrip().startswith("|")):
                continue
            m = MAY.search(d)
            if (m and m.group(1) and len(m.group(1).strip()) >= 5) or any(c in unicodedata.normalize("NFC", d) for c in cua_tep):
                so_mien[ten] = so_mien.get(ten, 0) + 1
                continue
            vp += 1
            print(f"VI PHẠM {DIEU_KHIEN.sub('?', ten)}:{i}: {d.strip()[:120]}")
    if so_mien:
        ds = ", ".join(f"{t} ({n})" for t, n in sorted(so_mien.items(), key=lambda x: -x[1])[:8])
        print(f"LƯU Ý {sum(so_mien.values())} dòng được miễn ở {len(so_mien)} tệp: {ds}")
    if not vp:
        return 0
    return 3 if han and date.today() < han else 1


if __name__ == "__main__":
    sys.exit(main())
