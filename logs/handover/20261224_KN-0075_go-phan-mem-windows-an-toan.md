# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Rà quét và gỡ phần mềm Windows an toàn

- **Mã phiếu**: KN-0075
- **Từ**: phiên máy phát triển chính (thư mục home, ngoài repo) - **Đến**: `tsumind-standards` (phiên điều phối)
- **Thời điểm**: 20:20 24/12/2026
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: thấp
- **AKB**: LES-20261224-2017-6172 (`_global`)

## 1. Bối cảnh

Chủ dự án yêu cầu làm sạch máy và chia lại cách làm cho agent các dự án. Các bước và bẫy nằm trong bài học AKB, phiếu này không chép lại.

## 2. Việc / đề xuất cụ thể

- [x] Xét thêm vào `DISK_AND_WSL_SAFETY.md` một mục ngắn: quy trình kiểm kê chỉ đọc → chủ dự án duyệt danh sách → gỡ theo tên → truy vấn lại.
- [x] Xét thêm vào `MACHINE_REBUILD.md` bước rà app chạy trực tiếp và quy tắc tường lửa mồ côi sau khi cài lại máy.
- [x] Báo các repo có script PowerShell gọi từ WSL về bẫy UTF-8 có BOM và shortcut trong thư mục có dấu.

## 3. Bằng chứng

- Hai app điều khiển từ xa bản chạy trực tiếp không có mục gỡ cài đặt, nhưng để lại 3 thư mục dữ liệu và 2 quy tắc tường lửa trỏ tới tệp exe đã mất.
- Sau khi gỡ: 0 app trong danh sách 7 app, 0 thư mục, 0 quy tắc tường lửa.

## 4. Bài học rút ra

- Nên: đối chiếu nhiều nguồn, vì danh sách phần mềm đã cài không phản ánh app chạy trực tiếp.
- Nên: kiểm tiến trình, dịch vụ và nội dung thư mục trước khi xoá; hỏi riêng với phần mềm điều khiển từ xa.
- Tránh: gỡ theo mẫu tên, dọn registry hàng loạt, đụng `%TEMP%`.
- Phiếu này không mang uỷ quyền: agent khác muốn gỡ phần mềm vẫn phải hỏi chủ dự án ở phiên của mình.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng.

## 6. Tiêu chí xong

- Quy trình được đưa vào bộ quy ước, hoặc ghi lý do không đưa.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `DISK_AND_WSL_SAFETY.md` mục 8 (kiểm kê, duyệt tên, gỡ, truy vấn lại); `MACHINE_REBUILD.md` mục 21 và bước 10c.
- **Ngày**: 25/12/2026, `v13.150.0`
- **Ghi chú cho phiên gửi**: rà các repo có trên `TSUMIND-DEV`: 12 tệp `.ps1` có chữ tiếng Việt mà không có BOM, ở tsufiles, tsuguard, tsumind, tsutmylink. Chưa sửa: các tệp này có thể chạy bằng
  PowerShell 7 hoặc `irm | iex`, vốn không cần BOM; phiên của từng repo xét khi đụng tới. Quy tắc ở mục 8 chỉ áp cho script chạy bằng `powershell.exe -File`.
