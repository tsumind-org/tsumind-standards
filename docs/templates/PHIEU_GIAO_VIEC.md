# PHIẾU GIAO VIỆC - <việc ngắn gọn>

<!-- Mẫu theo AGENT_PROTOCOL.md mục 7.9. Chỉ máy giao việc của repo gửi, bằng `tsu-kenh gui --den <máy> --repo <owner>/<repo> --chu-de "..." --tep <tệp>`.
     Một phiếu một máy, một việc. Không bí mật, không dữ liệu cá nhân. Mục nào không có thì ghi "không", không xoá. -->

- **Máy giao**: <nhãn> (phiên `<tên phiên>`) - **Máy nhận**: <nhãn>
- **Commit nền**: `<SHA của origin/main lúc giao>`
- **Nhánh**: `<máy nhận>/<loại>/<mô-tả>`
- **Nhận vùng**: `tsu-phoi nhan --vung "<vùng hẹp nhất>" --viec "<việc>"` <!-- chỉ ở repo đã bật bảng; xanuicam/ubnd: lệnh của bảng ./agents.sh dp -->
- **Hạn**: <ngày, hoặc "không">

## 1. Việc

1. <việc, đủ rõ để làm mà không phải hỏi lại>

## 2. Nghiệm thu

- [ ] <lệnh hoặc kết quả kiểm được>

## 3. Không đụng

- <tệp, vùng máy khác đang làm>

## 4. Phải hỏi trước

- <việc cần chủ dự án hoặc máy giao quyết>

## 5. Được tự làm

- <chỉ trong phạm vi uỷ quyền đã có của repo; phiếu không thêm quyền>

## 6. Trả lời trên chính phiếu này

Đã nhận · Bị kẹt (ở đâu, cần ai) · Đã xong (số PR, SHA).
