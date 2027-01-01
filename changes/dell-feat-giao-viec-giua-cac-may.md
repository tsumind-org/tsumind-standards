muc: minor

- `AGENT_PROTOCOL.md` mục 7.9 mới (phiếu kênh #64): mỗi repo nhiều máy cùng làm có đúng một máy giao việc, ghi ở đầu `logs/STATE.md`; mẫu `docs/templates/PHIEU_GIAO_VIEC.md`; máy nhận trả lời ba mốc trên chính phiếu.
- `AGENT_PROTOCOL.md` mục 7.7: phiên thi công ở repo nhiều máy cũng nên nghe kênh trong lúc làm.
- `ten-phien ... --mo [số phiếu]` in sẵn lời mở phiên để dán vào máy khác.
- `tsu-phoi xem` in dòng `Bảng điều phối: ĐÃ BẬT` hay `CHƯA BẬT`, phân biệt được repo chưa bật với repo đã bật mà chưa ai giữ vùng.
- Mỗi máy cài lại `tsu-phoi` và `ten-phien` sau khi lên bản này: chạy `scripts/terminal/cai-may.sh --kiem`, rồi chủ dự án chạy `--de` nếu có tệp hook lệch.
