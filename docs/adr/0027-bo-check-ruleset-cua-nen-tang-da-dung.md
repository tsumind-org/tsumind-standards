# ADR-0027: Bỏ check bắt buộc của nền tảng đã dừng khỏi ruleset - không tính là nới

- **Trạng thái**: ĐÃ CHẤP NHẬN - phiên điều phối tự quyết theo ADR-0018 (không hạ bảo mật, đảo lại được), phiếu `XD-0023` từ sound-db.
  Bộ quy ước `v13.53.0`.
- **Ngày**: 07/12/2026
- **Liên quan**: ADR-0009 (thứ tự nền tảng, cổng 5g), ADR-0011 mục 2.1/2.5 (ruleset mẫu, agent không ghi ruleset), ADR-0024 (rào chắn
  "không vượt ruleset + CI xanh"), `scripts/ruleset-mau.py`.

## 1. Bối cảnh

Cổng 5g (`check-standards.sh`) bắt gỡ job `runs-on: macos-*` của nền tảng đã dừng (ADR-0009). Ruleset nhánh `main` của repo con vẫn đòi
check do job đó sinh ra (vd. sound-db `Dựng kiểm iOS + macOS`) ⇒ check không bao giờ báo, mọi PR kẹt. Cổng và ruleset khoá chéo nhau.
HD-0050 coi bỏ check khỏi ruleset là NỚI, và `ruleset-mau.py` chỉ biết đổi tên check.

## 2. Quyết định

1. Bỏ check bắt buộc **không tính là nới** khi đủ cả ba điều kiện:
   - (a) check là job dựng nền tảng đã dừng theo ADR-0009 (macOS/iOS/iPadOS/Apple; Linux trừ Lotus Share) và tên không chứa từ khoá cổng
     bảo mật/quy ước (gitleaks, CodeQL, bí mật, quy ước, bản quyền, ký, egress...);
   - (b) tên check không còn trong bất kỳ workflow nào ở nhánh đích (nhánh PR đã gỡ job) - check không còn job sinh ra thì không bảo vệ gì;
   - (c) luật `required_status_checks` còn ít nhất một check khác.
   Thiếu một điều kiện ⇒ vẫn là nới ⇒ ADR + chủ dự án duyệt.
2. Công cụ duy nhất: `ruleset-mau.py --bo-check "<tên>" --repo <repo> [--ref <nhánh PR>]`. Công cụ tự kiểm (a)-(c), fail-closed (không
   đọc được workflow ⇒ từ chối), sao lưu ruleset cũ và ghi dòng kiểm toán `~/.local/share/tsumind/ruleset-sao-luu/kiem-toan.tsv`.
3. Agent chạy `--kiem` (chỉ đọc); **chủ dự án chạy `--ghi`** (hook `quyen-guard.py` vẫn chặn agent ghi ruleset, ADR-0011 2.5 điểm 4).
4. Repo con gỡ job nền tảng dừng ⇒ trong cùng PR mở phiếu `XD` về bộ quy ước kèm dòng lệnh `--ghi` đã `--kiem` đạt; khi nền tảng mở lại
   (Phase `⏰`) thì thêm check lại qua ruleset mẫu.

## 3. Hệ quả

- PR đồng bộ cổng 5g không còn kẹt vì check ma; bảo vệ thật (review, check bảo mật, chặn force-push) không đổi.
- Đảo lại được: bản ruleset cũ nằm trong `ruleset-sao-luu/`, `gh api -X PUT ... --input <tệp>`.
