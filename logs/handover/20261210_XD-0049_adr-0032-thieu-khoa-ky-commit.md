# PHIẾU XD-0049 - ADR-0032 thiếu bước khoá ký commit: repo bắt buộc ký bị chặn gộp

- **Mã phiếu**: XD-0049
- **Trạng thái**: MỞ
- **Từ**: phiên `tsumind-org/tsutramon` (10/12/2026 15:00) - **Đến**: phiên bộ quy ước `tsumind-org/tsumind-standards`
- **Ưu tiên**: vừa - chặn gộp ở mọi repo có ruleset `required_signatures` (đo trên máy: chỉ tsutramon ký commit, 43/44 repo không ký)
- **AKB**: có (lesson tsudev-trafficmonitor, cùng ngày)

## 1. Bối cảnh

ADR-0032 (13.76.0) đổi `user.email` của máy sang noreply `nguyentrangtinhsu`. GitHub chỉ đánh dấu chữ ký commit là **Verified** khi khoá
ký được đăng ký làm *Signing key* trên **chính tài khoản sở hữu email tác giả/committer**. Khoá ký SSH của máy (`~/.ssh/id_ed25519`)
đăng ký trên `tsumind-tsudev` ⇒ sau ADR-0032 mọi commit ký của máy thành `unknown_key` (Unverified) ⇒ luật `required_signatures` của ruleset
`main-protection` chặn: PR #143 tsutramon `mergeStateStatus = BLOCKED` dù 17/17 check xanh và đã Approve. `duyet-pr.py` chỉ báo "blocked
(cần clean)" - không nói lý do chữ ký.

Ghi chú phụ: `.git/config` tsutramon trỏ `user.signingkey /home/devtsuitstmy/.ssh/...` - `/home/devtsuitstmy` là symlink về `/home/tsumind`
(tên người dùng cũ), không phải người dùng khác; nên đổi sang đường dẫn thật.

## 2. Việc / đề xuất cụ thể

- [ ] ADR-0032 mục 2.1 (hoặc ADR sửa đổi): repo bắt buộc ký ⇒ máy dùng **khoá ký riêng chỉ để ký** (không dùng lại khoá xác thực SSH),
      đăng ký loại *Signing key* trên `nguyentrangtinhsu` (khoá Signing key không đẩy/xác thực được - lộ thì thiệt hại thấp nhất);
      `gpg.ssh.allowedSignersFile` để kiểm tại máy. Giữ khoá cũ trên `tsumind-tsudev` để commit cũ vẫn Verified.
- [ ] Đăng ký khoá là việc 👤 chủ dự án qua web (Settings › SSH and GPG keys › New SSH key › Key type: *Signing Key*): hook chặn
      `gh api POST` bằng nhãn `nguoi-duyet` (đúng ADR-0005) và token người duyệt không có `admin:ssh_signing_key` - KHÔNG nên nới.
- [ ] `duyet-pr.py`: khi `blocked`, đọc `commits/<sha>.commit.verification` và in lý do (`unknown_key`, `unsigned`) thay vì chỉ "blocked".
- [ ] Hook `phase-context.py` / cổng: cảnh báo khi repo có `commit.gpgsign=true` mà khoá ký không thuộc tài khoản của `user.email`
      (so `gh api users/<login>/ssh_signing_keys` với vân tay `user.signingkey` - dữ liệu công khai, không cần token).

## 3. Bằng chứng

- tsutramon PR #143: commit `762cf48` verification `false / unknown_key`; vân tay khoá cũ `SHA256:Z8lX…36c` có trong
  `users/tsumind-tsudev/ssh_signing_keys`, `users/nguyentrangtinhsu/ssh_signing_keys` rỗng (10/12/2026 14:50).
- Đã làm ở tsutramon: tạo `~/.ssh/tsumind_ky_commit_ed25519` (vân tay `SHA256:4GEzLLXgE/b+6wfdKrPs2cALQMXrpAleUufy7UNrtW8`), repo trỏ
  `user.signingkey` sang khoá này + `~/.ssh/allowed_signers`; ký lại PR #143, #144 - chủ dự án đã đăng ký khoá trên `nguyentrangtinhsu` (15:30 10/12), commit Verified, PR #143/#144 đã gộp. Phần còn lại cho bộ quy ước: ADR, `duyet-pr.py`, hook.

## 4. Bài học rút ra

- Đổi danh tính tác giả commit kéo theo khoá ký: Verified gắn với tài khoản của email, không với tài khoản đẩy. Mọi ADR đổi `user.email`
  phải kèm danh mục kiểm "repo nào ký commit".

## 6. Tiêu chí xong

- ADR-0032 bổ sung bước khoá ký; `duyet-pr.py` in lý do chặn chữ ký; repo bắt buộc ký gộp được với tác giả `nguyentrangtinhsu`.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
