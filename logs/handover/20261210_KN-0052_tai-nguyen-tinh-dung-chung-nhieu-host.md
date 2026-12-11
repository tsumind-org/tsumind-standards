# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Tài nguyên tĩnh của thư viện giao diện dùng chung phải có ở MỌI host dùng nó

- **Mã phiếu**: KN-0052
- **Từ**: `tsumind-org/tsumind` (phiên website chính, 10/12/2026) - **Đến**: `tsumind-org/tsumind-standards` (bộ quy ước + AKB)
- **Thời điểm**: 01:40 10/12/2026
- **Trạng thái**: ĐÃ XONG (11/12/2026, `v13.83.0`)
- **Ưu tiên / hạn**: vừa
- **AKB**: lỗi ghi ở `ISS` của dự án tsudev (phiên 10/12)

## 1. Bối cảnh

Chủ dự án báo 10/12/2026: ảnh đại diện ở `id.tsumind.com/settings/account` hiển thị lỗi. Nguyên nhân: component `Avatar` của thư viện
dùng chung `@tsumind/ui` trỏ đường TƯƠNG ĐỐI `/avatars/...` (và `ecosystem.ts` trỏ `/eco/...`) trên host đang chạy, nhưng tệp chỉ nằm ở
`public/` của app chính. Hai app khác (`id.`, `console.`) chép tài nguyên dùng chung bằng script riêng và bỏ sót hai thư mục đó.
Triệu chứng production: `id.` trả 307 sang tên miền chính rồi CSP `img-src 'self'` chặn; `console.` bị Cloudflare Access chuyển sang trang
đăng nhập (HTML) - cả hai đều thành ảnh vỡ. Dev và test không lộ vì không ai mở ảnh. Sửa ở PR #556 repo website chính.

## 2. Việc / đề xuất cụ thể

Đưa vào bộ quy ước (mục kiến trúc web/monorepo) và AKB:

1. Thư viện giao diện dùng chung tham chiếu tài nguyên tĩnh bằng đường gốc (`/x/...`) ⇒ MỌI app/host dùng thư viện `MUST` phục vụ được tệp
   đó (chép lúc dựng, hoặc trỏ URL tuyệt đối tới một nơi duy nhất đã khai trong CSP `img-src`).
2. `MUST` có test quét nguồn: mọi thư mục mà thư viện tham chiếu phải có đủ tệp ở `public/` của từng app sau bước chép (mẫu:
   `apps/id/test/sharedAssets.test.ts` của repo website chính - tự phát hiện tham chiếu mới, không cần danh sách tay).
3. Chẩn nhanh ảnh vỡ trên một host phụ: `curl -s -o /dev/null -w '%{http_code}' https://<host>/<đường ảnh>` - 3xx/4xx là thiếu tệp; xem CSP
   `img-src` của host đó; đừng in URL chuyển hướng của Cloudflare Access (chứa JWT trạng thái - hook bí mật sẽ báo).

## 3. Bằng chứng

- Production 10/12/2026: `tsumind.com/avatars/sm/default-01.webp` 200; cùng đường trên `id.` 307, trên `console.` 302 sang Access;
  `id.` CSP `img-src 'self' data: https://cdn.tsumind.com`.
- Test mới: bản cũ đỏ 2/3 (thiếu `avatars`, rồi `eco`), bản sửa xanh 3/3.

## 4. Bài học rút ra

- Tách một app thành nhiều host (Worker riêng) là lúc mọi đường TƯƠNG ĐỐI tới tài nguyên tĩnh đổi nghĩa - kiểm ngay tất cả, không chỉ
  phông/favicon.
- Test quét nguồn bắt được lỗi "chỉ tồn tại trên production" mà dev/E2E không bao giờ thấy (và đã bắt thêm `eco/` khi viết).

## 6. Tiêu chí xong

- Quy tắc + mẫu test có trong bộ quy ước; AKB có mục trỏ tới.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `PROJECT_STRUCTURE.md` v3.2.0 mục 2.1 (đề xuất 1-3 thành quy tắc `MUST`); mẫu test tổng quát
  `templates/shared-assets/shared-assets.test.ts` (4 hằng số cấu hình, hỗ trợ app dùng thẳng `public/` gốc, kiểm kiểu `tsc --strict` đạt); AKB lesson trỏ tới.
- **Ngày**: 11/12/2026 - bộ quy ước `v13.83.0`.
- **Ghi chú cho phiên gửi**: test `apps/id/test/sharedAssets.test.ts` của website chính đã đạt quy tắc; không cần đổi. Regex mẫu bỏ `$` trong
  lớp ký tự (`[/$]` khớp chữ `$` nguyên văn, không phải cuối chuỗi) - vô hại ở bản gốc.
