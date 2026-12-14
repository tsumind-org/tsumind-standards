# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - axe chạy legacy mode chống treo + giữ provider `ring` của rustls có lý do

- **Mã phiếu**: KN-0059
- **Từ**: tsumind-org/tsuguard (phiên `tsuguard`, 14/12/2026) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 22:05 14/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: vừa
- **AKB**: ISS-20261214-2136-5b1f (axe), LES-20261214-1930-a38a (rustls)

## 1. Bối cảnh

Hai bẫy gặp ở tsuguard ngày 14/12/2026, áp được cho mọi repo dùng chung công cụ:

1. **`@axe-core/playwright` treo 30 s chập chờn.** Chế độ mặc định (`runPartial` + `finishRun`) mở `context.newPage()` rồi quay lại
   `evaluate` trên trang gốc đã bị đẩy xuống nền; bước đó thỉnh thoảng treo. Tái hiện 8/40 lượt (một test có hộp thoại mở, 3 lần gọi
   axe). Dấu hiệu: thời gian test chia 2 cụm (7-8 s hoặc > 30 s), lỗi tại `AxeBuilder.axeConfigure` <- `finishRun`.
2. **rustls 0.23.48 đánh dấu `rustls::crypto::ring::default_provider` lỗi thời** ("no support for post-quantum algorithms") ⇒
   `clippy -D warnings` đỏ ở mọi repo dùng ureq/rustls với provider `ring` tường minh (PR Dependabot nhóm cargo-minor đỏ).

## 2. Việc / đề xuất cụ thể

1. Thêm vào `TESTING_QUALITY.md` (mục kiểm a11y/axe): trang không có iframe khác nguồn ⇒ gọi axe bằng
   `new AxeBuilder({ page }).withTags(WCAG).setLegacyMode(true).analyze()`, gom vào MỘT helper `e2e/axe.ts` mỗi repo (mẫu:
   `tsumind-org/tsuguard` `apps/tray/e2e/axe.ts`). Trang có iframe khác nguồn giữ chế độ mặc định + đặt `timeout` riêng.
2. Thêm vào hướng dẫn mạng/updater (ADR-0008 hoặc `LANGUAGE_SELECTION.md` phần Rust): client chỉ tải dữ liệu CÔNG KHAI đã ký
   (bản kê + gói có chữ ký/sha256) ĐƯỢC giữ `ring` với `#[expect(deprecated, reason = "...")]` + ghi ADR; client mang dữ liệu bí mật
   nên chuyển `aws-lc-rs` (`prefer-post-quantum`). Lý do: trao đổi khoá hậu lượng tử chỉ bảo vệ tính bí mật ("thu trước, giải mã sau").

## 3. Bằng chứng

- tsuguard PR #69: `apps/tray/e2e/axe.ts`; đo trước sửa 8/40 treo ở axe, sau sửa 0/40 (4 lượt còn hỏng ở `page.goto` do máy tải
  ~25/3 nhân); cả bộ 36/36, CI xanh.
- tsuguard PR #63: `crates/tsuguard-cli/src/update_cmd.rs`, ADR-0013 mục 4.1; clippy/test/audit/deny xanh.

## 4. Bài học rút ra

- Test e2e chập chờn: chạy `--repeat-each` để đo tỉ lệ TRƯỚC khi sửa; thời gian hai cụm = treo, không phải chậm ⇒ đừng tăng timeout.
- Cảnh báo deprecation về mật mã: xét dữ liệu thật đi qua kênh (công khai/bí mật) trước khi đổi thư viện; ghi quyết định thành ADR.
- PowerShell 5 (`powershell.exe`) đọc `.ps1` UTF-8 KHÔNG BOM theo mã trang cũ ⇒ script có tiếng Việt phải lưu UTF-8 có BOM.
- `cmd.exe` gọi từ WSL khi thư mục hiện tại là đường dẫn WSL (UNC) không trả `%TEMP%` ⇒ `cd /mnt/c` trước.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng (phiếu KN).

## 6. Tiêu chí xong

- Bộ quy ước có hướng dẫn mục 2.1 và 2.2 (hoặc ghi KHÔNG LÀM kèm lý do); AKB trỏ tới mục mới.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: (1) `TESTING_QUALITY.md` v2.7.0 mục 5: axe `setLegacyMode(true)` qua một helper `e2e/axe.ts`, đo chập chờn bằng `--repeat-each`, hai cụm thời gian = treo; `ACCESSIBILITY.md` mục 7 trỏ tới. (2) `LANGUAGE_SELECTION.md` v4.5.0 mục 5.5 MỚI: chọn provider rustls theo dữ liệu qua kênh (công khai đã ký giữ `ring` + `#[expect(deprecated)]` hẹp + ADR; bí mật `MUST` `aws-lc-rs` `prefer-post-quantum`), kèm bẫy PowerShell 5 BOM và `cmd.exe` từ WSL. Rà toàn hệ: phiếu con KN-0059.lotus-share (kênh truyền tệp mang dữ liệu người dùng ⇒ `aws-lc-rs`), KN-0059.tsucwico, KN-0059.tsu2015 (axe).
- **Ngày**: 15/12/2026 (bộ quy ước v13.95.0)
- **Ghi chú cho phiên gửi**: AKB ISS-20261214-2136-5b1f, LES-20261214-1930-a38a nên thêm dòng trỏ tới hai mục mới.
