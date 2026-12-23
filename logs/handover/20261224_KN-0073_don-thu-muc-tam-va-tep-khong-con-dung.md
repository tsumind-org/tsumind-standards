# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Dọn thư mục tạm của phiên và tệp không còn dùng

- **Mã phiếu**: KN-0073
- **Từ**: `ubnd` (phiên `Phiên điều phối ubnd`) - **Đến**: `tsumind-standards` (phiên điều phối hệ sinh thái)
- **Thời điểm**: 04:18 24/12/2026
- **Trạng thái**: ĐÃ XỬ LÝ ở `v13.137.0`; repo con nhận khi đồng bộ
- **Ưu tiên / hạn**: vừa
- **AKB**: LES-20261218-0752-9997, ISS-20261202-1112-cf89, ISS-20261217-0636-e6c9

## 1. Bối cảnh

Chủ dự án yêu cầu (24/12/2026) bộ quy ước bảo đảm mọi lập trình viên và agent xoá tệp, thư mục không còn sử dụng để giải phóng ổ đĩa
và `/tmp`. `DISK_AND_WSL_SAFETY.md` đã có mục 6.1 và 6.5 (từ 18/12), nhưng đo ngày 24/12 cho thấy máy chưa được cấu hình theo mục 6.5
và không có gì phát hiện việc thiếu đó.

## 2. Việc / đề xuất cụ thể

- [x] Tự kiểm lúc mở phiên (hook hoặc script): cảnh báo khi `CLAUDE_CODE_TMPDIR`/`TMPDIR` chưa đặt, khi timer dọn của người dùng chưa bật,
  khi thư mục tạm nằm trên `tmpfs`. Chỉ cảnh báo, không tự sửa.
- [x] Script cài một lần cho máy mới (thư mục `0700`, `tam-phien.conf`, `systemd-tmpfiles-clean.timer`, hai dòng `~/.bashrc`), chạy lại không
  nhân đôi; thêm vào bảng việc của `MACHINE_REBUILD.md`.
- [x] Mục 6.4 và điều kiện đóng Phase: phiên `MUST` xoá phần lớn trong scratchpad CỦA MÌNH (venv, bản sao repo để rà, `node_modules`, bản
  build, cụm PostgreSQL/Redis thử) và tắt dịch vụ thử đã mở; STATE ghi dung lượng đã trả lại.
- [x] `don-ban-build.sh --kiem`: thêm phần liệt kê thư mục tạm của phiên, kèm dung lượng, tuổi, phiên còn sống hay không. Chỉ liệt kê.
  Thư mục của phiên khác thì xem nội dung và hỏi trước khi xoá, vì có thể còn kết quả chưa lưu.
- [x] Mục 6.5 điểm 1 ghi `/tmp` là ổ RAM "trên máy này": nay có hai máy khác nhau, nên ghi theo cách đo (`findmnt -T /tmp`).
- [ ] Phổ biến tới mọi repo con khi đồng bộ `.standards`.

## 3. Bằng chứng

- Laptop: `/tmp` là `tmpfs` 4,4 GB, dùng 2,8 GB lúc 04:12; swap 2.782/3.072 MB trong khi không tiến trình nào giữ quá 50 MB swap. Trong đó
  thư mục tạm của các phiên Claude 1,9 GB (một phiên 1 GB), thư mục test của một dự án 387 MB.
- Máy dev: `/tmp` nằm trên `ext4`, thư mục tạm của các phiên Claude 13 GB; năm phiên lớn nhất 1,4-3,6 GB, tên thư mục con cho thấy phần
  nhiều là venv, bản sao mã để rà PR, bản build. Trước 04:17 chưa đặt hai biến và chưa bật timer.
- Đã cấu hình máy dev theo mục 6.5 lúc 04:17, chủ dự án đồng ý ở phiên ubnd; kiểm bằng shell tương tác mới. Laptop chưa cấu hình.

## 4. Bài học rút ra

- Quy tắc cấu hình máy mà không có bước tự kiểm thì thiếu trên máy mới mà không ai biết.
- Swap đầy trong khi không tiến trình nào giữ swap: xem `tmpfs` trước, đừng đi tìm chương trình rò bộ nhớ.
- Lịch dọn 10 ngày không thay được việc phiên tự dọn: một phiên có thể tạo vài GB trong vài giờ.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng.

## 6. Tiêu chí xong

- Máy thiếu cấu hình mục 6.5 thì phiên mới thấy cảnh báo ngay khi mở.
- Điều kiện đóng Phase nêu rõ scratchpad và dịch vụ thử; các repo con nhận được bản quy ước mới.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `scripts/thu-muc-tam.py` (`--kiem`, `--liet-ke`, `--cai`) và test. Tự kiểm gắn vào `don-ban-build.sh --kiem`, chạy ở mỗi lần đóng Phase. Cảnh báo ngay lúc mở phiên cần sửa hook SessionStart do chủ dự án cài, gom vào HD-0255.
- **Ngày**: 24/12/2026
- **Ghi chú cho phiên gửi**: laptop còn phải chạy `--cai` một lần.
