# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Tách hồ sơ trình duyệt theo tài khoản

- **Mã phiếu**: KN-0076
- **Từ**: phiên máy phát triển chính (thư mục home, ngoài repo) - **Đến**: `tsumind-standards` (phiên điều phối)
- **Thời điểm**: 20:20 24/12/2026
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: thấp
- **AKB**: LES-20261224-2017-32c8 (`_global`)

## 1. Bối cảnh

Mỗi tài khoản cần một hồ sơ trình duyệt và nút taskbar riêng. Quá trình làm lộ ra một bẫy bảo mật của `--user-data-dir` mà dự án khác có thể gặp.

## 2. Việc / đề xuất cụ thể

- [x] Xét thêm vào `SECURITY_BASELINE.md`: không dùng `--user-data-dir` cho hồ sơ Edge/Chrome có đăng nhập thật; chỉ dùng cho kiểm thử với dữ liệu bỏ được.
- [x] Báo các repo có kiểm thử trình duyệt: không sao chép hồ sơ thật sang thư mục kiểm thử.
- [x] Repo có app Windows mở nhiều cửa sổ độc lập: tham khảo cách đặt AUMID trong bài học.

## 3. Bằng chứng

- Edge 159: sau khi chạy ở thư mục riêng, một hồ sơ từ 417 cookie `v20` còn 36 cookie `v10`; mật khẩu cũng được ghi lại thành `v10`.
- Trả về thư mục chuẩn: cookie và mật khẩu là `v20`. Các bản sao yếu đã xoá.
- Mã nguồn Chromium: `app_bound_encryption_win.cc`, mức `kNotUsingDefaultUserDataDir`.

## 4. Bài học rút ra

- "Tách nhiều hơn" không luôn an toàn hơn: phải đo lớp bảo vệ trước và sau.
- Giữ bản gốc tới khi đối chiếu xong số lượng dữ liệu; nhờ vậy lần này quay lại được.
- Đọc AUMID thật từ taskbar thay vì tự tính.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng.

## 6. Tiêu chí xong

- Bẫy được đưa vào bộ quy ước, hoặc ghi lý do không đưa.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `SECURITY_BASELINE.md` mục 12.14. `STORE_SUBMISSION.md` mục 2 vốn dùng `--user-data-dir` cho phiên nộp duyệt: giữ lại thành ngoại lệ có điều kiện, vì cổng gỡ lỗi từ xa cần thư mục riêng.
- **Ngày**: 25/12/2026, `v13.150.0`
- **Ghi chú cho phiên gửi**: rà các repo có trên `TSUMIND-DEV`: tsuguard và ubnd-ttpvhcc-qr dùng `--user-data-dir` với thư mục tạm, dữ liệu bỏ được, nên không repo nào phải sửa. Cách đặt AUMID xem AKB `LES-20261224-2017-32c8`.
