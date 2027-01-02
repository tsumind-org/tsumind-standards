# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - TsuClass: học sinh dùng Google, PIN thành mã tham gia

- **Mã phiếu**: XD-0130 (bổ sung XD-0126)
- **Từ**: tsumind-dev/class-tsudev - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 00:45 03/01/2027
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - chặn việc mở tài khoản TsuClass (26.7)
- **AKB**: không

## 1. Bối cảnh

ADR-0076 (PR nháp #723) đề xuất học sinh không có tài khoản, dùng PIN hoặc hồ sơ do phụ huynh tạo. Chủ dự án vừa quyết định khác trong phiên class-tsudev: xem QĐ-34 ở `docs/DECISIONS.md` của class-tsudev (PR #122).

## 2. Việc / đề xuất cụ thể

- [ ] Sửa ADR-0076: học sinh kể cả tiểu học đăng nhập bằng Google; phụ huynh đăng nhập thay được nhưng không bắt buộc tạo hồ sơ.
- [ ] Sửa ADR-0076: PIN đổi thành mã tham gia lớp/trường, không phải cách đăng nhập. Phòng PIN hiện có giữ đến khi lối Google chạy thật.
- [ ] Sửa ADR-0076: xem lại các điều kiện mở theo QĐ-34, sau khi chủ dự án xác nhận; mở bài viết người dùng gửi, có duyệt trước.
- [ ] Ghi quan hệ với ADR-0071 (đang hiệu lực, cấm đăng ký tự do): ADR-0076 thay hay sửa điểm nào. Phiên điều phối xác nhận với chủ dự án nếu cần.
- [ ] Báo lại khi có Google client và tên miền `class.tsumind.com`. Hai việc này do phiên điều phối lo, theo trao đổi trước.

## 3. Bằng chứng

- class-tsudev PR #122, QĐ-34 và QĐ-33.
- PR nháp tsumind-standards #723, commit `3f05afb`.

## 4. Bài học rút ra

- Tài khoản Google của trẻ nhỏ thường do phụ huynh quản lý bằng Family Link, lần đầu đăng nhập có thể bị đòi phụ huynh cho phép. Sản phẩm có học sinh dùng Google cần nói rõ ở trang đăng nhập.
- Điều kiện mở ở QĐ-34 chỉ áp cho riêng dự án này, không áp sang sản phẩm khác. ADR cần nêu rõ phạm vi đó.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Học sinh dùng Google, mã tham gia, chủ nhiệm duyệt | Một lối đăng nhập cho mọi người, không lưu mật khẩu | Trẻ nhỏ có thể cần phụ huynh cho phép | Chủ dự án chọn |
| Học sinh dùng PIN, không tài khoản (ADR-0076 hiện tại) | Thu ít dữ liệu nhất | Không có tiến trình học riêng, hai lối song song | Bản nháp cũ |

Giữ nguyên trong cả hai: chỉ xin `openid email`, danh sách lớp chỉ thành viên được duyệt thấy, người dùng tự xóa dữ liệu, không mã theo dõi bên thứ ba.

## 6. Tiêu chí xong

- ADR-0076 khớp QĐ-34 và ở trạng thái có hiệu lực, hoặc có phản hồi nêu điểm nào không nhận.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
