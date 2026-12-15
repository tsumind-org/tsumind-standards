# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Đổi tên ứng dụng Cloudflare Access của `console.` sang TsuMIND

- **Mã phiếu**: XD-0069
- **Loại**: XD (bị chặn - ghi Cloudflare Access là nhóm hạ tầng nhạy, chỉ phiên điều phối dùng)
- **Từ**: `tsumind-org/tsumind` (phiên website chính) - **Đến**: phiên điều phối (tsumind-standards)
- **Thời điểm**: 15/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: trung bình - chủ dự án báo 15/12/2026, chỉ ảnh hưởng chữ hiển thị
- **Chủ dự án chốt 15/12/2026**: phiên điều phối làm (phương án 1), không tự đổi tay

## 1. Bối cảnh

Mở `console.tsudev.com` hoặc `console.tsumind.com` khi chưa có phiên ⇒ màn đăng nhập Cloudflare Access ghi
**"Log in to TsuDEV console"**. Đo 15/12/2026: hai tên miền dùng chung MỘT ứng dụng Access (cùng `kid`/AUD), team
`purple-cake-8f2a.cloudflareaccess.com`.

Nguyên nhân: ứng dụng được tạo 26/11/2026 bằng `scripts/cloudflare-access-console.sh --ap-dung` (repo tsumind) với tên
"TsuDEV console". Script đổi sang `"name": "TsuMIND console"` ở #433 (TM7) nhưng KHÔNG chạy lại, nên tên trên Cloudflare
giữ bản cũ. KHÔNG được chạy lại script nguyên trạng: `DOMAIN` mặc định vẫn là `console.tsudev.com` và lệnh `PUT` gửi thân
thiếu `destinations` ⇒ có nguy cơ gỡ `console.tsumind.com` khỏi ứng dụng (mất lớp L1 trên tên chính).

## 2. Việc / đề xuất cụ thể

- [ ] (phiên điều phối, token nhóm Access) Đọc ứng dụng Access hiện có, đổi DUY NHẤT `name` thành `TsuMIND console`
      (GET rồi PUT lại đủ trường, giữ nguyên `domain`, `destinations`, policy, AUD). Đối chiếu AUD trước/sau = không đổi.
- [ ] Kiểm: mở `https://console.tsumind.com` ẩn danh ⇒ "Log in to TsuMIND console"; `console.tsudev.com` vẫn bị chặn.
- [ ] Tuỳ chọn: tên tổ chức Zero Trust (`organizations.name`) nếu còn "TsuDEV".
- [ ] Repo tsumind sửa script (giữ `destinations`, `DOMAIN` mặc định `console.tsumind.com`) để lần chạy sau không ghi đè.

## 3. Bằng chứng

- Chuyển hướng 302 của `https://console.tsumind.com/` và `https://console.tsudev.com/` tới cùng team, cùng `kid`.
- `scripts/cloudflare-access-console.sh` dòng 28 (`DOMAIN=console.tsudev.com`), dòng 93 (`"name": "TsuMIND console"`).

## 4. Bài học rút ra

- Đổi giá trị trong script dựng hạ tầng idempotent KHÔNG đổi tài nguyên đã dựng: phải chạy lại (hoặc ghi "chưa áp dụng"
  trong STATE). Đợt đổi tên toàn hệ (D-18) nên có bước rà mọi script `--ap-dung` đã từng chạy.
- Script `PUT` cả đối tượng phải đọc rồi gửi lại đủ trường, nếu không lần chạy lại xoá cấu hình thêm tay.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Phiên điều phối đổi `name` qua API (chọn) | Đúng phân quyền hạ tầng nhạy, AUD giữ nguyên | Cần phiên điều phối | tsumind |
| Chủ dự án đổi tay ở Zero Trust → Access → Applications | Nhanh, một ô | Thủ công | tsumind |

## 6. Tiêu chí xong

- Màn Access ghi "TsuMIND console"; AUD không đổi; `console.` vẫn chặn người ngoài danh sách.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chủ dự án cấp token tạm "Access: Apps and Policies Edit" (qua clipboard, `tsu-nhan-bi-mat`, tệp 600). GET ứng dụng duy nhất
  (AUD `a7518052...`, `domain` `console.tsudev.com`, destinations `console.tsudev.com` + `console.tsumind.com`, policy `54a79652` "Người
  điều hành (danh sách email)" allow) ⇒ PUT lại đủ trường, chỉ đổi `name` "TsuDEV console" → "TsuMIND console" ⇒ GET đối chiếu: AUD,
  domain, destinations, policy KHÔNG đổi. Kiểm ngoài: `console.tsumind.com` và `console.tsudev.com` đều 302 về
  `purple-cake-8f2a.cloudflareaccess.com` (vẫn được bảo vệ); trang đăng nhập hiện "TsuMIND console". Không chạy
  `scripts/cloudflare-access-console.sh` của repo tsumind. Tệp token tạm đã `shred -u` trên máy.
- **Còn lại**: 👤 [OWNER] thu hồi token tạm ở Cloudflare (My Profile/Account → API Tokens) - token không có quyền tự thu hồi. Phiếu
  `LO-0042` ở repo tsumind: sửa `scripts/cloudflare-access-console.sh` (giữ `destinations`, DOMAIN mặc định `console.tsumind.com`). Tên tổ
  chức Zero Trust (tuỳ chọn): chưa kiểm - token chỉ có quyền Access Apps.
- **Ngày**: 15/12/2026
