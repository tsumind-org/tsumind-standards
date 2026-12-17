# PHIẾU ĐIỀU PHỐI - Gói winget/Scoop tên `tsumind` (Phase TM9b)

- **Mã phiếu**: DP-0006
- **Từ**: tsumind-standards (phiên điều phối, hàng đợi Q10) - **Đến**: 8 repo (phiếu con `DP-0006.<repo>`)
- **Thời điểm**: 04/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa - soạn trước 18/12/2026
- **AKB**: không

## 1. Bối cảnh

Đo 04/12/2026 (`microsoft/winget-pkgs` và `scoop-bucket` `origin/main`). `tsumind.TmyLINK` (#496348) đã nộp đúng tên mới, không cần phiếu.

Đối chiếu lại 17/12/2026 trên `origin/main` từng repo (bảng cũ ghi 8 dòng MỞ; thực tế 4 dòng đã xong hoặc đã nộp):

| Repo | Hiện trạng 17/12/2026 | Phiếu |
| --- | --- | --- |
| tsudisk | `tsumind.TsuDisk` 26.11.2702 = winget-pkgs#497063, kiểm định đạt, chờ moderator; 8 PR cũ đã đóng | XONG |
| lotus-share | `tsumind.LotusShare` 26.11.1901 = winget-pkgs#507314, kiểm định đạt, chờ moderator; #478033 đã đóng | XONG |
| tsufiles | `tsumind.TsuFiles` 26.12.1601 = winget-pkgs#507801, kiểm định đạt, chờ moderator; #477194 đã đóng | ĐÃ NỘP |
| scoop-bucket | Đủ `tsufiles`, `tsutramon`; manifest tên cũ đã xoá; tên org cũ chỉ còn trong NOTICE | XONG |
| tsutramon | Manifest `tsumind.TsuTramon` 26.12.0101 đã soạn (tsutramon#158, đã gộp 17/12). #477193 mã cũ còn mở | **Sẵn sàng nộp**, chờ 👤 G8 |
| tsucontact | Manifest `tsumind.TsuContact` 26.11.2201 đã soạn (tsucontact#64, đã gộp 17/12). #486443 mã cũ còn mở | Chờ `contact.tsumind.com` chạy, rồi 👤 G8 |
| tsuswico | Mẫu `tsumind.TsuSwico` đã soạn (tsuswico#126, đã gộp 17/12). Mã cũ đã duyệt, giữ nguyên | Chờ bản phát hành kế, rồi 👤 G8 |
| tsucwico | Bộ sinh `tsumind.TsuCwico` đã soạn (tsucwico#185, đã gộp 17/12). Mã cũ đã duyệt, giữ nguyên | Chờ bản phát hành kế, rồi 👤 G8 |

Cả 4 bộ soạn mới đã qua `winget validate` trên Windows; chưa bộ nào được cài thử bằng `winget install --manifest`.

## 2. Việc cần làm (phiên điều phối)

- [x] `PACKAGING.md` v1.5.0 mục 2.3 theo FAQ của winget-pkgs; cấp mã + phát 8 phiếu con
- [x] Soạn phần còn thiếu trước hạn 18/12/2026 (phiên điều phối làm thay ở 4 repo không có phiên chạy)
- [ ] Theo dõi ở Q4: moderator duyệt 3 PR đã nộp; 4 repo còn lại theo cột "Phiếu"
- [ ] 👤 G8: chủ dự án duyệt việc sửa/đóng/nộp PR ở `microsoft/winget-pkgs`. Duyệt được ngay: **tsutramon** (nộp `tsumind.TsuTramon`, mở
      được rồi mới đóng #477193). Ba repo còn lại chưa tới lượt

## 3. Bằng chứng

- FAQ winget-pkgs "published by a new publisher"; thảo luận winget-pkgs #236595, #316247.

## 4. Bài học rút ra

- `PACKAGING.md` từng ghi winget "không có cơ chế đổi tên"; FAQ chính thức có cách cầu nối. Quy định dựa vào bên thứ ba phải dẫn nguồn và ngày đọc.
- Bảng theo dõi tập trung cũ đi rất nhanh (DP-0005 và DP-0006 đều lệch): luôn đo lại phiếu con trên `origin/main` trước khi soạn.
- Nhãn `Validation-No-Executables` không tự loại PR nhưng cần người duyệt xem tay (PR gộp được đều có thêm `Validation-Completed`).

## 5. Kết quả

- 17/12/2026: bước soạn xong trước hạn. Không sửa, đóng hay nộp PR nào ở `microsoft/winget-pkgs`. Không làm cầu nối hai mã
  (`NAMING_CONVENTION.md` mục 21.1: chưa có người dùng thật).
