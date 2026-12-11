#!/usr/bin/env python3
"""Kiểm thử kiem-lien-tuc-khoa.py - chỉ dùng khoá GIẢ sinh trong thư mục tạm (không chạm khoá thật).

Chạy: python3 -I scripts/test-kiem-lien-tuc-khoa.py   (thoát 0 = mọi ca đạt)
Ca OpenPGP/minisign CLI tự bỏ qua (ghi rõ) khi máy không có `gpg`/`minisign`.
"""
from __future__ import annotations

import base64
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

GOC = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("klk", GOC / "kiem-lien-tuc-khoa.py")
klk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(klk)  # type: ignore[union-attr]

DAT = 0
TRUOT = 0


def ca(ten: str, dieu_kien: bool) -> None:
    global DAT, TRUOT
    if dieu_kien:
        DAT += 1
    else:
        TRUOT += 1
        print(f"TRƯỢT: {ten}")


def chay(*args: str) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        ma = klk.main(list(args))
    return ma, out.getvalue()


# --- Vector RFC 8032 mục 7.1, TEST 1 + TEST 2 ---------------------------------------------------------------------
hat1 = bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
pk1 = bytes.fromhex("d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a")
sig1 = bytes.fromhex(
    "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b"
)
ca("RFC8032-1 khoá công khai", klk.ed25519_khoa_cong_khai(hat1) == pk1)
ca("RFC8032-1 ký", klk.ed25519_ky(hat1, b"") == sig1)
ca("RFC8032-1 kiểm", klk.ed25519_kiem(pk1, b"", sig1))
ca("RFC8032-1 sai thông điệp", not klk.ed25519_kiem(pk1, b"x", sig1))
# Đối chiếu chéo với thư viện `cryptography` nếu có (không bắt buộc ở CI)
try:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization

    for i in range(3):
        hat = hashlib.sha256(b"doi-chieu-%d" % i).digest()
        k = Ed25519PrivateKey.from_private_bytes(hat)
        pk = k.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
        m = b"thong-diep-%d" % i * (i + 1)
        ca(f"đối chiếu cryptography khoá #{i}", klk.ed25519_khoa_cong_khai(hat) == pk)
        ca(f"đối chiếu cryptography chữ ký #{i}", klk.ed25519_ky(hat, m) == k.sign(m) and klk.ed25519_kiem(pk, m, k.sign(m)))
except ImportError:
    print("BỎ QUA: không có cryptography - ca đối chiếu chéo")
ca("S >= L bị từ chối", not klk.ed25519_kiem(pk1, b"", sig1[:32] + (2**253).to_bytes(32, "little")))


# --- Trợ giúp minisign giả ----------------------------------------------------------------------------------------
def minisign_pub(hat: bytes, kid: bytes) -> str:
    raw = b"Ed" + kid + klk.ed25519_khoa_cong_khai(hat)
    return "untrusted comment: minisign public key GIA\n" + base64.b64encode(raw).decode() + "\n"


def minisign_sig(hat: bytes, kid: bytes, msg: bytes, prehash: bool = True, trusted: str = "timestamp:1 file:x") -> str:
    alg = b"ED" if prehash else b"Ed"
    noi = hashlib.blake2b(msg, digest_size=64).digest() if prehash else msg
    s = klk.ed25519_ky(hat, noi)
    g = klk.ed25519_ky(hat, s + trusted.encode())
    return (
        "untrusted comment: signature GIA\n"
        + base64.b64encode(alg + kid + s).decode()
        + f"\ntrusted comment: {trusted}\n"
        + base64.b64encode(g).decode()
        + "\n"
    )


HAT_A = hashlib.sha256(b"khoa-gia-A-test-token-not-real").digest()
HAT_B = hashlib.sha256(b"khoa-gia-B-test-token-not-real").digest()
HAT_C = hashlib.sha256(b"khoa-gia-C-test-token-not-real").digest()
KID_A = bytes.fromhex("0102030405060708")
KID_B = bytes.fromhex("1112131415161718")
# Dấu hiệu khoá riêng GIẢ, ghép động để máy quét bí mật không báo nhầm (không có khoá thật nào ở đây)
GIA_OPENSSH = "-----BEGIN OPENSSH " + "PRIVATE" + " KEY-----"
GIA_MINISIGN = "untrusted comment: minisign encrypted " + "secret" + " key\n" + "RW" + "Q="


def tuyen_bo(keys: list[dict], product: str = "spgia") -> dict:
    return {
        "v": 1,
        "type": "tsumind-key-continuity",
        "product": product,
        "effective_date": "2026-11-30",
        "rename": {
            "brand_from": "TsuDEV",
            "brand_to": "TsuMIND",
            "names_from": ["tsudev-spgia"],
            "name_to": product,
            "repo_from": "https://github.com/tsudev-org/tsudev-spgia",
            "repo_to": "https://github.com/tsumind-org/spgia",
        },
        "keys": keys,
        "statement": "Đổi tên TsuDEV thành TsuMIND không đổi bất kỳ khoá ký nào liệt kê dưới đây.",
    }


def khoa(id_: str, alg: str, pub: str, purpose: str = "updater") -> dict:
    return {"id": id_, "alg": alg, "purpose": purpose, "public_key": pub, "fingerprint": klk.van_tay(alg, pub), "changed": False}


# --- ECDSA P-256 / SHA-256 (khoá updater .NET, XD-0045) ---------------------------------------------------------------
def ecdsa_spki(d_: int) -> bytes:
    x, y = klk._ec_nhan(d_, klk._EG)
    return klk._SPKI_P256 + b"\x04" + x.to_bytes(32, "big") + y.to_bytes(32, "big")


def ecdsa_ky(d_: int, msg: bytes, k_: int) -> bytes:
    """Chỉ để kiểm thử (k cố định): r||s IEEE P1363."""
    n = klk._EN
    r_ = klk._ec_nhan(k_, klk._EG)[0] % n
    e_ = int.from_bytes(hashlib.sha256(msg).digest(), "big")
    s_ = pow(k_, -1, n) * (e_ + r_ * d_) % n
    return r_.to_bytes(32, "big") + s_.to_bytes(32, "big")


# Vector RFC 6979 phụ lục A.2.5 (P-256, SHA-256, thông điệp "sample")
D6979 = 0xC9AFA9D845BA75166B5C215767B1D6934E50C3DB36E89B127B8A622B120F6721
K6979 = 0xA6E3C57DD01ABE90086538398355DD4C3B17AA873382B0F24D6129493D8AAD60
SIG6979 = bytes.fromhex(
    "EFD48B2AACB6A8FD1140DD9CD45E81D69D2C877B56AAF991C34D0EA84EAF3716F7CB1C942D657C41D436C7A1B6E29F65F3E900DBB9AFF4064DC4AB2F843ACDA8"
)
PUB6979 = base64.b64encode(ecdsa_spki(D6979)).decode()
ca("RFC6979 khoá công khai", klk._ec_nhan(D6979, klk._EG)[0]
   == 0x60FED4BA255A9D31C961EB74C6356D68C049B8923B61FA6CE669622E60F29FB6)
ca("RFC6979 chữ ký (k cố định)", ecdsa_ky(D6979, b"sample", K6979) == SIG6979)
B64_6979 = base64.b64encode(SIG6979).decode()
ca("RFC6979 kiểm đạt", klk.ecdsa_p256_kiem(PUB6979, b"sample", B64_6979) is None)
ca("RFC6979 sai thông điệp", klk.ecdsa_p256_kiem(PUB6979, b"samplf", B64_6979) is not None)
sua = bytearray(SIG6979); sua[40] ^= 1
ca("sửa 1 bit chữ ký", klk.ecdsa_p256_kiem(PUB6979, b"sample", base64.b64encode(bytes(sua)).decode()) is not None)
khac = base64.b64encode(ecdsa_spki(D6979 + 1)).decode()
ca("khoá khác ⇒ trượt", klk.ecdsa_p256_kiem(khac, b"sample", B64_6979) is not None)
n_ = klk._EN
for ten, r_, s_ in (("r = 0", 0, 1), ("s = 0", 1, 0), ("r >= n", n_, 1), ("s >= n", 1, n_)):
    chu_ky = base64.b64encode(r_.to_bytes(32, "big") + s_.to_bytes(32, "big")).decode()
    ca(f"chữ ký {ten} ngoài miền", "ngoài miền" in (klk.ecdsa_p256_kiem(PUB6979, b"sample", chu_ky) or ""))
ca("chữ ký sai độ dài", "64 byte" in (klk.ecdsa_p256_kiem(PUB6979, b"sample", base64.b64encode(b"x" * 63).decode()) or ""))
# khoá không nằm trên đường cong: giữ X, đổi Y
der = bytearray(ecdsa_spki(D6979)); der[-1] ^= 1
ca("điểm không trên đường cong bị từ chối", "đường cong" in (klk.ecdsa_p256_kiem(base64.b64encode(bytes(der)).decode(), b"sample", B64_6979) or ""))
ca("SPKI sai tiền tố bị từ chối", "SubjectPublicKeyInfo" in (klk.ecdsa_p256_kiem(base64.b64encode(b"\x00" * 91).decode(), b"sample", B64_6979) or ""))
ca("khoá Ed25519 32 byte không nhận là ecdsa-p256", "SubjectPublicKeyInfo" in (klk.ecdsa_p256_kiem(base64.b64encode(pk1).decode(), b"sample", B64_6979) or ""))
# vân tay = sha256 của SPKI DER
ca("vân tay ecdsa-p256 = sha256(SPKI DER)", klk.van_tay("ecdsa-p256", PUB6979) == "sha256:" + hashlib.sha256(ecdsa_spki(D6979)).hexdigest())
# đối chiếu chéo với `cryptography` nếu có
try:
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature

    for i in range(3):
        kk = ec.generate_private_key(ec.SECP256R1())
        spki = kk.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
        m = b"doi-chieu-ecdsa-%d" % i
        r_, s_ = decode_dss_signature(kk.sign(m, ec.ECDSA(hashes.SHA256())))
        chu_ky = base64.b64encode(r_.to_bytes(32, "big") + s_.to_bytes(32, "big")).decode()
        ca(f"đối chiếu cryptography ecdsa #{i}", klk.ecdsa_p256_kiem(base64.b64encode(spki).decode(), m, chu_ky) is None)
        ca(f"đối chiếu cryptography vân tay #{i}", klk.van_tay("ecdsa-p256", base64.b64encode(spki).decode()) == "sha256:" + hashlib.sha256(spki).hexdigest())
except ImportError:
    print("BỎ QUA: không có cryptography - ca đối chiếu chéo ECDSA")

with tempfile.TemporaryDirectory() as td_e:
    de = Path(td_e)
    tb = tuyen_bo([khoa("tsufiles-updater", "ecdsa-p256", PUB6979)], product="tsufiles")
    tep_e = de / "tsufiles.json"
    tep_e.write_text(json.dumps(tb, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    msg_e = tep_e.read_bytes()
    sig_e = de / "tsufiles.json.tsufiles-updater.sig"
    ma, out = chay("--nhap", str(tep_e))
    ca("ecdsa-p256: thiếu chữ ký ⇒ nháp thoát 3", ma == 3 and "0/1" in out)
    sig_e.write_text(base64.b64encode(ecdsa_ky(D6979, msg_e, K6979)).decode() + "\n", encoding="utf-8")
    ma, out = chay(str(tep_e))
    ca("ecdsa-p256: chữ ký đúng ⇒ thoát 0", ma == 0 and "1/1" in out)
    sig_e.write_text(base64.b64encode(ecdsa_ky(D6979, msg_e + b" ", K6979)).decode(), encoding="utf-8")
    ca("ecdsa-p256: chữ ký trên nội dung khác ⇒ thoát 1", chay(str(tep_e))[0] == 1)
    sig_e.write_text(base64.b64encode(ecdsa_ky(D6979 + 1, msg_e, K6979)).decode(), encoding="utf-8")
    ca("ecdsa-p256: chữ ký bởi khoá khác ⇒ thoát 1", chay(str(tep_e))[0] == 1)
    tb["keys"][0]["fingerprint"] = "sha256:" + "0" * 64
    tep_e.write_text(json.dumps(tb, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ca("ecdsa-p256: vân tay khai sai ⇒ thoát 1", chay(str(tep_e))[0] == 1)

with tempfile.TemporaryDirectory() as td:
    d = Path(td)
    pub_a = minisign_pub(HAT_A, KID_A)
    pub_a_tauri = base64.b64encode(pub_a.encode()).decode()  # dạng ghim trong tauri.conf.json
    pub_c = base64.b64encode(klk.ed25519_khoa_cong_khai(HAT_C)).decode()
    ca("vân tay minisign bỏ qua dạng bọc base64", klk.van_tay("minisign", pub_a) == klk.van_tay("minisign", pub_a_tauri))

    du = tuyen_bo([khoa("spgia-updater", "minisign", pub_a_tauri), khoa("tsu-versions-2026", "ed25519", pub_c, "versions")])
    tep = d / "spgia.json"
    tep.write_text(json.dumps(du, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    msg = tep.read_bytes()

    ma, out = chay(str(tep))
    ca("thiếu mọi chữ ký ⇒ thoát 1", ma == 1 and "thiếu chữ ký" in out)
    ma, out = chay("--nhap", str(tep))
    ca("bản nháp thiếu chữ ký ⇒ thoát 3", ma == 3 and "0/2" in out)

    sig_a = tep.with_name("spgia.json.spgia-updater.sig")
    sig_c = tep.with_name("spgia.json.tsu-versions-2026.sig")
    # `.sig` Tauri = base64 của cả tệp chữ ký minisign
    sig_a.write_text(base64.b64encode(minisign_sig(HAT_A, KID_A, msg).encode()).decode(), encoding="utf-8")
    ma, out = chay("--nhap", str(tep))
    ca("nháp 1/2 ⇒ thoát 3", ma == 3 and "1/2" in out)
    sig_c.write_text(base64.b64encode(klk.ed25519_ky(HAT_C, msg)).decode() + "\n", encoding="utf-8")
    ma, out = chay(str(tep))
    ca("đủ chữ ký hợp lệ ⇒ thoát 0", ma == 0 and "2/2" in out)

    # minisign dạng tệp chữ ký thường, không prehash
    sig_a.write_text(minisign_sig(HAT_A, KID_A, msg, prehash=False), encoding="utf-8")
    ca("minisign không prehash ⇒ đạt", chay(str(tep))[0] == 0)

    # ký nội dung khác
    sig_a.write_text(minisign_sig(HAT_A, KID_A, msg + b" "), encoding="utf-8")
    ma, out = chay(str(tep))
    ca("chữ ký minisign trên nội dung khác ⇒ thoát 1", ma == 1 and "KHÔNG khớp" in out)

    # khoá khác cùng id
    sig_a.write_text(minisign_sig(HAT_B, KID_A, msg), encoding="utf-8")
    ca("chữ ký minisign bởi khoá khác ⇒ thoát 1", chay(str(tep))[0] == 1)

    # id khoá khác
    sig_a.write_text(minisign_sig(HAT_A, KID_B, msg), encoding="utf-8")
    ma, out = chay(str(tep))
    ca("chữ ký minisign id khoá khác ⇒ thoát 1", ma == 1 and "id khoá khác" in out)

    # sửa trusted comment sau khi ký
    s = minisign_sig(HAT_A, KID_A, msg).replace("trusted comment: timestamp:1", "trusted comment: timestamp:2")
    sig_a.write_text(s, encoding="utf-8")
    ma, out = chay(str(tep))
    ca("trusted comment bị sửa ⇒ thoát 1", ma == 1 and "toàn cục" in out)

    sig_a.write_text(minisign_sig(HAT_A, KID_A, msg), encoding="utf-8")
    ca("khôi phục đạt", chay(str(tep))[0] == 0)

    # sửa tệp sau khi ký
    tep.write_bytes(msg.replace(b"2026-11-30", b"2026-12-01"))
    ma, out = chay(str(tep))
    ca("tệp bị sửa sau khi ký ⇒ thoát 1", ma == 1)
    tep.write_bytes(msg)

    # ed25519 sai
    sig_c.write_text(base64.b64encode(klk.ed25519_ky(HAT_A, msg)).decode(), encoding="utf-8")
    ca("chữ ký ed25519 khoá khác ⇒ thoát 1", chay(str(tep))[0] == 1)
    sig_c.write_text("khong-phai-base64!!", encoding="utf-8")
    ca("chữ ký ed25519 không phải base64 ⇒ thoát 1", chay(str(tep))[0] == 1)
    sig_c.write_text(base64.b64encode(klk.ed25519_ky(HAT_C, msg)).decode(), encoding="utf-8")

    # tên tệp sai
    sai = d / "khac.json"
    shutil.copy(tep, sai)
    ma, out = chay(str(sai))
    ca("tên tệp khác mã sản phẩm ⇒ thoát 1", ma == 1 and "tên tệp" in out)

    # các ca khuôn
    def khuon(sua) -> tuple[int, str]:
        x = json.loads(json.dumps(du))
        sua(x)
        p = d / "k" / f"{x.get('product') if isinstance(x.get('product'), str) else 'x'}.json"
        p.parent.mkdir(exist_ok=True)
        p.write_text(json.dumps(x, ensure_ascii=False), encoding="utf-8")
        return chay("--nhap", str(p))

    ca("khuôn gốc ⇒ nháp 3", khuon(lambda x: None)[0] == 3)
    ma, out = khuon(lambda x: x["keys"][0].__setitem__("changed", True))
    ca("changed=true ⇒ thoát 1 (D-06)", ma == 1 and "D-06" in out)
    ma, out = khuon(lambda x: x["keys"][0].__setitem__("fingerprint", "sha256:" + "0" * 64))
    ca("vân tay lệch ⇒ thoát 1", ma == 1 and "fingerprint" in out)
    ma, out = khuon(lambda x: x["keys"][0].__setitem__("private_key", "x"))
    ca("trường private_key ⇒ thoát 1", ma == 1 and "khoá riêng" in out)
    ma, out = khuon(lambda x: x["keys"][1].__setitem__("public_key", GIA_OPENSSH))
    ca("public_key là khoá riêng ⇒ thoát 1", ma == 1 and "KHOÁ RIÊNG" in out)
    ma, out = khuon(lambda x: x["keys"][1].__setitem__("public_key", GIA_MINISIGN))
    ca("public_key là tệp khoá bí mật minisign ⇒ thoát 1", ma == 1)
    ca("id trùng ⇒ thoát 1", khuon(lambda x: x["keys"][1].__setitem__("id", "spgia-updater"))[0] == 1)
    ca("alg lạ ⇒ thoát 1", khuon(lambda x: x["keys"][0].__setitem__("alg", "rsa"))[0] == 1)
    ca("purpose lạ ⇒ thoát 1", khuon(lambda x: x["keys"][0].__setitem__("purpose", "khac"))[0] == 1)
    ca("keys rỗng ⇒ thoát 1", khuon(lambda x: x.__setitem__("keys", []))[0] == 1)
    ca("v sai ⇒ thoát 1", khuon(lambda x: x.__setitem__("v", 3))[0] == 1)
    ca("type sai ⇒ thoát 1", khuon(lambda x: x.__setitem__("type", "khac"))[0] == 1)
    ca("ngày sai ⇒ thoát 1", khuon(lambda x: x.__setitem__("effective_date", "30/11/2026"))[0] == 1)
    ca("trường gốc lạ ⇒ thoát 1", khuon(lambda x: x.__setitem__("ghi_chu", "x"))[0] == 1)
    ca("repo không phải github ⇒ thoát 1", khuon(lambda x: x["rename"].__setitem__("repo_to", "http://x"))[0] == 1)
    ca("names_from rỗng ⇒ thoát 1", khuon(lambda x: x["rename"].__setitem__("names_from", []))[0] == 1)
    ca("statement quá ngắn ⇒ thoát 1", khuon(lambda x: x.__setitem__("statement", "ngắn"))[0] == 1)
    ca("ed25519 31 byte ⇒ thoát 1", khuon(lambda x: x["keys"][1].__setitem__("public_key", base64.b64encode(b"x" * 31).decode()))[0] == 1)

    ca("v=2 mà không khoá nào đổi ⇒ thoát 1", "v: 1" in khuon(lambda x: x.__setitem__("v", 2))[1])

    # --- Khuôn v2: đổi tên kèm xoay khoá (XD-0007) ------------------------------------------------------------------
    HAT_D = hashlib.sha256(b"khoa-gia-D-test-token-not-real").digest()
    pub_d = base64.b64encode(klk.ed25519_khoa_cong_khai(HAT_D)).decode()
    d2 = d / "v2"
    d2.mkdir()
    # cosign GIẢ: đạt khi bó có nội dung "ok" (chỉ thử luồng gọi; cosign thật do CI website chạy)
    bin_gia = d / "bin"
    bin_gia.mkdir()
    (bin_gia / "cosign").write_text('#!/bin/sh\nshift; shift; b="$1"; [ "$(cat "$b")" = ok ]\n', encoding="utf-8")
    (bin_gia / "cosign").chmod(0o755)
    os.environ["PATH"] = f"{bin_gia}{os.pathsep}{os.environ.get('PATH', '')}"
    NEO_SIG = {"type": "sigstore", "identity": "https://github.com/tsumind-org/spgia/.github/workflows/ky.yml@refs/heads/main",
               "issuer": "https://token.actions.githubusercontent.com"}

    def tuyen_bo_v2(ly_do: str = "compromised_suspected", neo: bool = True) -> dict:
        cu = khoa("tsu-versions-2026", "ed25519", pub_c, "versions")
        cu.update(changed=True, status="retiring", reason=ly_do, replaced_by="tsu-versions-2026b", retire_date="2026-12-31")
        moi = khoa("tsu-versions-2026b", "ed25519", pub_d, "versions")
        moi.update(changed=True, replaces="tsu-versions-2026")
        x = tuyen_bo([khoa("spgia-updater", "minisign", pub_a_tauri), cu, moi])
        x["v"] = 2
        x["statement"] = ("Đổi tên TsuDEV thành TsuMIND; khoá updater giữ nguyên, khoá bản kê tsu-versions-2026 nghi lộ nên thay "
                          "bằng tsu-versions-2026b - không tin chữ ký của khoá cũ sau ngày thôi dùng.")
        if neo:
            x["trust_anchors"] = [
                {"type": "https", "url": "https://tsumind.com/.well-known/tsumind/key-continuity/spgia.json"},
                dict(NEO_SIG),
                {"type": "pinned-in-app", "apps": ["tsucwico", "tsudisk"], "note": "HD-0029"},
            ]
        return x

    def ghi_v2(x: dict, ky: tuple = ("spgia-updater", "tsu-versions-2026b"), bo: str | None = "ok") -> Path:
        for f in d2.glob("*"):
            f.unlink()
        t = d2 / "spgia.json"
        t.write_text(json.dumps(x, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        m = t.read_bytes()
        hat = {"tsu-versions-2026": HAT_C, "tsu-versions-2026b": HAT_D}
        for kid in ky:
            f = d2 / f"spgia.json.{kid}.sig"
            if kid == "spgia-updater":
                f.write_text(minisign_sig(HAT_A, KID_A, m), encoding="utf-8")
            else:
                f.write_text(base64.b64encode(klk.ed25519_ky(hat[kid], m)).decode(), encoding="utf-8")
        if bo is not None:
            (d2 / "spgia.json.sigstore.json").write_text(bo, encoding="utf-8")
        return t

    def v2(x: dict, *a, co=True, **kw) -> tuple[int, str]:
        t = ghi_v2(x, *a, **kw)
        return chay(*(["--sigstore"] if co else []), str(t))

    ma, out = v2(tuyen_bo_v2())
    ca("v2 nghi lộ: khoá mới + giữ nguyên ký, khoá cũ không ký, sigstore đạt ⇒ thoát 0", ma == 0 and "2/2" in out and "nghi lộ" in out)
    ma, out = v2(tuyen_bo_v2(), ky=("spgia-updater", "tsu-versions-2026b", "tsu-versions-2026"))
    ca("v2 khoá nghi lộ có .sig ⇒ thoát 1", ma == 1 and "KHÔNG được ký" in out)
    ma, out = v2(tuyen_bo_v2(), ky=("spgia-updater",))
    ca("v2 thiếu chữ ký khoá mới ⇒ thoát 1", ma == 1 and "tsu-versions-2026b" in out)
    ma, out = v2(tuyen_bo_v2(neo=False))
    ca("v2 nghi lộ thiếu trust_anchors ⇒ thoát 1", ma == 1 and "trust_anchors" in out)
    ma, out = v2(tuyen_bo_v2(), co=False)
    ca("v2 nghi lộ không --sigstore ⇒ thoát 1 (neo phải được kiểm)", ma == 1 and "--sigstore" in out)
    ma, out = chay("--nhap", str(ghi_v2(tuyen_bo_v2())))
    ca("v2 nghi lộ nháp không --sigstore ⇒ thoát 3", ma == 3 and "--sigstore" in out)
    ma, out = v2(tuyen_bo_v2(), bo="{}")
    ca("v2 bó sigstore rác ⇒ thoát 1", ma == 1 and "cosign" in out)
    ma, out = v2(tuyen_bo_v2(), bo=None)
    ca("v2 neo sigstore thiếu bó ⇒ thoát 1", ma == 1 and "sigstore.json" in out)
    x = tuyen_bo_v2()
    x["trust_anchors"] = [x["trust_anchors"][0], x["trust_anchors"][2],
                          {"type": "signed-git-tag", "repo": "https://github.com/tsumind-org/spgia", "tag": "v1"}]
    ca("v2 nghi lộ chỉ neo lời khai (không sigstore) ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["trust_anchors"][0]["url"] = "https://evil.example/spgia.json"
    ca("v2 neo https sai URL ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["trust_anchors"] = x["trust_anchors"][1:]
    ca("v2 nghi lộ thiếu neo https ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["trust_anchors"].append({"type": "fax"})
    ca("v2 neo loại lạ ⇒ thoát 1", v2(x)[0] == 1)
    for ten, idt in (("repo khác trong org", "https://github.com/tsumind-org/khac/.github/workflows/ky.yml@refs/heads/main"),
                     ("nhánh PR", "https://github.com/tsumind-org/spgia/.github/workflows/ky.yml@refs/pull/1/merge"),
                     ("nhánh khác main", "https://github.com/tsumind-org/spgia/.github/workflows/ky.yml@refs/heads/dev"),
                     ("ngoài org", "https://github.com/ai-do/x/.github/workflows/k.yml@refs/heads/main")):
        x = tuyen_bo_v2()
        x["trust_anchors"][1]["identity"] = idt
        ca(f"v2 sigstore danh tính {ten} ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["trust_anchors"][1]["identity"] = "https://github.com/tsumind-org/spgia/.github/workflows/ky.yml@refs/tags/v1.2.0"
    ca("v2 sigstore danh tính theo thẻ ⇒ thoát 1 (thẻ không có ruleset)", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["rename"]["repo_to"] = "https://github.com/tsumind-org/repo-khac"
    x["trust_anchors"][1]["identity"] = "https://github.com/tsumind-org/repo-khac/.github/workflows/ky.yml@refs/heads/main"
    ca("v2 repo_to khác tsumind-org/<product> ⇒ thoát 1", v2(x)[0] == 1)
    # Rà độc lập phát hiện 1: khoá "mới" = khoá đã lộ đổi id
    x = tuyen_bo_v2()
    x["keys"][2].update(public_key=pub_c, fingerprint=klk.van_tay("ed25519", pub_c))
    ma, out = v2(x)
    ca("v2 khoá mới trùng khoá công khai khoá nghi lộ ⇒ thoát 1", ma == 1 and "trùng khoá công khai" in out)
    ca("v1 hai khoá trùng khoá công khai ⇒ thoát 1",
       khuon(lambda x: x["keys"].append(dict(x["keys"][1], id="ban-sao")))[0] == 1)
    ma, out = v2(tuyen_bo_v2("routine", neo=False))
    ca("v2 xoay thường thiếu ký chéo khoá cũ ⇒ thoát 1", ma == 1 and "tsu-versions-2026.sig" in out)
    ma, out = v2(tuyen_bo_v2("routine", neo=False), ky=("spgia-updater", "tsu-versions-2026b", "tsu-versions-2026"), co=False)
    ca("v2 xoay thường ký chéo đủ ⇒ thoát 0", ma == 0 and "3/3" in out)
    x = tuyen_bo_v2()
    x["keys"][1]["reason"] = "compromised"
    ma, out = v2(x)
    ca("v2 compromised mà retiring ⇒ thoát 1", ma == 1 and "retired" in out)
    x["keys"][1]["status"] = "retired"
    ca("v2 compromised + retired ⇒ đạt", v2(x)[0] == 0)
    x = tuyen_bo_v2()
    x["keys"][2].pop("replaces")
    ca("v2 khoá mới thiếu replaces ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["keys"][1]["replaced_by"] = "spgia-updater"
    ca("v2 replaced_by trỏ sai ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["keys"][2]["purpose"] = "release"
    ca("v2 khoá mới khác purpose ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["keys"][1]["reason"] = "chan"
    ca("v2 reason lạ ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    del x["keys"][1]["retire_date"]
    ca("v2 thiếu retire_date ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["keys"][1]["retire_date"] = "20261231"
    ca("v2 retire_date viết liền ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["keys"][1]["changed"] = False
    ca("v2 khoá retiring changed=false ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["keys"][0]["status"] = "da-mat"
    ca("v2 status lạ ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["statement"] = "TsuDEV đổi tên thành TsuMIND; mọi khoá ký liệt kê trong tệp này GIỮ NGUYÊN, không đổi theo tên."
    ma, out = v2(x)
    ca("v2 câu 'mọi khoá giữ nguyên' khi có khoá đổi ⇒ thoát 1", ma == 1 and "statement" in out)
    # Rà độc lập phát hiện 4: trường sai kiểu ⇒ thoát 1, không traceback
    for ten, sua in (("replaces danh sách", lambda x: x["keys"][2].__setitem__("replaces", ["tsu-versions-2026"])),
                     ("replaced_by đối tượng", lambda x: x["keys"][1].__setitem__("replaced_by", {"a": 1})),
                     ("status danh sách", lambda x: x["keys"][1].__setitem__("status", ["retired"])),
                     ("reason danh sách", lambda x: x["keys"][1].__setitem__("reason", ["routine"])),
                     ("neo type danh sách", lambda x: x["trust_anchors"][0].__setitem__("type", ["https"]))):
        x = tuyen_bo_v2()
        sua(x)
        try:
            ca(f"v2 {ten} ⇒ thoát 1", v2(x)[0] == 1)
        except Exception as e:  # noqa: BLE001
            ca(f"v2 {ten} ⇒ thoát 1 (ném {e.__class__.__name__})", False)
    ca("v=true ⇒ thoát 1", khuon(lambda x: x.__setitem__("v", True))[0] == 1)
    x = tuyen_bo_v2()
    x["v"] = 2.0
    ca("v=2.0 ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["trust_anchors"].pop(1)
    x["keys"][1]["reason"] = "routine"
    x["trust_anchors"].append(dict(NEO_SIG))
    ma, out = chay(str(ghi_v2(x, ky=("spgia-updater", "tsu-versions-2026b", "tsu-versions-2026"))))
    ca("v2 xoay thường có bó sigstore, không --sigstore ⇒ đạt + LƯU Ý", ma == 0 and "CHƯA kiểm" in out)
    x = tuyen_bo_v2()
    x["v"] = 1
    ca("v1 với trường v2 ⇒ thoát 1", v2(x)[0] == 1)
    x = tuyen_bo_v2()
    x["keys"][0]["reason"] = "routine"
    ca("v2 khoá active có reason ⇒ thoát 1", v2(x)[0] == 1)

    ma, _ = chay(str(d / "khong-co.json"))
    ca("tệp không tồn tại ⇒ thoát 1", ma == 1)
    (d / "hong.json").write_text("{", encoding="utf-8")
    ca("JSON hỏng ⇒ thoát 1", chay(str(d / "hong.json"))[0] == 1)
    ca("không đối số ⇒ thoát 2", chay()[0] == 2)

    # --van-tay
    (d / "a.pub").write_text(pub_a, encoding="utf-8")
    ma, out = chay("--van-tay", "minisign", str(d / "a.pub"))
    ca("--van-tay minisign", ma == 0 and out.strip() == klk.van_tay("minisign", pub_a))
    (d / "bi-mat.key").write_text(GIA_MINISIGN + "\n", encoding="utf-8")
    ca("--van-tay từ chối tệp khoá bí mật", chay("--van-tay", "minisign", str(d / "bi-mat.key"))[0] == 1)

    # --- minisign CLI thật (đối chiếu định dạng) -------------------------------------------------------------------
    ms = shutil.which("minisign")
    if ms:
        dm = d / "ms"
        dm.mkdir()
        kq = subprocess.run([ms, "-G", "-W", "-p", str(dm / "k.pub"), "-s", str(dm / "k.key")], capture_output=True, check=False)
        if kq.returncode == 0:
            pub_m = (dm / "k.pub").read_text(encoding="utf-8")
            du_m = tuyen_bo([khoa("spm-updater", "minisign", pub_m)], product="spm")
            tm = dm / "spm.json"
            tm.write_text(json.dumps(du_m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            kq = subprocess.run(
                [ms, "-S", "-s", str(dm / "k.key"), "-m", str(tm), "-x", str(dm / "spm.json.spm-updater.sig")],
                capture_output=True, check=False,
            )
            ca("minisign CLI ký được", kq.returncode == 0)
            ca("minisign CLI ⇒ đạt", chay(str(tm))[0] == 0)
            tm.write_bytes(tm.read_bytes() + b"\n")
            ca("minisign CLI tệp bị sửa ⇒ thoát 1", chay(str(tm))[0] == 1)
        else:
            print("BỎ QUA: minisign -G không chạy được")
    else:
        print("BỎ QUA: không có minisign - ca đối chiếu CLI")

    # --- OpenPGP -------------------------------------------------------------------------------------------------------
    if shutil.which("gpg"):
        gh = d / "gnupg"
        gh.mkdir(mode=0o700)
        g = ["gpg", "--homedir", str(gh), "--batch", "--no-tty", "--pinentry-mode", "loopback", "--passphrase", ""]
        kq = subprocess.run(g + ["--quick-gen-key", "Kho Gia <kho@example.invalid>", "ed25519", "sign", "never"],
                            capture_output=True, check=False)
        if kq.returncode == 0:
            pub_g = subprocess.run(g + ["--armor", "--export"], capture_output=True, check=True).stdout.decode()
            du_g = tuyen_bo([khoa("kho-goi", "openpgp", pub_g, "package-repo")], product="spg")
            tg = d / "spg.json"
            tg.write_text(json.dumps(du_g, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            subprocess.run(g + ["--armor", "--detach-sign", "-o", str(d / "spg.json.kho-goi.sig"), str(tg)],
                           capture_output=True, check=True)
            ca("OpenPGP vân tay 40 hex", len(du_g["keys"][0]["fingerprint"]) == len("openpgp:") + 40)
            ca("OpenPGP ⇒ đạt", chay(str(tg))[0] == 0)
            tg.write_bytes(tg.read_bytes() + b" ")
            ca("OpenPGP tệp bị sửa ⇒ thoát 1", chay(str(tg))[0] == 1)
        else:
            print("BỎ QUA: gpg không tạo được khoá giả")
    else:
        print("BỎ QUA: không có gpg - ca OpenPGP")

print(f"kiem-lien-tuc-khoa: {DAT} đạt, {TRUOT} trượt")
sys.exit(1 if TRUOT else 0)
