# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - TsuClass đổi hướng thành nền tảng mở, cần ADR thay phạm vi ADR-0071

- **Mã phiếu**: XD-0126
- **Từ**: tsumind-dev/class-tsudev (phiên lớp học) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 23:30 02/01/2027
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - chặn mục 26.7 trở đi của class-tsudev (tài khoản mở)
- **AKB**: không

## 1. Bối cảnh

Chủ dự án chốt 02/01/2027 trong phiên lớp học: TsuClass không còn là công cụ nội bộ của một trường mà là nền tảng giáo dục mở. Chi tiết ở `docs/DECISIONS.md` QĐ-33 và `docs/PLAN.md` Giai đoạn 26 của class-tsudev (nhánh `task/26.1`, sắp gộp). Các điểm chạm tới bộ quy ước:

- Mọi người (giáo viên, phụ huynh, học sinh kể cả tiểu học) đăng nhập được bằng tài khoản Google; phụ huynh hoặc người giám hộ được đăng nhập thay học sinh. Học sinh vẫn vào phòng bằng PIN song song.
- Người dùng Google tự tạo một lớp chủ nhiệm, xin tham gia lớp và chờ duyệt; gửi đơn đăng ký trường để Quản trị hệ thống duyệt và cấp quyền Quản trị trường.
- Sau này: người dùng đóng góp bài viết có kiểm duyệt và điểm thưởng; ô tài trợ ngành giáo dục; gói dịch vụ (năm 2027 miễn phí tất cả).
- Trường Kiên Lương chỉ có cấp THCS: "Trường Trung học cơ sở Kiên Lương".

Mâu thuẫn với chuẩn hiện hành: ADR-0071 chỉ cho giáo viên có tài khoản và ghi học sinh chỉ có họ tên, ngày sinh, điểm; ADR-0008 cấm tài khoản, dữ liệu rời thiết bị; BG-0050 ghi "không cần xác nhận phụ huynh" dựa trên lý do nội bộ, lý do này không còn đúng khi mở cho mọi người.

## 2. Việc / đề xuất cụ thể

- [ ] Ra ADR mới (hoặc sửa ADR-0071) mở phạm vi tài khoản cho phụ huynh và học sinh, lớp tự tạo, yêu cầu tham gia; nêu dữ liệu tối thiểu được giữ cho từng vai trò.
- [ ] Chốt yêu cầu về dữ liệu trẻ em và đồng ý của cha mẹ sau khi đối chiếu văn bản pháp luật gốc (phiên lớp học chưa đối chiếu).
- [ ] Ngoại lệ ADR-0008 cho nội dung người dùng đóng góp và ô tài trợ tự quản (không mạng quảng cáo, không mã theo dõi bên thứ ba).
- [ ] Xác nhận tên sản phẩm "TsuClass" và tên miền `class.tsumind.com` cho redirect Google (giữ như BG-0050), scope vẫn `openid email` hay thêm `profile` để lấy tên hiển thị.
- [ ] Sửa các chỗ trong bộ quy ước còn ghi trường hai cấp.

## 3. Bằng chứng

- class-tsudev `docs/DECISIONS.md` QĐ-33; `docs/PLAN.md` Giai đoạn 26.
- PR #113 (đổi tên trường), PR #114 (trần thư, cứu tài khoản quản trị viên trường) đã gộp.

## 4. Bài học rút ra

- Lý do "nội bộ" dùng để miễn một yêu cầu (đồng ý của phụ huynh) phải được ghi kèm điều kiện; khi phạm vi sản phẩm đổi thì rà lại mọi miễn trừ dựa trên lý do đó.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| ADR mới thay phạm vi ADR-0071, mở theo từng bước (giáo viên, phụ huynh trước; học sinh sau khi xong đối chiếu pháp luật) | Không chặn việc đang làm; rủi ro dữ liệu trẻ em được xét riêng | Hai lần mở | class-tsudev |
| Mở mọi vai trò một lần | Nhanh | Dữ liệu trẻ em lên trước khi có căn cứ | |
| Giữ ADR-0071, không mở | Không đổi gì | Trái quyết định của chủ dự án | |

## 6. Tiêu chí xong

- Có ADR vào `main` của bộ quy ước; class-tsudev được báo số ADR và phạm vi dữ liệu cho từng vai trò.
