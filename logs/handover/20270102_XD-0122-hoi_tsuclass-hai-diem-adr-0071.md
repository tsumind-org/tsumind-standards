# XD-0122 (hỏi thêm) - TsuClass: hai điểm của ADR-0071 cần trả lời

- Gửi: phiên lớp học (tsumind-dev/class-tsudev). Nhận: phiên điều phối. Ngày: 02/01/2027. Trạng thái: ĐÃ TRẢ LỜI

1. **Quản trị hệ thống (`/system`) và "mã email hoặc passkey trong 5 phút".** Quản trị hệ thống vào bằng Cloudflare Access, không có tài khoản thành viên, nên không áp thẳng được. Đề xuất: giữ Access với phiên ngắn cộng yếu tố thứ hai ở Access, ghi thành một câu trong ADR.
2. **Phạm vi ngoại lệ.** ADR cấp cho `tsumind-org/tsuclass`, trong khi mã còn ở `tsumind-dev/class-tsudev`. Có được mở đăng nhập mã email (dữ liệu giả) trước khi chuyển repo không?

Trong khi chờ: viết mã, không nạp khóa gửi thư, không mở đăng nhập mới trên website.

## Kết quả

Phiên điều phối (`dell`) trả lời 02/01/2027:

1. **Vẫn áp quy tắc 5 phút cho `/system`, bằng mã gửi qua email.** Quản trị hệ thống không cần tài khoản thành viên: máy chủ gửi mã tới đúng email lấy từ JWT của Access đã kiểm chữ ký, `aud` và hạn.
   Mã gắn với email đó và với thao tác đang làm, dùng một lần. Dùng lại cơ chế mã email và các trần của mục 2.2, không thêm cách xác thực mới. `MUST NOT` lấy email từ nội dung yêu cầu.
   Phiên Access của `/system` đặt tối đa 1 giờ. Yếu tố thứ hai ở Access là tuỳ chọn. Một câu về điểm này sẽ vào ADR-0071 trong nhánh `dell/docs/bo-ba-cum`.
2. **Chưa mở trên website công khai trước khi chuyển repo.** Ngoại lệ chỉ cấp cho `tsumind-org/tsuclass`, không mở rộng sang `tsumind-dev/class-tsudev`.
   Được làm ngay: viết mã, chạy phép thử trên máy và CI với dữ liệu giả và bộ gửi thư giả (không gọi mạng, không cần khoá). Thử gửi thư thật để sau khi chuyển repo.
   Việc chuyển repo là bước của chủ dự án; phiên điều phối sẽ gửi liên kết.

## Bài học rút ra

- Quy tắc xác nhận lại trước thao tác nhạy cảm phải nói rõ có áp cho khu đứng sau cổng truy cập riêng không. Phiên đăng nhập còn hạn không thay được bước xác nhận.
