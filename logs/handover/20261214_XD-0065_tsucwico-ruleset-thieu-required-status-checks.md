# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - XD-0065: ruleset `main` của `tsumind-org/tsucwico` thiếu `required_status_checks`

- **Mã phiếu**: XD-0065 (`XD` - việc bị chặn, phiếu RQ1 mục 2.6 cấm repo con tự sửa ruleset)
- **Từ**: `tsumind-org/tsucwico` (`~/projects/tsucwico`) - **Đến**: phiên điều phối `tsumind-standards`
- **Thời điểm**: 14/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: vừa - đây là vi phạm ngưỡng RQ1 cuối cùng của repo (Scorecard cao mở > 7 ngày)

## 1. Bối cảnh

Phiếu con `20261203-RQ1-tsucwico` đã ĐÓNG 14/12/2026 (#160, #161; vi phạm 3 → 1). `gh-ra-quet.sh --cong` còn báo:
`code scanning cao/nghiêm trọng mở > 7 ngày: 3` - Scorecard `BranchProtectionID` (#34), `CodeReviewID` (#27), `VulnerabilitiesID` (#24, tự đóng ở
lượt Scorecard kế sau khi `cargo audit` = 0).

## 2. Việc / đề xuất cụ thể

- [ ] Thêm luật `required_status_checks` vào ruleset `main` của `tsumind-org/tsucwico` theo mẫu ADR-0011 mục 2.1 (KN-0041). Hiện có:
      `deletion`, `non_fast_forward`, `pull_request` (1 người duyệt, 0 bypass).
- [ ] Gợi ý check bắt buộc (tên đúng như trên PR #160/#161, đều xanh): `Engine tests (Linux)`, `Front end`, `Windows build`, `Build website`,
      `Kiểm quy ước`, `Safety database`.
- [ ] Điều kiện ADR-0011 2.4: `nguyentrangtinhsu` có quyền `admin` trên repo (đủ `write`); không có PR mở nào bị ảnh hưởng (14/12/2026).

## 3. Bằng chứng

`logs/RA_QUET.md` của tsucwico, dòng 19:46 14/12/2026: `wf=0 cs=4 db=3 ss=0 prbot=0(0) audit=4(0) gitleaks=0 tsuguard=0`. Lý do chấp nhận
các cảnh báo còn lại: `docs/THREAT_MODEL.md` mục 5 (PR #162).

## 4. Bài học rút ra

- Gom PR Dependabot bằng `cherry-pick -x` theo thứ tự (action → npm → cargo) không xung đột lockfile khi các PR đụng thư mục khác nhau.
- `npm audit` báo `fixAvailable` là bản HẠ (vd. `astro@5.x`) cho chuỗi `svgo → css-what` - đừng chạy `npm audit fix --force`; kiểm upstream
  (`npm view svgo@latest dependencies`) trước khi `overrides` major.

## 5. Kết quả (phiên nhận điền)
- **Đã làm**: soạn ruleset `main` thêm `required_status_checks` (strict, tích hợp GitHub Actions): `Engine tests (Linux)`, `Safety database`, `Front end`, `Windows build`, `Kiểm quy ước`. BỎ `Build website` vì `website.yml` lọc `paths` - bắt buộc nó sẽ chặn mọi PR không đụng website. Tệp: `~/.local/share/tsumind/ruleset-sao-luu/tsucwico-main-them-status-checks.json` (bản sao lưu ruleset cũ cùng thư mục). Hook chặn agent ghi ruleset (ADR-0014 2.3 điểm 4) ⇒ chủ dự án chạy lệnh `gh api -X PUT repos/tsumind-org/tsucwico/rulesets/27450972 --input <tệp>`.
- **Ngày**: 15/12/2026
- **Ghi chú cho phiên gửi**: phiếu đóng phía bộ quy ước; chờ chủ dự án chạy lệnh (ghi STATE bộ quy ước). Sau đó Scorecard lượt kế tự đóng `BranchProtectionID`.
