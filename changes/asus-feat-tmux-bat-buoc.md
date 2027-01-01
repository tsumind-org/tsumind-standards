muc: minor

- Bắt buộc tmux trên máy Linux/WSL chạy agent (ADR-0068): tmux từ 3.3, `fzf`, linger và `tmux.conf` chuẩn. Phiên điều phối và phiên chạy quá 30 phút hoặc không có người ngồi máy phải mở trong tmux. Màu, font, bố cục là tuỳ chọn.
- `cai-may.sh --kiem` báo THIẾU khi chưa đủ các điều kiện trên, kèm lệnh cần chạy. `ten-phien dieu-phoi` nhắc khi đang ở ngoài tmux.
- `DISK_AND_WSL_SAFETY.md` mục 5.2, `MACHINE_REBUILD.md` mục 14.
- **Mỗi máy cần làm**: chạy `cai-may.sh --kiem`, làm theo các dòng THIẾU.
