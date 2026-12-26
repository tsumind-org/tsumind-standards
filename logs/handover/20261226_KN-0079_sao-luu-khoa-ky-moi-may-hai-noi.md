# PHIẾU KN-0079 - sao-luu-khoa-ky-moi-may-hai-noi

- **Mã phiếu**: KN-0079
- **Trạng thái**: ĐANG XỬ LÝ - phần A xong ở `v13.164.0`; còn việc trên máy `lm`, `dell` và của chủ dự án
- **Ngày**: 26/12/2026
- **Gửi từ**: `TsuGameLabs/tsumind-game-kit`, máy `lm`
- **Nhận**: phiên `tsumind-org/tsumind-standards` (máy đang giữ repo; 26/12/2026 là `vp`) + phiên hạ tầng trên máy DELL (phần B)
- **Ưu tiên**: cao - khoá ký APK tạo trên LM hiện chỉ có 1 bản
- **Nguồn quyết định**: chủ dự án ở phiên game-kit 26/12/2026 giao chọn phương án "chuyên nghiệp, mạnh nhất" và yêu cầu bổ sung bộ quy ước
  để mọi agent phải tuân thủ. Theo AGENT_PROTOCOL 7.2 điểm 2a: câu này chỉ là thông tin; phiên nhận tự xác nhận với chủ dự án khi cần.

## 1. Bối cảnh

- Sao lưu tự động của hệ chạy MỘT CHIỀU DELL -> LM (ADR-0040: restic append-only, `~/.config/tsumind` mỗi 2 giờ). Máy LM không có
  chiều ngược lại. Khoá ký APK tạo trên LM (`lat-manh-ghep`, `luyen-go-phim`, sắp thêm 3 game) vì thế chỉ có một bản, trừ khi chủ dự án đã
  tự đính kèm vào Bitwarden. Trái `SECURITY_BASELINE.md` mục 12.3 (khoá ký MUST có bản sao lưu mã hoá ngoài máy) và ADR-0042 điểm 9.
- `SECURITY_BASELINE.md` dòng ~768 cấm đưa khoá ký phát hành lên kho Secrets Manager, nên `tsu-kv` không dùng được cho việc này.
- Agent bị chặn đọc `~/.config/tsumind/**` (cả `find`/`du`), đúng chủ ý: nên sao lưu phải do chủ dự án cài một lần, sau đó timer chạy.

## 2. Đã làm ở game-kit (bằng chứng)

PR `TsuGameLabs/tsumind-game-kit#40`: `tools/sao-luu-khoa-ky.sh`.

- Gói `~/.config/tsumind` (tar tất định, trừ khoá giải mã) -> `age` X25519 tới khoá CÔNG KHAI `khoa-ky/sao-luu-ngoai-may.pub`
  -> `~/sao-luu/khoa-ky/config-tsumind-<may>-<UTC>-<sha8>.tar.age` (700/600), giải mã thử bằng so mã băm (không ghi bản rõ), bỏ qua khi
  không đổi, giữ 60 bản, `SHA256SUMS.txt`, trạng thái ở `~/.local/state/tsumind/sao-luu-khoa-ky.trang-thai` (chỉ siêu dữ liệu).
- Timer systemd người dùng: mỗi giờ (`Persistent`) + `.path` chạy ngay khi `ky-apk/` đổi. `--kiem` mã 0 khi lượt cuối đạt <= 26 giờ.
- `age` cài không cần sudo: `apt-get download age` (gói Ubuntu đã ký, mã băm khớp chỉ mục) + `dpkg -x` -> `~/.local/bin`.
- Chạy thử trong HOME giả: mã hoá, không đổi thì bỏ qua, đổi thì bản mới, khôi phục đủ tệp, khoá giải mã không lọt vào gói.

## 3. Đề xuất bổ sung bộ quy ước (phần A - phiên tsumind-standards)

Đề xuất `MUST` mới (SECURITY_BASELINE mục 12.3 hoặc mục 12.13, kèm ADR):

1. **Mọi máy** giữ khoá ký hoặc token (`~/.config/tsumind`) có sao lưu MÃ HOÁ tự động, không chỉ máy chính. Nhãn máy nào cũng áp.
2. **Hai nơi ngoài máy tối thiểu** cho mỗi khoá ký: (a) Bitwarden (khoá giải mã sao lưu + bản `.age` mới nhất), (b) một máy khác của hệ kéo
   về theo lịch. Thêm (c) bản giấy của khoá giải mã. Khoá giải mã MUST NOT chỉ nằm trên máy được sao lưu.
3. **Mã hoá theo khoá công khai** (`age -R`), không theo mật khẩu: máy tự chạy mà không ai phải gõ; khoá giải mã chỉ dùng khi khôi phục.
4. **Kéo, không đẩy, không hai chiều**: máy nhận kéo thư mục `.age` qua SSH khoá riêng có `command=`/`restrict` chỉ đọc thư mục đó; cấm
   Syncthing/rsync hai chiều (ADR-0040 điểm 1). Bản `.age` không đặt lên GitHub hay dịch vụ công cộng.
5. **Agent không chạy** công cụ đọc `~/.config/tsumind`; chỉ chạy `--kiem` (siêu dữ liệu). Tạo khoá ký mới MUST cài sao lưu trước
   (công cụ tạo khoá tự gọi sao lưu ngay sau khi tạo).
6. **Kiểm**: `--kiem` vào `trang-thai-sao-luu --ngan`; trượt > 26 giờ báo chủ dự án; diễn tập khôi phục hằng tháng (`--khoi-phuc` vào thư
   mục trống, so tệp) như ADR-0034 3.5.
7. Đưa `tools/sao-luu-khoa-ky.sh` của game-kit lên `scripts/sao-luu/` của bộ quy ước (dùng chung cho mọi repo/máy) rồi game-kit gọi bản đó.
8. Nâng PQ sau: `age` >= 1.3 có người nhận lai ML-KEM-768 + X25519 (chống "thu trước, giải sau"); Ubuntu 24.04 mới có 1.1.1.

## 4. Việc trên máy DELL (phần B - phiên hạ tầng DELL)

1. Tạo cặp khoá SSH riêng `~/.ssh/keo-khoa-ky-lm` (ed25519), gửi khoá công khai cho chủ dự án/phiên LM.
2. Trên LM (chủ dự án thêm vào `~/.ssh/authorized_keys` của `tsudev`):
   `restrict,command="rrsync -ro ~/sao-luu/khoa-ky" ssh-ed25519 AAAA... keo-khoa-ky-dell` (chỉ đọc, chỉ thư mục đó; LM có sshd + Tailscale).
3. Timer trên DELL mỗi 6 giờ: `rsync -a --ignore-existing -e "ssh -i ~/.ssh/keo-khoa-ky-lm" lm-tsumind:/ ~/sao-luu/khoa-ky-lm/` (700), rồi
   `sha256sum -c SHA256SUMS.txt`; trượt > 26 giờ báo. Không xoá bản cũ phía DELL (chỉ thêm).
4. Đối xứng (tuỳ chủ dự án): DELL cũng chạy `sao-luu-khoa-ky.sh` cho khoá của DELL, LM kéo về; hiện DELL đã có restic -> LM nên ưu tiên thấp.
5. Ghi chú: Tailscale báo `desktop-b81lcku` offline từ 22/12/2026 - kiểm lại kết nối trước khi làm.

## 5. Việc của chủ dự án (gom một khối)

```bash
cd ~/projects/TsuGameLabs/tsumind-game-kit
bash tools/sao-luu-khoa-ky.sh --cai-dat     # rồi: Bitwarden đính kèm khoá giải mã + bản .age; chép khoá giải mã ra giấy
```

## 6. Bài học

- Sao lưu "một chiều về LM" bảo vệ máy chính nhưng để hở chính LM khi LM cũng sinh khoá. Kiểm kê khoá theo **nơi tạo**, không theo vai trò máy.
- Rào "agent không đọc vùng khoá" đúng: công cụ sao lưu phải do chủ dự án cài, sau đó tự chạy; agent chỉ đọc trạng thái.

## 7. Tiêu chí xong

- [x] Quy tắc mục 3 vào bộ quy ước (ADR + SECURITY_BASELINE), công cụ ở `scripts/sao-luu/`.
- [ ] LM: `sao-luu-khoa-ky.sh --kiem` mã 0; khoá giải mã và bản `.age` ở hai nơi khác nhau ngoài máy (khoá giải mã ở Bitwarden cá nhân và bản giấy, ADR-0058 mục 5).
- [ ] DELL kéo được, `sha256sum -c` đạt; diễn tập khôi phục một lần.

## Kết quả

- Quy tắc: `SECURITY_BASELINE.md` 12.12 điểm 5 tới 8 (`v13.163.0`). Công cụ: `scripts/sao-luu/sao-luu-khoa-ky.sh` kèm bộ thử (`v13.164.0`); không thêm ADR vì không đổi quyết định cũ.
- Khác bản game-kit: lịch gọi bản cài ở `~/.local/bin` nên dời repo không làm dừng sao lưu; chỉ dọn bản cũ của chính máy đó.
- Còn: game-kit chuyển sang gọi bản này (phiếu `LO-0077` ở repo đó, bản cũ có bốn lỗi báo đạt nhầm); cặp khoá SSH kéo bản `.age` từ `lm` về `dell`; chủ dự án cất khoá giải mã; `age` >= 1.3 khi Ubuntu có.
