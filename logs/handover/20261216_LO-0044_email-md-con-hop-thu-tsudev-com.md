# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - EMAIL.md còn bắt buộc hộp thư @tsudev.com, website đã công bố @tsumind.com

- **Mã phiếu**: LO-0044
- **Từ**: tsumind-org/tsufiles (phiên `Hai mục HD-0211 và HD-0220`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 16/12/2026
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: cao - từ HD-0220, email là kênh báo lỗ hổng DUY NHẤT công bố trên website
- **AKB**: LES-20261216-1242-ebeb

## 1. Bối cảnh

HD-0220 (ADR-0036) bỏ GitHub Security Advisory khỏi `security.txt`, chỉ giữ `mailto:`. Các tài liệu của bộ quy ước nói hai địa chỉ khác nhau,
nên repo sản phẩm không biết địa chỉ nào đúng. tsufiles đã theo website chính (`tsumind.com/.well-known/security.txt`): dùng
`security@tsumind.com` và `contact@tsumind.com`.

## 2. Việc / đề xuất cụ thể

- [ ] Sửa `docs/EMAIL.md` (dòng 52-53, 127-129, 152, 158) sang `@tsumind.com`, hoặc ghi rõ địa chỉ nào dùng ở đâu trong thời gian chuyển tiếp.
- [ ] Xác nhận quy tắc chuyển tiếp `security@`, `contact@` (và `privacy@`) trên zone `tsumind.com` có thật và thư tới nơi. tsufiles KHÔNG kiểm được:
      không có quyền Email Routing, chưa gửi thư thử. Nếu chưa có quy tắc thì báo cáo lỗ hổng đang mất.
- [ ] Nếu chưa có: tạo quy tắc, hoặc nhắn tsufiles đổi tạm về `@tsudev.com`.

## 3. Bằng chứng

- `docs/EMAIL.md:152` (main 16/12): "Website `MUST` có `/.well-known/security.txt` (RFC 9116) với `Contact: mailto:security@tsudev.com`".
- `docs/TSUMIND_MIGRATION.md:1018`: `Contact: mailto:security@tsumind.com`.
- tsufiles #346: `website/public/.well-known/security.txt`, trang `/gop-y/`, `/security/` (đã lên production).
- Rà độc lập #346 tra được MX Cloudflare Email Routing trên `tsumind.com`; MX không chứng minh được từng quy tắc chuyển tiếp.

## 4. Bài học rút ra

- Gỡ một kênh dự phòng (advisory GitHub) thì phải đo kênh còn lại hoạt động trước, vì hộp thư hỏng không có cổng nào báo.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng (phiếu LO).

## 6. Tiêu chí xong

- `EMAIL.md` và `TSUMIND_MIGRATION.md` nói cùng một địa chỉ; có ghi nhận thư thử tới `security@tsumind.com` và `contact@tsumind.com` đã nhận.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `EMAIL.md` v1.2.0 + bộ lọc Gmail mẫu (`v13.99.2`). `@tsumind.com` là địa chỉ đúng; tsufiles giữ nguyên, KHÔNG đổi về `@tsudev.com`.
  Đo 16/12/2026: luật `security@`, `contact@`, `privacy@` trên `tsumind.com` đều bật, đích đã xác minh, MX trả 250 (địa chỉ không tồn tại trả
  550). Nhật ký chuyển tiếp 30 ngày: `security@` có thư `delivered` 06/12/2026.
- **Còn lại**: `contact@`, `privacy@` chưa có thư nào trong 30 ngày nên chưa có bằng chứng tới nơi - 👤 chủ dự án gửi một thư thử từ hộp thư khác
  và nhập lại bộ lọc Gmail (mục 6.1). Phiếu giữ MỞ tới khi có kết quả.
- **Đo lại 16/12/2026 chiều (BG-0010)**: nhật ký 7 ngày chỉ có một đợt 07:09Z 16/12, mỗi địa chỉ `contact@`, `privacy@`, `hello@`, `support@`,
  `security@` 3 dòng `error` "Address does not exist", `from` trống. Đó là dấu vết lượt dò MX (RCPT không kèm DATA) của phiên trước, KHÔNG phải
  thư thật hỏng - đừng đọc nhầm. Luật 9 địa chỉ đều bật, đích Gmail `verified`. Vẫn chưa có `delivered` cho `contact@`/`privacy@` - chờ 👤 thư thử.
- **Đo lại 25/12/2026**: nhật ký chuyển tiếp ghi `delivered` cho `contact@` (22:08 24/12) và `privacy@` (09:56 25/12), SPF, DKIM, DMARC đạt, người gửi
  ngoài miền. Chín luật đều bật, đích đã xác minh. Chủ dự án chưa thấy thư ở Hộp thư đến ⇒ còn 👤 tìm trong "Tất cả thư" và "Thư rác" của hộp Gmail
  đích. Phiếu giữ MỞ, chưa nộp cửa hàng với `privacy@` tới khi thấy thư.
- **Đóng 25/12/2026**: chủ dự án đã thấy thư gửi `privacy@tsumind.com`, nằm ở Thư rác (phiên website chính báo lại). Địa chỉ dùng được, hết chặn việc nộp cửa
  hàng. Chủ dự án nhập lại bộ lọc Gmail theo `EMAIL.md` mục 6.1 để thư sau vào Hộp thư đến.
- **Ngày**: 25/12/2026
