# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Deploy key bị gỡ âm thầm, workflow định kỳ đỏ 2,5 ngày không ai biết

- **Mã phiếu**: KN-0032
- **Từ**: scoop-bucket (phiên `scoop-bucket-42`) - **Đến**: tsumind-standards
- **Thời điểm**: 23:20 07/12/2026
- **Trạng thái**: ĐÓNG (08/12/2026, `13.55.0`)
- **Ưu tiên / hạn**: vừa
- **AKB**: ISS-20261207-2226-0023 (scoop-bucket)

## 1. Bối cảnh

Excavator của scoop-bucket (cập nhật manifest theo lịch, đẩy lên `main` bằng deploy key) đỏ 5 lượt liên tiếp từ 05/12 07:43Z:
`git@github.com: Permission denied (publickey)`. Khoá công khai đã biến khỏi `repos/<o>/<r>/keys` trong khi secret `BOT_DEPLOY_KEY`
(environment `bot`) vẫn còn. Không rõ ai/việc gì gỡ khoá (dọn khoá, đổi tên org?). Phát hiện tình cờ khi kiểm Phase TM9d.

## 2. Việc / đề xuất cụ thể

- [x] Rà các repo khác dùng deploy key/secret SSH (excavator, bot đẩy commit): `gh api repos/<o>/<r>/keys` rỗng mà workflow còn
      `ssh-key: ${{ secrets.* }}` ⇒ đang hỏng.
- [x] Đề xuất cổng/giám sát (`--kiem` chỉ đọc hoặc lịch đầu phiên): workflow chạy theo lịch có >= 2 lượt `failure` liên tiếp trên nhánh
      mặc định ⇒ báo ở đầu phiên của repo đó.
- [x] Quy trình dọn khoá/xoay khoá: trước khi gỡ deploy key, đối chiếu secret + workflow đang dùng nó (ghi vào SECURITY_BASELINE 12.x).

## 3. Bằng chứng

- tsumind-org/scoop-bucket run 47777220841 (đỏ), 47864646013 (xanh sau khi chủ dự án ủy quyền tạo deploy key mới id 172410528, 07/12/2026).

## 4. Bài học rút ra

- Khoá do workflow định kỳ dùng hỏng âm thầm: không PR, không check bắt buộc nào đỏ. Cần giám sát chủ động lượt chạy theo lịch.
- Tạo lại deploy key an toàn: sinh trong thư mục tạm 700, `gh api .../keys -F key=@<pub>`, `gh secret set --env <env> < <priv>`, `shred -u`
  ngay; không in khoá.

## 6. Tiêu chí xong

- Đã rà các repo có bot SSH; có cơ chế báo workflow định kỳ đỏ liên tiếp.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.55.0`: `scripts/agent-hooks/lich-do.py` (chỉ đọc; `LICH_DO` >= 2 lượt đỏ liên tiếp trên nhánh mặc định,
  `KHOA_MAT` workflow dùng `ssh-key` mà repo không còn deploy key) + bộ đệm cho hook đầu phiên (dòng `[12.10]` ở đúng repo) +
  `SECURITY_BASELINE.md` 12.10 (giám sát hằng ngày, gỡ/thay khoá + secret theo cặp sau khi đối chiếu workflow). Rà 22 repo của org:
  repo có bot SSH chỉ scoop-bucket (đã sửa, nay sạch) và **homebrew-tap - cũng mất deploy key cùng cửa sổ 04/12 08:08Z - 05/12 07:43Z**
  ⇒ phiếu LO-0024; thêm `tsutramon` `link-check.yml` đỏ 2 lượt ⇒ phiếu LO-0023.
- **Ngày**: 08/12/2026
- **Ghi chú cho phiên gửi**: nguyên nhân gỡ khoá chưa rõ - API nhật ký kiểm toán org cần gói Enterprise (404); chủ dự án xem trên web
  (Org settings - Audit log, lọc `action:public_key.delete` khoảng 04-05/12). Timer `tsumind-lich-do` cài theo README hook.
