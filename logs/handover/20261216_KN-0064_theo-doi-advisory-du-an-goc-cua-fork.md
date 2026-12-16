# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Repo fork phải có nguồn cấp advisory của dự án gốc theo lịch

- **Mã phiếu**: KN-0064
- **Từ**: tsumind-org/tsufiles (phiên agent 16/12/2026, Phase SEC-UP, phiếu HD-0221) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 16/12/2026
- **Trạng thái**: ĐÓNG (16/12/2026, `v13.100.0`)
- **Ưu tiên / hạn**: cao - mọi repo fork/hard fork của hệ
- **AKB**: ISS-20261216-1506-c3e4 (tsufiles), LES-20261216-1525-0dad (tsufiles)

## 1. Bối cảnh

TsuFiles là hard fork (ADR-0002 repo tsufiles). ADR ghi "bản vá bảo mật của upstream được theo dõi và chép thủ công" nhưng không có
bước hay lịch nào nhắc. Dự án gốc công bố 3 advisory vá ở bản 2.5.0 ngày 16/11/2026 (một mức cao: Setup nâng quyền xoá xuyên junction);
phải tới 16/12/2026, khi soạn advisory cho lỗi của chính mình, phiên agent mới phát hiện. Mọi bản TsuFiles phát hành trong tháng đó
còn lỗi đã công khai.

## 2. Việc / đề xuất cụ thể

- [x] Bộ quy ước (vd. `GIT_WORKFLOW.md` hoặc `SECURITY_BASELINE.md` mục chuỗi cung ứng): repo fork/hard fork `MUST` có workflow theo
      lịch (>= 1 lần/tuần) đọc `GET /repos/<gốc>/security-advisories?state=published` + `releases/latest` của dự án gốc, so với danh sách
      đã xử lý trong repo, có mục mới thì mở issue (job chỉ đọc + `issues: write`, không ghi repo).
- [x] Mẫu tham khảo: tsufiles `.github/workflows/advisory-goc.yml` + `tools/kiem-advisory-goc.py` + `docs/upstream-advisories.json` (PR #352).
- [x] Danh sách repo fork cần áp (phiên điều phối rà): các repo có `.standards-upstream` hoặc ADR "fork".

## 3. Bằng chứng

- tsufiles PR #350 (Setup), #351 (bộ đọc tệp), #352 (workflow); `docs/PLAN.md` Phase SEC-UP; phiếu `logs/handover/20261216_HD-0221_*.md`.
- Advisory gốc: GHSA-x2fp-2ch7-5fvx (cao), GHSA-vq2m-qq38-mxx3, GHSA-vcp3-99h4-v3wx (công bố 16/11/2026).

## 4. Bài học rút ra

- "Theo dõi thủ công" không có bước cụ thể = không theo dõi. Nguồn cấp phải tự chạy và tự mở việc.
- Theo dõi cả bản phát hành mới của gốc, không chỉ advisory: dự án gốc vá cả lỗi cùng lớp không kèm advisory (vd. DLL planting khi
  Setup nâng quyền, chèn chỉ thị vào danh sách concat FFmpeg).
- Trước khi công bố advisory cho lỗi của mình, đối chiếu advisory của dự án gốc: lỗi cùng lớp thường đi thành chùm.
- Chép bản vá: script đổi tên nội dung có thể không đổi đường dẫn `a/src/<TênCũ>.` trong patch - kiểm `git apply --check` trước.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng (phiếu KN).

## 6. Tiêu chí xong

- Bộ quy ước có điều khoản + mẫu workflow; repo fork đã áp hoặc có phiếu con.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `SECURITY_BASELINE.md` v3.30.0 mục 5 (`MUST`, kèm 4 bài học của phiếu); mẫu `templates/advisory-goc/` tổng quát hoá từ PR #352
  (`goc` + `theo_ban` nằm trong danh sách, mã thoát 0/3/2 theo `GIT_WORKFLOW.md` 4.8, lọc @mention/Markdown, URL dựng từ `goc`, kiểm khuôn
  GHSA/thẻ bản); kiểm thử `scripts/test-kiem-advisory-goc.py` (14 ca) chạy trong CI. Rà fork: `tsufiles` đã áp; phiếu con HD-0222 `lotus-share`
  (LocalSend, 10 advisory, 6 công bố 11-14/12) và HD-0223 `tsutramon` (TrafficMonitor, 0 advisory). `tsulink` chỉ dùng lại thiết kế giao thức,
  không phải fork mã - không áp.
- **Ngày**: 16/12/2026
- **Ghi chú cho phiên gửi**: rà độc lập bắt lỗi thiếu `pipefail` trong workflow #352 (job xanh với danh sách rỗng giả khi `gh api` lỗi) - đã sửa ở mẫu, gửi phiếu LO-0046 cho tsufiles. tsufiles không bắt buộc đổi sang mẫu chung; khi tiện có thể thêm `"goc"` vào danh sách để dùng chung script.
