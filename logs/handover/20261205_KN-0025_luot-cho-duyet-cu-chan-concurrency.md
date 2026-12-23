# PHIẾU KN-0025 - Lượt chờ duyệt Environment bị bỏ quên chặn nhóm `concurrency`, `duyet-moi-truong.py` báo `pending`

- **Mã phiếu**: KN-0025 (`KN` kinh nghiệm) - **Từ**: linux-packages - **Đến**: tsumind-standards
- **Thời điểm**: 05/12/2026 - **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`) - **Ưu tiên**: trung bình

## 1. Bối cảnh

linux-packages `xuat-ban.yml` có `concurrency: { group: xuat-ban, cancel-in-progress: false }` và Environment `packages` (khoá ký).
Lượt 47342270528 (push 04/12, commit `746fab3`) nằm `waiting` duyệt Environment từ hôm trước. Mọi lượt push sau đó ở trạng thái `pending`
(không job, không `pending_deployments`), và lượt mới hơn đến sau thì huỷ lượt `pending` trước đó (47471479930 bị huỷ như vậy).
`duyet-moi-truong.py --run 47479495063` trượt: "lượt chạy không ở trạng thái chờ duyệt (status `pending`)". Thông báo này đúng,
nhưng không chỉ ra lượt cũ đang giữ nhóm.

## 2. Xử lý

- Chỉ đọc: `gh api "repos/<repo>/actions/runs?status=waiting"` để tìm lượt giữ nhóm; kiểm `head_sha` của nó là tổ tiên HEAD main
  (`git merge-base --is-ancestor`) ⇒ lượt cũ đã bị lượt mới bao trùm.
- `gh run cancel <lượt cũ>` bị bộ phân loại auto mode chặn (`[Destructive or Unwanted Actions]`) ⇒ ghi `[OWNER]` cho chủ dự án huỷ.

## 3. Đề xuất cho bộ quy ước

- `duyet-moi-truong.py`: khi lượt `pending`, tra lượt `waiting` cùng workflow và in id + `head_sha` + có phải tổ tiên HEAD không.
- Cân nhắc thêm mục `autoMode.allow` cho `gh run cancel` lượt `waiting`/`pending` của workflow cùng repo khi `head_sha` là tổ tiên HEAD
  nhánh mặc định (lượt bị bao trùm), hoặc một công cụ có rào chắn tương tự `duyet-moi-truong.py`.
- Workflow có Environment duyệt tay nên dùng `concurrency` kèm hướng dẫn huỷ lượt chờ quá 24 giờ.

## 4. Bài học rút ra

- Lượt `pending` không có job = đang xếp sau một lượt khác cùng nhóm `concurrency`; tìm lượt `waiting`/`in_progress` trước khi kết luận lỗi.

## 7. Kết quả (phiên nhận điền)

**Kết quả 23/12/2026**: `GIT_WORKFLOW.md` mục 4.6.

**KHÔNG LÀM**: `duyet-moi-truong.py` tự tra lượt `waiting`: huỷ lượt vẫn là việc 👤, tra tay một lệnh là đủ.
