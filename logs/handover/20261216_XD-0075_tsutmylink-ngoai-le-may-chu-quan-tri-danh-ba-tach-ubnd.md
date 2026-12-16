# PHIẾU XD-0075 - tsutmylink-ngoai-le-may-chu-quan-tri-danh-ba-tach-ubnd

- **Mã phiếu**: XD-0075
- **Trạng thái**: ĐÓNG (16/12/2026, `v13.101.0`)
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

- [x] Ghi ngoại lệ ADR-0008 cho `tsutmylink`, phạm vi: máy chủ quản trị riêng (tài khoản quản trị + dữ liệu danh bạ); app chỉ `GET` bản danh bạ công khai có chữ ký
      Ed25519, không gửi định danh, không cookie. **Chưa** xin cho app bắt người dùng đăng nhập (chờ chủ dự án chốt) và không xin đưa sổ văn bản lên máy chủ.
- [x] `check-network-egress.sh` + mẫu `network-egress.json` nhận loại đích này.
- [x] Gỡ hoặc đánh dấu hết hiệu lực dòng `tsutmylink` trong bảng mục 4 ADR-0035; cập nhật `PRODUCT_POLICY.md` chỗ nhắc ngoại lệ đó.
- [x] Phát hành tag, ghi số tag vào mục 3.

## 3. Kết quả (phiên nhận điền)

Chủ dự án duyệt trực tiếp 16/12/2026 ở phiên bộ quy ước: **website quản trị riêng, bắt buộc sau Cloudflare Access**. Phát hành `v13.101.0`.

- **ADR-0037** (mới) ghi ngoại lệ và điều kiện `MUST`. Phiếu chỉ nêu ADR-0008, nhưng yêu cầu còn trái `CONTROL_PLANE.md` mục 1, 2.6, 5.1 và
  `AUTH_AND_ACCOUNT.md` mục 2.1; đã ghi ngoại lệ ở cả hai.
- `network-egress.json`: khối `signed_feed` (`adr`, `hosts`, `purpose`). Máy chủ phát đã duyệt: `danhba-tmylink.tsumind.com`. Máy chủ quản trị
  `quantri-tmylink.tsumind.com` không khai ở đâu và chỉ được nhắc trong `admin/` ở gốc repo.
- ADR-0035: dòng `tsutmylink` đã gỡ; `PRODUCT_POLICY.md` v7.5.0.

**Phiên tsutmylink cần làm** (đồng bộ >= `13.101.0`), những điểm ADR-0019 của repo chưa có hoặc khác:

1. Thêm Cloudflare Access trước cả tên miền quản trị (kể cả `/api`), Worker kiểm JWT của Access, tắt `workers.dev` và URL xem trước.
2. Tách máy chủ phát khỏi API quản trị về tên miền; muốn tên khác `danhba-tmylink` thì báo lại để sửa bảng (bản PATCH).
3. Ghim hai khoá công khai (đang dùng + dự phòng); nhật ký kiểm toán có chuỗi băm; xác thực lại trong 5 phút cho thao tác nhạy.
4. ADR của repo phải nhắc ADR-0037; trang đăng nhập trong `admin/` khai ở `.central-login-allow` kèm lý do.
5. Số phát hành so theo từng khoá; nhận bản ký bằng khoá dự phòng thì bỏ hẳn khoá cũ; khôi phục = phát hành lại với số mới (ADR-0037 mục 2.1).
6. Máy chủ từ chối phát hành mục app không mở được (`http://`, `xn--`, `userinfo`...); URL đổi thì cờ giám sát tắt lại.
7. Argon2id không đạt hạn CPU miễn phí ⇒ chỉ dùng passkey, không hạ tham số băm. Đích của Worker quản trị khai ở `signed_feed.admin_egress`.
8. QT6 (bắt người dùng app đăng nhập) KHÔNG nằm trong ngoại lệ này: cần chủ dự án duyệt và sửa ADR-0037. Loại tài khoản "người dùng app" ở
   ADR-0019 mục 2.5 và Phase QT2 cũng chờ theo.

## 4. Bài học rút ra

Ngoại lệ cấp theo một phương án tích hợp cụ thể mất hiệu lực khi chủ dự án đổi phương án; bảng ngoại lệ nên có cột "lý do còn hiệu lực".
