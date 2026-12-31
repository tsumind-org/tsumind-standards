# PHIẾU LO-0034 - kiem-kho-sao-luu-lien-may-truot

- **Mã phiếu**: LO-0034
- **Trạng thái**: XONG
- **Từ**: phiên bộ quy ước (HD-0172) - **Đến**: người sở hữu sao lưu liên máy (HD-LM-01, ngoài git nên phiếu đặt ở đây)
- **Thời điểm**: 10/12/2026
- **Ưu tiên**: cao

## Hiện tượng và nguyên nhân

Bước kiểm toàn vẹn của sao lưu hằng ngày trượt liên tục từ 07/12 do một khoá kho mồ côi; bản sao lưu vẫn được tạo. Bằng chứng và lệnh
khắc phục ghi trong AKB riêng (`akb search LO-0034`).

## Đề nghị

- [x] Gỡ khoá mồ côi khi không còn tiến trình nào chạy, ép một lượt, đòi ĐẠT.
- [x] Script tự gỡ khoá mồ côi trước bước kiểm.

## Kết quả (phiên nhận điền)

- **Đã làm**: script chạy định kỳ gỡ khoá mồ côi trước mỗi lượt. Lượt 21:45 30/12/2026 ĐẠT, số lần trượt liên tiếp là 0, `trang-thai-sao-luu --ngan` mã 0.
- **Ngày**: 31/12/2026
