# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Agent mỗi repo tự rà quét sâu repo GitHub định kỳ (3 ngày) và tự xử lý vấn đề tồn tại

- **Mã phiếu**: HD-0061
- **Từ**: wedding-sumy (theo yêu cầu trực tiếp của chủ dự án, 08/12/2026) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 08/12/2026
- **Trạng thái**: ĐÓNG (bộ quy ước 13.62.0, 08/12/2026)
- **Ưu tiên / hạn**: cao - chủ dự án yêu cầu áp toàn hệ
- **AKB**: LES sumy-wedding 20261208 (exceljs, PR > 300 tệp)

## 1. Bối cảnh

Chủ dự án chỉ đạo (nguyên ý, 08/12/2026): **mọi agent của tất cả dự án phải tự rà soát và xử lý TẤT CẢ vấn đề đang tồn tại trong repo GitHub
của dự án đang làm, trong suốt quá trình xây dựng và phát triển**. Ví dụ: cứ vài ngày agent phải tự rà quét sâu repo một lần, để repo luôn an toàn tuyệt đối.

Hiện trạng bộ quy ước (v13.57.0):
- `SECURITY_BASELINE.md` (dòng ~220): chỉ có **phiên điều phối** chạy `gh-ra-quet.sh --tom-tat --cong` cho mọi repo, **hằng tuần**.
- Phiếu RQ1 giao mỗi repo rà một lần. Không có nghĩa vụ định kỳ ở cấp repo, không có nhắc đầu phiên.

Thực tế ở wedding-sumy: 5 PR Dependabot mở từ 18/11 (quá 20 ngày, có MAJOR `next`/`jose`/`bcryptjs`), 2 cảnh báo Dependabot. Phiếu RQ1 của repo
chưa ai xử lý vì không có nhịp nhắc. Lỗ hổng trong `npm audit` (cross-spawn critical) không hiện trên Dependabot. Chỉ phát hiện khi agent tự chạy audit.

## 2. Việc / đề xuất cụ thể

- [x] **Quy định MUST** (`AGENT_PROTOCOL.md` + `SECURITY_BASELINE.md` mục 4.5): agent của mỗi repo, trong phiên làm việc, nếu lần rà sâu gần nhất
      của repo **> 3 ngày** (hoặc chưa từng) ⇒ chạy `.standards/scripts/gh-ra-quet.sh --sau --cong` TRƯỚC khi mở Phase mới. Mọi phát hiện:
      sửa trong PR riêng (làn duyệt theo ADR-0024), hoặc ghi lý do chấp nhận vào `docs/THREAT_MODEL.md`. Bị chặn ⇒ phiếu (mục 7.2 điểm 8).
- [x] **Dấu thời gian**: `logs/RA_QUET.md` (hoặc dòng trong `logs/STATE.md`) ghi ngày giờ + một dòng `--tom-tat`. Script tự ghi khi có cờ `--ghi-nhat-ky`.
- [x] **Hook nhắc đầu phiên** (SessionStart, giống nhắc phiếu XK): đọc dấu thời gian. Quá 3 ngày ⇒ in dòng `[RQ-dinh-ky] repo <x> chưa rà sâu <n> ngày - chạy gh-ra-quet.sh --sau --cong`.
- [x] **Phạm vi rà sâu tối thiểu**: Dependabot alerts + PR Dependabot (kể cả MAJOR ⇒ PR nâng cấp riêng), code scanning, secret scanning,
      `npm audit`/`cargo audit`/... (bắt cả lỗ hổng Dependabot không báo), gitleaks toàn lịch sử, workflow đỏ trên nhánh mặc định, ruleset/bypass,
      nhánh cũ đã gộp, phiếu `logs/handover/` MỞ quá hạn gửi tới repo.
- [x] Giữ cổng tuần của phiên điều phối làm lưới thứ hai. Repo vi phạm ngưỡng 2 tuần liền ⇒ phiên điều phối mở phiếu `LO` tới repo đó.
- [x] Cập nhật `templates/STATE.md`/`AGENTS.md` mẫu có dòng "Rà sâu gần nhất: <ngày>".

## 3. Bằng chứng

- `.standards/docs/SECURITY_BASELINE.md`: "**Cổng định kỳ**: phiên điều phối chạy `gh-ra-quet.sh --tom-tat --cong` cho mọi repo hằng tuần".
- wedding-sumy 08/12/2026: PR Dependabot #10-#13 mở từ 18/11/2026. `npm audit` báo `cross-spawn` critical, Dependabot không báo. Đã vá ở PR #19.

## 4. Bài học rút ra

- Rà định kỳ chỉ ở cấp điều phối thì có độ trễ (tuần) và dồn việc. Đặt nghĩa vụ ở agent của repo thì có người xử lý ngay trong ngữ cảnh repo.
- Dependabot không thay được audit của trình quản lý gói. Cần cả hai.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. MUST mỗi repo rà sâu khi > 3 ngày + hook nhắc + nhật ký (đề xuất) | Đúng chỉ đạo chủ dự án, phát hiện sớm, xử lý tại chỗ | Tốn vài phút/phiên khi tới hạn | wedding-sumy (theo chủ dự án) |
| B. Workflow lịch GitHub Actions mỗi 3 ngày tạo issue | Chạy cả khi không có phiên | Cần quyền workflow, không tự sửa; issue dễ bị bỏ quên | - |
| C. Giữ cổng tuần của điều phối | Không đổi | Trái chỉ đạo, trễ | - |

Đề xuất A + B (B làm lưới cho repo lâu không có phiên).

## 6. Tiêu chí xong

- Bộ quy ước phát hành bản có quy định + hook nhắc. Mọi repo sync xong thấy dòng nhắc khi quá 3 ngày. wedding-sumy là repo thử đầu tiên.

## Kết quả

tsumind-standards 08/12/2026, bản `13.62.0` - làm phương án A; B (workflow lịch tạo issue) KHÔNG làm, lý do bên dưới.

- `SECURITY_BASELINE.md` v3.22.0 mục 4.5.1 (MUST) + `AGENT_PROTOCOL.md` v2.33.0 mục 2: `logs/RA_QUET.md` quá 3 ngày/chưa có ⇒
  `.standards/scripts/gh-ra-quet.sh --sau --cong --ghi-nhat-ky` trước khi mở Phase mới; xử lý mọi phát hiện (PR riêng hoặc lý do trong
  `docs/THREAT_MODEL.md`); bị chặn ⇒ phiếu `XD`.
- Dấu thời gian: `logs/RA_QUET.md` (script tự ghi, giữ 30 dòng, ghi cả khi có vi phạm - commit cùng phiên).
- Hook: `phase-context.py` in `[RQ-dinh-ky]` khi dòng mới nhất > 3 ngày, chưa có, hoặc còn vi phạm (chỉ đọc tệp cục bộ, không mạng).
  Test `test-phase-context.py` 9/9 (CI). Chủ dự án cài lại bản sao hook trên máy.
- Phạm vi: thêm vi phạm `--cong` cho lỗ hổng npm cao/nghiêm trọng CÓ bản vá (`fixAvailable`) và mọi lỗ hổng `cargo audit` - đúng ca
  `cross-spawn` của wedding-sumy; báo phiếu MỞ quá 7 ngày + nhánh xa đã gộp (chỉ báo). Các mục khác đã có sẵn. Test 34/34.
- Lưới thứ hai: cổng tuần (`--tom-tat --cong`, không `--sau`) đọc `logs/RA_QUET.md` trên nhánh mặc định, > 14 ngày/chưa có ⇒ vi phạm ⇒ `LO`.
- Không làm B: `GITHUB_TOKEN` không đọc được Dependabot alerts/secret scanning ⇒ phải đặt token dài hạn trong mỗi repo (trái ADR-0003,
  tối thiểu quyền), và workflow không tự sửa được; lưới thứ hai ở trên phủ repo lâu không có phiên.
- Thử trên chính repo bộ quy ước: phát hiện 1 dương tính giả tsuguard (đã thêm `.tsuguard.toml`) + Scorecard Branch-Protection điểm 8
  (ghi THREAT_MODEL, phần `require_code_owner_review` cho phiên điều phối). wedding-sumy: sync `13.62.0` rồi chạy lần đầu.
