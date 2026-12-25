# PHIẾU HD-0227 - "Đồng hành" thay "Ủng hộ"; trang `tsumind.com/ung-ho` thành "Mời tác giả ly cà phê"

- **Mã phiếu**: HD-0227
- **Từ**: chủ dự án (yêu cầu trực tiếp ở phiên bộ quy ước, 16/12/2026) - **Đến**: tsumind-standards (phiên điều phối) + mọi repo có nút "Ủng hộ"
- **Thời điểm**: 16/12/2026
- **Trạng thái**: HUỶ (25/12/2026) - ADR-0047 bỏ hẳn nút góp tiền, thay ADR-0038
- **Liên quan**: ADR-0038, ADR-0030, ADR-0036; gộp `HD-0225` (ngoại lệ GitHub Sponsors)

## 1. Bối cảnh

Chủ dự án yêu cầu (nguyên ý): bổ sung bộ quy tắc để mọi lập trình viên/agent dựng nút **"Đồng hành"** chứa thông tin đồng hành (VietQR, PayPal,
GitHub Sponsors) tại `tsumind.com/ung-ho`; tái cấu trúc trang đó (tiêu đề "Mời tác giả ly cà phê", lời dẫn mới, bỏ khung cảnh báo, VietQR có logo
+ "Tải QR về máy", bỏ nút "Chép", mức "Mời" chọn nhanh, VietQR tự điền số tiền, hoạt ảnh thân thiện); và lập phiếu để mọi agent dùng chữ
"Đồng hành" thay "Ủng hộ" cho thân thiện, dễ gửi đóng góp hơn.

## 2. Việc / đề xuất cụ thể

- [x] ADR-0038; `PRODUCT_POLICY.md` v7.6.0 (mục 3, 3.7, 3.7.4, 3.7.8 mới, 3.10 điểm 6a, checklist); mẫu `UNG_HO_VA_MO_NGOAI_APP.md` mục 1-3;
      ADR-0030/0036 ghi "sửa một phần"; `TERMS_OF_USE.md`, `STORE_SUBMISSION.md`, `APPLE_CICD.md`, `BRAND_ASSETS.md`, `AGENTS.md`, `00-INDEX.md`.
- [x] Cổng `check-lien-ket-github.py` tự miễn đúng URL GitHub Sponsors ở repo `tsumind-org/tsumind` (test 18/18).
- [x] Phiếu con `HD-0227.<repo>` ở 13 repo: tsudev (website chính, trang `/ung-ho`), app-la-ban, lotus-share, qulythuchi, sound-db, tsucontact,
      tsucwico, tsudisk, tsufiles, tsuguard, tsuswico, tsutramon, tsudev-ui-flutter (`tsumind-ui-flutter`, thành phần dùng chung).
- [x] Theo dõi phiếu con tới khi đóng.

## 3. Quyết định agent tự chọn (ghi lý do)

- Giữ đường dẫn `/ung-ho`: bản app đã cài đang mở đúng địa chỉ này; đổi là gãy nút trên máy người dùng.
- Nội dung chuyển khoản `DONG HANH TSUMIND` thay `UNG HO TSUMIND` (chủ dự án nêu "Ung ho TsuMIND" làm ví dụ): khớp chữ người dùng vừa đọc.
- Modal trong app vẫn giữ câu "Đồng hành là tự nguyện và không mở khoá gì thêm": làm rõ bản chất pháp lý (không đổi lấy dịch vụ).
- Giữ câu hỏi thường gặp "Làm sao biết đúng tài khoản?" sau khi bỏ khung cảnh báo: còn một chỗ chỉ người dùng cách nhận ra QR giả.
- Phiếu con ghi rõ: repo còn màn Pro/huy hiệu "Ủng hộ" (app-la-ban, qulythuchi, sound-db, tsucwico, tsudisk, tsumind-ui-flutter) phải GỠ phần đó
  theo ADR-0030, không đổi chữ.

## 4. Bài học rút ra

- Chữ trên nút là hợp đồng dùng chung: một mẫu nguyên văn ở bộ quy ước làm việc đổi tên toàn hệ thành một lần sửa + đồng bộ.
- Ngoại lệ chỉ cho một trang thì cổng phải biết repo đang quét; dấu miễn trừ theo dòng thì repo nào cũng tự gắn được.

## 5. Kết quả

Bộ quy ước `v13.102.0`. Phần còn lại ở phiếu con.

25/12/2026: ADR-0047 (23/12/2026) bỏ nút ủng hộ và đồng hành ở mọi sản phẩm nên việc đổi chữ không còn cần. Phiếu con đã đóng hoặc huỷ ở mọi repo; riêng `tsufiles`
đã làm xong trong mã, chờ bản phát hành kế.
