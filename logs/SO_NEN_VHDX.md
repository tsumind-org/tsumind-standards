# Sổ nén VHDX (DISK_AND_WSL_SAFETY.md mục 6.7)

Mỗi lần nén `ext4.vhdx` của WSL thêm một dòng ở CUỐI bảng. Phiên điều phối điền sau khi chủ dự án báo xong và đã đo lại bằng `scripts/don-ban-build.sh --do-o`.
Chu kỳ: ổ C trống dưới 15% hoặc mỗi quý.

| Ngày | VHDX trước (GB) | VHDX sau (GB) | Ổ C trống trước (GB) | Ổ C trống sau (GB) | Cách làm | Ghi chú |
| --- | --- | --- | --- | --- | --- | --- |
| 07/12/2026 | 291,7 | 120,1 | - | 189 | Khung bảo trì (ADR-0025): xuất đầy đủ sang laptop LM, nén tại chỗ | Lần đầu theo sổ tay vận hành mục 7 |
| 18/12/2026 | 260,8 | 130,9 | 36,8 | 168,3 | Khung bảo trì (ADR-0025): xuất đầy đủ 19:17 (snapshot `c12482f0`, SHA khớp); `check --read-data` trượt do đường hầm SSH đứt 20:37, đọc lại riêng ĐẠT 21:20; chủ dự án duyệt chế độ chỉ thu nhỏ, sao lưu theo tệp `ff2f2fe2` ngay trước shutdown | Trước khung có khoá restic mồ côi từ 07/12 làm 356 lượt hằng ngày trượt; đã gỡ, lượt 21:47 ĐẠT. Phiếu LM-063..066, PC-043..049 |
