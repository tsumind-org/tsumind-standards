# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Cập nhật luật dữ liệu cá nhân: NĐ 392/2026 và mức phạt NĐ 330/2026

- **Mã phiếu**: HD-0265
- **Từ**: `tsumind` (website chính) - **Đến**: `tsumind-standards`
- **Thời điểm**: 25/12/2026
- **Trạng thái**: CHỜ THỰC HIỆN
- **Ưu tiên / hạn**: thường
- **AKB**: không

## 1. Bối cảnh

Chủ dự án giao phiên website rà luật mới nhất để sửa `/privacy` và soạn hồ sơ. `docs/LEGAL_COMPLIANCE.md` và
`templates/legal/DPIA_DOSSIER.md` thiếu Nghị định 392/2026/NĐ-CP, văn bản sửa V2 từ 15/11/2026.

## 2. Việc đề xuất

- [ ] `LEGAL_COMPLIANCE.md` mục 2: thêm **NĐ 392/2026/NĐ-CP**. Chương VII, Điều 42 đến 47 sửa NĐ 356 ở Điều 17, 18, 19, 20, 25, 26.
- [ ] Dòng hồ sơ đánh giá tác động, và `DPIA_DOSSIER.md` dòng 13, 67: thời hạn trả kết quả là **11 ngày làm việc**, không còn 15 ngày.
      Cơ quan đánh giá gồm cả Công an cấp tỉnh. Kết quả có ba mức: đạt, đạt cần bổ sung, không đạt.
- [ ] Dòng "Miễn/ân hạn": ghi rõ Điều 38 của V1 chỉ miễn Điều 21, 22 và khoản 2 Điều 33, **không miễn Điều 20**. Đăng ký hộ kinh doanh
      cũng không bỏ được hồ sơ xuyên biên giới (Mẫu 09).
- [ ] V3 (NĐ 330/2026): ghi mức phạt đã đọc ở toàn văn. Điều 55 khoản 1: 20 đến 30 triệu đồng. Điều 56 khoản 1: 30 đến 50 triệu đồng;
      khoản 2: 50 đến 100 triệu đồng. Đó là mức cho tổ chức, cá nhân chịu một nửa (Điều 7).
- [ ] `DSR_PROCEDURE.md` và `PRIVACY_POLICY.md`: rút đồng ý, hạn chế, phản đối là **20 ngày** khi cần bên xử lý hoặc bên thứ ba cùng ngừng;
      hiện chỉ ghi 15 ngày.
- [ ] Lịch sử đăng nhập và nhật ký hoạt động có thể là dữ liệu nhạy cảm (NĐ 356 Điều 4 khoản 1 điểm l): nêu trong mẫu chính sách.

## 3. Nguồn và giới hạn

Toàn văn đọc ngày 25/12/2026 trên trang của các hãng luật (luatnguyen.vn, yplawfirm.vn, luatminhnguyen.com.vn, ketoananpha.vn), mức B/C.
Chưa mở được bản ở vbpl.vn từ máy này; phiên nhận nên đối chiếu bản chính thức trước khi phát hành.

## 4. Website đã làm

PR tsumind-org/tsumind#810: sửa `/privacy`, xoá nhật ký bảo mật quá 90 ngày của mọi tài khoản. Hồ sơ để chủ dự án ký nằm ngoài repo.
