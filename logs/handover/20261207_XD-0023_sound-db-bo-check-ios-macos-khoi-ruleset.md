# PHIẾU XD-0023 - sound-db: gỡ job macOS/iOS (ADR-0009) xung đột check bắt buộc `Dựng kiểm iOS + macOS` trong ruleset

- **Mã phiếu**: XD-0023
- **Từ**: sound-db - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 07/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: vừa - PR đồng bộ v13.51.0 của sound-db kẹt tới khi xử lý

## 1. Bối cảnh

Cổng 5g (`check-standards.sh` v13.51.0) TRƯỢT khi còn job `runs-on: macos-*` ⇒ PR đồng bộ của sound-db (nhánh `chore/dong-bo-quy-uoc-13-51`)
gỡ job `apple` (`Dựng kiểm iOS + macOS`) khỏi `ci.yml`. Ruleset `main-bao-ve` (#27421511) còn đòi đúng check đó ⇒ check không bao giờ báo,
PR không gộp được. HD-0050 mục 2 ghi: bỏ check khỏi ruleset là NỚI ⇒ phiếu XD + 👤, agent không tự gỡ. `ruleset-mau.py` chỉ có
`--doi-check CU=MOI` (đổi tên), không có cách bỏ một check thuộc nền tảng đã dừng.

## 2. Việc / đề xuất cụ thể

- [x] Chốt: bỏ check của nền tảng đã dừng theo ADR-0009 có tính là NỚI không (job không còn tồn tại ⇒ check không còn bảo vệ gì).
- [x] Nếu cho phép: thêm `ruleset-mau.py --bo-check "<tên>"` chỉ nhận check của job dựng nền tảng dừng (macOS/iOS/Linux), ghi kiểm toán;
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

- **Đã làm**: ADR-0027 (v13.53.0): bỏ check của nền tảng dừng KHÔNG tính là nới khi đủ (a) tên là job dựng nền tảng dừng, không chứa từ khoá
  cổng bảo mật/quy ước, (b) tên không còn trong workflow ở nhánh đích, (c) luật còn check khác. `ruleset-mau.py --bo-check` tự kiểm cả ba
  (fail-closed), sao lưu + ghi `kiem-toan.tsv`. `--kiem` trên sound-db: nhánh PR `chore/dong-bo-quy-uoc-13-51` ĐẠT (chỉ bỏ đúng
  `Dựng kiểm iOS + macOS` khỏi #27421511); nhánh mặc định bị từ chối (job còn trong `ci.yml`) - đúng thiết kế. Tên `Quy ước TsuMIND` đã
  đổi sẵn trong ruleset, không cần `--doi-check`.
- **👤 Chủ dự án chạy** (sau khi PR 13.53.0 gộp, từ thư mục repo tsumind-standards):
  `GH_TOKEN=$(gh auth token --user tsumind-tsudev) python3 scripts/ruleset-mau.py --ghi --repo sound-db --bo-check "Dựng kiểm iOS + macOS" --ref chore/dong-bo-quy-uoc-13-51`
- **Sau đó sound-db**: chạy lại check PR #96 rồi gộp; ruleset `Bao ve main - bat buoc PR` (#27450988) khớp mẫu, không đổi.
- **Ngày**: 07/12/2026
- **Xác nhận sound-db (08/12/2026)**: chủ dự án đã chạy `--bo-check --ghi` (sao lưu `sound-db-27421511-20261207-234054.json`); PR #96 gộp `7319a77` (làn C, rà opus ĐẠT); ruleset và `main` khớp.
