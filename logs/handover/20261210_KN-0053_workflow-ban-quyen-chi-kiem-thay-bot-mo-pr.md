# PHIẾU KN-0053 - Workflow chụp số liệu (BQ1) nên CHỈ KIỂM + mở issue, không để bot commit + mở PR

- **Mã phiếu**: KN-0053
- **Từ**: `tsumind-org/lotus-share` (phiên Claude, phiếu BQ1) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 10/12/2026
- **Trạng thái**: ĐÃ XỬ LÝ (13.84.0, 11/12/2026)
- **Ưu tiên / hạn**: thường - trước khi repo khác dựng workflow BQ1 (tsufiles đang làm Phase BQ1)
- **Phiếu liên quan**: 20261125-BQ1 (mọi repo sản phẩm), tsutramon #119 (mẫu gốc), lotus-share #166/#168/#169

## 1. Bối cảnh

Mẫu workflow `ban-quyen.yml` của tsutramon (#119) chụp số liệu GitHub hằng tuần, commit bằng `github-actions[bot]`, force-push nhánh
`chore/ban-quyen-github` rồi mở PR. lotus-share chép mẫu này (#166). Lần chạy thử đầu tiên (run 48470643698) cho thấy hai việc:

1. Repo tắt "Allow GitHub Actions to create and approve pull requests" ⇒ `gh pr create` bị từ chối (mẫu đã tính trước).
2. Mở PR bằng tài khoản máy thì `duyet-pr.py` từ chối duyệt: `NGOÀI-MÁY: commit ... tác giả 'github-actions[bot]'` (ADR-0004/0005,
   AGENT_PROTOCOL 6.3.1 điểm 5). Vậy là **tuần nào cũng bị chặn**, và cách duy nhất để gộp là nới cổng tài khoản máy - làm yếu bảo mật.

## 2. Cách đã khắc phục (lotus-share #169)

- Workflow CHỈ KIỂM: `node scripts/ban-quyen-github.mjs --check` (mã 0 khớp, **3 lệch**, 1 lỗi mạng/API ⇒ job đỏ, không mở issue
  nhầm). Lệch ⇒ mở/cập nhật issue nhãn `ban-quyen`.
- Quyền job còn `contents: read` + `issues: write`: bỏ `contents: write`, `pull-requests: write` và token trong URL push.
- Agent thấy issue mở ⇒ chạy script trên máy, commit bằng danh tính máy, PR qua `duyet-pr.py` như mọi PR khác; gộp xong đóng issue.
- Thân issue chỉ gồm dòng đếm + login (đã lọc regex `[A-Za-z0-9-]`), không chứa tên hiển thị do người khác đặt ⇒ không @mention hàng loạt.

## 3. Đề xuất

- [x] Bộ quy ước ghi mẫu "workflow dữ liệu định kỳ = chỉ kiểm + issue; ghi repo qua máy" (áp chung cho mọi job định kỳ đổi tệp trong
      repo, không riêng BQ1), có thể kèm mẫu `templates/` từ `lotus-share/.github/workflows/ban-quyen.yml`.
- [x] Báo tsutramon (workflow cùng mẫu, sẽ gặp cùng lỗi ở lần đổi đầu tiên) và tsufiles (đang dựng Phase BQ1).

## 4. Bài học rút ra

- Job CI tự commit vào repo xung đột với cổng "chỉ duyệt PR của tài khoản máy": thiết kế job định kỳ phải chọn từ đầu ai là tác giả commit.
- Chạy thử `workflow_dispatch` NGAY sau khi gộp workflow mới: lỗi thiết kế này chỉ lộ ra ở lần đổi dữ liệu đầu tiên.

## 5. Kết quả

Đã ghi `GIT_WORKFLOW.md` mục 4.8 + mẫu `templates/workflow-chi-kiem/chi-kiem-mo-issue.yml` (13.84.0). Đã gửi phiếu KN-0054 (tsufiles) + KN-0055 (tsutramon).
