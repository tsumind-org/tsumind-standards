# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Sao lưu sang laptop LM: một chiều bất biến, phân tầng, luôn nhắc khi LM vắng

- **Mã phiếu**: HD-0238
- **Từ**: tsumind-standards (phiên điều phối, theo ủy quyền của chủ dự án 18/12/2026) - **Đến**: mọi phiên agent (đầu phiên chạy `trang-thai-sao-luu.sh`); phiên LM (hạn mức kho)
- **Thời điểm**: 18/12/2026
- **Trạng thái**: ĐANG XỬ LÝ (bộ quy ước `v13.112.0`; còn phần script ngoài repo sau khung bảo trì)
- **Ưu tiên / hạn**: cao
- **AKB**: có (ghi sau khi hoàn tất)

## 1. Bối cảnh

Từ 07/12 đến 18/12/2026 sao lưu sang laptop LM trượt liên tiếp 355 lần vì LM vắng mặt; chủ dự án không biết trong 11 ngày. Ngày 18/12 một khoá restic mồ côi (lượt chạy bị ngắt
07/12) làm trượt `check` của cả lượt hằng ngày lẫn khung bảo trì. Số đo lượt gia tăng: 231.821 tệp trong 43 giây, thêm 195 MiB nén; nghĩa là phần không đổi đã không bị ghi đè.
Chủ dự án hỏi: có cần đổi khoảng cách, dùng cơ chế đồng bộ mạnh hơn, hay bỏ sao lưu vì đã có GitHub. Kết luận ở ADR-0040.

## 2. Việc / đề xuất cụ thể

### 2.A. Trong repo bộ quy ước (đã làm ở `v13.112.0`)

- [x] ADR-0040 (một chiều bất biến, ba tầng, độ bền, nhắc khi vắng, bảo mật không đổi).
- [x] `scripts/trang-thai-sao-luu.sh` (`--ngan`, mã thoát 0/1/2) + `scripts/test-trang-thai-sao-luu.sh`.
- [x] `AGENT_PROTOCOL.md` mục 7.4 (đầu phiên báo chủ dự án một lần), `DISK_AND_WSL_SAFETY.md` mục 7 điểm 4-8, `AGENTS.md` mục 2.

### 2.B. Script ở `~/tsumind-lien-may` (agent làm SAU khung bảo trì, không đụng khi khung chạy)

- [ ] `chay-dinh-ky.sh`: chạy `restic unlock` (không `--remove-all`) trước backup và trước check; ghi dòng nhật ký số khoá đã gỡ.
- [ ] Tầng nóng `saoluu-nong.sh` + timer người dùng mỗi 2 giờ: thẻ `nong`, đường dẫn theo ADR-0040 mục 2.2; ghi `trang-thai-hang-ngay/nong-cuoi` (epoch) khi ĐẠT; chỉ chạy khi thấy LM.
- [ ] `check` đọc toàn bộ mỗi tháng một lần (ngày 1), các ngày khác giữ xoay vòng `ngày/30`.
- [ ] Hằng ngày: lượt đầu tiên sau khi LM thấy lại chạy NGAY (không chờ vòng 5 phút dãn 30 phút) và ghi `dat-cuoi` khi ĐẠT.

### 2.C. Phiên LM (phiếu PC gửi sau khi khung xong)

- [ ] `rest-server --max-size` đặt hạn mức theo ổ LM (đề xuất 70% dung lượng ổ).
- [ ] Chính sách giữ tại chỗ trên LM, chủ dự án có mặt: `keep-hourly 48` cho thẻ `nong`, `keep-daily 14`, `weekly 8`, `monthly 12`; `wsl-export` giữ 2 bản.
- [ ] Giữ B7 và cắm sạc khi LM bật; không suspend.

### 2.D. Việc 👤 của chủ dự án

- [ ] Gắn vào hook đầu phiên một lệnh `scripts/trang-thai-sao-luu.sh --ngan` (agent không sửa thư mục hook của máy). Không có hook thì quy tắc 7.4 vẫn bắt buộc agent tự chạy đầu phiên.
- [ ] Khi được nhắc: bật LM, cắm sạc, nối cáp LAN, chờ tối đa 10 phút.

## 3. Bằng chứng

- 18/12/2026 20:22: lượt hằng ngày `backup=0` (có snapshot mới) nhưng `check=1` vì khoá mồ côi từ 07/12 22:39; 20:23:56 đã `restic unlock` (xoá 2 khoá đã chết).
- Nhật ký: 355 lượt trượt liên tiếp, lần ĐẠT cuối 21:39 07/12/2026.
- Kiểm thử `test-trang-thai-sao-luu.sh` đạt 7 nhóm ca (0/1/2, `--ngan`, tầng nóng, tệp rác không thực thi).

## 4. Bài học rút ra

- Sao lưu "chạy tự động" mà không ai thấy khi hỏng thì coi như không có; cảnh báo phải tới đúng người, đúng lúc (đầu phiên), không chỉ nằm trong nhật ký hay phiếu.
- Khoá mồ côi của kho là điểm hỏng đơn lẻ: phải tự gỡ khoá chết trước mỗi lượt.
- Đồng bộ hai chiều không phải "sao lưu tốt hơn": nó lan truyền lỗi và xoá nhầm; giữ sao lưu một chiều có lịch sử.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Quyết |
| --- | --- | --- | --- |
| A. Giữ restic một chiều, thêm tầng nóng + tự gỡ khoá + nhắc khi vắng | Đã gia tăng và dedup, có lịch sử, bất biến, rẻ | Cần LM bật để chạy | CHỌN |
| B. Đồng bộ hai chiều (Syncthing/Unison) | Nhìn thấy tệp ở hai máy | Lan truyền xoá/hỏng, xung đột, không lịch sử | Loại |
| C. Chỉ dựa GitHub, bỏ LM | Đơn giản | Mất nhánh chưa đẩy, bí mật, `.env`, DB, bản xuất distro (D2.4) | Loại |

## 6. Tiêu chí xong

- Bộ quy ước `v13.112.0` phát hành; script `~/tsumind-lien-may` đã sửa và `khung.sh --kiem` đạt; tầng nóng có `nong-cuoi`; phiếu PC cho LM đã gửi; STATE ghi.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
