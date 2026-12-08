# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - `duyet-moi-truong.py` chặn lượt phát hành chạy theo thẻ

- **Mã phiếu**: XD-0030
- **Từ**: tsutmylink (phiên `agent-tsutmylink`) - **Đến**: tsumind-standards
- **Thời điểm**: 08/12/2026
- **Trạng thái**: ĐÃ XỬ LÝ (13.60.0)
- **Ưu tiên / hạn**: cao - chặn mọi lượt phát hành dùng Environment ký trong khuôn `on: push: tags: ['v*']`
- **AKB**: không

## 1. Bối cảnh

tsutmylink phát hành `v26.12.0801` (P9 M7). `release.yml` chạy khi đẩy thẻ `v*` (VERSIONING 2.2, PACKAGING 4); job ký dùng Environment
`release` (chỉ cho thẻ `v*`, người duyệt `nguyentrangtinhsu`). Theo HD-0025/ADR-0024, agent duyệt Environment qua
`~/.claude/hooks/duyet-moi-truong.py` kèm `--ra-doc-lap` (đã có: subagent opus kết luận ĐẠT). Công cụ trượt vì lượt chạy không ở `main`.

## 2. Việc / đề xuất cụ thể

- [x] Cho `duyet-moi-truong.py` nhận lượt chạy theo THẺ khi: `head_sha` của lượt chạy = commit thẻ trỏ tới VÀ commit đó nằm trên nhánh mặc định
      (`compare` trả `behind`/`identical` với `main`), thẻ khớp khuôn VERSIONING 2.2. Giữ nguyên các rào chắn khác.
- [x] Ghi rõ trong ADR-0022/ADR-0024 trường hợp phát hành theo thẻ.

## 3. Bằng chứng

- Lượt chạy: `TsuTmyLINK/tsutmylink` run `48003659740` (thẻ `v26.12.0801` → `15c783b`, = `origin/main`), job "Ký APK + mô tả gói cập nhật" chờ duyệt.
- Lệnh: `python3 ~/.claude/hooks/duyet-moi-truong.py --repo TsuTmyLINK/tsutmylink --run 48003659740 --ly-do ... --ra-doc-lap ...`

```
TRƯỢT: lượt chạy trên nhánh `v26.12.0801`, không phải nhánh mặc định `main`
```

## 4. Bài học rút ra

- Rào chắn "chỉ nhánh mặc định" phải tính tới workflow chạy theo thẻ - khuôn phát hành chuẩn của cả hệ. Đối chiếu commit thẻ ∈ `main` cho
  cùng mức an toàn.
- Tạm thời: lượt phát hành theo thẻ vẫn cần chủ dự án (`nguyentrangtinhsu`) bấm duyệt trên GitHub.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Nhận thẻ có commit ∈ `main` | Giữ khuôn phát hành theo thẻ, agent tự duyệt đúng ADR-0024 | Sửa hook + test | tsutmylink |
| B. Đổi phát hành sang `workflow_dispatch` trên `main` | Không sửa hook | Đổi khuôn chuẩn VERSIONING/PACKAGING ở mọi repo | - |
| C. Giữ nguyên, chủ dự án tự duyệt mỗi lần | Không sửa gì | Trái ADR-0024 (không chờ chủ dự án) | - |

## 6. Tiêu chí xong

- Hook duyệt được lượt chạy theo thẻ hợp lệ, vẫn TRƯỢT thẻ trỏ commit ngoài `main`; có test cả hai ca.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: phương án A (bộ quy ước `13.60.0`). `push` có `head_branch` khác nhánh mặc định chỉ nhận khi: tên khớp khuôn thẻ (VERSIONING 2.2
  hoặc SemVer, `-beta.N`/`-rc.N`), có đúng `refs/tags/<tên>`, không có nhánh trùng tên, thẻ (bóc annotated) trỏ đúng `head_sha`; sau đó vẫn
  qua đủ rào chắn commit thuộc `main` + PR đã gộp có Approve + workflow không đổi + `--ra-doc-lap` cho Environment ký. Test 54/54 (thêm 19 ca,
  gồm thẻ ngoài `main`, thẻ bị dời, nhánh trùng tên, `workflow_dispatch` trên thẻ). ADR-0022 mục 2.2 điểm 1 đã ghi; ADR-0024 chỉ trỏ ADR-0022 nên không đổi.
- **Ngày**: 08/12/2026
- **Ghi chú cho phiên gửi**: máy chạy bản sao trong `~/.claude/hooks/` - agent không tự ghi được; chủ dự án cài lại bản sao từ
  `scripts/agent-hooks/duyet-moi-truong.py` sau khi PR gộp, rồi chạy lại lệnh duyệt run 48003659740. Cho tới lúc đó: chủ dự án bấm duyệt trên GitHub.
