# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Deploy key bị gỡ âm thầm, workflow định kỳ đỏ 2,5 ngày không ai biết

- **Mã phiếu**: KN-0032
- **Từ**: scoop-bucket (phiên `scoop-bucket-42`) - **Đến**: tsumind-standards
- **Thời điểm**: 23:20 07/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa
- **AKB**: ISS-20261207-2226-0023 (scoop-bucket)

## 1. Bối cảnh

Excavator của scoop-bucket (cập nhật manifest theo lịch, đẩy lên `main` bằng deploy key) đỏ 5 lượt liên tiếp từ 05/12 07:43Z:
`git@github.com: Permission denied (publickey)`. Khoá công khai đã biến khỏi `repos/<o>/<r>/keys` trong khi secret `BOT_DEPLOY_KEY`
(environment `bot`) vẫn còn. Không rõ ai/việc gì gỡ khoá (dọn khoá, đổi tên org?). Phát hiện tình cờ khi kiểm Phase TM9d.

## 2. Việc / đề xuất cụ thể

- [ ] Rà các repo khác dùng deploy key/secret SSH (excavator, bot đẩy commit): `gh api repos/<o>/<r>/keys` rỗng mà workflow còn
      `ssh-key: ${{ secrets.* }}` ⇒ đang hỏng.
- [ ] Đề xuất cổng/giám sát (`--kiem` chỉ đọc hoặc lịch đầu phiên): workflow chạy theo lịch có >= 2 lượt `failure` liên tiếp trên nhánh
      mặc định ⇒ báo ở đầu phiên của repo đó.
- [ ] Quy trình dọn khoá/xoay khoá: trước khi gỡ deploy key, đối chiếu secret + workflow đang dùng nó (ghi vào SECURITY_BASELINE 12.x).

## 3. Bằng chứng

- tsumind-org/scoop-bucket run 47777220841 (đỏ), 47864646013 (xanh sau khi chủ dự án ủy quyền tạo deploy key mới id 172410528, 07/12/2026).

## 4. Bài học rút ra

- Khoá do workflow định kỳ dùng hỏng âm thầm: không PR, không check bắt buộc nào đỏ. Cần giám sát chủ động lượt chạy theo lịch.
- Tạo lại deploy key an toàn: sinh trong thư mục tạm 700, `gh api .../keys -F key=@<pub>`, `gh secret set --env <env> < <priv>`, `shred -u`
  ngay; không in khoá.

## 6. Tiêu chí xong

- Đã rà các repo có bot SSH; có cơ chế báo workflow định kỳ đỏ liên tiếp.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
