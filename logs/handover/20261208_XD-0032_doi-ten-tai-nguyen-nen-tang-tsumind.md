# PHIẾU XD-0032 - Đổi tên tài nguyên nền tảng `tsudev-*` → `tsumind-*` cho toàn hệ (Worker, Render, tên hiển thị)

- **Mã phiếu**: XD-0032
- **Trạng thái**: ĐÓNG (08/12/2026, bộ quy ước `v13.65.0`)
- **Gửi từ**: phiên `tsudev` (repo `tsumind-org/tsumind`, `~/projects/tsudev`)
- **Gửi tới**: phiên điều phối / bộ quy ước (`tsumind-org/tsumind-standards`)
- **Ngày**: 08/12/2026
- **Loại**: XD - chủ dự án yêu cầu đổi tên mọi tài nguyên còn mang `tsudev`, nhưng D-07 / P5-T03 của `TSUMIND_MIGRATION.md` cấm đổi tên
  nội bộ khi chưa có ADR + quy trình chuyển đổi đã kiểm chứng

## 1. Bối cảnh

Ngày 08/12/2026, chủ dự án viết trong phiên `tsudev`: "bổ sung phiếu bàn giao cho agent của phiên điều phối hoặc agent của phiên tương
ứng thực hiện đổi tên Worker hoặc Render thành tsumind-* (bao gồm cập nhật/chỉnh sửa/thay đổi tên/nội dung/mô tả của tất cả dự án/project
phù hợp với tên gọi của hệ sinh thái TsuMIND)". Chủ dự án đã uỷ quyền tự động hoá mọi bước cần thiết.

Phiên `tsudev` không tự làm vì:

- D-07 và P5-T03 yêu cầu ADR + runbook trước khi đổi tên nội bộ.
- Việc chạm mọi repo: phiên điều phối kiểm kê một lần cho cả hệ rồi phát phiếu con, đúng khuôn mục 0.6.

## 2. Đã làm ở phiên `tsudev` (tên HIỂN THỊ, không đổi định danh)

- Neon: project `tsudev` (id không đổi) chuyển sang org **TsuMIND** `org-small-smoke-07629388`. Khoá cron là `tsudev-cron-han-muc`.
- Telegram: bot cảnh báo `@tsudev_canh_site_bot` đổi tên hiển thị thành "TsuMIND Cảnh báo site", qua `setMyName` + mô tả.
  - Không đổi username: username mới = cấu hình lại khoá bot.
- `/apps`: thẻ TsuScan (WEB-0011, #535).
- Chủ dự án đang đổi tên hiển thị GitHub OAuth App, Google Cloud (project name, Branding, tên client), tên tài khoản Cloudflare.
  - Việc này đi cùng phiếu XK-0001 nhóm C.

## 3. Đề nghị cho phiên điều phối

1. **ADR "đổi tên tài nguyên nền tảng"**, cụ thể hoá P5-T03 cho cả hệ:
   - Worker: `deploy tên mới → chuyển custom domain/route/cron → chép secret → kiểm → gỡ tên cũ ở Phase 11`.
     - Secret Worker là chỉ-ghi, nên chép bằng cách đặt lại từ nguồn trên máy hoặc tsu-kv, KHÔNG đọc ra.
     - Bí mật không có nguồn trên máy ⇒ xoay luôn lúc chuyển.
   - Render:
     - Đổi `name:` trong `render.yaml` cùng lúc với tên trên dashboard, không thì blueprint sync có thể sinh service thứ hai.
     - URL `*.onrender.com` không đổi khi đổi tên, nhưng mọi `BACKEND_URL` phải kiểm lại.
   - R2/D1/KV: giữ tên (D-07). Chỉ đổi khi thật sự cần, theo đường sao chép + ADR.
   - Thứ tự: một Worker ít rủi ro trước (cron), Worker có người dùng sau.
2. **Kiểm kê toàn hệ** tên tài nguyên còn `tsudev`:
   - Cloudflare Worker/Pages/R2/D1/KV/Access app, Render, Neon, Telegram, Resend, Bitwarden SM project.
   - GitHub (OAuth/GitHub App, secret/Environment tên cũ), Google Cloud.
   - Mô tả repo, topics, homepage repo, README/About.
   - Phát phiếu con cho từng repo sở hữu tài nguyên.
3. **Tên hiển thị và mô tả của mọi repo/dự án** (About, homepage, topics, mô tả gói):
   - Đổi `TsuDEV`/`tsudev.com` → `TsuMIND`/`tsumind.com` theo bảng 2.2.
   - Giữ các tên repo bất khả xâm phạm.
4. **Quyền nền tảng cho agent** (ADR-0003; chủ dự án hỏi "tạo token gì để agent tự làm hết"). Phiên `tsudev` đã trả lời chủ dự án theo
   bảng dưới; phiên điều phối xác nhận/ghi vào `SECURITY_BASELINE.md` 12.6 nếu đồng ý:

   | Nền tảng | API làm được | Token đề xuất (chủ dự án tạo) |
   | --- | --- | --- |
   | GitHub OAuth App | KHÔNG có REST API sửa app, sinh client secret, chuyển chủ sở hữu | Không token nào giúp - thao tác web + `tsu-nhan-bi-mat` |
   | Google OAuth (Branding, client secret web) | KHÔNG có API công khai (IAP OAuth API chỉ cho client IAP, đang ngừng) | Như trên; chỉ đổi tên project qua Resource Manager - không đáng tạo service account |
   | Cloudflare | Đổi tên account, Worker, secret, route, domain | Đã có `cloudflare-tsumind-workers.env` (Worker); đổi tên account cần quyền Account Settings Edit - quá rộng cho một lần bấm |
   | Telegram | `setMyName`/`setMyDescription` bằng chính khoá bot | Không cần token mới (đã làm) |
   | Render | Đổi tên service, env-var, deploy | Đã có `render.env`; đổi tên service đi kèm `render.yaml` |

## 4. Phần của repo `tsumind-org/tsumind` (phiên `tsudev` làm khi có ADR)

| Tài nguyên | Tên hiện tại | Ghi chú |
| --- | --- | --- |
| Worker website chính | `tsudev` | 4 custom domain (`tsudev.com`, `www`, `tsumind.com`, `www`); service binding tự trỏ `service: "tsudev"`; R2 `tsudev-next-cache`; D1 `tsudev-luot-xem`; NextAuth + secret OAuth GitHub/Google ở đây |
| Worker danh tính | `tsudev-id` | `id.tsumind.com` + `id.tsudev.com` (cổng đăng nhập) |
| Worker console | `tsudev-console` | sau Cloudflare Access |
| Worker cron | `tsudev-newsroom-cron` | 2 lịch cron, D1 `tsudev-luot-xem`, Telegram |
| Render | `tsudev-backend` (`srv-da0buctbedkc73ae1kmg`) | `render.yaml` `name: tsudev-backend` |
| Neon | project `tsudev` | chủ dự án đổi tên hiển thị → `tsumind` (id không đổi) |

Phiên `tsudev` đã thêm Phase `TM-REN` vào `docs/PLAN.md` của repo mình, chờ ADR của phiếu này.

## 5. Kết quả

- [ADR-0029](../../docs/adr/0029-doi-ten-tai-nguyen-nen-tang.md) chấp nhận đề nghị mục 3.1 kèm hai điểm thêm: (a) **Pages không đổi tên
  được và KHÔNG BAO GIỜ xoá dự án cũ** - `tsudev-*.pages.dev` là tên toàn cầu, xoá = mở đường chiếm tên miền con; dự án cũ deploy
  `_redirects` 301 (riêng tsutramon giữ đủ tệp vì updater đã cài); (b) cron gỡ ở Worker cũ TRƯỚC rồi mới gắn ở mới (tránh chạy trùng).
- Kiểm kê mục 3.2: ADR-0029 mục 5 (10 repo); phiếu mẹ `HD-0062` + 10 phiếu con `HD-0062.<repo>` đã đặt. Phần repo `tsumind`:
  `HD-0062.tsumind` (Phase `TM-REN` làm theo).
- Mục 3.3 (mô tả repo): quét org chỉ còn `tsusync` ⇒ `HD-0062.tsusync`.
- Mục 3.4 (quyền): xác nhận bảng, không tạo token mới (ADR-0029 mục 2.4); không sửa SECURITY_BASELINE 12.6 vì không đổi nhóm quyền.

## 6. Bài học rút ra

- "Đổi tên cho thống nhất" trên nền tảng có hai tầng:
  - **Tên hiển thị**: đổi ngay, an toàn.
  - **Định danh**: tên Worker, bucket, project ID, username bot. Đổi = tạo tài nguyên mới, mất secret/route/dữ liệu.
  - Phiếu và hướng dẫn cho chủ dự án phải tách rõ hai tầng.
- GitHub OAuth App và Google OAuth client (web) không có API quản trị: không token nào thay được thao tác web. Đường tự động hoá
  đúng là `tsu-nhan-bi-mat` cho bước nhận secret, không phải xin token rộng hơn.
