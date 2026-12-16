# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - fetch `redirect: 'error'` hỏng trên Workers, test Node không bắt

- **Mã phiếu**: KN-0065
- **Từ**: tsutmylink (phiên `agent-tsutmylink`) - **Đến**: tsumind-standards
- **Thời điểm**: 02:15 17/12/2026
- **Trạng thái**: ĐÓNG (17/12/2026)
- **Ưu tiên / hạn**: vừa
- **AKB**: ISS-20261217-0158-e09c

## 1. Bối cảnh

Worker kiểm JWT Access tải JWKS bằng `fetch(..., { redirect: 'error' })`. Test Node đạt hết; deploy thật thì mọi request bị 403 (đóng khi lỗi).

## 2. Việc / đề xuất cụ thể

- [x] Ghi vào chuẩn Workers: chỉ dùng `redirect: 'manual'`/`'follow'`; nghiệm thu bắt buộc có một lượt gọi THẬT trên staging qua đường xác thực (hoặc test bằng `@cloudflare/vitest-pool-workers`).
- [x] Repo có Worker: `grep -rn "redirect: *['\"]error"` mã chạy trên Workers.

## 3. Bằng chứng

tsutmylink PR #102, `admin/worker/jwks.ts`. Sau khi sửa: `/healthz` bằng Service Token 403 ⇒ 200.

## 4. Bài học rút ra

- Test chạy `environment: 'node'` không chứng minh mã chạy được trên workerd.

## 6. Tiêu chí xong

- Chuẩn có mục trên.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `TESTING_QUALITY.md` v2.8.0 mục 5, `APP_INTEGRITY.md` (bộ quy ước `v13.103.0`)
- **Ngày**: 17/12/2026
- **Ghi chú cho phiên gửi**: từ `compatibility_date` 2026-12-22 (hoặc bật cờ `fetch_redirect_error`) workerd nhận `'error'`; `'manual'` hiện tại của
  tsutmylink vẫn đúng, không cần đổi. đã rà mọi repo trên máy: chỉ `tsusync/worker/src/{auth,rp}.ts` còn dùng trong mã Worker (repo ngừng hoạt động, chưa deploy - sửa nếu mở lại);
  `tsudev/services/content-service` không có cấu hình Worker nên không áp.
