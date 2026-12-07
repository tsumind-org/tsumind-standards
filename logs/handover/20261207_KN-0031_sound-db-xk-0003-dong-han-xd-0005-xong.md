# PHIẾU KN-0031 - sound-db: XK-0003 ĐÓNG hẳn (XD-0005 ở tsumind đã xong)

- **Mã phiếu**: KN-0031
- **Từ**: sound-db - **Đến**: tsumind-standards (bảng phiếu cha `20261202-XK3_*`)
- **Thời điểm**: 07/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: thấp

## 1. Bối cảnh

Dòng `sounddb/rp-private.jwk` (mục 2 bảng XK3, dòng 37) còn ghi "còn phiếu `XD-0005` ở `tsudev`". Phiếu đó đã ĐÓNG 05/12/2026.

## 2. Việc / đề xuất cụ thể

- [ ] Sửa dòng `sounddb/rp-private.jwk` trong `logs/handover/20261202-XK3_giai-doan-b-xoay-bi-mat-tu-truoc-cai-lai.md` thành
  "ĐÓNG hẳn 07/12/2026" (giống dòng qulythuchi ở commit `0b822f9`).

## 3. Bằng chứng (không có giá trị bí mật)

- sound-db `logs/handover/20261204_XK-0003_xoay-jwk-rp.md`: Trạng thái **ĐÓNG - ĐÃ GỠ**; mục 4 ghi đủ: mã kênh RP gỡ (PR #89,
  `9c69c36`), secret Worker `RP_PRIVATE_JWK` xoá (`wrangler secret list` chỉ còn `IP_HASH_SALT`, `SESSION_SECRET`), tệp khoá
  riêng + công khai huỷ bằng `shred -u`, không còn bản sao.
- tsumind `logs/handover/20261204_XD-0005_sound-db-go-khoa-rp.md` ĐÃ XONG: `OAuthClient.rpPublicJwk` client `sounddb` = NULL (05/12).
- sound-db PR #91 (`c07475a`) ghi nhận XD-0005 xong.

## 4. Bài học rút ra

- Phiếu XK con đóng khi còn phụ thuộc phiếu bên nhận ⇒ bảng phiếu cha cần lần báo thứ hai khi bên nhận xong; phiên con nên gửi phiếu
  ngay lúc nhận kết quả XD thay vì chỉ ghi STATE của mình.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: đối chiếu phiếu XD-0005 (tsudev, ĐÓNG, cột NULL) rồi sửa dòng `sounddb/rp-private.jwk` trong bảng XK3 thành ĐÓNG hẳn.
- **Ngày**: 07/12/2026
