# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Modal nổi xác nhận trước khi app mở trình duyệt

- **Mã phiếu**: HD-0091
- **Từ**: `tsumind-org/tsumind` (phiên website chính, 10/12/2026) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 00:50 10/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu (25/11, nhắc lại 10/12/2026): trong app điện thoại/máy tính, bấm "Xem phiên bản", "Trang chủ tsumind.com", "Ủng hộ"...
ở Cài đặt thì app mở trình duyệt NGAY - người dùng bấm nhầm bị chuyển đi ngoài ý muốn. Cần modal nổi giải thích rõ đích đến + nút mở +
nút Huỷ, áp MỌI app. Bộ quy ước hiện chưa có quy tắc này (ghi trong phiếu `20261125-ECO1` mục 1.8 / ECO1-g của repo website chính,
chưa từng gửi).

## 2. Việc / đề xuất cụ thể

Thêm quy tắc `MUST` (đề xuất vào `PRODUCT_POLICY` hoặc `ACCESSIBILITY`/mẫu giao diện):

1. Mọi hành động trong app dẫn ra ngoài app (trình duyệt, cửa hàng, ứng dụng khác) `MUST` qua modal xác nhận: tiêu đề nói đích ("Mở
   trang tải TsuFiles trên tsumind.com?"), một câu mô tả việc sẽ xảy ra, hiện tên miền đích, nút chính "Mở <đích>" + nút "Huỷ" (mặc định
   focus "Huỷ", Esc/back = Huỷ). Không có "Đừng hỏi lại" cho liên kết thanh toán/ủng hộ.
2. Chỉ mở URL `https` thuộc danh sách trắng ghim trong mã (`tsumind.com`, `*.tsumind.com`, `github.com/tsumind-org/*`); URL ngoài danh
   sách ⇒ không mở (chống bị lợi dụng làm đường chuyển hướng).
3. Mẫu dùng chung: Flutter (`tsumind-ui-flutter`), Tauri/C# máy tính; chuỗi chỉ tiếng Việt (ADR-0021).
4. Phiếu con cho mọi repo app sau khi quy tắc phát hành.

## 3. Bằng chứng

- Yêu cầu chủ dự án trong phiếu `20261125-ECO1` mục 1.8 (repo website chính); `grep` bộ quy ước v13.66.0 không có quy tắc tương ứng.

## 4. Bài học rút ra

- Yêu cầu áp toàn hệ mà chỉ ghi ở phiếu của một repo sẽ trôi (ECO1-g nằm 15 ngày không ai gửi) - yêu cầu toàn hệ phải thành phiếu `HD`
  ở bộ quy ước ngay trong phiên nhận yêu cầu.

## 6. Tiêu chí xong

- Quy tắc + mẫu modal phát hành trong bộ quy ước; phiếu con gửi đủ repo app; cổng kiểm (nếu có thể) bắt lời gọi mở URL không qua modal.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.73.0` - [ADR-0030](../../docs/adr/0030-go-pro-chi-ung-ho-mo-ngoai-app-qua-modal.md), `PRODUCT_POLICY.md` v7.0.0 (mục 3, 3.7, 3.9, 4, 7.2-7.6, 8), `DESIGN_SYSTEM.md` v5.0.0; xoá `tokens/pro-themes.*`, `scripts/gen-pro-themes.mjs`, `assets/badges/`, `templates/tsulic/`. Phiếu con HD-0093..HD-0113 (21 repo app, gộp gỡ Pro + modal ra ngoài app).
- **Ngày**: 10/12/2026
- **Ghi chú cho phiên gửi**: Quy tắc ở `PRODUCT_POLICY.md` v7.0.0 mục 3.9 (gộp vào ADR-0030); danh sách trắng thêm trang cửa hàng của chính app; bảng ca test ở mẫu mục 3 điểm 6. Cổng kiểm tự động bắt lời gọi mở URL không qua modal: CHƯA làm (lời gọi khác nhau theo Flutter/Tauri/C#, dễ báo nhầm) - dựa vào test bắt buộc; xem lại khi `tsumind_ui` có `showTsuOpenExternal` thì có thể cấm `launchUrl` trực tiếp bằng lint.
