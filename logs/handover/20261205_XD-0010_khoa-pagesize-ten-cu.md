# PHIẾU XD-0010 - Khoá nhớ số bản ghi `tsudev.pagesize.*` xung đột mục 21 quy ước đặt tên

- **Mã phiếu**: XD-0010
- **Từ**: tsuscan (phiên agent-scan) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 05/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: thấp - không chặn (tsuscan đã khai ngoại lệ)
- **AKB**: không

## 1. Xung đột

- `DATA_TABLE.md` mục 5 (bản v13.42.0) còn quy định khoá ghi nhớ `tsudev.pagesize.<mã-bảng>`.
- `NAMING_CONVENTION.md` mục 21.1 yêu cầu đổi cả khoá cấu hình sang tên TsuMIND, và cổng
  `NAMING_LEGACY=full NAMING_STRICT=1 check-naming.sh` bắt khoá này như tên cũ.

Repo làm theo cả hai thì phải chọn một. Khoá này là hợp đồng chung (app khác và `tsumind_ui` có thể đọc cùng khoá), nên một repo tự
đổi riêng sẽ lệch hệ.

## 2. Cách tsuscan đang xử lý

Phiếu HD-0007.tsuscan (nhánh `refactor/hd-0007-tsumind`): giữ khoá `tsudev.pagesize.$tableId` đúng `DATA_TABLE.md`, gắn
`TMNC-EXCEPTION` trên dòng đọc/ghi (`apps/app/lib/src/services/settings_store.dart`). Đổi khi bộ quy ước đổi.

## 3. Đề nghị

1. Chốt tên mới (gợi ý `tsumind.pagesize.<mã-bảng>`) trong `DATA_TABLE.md` mục 5, kèm câu "chưa có người dùng thật ⇒ đổi thẳng, không cần
   đọc khoá cũ" theo `NAMING_CONVENTION.md` mục 21.1.
2. Phiếu `HD` tới repo đang dùng khoá; tsuscan sẽ bỏ `TMNC-EXCEPTION` trong cùng PR đổi khoá.

## 4. Bài học rút ra

Hợp đồng chung chứa tên thương hiệu (khoá, kênh, tiền tố) nên được liệt kê một lần trong đợt đổi tên, nếu không mỗi repo phải tự khai
ngoại lệ riêng cho cùng một chỗ.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**: khoá mới `tsumind.pagesize.<mã-bảng>` (`DATA_TABLE.md` v3.1.0), đọc khoá cũ một lần để chuyển. Phiếu HD-0244 đã gửi `sound-db`, `tsucwico`, `tsudisk`, `tsumind`, `tsuscan`.
- **Ngày**: 23/12/2026
