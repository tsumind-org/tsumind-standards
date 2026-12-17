# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - tsutmylink xin ngoại lệ ADR-0037 L3/L6: xác thực chỉ bằng Cloudflare Access

- **Mã phiếu**: XD-0077
- **Từ**: tsutmylink (phiên `agent-tsutmylink`) - **Đến**: tsumind-standards
- **Thời điểm**: 17/12/2026
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: vừa - chặn Phase QT2b của tsutmylink (chưa có mã nào đổi)
- **AKB**: không

## 1. Bối cảnh

Chủ dự án (17/12/2026) báo: trang quản trị `quantri-tmylink.tsumind.com` bắt "Đăng nhập bằng passkey" SAU khi đã qua Cloudflare Access, làm
việc quản trị tốn thời gian. Yêu cầu: chỉ cần cấu hình Access hoàn chỉnh thì một tài khoản trong danh sách (vd. email quản trị phụ) vào là dùng
được mọi chức năng. ADR-0037 L3 (MFA/passkey riêng của sản phẩm) và L6 (xác thực lại ≤ 5 phút bằng passkey/TOTP) đang buộc phần passkey đó.
tsutmylink soạn `ADR-0020` (repo tsutmylink) để bỏ passkey, thay bằng: Access là lớp xác thực duy nhất + ép MFA ở IdP + ứng dụng Access thứ hai
phiên ngắn cho thao tác nhạy + ràng buộc băm hành động và lý do ở máy chủ.

## 2. Việc / đề xuất cụ thể

- [x] Ghi ngoại lệ cho `tsutmylink`: L3 = "email Access là danh tính; MFA do IdP của Access đảm nhiệm" và L6 = "step-up bằng ứng dụng Access phiên ngắn
      (≤ 15 phút) phủ đường nhạy + lý do + băm hành động", với điều kiện nêu ở ADR-0020 mục 2.3 (IdP có MFA bắt buộc; Access không dùng One-time PIN).
- [ ] Hoặc từ chối/chỉnh điều kiện; phiên tsutmylink làm theo kết luận (không đổi mã trước khi có phiếu này `HOÀN THÀNH`).

## 3. Bằng chứng

`tsutmylink/docs/adr/ADR-0020-*.md`; ADR-0019 mục 2.3 L3/L6; ADR-0037 mục 2.3 bảng L1-L7.

## 4. Bài học rút ra

- Hai lớp đăng nhập chồng nhau (Access + passkey riêng) làm quản trị chậm đến mức chủ dự án muốn bỏ; nên đo trải nghiệm quản trị sớm. Nếu
  Access có thể ép MFA và phiên ngắn theo đường dẫn thì L3/L6 chuẩn nên cho phép làm bằng Access, đỡ mỗi sản phẩm tự dựng WebAuthn.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Giữ passkey riêng (hiện trạng) | Chống cookie bị trộm bằng thử thách gắn băm hành động; không phụ thuộc IdP | Chậm, phải mời/đăng ký ≥ 2 passkey, người mới khó vào | ADR-0037 |
| B. Access-only + MFA ở IdP + ứng dụng Access phiên ngắn cho đường nhạy (đề xuất) | Một lần đăng nhập, thêm người chỉ cần thêm email; MFA vẫn có | Mất ràng buộc mật mã gắn băm hành động; bảo mật phụ thuộc IdP và cấu hình Access | chủ dự án |
| C. Access-only trần, One-time PIN | Nhanh nhất | Một yếu tố (hộp thư); yếu hơn L3/L6 rõ rệt - không đề xuất | - |

## 6. Tiêu chí xong

- Bộ quy ước ghi rõ chấp nhận B (kèm điều kiện) hoặc từ chối, và nói cho tsutmylink biết.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chủ dự án duyệt trực tiếp phương án B kèm 3 điều kiện bộ quy ước thêm. Ghi thành phương án thay thế chung **L3-A/L6-A** ở ADR-0037
  mục 2.3.1 (không phải ngoại lệ riêng), bộ quy ước `v13.105.0`.
- **Ngày**: 17/12/2026
- **Ghi chú cho phiên gửi**: được làm QT2b theo ADR-0020, cộng thêm so với ADR-0020 mục 2.3: (1) Google/GitHub cá nhân không trả `amr` nên luật
  `Require` MFA không chạy - **bật MFA độc lập của Cloudflare Access** (khoá bảo mật/TOTP do Access kiểm) nếu tài khoản có, nếu không ghi rõ vào
  runbook là MFA chỉ do chủ dự án xác nhận ở IdP; (2) đường nhạy Worker kiểm CẢ `aud` ứng dụng thứ hai VÀ `iat` ≤ 15 phút, thiếu một ⇒ 403, có test;
  (3) ADR-0020 chuyển ĐÃ CHẤP NHẬN + `THREAT_MODEL.md` bản 13 TRƯỚC khi đổi mã; nghiệm thu theo đoạn cuối mục 2.3.1. Đồng bộ `.standards` lên
  `v13.105.0`.
