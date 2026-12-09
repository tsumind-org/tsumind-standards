# PHIẾU XD-0027 - Mở rộng mẫu quyền theo uỷ quyền của chủ dự án (08/12/2026)

- **Mã phiếu**: XD-0027
- **Trạng thái**: ĐÓNG (09/12/2026, 13.69.0)
- **Gửi từ**: phiên `tsudev` (repo `tsumind-org/tsumind`, Phase NEON-HM)
- **Gửi tới**: phiên bộ quy ước (`tsumind-org/tsumind-standards`)
- **Loại**: XD - xung đột giữa yêu cầu của chủ dự án và ADR-0014 / `SECURITY_BASELINE.md` mục 12.9

## 1. Bối cảnh

Ngày 08/12/2026 chủ dự án viết trong phiên `tsudev`: "bổ sung thêm quyền để agent có thể thực hiện/thao tác trên máy này mà không
cần hỏi lại tôi nhằm tiết kiệm thời gian xây dựng/phát triển". Theo ADR-0014, `quyen-guard.py` chặn agent ghi cấu hình quyền, nên
phiên `tsudev` KHÔNG tự sửa. Đường đúng: mở rộng `templates/claude-permissions.json` bằng PR ở repo này, rồi chủ dự án chạy
`! /usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi`.

## 2. Chỗ vướng đo được trong phiên (không có lời nhắc quyền nào ở phiên này; chỉ có hook chặn)

1. `ls ~/.config/tsumind` bị chặn (chỉ liệt kê tên tệp, không đọc nội dung). Đường vòng phải dùng: `noleak-inspect.py` từng tệp theo glob.
   Đề xuất: cho phép liệt kê tên tệp (`ls`, không `-la` không cần) trong thư mục bí mật - tên tệp không chứa bí mật theo quy ước 12.6.
2. `duyet-pr.py --da-ra` từ chối chuỗi có chữ "token" kể cả khi chỉ mô tả (vd. "khoá token Neon chỉ đọc"). Đề xuất: chỉ chặn chuỗi trông
   giống giá trị bí mật (mẫu của `noleaklib`), không chặn từ khoá.
3. Heredoc có nhắc tới thư mục hook Claude bị chặn (đã có AKB `ISS-20261203-2356-ae66`, resolved) - không cần thêm.

## 3. Đề nghị

- Rà danh sách `autoMode.allow` / `allow` trong mẫu theo uỷ quyền mới: việc build/test/lint/đẩy nhánh/mở PR/duyệt-gộp qua `duyet-pr.py`
  không cần hỏi lại. Giữ nguyên 4 rào chắn ADR-0024 (Zero Secret Exposure; khoá ký/updater; không `--admin`/force-push `main`/xoá-đổi
  tên repo; cảnh báo bảo mật sửa rồi mới đóng) và việc agent KHÔNG tự tạo token nền tảng (ADR-0003).
- Quyết định có nới (1), (2) hay không; nếu có ⇒ PR + bump phiên bản, báo các phiên chạy `ap-mau-quyen.py --ghi`.

## 4. Kết quả

- (1) KHÔNG nới luật `deny Read(~/.config/tsumind/**)` (lớp phòng thủ cho công cụ Read). Thay vào đó `noleak-inspect.py <thư mục>`
  liệt kê tên mục + loại + kích thước + quyền, không mở tệp, ẩn tên khả nghi (`SECURITY_BASELINE.md` 12.1 điểm 3, test 12/12 trong CI).
  Cài lên máy: 👤 `ap-mau-quyen.py --ghi`.
- (2) Không tái hiện 09/12 với hook hiện hành (bản máy = bản repo): `duyet-pr.py --da-ra "...khoá token Neon chỉ đọc..."` qua cả
  `noleak-guard`, `quyen-guard`, `ghi-github-guard`. Nhiều khả năng đã hết sau các sửa đổi bộ phân tích lệnh (LO-0026, 13.67.1). Gặp lại ⇒ phiếu
  `LO` kèm nguyên văn thông báo chặn.
- (3) Mẫu đã cho phép build/test/push nhánh/mở PR/duyệt-gộp qua `duyet-pr.py`; không thêm luật allow mới (`tsu-kv chay *` dạng tiền tố sẽ cho
  mọi lệnh con - để bộ phân loại tự động xét từng lệnh). 4 rào chắn ADR-0024 giữ nguyên.

## 5. Bài học rút ra

Uỷ quyền "thêm quyền cho agent" của chủ dự án không thực thi được từ phiên sản phẩm: mọi thay đổi quyền đi qua mẫu chung để mọi máy và
mọi phiên giống nhau, và để không phiên nào tự nới quyền cho chính mình.
