# PHIẾU KN - Đã có tài khoản Partner Center dùng chung cho cả hệ

- **Mã phiếu**: KN-0074
- **Từ**: tsutramon - **Đến**: phiên điều phối `tsumind-standards`
- **Thời điểm**: 24/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Chủ dự án đã mở tài khoản Microsoft Partner Center loại cá nhân ngày 24/12/2026, 0 đồng, tên hiển thị **TsuMIND**. `CERTIFICATION.md` mục 2.1 quy
định một tài khoản cho cả hệ. Bốn repo đang ghi chờ tài khoản này trong PLAN/STATE: `tsutmylink`, `tsucwico`, `tsuguard`, `tsufiles`.

## 2. Việc / đề xuất cụ thể

- [x] Báo bốn repo trên: tài khoản đã có, **không mở thêm**.
- [x] `DISTRIBUTION_TRUST.md` mục 1, dòng Windows: cột trạng thái còn ghi "Chưa có tài khoản Store".
- [x] Ghi hai giá trị dùng chung cho mọi gói MSIX của hệ (thông tin công khai, nằm trong mọi gói):
      `Publisher` = `CN=73A4CFD0-5AA5-4866-B790-5964A41C0691`, `PublisherDisplayName` = `TsuMIND`.

Chưa đề xuất đổi quy tắc. Khi Store duyệt xong bản đầu của tsutramon, tsutramon gửi phiếu thứ hai kèm script và hồ sơ đã chạy trọn quy trình.

## 3. Bằng chứng

- Câu phí nguyên văn, storedeveloper.microsoft.com, đối chiếu 24/12/2026: "To publish on the Microsoft Store, you need a developer account. Both
  individual developers and companies can register for free. Publishing is free, and Microsoft takes a percentage of paid app revenue."
- tsutramon PR #184: `docs/certification/microsoft-store.md`, `docs/adr/0006-ban-microsoft-store.md`, `tools/make_msix.ps1`, `tools/test_msix.ps1`.

## 4. Bài học rút ra

- Tên giữ chỗ chỉ được giữ 3 tháng: giữ tên khi sắp nộp, không giữ sớm cho mọi app.
- `Identity Name` do Partner Center cấp theo dạng `TsuMIND.<Tên app>`, không tự đặt. `STORE_SUBMISSION.md` mục 1.1 đang ghi `tsumind.<Ma>`.
- Chủ dự án tự đăng nhập, xác minh và đồng ý điều khoản; agent chỉ điền phần hồ sơ ứng dụng.

## 5. Tiêu chí xong

- Bốn repo được báo; bảng ở `DISTRIBUTION_TRUST.md` đúng trạng thái.

## 6. Kết quả (phiên nhận điền)

- **Đã làm** (`v13.142.1`): sửa trạng thái ở `DISTRIBUTION_TRUST.md` mục 1 và `CERTIFICATION.md` C4; `STORE_SUBMISSION.md` mục 1.1 ghi `Publisher`, `PublisherDisplayName` chung và sửa
  khuôn `Identity Name` thành `TsuMIND.<Tên app>`. Đặt phiếu con `KN-0074.<repo>` ở `tsutmylink`, `tsucwico`, `tsuguard`, `tsufiles`.
- **Ngày**: 24/12/2026
- **Ghi chú cho phiên gửi**: chờ phiếu thứ hai của `tsutramon` khi Store duyệt xong bản đầu.
