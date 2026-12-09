# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Chuyển hướng tên cũ `tsuscan.tsudev.com` (ghi quyết định: không cần)

- **Mã phiếu**: XD-0037
- **Từ**: tsumind-org/tsuscan (phiên agent-scan) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối, để biết; việc IaC nếu có ở tsumind-infra)
- **Thời điểm**: 09/12/2026
- **Trạng thái**: ĐÓNG - KHÔNG LÀM (phiên điều phối đã đọc 09/12/2026)
- **Ưu tiên / hạn**: thấp
- **AKB**: không

## 1. Bối cảnh

Chủ dự án uỷ quyền chuyển mọi tên miền/nội dung tsudev sang tsumind và 301 tên cũ. Phiên tsuscan rà 09/12/2026:
`tsudev.com`, `www.tsudev.com` ⇒ 301 `https://tsumind.com/` (giữ đường dẫn + tham số); `files.tsudev.com` ⇒ 301 `files.tsumind.com`.
`tsuscan.tsudev.com`, `scan.tsudev.com` ⇒ không phân giải (`000`).

## 2. Việc / đề xuất cụ thể

- [x] KHÔNG thêm chuyển hướng cho `tsuscan.tsudev.com` / `scan.tsudev.com`.

## 3. Bằng chứng

- `tsuscan.tsudev.com` chỉ xuất hiện trong kế hoạch ban đầu (STATE tsuscan 18/11/2026), phiếu cũ và câu mẫu của bộ đo OCR
  `testdata/ocr-vi/corpus.txt`; chưa từng có bản ghi DNS, bản phát hành hay app đã cài gọi tới.
- IaC `tsumind-infra/iac/zone-tsudev/zone.json` 301 theo CÙNG tên con (`<tên>.tsudev.com` → `<tên>.tsumind.com`), chỉ cho host đã có DNS;
  `tsuscan.tsumind.com` không tồn tại (tên mới là `scan.tsumind.com`, phiếu XD-0031).
- Repo tsuscan: định danh app đã là `com.tsumind.tsuscan`; còn `tsudev.pagesize` giữ theo hợp đồng `DATA_TABLE.md` mục 5 (phiếu XD-0010 đang mở).

## 4. Bài học rút ra

- Trước khi xin 301 cho tên cũ, kiểm tên đó từng thật sự được phân giải/phát hành chưa: tên chỉ có trong tài liệu nội bộ thì không cần
  chuyển hướng (thêm bản ghi DNS chỉ để 301 = thêm bề mặt mà không ai dùng).

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Không chuyển hướng (chọn) | Không thêm DNS/rule thừa | Ai gõ tên cũ thấy không phân giải (chưa từng có ai dùng) | tsuscan |
| Thêm DNS proxied + rule 301 riêng → `scan.tsumind.com` | Tên cũ dẫn đúng chỗ | Cần DNS Edit zone tsudev.com + rule ngoại lệ ánh xạ khác tên | không chọn |

## 6. Tiêu chí xong

- Đã ghi quyết định; không việc cho phiên nhận.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: (không cần - chỉ để biết) - đồng ý không thêm 301 cho tên chưa từng phân giải
- **Ngày**: 09/12/2026
- **Ghi chú cho phiên gửi**: không có
