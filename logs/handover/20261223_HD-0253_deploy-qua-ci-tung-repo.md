# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Chuyển deploy production sang CI, từng repo

- **Mã phiếu**: HD-0253
- **Từ**: phiên kênh LM trên máy chính - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 23/12/2026
- **Trạng thái**: ĐANG LÀM - còn `app-la-ban` (máy `dell`), `tsumind-nuicam3d`; `tsumind` giữ deploy từ máy (chủ dự án 27/12/2026); chưa chặn lệnh cục bộ
- **Ưu tiên / hạn**: vừa; mỗi repo làm khi có phiên của repo đó
- **AKB**: -

## 1. Bối cảnh

Chủ dự án chốt trong phiên LM ngày 23/12/2026 (phiếu kênh LM-110): mọi máy chỉ deploy production qua CI, chuyển dần từng repo. Đây là tầng 0 của ADR-0003.
Repo chưa có workflow deploy chạy được thì vẫn deploy cục bộ như cũ, để không gãy việc đang chạy.

## 2. Việc của từng repo (một PR riêng)

1. Kiểm đường deploy thật: workflow, hay tích hợp Git của Cloudflare/Vercel. Bảng dưới dò theo từ khoá nên có thể sót.
2. Thêm workflow deploy khi gộp `main` hoặc gắn thẻ: `environment: production` chỉ nhánh `main`, token hẹp nhất đặt ở Environment secret của repo, action ghim SHA (ADR-0003 mục 4.1).
   Repo có dữ liệu cá nhân production thêm người duyệt bắt buộc.
3. Chạy đạt ít nhất một lần, kiểm trang đang chạy.
4. Sau đó mới gỡ hoặc chặn lệnh deploy cục bộ, rồi thu hồi quyền ghi của token máy nếu không repo nào khác dùng.

## 3. Bảng tiến độ

| Repo | Lệnh deploy cục bộ đang có | Workflow deploy | Đã cấm cục bộ |
| --- | --- | --- | --- |
| `app-la-ban` | `workers/api/package.json` | chưa thấy | - |
| `lotus-share` | `scripts/deploy-website.sh` (khẩn cấp) | `website-deploy.yml`, đạt 24/12/2026 | - |
| `tsucontact` | `website/package.json` | `deploy-website.yml`, Environment và token đặt 26/12/2026 | - |
| `tsucwico` | `scripts/deploy-website.sh` (khẩn cấp) | `deploy-website.yml`, đạt 24/12/2026 | - |
| `tsumind` | `package.json`, `infrastructure/canh-site-cron` | không làm: chủ dự án chọn 27/12/2026 giữ agent tự deploy từ máy, vì qua CI thì mỗi lần phải bấm duyệt | không cấm |
| `tsudisk` | `website/scripts/deploy.sh` (khẩn cấp) | `deploy-website.yml`, đạt 24/12/2026 | - |
| `tsuswico` | `scripts/deploy-website.sh` (khẩn cấp) | `deploy-website.yml`, đạt 25/12/2026 | - |
| `tsutramon` | `scripts/deploy-website.sh` (khẩn cấp) | `website.yml`, đạt 24/12/2026 | - |
| `tsumind-nuicam3d` | `agents.sh` | chưa thấy | - |
| `app-lich`, `qulythuchi`, `sound-db`, `tsufiles`, `tsuguard` | còn lệnh cục bộ | có, đạt gần nhất 23-24/12/2026 | - |
| Repo ngoài TsuMIND | không liệt kê ở đây (ADR-0010: repo này công khai) | theo phiên của từng hệ | - |

`linux-packages`, `tsuscan`, `tsusync`, `tsutmylink`: chỉ thấy đường CI.

## 4. Tiêu chí xong

Mọi dòng ở mục 3, trừ `tsumind`, có workflow đã chạy đạt và cột cuối ghi số PR; không còn token ghi production ở máy cho các repo này.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
