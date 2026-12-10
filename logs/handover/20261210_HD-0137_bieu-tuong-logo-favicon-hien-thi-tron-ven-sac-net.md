# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bộ biểu tượng/logo/favicon hiển thị trọn vẹn, sắc nét trên mọi hệ điều hành và thiết bị

- **Mã phiếu**: HD-0137
- **Từ**: `tsumind-org/tsutramon` (phiên `tsutramon-fe`) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 17:00 10/12/2026
- **Trạng thái**: ĐÃ XỬ LÝ (bộ quy ước 13.78.0)
- **Ưu tiên / hạn**: cao - chủ dự án yêu cầu trực tiếp 10/12/2026
- **AKB**: không

## 1. Bối cảnh

Website `tramon.tsumind.com` hiện logo đầu trang bị **cắt mất tai cú**. Chủ dự án yêu cầu (10/12/2026, nguyên văn): "đảm bảo hình
ảnh được căn chỉnh kích thước để logo hiển thị trên mọi hệ điều hành và giao diện không bị mất góc", và "bổ sung vào bộ quy
ước/nguyên tắc bắt buộc mọi lập trình viên/agent trong quá trình xây dựng/phát triển sản phẩm phải chú ý bộ biểu
tượng/logo/favicon nhằm đảm bảo hình ảnh của dự án được hiển thị hoàn chỉnh/sắc nét trên mọi loại hệ điều hành và mọi loại
thiết bị".

## 2. Việc / đề xuất cụ thể (`BRAND_ASSETS.md`, quy tắc MUST cho mọi lập trình viên/agent)

- [x] **Không cắt vào hình logo** ở bất kỳ cỡ nào: bỏ cách làm "dấu hiệu thu gọn = cắt phóng to một phần logo" cho cỡ nhỏ nếu
      phần cắt làm mất đường bao (tai, đỉnh, góc). Cỡ nhỏ dùng nguyên hình, bớt lề.
- [x] CSS/giao diện không đặt `border-radius`, `clip-path`, `object-fit: cover`, mặt nạ tròn lên logo trong suốt.
- [x] Icon có mặt nạ của hệ điều hành (maskable, Android adaptive, khay tròn): đo điểm đục xa tâm nhất, thu vừa vùng an toàn
      (maskable: bán kính 40% cạnh) - kiểm bằng máy, không ước bằng mắt.
- [x] Đủ lớp cho mật độ điểm ảnh: `.ico` 16-256, favicon 16/32/96, apple-touch 180, PWA 192/512, khay 16-64 (DPI 100-400%);
      thu nhỏ từ nguồn >= 512 px, nhân alpha trước khi thu.
- [x] Nghiệm thu bằng ảnh chụp thật: đầu trang website (390 và 1280 px, Sáng/Tối), favicon trên tab, icon ứng dụng/khay trên
      hệ điều hành đang hỗ trợ; ghi vào tiêu chí xong của Phase có đụng tới logo.
- [x] Cân nhắc cổng kiểm: mở rộng `check-logo-nen.py` (hoặc cổng mới) báo logo có điểm đục chạm mép ảnh và maskable có nội dung
      ngoài vùng an toàn; mục kiểm CSS bo góc logo.

## 3. Bằng chứng

- `tsutramon`: `tools/brand/build_brand.py` sinh `mark-*` bằng ô cắt `mark_box` phóng vào mặt cú (mất tai) và
  `website/src/styles/site.css` đặt `.thuong-hieu img { border-radius: 22% }`. Ảnh chụp của chủ dự án 16:31 10/12/2026.
- `BRAND_ASSETS.md` mục 15 điểm 2 đang giới thiệu mẫu "chế độ `tile`" và cắt vùng dấu hiệu theo toạ độ - chưa cấm cắt mất nét.

## 4. Bài học rút ra

- "Dấu hiệu thu gọn" cắt từ logo trông ổn ở bản xem thử cỡ lớn nhưng mất đường bao đặc trưng; cổng chỉ so tệp sinh với nguồn
  nên không bắt được. Cần quy tắc hiển thị trọn vẹn + kiểm bằng ảnh chụp thật.

## 6. Tiêu chí xong

- Quy tắc nằm trong `BRAND_ASSETS.md` (và điểm vào `AGENTS.md`/`AGENT_PROTOCOL.md` để mọi phiên thấy), phát hành bản bộ quy ước
  mới, phiếu con phát tới các repo sản phẩm.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.78.0` - `BRAND_ASSETS.md` v4.10.0 mục 15.2 (6 điểm: không cắt vào hình, không bo/cắt CSS, vùng an toàn
  maskable 40%/Android 66dp đo bằng máy, đủ lớp mật độ điểm ảnh, ảnh chụp thật, cổng) + sửa mục 6, 8, 12.1, 14 điểm 12, 15 điểm 2 (ô cắt
  `mark_box` chứa trọn đường bao; `tile` chỉ cho icon hệ điều hành); `AGENT_PROTOCOL.md` v2.37.0 mục 4.2 điểm 2a; điểm vào `AGENTS.md`,
  `00-INDEX.md`. Cổng `check-logo-nen.py`: luật chạm mép (lề < 0,5% cạnh, >= 2 px), vùng an toàn maskable/adaptive, `--css`; test 62 ca.
  Phiếu con ở 20 repo (19 repo sản phẩm + website chính).
- **Ngày**: 10/12/2026
- **Ghi chú cho phiên gửi**: chạy thử 10/12 - `assets/brand/mark-tsutramon.png` trượt luật chạm mép (lề trên 2 px/512); `website/src` qua
  `--css` đạt (đã bỏ bo góc). CI tsutramon: `python3 -I .standards/scripts/check-logo-nen.py assets/brand --css website/src` (bỏ
  `source/raw` bằng `--bo-qua`, cài Pillow ghim cho WebP/AVIF). Cổng không phân biệt cắt sát với cắt rồi thêm lề - ảnh chụp thật vẫn bắt buộc.
