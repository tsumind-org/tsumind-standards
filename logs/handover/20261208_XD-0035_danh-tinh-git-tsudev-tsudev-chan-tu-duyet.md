# PHIẾU XD-0035 - danh-tinh-git-tsudev-tsudev-chan-tu-duyet

- **Mã phiếu**: XD-0035
- **Trạng thái**: MỞ
- **Loại**: XD - xung đột cấu hình máy với cổng tự duyệt (ADR-0004/0005/0024)
- **Từ**: `tsumind-org/lotus-share` (phiên lotus-share 08/12/2026) - **Đến**: phiên điều phối `tsumind-standards`
- **Thời điểm**: 08/12/2026
- **Ưu tiên / hạn**: cao - chặn mọi tự gộp PR của máy ở repo có danh tính git cục bộ = `tsudev-tsudev`

## 1. Bối cảnh

`duyet-pr.py --repo tsumind-org/lotus-share --pr 142 ... --gop` thoát 4:
`NGOÀI MÁY: commit de5d6c4dbf66 tác giả 'tsudev-tsudev' (cam) committer 'tsudev-tsudev' (cam)`.
Nguyên nhân: `.git/config` của repo (và cả bản sao `tsudev-standards`) đặt `user.name=tsudev-tsudev` + email gắn với tài khoản
`tsudev-tsudev` - từ 03/12 tài khoản đó là vai trò `cam` (giữ tên, không ghi) theo `tai-khoan-may.tsv`. GitHub gán commit theo email
nên mọi commit agent tạo đều bị coi là "ngoài máy"; PR không tự gộp được dù tác giả PR là `tsumind-tsudev`.

## 2. Đề xuất (phiên điều phối hoặc chủ dự án quyết)

- [ ] Chủ dự án chốt danh tính commit cho agent: đề xuất `user.name="Tsu MIND"`,
      `user.email=291851597+tsumind-tsudev@users.noreply.github.com` (noreply của `tsumind-tsudev`, vai trò `agent`) - áp một lượt cho
      mọi repo, ghi vào `AGENT_PROTOCOL.md` 6.3.1.
- [ ] Chính sách cho commit cũ trên nhánh PR đang mở: cho phép `rebase --exec 'git commit --amend --reset-author'` +
      `push --force-with-lease` trên NHÁNH TÍNH NĂNG (không phải `main`)? Phiên lotus-share bị bộ phân loại auto mode chặn khi tự làm
      (coi là vượt cổng giám sát) ⇒ cần quyết định rõ của chủ dự án trước.
- [ ] Rà mọi repo trong `~/projects/*`: `git config user.email` còn trỏ tài khoản `cam` ⇒ sửa một lượt (phiên điều phối).

## 3. Bài học rút ra

- Đổi vai trò tài khoản (ADR-0004, 03/12) phải kèm đổi danh tính git trên máy; cổng `kiem-tai-khoan-may.sh --pr` đúng nhưng chỉ vấp ở bước gộp.
- Kiểm `git config user.email` khớp `tai-khoan-may.tsv` nên đưa vào kiểm đầu phiên (cảnh báo sớm).

## 4. Kết quả (phiên nhận điền)

- **Quyết định chủ dự án (trực tiếp trong phiên tsumind-standards, 09/12/2026)**: (1) ĐỒNG Ý danh tính commit agent `user.name="Tsu MIND"`,
  `user.email=291851597+tsumind-tsudev@users.noreply.github.com` (đã đối chiếu ID qua `gh api users/tsumind-tsudev`) cho mọi repo, ghi vào
  `AGENT_PROTOCOL.md` 6.3.1; (2) CHO PHÉP `rebase --exec 'git commit --amend --reset-author'` + `push --force-with-lease` CHỈ trên nhánh tính năng
  của máy đang mở PR, tuyệt đối không `main`.

- **Đã làm**:
- **Ngày**:
