# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Ảnh bên thứ ba trong phiên đăng nhập và CSP của host phụ

- **Mã phiếu**: HD-0215
- **Từ**: tsumind-org/tsumind (website chính) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 11:50 15/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: vừa
- **AKB**: ISS-20261215-1145-e8c0

## 1. Bối cảnh

Chủ dự án báo avatar ở góc trên bên phải `id.tsumind.com/settings/security` bị vỡ và yêu cầu đưa nguyên nhân + cách sửa vào bộ quy ước.

Chuỗi nguyên nhân:

1. Đăng nhập bằng GitHub/Google: next-auth MẶC ĐỊNH chép ảnh hồ sơ của nhà cung cấp vào `token.picture`, rồi ra `session.user.image`.
   Mã dự án không có dòng nào nhắc tới ảnh nên đọc mã không thấy.
2. Header dùng chung vẽ `session.user.image`; thanh bên vẽ avatar tự host ⇒ cùng một trang, một ảnh vỡ, một ảnh lành.
3. CSP mỗi host một khác: `tsumind.com` có `img-src 'self' data: https:` (ảnh hiện, nhưng trình duyệt người dùng gọi thẳng
   GitHub/Google); `id.` và `console.` chỉ `'self' data: https://cdn.tsumind.com` ⇒ chặn ⇒ ảnh vỡ.

Khác mục 2.1 hiện có của `PROJECT_STRUCTURE.md` (KN-0052): ở đó là THIẾU TỆP trên host phụ; ở đây tệp đủ (200), ảnh vỡ vì URL bên thứ ba.

## 2. Việc / đề xuất cụ thể

Thêm vào `docs/PROJECT_STRUCTURE.md` mục 2.1 (hoặc mục 2.2 mới "Ảnh bên thứ ba"):

- [ ] Phiên đăng nhập `MUST NOT` mang URL ảnh của nhà cung cấp danh tính (`picture`, `image`, `avatar_url`). Xoá ở callback `jwt` (mọi
      lượt, để cookie đã phát tự sạch) VÀ ở callback `session`. Avatar dùng ảnh tự host.
- [ ] `MUST NOT` nới `img-src` của cổng xác thực/điều hành (thêm `https:` hay tên miền GitHub/Google) để chữa ảnh vỡ.
- [ ] `MUST` có test: (a) hàm bỏ ảnh; (b) callback gọi hàm đó TRƯỚC nhánh `return` sớm của lần đăng nhập đầu; (c) `img-src` của
      host chặt không chứa `https:` trần.
- [ ] Component dùng chung nhận URL ảnh từ dữ liệu phiên/DB `MUST` được thử trên host có CSP CHẶT NHẤT, không chỉ app chính.
- [ ] Bổ sung bảng chẩn nhanh ảnh vỡ:

| Dấu hiệu | Nguyên nhân | Cách sửa |
| --- | --- | --- |
| `curl` ảnh trên host phụ trả 3xx/404 | Thiếu tệp tĩnh trên host | Chép lúc dựng (mục 2.1) |
| `curl` trả 200, console báo `violates ... img-src`, URL là tên miền ngoài | Ảnh bên thứ ba trong phiên/DB | Bỏ ở nguồn, dùng ảnh tự host |
| Cùng trang có avatar lành và avatar vỡ | Hai component lấy ảnh từ hai nguồn | Dồn về một nguồn |

## 3. Bằng chứng

- CSP đo 15/12/2026: `curl -sI https://id.tsumind.com/settings/security` ⇒ `img-src 'self' data: https://cdn.tsumind.com`.
- Ảnh mặc định trên `id.` trả 200 `image/webp` ⇒ loại trừ thiếu tệp.
- Thử trên dev: cookie giả có `picture` GitHub gọi `/api/auth/session` ⇒ `user` chỉ còn `name, email, role`; cookie phát lại không còn `picture`.
- Giới hạn: chưa đọc phiên thật của người báo lỗi (cookie httpOnly), nguyên nhân suy từ mã + CSP + thử trên dev.
- Mã mẫu: repo tsumind `apps/frontend-main/lib/sessionAvatar.ts`, `test/sessionAvatar.test.ts`.

## 4. Bài học rút ra

Thư viện xác thực có hành vi mặc định không hiện trong mã dự án: khi dữ liệu phiên lạ, xem giá trị mặc định của thư viện trước.

## 5. Kết quả (repo nhận điền)


- **Đã làm**: `PROJECT_STRUCTURE.md` v3.3.0 mục 2.2 MỚI: cấm ảnh nhà cung cấp danh tính trong phiên, cấm nới `img-src` của cổng xác thực/điều hành, test bắt buộc, thử trên host CSP chặt nhất, bảng chẩn nhanh.
- **Ngày**: 15/12/2026 (bộ quy ước v13.96.0)
