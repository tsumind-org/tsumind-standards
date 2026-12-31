# PHIẾU ĐIỀU PHỐI - Sổ đăng ký định danh toàn hệ (phiếu cha, Phase ID1)

- **Mã phiếu**: DP-0001
- **Từ**: tsumind-standards (phiên điều phối) - **Đến**: 32 repo trên máy (phiếu con `DP-0001.<repo>`)
- **Thời điểm**: 22:05 03/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa - khuôn mới bắt buộc cho phiếu đặt ngày từ 04/12/2026; mỗi repo sync `13.15.0` trong 7 ngày (hạn 10/12/2026)
- **AKB**: xem SES của Phase ID1

## 1. Bối cảnh

Chủ dự án yêu cầu quy ước đặt tên/mã chuyên nghiệp chống trùng sau sự cố `HD7`. Quyết định + số liệu rà: ADR-0017. Đây là mã đầu tiên
cấp bằng `tsu-phieu` (sổ máy `~/.local/share/tsumind/so-phieu.tsv`).

## 2. Việc

- [x] ADR-0017, `NAMING_CONVENTION.md` mục 19, `AGENT_PROTOCOL.md` 4.2 + 7.2, mẫu phiếu, `tsu-phieu.py` + 48 ca test, cổng 5k.
- [x] Phát 32 phiếu con (danh sách + đo ban đầu: `logs/ID1_TRACKER.md`). Không phát: kho gói (`homebrew-tap`, `linux-packages`,
      `scoop-bucket`), `tsudev-org-dotgithub`, `tsumind-infra`, `tsusync` (ngừng), worktree (`*-mh1`, `*-pro3`, `ubnd-app-tong`) - như UT1;
      cổng 5k vẫn chạy ở các repo đó khi sync.
- [ ] Theo dõi "Kết quả" của 32 phiếu con; quá 7 ngày chưa sync ⇒ nhắc phiên repo.
- [ ] Dọn phiếu đóng của chính bộ quy ước (`tsu-phieu don --kiem` 03/12: 4 phiếu tháng 8) sau khi gộp bản 13.15.0.

## 3. Bằng chứng

- `python3 -I scripts/test-tsu-phieu.py` ⇒ 48 ca đạt; `./scripts/check-standards.sh` ⇒ 5k ĐẠT trên 32/32 repo nhận (đo 03/12, không TRƯỢT).

## 4. Bài học rút ra

- Mã dùng để gọi nhau cần nơi cấp có khoá + đối chiếu đĩa; sổ mất vẫn dựng lại được nhờ đối chiếu.
- Đổi khuôn sao cho khác cú pháp với khuôn cũ ⇒ không phải đổi tên dữ liệu lịch sử.

## 5. Kết quả

<!-- Điền khi 32 phiếu con đóng. -->

31/12/2026, đo tệp phiếu trên máy `dell`: thấy 25 phiếu con, 10 còn MỞ: `tsumind-nuicam3d`, `quansu-xanuicam`, `ubnd-ap-an-hoa`, `ubnd-ttpvhcc-qr`, `b4djl1h-cmdb`,
`mieubathuong`, `sumy-wedding`, `lotus-share`, `tsucontact`, `ubnd-app`. Các repo của hệ điền kết quả ở lần đồng bộ tới.
