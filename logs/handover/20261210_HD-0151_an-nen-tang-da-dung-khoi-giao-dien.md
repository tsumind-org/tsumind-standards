# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Không hiển thị nền tảng đã dừng phát triển trên website và app

- **Mã phiếu**: HD-0151
- **Từ**: `TsuTmyLINK/tsutmylink` (agent-tsutmylink) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 10/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Chủ dự án (10/12/2026, trong phiên tsutmylink) yêu cầu: bỏ mọi nội dung/mô tả "Tạm dừng phát triển" của Linux/macOS/iOS và bắt
buộc MỌI dự án trong hệ sinh thái TsuMIND làm vậy, để giao diện gọn, sạch, không có thẻ/modal/nội dung của hệ điều hành đã dừng.
Quy định hiện hành yêu cầu ngược lại: ADR-0009 mục 2 ("Website ghi 'Tạm dừng phát triển' thay vì 'Sắp có'") và
`PRODUCT_POLICY.md` mục 5.1 ("Linux, macOS, iOS: tạm dừng phát triển").

## 2. Việc cụ thể

- [ ] Sửa ADR-0009 mục 2 (ADR mới hoặc bản sửa đổi) và `PRODUCT_POLICY.md` mục 5.1: website, app, README, hồ sơ cửa hàng
      `MUST` chỉ liệt kê nền tảng đang phát triển; `MUST NOT` hiển thị thẻ, bảng, modal, ghi chú của nền tảng đã dừng.
- [ ] Giữ nguyên: bản đã phát hành không gỡ, bản kê phiên bản vẫn `paused: true` (dữ liệu máy đọc, không phải giao diện).
- [ ] Ngoại lệ cần nêu rõ: sản phẩm còn người dùng bản đã phát hành trên nền tảng đã dừng (TsuFiles macOS/Linux) và Lotus Share
      (đang làm Linux). Đề xuất: link bản cũ chỉ ở trang Releases GitHub - phiên bộ quy ước chốt hoặc hỏi chủ dự án.
- [ ] Cân nhắc cổng kiểm tự động (quét `dist/` website tìm "Tạm dừng phát triển").
- [ ] Gửi phiếu con cho mọi repo có website/app đang hiển thị nội dung này, và website chính.

## 3. Bằng chứng

- tsutmylink đã áp dụng (nhánh `mau-0002/xanh-vang`): `site/src/lib/noi-dung.ts`, `TaiVe.astro`, `TrangChu.astro`,
  `site.css`, `public/theme.js`, `README.md`. App Flutter không có nội dung loại này.

## 4. Bài học rút ra

- Danh sách nền tảng nên chỉ có một nguồn (mảng trong mã), thêm nền tảng khi bắt đầu làm - không khai sẵn rồi ghi "tạm dừng".

## 6. Tiêu chí xong

- Bộ quy ước phát hành bản có quy định mới; phiếu con đã gửi.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
