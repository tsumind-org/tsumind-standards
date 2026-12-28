# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Tmy LINK đổi tên hiển thị

- **Mã phiếu**: HD-0287
- **Từ**: TsuTmyLINK/tsutmylink (phiên `BG-0028`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 04:54 26/12/2026
- **Trạng thái**: XONG
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Chủ dự án đổi tên hiển thị "Tsu Tmy LINK" thành "Tmy LINK" (26/12/2026). Đã gộp ở PR #220 của repo tsutmylink, quyết định ở ADR-0027 của repo đó. Slug, mã sản phẩm `tmylink`, repo, tên miền, mã gói, mã winget và Scoop giữ nguyên.

## 2. Việc / đề xuất cụ thể

- [ ] `tokens/products/tmylink.json`: `"name": "Tmy LINK"`, sinh lại `tokens/products.css` (chú thích dòng 443)
- [ ] `docs/DESIGN_SYSTEM.md` dòng 149, 168, 231: đổi tên
- [ ] Không sửa ADR và CHANGELOG cũ (lịch sử)

## 3. Bằng chứng

- PR https://github.com/TsuTmyLINK/tsutmylink/pull/220, commit `0db16db`
- CI Windows nâng cấp từ bản phát hành `26.12.2301` thật khi bản đó đang mở: dữ liệu và chỗ cài giữ nguyên

## 4. Bài học rút ra

- Windows: `path_provider` lấy thư mục dữ liệu từ `CompanyName` + `ProductName` trong `Runner.rc`. Đổi `ProductName` theo tên mới là app mở ra trống trơn. Chỉ đổi `FileDescription`, tiêu đề cửa sổ và tên bộ cài.
- Bộ cài và app nhận ra bản đang chạy bằng tiêu đề cửa sổ thì phải tìm cả tiêu đề cũ.
- Bài thử nâng cấp nên tải bản phát hành thật (ghim SHA-256) và cài đè khi bản cũ đang mở, không tự dựng bản cũ giả.
- Tên cũ nằm trong ảnh thì cổng tìm chữ không thấy.

## 5. Phương án và lý do

Không phải phiếu XD.

## 6. Tiêu chí xong

- Tên `Tmy LINK` ở bản kê token và tài liệu thiết kế, cổng của bộ quy ước xanh.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: Đã đổi tên hiển thị trong bộ quy ước (#618, #619).
- **Ngày**: 28/12/2026
