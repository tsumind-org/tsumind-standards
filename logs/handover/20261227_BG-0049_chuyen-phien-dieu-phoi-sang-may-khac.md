# PHIẾU BG-0049 - Chuyển phiên điều phối bộ quy ước khỏi máy vp

- **Mã phiếu**: BG-0049
- **Trạng thái**: MỞ
- **Ngày**: 27/12/2026
- **Gửi từ**: phiên điều phối trên máy `vp`
- **Nhận**: phiên điều phối kế tiếp của `tsumind-org/tsumind-standards`, trên `dell` hoặc `lm`
- **Ưu tiên**: cao

## 1. Quyền ghi repo

- Một phiên khác trên `vp` báo: chủ dự án sắp khởi động lại máy, sau đó `vp` chỉ làm dự án UBND, hệ TsuMIND làm ở `dell` và `lm`.
- **Chưa có máy nhận.** ADR-0055 chỉ cho một máy ghi mỗi repo, nên chủ dự án phải chọn `dell` hoặc `lm`. Trước khi chọn, hai máy chỉ gửi phiếu, chưa sửa `STATE.md`, số phiên bản hay ADR.
- Chọn xong: máy nhận `fetch`, chạy `kiem-mot-may.py`, cập nhật `logs/STATE.md` theo mục 2 tới 4 rồi mới làm tiếp. Nội dung của `vp` đã lên GitHub hết.

## 2. Đã xong từ BG-0041

- `v13.171.0` tới `v13.173.0`: `LM-134`, `HD-0265`, `KN-0095`, mục 2 và 7 của `KN-0091`. `XD-0110` đã đóng.
- `v13.174.0` (#612, thẻ đã đẩy): kho khoá mã hoá `tsu-kho`, ADR-0060. Chủ dự án xác nhận đích danh việc mở rào 2 của ADR-0024.
- Trên `vp`: kho đã cài, 26 mục, `tsu-kho kiem` 0 lỗi, OneDrive báo đã đồng bộ. Lịch sao lưu và bộ canh khoá ký đang chạy.

## 3. Việc còn lại, theo thứ tự

- [ ] PR #614 (`CLAUDE.md` nhập `AGENTS.md`) và #613 (`KN-0099`) của `lm`: xem số đo rồi quyết. `lm` báo chủ dự án đã đồng ý bỏ tầng owner; xác nhận với chủ dự án trước khi sửa `PROJECTS_LAYOUT.md` mục 6 và ADR liên quan.
      Ý chính của `tsumind-org/AGENTS.md` trên `vp` đã ghi ở phiếu kênh #5. Chưa gỡ tệp nào.
- [ ] PR #608 (`KN-0097`, cấu hình Claude Code và tmux): chưa đọc.
- [ ] `tsu-kho` trên `lm`, `dell`: phiếu kênh #7. Khoá công khai của máy phải được chủ dự án xác nhận rồi mới `them-may`; xong thì `cat-lai` ở `vp`, vì hiện chỉ `vp` và khoá khôi phục mở được 26 mục.
- [ ] `KN-0091` mục 4: đề xuất không làm hook `PreCompact`, ghi lý do. Mục 8: `lm` báo đã xong (nuicam3d #161).
- [ ] Bài học ở phiếu kênh #6: `tsu-phieu chinh-thuc` giữ phần sau dấu `·`; `SYNC` mục 3.1 nhắc loại `.standards/**` khỏi bộ chạy test.
- [ ] `tsu-phieu moi --tao` chạy trong worktree lại tạo tệp ở thư mục repo chính (gặp khi tạo phiếu này).
- [ ] Phần chưa đánh dấu ở mục 2 của `BG-0041`: đo lại rồi làm tiếp.
- [ ] Đóng phiếu kênh #1 và #5 khi xong.

## 4. Chờ chủ dự án

- Chọn máy giữ quyền ghi repo này (mục 1).
- Cất khoá khôi phục ra ngoài máy và diễn tập mở thử lần đầu. Chưa có bản ngoài máy thì hỏng ổ là không mở được kho.
- Dọn thùng rác OneDrive trên web; áp lại bộ hook và mẫu quyền trên `vp` (chủ dự án tự chạy, `SECURITY_BASELINE.md` mục 12.9).
- `KN-0091` mục 3: thứ tự nền tảng và tên miền trò chơi.
- Hạn mức Actions của `tsumind-infra`: PR #46, #47, #48, #49.
- Mục 3 của `BG-0041`.

## 5. Cảnh báo

- `vp` khởi động lại thì lịch sao lưu chỉ chạy khi WSL được mở.
- Khoá, chìa kho Bitwarden và khoá máy của `vp` ở lại `vp`, không chép sang máy khác. Mỗi máy có khoá riêng.
- Symlink ở đường dẫn cũ trên `vp` giữ tới khoảng 27/01/2027.
- Repo UBND, app-la-ban, app-lich, lotus-share do phiên khác giữ: chỉ gửi phiếu.

## 6. Kết quả xử lý (agent nhận điền)

-
