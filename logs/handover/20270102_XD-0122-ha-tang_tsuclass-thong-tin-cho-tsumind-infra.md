# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - TsuClass: thông tin hạ tầng cho tsumind-infra

- **Mã phiếu**: bổ sung cho XD-0122
- **Từ**: tsumind-dev/class-tsudev - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 02/01/2027
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: sau khi ADR-0071 gộp
- **AKB**: không

## 1. Đích

- Dự án Pages mới: `tsuclass`, dự kiến `tsuclass.pages.dev` - **chưa tạo** (chờ chuyển repo, việc của chủ dự án), nên chưa có bản chạy thử. Cloudflare có thể thêm hậu tố nếu tên đã bị dùng; lấy tên thật sau khi tạo.
- Worker kho dữ liệu: giữ `class-tsudev-store` (đổi tên là mất dữ liệu), không có route công khai ngoài `/healthz`.
- Địa chỉ cũ đang chạy: dự án Pages `class-tsudev`, `class.tsudev.com`.

## 2. Giới hạn `/api/` ở rìa

- Đường: `/api/auth/*`, `/api/school/*`, `/api/s/*`, `/api/rooms/*`, `/api/teacher/*`, `/api/system/*`, `/api/healthz`.
- Đề xuất một quy tắc chung cho host `class.tsumind.com`, đường bắt đầu `/api/`: 1000 yêu cầu / 10 giây mỗi IP. Mức rộng vì cả trường chung một IP; mức chặt theo từng nhóm đã đếm trong mã.

## 3. Chuyển hướng 301 từ `class.tsudev.com`

- KHÔNG 301 trong 30 ngày: `/support`, `/_next/*` (trang `/support` cần để chạy), để người dùng xuất dữ liệu trên trình duyệt.
- Không 301 trước khi địa chỉ mới đăng nhập được và repo báo đạt.

## 4. Điều kiện trước khi trỏ DNS

- Repo đã đổi `AUTH_ORIGIN`, `PUBLIC_HOST` (task 24.4) và chủ dự án đã chạy `scripts/chuyen-ten-mien.mjs` (thêm địa chỉ mới vào Access). Chưa đạt.
- Passkey gắn với `class.tsudev.com` sẽ không dùng được ở địa chỉ mới; cách đăng nhập mới (Google/mã email) nên có trước khi chuyển.

## 5. Bài học rút ra

- Khi 301 một web tĩnh, chừa cả tài nguyên `/_next/*` của trang còn giữ lại.

## 6. Kết quả (bên nhận điền)
