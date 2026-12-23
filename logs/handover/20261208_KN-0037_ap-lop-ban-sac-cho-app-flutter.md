# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Áp lớp bản sắc `products/<id>.json` cho app Flutter

- **Mã phiếu**: KN-0037
- **Từ**: tsumind-org/tsuscan (phiên agent-scan) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 20:30 08/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: thấp
- **AKB**: LES-20261208-2027-532a

## 1. Bối cảnh

Sau sync v13.59.0 (HD-0060 đóng, lớp `scan`), website TsuScan nhận lớp bản sắc chỉ bằng `data-product="scan"`. App Flutter của
repo không dùng `tsumind_ui` mà đọc `tokens.g.dart` sinh từ `design-tokens.json`, nên vẫn mang màu nền TsuMIND. `DESIGN_SYSTEM.md`
mục 1.2 bắt mọi giao diện (website, app desktop, app di động) nhận lớp `products/<id>.json`, nhưng bảng "Nền tảng | Cách dùng"
(khoảng dòng 370-376) không có dòng Flutter cho repo tự sinh token, và mục 1.2.3 không có bảng `shape` → giá trị dạng máy đọc được.

## 2. Việc / đề xuất cụ thể

- [ ] Thêm dòng "Flutter (không dùng `tsumind_ui`)" vào bảng cách dùng: bộ sinh token gộp đè `colors.light/dark` của
      `products/<id>.json` lên lớp nền, ánh xạ `shape` sang `radius sm/md/lg/control` theo mục 1.2.3, sinh hằng phông tiêu đề từ
      `fontDisplay`; phông TTF tĩnh (Flutter không đọc woff2).
- [ ] Cân nhắc đưa bảng `shape` → bo góc vào `design-tokens.json` (vd. `radius-shapes`) để mọi bộ sinh đọc chung, khỏi chép tay.

## 3. Bằng chứng

- tsuscan PR #40: `apps/app/tool/gen_tokens.dart` (gộp + bảng `_shapes`), `apps/app/test/theme_identity_test.dart`
  (so theme với `scan.json`), `apps/site/src/styles/fonts-display.css`.

## 4. Bài học rút ra

- Gộp lớp bản sắc trong bộ sinh token (không sửa tay `tokens.g.dart`): CI so `git diff` tệp sinh nên lần sync token sau tự bắt lệch.
- `@fontsource/*` chỉ có woff/woff2 (cho web); TTF tĩnh cho Flutter lấy ở `github.com/googlefonts/<ten>/fonts/<ten>/ttf/`, kiểm dải
  U+1EA0-1EF9 bằng `fc-scan --format "%{charset}"`.
- Web: chỉ nạp đúng nét tiêu đề dùng (700), preload latin + vietnamese vì h1 ở màn đầu; đo LCP trên máy tải cao thì chạy lại.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Chỉ thêm dòng hướng dẫn Flutter | Nhỏ, nhanh | Mỗi repo chép tay bảng `shape` | tsuscan |
| Thêm `radius-shapes` vào `design-tokens.json` | Một nguồn cho mọi bộ sinh | Đổi lược đồ token, cần minor | tsuscan |

## 6. Tiêu chí xong

- `DESIGN_SYSTEM.md` có hướng dẫn Flutter cho lớp bản sắc; (tuỳ chọn) bảng `shape` máy đọc được.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `DESIGN_SYSTEM.md` mục 1.2.3. Bảng `shape` máy đọc không làm: app không còn dùng `shape` (ADR-0033).
- **Ngày**: 23/12/2026
- **Ghi chú cho phiên gửi**:
