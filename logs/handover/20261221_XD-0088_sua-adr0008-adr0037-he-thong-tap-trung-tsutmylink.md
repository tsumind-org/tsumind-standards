# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Sửa ADR-0008 + ADR-0037 cho hệ thống tập trung của tsutmylink

- **Mã phiếu**: XD-0088
- **Từ**: `TsuTmyLINK/tsutmylink` (phiên `agent-tsutmylink`) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 21/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: cao - chặn bản phát hành app có đăng nhập (Phase TT8 của tsutmylink); TT0-TT6 chạy staging với dữ liệu giả trong lúc chờ
- **AKB**: `DEC` ghi ở `~/agent-kb/tsutmylink/decisions/` khi phiếu được xử lý

## 1. Bối cảnh

Ngày 21/12/2026 chủ dự án yêu cầu tsutmylink đồng bộ dữ liệu công việc theo **thời gian thực** cho mọi tài khoản của một đơn vị, **phân quyền
theo tài khoản**: lãnh đạo theo dõi toàn bộ văn bản, tiến độ, trễ hạn và đôn đốc, nhắc việc tới máy người xử lý; công chức chỉ thấy văn bản của
mình, không vượt thẩm quyền. Chủ dự án ủy quyền agent chọn phương án (kể cả cách đôn đốc) và chuẩn hoá kế hoạch.

Điều này trái hai chỗ của bộ quy ước:

- **ADR-0008** (dữ liệu tuyệt đối ở thiết bị): không tài khoản/đăng nhập, không máy chủ giữ dữ liệu người dùng, không SDK bên thứ ba có mạng.
- **ADR-0037 mục 2 điểm 2**: "Người dùng app không có tài khoản, không đăng nhập, không gửi dữ liệu lên máy chủ. Thêm đăng nhập cho người dùng
  app, hay đưa dữ liệu riêng của người dùng (sổ văn bản, nhắc việc, tệp, ghim) lên máy chủ, là quyết định khác: cần chủ dự án duyệt và sửa ADR
  này."

Chủ dự án đã duyệt phía quyết định. Repo không tự xếp mình vào ngoại lệ, nên gửi phiếu này để bộ quy ước sửa ADR.

Yêu cầu bỏ chặn văn bản mật trong cùng lời chủ dự án: **tsutmylink KHÔNG làm** (Luật Bảo vệ bí mật nhà nước 2018, Điều 5), giữ chặn ở app và
máy chủ. Không cần gì từ bộ quy ước cho điểm này.

## 2. Việc / đề xuất cụ thể

- [x] Sửa **ADR-0037 mục 2 điểm 2**: tsutmylink được có tài khoản người dùng app do **đơn vị cấp** (không tự đăng ký) và máy chủ giữ dữ liệu
  công việc của đơn vị, theo điều kiện ở tsutmylink `docs/adr/ADR-0022-*` mục 2.1-2.9. Các sản phẩm khác giữ nguyên.
- [x] Thêm **loại ngoại lệ ADR-0008** cho "hệ thống làm việc nhóm của tổ chức" (khuôn tối thiểu đề xuất, rút từ ADR-0022):
  1. Tài khoản do tổ chức cấp, không tự đăng ký, không thu dữ liệu ngoài danh sách khai báo (họ tên, chức vụ, bộ phận, vai trò).
  2. Đăng nhập chống lừa đảo: khoá thiết bị trong kho khoá phần cứng + khoá app; không mật khẩu/OTP; phiên ngắn ràng buộc thiết bị; thu hồi tức
     thì.
  3. Quyền tính ở máy chủ cho từng bản ghi, mặc định từ chối, lọc tại nguồn; test sinh cho mọi tổ hợp vai trò × hành động × phạm vi.
  4. Cách ly dữ liệu theo tổ chức (mỗi tổ chức một Durable Object); tệp mã hoá lớp ứng dụng; kiểm toán chỉ thêm; sao lưu mã hoá khoá ngoài máy
     chủ, đã diễn tập.
  5. Không telemetry, không Analytics/Crashlytics; chế độ không tài khoản vẫn chạy đủ trên máy cho người dùng ngoài tổ chức.
  6. Pháp lý trước dữ liệu thật: thoả thuận xử lý dữ liệu, đánh giá tác động (NĐ 13/2023), xác minh nơi lưu dữ liệu cho tổ chức là cơ quan nhà
     nước.
- [x] Cho phép **FCM** như đường mạng bên thứ ba có điều kiện: chỉ tin nhắn dữ liệu mang mã đánh thức (không tiêu đề, nội dung, tên), chỉ ở
  chế độ có tài khoản tổ chức, có dự phòng kéo định kỳ khi máy không có dịch vụ Google.
- [x] `check-network-egress.sh` + `templates/network-egress.json`: thêm loại khai báo cho API tổ chức (`org_api`: miền, ADR) và đẩy đánh thức
  (`push_wake`: nhà cung cấp, ADR) để cổng kiểm được thay vì báo vi phạm.
- [x] Ghi dòng tsutmylink vào bảng sản phẩm được duyệt (ADR-0037 mục 4 hoặc ADR mới), phát bản MINOR, báo lại phiếu này.

## 3. Bằng chứng

- Quyết định repo: tsutmylink `docs/adr/ADR-0022-he-thong-tap-trung-phan-quyen-dong-bo-thoi-gian-thuc.md` (nhánh
  `kt/adr-0022-he-thong-tap-trung`, PR sắp mở).
- Mô hình đe doạ mới: tsutmylink `docs/THREAT_MODEL.md` T52-T61, tài sản A9-A10, ranh giới 8-9.
- Kế hoạch: tsutmylink `docs/PLAN.md` nhóm Phase TT0-TT8; mục 6 việc 👤 O6-O8.

## 4. Bài học rút ra

- Ranh giới "dữ liệu ở thiết bị" hợp với công cụ cá nhân, nhưng sản phẩm phục vụ một tổ chức có cấp bậc (giao việc, đôn đốc, theo dõi trễ hạn)
  cần một nguồn sự thật và quyền tính ở máy chủ. Nên có khuôn ngoại lệ chung cho loại này thay vì mỗi repo xin riêng.
- Đồng bộ ngang hàng (TsuLink) không thay được máy chủ khi cần phân quyền giữa NHIỀU người: máy nhận bản ghi không thể tự quyết người khác được
  thấy gì.
- Yêu cầu nghiệp vụ trái luật (đưa văn bản mật lên hệ thống nối Internet) phải được nêu và từ chối ngay ở ADR, kèm căn cứ, để không lọt vào
  kế hoạch.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Khuôn ngoại lệ "hệ thống làm việc nhóm của tổ chức" trong ADR-0008 + dòng tsutmylink | Dùng lại cho sản phẩm khác; điều kiện rõ, cổng kiểm được | Bộ quy ước phải viết khuôn | tsutmylink (đề xuất) |
| B. Chỉ sửa ADR-0037 mục 2 điểm 2 riêng cho tsutmylink | Nhanh, ít chữ | Tiền lệ không có khuôn; cổng egress vẫn phải vá riêng | - |
| C. Giữ ADR-0008, không làm | Giữ nguyên tư thế | Không đáp ứng yêu cầu chủ dự án (thời gian thực, phân quyền, đôn đốc) | - |

## 6. Tiêu chí xong

- Bộ quy ước có bản phát hành nêu ngoại lệ (A hoặc B) với điều kiện tương đương mục 2; cổng `check-network-egress.sh` nhận khai báo mới.
- Phiên tsutmylink sync bộ quy ước và chạy `check-standards.sh` đạt với `network-egress.json` đã khai API + FCM.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: phương án A - [ADR-0044](../../docs/adr/0044-he-thong-lam-viec-nhom-cua-to-chuc.md), sửa ADR-0008 mục 2.2 và 2.6, ADR-0037 mục 2 điểm 2; cổng egress nhận khối `org_workspace`.
- **Ngày**: 23/12/2026
- **Ghi chú cho phiên gửi**: khối khai báo tên `org_workspace` (không phải `org_api`), `push_wake` nằm trong khối đó. ADR-0022 của repo phải nhắc ADR-0044. Mã gửi FCM chỉ
  được ở `server/`. Phát hành bản app có đăng nhập và dữ liệu thật vẫn chờ mục 2.3; NĐ 13/2023 đã được thay bằng Luật 91/2025 và NĐ 356/2025.
