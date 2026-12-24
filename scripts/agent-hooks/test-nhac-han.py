#!/usr/bin/env python3
"""Kiem thu nhac-han.py (HD-0257 muc 6) bang repo va so GIA trong thu muc tam, khong mang. In "N/N dat"."""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import json
import os
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["GIT_CONFIG_GLOBAL"] = os.devnull
ok = total = 0


def check(name, cond):
    global ok, total
    total += 1
    ok += bool(cond)
    print(("dat   " if cond else "TRUOT ") + name)


with tempfile.TemporaryDirectory() as d:
    def repo(ten, url):
        p = os.path.join(d, ten)
        subprocess.run(["git", "init", "-q", p], check=True)
        if url:
            subprocess.run(["git", "-C", p, "remote", "add", "origin", url], check=True)
        return p

    def so(ten, *dong):
        p = os.path.join(d, ten)
        with open(p, "w", encoding="utf-8") as f:
            f.write("tep\tbien\tnen_tang\tdu_an\tquyen_tom_tat\tngay_tao\tngay_het_han\tnhac_tao_lai\tghi_chu\tten_hien_thi\ttrang_quan_ly\n")
            f.writelines("\t".join(x) + "\n" for x in dong)
        return p

    def chay(cwd, ngay, s, tt="tt", vao=None):
        env = dict(os.environ, TSU_SO_HAN=s, TSU_NHAC_HAN=os.path.join(d, "trang-thai", tt), TSU_HOM_NAY=ngay)
        r = subprocess.run([sys.executable, os.path.join(HERE, "nhac-han.py")], input=vao or json.dumps({"cwd": cwd, "prompt": "x"}),
                           capture_output=True, text=True, env=env, timeout=20, cwd=d)
        assert r.returncode == 0 and not r.stderr, r.stderr
        return r.stdout

    DP = repo("ten-thu-muc-khac", "https://github.com/tsumind-org/tsumind-standards.git")
    KHAC = repo("tsumind-standards", "https://github.com/tsumind-org/tsu2015.git")
    A = ["env:production", "CF", "cloudflare", "tsu2015", "q", "2026-12-24", "2027-03-24", "2027-03-10", "thay o Environment; docs/HA_TANG.md",
         "tsu2015-ci", "https://dash.cloudflare.com/profile/api-tokens"]
    S = so("so.tsv", A)
    check("con 4 ngay (cot nhac cu da qua) => im", chay(DP, "2027-03-20", S) == "")
    for n, con in (("21", 3), ("22", 2), ("23", 1)):
        check(f"{n}/03 repo khac => im", chay(KHAC, f"2027-03-{n}", S) == "")
        r = chay(DP, f"2027-03-{n}", S)
        check(f"{n}/03 dieu phoi => nhac con {con} ngay, du ten, ngay, trang, noi thay",
              f"({con} ngay, 24/03/2027)" in r and '"tsu2015-ci"' in r and "profile/api-tokens" in r and "docs/HA_TANG.md" in r)
        check(f"{n}/03 lan hai cung ngay => im", chay(DP, f"2027-03-{n}", S) == "")
    check("dung ngay het han => nhac", "(0 ngay" in chay(DP, "2027-03-24", S))
    check("qua han chua thay => van nhac moi ngay mot lan",
          "DA HET HAN 2 ngay" in chay(DP, "2027-03-26", S) and chay(DP, "2027-03-26", S) == "")
    check("tep trang thai quyen 600", os.stat(os.path.join(d, "trang-thai", "tt")).st_mode & 0o777 == 0o600)
    B = ["kho:b", "", "x", "d", "q", "2026-12-24", "2027-03-23"]
    r = chay(DP, "2027-03-21", so("hai.tsv", A, B), "hai")
    check("hai token => mot lan nhac, moi token mot dong", r.count("\n- ") == 2)
    V = ["kho:v", "", "x", "d", "q", "2026-12-24", "khong-han"]
    check("token khong han => im", chay(DP, "2027-03-21", so("v.tsv", V), "v") == "")
    MAT = os.path.join(d, "khong.tsv")
    check("mat so o repo khac => im", chay(KHAC, "2027-01-01", MAT, "mat") == "")
    check("mat so => bao mot dong, mot lan moi ngay",
          "thieu, rong hoac hong" in chay(DP, "2027-01-01", MAT, "mat") and chay(DP, "2027-01-01", MAT, "mat") == "")
    with open(os.path.join(d, "nhi-phan.tsv"), "wb") as f:
        f.write(b"tep\tbien\n\xff\xfe\t\n")
    check("so khong phai UTF-8 => bao, khong im", "thieu, rong hoac hong" in chay(DP, "2027-01-01", os.path.join(d, "nhi-phan.tsv"), "np"))
    H = ["kho:h", "", "x", "d", "q", "2026-12-24", "24-03-2027"]
    check("ngay sai khuon => bao dung dong do", "kho:h" in chay(DP, "2027-01-01", so("h.tsv", H), "h"))
    G = B[:7] + ["", "gia " + "a1" * 20]
    r = chay(DP, "2027-03-21", so("g.tsv", G), "g")
    check("ghi chu sua tay giong bi mat => che", "a1a1" not in r and "[da che]" in r)
    W = os.path.join(d, "wt")
    subprocess.run(["git", "-C", DP, "-c", "user.name=a", "-c", "user.email=a@vi-du.test", "commit", "-q", "--allow-empty", "-m", "x"], check=True)
    subprocess.run(["git", "-C", DP, "worktree", "add", "-q", W], check=True)
    check("worktree cua repo dieu phoi => nhac", "tsu2015-ci" in chay(W, "2027-03-21", S, "wt"))
    for i, (url, co) in enumerate((("git@github.com:tsumind-org/tsumind-standards.git", True),
                                   ("https://github.com/tsumind-org/tsumind-standards-web", False),
                                   ("https://vi-du.test/github.com/tsumind-org/tsumind-standards", False), (None, False))):
        check(f"remote {url} => {'nhac' if co else 'im'}", bool(chay(repo(f"r{i}", url), "2027-03-21", S, f"r{i}")) == co)
    check("dau vao hong, ngoai git => ma 0, im", chay(d, "2027-03-21", S, "hong", vao="khong phai json") == "")

print(f"{ok}/{total} dat")
sys.exit(0 if ok == total else 1)
