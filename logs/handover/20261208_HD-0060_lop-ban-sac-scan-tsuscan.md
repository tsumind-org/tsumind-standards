# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Lớp bản sắc `tokens/products/scan.json` cho TsuScan

- **Mã phiếu**: HD-0060
- **Từ**: `tsumind-org/tsuscan` (phiên agent-scan P11) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 08/12/2026
- **Trạng thái**: ĐÓNG (08/12/2026, bộ quy ước 13.59.0)
- **Ưu tiên / hạn**: vừa - trước khi `scan.tsumind.com` ra mắt chính thức (không chặn deploy: trang tự dùng màu nền TsuMIND tới khi có lớp)
- **AKB**: không

## 1. Bối cảnh

P11 dựng website `scan.tsumind.com` (`apps/site`, PR P11 của repo tsuscan). Theo `PRODUCT_POLICY.md` 5.1 điểm 2 và `DESIGN_SYSTEM.md` 1.2.1,
website nạp `.standards/tokens/tokens.css` + `products.css` và chọn lớp bằng `<html data-product="scan">`, không chép mã màu vào CSS riêng.
Bộ quy ước `v13.54.0` chưa có `tokens/products/scan.json` (hay `tsuscan.json`) ⇒ hiện trang rơi về màu nền TsuMIND.

## 2. Việc / đề xuất cụ thể

- [ ] Thêm lớp bản sắc cho TsuScan (`id` đề xuất `scan`, khớp `data-product="scan"` đã đặt sẵn ở website; đổi `id` thì báo lại để sửa
      `apps/site/src/layouts/Trang.astro` + `scripts/check-dist.mjs`).
- [ ] Chọn sắc theo luật vòng trầm ADR-0016. Gợi ý gốc: logo TsuScan (cú + tia quét) màu **xanh điện** (ước lượng bằng mắt gần `#2F8BFF`) trên nền navy `#0F243F`
      (`assets/brand/brand.json` repo tsuscan) - nhưng sắc này sát `tsumind` (H 249), `tsudev` (H 233), `cwico` (H 212). Phiên bộ quy ước quyết sắc
      đạt cổng (vd. xanh lơ tia quét, hoặc giữ xanh điện nhưng lệch độ bão hoà theo ADR-0016) và ghi `seed.source`.
- [ ] Gợi ý thuộc tính bố cục: `layout` hợp trang chủ "bản chạy thử" (hero là khung so sánh trước/sau), `motif` gợi "tia quét" (đường sáng chạy dọc).
- [ ] Sinh lại `products.css`, phát hành bản quy ước; tsuscan sẽ sync và kiểm website (axe Sáng/Tối, `check:theme`).

## 3. Bằng chứng

- `apps/site/src/layouts/Trang.astro` (repo tsuscan): `<html lang="vi" data-theme="dark" data-product="scan">`.
- `grep -c scan .standards/tokens/products.css` ⇒ 0 ở `v13.54.0`.

## 4. Bài học rút ra

- Website sản phẩm có thể đặt `data-product="<id>"` trước khi bộ quy ước có lớp: không có lớp thì CSS rơi về token nền, sync xong tự nhận màu,
  không phải sửa repo sản phẩm - giúp website không bị chặn bởi việc chọn màu.

## 6. Tiêu chí xong

- `tokens/products/scan.json` + `products.css` có `:root[data-product="scan"]` (Sáng + Tối) đạt cổng tương phản của bộ quy ước; bản quy ước mới phát hành.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `tokens/products/scan.json` (`id` giữ `scan`): xanh thép `hue` 230, `chroma` 0.04 (`#8CAAB9` Tối / `#506C7A` Sáng),
  `layout: so-sanh` (mới - hero khung trước/sau toàn bề rộng, thanh trượt chạy được bằng bàn phím), `shape: mem`, `motif: tia-quet` (mới - một tia
  sáng dọc mảnh có quầng), `fontDisplay: Lexend`, `fontMono: Chivo Mono`. `products.css` sinh lại; ADR-0016 mục 5 (sàn `chroma` 0.04 + cổng);
  `DESIGN_SYSTEM.md` v4.7.0. Cổng `check-products`, `check-contrast`, `check-standards` ĐẠT.
- **Ngày**: 08/12/2026
- **Ghi chú cho phiên gửi**: vùng xanh đã kín - quét toàn vòng chỉ còn xanh thép C ≤ 0.04 hoặc đồng thau trầm; chủ dự án chọn xanh thép qua tệp
  mẫu. Xanh điện của logo không dùng làm màu nhấn (trùng TsuMIND); logo giữ màu gốc. Gần TsuCwico/TsuDisk (ΔE < 0.08) nên bố cục `so-sanh` +
  bo góc `mem` là bắt buộc - trang chủ dựng theo mục 1.2.2. Sync `13.59.0` rồi chạy axe Sáng/Tối + `check:theme`.
