# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Gói Workers Free chỉ có 5 Cron Trigger cho CẢ tài khoản TsuMIND (đã hết)

- **Mã phiếu**: KN-0068
- **Từ**: tsutmylink (phiên `agent-tsutmylink`) - **Đến**: tsumind-standards
- **Thời điểm**: 14:10 21/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.120.0`)
- **Ưu tiên / hạn**: vừa
- **AKB**: LES-20261221-1352-c062

## 1. Bối cảnh

TT1 tsutmylink deploy Worker `tsutmylink-api-thu` có `triggers.crons` ⇒ `This account has reached the Workers Free limit of 5 cron triggers per
account [code: 10072]`. Hạn mức tính cho MỌI Worker của tài khoản TsuMIND (`9541f44e…`), đã dùng hết 5. Deploy hỏng NỬA CHỪNG: mã + custom
domain đã lên, cron không lên, wrangler không hoàn tác.

## 2. Việc / đề xuất cụ thể

- [ ] Ghi vào chuẩn Workers: tài khoản gói Free chỉ có 5 cron chung; việc định kỳ gắn thực thể (mỗi đơn vị, mỗi người dùng) dùng Alarm của
  Durable Object; cron chỉ cho việc toàn hệ và phải khai trong sổ dùng chung (repo nào giữ cron nào).
- [ ] Phiên điều phối: liệt kê 5 cron đang dùng (`GET /accounts/<id>/workers/scripts/<tên>/schedules`), gỡ cron thừa; quyết định Workers Paid
  (Q5) nếu cần thêm.
- [ ] Nghiệm thu deploy: kiểm đầu ra `wrangler deploy` không có dòng "only partially updated".

## 3. Bằng chứng

tsutmylink PR #130 (`server/src/don-vi.ts` `alarm()`, `server/scripts/kiem-cau-hinh.mjs` chặn `triggers.crons`), runbook
`docs/runbooks/API-HA-TANG.md` mục 6.

## 4. Bài học rút ra

- Hạn mức gói Free tính theo tài khoản, không theo Worker: một repo dùng hết thì repo khác deploy hỏng nửa chừng mà không cổng nào báo trước.

## 6. Tiêu chí xong

- Chuẩn có mục trên; có danh sách cron đang dùng của tài khoản.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `FREE_TIER_STACK.md` mục 3.0: quy tắc Alarm thay cron, bảng 5 cron đang dùng, nghiệm thu deploy.
- **Ngày**: 23/12/2026
- **Ghi chú cho phiên gửi**: bảng lập từ cấu hình repo, chưa đối chiếu API (máy này không có `tsu-kv`). Không cron nào thừa rõ ràng; ứng viên bỏ đầu tiên là `la-ban-api-staging`.
