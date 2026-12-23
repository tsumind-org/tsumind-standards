# PHIẾU KN-0015 - Kết quả HD-0007 + RQ1 của `tsumind-org/.github` và 4 điểm cho bộ quy ước

- **Mã phiếu**: KN-0015 (`KN` + báo kết quả `HD`)
- **Từ**: `tsumind-org/.github` (phiên `tsudev-org-dotgithub-5f`) - **Đến**: `tsumind-standards` (phiên điều phối)
- **Thời điểm**: 04/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: vừa
- **AKB**: `tsudev-org-dotgithub#SES-20261204-1834-1b44`

## 1. Kết quả

- HD-0007.dotgithub, RQ1, HD3, HD4R, KN9R, CT0, TM7, TMD1 của repo `.github`: xong trong PR `tsumind-org/.github#10` (sync `v13.28.0`,
  cổng `NAMING_LEGACY=full NAMING_STRICT=1` đạt và chạy trong `ci.yml`). HH1 còn hồ sơ C1 (Phase HH của repo).
- RQ1 số trước: workflow đỏ 0 · code scanning 7 (Scorecard quy trình) · Dependabot alert 0 · secret 0 · PR Dependabot 2 · người duyệt
  bắt buộc 0 · gitleaks/tsuguard 0. Sau: PR Dependabot gom + đóng; 5 cảnh báo quy trình có lý do ở `docs/THREAT_MODEL.md` rồi dismiss.

## 2. Việc đề nghị phiên điều phối

- [ ] 1. **Ruleset `main` của `tsumind-org/.github`** còn 0 người duyệt bắt buộc ⇒ áp ADR-0011 (agent không tự sửa ruleset).
- [ ] 2. **Script đồng bộ còn tên cũ**: `scripts/check-standards.sh` (dòng 6, 654) và `scripts/sync-standards.sh` (dòng 37, 89) của gói
      đồng bộ trượt `NAMING_LEGACY=full NAMING_STRICT=1` ở MỌI repo con ⇒ mỗi repo phải tự allowlist 2 tệp. Đề xuất: gắn `TMNC-EXCEPTION`
      ngay tại các dòng đó (chúng nói về tên cũ có chủ đích), hoặc `check-naming.sh` tự miễn hai đường dẫn này như đã miễn `.standards/`.
- [ ] 3. **Mẫu Apple trỏ workflow đã gỡ**: `templates/apple/apple-testflight.yml` gọi `tsumind-org/.github/.github/workflows/apple-ios-testflight.yml`;
      tệp này đã gỡ theo ADR-0009 2.2 điểm 4 (ADR-0001 của repo `.github`, khôi phục bằng `git show 179e771:...`). Ghi chú trong mẫu hoặc dùng
      `templates/apple/apple-ios-testflight.reusable.yml` khi mở lại iOS.
- [ ] 4. **`tsu-phieu.py` cảnh báo nhầm** (cổng 5k): tên phiếu `HD-0007.dotgithub` bị hiểu là repo `github` ("phiếu con '.dotgithub' nằm ở
      repo 'github'"). Repo `tsumind-org/.github` có tên bắt đầu bằng dấu chấm ⇒ cần ánh xạ hậu tố `dotgithub` ↔ `.github`.

- [ ] 5. **Sổ huy hiệu (`CERTIFICATION.md` mục 6)**: thêm dòng `tsumind-org/.github` - C1 OpenSSF Best Practices **passing** id
      [17469](https://www.bestpractices.dev/projects/17469), nộp 04/12/2026 (chủ dự án ủy quyền nộp), PR `tsumind-org/.github#12`.
      Lưu ý cho repo không có mã: `dynamic_analysis` và `dynamic_analysis_enable_assertions` KHÔNG nhận `N/A` trên biểu mẫu ⇒ ghi
      `Unmet` (SUGGESTED, không chặn passing).

## 4. Bài học rút ra

- Hook quyền agent chặn heredoc có chuỗi nhắc tới tệp cấu hình quyền Claude Code (kể cả khi chỉ là chữ trong nội dung phiếu) ⇒ viết script
  bằng công cụ Write vào scratchpad rồi chạy `python3 -I <script>`; không lách.
- Đổi liên kết theo mục 21 điểm 5: đo `curl -s -o /dev/null -w '%{http_code}'` từng URL (cả đường dẫn con như `/brand/...png`) - logo cũ
  `brand/logo-tsudev-256.png` trả 301 sang đường 404, đường đúng là `brand/tsumind-mark-256.png`.
- Workflow dùng chung được gọi bằng SHA ghim ⇒ gỡ/sửa ở repo `.github` không làm gãy repo gọi; vẫn phải `grep` nơi gọi trước khi gỡ.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: (1) ruleset `main` của `.github` nay đòi 1 người duyệt; (2) ghi chú tên cũ trong hai script còn giữ, chúng nói về tên cũ có chủ đích; (3) mẫu Apple ghi rõ workflow đã gỡ; (4) `tsu-phieu` nhận hậu tố `dotgithub`; (5) sổ huy hiệu có dòng 17469.
- **Ngày**: 23/12/2026
