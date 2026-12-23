# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bổ sung sổ tay dựng máy (MACHINE_REBUILD.md) từ lần dựng lại môi trường ubnd 22/12/2026

- **Mã phiếu**: KN-0071
- **Từ**: ubnd (`xanuicam/ubnd`, phiên khôi phục sau cài lại máy 22/12) - **Đến**: tsumind-standards
- **Thời điểm**: 19:00 22/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.121.0`)
- **Ưu tiên / hạn**: cao (máy Windows thứ hai đang được dựng theo hướng dẫn tạm `~/projects/HUONG_DAN_MAY_MOI_UBND.md`)
- **AKB**: ubnd `LES-20261222-1638-13ba` (Playwright Ubuntu 26.04), `ISS-20261222-1700-90fe` (DNS runner)

## 1. Bối cảnh

Sau bước 1-13 của `docs/MACHINE_REBUILD.md`, repo `ubnd` vẫn KHÔNG chạy được: thiếu toolchain, runner CI không đăng ký được, job CI đỏ.
Phiên ubnd dựng lại trong ngày 22/12 và gặp 7 bẫy chưa có trong sổ tay. `cai-may.sh --kiem` (tmux, công cụ terminal) đạt `20 đủ` - phần đó
đã chuẩn; thiếu là tầng "toolchain dự án + cấu hình mạng/git của máy". Chủ dự án yêu cầu đưa toàn bộ cấu hình chuyên nghiệp vào bộ quy ước.

## 2. Việc / đề xuất cụ thể

Thêm vào `MACHINE_REBUILD.md` (mục 14 hoặc mục mới "Toolchain và cấu hình máy sau bước 13"), có dòng **Xong khi** cho từng điểm:

1. **DNS cố định**: `/etc/wsl.conf` `[network] generateResolvConf = false` + `/etc/resolv.conf` tệp thật `1.1.1.1`/`8.8.8.8` (như máy cũ).
   DNS mặc định WSL mới `10.255.255.254` thuộc dải riêng ⇒ tường lửa chặn dải riêng (runner tự đặt) làm hỏng DNS im lặng:
   `Resource temporarily unavailable (api.github.com:443)`. Kiểm: `sudo runuser -u <tài khoản dịch vụ> -- getent hosts api.github.com`.
2. **Cài lại gói apt theo bản lưu máy cũ**: so `~/.local/share/tsumind/he-thong/apt-manual.txt` + `dpkg-selections.txt` với `dpkg-query` máy mới
   TRƯỚC khi bật dịch vụ. Lần này sót `gh` (máy cũ cài bằng apt) ⇒ runner chạy với `ProtectHome=yes` không thấy `~/.local/bin/gh` ⇒ CI đỏ mã 127.
   Quy tắc: công cụ mà dịch vụ hệ thống (runner, timer) gọi PHẢI ở `/usr/bin` (apt), không chỉ ở `~/.local/bin`.
3. **apt chưa xong dù màn hình ngừng in**: kiểm `pgrep -x apt-get` rỗng và `End-Date` mới trong `/var/log/apt/history.log` trước khi kết luận.
   `kill -0 <pid root>` từ người dùng thường trả lỗi EPERM ⇒ vòng chờ thoát sớm; dùng `pgrep`.
4. **Node.js**: Node Windows lọt PATH (`/mnt/c/Program Files/nodejs/npm`) ⇒ `node: not found` trong WSL. Chuẩn hoá: Node di động
   `~/.local/opt/node-vX-linux-x64` + symlink `~/.local/bin`, kiểm `SHASUMS256.txt`; repo cần bản khác (vd `ubnd-ttpvhcc-qr` Node 24) đặt song song,
   gọi qua PATH tạm. Cân nhắc ghi phiên bản chuẩn vào `LANGUAGE_SELECTION.md`.
5. **Playwright trên Ubuntu 26.04**: `PLAYWRIGHT_HOST_PLATFORM_OVERRIDE=ubuntu24.04-x64 npx playwright install chromium-headless-shell` + apt
   `libnss3 libnspr4 libasound2t64`; kiểm `ldd ... | grep 'not found'` rỗng.
6. **Ký commit đặt TOÀN CỤC**: sau clone lại, cấu hình git cục bộ của repo mất ⇒ ký SSH (`gpg.format ssh`, `user.signingkey`,
   `commit.gpgsign true`, `gpg.ssh.allowedSignersFile`) và danh tính (HD-0243) đặt trong `~/.gitconfig`; repo không đặt `user.*` riêng.
7. **sudo từ agent**: mọi bước sudo gom một script + tệp `.log` không chứa bí mật, chủ dự án chạy trong tab Ubuntu riêng; nhắc dùng đường dẫn tuyệt đối
   (chủ dự án gõ `scripts/...` ở `~` ⇒ `No such file or directory`). Mã đăng ký runner lấy qua `gh api ... registration-token` đưa thẳng vào ống dẫn.
8. (Gợi ý) Một script kiểm `kiem-may.sh --toolchain` in bảng OK/THIẾU cho: DNS, gói apt so bản lưu, Node, `gh` ở `/usr/bin`, Chromium, ký git, tên
   máy điều phối duy nhất - để mọi máy mới tự kiểm thay vì dò bằng tay.

## 3. Bằng chứng

Phiên ubnd 22/12/2026: nhật ký `~/projects/ubnd-buoc2b.log`, `~/projects/ubnd-buoc2c.log` (chmod 600, không bí mật); run CI 50779362903 (`gh: command
not found`, mã 127), run kiểm an toàn 51028426795 lần 2; script mẫu `~/projects/ubnd-dung-lai-buoc{1,2,2b,2c,3}*.sh`; hướng dẫn tạm cho máy thứ hai
`~/projects/HUONG_DAN_MAY_MOI_UBND.md` (v1.2.0) - có thể dùng làm nguồn khi viết lại thành mục chung.

## 4. Bài học rút ra

Sổ tay dựng máy dừng ở "máy và repo đã về"; tầng toolchain/dịch vụ của từng dự án mới là nơi tốn thời gian nhất và lỗi im lặng nhất. Bản lưu
`he-thong/` (apt-manual, dpkg-selections, wsl.conf) có sẵn đủ thông tin để tránh cả 7 bẫy - chỉ thiếu bước bắt buộc đối chiếu nó.

## 6. Tiêu chí xong

`MACHINE_REBUILD.md` có đủ 7 điểm (kèm Xong khi), phát hành bản bộ quy ước mới; (tuỳ chọn) script kiểm toolchain có test.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `MACHINE_REBUILD.md` mục 18 (đủ 7 điểm, có Xong khi) và `scripts/kiem-may.sh` (điểm 8).
- **Ngày**: 23/12/2026
- **Ghi chú cho phiên gửi**: script không kiểm Playwright, tên máy điều phối và việc cần sudo; ba thứ đó vẫn kiểm tay.
