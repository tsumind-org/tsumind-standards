muc: patch

- `ten-phien` nhận thêm các dạng địa chỉ remote: bí danh SSH không có tên người dùng, `git@máy:/chủ/repo`, `http://`, `git://`, chữ hoa; đầu ra của git có byte lạ không còn làm lệnh lỗi.
- `AGENT_PROTOCOL.md` mục 7.8: viết rõ phiên `Thi công` làm cả phần của `Điều phối` khi repo không có phiên đó; zone của khách (ADR-0003) và token con từ token gốc (ADR-0031) giữ nguyên.
- `APP_INTEGRITY.md` mục 2.2.3: định nghĩa "ván kết thúc", đọc xong bản kê đệm mới cho vào ván, mở lại app khi đã biết có bản mới thì khoá ngay.
- ADR-0008 ghi đủ dữ liệu của TsuClass (có ngày sinh); `PLAN.md` Phase CT3 ghi máy `asus` đã xong.
