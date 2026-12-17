# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - ADR-0038 mục 2.2: nội dung chuyển khoản có mã đối soát, tải QR dạng JPG, ô Tùy tâm tự cập nhật

- **Mã phiếu**: HD-0236
- **Từ**: `tsumind-org/tsumind` (phiên website chính) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 17/12/2026
- **Trạng thái**: ĐÃ XONG 17/12/2026
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu trực tiếp 17/12/2026 cho trang `tsumind.com/ung-ho`:

1. Ô "Tùy tâm" cập nhật mã QR ngay khi gõ, bỏ nút "Cập nhật mã"; tự có đuôi `.000đ`; thêm thanh kéo mệnh giá.
2. Nút "Tải QR về máy" tải ảnh `.jpg` để mọi thiết bị mở được (thư viện ảnh nhiều điện thoại không mở SVG).
3. Nội dung chuyển khoản mặc định có thông tin/mã đối soát để dễ kiểm giao dịch.

Hai điểm trong đó lệch CHỮ của ADR-0038 mục 2.2, dù không làm yếu bảo mật (rà độc lập opus PR #713: ĐẠT CÓ GHI CHÚ):

- Ràng buộc 2: "nội dung chuyển khoản ... mặc định `DONG HANH TSUMIND`". Nay là `DONG HANH <SẢN PHẨM> <MÃ>`.
- Dòng "Chuyển khoản ngân hàng (VietQR)": "nút Tải QR về máy tải mã tĩnh (đúng tệp ảnh đã ghim SHA-256)". Nay vẽ lại JPG từ payload tĩnh
  đã kiểm lúc build (`kiemVietQr`: CRC, NAPAS, VND, BIN + số tài khoản trùng số in bằng chữ) và in thêm dòng chữ tài khoản dưới mã.

## 2. Việc / đề xuất cụ thể

- [x] Sửa ADR-0038 mục 2.2 ràng buộc 2: nội dung `DONG HANH <TÊN> <MÃ ĐỐI SOÁT>`; mã 6 ký tự (5 ngẫu nhiên + 1 ký tự kiểm, bảng
      `23456789ABCDEFGHJKLMNPQRSTUVWXYZ`, trọng số lẻ mod 32) do máy chủ cấp, không lưu, không gắn người dùng; tên dài ⇒ `DH <TÊN>`, mã luôn
      còn nguyên ở cuối, tổng ≤ 25 ký tự ASCII.
- [x] Sửa dòng "Tải QR về máy": cho phép ảnh JPG vẽ từ payload đã qua kiểm ở ràng buộc 2 (tĩnh: payload ghim trong dữ liệu kênh; có số
      tiền: payload dựng từ kênh ghim), nền trắng, vùng lặng 4 ô, kèm dòng chữ ngân hàng/số tài khoản/chủ tài khoản (+ số tiền, nội dung).
- [x] Ghi vào dòng "Mã QR kèm số tiền": ô "Tùy tâm" cập nhật mã khi gõ (không nút), đuôi `.000đ`, thanh kéo có vị trí 0 = chưa chọn
      (giữ ràng buộc 1: không chọn sẵn mức nào).
- [x] ~~Không áp dụng~~ Repo sản phẩm nào có trang đồng hành riêng (nếu có) áp cùng cách.

## 3. Bằng chứng

- PR `tsumind-org/tsumind#713`: `apps/frontend-main/lib/vietQrSoTien.ts` (`taoMaDoiSoat`, `laMaDoiSoat`, `noiDungChuyenKhoan`, `docNghin`,
  `NAC_KEO`), `components/DongHanhQr.tsx`, `components/QrSvg.tsx` (`qrJpg`), `pages/api/ung-ho/vietqr.ts`.
- Test `test/vietQrSoTien.test.ts`: ký tự kiểm bắt mọi lỗi sai một ký tự (vét 6 × 31 trường hợp); nội dung ≤ 25 ký tự với MỌI tên trong
  danh bạ; thanh kéo khớp hai chiều.
- Ảnh JPG tải thật từ trang dev đối chiếu với ma trận QR gốc: 57 × 57 ô (gồm vùng lặng), sai 0.

## 4. Bài học rút ra

- Nội dung chuyển khoản là trường duy nhất người nhận thấy trong sao kê: một mã ngắn có ký tự kiểm giúp đối soát mà không cần lưu dữ liệu
  hay tài khoản người gửi.
- Bảng chữ bỏ 0/O/1/I và trọng số LẺ (khả nghịch mod 32) là cách rẻ nhất để chặn lỗi gõ lại một ký tự.
- Đừng "đoán" đơn vị trong ô số tiền có đuôi cố định: đoán `50000` là 50.000đ làm ô hiện `20.000` (20 triệu) rơi về 20.000đ ở phím kế.
- SVG không phải định dạng ảnh mở được ở mọi thư viện ảnh điện thoại; tải về cho người dùng cuối nên là JPG/PNG.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Sửa ADR theo hành vi mới (đề xuất) | Khớp yêu cầu chủ dự án; đối soát được; tải về mở được mọi máy | Mất tính "trùng từng byte với tệp ghim" của ảnh tải về (tài khoản vẫn được kiểm) | tsumind |
| Giữ ADR, quay lại SVG + `DONG HANH TSUMIND` | Không đổi chuẩn | Trái yêu cầu trực tiếp của chủ dự án | - |

## 6. Tiêu chí xong

- ADR-0038 mục 2.2 nêu đúng hành vi mới; repo `tsumind` không còn lệch chữ.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: sửa ADR-0038 mục 2.2 (dòng VietQR, dòng "Mã QR kèm số tiền", ràng buộc 2) + dòng "Sửa đổi" ở đầu ADR;
  bộ quy ước `v13.104.0`. Thêm vào ràng buộc 2: mã đối soát lấy từ nguồn ngẫu nhiên mật mã, KHÔNG ghi nhật ký kèm IP/thiết bị, KHÔNG gắn
  phiên (ADR-0008) - phiên website kiểm `pages/api/ung-ho/vietqr.ts` khớp. Mục "repo sản phẩm có trang riêng": không áp dụng, mọi sản phẩm
  dẫn về `tsumind.com/ung-ho` (ADR-0030).
- **Ngày**: 17/12/2026
- **Ghi chú cho phiên gửi**: #713 đã gộp trước; ADR nay khớp mã (rà độc lập opus PR #464: ĐẠT CÓ GHI CHÚ, #713 đáp ứng ràng buộc ngẫu nhiên mật mã + không
  ghi nhật ký). Đề nghị: thêm test đối chiếu ảnh mã tĩnh `kenh.anhQr` với payload tĩnh dùng để vẽ JPG; đồng bộ `.standards/` lên `v13.104.0` ở PR kế.
