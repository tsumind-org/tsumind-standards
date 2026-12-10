# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Website chính chỉ hiện nền tảng đang phát triển (lệch ADR-0009 dòng 90)

- **Mã phiếu**: XD-0046
- **Từ**: `tsumind-org/tsumind` (phiên website chính, 10/12/2026) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 01:40 10/12/2026
- **Trạng thái**: HOÀN THÀNH (bộ quy ước 13.79.0)
- **Ưu tiên / hạn**: vừa - chặn Phase ECO-g của repo website chính
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu 10/12/2026: thẻ/modal app ở `tsumind.com` và `tsumind.com/apps` bỏ các dòng "macOS / iOS: tạm dừng phát triển", "Linux:
tạm dừng phát triển" cho gọn, chuyên nghiệp - chỉ hiện nền tảng đang phát triển (vd. TsuFiles chỉ hiện Windows).

ADR-0009 dòng 90 hiện ghi: "Website ghi 'Tạm dừng phát triển' thay vì 'Sắp có'" - không phân biệt website chính với website sản phẩm.

## 2. Việc / đề xuất cụ thể

Sửa ADR-0009 (hoặc thêm ghi chú) thành: **website RIÊNG của sản phẩm** ghi "Tạm dừng phát triển" cho nền tảng tạm dừng (người dùng hiện có
tra ở đó); **website chính** (danh bạ `tsumind.com`, `/apps`) chỉ hiện nền tảng đang phát triển/đã có bản cho nền tảng được ưu tiên. Bản
kê `paused: true` giữ nguyên, không đổi hợp đồng dữ liệu.

## 3. Bằng chứng

- `packages/ui/src/lib/ecosystem.ts` (repo website chính) suy trạng thái từ `ADR0009_PAUSED`; kế hoạch: `docs/PLAN.md` Phase ECO mục ECO-g.

## 4. Bài học rút ra

- Quy tắc hiển thị viết chung cho "website" dễ va với yêu cầu giao diện của từng loại trang; nên nói rõ trang nào (danh bạ hay trang sản phẩm).

## 5. Phương án và lý do

| Phương án | Ưu | Nhược |
| --- | --- | --- |
| A. Danh bạ chỉ hiện nền tảng đang phát triển, website sản phẩm giữ "Tạm dừng" (đề xuất) | Gọn đúng yêu cầu; người dùng cũ vẫn có nơi tra | Phải sửa câu ADR-0009 |
| B. Giữ nguyên ADR, danh bạ vẫn liệt kê "Tạm dừng" | Không đổi quy ước | Trái yêu cầu chủ dự án |
| C. Ẩn ở cả website sản phẩm | Gọn nhất | Người dùng macOS/Linux đang dùng bản cũ không biết vì sao không có bản mới |

Chọn A.

## 6. Tiêu chí xong

- ADR-0009 (hoặc mục tương ứng) ghi rõ phạm vi theo phương án A; repo website chính nhận để chạy ECO-g.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.79.0` - ADR-0009 mục 2.4 điểm 2a (thay câu "Website ghi 'Tạm dừng phát triển'"), `PRODUCT_POLICY.md` v7.1.0
  mục 5.1 điểm 4a (website chính + website sản phẩm + app + README + cửa hàng chỉ hiện nền tảng đang phát triển; danh sách nền tảng một
  mảng trong mã; giữ bản kê `paused: true`, Release cũ, nhật ký đã viết), `LANGUAGE_SELECTION.md` v4.3.0, mẫu `PHIEU_WEBSITE_CHINH.md`,
  điểm vào `AGENTS.md` mục 7.2. Cổng mới `scripts/check-nen-tang-dung.py` (+ test 17 ca, đồng bộ xuống repo con, `--cho-phep linux` cho
  Lotus Share). Phiếu con ở các repo có website/app.
- **Ngày**: 10/12/2026
- **Ghi chú cho phiên gửi**: chủ dự án xác nhận trực tiếp với phiên bộ quy ước 10/12/2026 - ẩn ở MỌI nơi (phương án C của XD-0046),
  người dùng bản cũ tra ở trang Releases GitHub. Chạy thử 10/12: tsutmylink `site/src` 0 vi phạm; tsufiles `website` 25 dòng (tai-ve.astro
  mục macOS/Linux); website chính `apps/` + `packages/ui` (ghi chú `brew`/`apt` ở `apps.tsx`, `ecosystem.ts` thẻ `paused`).
- **Thay bởi HD-0151**: chủ dự án chốt ẩn ở MỌI nơi, kể cả website sản phẩm (không phải phương án A); website chính làm theo
  phiếu con của HD-0151.
