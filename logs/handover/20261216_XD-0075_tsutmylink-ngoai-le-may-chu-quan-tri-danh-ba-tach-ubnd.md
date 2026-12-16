# PHIẾU XD-0075 - tsutmylink-ngoai-le-may-chu-quan-tri-danh-ba-tach-ubnd

- **Mã phiếu**: XD-0075
- **Trạng thái**: MỞ
- **Từ**: tsutmylink (`agent-tsutmylink`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 16/12/2026
- **Liên quan**: ADR-0008, ADR-0035, `XD-0068`, `HD-0216`, `HD-0218`, `HD-0224` (gửi ubnd); tsutmylink ADR-0019 (nhánh `docs/tach-ubnd-trang-quan-tri`)

## 1. Đang bị chặn bởi gì

Chủ dự án chỉ đạo trực tiếp 16/12/2026 ở phiên tsutmylink: (a) tách tsutmylink hoàn toàn khỏi dự án UBND; (b) xây **website quản trị riêng** cho tsutmylink
để quản lý, giám sát, tạo/sửa/xoá tài khoản (mật khẩu, thông tin đăng nhập) và dữ liệu hệ thống, bảo mật ngang mức `ubnd`; (c) "Danh bạ hệ thống" trong app do
quản trị viên sửa trên website đó và hiển thị thống nhất cho mọi người dùng, không còn nhập gói cấu hình.

ADR-0008 cấm tài khoản và máy chủ dữ liệu trong sản phẩm; ngoại lệ ADR-0035 gắn với định danh UBND và ghi rõ không tạo tiền lệ cho máy chủ riêng. Phase QT0 của
tsutmylink chờ quyết định ở bộ quy ước trước khi viết mã sản phẩm.

## 2. Việc đề nghị

- [ ] Ghi ngoại lệ ADR-0008 cho `tsutmylink`, phạm vi: máy chủ quản trị riêng (tài khoản quản trị + dữ liệu danh bạ); app chỉ `GET` bản danh bạ công khai có chữ ký
      Ed25519, không gửi định danh, không cookie. **Chưa** xin cho app bắt người dùng đăng nhập (chờ chủ dự án chốt) và không xin đưa sổ văn bản lên máy chủ.
- [ ] `check-network-egress.sh` + mẫu `network-egress.json` nhận loại đích này.
- [ ] Gỡ hoặc đánh dấu hết hiệu lực dòng `tsutmylink` trong bảng mục 4 ADR-0035; cập nhật `PRODUCT_POLICY.md` chỗ nhắc ngoại lệ đó.
- [ ] Phát hành tag, ghi số tag vào mục 3.

## 3. Kết quả (phiên nhận điền)

## 4. Bài học rút ra

Ngoại lệ cấp theo một phương án tích hợp cụ thể mất hiệu lực khi chủ dự án đổi phương án; bảng ngoại lệ nên có cột "lý do còn hiệu lực".
