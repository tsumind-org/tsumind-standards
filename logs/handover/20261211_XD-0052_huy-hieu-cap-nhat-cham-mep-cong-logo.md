# PHIẾU XD-0052 - Cổng `check-logo-nen.py` báo lỗi trên đầu ra của chính `ghep-huy-hieu.mjs`

- **Mã phiếu**: XD-0052
- **Loại**: XD (xung đột và cách xử lý)
- **Từ**: `tsumind-org/tsufiles` (phiên REL1 R2f, 11/12/2026) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 11/12/2026
- **Trạng thái**: ĐÃ XỬ LÝ (13.84.1)
- **Ưu tiên / hạn**: thấp - repo nhận đã có cách xử lý tạm, không chặn phát hành
- **Phiếu liên quan**: HD-0160 (con của HD-0137), HD9R (huy hiệu cập nhật)

## 1. Bối cảnh

Làm HD-0160 (BRAND_ASSETS 15.2), tsufiles chạy `check-logo-nen.py` trên mọi biểu tượng của app, kể cả bộ huy hiệu "bản cũ" sinh
bằng `.standards/templates/update-badge/ghep-huy-hieu.mjs` (APP_INTEGRITY 2.6). Cổng báo 2 lỗi trên MỌI tệp đầu ra
(`<ten>-warning-48.png`, `-128.png`, bản `-hc`...):

- "có điểm đục trong lề 2 px sát mép - logo chạm mép": `ghep-huy-hieu.mjs` cố ý đặt huy hiệu ở `left: n - b, top: n - b` (sát góc
  dưới phải) - đúng thiết kế APP_INTEGRITY 2.6.
- "ảnh nguồn 48x48 nhỏ hơn 512 px": tệp là cỡ ĐÍCH đã thu nhỏ từ nguồn SVG, không phải nguồn.

Hai quy tắc của bộ quy ước vênh nhau: repo làm đúng mẫu huy hiệu thì không đưa được thư mục đó vào cổng logo.

## 2. Cách tsufiles xử lý (tạm)

Không quét `src/TsuFiles.App/Assets/UpdateBadge/*`; lý do ghi ở `assets/brand/README.md` mục "Cổng kiểm". Nguồn của bộ huy hiệu
(`assets/brand/tsufiles-mark.svg`) vẫn được quét.

## 3. Đề xuất cho bộ quy ước

- `check-logo-nen.py` tự bỏ qua tệp khớp khuôn đầu ra của `ghep-huy-hieu.mjs` (`*-warning[-hc]-<n>.png`, `*-critical[-hc]-<n>.png`,
  `.ico` cùng tên), hoặc chỉ kiểm phần biểu tượng (trừ ô huy hiệu ở góc), hoặc
- `BRAND_ASSETS.md` 15.2 ghi rõ: đầu ra `ghep-huy-hieu.mjs` ngoài phạm vi cổng logo, chỉ quét nguồn.

## 4. Bài học rút ra

- Cổng hình ảnh nên phân biệt NGUỒN với ĐẦU RA đã thu nhỏ; quét đầu ra cỡ nhỏ luôn vấp quy tắc ">= 512 px".
- Khi thêm một cổng mới, chạy thử cổng đó trên đầu ra của các mẫu (`templates/`) của chính bộ quy ước trước khi phát hành.

## 6. Tiêu chí xong

- Bộ quy ước chọn một trong hai đề xuất (hoặc cách khác), phát hành; tsufiles sync rồi bỏ dòng "không quét" nếu không còn cần.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chọn đề xuất 1 - `check-logo-nen.py` bỏ qua mặc định đầu ra `ghep-huy-hieu.mjs` (`*-warning[-hc]-<n>`, `*-critical[-hc]-<n>`), ghi ở `BRAND_ASSETS.md` 15.1; test 64/64.
- **Ngày**: 11/12/2026
- **Ghi chú cho phiên gửi**: sync bộ quy ước >= 13.84.1 rồi bỏ dòng "không quét UpdateBadge" trong `assets/brand/README.md`.
