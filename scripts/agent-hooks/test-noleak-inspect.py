#!/usr/bin/env python3
"""Kiem thu noleak-inspect.py bang du lieu GIA (khong co bi mat that). Chay: python3 scripts/agent-hooks/test-noleak-inspect.py

Trong tam XD-0027: liet ke thu muc bi mat chi in ten muc + loai + kich thuoc + quyen, KHONG in noi dung, an ten kha nghi."""
import sys; sys.dont_write_bytecode = True  # khong sinh __pycache__
import os, shutil, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
I = os.path.join(HERE, "noleak-inspect.py")
GIA = "notreal_notreal_GIATRI_KHONG_DUOC_IN_0123"
TEN_KHA_NGHI = "aB3dE5gH7jK9mN1pQ3sT5vX7"  # >= 20 ky tu, du thuong/hoa/so, khong `_`

S = tempfile.mkdtemp()
D = os.path.join(S, "bi-mat"); os.makedirs(D); os.chmod(D, 0o700)
with open(os.path.join(D, "cloudflare-x.env"), "w") as f: f.write(f"CLOUDFLARE_API_TOKEN={GIA}\n")
os.chmod(os.path.join(D, "cloudflare-x.env"), 0o600)
with open(os.path.join(D, "mo-rong.env"), "w") as f: f.write(f"A={GIA}\n")
os.chmod(os.path.join(D, "mo-rong.env"), 0o644)
with open(os.path.join(D, TEN_KHA_NGHI), "w") as f: f.write(GIA)
os.makedirs(os.path.join(D, "khoa-ky"))
os.symlink(os.path.join(D, "cloudflare-x.env"), os.path.join(D, "lien-ket.env"))
R = os.path.join(S, "rong"); os.makedirs(R)
GIA_DONG = "x\n   - dong-gia [tep]\x1b[31m"  # khong bi safe_name an, de kiem nhanh thay ky tu
with open(os.path.join(D, GIA_DONG), "w") as f: f.write("x")

def chay(*a):
    p = subprocess.run([sys.executable, I, *a], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr

loi = 0
def kiem(ten, dk):
    global loi
    print(("DAT  " if dk else "TRUOT ") + ten)
    loi += 0 if dk else 1

ma, out = chay(D)
kiem("thu muc: ma thoat 0", ma == 0)
kiem("thu muc: khong in gia tri", GIA not in out)
kiem("thu muc: in quyen thu muc 0o700", "la thu muc, quyen 0o700" in out)
kiem("thu muc: liet ke ten tep .env", "- cloudflare-x.env [tep," in out)
kiem("thu muc: khong in ten khoa trong tep", "CLOUDFLARE_API_TOKEN" not in out)
kiem("thu muc: canh bao tep 644", "mo-rong.env [tep" in out and "CANH BAO: nhom/nguoi khac doc duoc" in out)
kiem("thu muc: an ten muc kha nghi", TEN_KHA_NGHI not in out and "an ten khoa kha nghi" in out)
kiem("thu muc: thu muc con", "- khoa-ky [thu-muc," in out)
kiem("thu muc: lien ket khong theo", "- lien-ket.env [lien-ket," in out)
os.chmod(D, 0o755)
ma, out = chay(D)
kiem("thu muc 755: canh bao chmod 700", "nen chmod 700" in out)
ma, out = chay(R)
kiem("thu muc rong", "(rong)" in out and ma == 0)
os.chmod(D, 0o700)
ma, out = chay(D)
kiem("ten co ky tu dieu khien khong gia duoc dong", "\n   - dong-gia" not in out and "\x1b" not in out and "x?   - dong-gia [tep]?[31m" in out)
os.chmod(D, 0o600)
ma, out = chay(D)
os.chmod(D, 0o700)
kiem("thu muc thieu quyen x: bao so muc khong doc duoc", "muc khong doc duoc sieu du lieu" in out)
ma, out = chay(os.path.join(D, "cloudflare-x.env"))
kiem("tep: van in ten khoa, khong gia tri", "CLOUDFLARE_API_TOKEN" in out and GIA not in out)

shutil.rmtree(S, ignore_errors=True)
print(f"\n{14 - loi}/14 dat")
sys.exit(1 if loi else 0)
