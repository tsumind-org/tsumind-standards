# PHIẾU LO-0007 - `ci-cho.sh` thoát 1 mà không in lỗi

- **Mã phiếu**: LO-0007
- **Từ**: tsumind-standards (phiên điều phối) - **Đến**: tsumind-standards
- **Thời điểm**: 04/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: trung bình

## 1. Hiện tượng

`scripts/ci-cho.sh 267` chạy nền, chỉ in dòng mở đầu (`ci-cho: ..., đích: 267 ...`) rồi thoát mã 1. Lúc đó mọi check của PR #267 đều xanh.
Chạy lại cùng lệnh thì chờ bình thường. Lần chạy sau trên commit mới ra `XANH`, thoát 0.
Lặp lại ở PR #268 (04/12/2026): thoát 1 không in gì, trong khi 6/6 check xanh ⇒ lỗi tái hiện được, không phải ngẫu nhiên hiếm.

## 2. Nghi vấn

Script dùng `set -euo pipefail`. Mã 1 không đi qua nhánh `ĐỎ` (nhánh đó in danh sách check hỏng), nên nhiều khả năng một lệnh `gh api` trong
vòng lặp lỗi tạm thời (mạng, giới hạn tần suất) làm `set -e` dừng script, ví dụ `read ... < <(giai "$d")` hoặc `tom_tat` trong process
substitution.

## 3. Việc cần làm

- [ ] Tái hiện bằng cách giả lập `gh api` lỗi trong vòng lặp.
- [ ] Lỗi API tạm thời ⇒ thử lại ở nhịp sau, không thoát; thoát vì lỗi thì in rõ lệnh hỏng và dùng mã riêng, không dùng mã 1 (mã 1 nghĩa là CI đỏ).
- [ ] Thêm test cho trường hợp trên.

## 4. Kết quả

- **Đã làm**: `ci-cho.sh` thử lại khi `gh api` lỗi tạm thời, quá 5 lần thì thoát mã 4 kèm giải thích; hai ca test.
- **Ngày**: 23/12/2026
