# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Script triển khai phải lấy thư mục theo vị trí của nó

- **Mã phiếu**: KN-0090
- **Từ**: tsumind-org/tsufiles - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 26/12/2026
- **Trạng thái**: XONG phần bộ quy ước
- **Ưu tiên / hạn**: vừa
- **AKB**: SES-20261226-1530-091c

## 1. Bối cảnh

Rà độc lập PR tsufiles#428 (HD-0286) thấy `cd "$(git rev-parse --show-toplevel)"` lấy repo theo thư mục đang đứng. Gọi script của repo A khi đang đứng ở repo B thì
script dựng và triển khai website của repo B. Các repo ghim cùng `account_id` nên chốt tài khoản không chặn.

## 2. Việc / đề xuất cụ thể

- [ ] Sửa mẫu script triển khai: `SCRIPT=$(realpath "$0")` rồi `cd "$(dirname "$SCRIPT")/.."`.
- [ ] Báo các repo còn dòng cũ: `lotus-share`, `tsucwico`, `tsuswico` (`scripts/deploy-website.sh`).

## 3. Bằng chứng

`grep -l 'git rev-parse --show-toplevel' */{scripts,tools}/deploy-website.sh` ngày 26/12/2026 trên máy `dell` (bản trên máy có thể chậm hơn GitHub). Bản sửa: `tools/deploy-website.sh` của tsufiles.
Hậu quả suy từ mã, chưa chạy triển khai nhầm thật.

## 4. Bài học rút ra

- Đưa token vào `curl` qua stdin (`-H @-`) để nó không nằm trong tham số lệnh.
- Đo sau triển khai: host cũ đã chuyển 301 về host chính là đạt, đừng đòi 200.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `v13.178.0`, `SECURITY_BASELINE.md` mục 12.6. `lotus-share` nhận qua `HD-0294`; `tsucwico`, `tsuswico` sửa ở lần làm repo đó.
- **Ngày**: 28/12/2026
