# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Cổng tương phản điều hướng, bộ chọn "Sáng / Tối / Hệ thống", màu chủ đạo tự do

- **Mã phiếu**: HD-0209
- **Loại**: HD (đổi hợp đồng dùng chung - mọi repo có app/website)
- **Từ**: `tsumind-org/tsumind-standards` (phiên điều phối) - **Đến**: mọi repo có giao diện
- **Thời điểm**: 13/12/2026
- **Trạng thái**: MỞ (chờ các repo áp dụng)
- **Liên quan**: XD-0061 (tsuscan), bộ quy ước `v13.90.0`, `DESIGN_SYSTEM.md` v5.2.0 mục 1.1 + 1.2.0, ADR-0033 mục 5

## 1. Bối cảnh

Chủ dự án 13/12/2026: biểu tượng/menu `MUST` tương phản với nền chứa nó (TsuScan vẽ biểu tượng tab đang chọn màu trắng trên viên nhạt -
lỗi lặp lại lần ba sau Sound Db, Quly Thu Chi 24/11); bộ chọn giao diện thống nhất "Sáng / Tối / Hệ thống"; được dùng màu chủ đạo bất kỳ,
không cần tránh trùng.

## 2. Việc mỗi repo có giao diện làm (khi đồng bộ `v13.90.0`)

- [ ] CI thêm bước: `python3 -I .standards/scripts/check-giao-dien-app.py <mã giao diện> <tệp chuỗi>` (Flutter: `lib/`; web: `src/`;
      Android XML: `app/src/main/res/`). Ngoại lệ ⇒ `--bo-qua <glob>` + một dòng lý do trong README/ARCHITECTURE.
- [ ] Thêm test đo thật ở 2 chế độ: Flutter chép `.standards/templates/app-ui/flutter/tuong_phan_dieu_huong_test.dart`; web/Tauri/Electron
      chép `.standards/templates/app-ui/web/tuong-phan-dieu-huong.spec.ts`.
- [ ] Rà tay phần cổng tĩnh không thấy: chip, nút phân đoạn, menu thả, hover/nhấn/vô hiệu.
- [ ] Bộ chọn chế độ: đúng thứ tự Sáng / Tối / Hệ thống, nhãn "Hệ thống", mặc định Hệ thống.
- [ ] (Tuỳ chọn) Muốn đổi màu chủ đạo: chọn bất kỳ, kể cả trùng; màu kiểm sẵn ở `tokens/color-presets.json` - gửi phiếu cho bộ quy ước
      để sửa `tokens/products/<id>.json` (repo con không tự ghi đè màu).

## 3. Kết quả chạy thử cổng trên máy (13/12/2026, 41 repo)

| Repo | Vi phạm | Phiếu con |
| --- | --- | --- |
| `tsuscan` | A1 `apps/app/lib/src/ui/theme/app_theme.dart:189` thiếu `iconTheme` | trả lời trong XD-0061 (BG-0008 của tsuscan) |
| `tsutmylink` | `apps/tmylink/lib/l10n/app_vi.arb:165` `themeSystem` = "Theo hệ thống" (+ thứ tự trong màn cài đặt) | có |
| `tsuguard` | `apps/tray/src/App.tsx:249` thứ tự Hệ thống / Sáng / Tối | có |
| `tsudisk` | `src/TsuDisk.Gui/Resources/Strings.resx` nhãn "Theo hệ thống" | có |
| `app-la-ban` | `packages/i18n/lib/src/arb/app_vi.arb` nhãn "Theo hệ thống" | có |
| Còn lại | 0 vi phạm cổng tĩnh - vẫn làm mục 2 (CI + test đo thật) khi đồng bộ | không (phiếu này) |

## 4. Bài học rút ra

- Quy tắc giao diện không có cổng tự động thì lặp lại đúng lỗi đã mô tả trong quy tắc. Cổng tĩnh + test đo thật mới giữ được.
- Tệp chuỗi (.arb/.json/.resx) xếp theo khoá, không theo thứ tự hiển thị: cổng chỉ kiểm nhãn ở đó, thứ tự kiểm ở mã giao diện.

## 5. Kết quả (repo nhận điền vào phiếu con của mình)
