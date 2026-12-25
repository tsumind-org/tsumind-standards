# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - mã cấp tuần tự bị trùng khi có nhiều máy

- **Mã phiếu**: XD-0100
- **Từ**: tsumind-org/app-lich (máy `dell`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 25/12/2026
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Mã phiếu và mã `PRJ-NNNN` cấp tuần tự từ sổ riêng của từng máy (`so-phieu.tsv`, `projects-map.tsv`). Hai máy không chia sẻ sổ
thì cấp ra cùng một mã. Phiếu `XD-TTEBS` của app-lich (11/12/2026) đã nêu cho `PRJ` nhưng chưa tới được bộ quy ước.

## 2. Việc / đề xuất cụ thể

- [x] Chọn cách cấp mã không trùng giữa các máy, cho cả mã phiếu và `PRJ`.
- [x] Sửa `docs/PROJECTS_LAYOUT.md` dòng 95, nơi vẫn ghi cấp tuần tự từ bản đồ máy.
- [ ] Sổ của máy `dell` còn dòng `XD-0098` cho phiếu đã đổi mã thành `XD-0099`: phiên điều phối dọn dòng đó.

## 3. Bằng chứng

- `tsumind`, `logs/STATE.md` dòng 11 trên nhánh chính: `XD-0098` là việc DNS của tsucontact.
- Máy `dell`, `so-phieu.tsv`: `XD-0098` cấp ngày 25/12/2026 cho phiếu trang quyền riêng tư của TsuLich.
- app-lich dùng `PRJ-0101`, tự tách dải `01xx` để tránh trùng.

## 4. Bài học rút ra

- Trước khi dùng mã vừa cấp, tìm mã đó trên nhánh chính của repo nhận.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Mỗi máy một dải số | Không cần mạng, không chờ nhau | Mã mang chút ý nghĩa | app-lich |
| `tsu-phieu moi` tìm mã trên GitHub trước khi cấp | Dải số liền mạch | Cần mạng, vẫn hở khi hai máy cấp cùng lúc | - |

## 6. Tiêu chí xong

- Hai máy cấp mã liên tiếp mà không trùng, có test.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (`v13.154.0`): mỗi máy một dãy số theo số dư khi chia 4 (`vp` 1, `dell` 2, `lm` 3), cho mã phiếu và `PRJ` (`tsu-phieu prj`); ADR-0017 mục 2.1,
  `PROJECTS_LAYOUT.md` mục 4, test ba máy cấp cùng lúc. Máy `dell`, `lm` phải lấy `tsu-phieu` bản này thì luật mới có tác dụng.
- **Còn ở máy `dell`**: dòng `XD-0098` thừa trong sổ máy đó không gây trùng nữa, phiên máy đó tự dọn; máy này không ghi vào sổ của máy khác.
- **Ngày**: 25/12/2026
