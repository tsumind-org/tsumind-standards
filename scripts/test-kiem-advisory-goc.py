#!/usr/bin/env python3
"""Kiểm thử mẫu templates/advisory-goc/kiem-advisory-goc.py (SECURITY_BASELINE.md mục 5, KN-0064). Chỉ thư viện chuẩn."""
from __future__ import annotations

import importlib.util
import io
import json
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

MAU = Path(__file__).resolve().parent.parent / "templates" / "advisory-goc"
_spec = importlib.util.spec_from_file_location("kag", MAU / "kiem-advisory-goc.py")
kag = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kag)

DAT = TRUOT = 0
TAM = Path(tempfile.mkdtemp(prefix="test-kag-"))


def ghi(ten: str, du_lieu: object) -> str:
    p = TAM / ten
    p.write_text(json.dumps(du_lieu) if not isinstance(du_lieu, str) else du_lieu, encoding="utf-8")
    return str(p)


def chay(*args: str) -> tuple[int, str]:
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        ma = kag.main(list(args))
    return ma, buf.getvalue()


def ca(ten: str, dieu_kien: bool, ghi_chu: str = "") -> None:
    global DAT, TRUOT
    if dieu_kien:
        DAT += 1
    else:
        TRUOT += 1
        print(f"TRƯỢT: {ten} {ghi_chu}")


DS = {"goc": "chu-goc/repo-goc", "ban_goc_da_ra": "v2.0.0",
      "advisories": [{"ghsa": "GHSA-x2fp-2ch7-5fvx", "muc": "high", "xu_ly": "chép bản vá"}]}
ds = ghi("ds.json", DS)
cu = {"ghsa_id": "GHSA-x2fp-2ch7-5fvx", "severity": "high", "summary": "cũ", "published_at": "2026-11-16"}
moi = {"ghsa_id": "GHSA-vq2m-qq38-mxx3", "severity": "medium", "published_at": "2026-11-17",
       "summary": "Lỗi `x` | @ai-do [link](http://x) <b> #12"}

ma, out = chay("--goc", "--danh-sach", ds)
ca("--goc in owner/repo", ma == 0 and out.strip() == "chu-goc/repo-goc", out)

ma, out = chay(ghi("a0.json", [cu]), "v2.0.0", "--danh-sach", ds)
ca("không có gì mới -> 0", ma == 0, out)

ma, out = chay(ghi("a1.json", [cu, moi]), "v2.0.0", "--danh-sach", ds)
ca("advisory mới -> 3", ma == 3 and "GHSA-vq2m-qq38-mxx3" in out, out)
ca("lọc @mention + Markdown", "@" not in out and "`x`" not in out and "|" not in out and "](" not in out and "<b>" not in out and "#12" not in out, out)
ca("URL dựng từ goc, không lấy từ API", "https://github.com/chu-goc/repo-goc/security/advisories/GHSA-vq2m-qq38-mxx3" in out, out)

ma, out = chay(ghi("a2.json", [cu]), "v2.1.0", "--danh-sach", ds)
ca("bản gốc mới -> 3", ma == 3 and "v2.1.0" in out, out)

ma, out = chay(ghi("a3.json", [cu]), "v2.1.0", "--danh-sach", ghi("ds-kb.json", {**DS, "theo_ban": False}))
ca("theo_ban false bỏ qua bản", ma == 0, out)

ma, out = chay(ghi("a4.json", {"message": "Not Found"}), "v2.0.0", "--danh-sach", ds)
ca("API trả object -> 2", ma == 2, out)

ma, out = chay(ghi("a5.json", "khong-phai-json"), "v2.0.0", "--danh-sach", ds)
ca("JSON hỏng -> 2", ma == 2, out)

ma, out = chay(ghi("a6.json", [{"ghsa_id": "GHSA-../../x"}]), "v2.0.0", "--danh-sach", ds)
ca("mã GHSA sai khuôn -> 2", ma == 2, out)

ma, out = chay(ghi("a7.json", [cu]), "v2.0.0\n- giả", "--danh-sach", ds)
ca("thẻ bản chứa xuống dòng -> 2", ma == 2, out)

ma, out = chay(ghi("a8.json", [cu]), "pkg@2.1.0", "--danh-sach", ds)
ca("thẻ có @ nhận được, in đã lọc", ma == 3 and "pkg(a)2.1.0" in out, out)

ma, out = chay("--goc", "--danh-sach", ghi("ds-sai.json", {**DS, "goc": "khong co gach cheo"}))
ca("goc sai khuôn -> 2", ma == 2, out)

ma, out = chay("--goc", "--danh-sach", ghi("ds-xl.json", {**DS, "advisories": [{"ghsa": "GHSA-x2fp-2ch7-5fvx", "xu_ly": " "}]}))
ca("thiếu xu_ly -> 2", ma == 2, out)

ma, out = chay("--goc", "--danh-sach", str(MAU / "upstream-advisories.example.json"))
ca("tệp mẫu hợp lệ", ma == 0, out)

print(f"kiem-advisory-goc: {DAT} đạt, {TRUOT} trượt")
sys.exit(1 if TRUOT else 0)
