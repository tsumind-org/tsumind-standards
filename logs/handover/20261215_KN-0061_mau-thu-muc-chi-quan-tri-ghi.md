# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Mẫu "thư mục chỉ quản trị ghi" cho tiến trình chạy quyền quản trị (từ tsufiles LO-0040)

- **Mã phiếu**: KN-0061
- **Từ**: tsumind-standards (phiên điều phối, chủ dự án duyệt bổ sung 15/12/2026) - **Đến**: mọi repo có sản phẩm Windows (phiếu con)
- **Thời điểm**: 15/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026) - phía bộ quy ước; phiếu con theo dõi ở từng repo
- **Ưu tiên / hạn**: cao với repo đang nâng quyền (tsudisk LO-0038, tsuswico LO-0039); còn lại áp khi thêm luồng nâng quyền
- **AKB**: `LES-20261215-0818-5990` (tsufiles), `LES-20261215-0551-4b21` (bộ quy ước)

## 1. Bối cảnh

tsufiles sửa LO-0040 (gỡ bản cài theo máy từng `runas` bản sao trình gỡ trong `%TEMP%`) và phát hiện `%ProgramData%\<Hãng>` không an toàn
làm thư mục cha (người dùng thường tạo trước được). Bộ quy ước v13.95.1 đã có nguyên tắc; v13.95.2 ghi đủ các chi tiết làm nên độ an toàn.

## 2. Mẫu

Mẫu bắt buộc khi tiến trình quản trị cần một thư mục riêng ngoài Program Files (vd. bản sao trình gỡ, gói cập nhật) - `INSTALL_LOCATIONS.md`
v1.4.2 mục 1B điểm 5, mẫu đã chạy: tsufiles `src/TsuFiles.Setup/Platform/AdminOnlyFolder.cs` + luồng gỡ trong `Program.cs` (PR tsufiles #324):

1. Nâng quyền TRƯỚC, chép SAU: `runas` chính tệp trong thư mục cài ở Program Files; tiến trình đã nâng quyền mới tạo thư mục, chép bản sao,
   chạy bản sao KHÔNG `runas` lần hai.
2. Tên ngẫu nhiên `<Sp>-<GUID>` thẳng dưới `%ProgramData%` - KHÔNG dùng `%ProgramData%\TsuMIND` hay `%ProgramData%\<Sp>` cố định (người dùng
   thường tạo trước được và làm chủ).
3. Tạo kèm bảo mật trong một bước: DACL bảo vệ, không kế thừa - SYSTEM + Administrators toàn quyền, Users đọc/chạy, OWNER RIGHTS
   (`S-1-3-4`) đọc/chạy; chủ = nhóm Administrators.
4. Kiểm ngay: không reparse point, chủ là Administrators/SYSTEM, thư mục trống - sai là dừng.
5. Tệp chép vào: chủ = nhóm Administrators.
6. Dọn khi xong; test ca thư mục cùng tên có sẵn (khác chủ / không trống / là liên kết) bị từ chối.

## 3. Bài học rút ra

- Nguyên tắc ("chỉ quản trị ghi") chưa đủ: độ an toàn nằm ở chi tiết (thứ tự nâng quyền, tạo kèm DACL một bước, OWNER RIGHTS, chủ của tệp
  chép vào, kiểm thư mục trống). Bộ quy ước ghi mẫu kèm mã đã chạy để repo khác không phải tự dò lại.

## 4. Kết quả

- **Đã làm**: `INSTALL_LOCATIONS.md` v1.4.2 mục 1B điểm 5 (bộ quy ước v13.95.2); phiếu con KN-0061.<repo> ở 13 repo.
- **Ngày**: 15/12/2026
