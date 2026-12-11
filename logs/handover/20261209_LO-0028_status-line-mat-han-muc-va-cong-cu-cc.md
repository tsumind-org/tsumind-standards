# PHIẾU LO-0028 - Status line mất hạn mức tài khoản, công cụ `cc` chưa có bản gốc

- **Mã phiếu**: LO-0028
- **Từ**: tsuscan (agent-scan) - **Đến**: tsumind-standards
- **Thời điểm**: 23:25 09/12/2026
- **Trạng thái**: ĐÃ XONG (chờ chủ dự án chạy cai-may.sh)
- **Ưu tiên / hạn**: vừa - chủ dự án hỏi trực tiếp 09/12/2026
- **AKB**: LES-20261127-2017-9730 (cơ chế gốc)

## 1. Bối cảnh

Chủ dự án báo status line không còn hiện hạn mức 5 giờ/tuần, và hỏi cấu hình terminal đã đủ trong bộ quy ước để dựng máy khác chưa.

**Nguyên nhân**: bản gốc `scripts/agent-hooks/statusline.py` có từ 26/11 (`7906541`), trước tính năng hạn mức 27/11 (phiếu CC1). Phần hiện
hạn mức chưa từng vào repo, chỉ có trên bản đã cài. Ngày 05/12 bản đã cài bị thay bằng bản gốc (khớp lệnh `install -m 755
scripts/agent-hooks/*.py` trong README; không có nhật ký lệnh để khẳng định). Chưa tìm thấy bản sao nào của bản có hạn mức.

## 2. Việc / đề xuất cụ thể

- [x] Thay `statusline.py`, thêm `test-statusline.py` (18 ca, dữ liệu giả) từ `~/.local/share/tsumind/de-xuat-statusline/`. Dòng 1: mô hình,
  effort, repo@nhánh, ctx; dòng 2: số tài khoản, hạn mức CÒN LẠI 5 giờ + tuần, giờ reset. Không in email.
- [x] Thêm test vào khối "Cài đặt" của `scripts/agent-hooks/README.md` và CI.
- [x] Đưa `ccx`, `cc-ls` (hiện chỉ thấy ở `~/.local/bin`) vào `scripts/terminal/`. TRƯỚC khi đưa: bỏ danh sách email ghi cứng trong `ccx` (dữ
  liệu cá nhân), để trống khi chưa có `accounts.list`.
- [x] Sửa tên lệnh: `AGENT_PROTOCOL.md` 4.4 ghi `cc`, máy cài là `ccx`; `cc` trỏ `/usr/bin/cc` (trình biên dịch C). Trợ giúp trong hai script
  cũng ghi `cc`.
- [x] `ccx add` giữ dấu chấm trong tên profile, còn chỗ đọc danh sách thì bỏ dấu chấm ⇒ email có dấu chấm tạo thư mục lệch tên.
- [x] tmux `status-right`: thêm `#(python3 ~/.claude/hooks/statusline.py --tmux)` để thấy hạn mức mọi tài khoản ở mọi phiên; tăng
  `status-right-length` (đang 80); thêm ca vào `test-tmux.sh`. **Chủ dự án đã đồng ý 09/12/2026** (cho agent chọn phương án tối ưu cho các mục trong phiếu).
- [x] Một script cài + `--kiem` cho máy mới (hook, tmux, `da`, `nang`, `can-xem`, `ccx`), báo tệp đã cài lệch bản gốc TRƯỚC khi đè.

## 3. Bằng chứng

- Cache `~/.cache/tsudev/cc-usage/default.json` ghi lần cuối `11:33:20 05/12/2026`.
- `~/.claude/hooks.bak-20261205-113541/statusline.py` có mtime `11:33:24` cùng ngày, nội dung trùng bản đang cài, không có `rate_limits`.
- `git log --all -S'rate_limits' -- scripts` không có kết quả; `statusline.py` chỉ có một commit.
- `tmux.conf` và `statusline.py` đã cài trùng nội dung với bản gốc.
- Bản gốc chỉ nhận `effort` dạng chuỗi; tài liệu Claude Code nay ghi `effort.level`.
- `rate_limits` vẫn có trong tài liệu https://code.claude.com/docs/en/statusline (Pro/Max/Ultra, sau phản hồi đầu tiên).

## 4. Bài học rút ra

- Sửa bản đã cài mà không sửa bản gốc thì lần cài sau xoá mất, không báo. Trình cài cần so bản đang cài với bản gốc trước khi đè.

## 5. Giới hạn đã biết của bản đề xuất

- Mới chạy với dữ liệu giả, chưa chạy trong Claude Code thật.
- Cache tách theo profile. Dùng `/login` đổi tài khoản trong profile mặc định thì các tài khoản dùng chung `default.json`; muốn tách số liệu
  phải mở bằng `ccx <số>`.

## 6. Tiêu chí xong

- Status line thật hiện hạn mức; cache có `ts` mới; cài lại từ repo không mất; máy mới dựng được chỉ từ repo.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.86.0` - đủ 7 mục: `statusline.py` + `test-statusline.py` (18 ca, vào CI); `ccx`/`cc-ls` vào `scripts/terminal/` (bỏ email ghi cứng, danh sách bắt đầu trống); `AGENT_PROTOCOL.md` 4.4 + `AGENTS.md` đổi `cc` thành `ccx`; `ccx add` bỏ dấu chấm cho khớp chỗ đọc; `tmux.conf` thêm `statusline.py --tmux` + độ dài 200 + 2 ca `test-tmux.sh` (19 ca); `cai-may.sh` (`--kiem`, báo LỆCH trước khi đè, `--de` sao lưu) + `test-cai-may.sh` (16 ca).
- **Ngày**: 11/12/2026
- **Ghi chú cho phiên gửi**: 👤 chủ dự án chạy `bash scripts/terminal/cai-may.sh --kiem` rồi `--de` (agent bị chặn ghi thư mục hook). `--kiem` đã thấy trên máy này: `statusline.py`, `nang`, `ccx`, `cc-ls`, `tmux.conf` LỆCH bản gốc. Cấu hình `statusLine` của Claude Code phải trỏ tới `statusline.py` (mẫu ở README agent-hooks). Chưa chạy trong Claude Code thật; tên thư mục cache còn `tsudev` (đổi sang `tsumind` thì mất số liệu cũ, để lần sau).
