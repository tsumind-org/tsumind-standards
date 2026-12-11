# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Cổng liên tục khoá chưa nhận khoá ECDSA P-256 (updater .NET)

- **Mã phiếu**: XD-0045
- **Từ**: tsumind-org/tsufiles (phiên REL1 R3) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 10/12/2026
- **Trạng thái**: ĐÃ XONG
- **Ưu tiên / hạn**: vừa - chặn DP-0005.tsufiles (hạn soạn **18/12/2026**)
- **AKB**: không

## 1. Bối cảnh

Phiếu DP-0005.tsufiles (Phase REL1 nhóm R3) đòi soạn `docs/key-continuity/tsufiles.json` và cổng
`scripts/kiem-lien-tuc-khoa.py --nhap` thoát 3. Khoá ký cập nhật của TsuFiles (kế thừa Filee, .NET) là **ECDSA P-256 / SHA-256**:
`public_key` = base64 SubjectPublicKeyInfo DER ghim ở `TsuFilesUpdatePublicKey`, chữ ký = base64 64 byte `r||s` (IEEE P1363) trên
đúng byte tệp - `src/TsuFiles.App/Services/UpdateSignature.cs`, ký bằng `tools/sign-checksums-vn.sh`. Cổng (cả v13.71.0) chỉ nhận
`minisign | ed25519 | openpgp` nên tuyên bố đúng sự thật trượt khuôn. Khoá đã ghim trong bản đã cài 2.4.0/2.4.1 nên KHÔNG đổi được
thuật toán (đổi = xoay khoá, trái D-06).

## 2. Việc / đề xuất cụ thể

- [x] Thêm `alg: "ecdsa-p256"` vào `scripts/kiem-lien-tuc-khoa.py` (bản vá đã thử ở mục 3, thuần Python như Ed25519, không gói ngoài):
      `public_key` = base64 SPKI DER P-256 không nén (91 byte, tiền tố cố định, kiểm điểm nằm trên đường cong); `fingerprint` =
      `sha256:` + SHA-256 của SPKI DER; chữ ký `.sig` = base64 `r||s` 64 byte trên SHA-256 của tệp.
- [x] Thêm ca vào `scripts/test-kiem-lien-tuc-khoa.py` (đúng / sai khoá / sửa 1 byte / khoá không trên đường cong / chữ ký 0 hoặc >= n)
- [x] Ghi `ecdsa-p256` vào `DISTRIBUTION_TRUST.md` 2.1 điểm 1 + `templates/lien-tuc-khoa/README.md` (cách ký: cùng công cụ ký tệp
      kiểm tổng của sản phẩm; chủ dự án ký ngoại tuyến)
- [x] Phát hành tag, nhắn phiên tsufiles để sync

## 3. Bằng chứng

- Tuyên bố đã soạn: `tsumind-org/tsufiles` nhánh `docs/rel1-r3-lien-tuc-khoa`, `docs/key-continuity/tsufiles.json` (2 khoá: chính có
  trong 2.4.0-vn.1/2.4.1-vn.1, dự phòng ngoại tuyến UQ3).
- Cổng 13.64.0:

```text
✗ keys[0].alg phải là minisign | ed25519 | openpgp
✗ keys[1].alg phải là minisign | ed25519 | openpgp
```

- Cổng đã vá (bản sao, không sửa `.standards/`): `--nhap` tuyên bố tsufiles thoát 3; `--van-tay ecdsa-p256` cho
  `sha256:f8fe2e04…daee` / `sha256:ca8e991e…dbd8`, trùng `sha256sum` của SPKI DER do `openssl` xuất. Thử bằng khoá GIẢ sinh một lần
  (`cryptography`, P1363): chữ ký đúng thoát 0 (16 lần, chữ ký ngẫu nhiên), khoá khác thoát 1, nội dung sửa 1 byte thoát 1; mẫu
  `templates/lien-tuc-khoa/ma-san-pham.json` vẫn `--nhap` thoát 3.

Bản vá (diff so với 13.64.0, áp được lên 13.71.0 nếu vùng này chưa đổi):

```diff
--- a/scripts/kiem-lien-tuc-khoa.py
+++ b/scripts/kiem-lien-tuc-khoa.py
@@ -12,6 +12,8 @@
   minisign  khoá minisign/Tauri (`public_key` = dòng base64 của tệp khoá công khai, hoặc cả tệp mã hoá base64 như cấu
             hình Tauri); chữ ký = tệp minisign (hoặc base64 của nó như `.sig` Tauri). Kiểm cả chữ ký toàn cục.
   ed25519   khoá Ed25519 thô (`public_key` = base64 32 byte); chữ ký = base64 64 byte.
+  ecdsa-p256 khoá ECDSA P-256 (`public_key` = base64 SubjectPublicKeyInfo DER, như updater .NET ghim); vân tay = SHA-256
+            của SPKI DER; chữ ký = base64 64 byte r||s (IEEE P1363) trên SHA-256 của tệp.
   openpgp   khoá OpenPGP bọc ASCII; chữ ký tách bọc ASCII; vân tay = 40 ký tự hex của khoá chính.
 
 Cách dùng:
@@ -253,6 +255,74 @@
     return pk
 
 
+# ECDSA P-256 / SHA-256 (khoá updater .NET kiểu `ECDsa.ImportSubjectPublicKeyInfo`, chữ ký IEEE P1363 r||s 64 byte) - viết
+# thuần Python (FIPS 186-4, SEC 1) như Ed25519 ở trên để CI không cần gói ngoài. Chỉ KIỂM (khoá công khai), không ký.
+_EP = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
+_EA = _EP - 3
+_EB = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
+_EN = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
+_EG = (0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
+       0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5)
+# Tiền tố DER cố định của SubjectPublicKeyInfo P-256 không nén: SEQ{SEQ{id-ecPublicKey, prime256v1}, BIT STRING 0x04||X||Y}.
+_SPKI_P256 = bytes.fromhex("3059301306072a8648ce3d020106082a8648ce3d030107034200")
+
+
+def _ec_cong(a, b):
+    if a is None:
+        return b
+    if b is None:
+        return a
+    if a[0] == b[0]:
+        if (a[1] + b[1]) % _EP == 0:
+            return None
+        m = (3 * a[0] * a[0] + _EA) * pow(2 * a[1], -1, _EP) % _EP
+    else:
+        m = (b[1] - a[1]) * pow(b[0] - a[0], -1, _EP) % _EP
+    x = (m * m - a[0] - b[0]) % _EP
+    return (x, (m * (a[0] - x) - a[1]) % _EP)
+
+
+def _ec_nhan(k: int, p):
+    r = None
+    while k:
+        if k & 1:
+            r = _ec_cong(r, p)
+        p = _ec_cong(p, p)
+        k >>= 1
+    return r
+
+
+def ecdsa_p256_khoa(public_key: str) -> tuple[bytes, tuple[int, int]]:
+    """(SPKI DER, điểm (x, y)). `public_key` = base64 SubjectPublicKeyInfo DER (91 byte) - đúng chuỗi ghim trong app."""
+    der = _b64(public_key, "public_key ecdsa-p256")
+    if len(der) != 91 or der[:26] != _SPKI_P256 or der[26] != 4:
+        raise LoiKhuon("public_key ecdsa-p256: phải là base64 SubjectPublicKeyInfo P-256 không nén (91 byte DER)")
+    x, y = int.from_bytes(der[27:59], "big"), int.from_bytes(der[59:91], "big")
+    if not (x < _EP and y < _EP and (y * y - x * x * x - _EA * x - _EB) % _EP == 0):
+        raise LoiKhuon("public_key ecdsa-p256: điểm không nằm trên đường cong P-256")
+    return der, (x, y)
+
+
+def ecdsa_p256_kiem(public_key: str, msg: bytes, sig_text: str) -> str | None:
+    """None nếu đạt. Chữ ký = base64 của 64 byte r||s (IEEE P1363) trên SHA-256(msg)."""
+    try:
+        q = ecdsa_p256_khoa(public_key)[1]
+        sig = _b64(sig_text, "chữ ký ecdsa-p256")
+    except LoiKhuon as e:
+        return str(e)
+    if len(sig) != 64:
+        return "chữ ký ecdsa-p256 phải đúng 64 byte r||s (IEEE P1363)"
+    r, s = int.from_bytes(sig[:32], "big"), int.from_bytes(sig[32:], "big")
+    if not (0 < r < _EN and 0 < s < _EN):
+        return "chữ ký ecdsa-p256 ngoài miền"
+    e = int.from_bytes(hashlib.sha256(msg).digest(), "big")
+    w = pow(s, -1, _EN)
+    p = _ec_cong(_ec_nhan(e * w % _EN, _EG), _ec_nhan(r * w % _EN, q))
+    if p is None or p[0] % _EN != r:
+        return "chữ ký ecdsa-p256 KHÔNG khớp nội dung tệp"
+    return None
+
+
 def _gpg() -> str | None:
     return shutil.which("gpg")
 
@@ -322,6 +392,8 @@
         return "sha256:" + hashlib.sha256(ed25519_khoa(public_key)).hexdigest()
     if alg == "openpgp":
         return "openpgp:" + openpgp_van_tay(public_key)
+    if alg == "ecdsa-p256":
+        return "sha256:" + hashlib.sha256(ecdsa_p256_khoa(public_key)[0]).hexdigest()
     raise LoiKhuon(f"alg không hỗ trợ: {alg}")
 
 
@@ -335,6 +407,7 @@
 _KHOA_RENAME = {"brand_from", "brand_to", "names_from", "name_to", "repo_from", "repo_to"}
 _KHOA_KEY = {"id", "alg", "purpose", "public_key", "fingerprint", "changed", "note"}
 _KHOA_KEY_V2 = _KHOA_KEY | {"status", "reason", "replaces", "replaced_by", "retire_date"}
+_ALG = ("minisign", "ed25519", "ecdsa-p256", "openpgp")
 _TRANG_THAI = {"active", "retiring", "retired"}
 _LY_DO = {"routine", "compromised_suspected", "compromised"}
 _LY_DO_LO = {"compromised_suspected", "compromised"}
@@ -455,8 +528,8 @@
         else:
             ids.add(kid)
             theo_id[kid] = k
-        if k.get("alg") not in ("minisign", "ed25519", "openpgp"):
-            loi.append(f"{nhan}.alg phải là minisign | ed25519 | openpgp")
+        if k.get("alg") not in _ALG:
+            loi.append(f"{nhan}.alg phải là {' | '.join(_ALG)}")
         if k.get("purpose") not in _MUC_DICH:
             loi.append(f"{nhan}.purpose phải thuộc {sorted(_MUC_DICH)}")
         if not v2 and k.get("changed") is not False:
@@ -470,7 +543,7 @@
         if any(x in pkv for x in _DAU_KHOA_RIENG[:3]):
             loi.append(f"{nhan}.public_key trông như KHOÁ RIÊNG - DỪNG, không công bố (HARD STOP 4b)")
             continue
-        if k.get("alg") in ("minisign", "ed25519", "openpgp"):
+        if k.get("alg") in _ALG:
             try:
                 tinh = van_tay(k["alg"], pkv)
             except LoiKhuon as e:
@@ -616,6 +689,8 @@
                     "chữ ký Ed25519 KHÔNG khớp nội dung tệp")
             except LoiKhuon as e:
                 ly_do = str(e)
+        elif alg == "ecdsa-p256":
+            ly_do = ecdsa_p256_kiem(k["public_key"], msg, noi_dung)
         else:
             ly_do = openpgp_kiem(k["public_key"], k["fingerprint"].split(":", 1)[1], msg, noi_dung)
         if ly_do:
```

## 4. Bài học rút ra

- Cổng dùng chung nên liệt kê thuật toán theo **khoá thật đã ghim trong bản đã phát hành** của mọi sản phẩm (kiểm kê trước khi chốt
  khuôn): app .NET/Windows hay dùng ECDSA P-256 (`System.Security.Cryptography` không có Ed25519 sẵn), Tauri dùng minisign.
- Tuyên bố liên tục khoá không được "lách" bằng cách đổi thuật toán: khoá trong app đã cài mới là thứ người dùng tin.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Thêm `ecdsa-p256` vào cổng (bản vá mục 3) | Tuyên bố đúng sự thật, khoá không đổi, thuần Python, ~75 dòng | Thêm một nhánh mật mã cần rà | tsufiles (chọn) |
| B. Ký tuyên bố bằng khoá Ed25519/minisign mới | Không sửa cổng | Khoá mới người dùng chưa tin ⇒ không chứng minh liên tục (bài học DP-0005 mục 4) | - |
| C. Ghi "không áp dụng" | Không việc | Sai: TsuFiles CÓ khoá ký tự quản | - |

## 6. Tiêu chí xong

- Tag bộ quy ước có `ecdsa-p256` + ca kiểm thử; `kiem-lien-tuc-khoa.py --nhap docs/key-continuity/tsufiles.json` (repo tsufiles, sau sync)
  thoát 3.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.87.0` - áp bản vá của phiếu vào `kiem-lien-tuc-khoa.py` (`ecdsa-p256`); test 125 ca (RFC 6979 A.2.5, ngoài miền, điểm ngoài đường cong, SPKI sai, đầu-cuối, đối chiếu chéo `cryptography`); `DISTRIBUTION_TRUST.md` v1.8.1 + `templates/lien-tuc-khoa/README.md`.
- **Ngày**: 11/12/2026
- **Ghi chú cho phiên gửi**: sync `.standards` >= 13.87.0 rồi chạy `kiem-lien-tuc-khoa.py --nhap docs/key-continuity/tsufiles.json` (mong thoát 3 = nháp đủ khuôn, thiếu chữ ký); ký ngoại tuyến bằng `tools/sign-checksums-vn.sh` (chủ dự án). Cổng không thấy khoá riêng.
