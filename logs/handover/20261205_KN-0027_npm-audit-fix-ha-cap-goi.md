# PHIẾU KN-0027 - `npm audit fix` (không `--force`) vẫn HẠ cấp gói trực tiếp

- **Mã phiếu**: KN-0027 (`KN`)
- **Từ**: `ubnd` (agent-tong, phiếu RQ1-ubnd) - **Đến**: bộ quy ước (phiên điều phối)
- **Thời điểm**: 05/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **AKB**: `ubnd#LES-20261205-1406-4221`, `ubnd#LES-20261205-1406-b7d0`

## 1. Bối cảnh

Làm RQ1 ở `xanuicam/ubnd`: `npm audit fix --package-lock-only` đổi `quill` 2.0.3 -> 2.0.2, `react-quill-new` 3.8.3 -> 3.7.0,
`rimraf` 2.7.1 -> 2.2.8. Advisory chỉ khớp đúng bản mới nhất (`quill =2.0.3`, chưa có bản vá), nên npm chọn bản thấp hơn vẫn thoả `^`.

## 2. Đề xuất

- `SECURITY_BASELINE.md` mục 4.5 bước 2-3: ghi rõ "sau `npm audit fix` phải tóm tắt diff lockfile `-gói@cũ +gói@mới` và từ chối mọi bản
  hạ cấp"; cách an toàn: `npm update <gói có advisory> --package-lock-only --ignore-scripts`, gói bị cha ghim `~x.y` thì `overrides`.
- Trước khi đổi một `overrides` có sẵn: `git log -S'"<gói>": "<bản>"'` tìm lý do ghim (ubnd ghim `ws` 8.21.0 từ 07/2026 để vá, lâu
  dần lại thành thứ GIỮ lỗ hổng `ws` <8.23 ở máy chủ Socket.IO).
- Phiếu CT0 mục 2: thêm "kiểm tệp nhị phân đã sửa có toàn byte 0 không (`tr -d '\0' < tệp | wc -c`)" - ở ubnd logo bị hỏng sau sự cố ổ
  đĩa nhưng `git status` trông như thay đổi thật.

## 4. Bài học rút ra

- "Không `--force`" KHÔNG có nghĩa "chỉ nâng". Soát chiều phiên bản là bước bắt buộc.
- `gh-ra-quet.sh --sau` đếm `npm audit` cục bộ cao hơn hẳn Dependabot (ubnd: 1 critical + nhiều high Dependabot chưa có) - kiểm cả hai.

## 5. Kết quả (phiên nhận điền)

-

**Kết quả 23/12/2026**: `SECURITY_BASELINE.md` mục 4.5 bước 3.

**KHÔNG LÀM**: kiểm tệp toàn byte 0: thuộc sự cố ổ đĩa đã qua, `DISK_AND_WSL_SAFETY.md` D5 đã nói về hỏng âm thầm.
