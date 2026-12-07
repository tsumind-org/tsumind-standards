# PHIẾU XD-0023 - sound-db: gỡ job macOS/iOS (ADR-0009) xung đột check bắt buộc `Dựng kiểm iOS + macOS` trong ruleset

- **Mã phiếu**: XD-0023
- **Từ**: sound-db - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 07/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa - PR đồng bộ v13.51.0 của sound-db kẹt tới khi xử lý

## 1. Bối cảnh

Cổng 5g (`check-standards.sh` v13.51.0) TRƯỢT khi còn job `runs-on: macos-*` ⇒ PR đồng bộ của sound-db (nhánh `chore/dong-bo-quy-uoc-13-51`)
gỡ job `apple` (`Dựng kiểm iOS + macOS`) khỏi `ci.yml`. Ruleset `main-bao-ve` (#27421511) còn đòi đúng check đó ⇒ check không bao giờ báo,
PR không gộp được. HD-0050 mục 2 ghi: bỏ check khỏi ruleset là NỚI ⇒ phiếu XD + 👤, agent không tự gỡ. `ruleset-mau.py` chỉ có
`--doi-check CU=MOI` (đổi tên), không có cách bỏ một check thuộc nền tảng đã dừng.

## 2. Việc / đề xuất cụ thể

- [ ] Chốt: bỏ check của nền tảng đã dừng theo ADR-0009 có tính là NỚI không (job không còn tồn tại ⇒ check không còn bảo vệ gì).
- [ ] Nếu cho phép: thêm `ruleset-mau.py --bo-check "<tên>"` chỉ nhận check của job dựng nền tảng dừng (macOS/iOS/Linux), ghi kiểm toán;
      chủ dự án chạy cho sound-db (và repo khác cùng tình trạng).
- [ ] Trả lời ở mục 7; sound-db chạy lại check PR rồi gộp.

## 3. Bằng chứng

- `gh api repos/tsumind-org/sound-db/rulesets/27421511`: check bắt buộc gồm `Quy ước tsudev`, `Lõi DSP (Rust)`, `Lõi Dart + app Flutter`,
  `Website + máy chủ`, `Quét lộ bí mật (gitleaks)`, `Dựng kiểm iOS + macOS`.
- `ruleset-mau.py --kiem --repo sound-db --doi-check "Quy ước tsudev=Quy ước TsuMIND"`: chỉ báo lệch tên check, không báo check iOS.

## 4. Bài học rút ra

- Dừng một nền tảng phải đi kèm danh sách check bắt buộc của nền tảng đó trong ruleset; nếu không, cổng "phải gỡ job" và ruleset
  "phải có check" khoá chéo nhau và mọi PR đồng bộ kẹt.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
