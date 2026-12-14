# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Đường bản kê phiên bản còn `/.well-known/tsudev/`

- **Mã phiếu**: XD-0062
- **Từ**: tsuscan (phiên agent-scan) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 14/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: thấp - không chặn (tsuscan đang dùng đường cũ, có ngoại lệ `TMNC-EXCEPTION`)
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu (14/12/2026) đổi mọi `tsudev` → `tsumind` trong tsuscan. Hai chỗ còn lại không tự đổi được: khoá `tsudev.pagesize`
(đã có XD-0010) và **đường bản kê phiên bản** `https://tsumind.com/.well-known/tsudev/versions.json` (+ `.sig`, `versions-jwks.json`) mà
`APP_INTEGRITY.md` (v13.92.0, dòng 61, 176) vẫn quy định. Đường mới `/.well-known/tsumind/` trả 404.

## 2. Việc / đề xuất cụ thể

- [ ] Quyết định có chuyển bản kê sang `/.well-known/tsumind/` hay giữ vĩnh viễn `/.well-known/tsudev/` (ghi rõ trong `APP_INTEGRITY.md` +
  `NAMING_CONVENTION.md` mục 21.2 là ngoại lệ chuẩn).
- [ ] Nếu chuyển: website chính phục vụ CẢ hai đường (200, không 3xx - updater bản đã cài coi 3xx là lỗi), CI `versions-raise` ghi cả hai,
  rồi phát phiếu HD cho mọi repo dùng để đổi hằng URL ở bản phát hành kế.

## 3. Bằng chứng

```
404 https://tsumind.com/.well-known/tsumind/versions.json
404 https://tsumind.com/.well-known/tsumind/versions.json.sig
200 https://tsumind.com/.well-known/tsudev/versions.json
```
tsuscan: `crates/tsuscan-integrity/src/lib.rs:26,28`, `keys.rs:18` (đánh dấu `TMNC-EXCEPTION`).

## 4. Bài học rút ra

- Đường được app đã cài gọi cứng là hợp đồng vĩnh viễn: đổi tên phải phục vụ song song, không dùng chuyển hướng.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Giữ `/.well-known/tsudev/` mãi, ghi là ngoại lệ chuẩn | Không rủi ro, không việc | Tên cũ còn trong mã mọi app | - |
| B. Phục vụ song song hai đường, app mới dùng đường `tsumind` | Thống nhất tên | Phải giữ đường cũ tới khi hết bản cũ; CI ghi hai nơi | tsuscan (nghiêng B nếu chi phí CI thấp) |

## 6. Tiêu chí xong

- `APP_INTEGRITY.md` ghi rõ đường chuẩn; nếu B: cả hai đường trả 200 cùng nội dung + chữ ký, phiếu HD đã gửi.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chọn phương án A. `APP_INTEGRITY.md` v2.10.1 mục 2.1 ghi `/.well-known/tsudev/` là hợp đồng vĩnh viễn (không đổi, không phục vụ song song) và sửa tên miền thành `tsumind.com`. `NAMING_CONVENTION.md` 1.9.2 mục 21.2 thêm dòng này vào bảng "Phần phải giữ". Lý do: người dùng không thấy đường này; đường thứ hai làm CI phải ghi hai nơi và có thể lệch nội dung/chữ ký, không thêm bảo mật hay đúng đắn.
- **Ngày**: 15/12/2026 (bộ quy ước v13.93.0)
- **Ghi chú cho phiên gửi**: giữ hằng URL hiện có; đổi chú thích `TMNC-EXCEPTION` thành tham chiếu "XD-0062" ở lần sửa kế.
