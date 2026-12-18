# Sổ nén VHDX (DISK_AND_WSL_SAFETY.md mục 6.7)

Mỗi lần nén `ext4.vhdx` của WSL thêm một dòng ở CUỐI bảng. Phiên điều phối điền sau khi chủ dự án báo xong và đã đo lại bằng `scripts/don-ban-build.sh --do-o`.
Chu kỳ: ổ C trống dưới 15% hoặc mỗi quý.

| Ngày | VHDX trước (GB) | VHDX sau (GB) | Ổ C trống trước (GB) | Ổ C trống sau (GB) | Cách làm | Ghi chú |
| --- | --- | --- | --- | --- | --- | --- |
| 07/12/2026 | 291,7 | 120,1 | - | 189 | Khung bảo trì (ADR-0025): xuất đầy đủ sang laptop LM, nén tại chỗ | Lần đầu theo sổ tay vận hành mục 7 |
| (chờ) 18/12/2026 | 260,8 | - | 20 | - | Khung bảo trì | Chờ laptop LM bật và chủ dự án chạy `khung-bao-tri.cmd` |
