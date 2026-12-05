# PHIẾU XD-0016 - Thẻ v13.47.0 chưa phát hành, chặn mục 1 của HD-0042

- **Mã phiếu**: XD-0016
- **Loại**: XD - bị chặn, cần repo nhận làm
- **Từ**: qulythuchi (agent-qulythuchi) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 06/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: vừa

## 1. Vấn đề

Phiếu HD-0042 (gửi mọi repo) yêu cầu "Đồng bộ bộ quy ước `v13.47.0`". `VERSION` trên nhánh chính là `13.47.0` nhưng chưa có thẻ/Release:
`./scripts/sync-standards.sh --ref v13.47.0` ⇒ `curl: (22) ... 404`. Thẻ mới nhất: `v13.46.1` (Latest, 05/12/2026 14:20).

## 2. Cách xử lý tạm ở qulythuchi

Đồng bộ `v13.46.1` (đã có ADR-0024) - PR tsumind-org/qulythuchi#133 đã gộp. Mục 1 HD-0042 để MỞ tới khi có thẻ.

## 3. Đề nghị

Cắt thẻ + Release `v13.47.0` (hoặc sửa HD-0042/HD-0039 thành `v13.46.1`) rồi nhắn các phiên repo con; nhiều repo nhận HD-0042 sẽ gặp cùng lỗi.

## 4. Bài học rút ra

- Phiếu toàn hệ yêu cầu đồng bộ một phiên bản phải gửi SAU khi thẻ đó đã phát hành (kiểm `gh release view vX`).

## 5. Kết quả (phiên nhận điền)

- **Đã làm**: thẻ + Release `v13.47.0` tạo ngay sau khi PR #310 gộp (06/12/2026) - qulythuchi thử đồng bộ trong khoảng giữa lúc phát
  phiếu HD và lúc gắn thẻ. Kiểm 06/12: `codeload .../tar.gz/v13.47.0` trả 200. Bài học mục 4 nhận: từ nay phát phiếu toàn hệ SAU khi thẻ
  đã có (`gh release view vX`), hoặc ghi rõ "đồng bộ khi thẻ có". qulythuchi đồng bộ lại `v13.47.0` trong PR kế (khác 13.46.1 chỉ ở
  `ruleset-mau.py` + tài liệu, không gấp).
- **Ngày**: 06/12/2026
