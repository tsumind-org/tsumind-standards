# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Hook `ghi-github-guard` quá giờ khi gọi `kiem-tai-khoan-may.sh` ⇒ chặn nhầm lệnh ghi GitHub

- **Mã phiếu**: LO-0015
- **Từ**: tsudisk (phiên `agent-tsudisk`) - **Đến**: tsumind-standards
- **Thời điểm**: 05/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: vừa (chặn tạm thời, thử lại thì qua)
- **AKB**: LES-20261205-0934-ceea (Defender + 9P làm lệnh chậm 10-30 giây)

## 1. Bối cảnh

Khi `git push` nhánh `feat/tsulic-ghim-khoa-2026` (tsudisk PR #122), hook PreToolUse `ghi-github-guard.py` chặn lệnh theo kiểu fail-closed
vì lần chạy `kiem-tai-khoan-may.sh` vượt `timeout=25` (`scripts/agent-hooks/ghi-github-guard.py:165`). Chạy tay script thì đạt sau khoảng 12 giây.
Thử push lại thì qua. Trên WSL2, khi Defender quét hoặc khi đọc qua 9P (`/mnt/*`), thời gian chạy dao động mạnh nên 25 giây có lúc không đủ.
Fail-closed là đúng hướng, nhưng mỗi lần chặn nhầm agent mất một lượt và dễ nghi là sai tài khoản.

## 2. Việc / đề xuất cụ thể

- [ ] Cache kết quả ĐẠT trong thời gian ngắn (vd. 10 phút), theo khoá (tài khoản active + sha256 của `tai-khoan-may.tsv` + phiên bản script).
  Chỉ cache kết quả ĐẠT; KHÔNG ĐẠT hoặc lỗi thì luôn chạy lại. Tệp cache đặt `~/.cache/tsumind/`, quyền 600.
- [ ] Hoặc/và nâng `timeout` lên 60 giây. Thông báo `TimeoutExpired` nên nói rõ "quá giờ, không phải sai tài khoản - thử lại" kèm thời gian đã chờ.
- [ ] Đo xem bước nào của `kiem-tai-khoan-may.sh` chậm nhất (gọi `gh api` mạng hay quét tệp) để tối ưu tại gốc.

## 3. Bằng chứng

```
[Tài khoản ghi GitHub] không xác minh được tài khoản máy (fail-closed): chạy /home/tsumind/.claude/hooks/kiem-tai-khoan-may.sh lỗi: TimeoutExpired
```

- Chạy tay `.standards/scripts/kiem-tai-khoan-may.sh` trong tsudisk: ĐẠT, khoảng 12 giây.
- Ngay sau đó `git push` lại: qua, PR tsumind-org/tsudisk#122 mở được.

## 4. Bài học rút ra

- Hook fail-closed có gọi mạng hoặc quét đĩa thì cần cache kết quả ĐẠT ngắn hạn. Thông báo cũng phải tách lỗi "quá giờ" khỏi lỗi "sai tài khoản".
- Trên WSL2, `timeout` của hook nên chừa dư 2-3 lần thời gian đo được, vì Defender và 9P làm thời gian chạy dao động.
- Agent bị chặn kiểu này: chạy tay script để xác nhận ĐẠT rồi thử lại một lần, KHÔNG lách hook.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Cache ĐẠT 10 phút + timeout 60 giây | Hết chặn nhầm, lệnh ghi liên tiếp nhanh | Đổi tài khoản trong 10 phút thì cache cũ chưa hết hạn (khoá theo tài khoản active nên vẫn bắt được) | tsudisk |
| Chỉ nâng timeout | Đơn giản | Mỗi lệnh ghi vẫn tốn 12-30 giây | tsudisk |

## 6. Tiêu chí xong

- 5 lệnh `git push` hoặc `gh pr` liên tiếp trên WSL2 không còn bị chặn vì `TimeoutExpired`. Đổi sang tài khoản sai thì vẫn bị chặn ngay.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: hook đã có đệm kết quả đạt và giới hạn 60 giây từ trước; đối chiếu mã 23/12/2026.
- **Ngày**: 23/12/2026
- **Ghi chú cho phiên gửi**:
