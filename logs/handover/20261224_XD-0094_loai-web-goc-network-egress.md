# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Loại khai `network-egress.json` cho website chính

- **Mã phiếu**: XD-0094
- **Từ**: tsumind (phiếu `20261202-NB1R`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 24/12/2026
- **Trạng thái**: ĐÃ XỬ LÝ ở bộ quy ước `v13.149.0`; phần mã website làm ở repo tsumind
- **Ưu tiên / hạn**: trung bình
- **AKB**: không

## 1. Bối cảnh

Phiếu NB1R đòi website chính khai `network-egress.json` và đạt `check-network-egress.sh`. Đo 24/12/2026 (bản cổng v13.145.1), không loại nào khai đúng được:

- `app` + `exceptions`: chỉ nhận `HEAD`/`GET`. Website chính gọi `POST` tới Resend, Telegram, Turnstile. Khuôn E5 (ADR-0008 mục 2.3) còn đòi đích
  do người dùng nhập và tắt mặc định.
- `event-web` + `server_egress`: đúng hình dạng cần có, nhưng `product` phải nằm trong bảng mục 4 ADR-0028 (web sự kiện riêng tư).

Tạo tệp khai mà cổng trượt thì `check-standards.sh` 5f chuyển từ LƯU Ý sang TRƯỢT và chặn mọi PR, nên repo chưa tạo tệp.

## 2. Việc / đề xuất cụ thể

- [ ] Thêm loại cho website chính (tên gợi ý `hub-web`): dùng lại `server_egress` của `event-web`, chỉ nhận `product` có trong bảng chủ dự án duyệt.
      Dòng đầu: `tsumind-org/tsumind`, `product` `tsumind`. Cần chủ dự án duyệt vì đây là ngoại lệ mới của danh sách đóng ADR-0008.
- [ ] `connect-src ... ws: http:` chỉ bật ở chế độ dev (`${dev ? ' ws: http:' : ''}`) đang bị tính là nguồn trần: `apps/console/proxy.ts:50`,
      `apps/id/proxy.ts:71`. Cần cách khai hoặc nhận diện nhánh chỉ dùng khi dev.
- [ ] `https://tsumind.com${file}` bị báo "máy chủ động" dù biến là đường dẫn, không phải phần tiếp của tên máy chủ
      (`apps/frontend-main/pages/security.tsx:198-199`). Máy chủ đã khai đủ, nhưng chưa loại trừ được `${x}` bắt đầu bằng `.`, nên cần chốt cách viết.

## 3. Bằng chứng

`check-network-egress.sh` với tệp khai tạm chỉ có `tsumind.com`: 56 vi phạm. Bảng kiểm kê từng đích và dữ liệu gửi đi nằm ở
`docs/adr/0010-duong-mang-cua-website-chinh.md` của repo `tsumind`.

## 4. Phản hồi

- 24/12/2026, phiên điều phối. Chủ dự án đồng ý trực tiếp trong phiên.
- Loại `hub-web`: ADR-0054, cổng duyệt từng máy chủ theo bảng mục 4.
- Nguồn CSP chỉ dùng khi dev và địa chỉ ghép đường dẫn: sửa ở mã website, không nới cổng (ADR-0054 mục 2 điểm 5). Phiên điều phối mở PR ở repo tsumind.
