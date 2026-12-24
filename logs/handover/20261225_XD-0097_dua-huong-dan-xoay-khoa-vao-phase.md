# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Đưa hướng dẫn xoay khóa XD-0096 vào Phase

- **Mã phiếu**: XD-0097
- **Từ**: phiên máy DELL (chủ dự án giao) - **Đến**: phiên điều phối `tsumind-org/tsumind-standards`
- **Thời điểm**: 25/12/2026
- **Trạng thái**: ĐANG XỬ LÝ
- **Ưu tiên / hạn**: cao - xếp trước việc thường
- **AKB**: không

## 1. Bối cảnh

Chủ dự án muốn được dẫn từng bước, theo từng giai đoạn, để thao tác khóa chính xác. Nội dung đủ nằm ở phiếu `XD-0096` trong repo riêng tư `tsumind-org/tsumind-infra`,
nhánh `dell/docs/phieu-xoay-khoa-20261225`. Repo này công khai nên phiếu này không nêu chi tiết.

## 2. Việc / đề xuất cụ thể

- [ ] Đọc `XD-0096` ở `tsumind-infra`.
- [ ] Thêm một Phase vào `docs/PLAN.md`, mỗi giai đoạn của `XD-0096` là một mục con. Chỉ ghi mã phiếu và số giai đoạn, MUST NOT chép tên khóa, nơi đặt hay tình trạng vào repo này.
- [ ] Mở đầu bằng giai đoạn 0, rồi dẫn chủ dự án **mỗi tin nhắn một bước**, chờ xác nhận mới sang bước kế.
- [ ] Việc thuộc repo khác để phiên của repo đó làm (ADR-0055). Kết quả ghi vào `XD-0096`.

## 3. Bằng chứng

- Phiếu gốc và kết quả đã làm: `tsumind-infra`, PR #30.

## 4. Bài học rút ra

- Phiếu về khóa chưa xoay đặt ở repo riêng tư; repo công khai chỉ giữ phiếu trỏ.
- Khi nhờ chủ dự án thao tác khóa, đưa từng bước kèm dấu hiệu đúng và điểm dừng, không đưa danh sách dài.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Phiếu đủ ở repo riêng tư, phiếu trỏ ở đây (chọn) | Không lộ tình trạng khóa | Phải đọc hai nơi | Phiên máy DELL |
| Một phiếu đủ ở đây | Một nơi đọc | Công khai tình trạng khóa | Loại |

## 6. Tiêu chí xong

- `docs/PLAN.md` có Phase trỏ tới `XD-0096`, và chủ dự án đã nhận bước đầu tiên của giai đoạn 0.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `docs/PLAN.md` có Phase XK-DP (Q0 trong hàng đợi) trỏ tới `XD-0096`; bắt đầu dẫn chủ dự án từ giai đoạn 0.
- **Ngày**: 25/12/2026
- **Ghi chú cho phiên gửi**: tiến độ từng giai đoạn ghi ở `XD-0096`, không ghi ở đây.
