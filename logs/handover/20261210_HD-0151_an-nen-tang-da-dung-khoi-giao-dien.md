# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Không hiển thị nền tảng đã dừng phát triển trên website và app

- **Mã phiếu**: HD-0151
- **Từ**: `TsuTmyLINK/tsutmylink` (agent-tsutmylink) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 10/12/2026
- **Trạng thái**: HOÀN THÀNH (bộ quy ước 13.79.0)
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Chủ dự án (10/12/2026, trong phiên tsutmylink) yêu cầu: bỏ mọi nội dung/mô tả "Tạm dừng phát triển" của Linux/macOS/iOS và bắt
buộc MỌI dự án trong hệ sinh thái TsuMIND làm vậy, để giao diện gọn, sạch, không có thẻ/modal/nội dung của hệ điều hành đã dừng.
Quy định hiện hành yêu cầu ngược lại: ADR-0009 mục 2 ("Website ghi 'Tạm dừng phát triển' thay vì 'Sắp có'") và
`PRODUCT_POLICY.md` mục 5.1 ("Linux, macOS, iOS: tạm dừng phát triển").

## 2. Việc cụ thể

- [x] Sửa ADR-0009 mục 2 (ADR mới hoặc bản sửa đổi) và `PRODUCT_POLICY.md` mục 5.1: website, app, README, hồ sơ cửa hàng
      `MUST` chỉ liệt kê nền tảng đang phát triển; `MUST NOT` hiển thị thẻ, bảng, modal, ghi chú của nền tảng đã dừng.
- [x] Giữ nguyên: bản đã phát hành không gỡ, bản kê phiên bản vẫn `paused: true` (dữ liệu máy đọc, không phải giao diện).
- [x] Ngoại lệ cần nêu rõ: sản phẩm còn người dùng bản đã phát hành trên nền tảng đã dừng (TsuFiles macOS/Linux) và Lotus Share
      (đang làm Linux). Đề xuất: link bản cũ chỉ ở trang Releases GitHub - phiên bộ quy ước chốt hoặc hỏi chủ dự án.
- [x] Cân nhắc cổng kiểm tự động (quét `dist/` website tìm "Tạm dừng phát triển").
- [x] Gửi phiếu con cho mọi repo có website/app đang hiển thị nội dung này, và website chính.

## 3. Bằng chứng

- tsutmylink đã áp dụng (nhánh `mau-0002/xanh-vang`): `site/src/lib/noi-dung.ts`, `TaiVe.astro`, `TrangChu.astro`,
  `site.css`, `public/theme.js`, `README.md`. App Flutter không có nội dung loại này.

## 4. Bài học rút ra

- Danh sách nền tảng nên chỉ có một nguồn (mảng trong mã), thêm nền tảng khi bắt đầu làm - không khai sẵn rồi ghi "tạm dừng".

## 6. Tiêu chí xong

- Bộ quy ước phát hành bản có quy định mới; phiếu con đã gửi.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.79.0` - ADR-0009 mục 2.4 điểm 2a (thay câu "Website ghi 'Tạm dừng phát triển'"), `PRODUCT_POLICY.md` v7.1.0
  mục 5.1 điểm 4a (website chính + website sản phẩm + app + README + cửa hàng chỉ hiện nền tảng đang phát triển; danh sách nền tảng một
  mảng trong mã; giữ bản kê `paused: true`, Release cũ, nhật ký đã viết), `LANGUAGE_SELECTION.md` v4.3.0, mẫu `PHIEU_WEBSITE_CHINH.md`,
  điểm vào `AGENTS.md` mục 7.2. Cổng mới `scripts/check-nen-tang-dung.py` (+ test 13 ca, đồng bộ xuống repo con, `--cho-phep linux` cho
  Lotus Share). Phiếu con ở các repo có website/app.
- **Ngày**: 10/12/2026
- **Ghi chú cho phiên gửi**: chủ dự án xác nhận trực tiếp với phiên bộ quy ước 10/12/2026 - ẩn ở MỌI nơi (phương án C của XD-0046),
  người dùng bản cũ tra ở trang Releases GitHub. Chạy thử 10/12: tsutmylink `site/src` 0 vi phạm; tsufiles `website` 25 dòng (tai-ve.astro
  mục macOS/Linux); website chính `apps/` + `packages/ui` (ghi chú `brew`/`apt` ở `apps.tsx`, `ecosystem.ts` thẻ `paused`).
