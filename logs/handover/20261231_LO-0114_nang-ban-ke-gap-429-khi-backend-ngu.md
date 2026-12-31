# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - nang-ban-ke.py không thử lại khi gặp 429

- **Mã phiếu**: LO-0114
- **Từ**: tsumind-org/tsufiles (phiên `tsufiles-54`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 07:10 31/12/2026
- **Trạng thái**: XONG (`v13.185.1`)
- **Ưu tiên / hạn**: vừa
- **AKB**: ISS-20261120-1459-46b8 (cùng triệu chứng ở `/oidc`)

## 1. Bối cảnh

Publish TsuFiles 26.12.3101 lúc 23:54 UTC 30/12. Job nâng bản kê lỗi ngay ở lần gọi đầu, bản kê giữ 26.12.2602 khoảng 10 phút, tới khi chạy tay lại.

## 2. Việc / đề xuất cụ thể

- [x] `nang-ban-ke.py`: coi 429, 502, 503, 504 là lỗi tạm, thử lại có giãn cách như `download_unverified`.
- [x] Cân nhắc gọi một lệnh đọc nhẹ cho backend thức trước khi POST.

## 3. Bằng chứng

```
[nang-ban-ke] github: POST https://tsumind.com/api/versions/raise/tsufiles/github -> 429 {}
```

- Lượt lỗi: 52865849439, 52866329581, 52866751268 (tsufiles). Lượt đạt: 52867272895.
- Lúc 00:03 UTC, `/health` của backend Render lần đầu quá 20 giây không trả lời, lần sau 200; chạy lại ngay sau đó thì đạt.
- Bộ giới hạn tần suất trong mã luôn trả JSON có `error`; route Next đổi thân không phải JSON thành `{}`, nên 429 này đến từ lớp trước Render.
  Suy luận từ thời điểm, chưa có log phía Render để xác nhận.

## 4. Bài học rút ra

- 429 với thân `{}` ở tsumind.com không phải hết hạn mức: kiểm `/health` của backend trước khi nghi token hay gọi dồn.

## 5. Phương án và lý do

Không áp dụng (không xung đột).

## 6. Tiêu chí xong

- Có test: lần đầu 429, lần sau 200 thì lệnh thoát 0.

## 7. Kết quả (phiên nhận điền)

- 31/12/2026, `v13.185.1`: 429/502/503/504 không kèm mã `error`, `upstream_unavailable` và lỗi mạng được thử lại (mặc định 3 lần, cách 120 giây).
  Lỗi có mã riêng (token sai, chưa cấu hình, hết hạn mức) vẫn báo ngay để không che lỗi cấu hình.
- Lượt trước đã ghi nhưng mất câu trả lời: 409 cùng số bản được báo là đã nâng.
- Không thêm lệnh gọi đánh thức: chính lần POST đầu đã đánh thức backend, lần sau cách 120 giây.
- Test `test_lo0114_loi_tam_thu_lai`. `tsufiles` nhận bản sửa khi đồng bộ bộ quy ước lần kế.
