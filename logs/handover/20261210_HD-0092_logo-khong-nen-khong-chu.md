# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Logo sản phẩm không nền, không chữ thừa

- **Mã phiếu**: HD-0092
- **Từ**: `tsumind-org/tsumind` (phiên website chính, 10/12/2026) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 01:40 10/12/2026
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu 10/12/2026: logo trong thẻ app ở `tsumind.com` và `/apps` phải bỏ màu nền (vd. TsuScan đang có nền) mà vẫn sắc nét,
không vỡ; và đưa vào bộ quy ước để MỌI website/phần mềm/tool/app loại bỏ màu nền + chữ không cần thiết bên trong ảnh logo, cho đồng bộ
toàn hệ.

## 2. Việc / đề xuất cụ thể

Thêm quy tắc `MUST` (đề xuất vào sổ tay nhận diện/`BRANDING` hoặc `PRODUCT_POLICY` mục website):

1. Mỗi repo sản phẩm giữ logo nguồn: **SVG** (ưu tiên) hoặc PNG/WebP **nền trong suốt** >= 512 px; KHÔNG nền màu/khung, KHÔNG chữ (tên sản
   phẩm, khẩu hiệu) bên trong ảnh - tên đặt bằng chữ HTML/giao diện cạnh logo. Ngoại lệ: biểu tượng ứng dụng của hệ điều hành/cửa hàng
   (icon launcher Android, `.ico` Windows, ảnh cửa hàng) theo yêu cầu nền tảng - giữ riêng, đặt tên rõ.
2. Có bản cho hai chế độ khi logo tối/sáng không đủ tương phản (`-light`/`-dark`), như `swico.svg`/`swico-light.svg` hiện có.
3. Xử lý ảnh raster: không phóng to, không nén mất dữ liệu khi tách nền; tách nền màu đồng nhất bằng ngưỡng + khử răng cưa ở kích thước gốc,
   hoặc vẽ lại vector.
4. Cổng kiểm đề xuất: script dò ảnh logo còn nền (4 góc alpha = 255 cùng màu) chạy trong CI của repo có website.
5. Phiếu con cho mọi repo sản phẩm gửi logo trong suốt về repo website chính (`packages/ui` dùng ở thẻ app).

## 3. Bằng chứng

- `apps/frontend-main/public/eco/*` của repo website chính (26 tệp) - một số ảnh raster có nền màu; kế hoạch xử lý ở `docs/PLAN.md`
  Phase ECO mục ECO-a0.

## 4. Bài học rút ra

- Logo nằm trong nhiều nơi (thẻ app, menu hệ sinh thái, website sản phẩm, icon app) mà không có chuẩn tệp nguồn ⇒ mỗi nơi xử lý một kiểu,
  lệch nhau. Một nguồn (repo sản phẩm) + một chuẩn tệp giải quyết tận gốc.

## 6. Tiêu chí xong

- Quy tắc phát hành trong bộ quy ước; phiếu con gửi đủ repo sản phẩm; repo website chính nhận được logo trong suốt cho mọi thẻ app.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.75.0` - `docs/BRAND_ASSETS.md` v4.9.0 mục 15.1 (điểm 1-5 theo đề xuất, thêm ngoại lệ chữ lồng là chính dấu
  hiệu) + checklist mục 14 điểm 11; cổng `scripts/check-logo-nen.py` (đồng bộ xuống repo con) + test 28 ca trong CI. Phiếu con HD-0115..HD-0134
  ở 20 repo sản phẩm (qulythuchi, sound-db, app-la-ban, tsudisk, tsutramon, tsuswico, tsucwico, lotus-share, tsuscan, tsufiles, tsucontact,
  tsuguard, tsutmylink, tsulink, 6 game TsuGameLabs) - mỗi repo giao logo trong suốt qua phiếu `WEB` cho website chính.
- **Ngày**: 10/12/2026
- **Ghi chú cho phiên gửi**: cổng thay được `eco:logo-kiem` dự kiến ở ECO-a0: `python3 -I .standards/scripts/check-logo-nen.py --min-px 128
  apps/frontend-main/public/eco/` (bản phục vụ 128 px; cần Pillow ghim cho WebP). Chạy thử 10/12: TsuScan + 6 game `game-*.webp` còn ô nền
  (góc trong suốt nhưng ô bo góc đục - luật "4 góc" một mình bỏ sót, nên cổng dò thêm vòng viền thụt 8%). `trafficmonitor.webp` đục 94% nhưng
  viền nhiều màu nên cổng không kết luận - soát bằng mắt.
