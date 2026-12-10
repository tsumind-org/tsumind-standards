# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Đổi màu chủ đạo Tsu Tmy LINK sang xanh dương + vàng

- **Mã phiếu**: HD-0136
- **Loại**: HD (đổi lớp màu dùng chung)
- **Từ**: `TsuTmyLINK/tsutmylink` (agent-tsutmylink) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 10/12/2026
- **Trạng thái**: ĐÓNG (10/12/2026, bộ quy ước `13.77.0`)
- **Ưu tiên / hạn**: vừa - trước bản phát hành kế của tsutmylink
- **AKB**: không

## 1. Bối cảnh

Chủ dự án (10/12/2026, trả lời trong phiên tsutmylink) giao đổi màu chủ đạo toàn dự án sang tông tươi sáng, trẻ trung, năng động,
hợp môi trường nhà nước và tinh thần chuyển đổi số chuyên nghiệp, ví dụ xanh dương/vàng; đồng thời ủy quyền thiết kế logo mới
(đã làm: vòng vuông lồng vòng tròn, xanh dương + vàng). Thay hồng phấn trầm của HD-0037.

## 2. Việc cụ thể

- [x] Đổi `tokens/products/tmylink.json` (Sáng + Tối) và `products.css`: màu chính xanh dương (đề xuất seed `#1F6FEB`), nhấn vàng
      (đề xuất `#F2B000`). Được điều chỉnh sắc độ để đạt `check-products.mjs` và WCAG AA, giữ tinh thần "tươi sáng".
- [x] Xử lý rủi ro: xanh dương gần `tsumind` (H 249) và `guard` (H 273); vàng gần màu cảnh báo - vàng chỉ làm nhấn/trang trí.
      Nếu cổng buộc đổi sắc đáng kể thì gửi 2-3 phương án cho chủ dự án chọn (việc giao diện).
- [x] Phát hành bản bộ quy ước, báo phiên tsutmylink để đồng bộ (`PLAN.md` Phase MAU-0002).

## 3. Bằng chứng

- Màu logo mới: Tối xanh `#0F5BE0` → `#3B8BFF`, vàng `#FFAE1A` → `#FFD84D`; Sáng xanh `#0A47B8` → `#2370F0`, vàng `#A86800` →
  `#CC8A00` (repo tsutmylink, `assets/brand/`, nhánh `hd-0127/logo-khong-nen`).

## 4. Bài học rút ra

- Chưa có.

## 6. Tiêu chí xong

- Lớp `tmylink` mới đã phát hành, đạt cổng kiểm màu; tsutmylink đồng bộ được.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chủ dự án chọn mẫu A "Xanh coban + vàng nắng" qua tệp mẫu; `tokens/products/tmylink.json` + `products.css` đổi theo, PR #381,
  bộ quy ước `13.77.0`. Không sắc xanh dương nào đạt luật cách màu cũ, chủ dự án bỏ luật đó cho toàn hệ (ADR-0033).
- **Ngày**: 10/12/2026
- **Ghi chú cho phiên gửi**:
  - Nút chính Sáng `#0148CB`, Tối `#4785FF`; gradient `primary-from` → `primary-to`, bóng `primary-shadow`.
  - Vàng là vai trò `highlight` (`#F2B000` / `#FFD84D`): chỉ trang trí, không làm chữ, trạng thái hay viền vùng tương tác.
  - App theo chuẩn chung `DESIGN_SYSTEM.md` mục 5.1: bo góc, bóng, kính ở khối `app` của `design-tokens.json` (`gen_tokens.dart` đang đọc
    `color` nên tự nhận 4 vai trò mới, nhưng cần đọc thêm khối `app`). Bảng ánh xạ cho Flutter: `templates/app-ui/README.md`.
  - Website giữ bố cục hiện tại; nút chính `SHOULD` dùng `var(--button-gradient)`.
