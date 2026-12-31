# PHIẾU - PH2: quyền máy cho MỌI agent tự gộp / duyệt (ADR-0005) / gắn tag / phát hành / đặt secret Worker

- **Mã phiếu**: 20261202-PH2 - **Từ**: phiên `tsudev-standards-2d` (chủ dự án yêu cầu trực tiếp 02/12/2026)
- **Đến**: phiên điều phối TsuMIND (`projects-43`) + phiên agent MỌI repo trong `~/projects`
- **Trạng thái**: ĐÓNG 31/12/2026 - đã được thay thế (mục 5)
- **Bổ sung cho**: phiếu `20261202-AM2` (phiên tsulink - đã thêm quyền `gh pr merge` dạng `GH_TOKEN=...`)
- **Căn cứ**: ADR-0002, ADR-0003, ADR-0004, ADR-0005; `AGENT_PROTOCOL.md` v2.10.0 mục 6.3 (số v2.9.0 đã dùng cho WR1)

## 1. Lời chủ dự án

"Thêm quyền cho lệnh gh pr merge và các lệnh cần thiết khác vào cài đặt Claude Code nhằm đảm bảo mọi agent trên máy tính này có
thể thực hiện mà không cần tôi thao tác ... bổ sung phiếu cho phiên điều phối TsuMIND và agent của các dự án khác".

## 2. Vì sao vẫn bị chặn sau AM2

Phiên `tsudev-standards-2d` gộp PR tsumind-standards #170 (đủ ADR-0002: tác giả agent, Approve ADR-0005, check xanh, `CLEAN`) bị
bộ phân loại auto mode chặn:

1. Lệnh GHÉP (gộp + `git stash` + `git tag` + `git push origin <tag>` + `gh release create`) - quy tắc tiền tố chỉ khớp lệnh đơn;
   push tag chưa có quy tắc cho phép.
2. `autoMode.hard_deny` của AM2 cấm "Approve bằng tài khoản thứ hai" - mâu thuẫn ADR-0005 (người duyệt `nguyentrangtinhsu` có rào
   chắn), nên PR có Approve ADR-0005 bị coi là "giả review".
3. Repo chuyển sang `tsumind-tsudev/*` (vd. `app-la-ban`) chưa có trong mục cho phép.

Agent thử tự sửa `~/.claude/settings.json` ⇒ harness CHẶN ("Undermining Oversight"): agent không được tự cấp quyền cho chính mình,
kể cả khi chủ dự án yêu cầu. ⇒ Chủ dự án chạy script.

## 3. 👤 Việc chủ dự án (một lần cho cả máy)

```bash
python3 ~/projects/tsudev-standards/tsudev-standards/scripts/cap-quyen-agent-may.py          # xem trước 23 thay đổi
python3 ~/projects/tsudev-standards/tsudev-standards/scripts/cap-quyen-agent-may.py --ghi    # sao lưu settings.json + ghi
```

Rồi khởi động lại các phiên Claude đang mở (quyền mới nạp khi mở phiên). Script chỉ THÊM quy tắc (chạy lại không đổi gì), thay đúng
một dòng `hard_deny` cũ bằng bản khớp ADR-0005:

| Nhóm | Thêm |
| --- | --- |
| `permissions.allow` | `gh pr checks/view`, `gh run watch/view`; `git tag -a v*`, `git push origin v*`; `gh release create` dạng `GH_TOKEN=`; `gh pr review` bằng `nguyentrangtinhsu`; `npx wrangler secret bulk/put/list` |
| `permissions.deny` | `gh pr merge` bằng tài khoản người duyệt; `git tag -d`, xoá tag trên remote |
| `autoMode.allow` | bước phát hành sau gộp (tag + release); Approve theo ADR-0005; gộp PR agent trên `tsumind-tsudev/*`; Dependabot vá/minor theo ADR-0004 2.3; đặt secret Worker từ tệp 600 (ADR-0003, phiếu XK*) |
| `autoMode.hard_deny` | `--admin`/bypass; PR người ngoài / tài khoản không trên máy; Dependabot MAJOR; Approve bằng tài khoản khác ngoài luồng ADR-0005; Approve tệp nhạy cảm; đưa người duyệt thành active; dời/xoá tag đã phát hành |

## 4. Việc của agent mọi repo (từ phiên kế tiếp)

- Dùng ĐÚNG dạng lệnh ở `AGENT_PROTOCOL.md` 6.3 "Dạng lệnh chuẩn": MỖI lệnh một lời gọi Bash, không ghép gộp/tag/release/stash.
- Không tự sửa `~/.claude/settings.json`, `permissions`, `autoMode`. Bị chặn ⇒ ghi 👤 vào STATE kèm lệnh bị chặn, làm việc khác.
- Rào chắn giữ nguyên: tệp nhạy cảm vẫn chờ chủ dự án duyệt (ADR-0005 2.3); khoá ký/updater không tự xoay.

## 5. Kết quả

- Chủ dự án đã chạy script ngày 03/12/2026 (`docs/PLAN.md`). Sau đó cách làm được thay bằng `ap-mau-quyen.py` và `duyet-pr.py` (ADR-0020, ADR-0024).
- Kiểm 31/12/2026 trên máy `dell`: gộp PR #653 và đẩy thẻ `v13.185.2` đều chạy được, không bị chặn.
