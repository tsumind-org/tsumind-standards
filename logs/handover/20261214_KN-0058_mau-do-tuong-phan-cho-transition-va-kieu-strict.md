# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Mẫu đo tương phản điều hướng báo sai khi app có transition màu / tsconfig strict

- **Mã phiếu**: KN-0058
- **Từ**: tsumind-org/tsuguard (phiên `tsuguard`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 14/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Làm HD-0209.tsuguard: chép `templates/app-ui/web/tuong-phan-dieu-huong.spec.ts` vào khay Tauri (React, Vite, API giả).

## 2. Việc / đề xuất cụ thể

- [ ] Mẫu: sau `page.goto`, chờ chế độ màu áp xong (vd. `html[data-theme]` = chế độ đang đo, hoặc phần tử điều hướng hiện ra) và chèn
      `*, *::before, *::after { transition: none !important; animation: none !important; }` TRƯỚC khi đo.
- [ ] Mẫu: dùng kiểu bộ 4 (`type Mau = [number, number, number, number]`) để qua `noUncheckedIndexedAccess` (tsconfig strict).

## 3. Bằng chứng

- Chế độ Tối, nút "Làm mới": mẫu báo `chữ "Làm mới" 1.12 < 4.5`; màu thật sau khi ổn định: chữ `rgb(237,237,237)` trên nền
  `rgb(15,17,20)` (~16:1). Nguyên nhân: app áp `data-theme` bằng JS sau khi tải + `.btn { transition: background-color }` ⇒ đo giữa lúc chuyển.
- `tsc --noEmit` với `noUncheckedIndexedAccess`: 10 lỗi TS2532/TS2345 ở mẫu.
- Bản đã sửa: `apps/tray/e2e/tuong-phan-dieu-huong.spec.ts` trong tsuguard PR #56.

## 4. Bài học rút ra

- Đo màu bằng `getComputedStyle` phải ở trạng thái tĩnh; app có transition cho dương tính giả ngẫu nhiên theo tốc độ máy CI.

## 5. Phương án và lý do

Không áp dụng (phiếu KN).

## 6. Tiêu chí xong

- Mẫu sửa hai điểm trên.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: mẫu `templates/app-ui/web/tuong-phan-dieu-huong.spec.ts`: hằng `CHE_DO_DA_AP` (chờ dấu hiệu chế độ đã áp, mặc định `null`), chờ phần tử điều hướng, chèn `transition/animation: none !important`, chờ 2 khung hình rồi mới đo; kiểu bộ 4 `Mau` - đã kiểm `tsc --noEmit` với `strict` + `noUncheckedIndexedAccess` (cả khi có và không có bộ chọn). `TESTING_QUALITY.md` v2.7.0 mục 5 ghi bài học đo ở trạng thái tĩnh.
- **Ngày**: 15/12/2026 (bộ quy ước v13.95.0)
- **Ghi chú cho phiên gửi**: bản riêng ở tsuguard PR #56 có thể giữ; lần đồng bộ sau đối chiếu với mẫu mới.
