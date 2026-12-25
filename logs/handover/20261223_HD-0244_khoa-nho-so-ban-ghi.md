# PHIẾU HD-0244 - Khoá ghi nhớ số bản ghi đổi thành `tsumind.pagesize.<mã-bảng>`

- **Mã phiếu**: HD-0244
- **Từ**: tsumind-standards (phiên điều phối) - **Đến**: `sound-db`, `tsucwico`, `tsudisk`, `tsumind`, `tsuscan` (phiếu con cùng mã)
- **Thời điểm**: 23/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: thấp - làm ở lần phát hành kế tiếp
- **AKB**: không

## 1. Bối cảnh

`DATA_TABLE.md` v3.1.0 (bộ quy ước `v13.123.0`, phiếu XD-0010 của tsuscan) đổi khoá `tsudev.pagesize.<mã-bảng>` thành `tsumind.pagesize.<mã-bảng>`.

## 2. Việc cụ thể

- [x] Đọc khoá mới; không có thì đọc khoá cũ một lần, ghi sang khoá mới rồi xoá khoá cũ. Giá trị vẫn phải nằm trong bộ mốc chuẩn.
- [x] Bỏ dòng miễn trừ tên cũ (`TMNC-EXCEPTION`, `allowlist-legacy.txt`) của khoá này; dòng đọc khoá cũ để chuyển thì giữ miễn trừ.
- [x] Test: có khoá cũ, có khoá mới, có cả hai.

## 3. Bằng chứng (đo `origin/HEAD` 23/12/2026)

- `sound-db`: `apps/app/lib/features/history/history_page.dart`
- `tsucwico`: `ui/src/gate.ts`
- `tsudisk`: `src/TsuDisk.Core/Presentation/UiPreferences.cs`
- `tsumind`: `packages/ui/src/lib/usePageSize.ts`
- `tsuscan`: `apps/app/lib/src/services/settings_store.dart`

## 6. Tiêu chí xong

- Lựa chọn cũ của người dùng còn nguyên sau khi nâng bản; CI xanh.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: năm phiếu con đã đóng (`sound-db`, `tsucwico`, `tsudisk`, `tsumind`, `tsuscan`). `tsucwico` đọc khoá cũ khi khoá mới trống và không xoá khoá cũ; lựa chọn vẫn được giữ.
- **Ngày**: 25/12/2026
- **Ghi chú cho phiên gửi**:
