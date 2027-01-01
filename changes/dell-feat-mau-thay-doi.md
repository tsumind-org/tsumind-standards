muc: minor

- Mỗi PR ghi một mẩu thay đổi ở `changes/`, số phiên bản và CHANGELOG chỉ sinh ở PR phát hành bằng `thay-doi.py gom --ghi` (ADR-0067).
- `nang-phien-ban.py` tự gom mẩu ở repo sản phẩm; repo không có `changes/` chạy như cũ.
- Nhật ký trạng thái theo từng máy ở `logs/state/<máy>.md`; `logs/STATE.md` giữ bảng lưu ý và hàng đợi.
- Năm điều kiện trước khi mở một repo cho nhiều máy (`AGENT_PROTOCOL.md` mục 7.6); `ruleset-mau.py --them-check` thêm check bắt buộc cho `main`.
- `sync-standards.sh` không kèm `--ref` lấy thẻ phát hành cao nhất thay vì `main`. Repo con còn script cũ thì truyền `--ref v<bản>` một lần.
- `tsu-phoi cai` chạy từ worktree nay trỏ hook `pre-push` vào cây chính. Máy đã cài từ worktree thì chạy lại `tsu-phoi cai` một lần, nếu không xoá worktree đó là không đẩy được.
