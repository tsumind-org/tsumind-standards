# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Đổi tên gói ở kho làm gãy workflow CI của bên dùng

- **Mã phiếu**: KN-0023
- **Từ**: `tsumind-org/tsumind` (phiên `tsudev-5d`) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 05/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: thường
- **AKB**: `LES-20261205-0301-7acf`, `LES-20261205-0301-9c19`

## 1. Bối cảnh

Scoop bucket và Homebrew tap đổi tên gói theo HD-0007 (`tsudev-trafficmonitor` ⇒ `tsutramon`, `tsudev-files` ⇒ `tsufiles`...), xoá tên
cũ không cầu nối. Phiếu WEB-0004/LO-0011 gửi website liệt kê mã + tài liệu, nhưng website còn `.github/workflows/install-scripts.yml`
cài THẬT gói `tsudev-trafficmonitor` ⇒ job `install.ps1 - Windows` đỏ ở PR kế tiếp (và trên `main`) ngay khi catalog đổi.
Thêm: phép kiểm âm `test ! -e /etc/apt/sources.list.d/tsudev.list` sẽ xanh giả sau khi đổi tên tệp kho.

## 2. Đề xuất

- [ ] `PACKAGING.md` (mục đổi tên gói) + mẫu `PHIEU_WEBSITE_CHINH.md`: phiếu đổi tên gói có dòng bắt buộc "workflow CI / test tích hợp
      của bên dùng có cắm tên gói cũ" và lệnh gợi ý `grep -rn '<tên-cũ>' .github/ apps/ packages/ scripts/`.
- [ ] Ghi rõ: phép kiểm âm theo tên tệp (`test ! -e ...`) phải đổi cùng đợt, nếu không thành xanh giả.
- [ ] Tệp đã ký phục vụ tĩnh (tuyên bố liên tục khoá, DISTRIBUTION_TRUST 2.1): mẫu README `lien-tuc-khoa` thêm bước "đưa thư mục vào
      `.prettierignore`" - lint-staged `prettier --write *.json` khi commit sẽ phá chữ ký.

## 3. Bằng chứng

PR tsumind-org/tsumind #495 (run 47412853894, job `install.ps1 - Windows`), PR #496 (DP-0005).

## 4. Bài học rút ra

- Danh sách "nơi dùng tên gói" phải gồm cả CI của bên dùng, không chỉ mã và tài liệu.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**: `PACKAGING.md` mục 2.2 và `templates/lien-tuc-khoa/README.md`.
- **Ngày**: 23/12/2026

**KHÔNG LÀM**: sửa mẫu `PHIEU_WEBSITE_CHINH.md`: nghĩa vụ báo bên dùng đã nằm ở `PACKAGING.md` mục 2.2, không lặp lại.
