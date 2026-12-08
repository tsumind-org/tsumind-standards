# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - `duyet-pr.py` không đọc được PR quá 300 tệp (lần đầu đồng bộ `.standards/`)

- **Mã phiếu**: KN-0036
- **Từ**: wedding-sumy (phiên Phase T1) - **Đến**: tsumind-standards
- **Thời điểm**: 08/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: thấp
- **AKB**: không

## 1. Bối cảnh

Repo nhập hệ lần đầu: một PR gồm cả `.standards/` (225 tệp sao chép) và phần hồ sơ repo (thay gạch dài ở 127 tệp…). Tổng 366 tệp.
`duyet-pr.py --thu` dừng với `LỖI: không đọc được diff PR`. Nguyên nhân: API diff của GitHub từ chối PR quá 300 tệp.

## 2. Việc / đề xuất cụ thể

- [x] `duyet-pr.py`: khi gặp HTTP 406 `too_large`, in lý do rõ ràng ("PR > 300 tệp - tách PR, ưu tiên tách `.standards/`") thay vì lỗi chung.
- [x] `SYNC.md` / quy trình nhập hệ: lần đồng bộ đầu `MUST` là PR riêng chỉ có `.standards/` + `.standards-version`, rồi mới tới PR hồ sơ repo.

## 3. Bằng chứng

```
$ python3 ~/.claude/hooks/duyet-pr.py --repo tsumind-tsudev/sumy-wedding --pr 18 --thu
LỖI: không đọc được diff PR
$ gh pr diff 18
could not find pull request diff: HTTP 406: Sorry, the diff exceeded the maximum number of files (300).
```

Cách đã xử lý: tách PR #20 (chỉ `.standards/`, 226 tệp, đối chiếu `MANIFEST.sha256`: 224 khớp, 0 lệch). Sau khi gộp PR #20, rebase PR #18 lên `main` để
còn khoảng 141 tệp.

## 4. Bài học rút ra

- Tách phần sao chép nguyên văn (vendor) khỏi phần thay đổi thật: người rà đọc được diff, rà độc lập đối chiếu theo băm nhanh hơn.
- PR thay hàng loạt (gạch dài, định dạng) nên tách riêng khỏi PR có thay đổi nghĩa.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Tách PR vendor trước (đã làm) | Không sửa công cụ, rà được | Thêm một PR | wedding-sumy |
| B. `duyet-pr.py` đọc danh sách tệp qua API files (phân trang) | Không cần tách | Mất diff nội dung, rà kém hơn | - |

## 6. Tiêu chí xong

- Thông báo lỗi rõ ràng trong `duyet-pr.py` + một dòng hướng dẫn trong quy trình nhập hệ.

## Kết quả

08/12/2026 - tsumind-standards `13.61.0`: làm cả hai đề xuất (phương án A giữ nguyên, không làm B vì mất diff nội dung).

- `duyet-pr.py`: diff lỗi + `changed_files` > 300 ⇒ `LỖI: không đọc được diff PR: PR có N tệp > 300 (API diff GitHub từ chối, HTTP 406). Tách PR: ...`
  (vẫn mã 2, không Approve). Phán theo `changed_files` của PR thay vì đọc stderr của `gh` - không phụ thuộc câu chữ lỗi. Test 94/94.
- `SYNC.md` v3.3.0 mục 3.2: lần đồng bộ đầu `MUST` là PR riêng `.standards/` + `.standards-version`; PR thay hàng loạt tách riêng.
