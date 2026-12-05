# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Lệnh duyệt/gộp phải đứng riêng + rà soát đủ quyền để mọi agent không cần chủ dự án thao tác tay

- **Mã phiếu**: KN-0028 (cấp bằng `tsu-phieu moi KN lenh-duyet-gop-dung-rieng-va-quyen-agent --repo tsumind-standards`)
- **Từ**: qulythuchi (phiên agent-qulythuchi) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 05/12/2026
- **Trạng thái**: ĐÓNG (phần bộ quy ước)
- **Ưu tiên / hạn**: cao - chủ dự án yêu cầu 05/12/2026 "đảm bảo mọi agent đều có quyền thực hiện mà không cần tôi thao tác thủ công"
- **AKB**: không
- **Liên quan**: DP-0009 (ĐÃ XỬ LÝ), ADR-0015/0020/0022/0024, SECURITY_BASELINE 12.9 (`quyen-guard.py`)

## 1. Bối cảnh

- 05/12/2026 lệnh `duyet-pr.py --gop` của qulythuchi bị bộ phân loại auto mode chặn. DP-0009 tìm ra nguyên nhân: lệnh bị ghép
  `cd ... &&` và `| tail` nên không khớp luật `allow` `Bash(python3 ~/.claude/hooks/duyet-pr.py *)`. Chạy đứng riêng thì gộp được.
- Kết luận này mới chỉ nằm trong phiếu DP-0009 và STATE của bộ quy ước. STATE của qulythuchi vẫn ghi "bị chặn, chủ dự án gộp", nên
  phiên sau tiếp tục báo chủ dự án gộp tay. Repo khác có thể đang mắc đúng lỗi này.
- Chủ dự án yêu cầu: mọi agent có đủ quyền, không phải thao tác tay.

## 2. Việc / đề xuất cụ thể

- [ ] **Ghi thành quy tắc** ở `AGENT_PROTOCOL.md` (mục duyệt/gộp) và khối ADR-0005 trong `~/.claude/CLAUDE.md` của máy: lệnh trong
      luật `allow` (`duyet-pr.py`, `duyet-moi-truong.py`, `gh pr merge`, `gh pr review`, `gh secret set`...) phải chạy **đứng riêng**:
      không `cd ... &&`, không `| tail/grep`, không `; echo`. Muốn đổi thư mục thì dùng `--repo`/đường dẫn tuyệt đối.
- [ ] **Rào chắn tất định**: hook PreToolUse báo ngay khi một lệnh `duyet-pr.py`/`duyet-moi-truong.py`/`gh pr merge` bị ghép, và đưa
      lệnh đứng riêng tương ứng, thay vì để lệnh rơi sang bộ phân loại. Hook chỉ báo và gợi ý; quyền giữ nguyên.
- [ ] **Rà mẫu `templates/claude-permissions.json`** theo những lệnh các phiên thường bị chặn (đọc nhật ký chặn của bộ phân loại/hook
      nếu có, hoặc hỏi các phiên đang chạy qua `ListAgents`). Mỗi lệnh thiếu ⇒ thêm luật hẹp vào mẫu qua PR, KHÔNG thêm `Bash(*)`.
      Ví dụ: `gh pr create`, `gh pr checks --watch`, `gh pr view` đều có dạng `GH_TOKEN=$(gh auth token --user tsumind-tsudev) ...` và dạng
      không `GH_TOKEN`; `gh pr close` của Dependabot; `gh api -X PATCH .../alerts/...`.
- [ ] **Phát phiếu con** tới mọi repo trong `~/projects`: sửa dòng STATE/phiếu còn ghi "lệnh gộp bị chặn ⇒ chủ dự án gộp", và chạy lại
      `duyet-pr.py --gop` đứng riêng cho các PR đang treo vì lý do này.
- [ ] **Bước áp quyền vào máy**: `quyen-guard.py` (SECURITY_BASELINE 12.9) chặn MỌI agent ghi cấu hình quyền, có chủ đích (không phiên
      nào nới quyền cho chính mình hay phiên khác). Vì vậy sau khi PR mẫu được gộp, chủ dự án vẫn phải chạy MỘT lệnh
      `python3 ~/.claude/hooks/ap-mau-quyen.py --ghi`. Đề xuất giảm thao tác ở mức thấp nhất mà không bỏ lớp chặn này, ví dụ gom mọi thay
      đổi quyền của một đợt vào một lần chạy, có nhắc đầu phiên khi mẫu mới hơn cấu hình máy. Phương án tự áp không cần chủ dự án là
      thay đổi làm YẾU bảo mật ⇒ cần ADR + chủ dự án duyệt (12.4), không làm ngầm.

## 3. Bằng chứng

- `tsumind-standards/logs/handover/20261205_DP-0009_*.md` mục 7 (nguyên nhân + cách chạy đúng).
- qulythuchi `logs/STATE.md` dòng NB1r (còn ghi "bị chặn" - phiên qulythuchi sửa trong PR kế).
- 05/12/2026 qulythuchi#131: `python3 ~/.claude/hooks/duyet-pr.py --repo tsumind-org/qulythuchi --pr 131 --thu` chạy đứng riêng, không
  bị chặn (trượt đúng rào chắn làn C, cần rà độc lập opus).

## 4. Bài học rút ra

- Luật `allow` của Claude Code khớp theo tiền tố của cả lệnh. Thêm `cd`, pipe hay `&&` là lệnh không còn khớp luật và rơi sang bộ phân
  loại. Quyền đã cấp mà agent không biết cách gọi thì cũng như chưa cấp.
- Kết luận của phiếu điều phối phải được đưa xuống STATE của repo gửi và vào quy tắc chung; để trong một phiếu ĐÃ XỬ LÝ thì phiên sau
  không thấy.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Quy tắc lệnh đứng riêng + hook gợi ý + rà mẫu quyền theo lệnh hay bị chặn | Không nới quyền thừa, hết dừng ở bước gộp | Chủ dự án chạy `ap-mau-quyen.py --ghi` mỗi đợt mẫu đổi | qulythuchi |
| Agent tự áp mẫu quyền | Không cần chủ dự án | Agent tự nới quyền mình; trái 12.9/12.4 | không đề xuất |

## 6. Tiêu chí xong

- Quy tắc có trong `AGENT_PROTOCOL.md` + `CLAUDE.md` máy; hook gợi ý có test; mẫu quyền đã rà và PR đã gộp; chủ dự án đã chạy
  `ap-mau-quyen.py --ghi`; phiếu con đã phát; một PR thử ở repo khác được tự duyệt + gộp không bị chặn.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.48.0`.
  - Quy tắc: đã có ở AGENT_PROTOCOL 6.3.1 điểm 4c; v2.32.0 thêm phần thi hành bằng máy; CLAUDE.md máy (khối ADR-0005) thêm "chạy ĐỨNG
    RIÊNG" (chủ dự án ủy quyền sửa 06/12/2026).
  - Rào chắn tất định: `quyen-guard.py` nhóm D (test 61/61) - từ chối lệnh ghép, trả lệnh đứng riêng.
  - Rà mẫu quyền: `gh pr create|checks|view|close`, `gh api -X PATCH .../alerts/*`, `duyet-pr.py`, `duyet-moi-truong.py` đều đã có luật
    hẹp (cả dạng `GH_TOKEN=...` lẫn trần) - không thêm.
  - Phiếu con: gộp vào HD-0040..0059 (phiếu ADR-0024 đang mở ở mọi repo) thay vì phát đợt mới.
  - Áp quyền: giữ lớp chặn 12.9; giảm thao tác còn MỘT dòng `ap-mau-quyen.py --ghi` mỗi đợt (cài cả tệp hook) + nhắc đầu phiên
    (`phase-context.py`) khi máy lệch mẫu.
  - Tiêu chí "chủ dự án đã chạy `--ghi`" + "PR thử ở repo khác tự gộp không bị chặn": chờ chủ dự án chạy dòng `!` (STATE [OWNER]).
- **Ngày**: 06/12/2026
- **Ghi chú cho phiên gửi**: qulythuchi sửa dòng NB1r trong STATE (đã có trong phiếu con HD-0042).
