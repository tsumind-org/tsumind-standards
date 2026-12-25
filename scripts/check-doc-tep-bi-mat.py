#!/usr/bin/env python3
r"""check-doc-tep-bi-mat.py - script trong repo không đọc thẳng tệp token `~/.config/tsumind/*.env` (ADR-0058, SECURITY_BASELINE.md mục 12.7).

Token lấy từ kho bằng `tsu-kv chay <bó> -- <lệnh>`. Cổng dò đường dẫn `.config/tsumind/...env` (và `tsudev`) trong mã và workflow được git theo dõi.
Bỏ qua: `.standards/`, dòng chỉ có chú thích, tệp chìa mở kho `bws-*.env` (ngoại lệ 1 của ADR-0058).
Giới hạn: đường dẫn ghép từ nhiều biến không có chữ `.config/tsumind` cùng dòng với tên tệp thì không thấy.

Miễn trừ tạm: tệp `.standards-tep-bi-mat-bo-qua` ở gốc repo, mỗi dòng `<đường dẫn> | <lý do> | <hạn YYYY-MM-DD>`, hạn tối đa 90 ngày kể từ hôm nay.
Khoá ký, khoá sao lưu (ngoại lệ 2, 3 của ADR-0058): `<đường dẫn> | khoa-ky: <lý do> | khong-han`.

Dùng: python3 -I check-doc-tep-bi-mat.py [--root THƯ_MỤC]      Mã thoát: 0 đạt, 1 còn vi phạm hoặc miễn trừ sai, 2 lỗi dùng.
"""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import argparse
import datetime
import os
import re
import subprocess

BO_QUA = ".standards-tep-bi-mat-bo-qua"
DUOI = re.compile(r"(\.(sh|bash|zsh|py|mjs|cjs|js|ts|mts|ps1|rb|ya?ml|toml)|(^|/)(package\.json|Makefile|justfile))$")
MAU = re.compile(r"\.config[/\\]+(?:tsumind|tsudev)[/\\]+(?P<tep>[^\s\"'`;|&)<>]*?\.env)\b")
GHEP = re.compile(r"\.config['\"]\s*,\s*['\"](?:tsumind|tsudev)['\"]\s*,\s*['\"`](?P<tep>[^'\"`]*?\.env)\b")  # path.join(HOME, ".config", "tsumind", "x.env")
CHU_THICH = re.compile(r"^\s*(#|//|\*|/\*|<#|REM\b)")
CHIA_KHO = re.compile(r"(^|/)bws-[^/]*\.env$")
HAN_TOI_DA = 90


def doc_mien_tru(root, hom_nay):
    ok, loi = set(), []
    p = os.path.join(root, BO_QUA)
    if not os.path.isfile(p):
        return ok, loi
    with open(p, encoding="utf-8") as f:
        for n, dong in enumerate(f, 1):
            s = dong.strip()
            if not s or s.startswith("#"):
                continue
            o = [x.strip() for x in s.split("|")]
            try:
                duong, ly_do, han = o
                han = datetime.date.max if han == "khong-han" else datetime.date.fromisoformat(han)
            except ValueError:
                loi.append(f"{BO_QUA}:{n}: phải là `<đường dẫn> | <lý do> | <YYYY-MM-DD>`")
                continue
            if len(ly_do) < 10 or not ly_do.partition("khoa-ky:")[2 if ly_do.startswith("khoa-ky:") else 0].strip():
                loi.append(f"{BO_QUA}:{n}: thiếu lý do")
            elif han == datetime.date.max:
                if ly_do.startswith("khoa-ky:"):
                    ok.add(duong)
                else:
                    loi.append(f"{BO_QUA}:{n}: `khong-han` chỉ dành cho khoá ký, khoá sao lưu (lý do bắt đầu bằng `khoa-ky:`)")
            elif han < hom_nay:
                loi.append(f"{BO_QUA}:{n}: miễn trừ của {duong} đã hết hạn {han:%d/%m/%Y}")
            elif (han - hom_nay).days > HAN_TOI_DA:
                loi.append(f"{BO_QUA}:{n}: hạn quá {HAN_TOI_DA} ngày")
            else:
                ok.add(duong)
    return ok, loi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--hom-nay", type=datetime.date.fromisoformat, default=datetime.date.today(), help=argparse.SUPPRESS)
    a = ap.parse_args()
    r = subprocess.run(["git", "-C", a.root, "ls-files", "-z"], capture_output=True, text=True)
    if r.returncode != 0:
        print("không phải repo git")
        return 2
    mien, loi = doc_mien_tru(a.root, a.hom_nay)
    dem = 0
    for tep in r.stdout.split("\0"):
        if not tep or tep.startswith(".standards/") or not DUOI.search(tep) or tep in mien:
            continue
        p = os.path.join(a.root, tep)
        if os.path.islink(p) or not os.path.isfile(p):
            continue
        with open(p, encoding="utf-8", errors="replace") as f:
            for n, dong in enumerate(f, 1):
                if ".config" not in dong or CHU_THICH.match(dong):
                    continue
                for m in list(MAU.finditer(dong)) + list(GHEP.finditer(dong)):
                    if not CHIA_KHO.search("/" + m.group("tep")):
                        loi.append(f"{tep}:{n}: {m.group('tep')}")
                        dem += 1
    if loi:
        print(f"{len(loi)} chỗ cần sửa ({dem} chỗ đọc thẳng tệp token) - đổi sang `tsu-kv chay <bó> -- <lệnh>`")
        print("\n".join(loi))
        return 1
    print("không script nào đọc thẳng tệp token" + (f" (miễn trừ {len(mien)} tệp)" if mien else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
