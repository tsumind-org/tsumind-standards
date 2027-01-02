# Chuẩn giao diện app TsuMIND - mẫu dùng ngay

Quy định: [`DESIGN_SYSTEM.md`](../../docs/DESIGN_SYSTEM.md) mục 5.1, [ADR-0074](../../docs/adr/0074-giao-dien-phang-cho-phan-mem.md): phẳng
hoàn toàn, không bóng, không kính mờ, không gradient. Tên lớp `tsu-glass` giữ từ bản cũ để repo con không phải sửa mã; nay nó là nền đặc có viền.

## App dùng web (Tauri, Electron)

Nạp theo thứ tự `tokens.css`, `products.css`, `app-ui.css`, rồi đặt:

```html
<html data-theme="light" data-product="tmylink">
  <body data-platform="desktop">
    <header class="tsu-glass">...</header>
    <button class="tsu-button tsu-button--primary">Thêm văn bản</button>
    <button class="tsu-button">Nhập Excel</button>
  </body>
</html>
```

`data-platform` là `desktop` hoặc `mobile`; thiếu nó thì nút trên di động không đủ cao 48px.

## Màu chủ đạo

Chọn màu nào cũng được, trùng sản phẩm khác cũng được (ADR-0033). Muốn dùng ngay màu đã kiểm sẵn (vd. `xanh-tuoi` - xanh dương tươi): lấy `hue`/`chroma` trong `tokens/color-presets.json`, khai `seed.preset` ở `tokens/products/<id>.json` rồi chạy
`node scripts/gen-product-palette.mjs <id>` (`DESIGN_SYSTEM.md` mục 1.2.0).

## Test tương phản điều hướng (bắt buộc, DESIGN_SYSTEM.md mục 1.1)

- CI chạy `python3 -I .standards/scripts/check-giao-dien-app.py <mã giao diện> <tệp chuỗi>` (thanh điều hướng thiếu màu biểu tượng,
  bộ chọn không theo thứ tự Sáng / Tối / Hệ thống).
- Flutter: chép [`flutter/tuong_phan_dieu_huong_test.dart`](flutter/tuong_phan_dieu_huong_test.dart) vào `test/`, sửa `taoTheme()`.
- Web, Tauri, Electron: chép [`web/tuong-phan-dieu-huong.spec.ts`](web/tuong-phan-dieu-huong.spec.ts) vào `tests/`, sửa `TRANG`.

## Flutter, C#, Qt

Đọc `design-tokens.json` (khối `color`, `app`) rồi gộp đè `products/<id>.json`:

| Phần | Giá trị |
| --- | --- |
| Nút chính | Nền `primary`, di chuột `primary-hover`, nhấn `primary-active`, chữ `on-primary`, không bóng |
| Nút phụ | Nền `bg-surface`, viền 1px `border-control`, di chuột `bg-hover`, nhấn `bg-subtle` |
| Bo góc | `app.radius` - KHÔNG dùng `shape` của sản phẩm (`shape` chỉ cho website) |
| Thẻ | Nền `bg-surface`, viền 1px `border`, không bóng (Flutter: `elevation: 0`) |
| Menu, hộp thoại | Nền đặc `bg-surface`, viền 1px `border-control`, không bóng, không làm mờ |

Flutter: widget dùng chung đặt ở gói `tsumind_ui`, app không tự vẽ lại.
