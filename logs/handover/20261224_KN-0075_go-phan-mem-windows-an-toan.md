# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Rà quét và gỡ phần mềm Windows an toàn

- **Mã phiếu**: KN-0075
- **Từ**: phiên máy phát triển chính (thư mục home, ngoài repo) - **Đến**: `tsumind-standards` (phiên điều phối)
- **Thời điểm**: 20:20 24/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: thấp
- **AKB**: LES-20261224-2017-6172 (`_global`)

## 1. Bối cảnh

Chủ dự án yêu cầu làm sạch máy và chia lại cách làm cho agent các dự án. Các bước và bẫy nằm trong bài học AKB, phiếu này không chép lại.

## 2. Việc / đề xuất cụ thể

- [ ] Xét thêm vào `DISK_AND_WSL_SAFETY.md` một mục ngắn: quy trình kiểm kê chỉ đọc → chủ dự án duyệt danh sách → gỡ theo tên → truy vấn lại.
- [ ] Xét thêm vào `MACHINE_REBUILD.md` bước rà app chạy trực tiếp và quy tắc tường lửa mồ côi sau khi cài lại máy.
- [ ] Báo các repo có script PowerShell gọi từ WSL về bẫy UTF-8 có BOM và shortcut trong thư mục có dấu.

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

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
