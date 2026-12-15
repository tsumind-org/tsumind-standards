# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Ngoại lệ ADR-0008 cho TsuTmyLINK: đăng nhập + đồng bộ việc giao với hệ thống UBND

- **Mã phiếu**: XD-0068
- **Từ**: tsutmylink (phiên `agent-tsutmylink`) - **Đến**: tsumind-standards
- **Thời điểm**: 15/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: vừa - chặn Phase GV3-GV6 của tsutmylink (GV1-GV2 không bị chặn)
- **AKB**: không

## 1. Bối cảnh

Chủ dự án chốt 15/12/2026 (trong phiên tsutmylink): TsuTmyLINK phải đăng nhập được bằng tài khoản tạo tại `quantri.xanuicam.vn`
("sử dụng 100% tài khoản và đồng bộ dữ liệu logic với hệ thống UBND"), có phân quyền RBAC, để lãnh đạo theo dõi/đôn đốc văn bản giao việc
và cán bộ cập nhật tiến độ; đồng thời yêu cầu "thêm dự án TsuTmyLINK vào ngoại lệ thuộc hệ sinh thái TsuMIND".
ADR-0008 cấm tài khoản/máy chủ dữ liệu; khuôn E5 đòi tắt mặc định + đích người dùng nhập - không vừa. Repo không tự xếp mình vào ngoại lệ.

## 2. Việc / đề xuất cụ thể

Ghi ngoại lệ (ADR mới của bộ quy ước, khuôn như ADR-0028) "app công vụ dùng định danh của đơn vị chủ quản", hiện chỉ `tsutmylink`, với
điều kiện `MUST` đề xuất (chi tiết `tsutmylink` `docs/adr/ADR-0015-*.md`):

1. Định danh CHỈ qua OIDC Authorization Code + PKCE S256 của máy chủ đơn vị (`id.xanuicam.vn`), trình duyệt hệ thống (RFC 8252), app không
   nhận mật khẩu; refresh token trong kho bí mật HĐH; đăng xuất thu hồi token + xoá bộ đệm.
2. Quyền thi hành ở máy chủ đơn vị (RBAC/ABAC `ubnd`), app không tự cho phép.
3. Đích mạng mới chỉ miền của đơn vị (`*.xanuicam.vn` cụ thể), khai ở `network-egress.json` loại mới; vẫn cấm telemetry, SDK bên thứ ba có
   mạng, gửi dữ liệu tới máy chủ TsuMIND; dữ liệu đơn vị không đi qua TsuLink/`.tsubak`.
4. Không đăng nhập vẫn dùng sổ cá nhân trên máy (ADR-0008 giữ nguyên cho phần đó).
5. Mã nằm sau hằng dựng tắt mặc định tới khi ADR chấp nhận; rà độc lập opus trước khi bật; kênh `play` khai lại An toàn dữ liệu.

Cần bộ quy ước: (a) ADR ngoại lệ + bảng repo được duyệt; (b) mở rộng `check-network-egress.sh` cho loại mới (khai miền đơn vị, như
`server_egress` của ADR-0028); (c) cập nhật `PRODUCT_POLICY.md` N2 trỏ ngoại lệ.

## 3. Bằng chứng

- `ubnd` ADR 009 (`docs/ARCHITECTURE/ADRS/009_OIDC_PKCE_CHO_APP_NATIVE.md`): OIDC native đã chạy (client `ubnd-app-android`), access ≤ 10
  phút, refresh xoay vòng; client `web` (qlld) không gọi được API.
- Phiếu đi kèm gửi `ubnd`: `HD-0216` (đăng ký client `tsutmylink`, loopback RFC 8252 7.3, trường giao việc theo mẫu).

## 4. Bài học rút ra

- Yêu cầu "nhiều người dùng + phân quyền" cho app thuộc một đơn vị đã có hệ thống định danh ⇒ dùng lại OIDC của đơn vị, không dựng máy chủ
  riêng; ADR-0008 cần một khuôn cho trường hợp này thay vì mỗi repo xin E5 lệch khuôn.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Kết luận |
| --- | --- |
| Ngoại lệ "định danh đơn vị chủ quản" (đề xuất) | Đáp ứng chủ dự án, không thêm máy chủ, quyền thi hành phía máy chủ |
| Ép vào E5 | Trái điều kiện E5 (tắt mặc định, đích người dùng nhập) |
| Ngang hàng LAN, không tài khoản | Không dùng được tài khoản UBND như chủ dự án yêu cầu |

## 6. Tiêu chí xong

ADR bộ quy ước chấp nhận + bảng repo có `tsutmylink`; cổng `check-network-egress.sh` nhận loại mới; tsutmylink sync bản bộ quy ước đó.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chủ dự án xác nhận trực tiếp ở phiên điều phối 15/12/2026. ADR-0035 (bảng duyệt: `tsutmylink`, miền `xanuicam.vn`); cổng `check-network-egress.sh` nhận khối `org_identity` (41 ca test); ADR-0008 mục 2.6, `PRODUCT_POLICY.md` v7.3.0 trỏ ngoại lệ.
- **Ngày**: 15/12/2026 (bộ quy ước v13.96.0)
- **Ghi chú cho phiên gửi**: khác đề xuất: (1) cổng đòi tên miền con CỤ THỂ, khai trần `xanuicam.vn` bị từ chối; (2) thêm `MUST`: can thiệp từ `quantri.`/`dieuhanh.` trên cùng dữ liệu, xoá mềm có kiểm toán, nhắc hạn hai lớp (trước 3 ngày, 1 ngày, đúng hạn, quá hạn mỗi ngày), khoá dữ liệu đơn vị khi hết hạn phiên; (3) pháp lý theo Luật 91/2025 + NĐ 356/2025 - ADR-0015 mục 2.6 đang dẫn NĐ 13/2023, cần sửa. ADR-0015 cần nhắc ADR-0035 để qua cổng; hai mã phiếu `XD-0060`, `HD-0001` ghi trong đó đã cũ (nay là XD-0068, HD-0216).
