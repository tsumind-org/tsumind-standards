# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Gỡ hẳn TsuMIND Pro, chỉ còn Ủng hộ tự nguyện

- **Mã phiếu**: HD-0090
- **Từ**: `tsumind-org/tsumind` (phiên website chính, 10/12/2026) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 00:50 10/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: cao - chặn Phase ECO-e (gỡ Pro) của repo website chính
- **AKB**: không

## 1. Bối cảnh

Chủ dự án quyết 10/12/2026 (nguyên văn tóm tắt): "Hiện tại tất cả dự án không có người dùng thực tế nên gỡ hẳn Pro". Quyết định này
THAY quyết định PRO3 (25/11/2026: giữ Pro 490.000 ₫/năm là gói tự nguyện) đang ghi ở `PRODUCT_POLICY.md` mục 3, 3.7, 7.2-7.6.
Hướng mới: mọi sản phẩm miễn phí, mã nguồn mở, không quảng cáo; chỉ còn nút **"Ủng hộ"** mở modal/trang **"Ủng hộ tính năng mới"**
(kênh do `tsumind.com/ung-ho` công bố duy nhất). Không quyền lợi nào đổi lấy tiền.

## 2. Việc / đề xuất cụ thể

1. ADR bộ quy ước "Gỡ TsuMIND Pro" + bản `PRODUCT_POLICY` mới: bỏ 3.7/3.7.1 (quyền lợi Q1-Q*), 7.2-7.6 (gói, giá, `.tsulic`, nhắc gia
   hạn, màn mua), mục 3 đổi thành "Không quảng cáo - chỉ Ủng hộ". Giữ 3.7.4 (cấm chữ "phi lợi nhuận" - đó là tư cách pháp lý; dùng
   "miễn phí, mã nguồn mở, không quảng cáo, không thu thập dữ liệu").
2. Chuẩn nút + modal "Ủng hộ tính năng mới" cho MỌI app: nội dung giải thích (dự án xây từ nhu cầu thực tế hằng ngày của tác giả, miễn
   phí; ủng hộ giúp tác giả dành thời gian phát triển tiếp `<tên dự án>`), một nút mở `https://tsumind.com/ung-ho?app=<slug>` qua modal
   xác nhận (phiếu HD-0091). App KHÔNG nhúng kênh thanh toán, KHÔNG xử lý tiền, KHÔNG gửi gì về máy chủ (ADR-0008).
3. Gỡ khỏi mọi repo: cổng/quyền lợi Pro, kiểm `.tsulic`, Play Billing/mã sản phẩm cửa hàng, chủ đề/biểu tượng Pro, màn mua, nhắc gia
   hạn, chuỗi "Pro". Không cần di trú quyền lợi: chủ dự án xác nhận chưa có người dùng thực tế (không ai đã mua).
4. Phiếu con `HD` cho từng repo sản phẩm sau khi ADR gộp (phiên điều phối cấp, theo `AGENT_PROTOCOL.md` 7.2).

## 3. Bằng chứng

- Repo website chính: Pro ở `packages/db` (`Entitlement.proUntil`, `EntitlementEvent`, `ProReminderSent`, `PaymentIntent`),
  auth-service (`entitlements.ts`, `entitlementRoutes.ts`, `paymentRoutes.ts`, `proReminders.ts`, `playBilling.ts`, quyền lợi ký JWS
  trong `oidc.ts`), frontend (`pages/pro.tsx`, `pages/settings/badge.tsx` - "Mã thanh toán", `pages/chinh-sach-thanh-toan.tsx`),
  console `thanh-toan.tsx`. Kế hoạch gỡ: `docs/PLAN.md` Phase ECO-e.
- Phiếu nguồn: `20261125-ECO1` (repo website chính) mục 1.7, ECO1-e (từng HUỶ theo PRO3, nay mở lại).

## 4. Bài học rút ra

- Quyết định kinh doanh đổi chiều trong 15 ngày (PRO3 25/11 ⇒ gỡ 10/12): giữ phần thanh toán thành mô-đun tách rời (bảng + route + cổng
  riêng) giúp gỡ không chạm phần còn lại. Chính sách nên ghi rõ điều kiện xem lại ("khi có người dùng thực tế").
- Gỡ một tính năng có tiền: hỏi trước "đã ai trả tiền chưa" - quyết định cách gỡ (có/không di trú quyền lợi).

## 6. Tiêu chí xong

- ADR + `PRODUCT_POLICY` mới phát hành trong một bản bộ quy ước; mẫu modal "Ủng hộ tính năng mới" có ở `docs/templates/`.
- Phiếu con gửi đủ mọi repo có mã Pro; repo website chính nhận được để chạy Phase ECO-e.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.73.0` - [ADR-0030](../../docs/adr/0030-go-pro-chi-ung-ho-mo-ngoai-app-qua-modal.md), `PRODUCT_POLICY.md` v7.0.0 (mục 3, 3.7, 3.9, 4, 7.2-7.6, 8), `DESIGN_SYSTEM.md` v5.0.0; xoá `tokens/pro-themes.*`, `scripts/gen-pro-themes.mjs`, `assets/badges/`, `templates/tsulic/`. Phiếu con HD-0093..HD-0113 (21 repo app, gộp gỡ Pro + modal ra ngoài app).
- **Ngày**: 10/12/2026
- **Ghi chú cho phiên gửi**: Mẫu modal: `docs/templates/UNG_HO_VA_MO_NGOAI_APP.md`. Quyết định thêm: bản Google Play/App Store KHÔNG có nút Ủng hộ (chính sách thanh toán Play chưa có miễn trừ rõ cho ủng hộ nhà phát triển); huy hiệu Ủng hộ cũng bỏ (là quyền lợi đổi lấy tiền). Hồ sơ BCT giữ/sửa/thôi: [OWNER] (`LEGAL_COMPLIANCE.md`). Repo website chính chạy Phase ECO-e theo ADR-0030 - không cần phiếu con riêng.
