# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Agent trên mọi máy tự duyệt, gộp PR và deploy, không cần chủ dự án thao tác

- **Mã phiếu**: HD-0255
- **Từ**: phiên kênh LM trên máy chính - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 24/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao
- **AKB**: -

## 1. Quyết định của chủ dự án

Chốt trực tiếp trong phiên máy chính ngày 24/12/2026: bổ sung quyền và quy tắc để agent trên **mọi máy** tự duyệt PR, gộp PR và deploy mà không cần người dùng thao tác.
Mục đích: tiết kiệm thời gian và tránh người dùng bấm nhầm.

## 2. Đã có sẵn, không làm lại

- ADR-0020, ADR-0024: agent tự duyệt và gộp mọi PR của máy qua `duyet-pr.py --gop`, kể cả tệp nhạy cảm (làn C).
- ADR-0022: agent tự duyệt Environment deploy qua `duyet-moi-truong.py`; mẫu `templates/claude-permissions.json`.
- ADR-0031: agent tự quản lý token con khi có token gốc.

## 3. Còn thiếu, đề nghị bổ sung

| # | Chỗ thiếu | Đề nghị |
| --- | --- | --- |
| 1 | `autoMode.allow` chỉ nêu `tsumind-org`, `tsumind-dev`, `TsuGameLabs` | Thêm `TsuTmyLINK`. Owner ngoài TsuMIND khai ở tệp cục bộ của máy, không ghi vào repo công khai |
| 2 | Mẫu quyền chỉ áp cho máy nào chủ dự án đã chạy lệnh | Bảng trạng thái theo máy (DELL, LM, `TSUMIND-DEV`): bản mẫu, bản hook, tài khoản `gh`, công cụ duyệt. Phiên điều phối đọc bảng, không đoán |
| 3 | LM chưa có tài khoản người duyệt, ADR-0048 mục 2.3 đang cấm | Quyết định ở mục 1 bao gồm LM. ADR-0048 đã sửa: LM được dùng sau khi chủ dự án đăng nhập tài khoản và cài công cụ, điều kiện như máy chính |
| 4 | Dòng cho phép deploy bằng script cục bộ mâu thuẫn hướng deploy qua CI | Khi repo xong `HD-0253`: gộp `main` là CI tự deploy, agent duyệt Environment bằng công cụ. Thu hẹp dòng cục bộ theo từng repo |
| 5 | Environment `production` nhiều repo chưa có tài khoản agent trong người duyệt, hoặc bật `prevent_self_review` | Rà bằng `duyet-moi-truong.py --thu`, lập danh sách. Environment ký vẫn theo ADR-0022: chủ dự án chốt từng repo |
| 6 | Agent dừng vì không biết đường đúng (lệnh ghép, `gh pr merge` trần) | Khi bị chặn, hook in đúng lệnh thay thế. Thêm ca test cho từng lần chặn nhầm. Ca gặp 24/12: hook nhầm cờ `--ghi` của `projects-move.py` với công cụ áp quyền khi hai tên nằm chung một lệnh; ống dẫn có nhắc tên tệp cấu hình trong **nội dung tài liệu** cũng bị chặn |
| 7 | Phiên mở trên máy chưa cấu hình thư mục tạm mà không ai biết (KN-0073) | Hook SessionStart gọi `thu-muc-tam.py --kiem`, chỉ in khi thoát 1 |

## 4. Không nới

Bốn rào chắn của ADR-0024 giữ nguyên trên mọi máy: không lộ bí mật; không đụng khoá ký phát hành và khoá updater; không vượt ruleset (không `--admin`, không đẩy thẳng hay đẩy ép `main`, CI phải xanh);
cảnh báo bảo mật sửa rồi mới đóng. PR của tài khoản ngoài máy vẫn báo chủ dự án.

Agent `MUST NOT` tự sửa `settings.json`, hook hay bản sao công cụ của máy (`SECURITY_BASELINE.md` 12.9). Vì vậy mỗi máy cần chủ dự án làm **một lần**: áp mẫu quyền bằng một lệnh, và ở LM thêm đăng nhập
tài khoản người duyệt. Phiên điều phối gom mọi thay đổi vào **một bản mẫu** rồi mới nhờ, để chủ dự án không phải chạy nhiều lần.

## 5. Tiêu chí xong

1. Một PR thử ở mỗi máy đi trọn: mở PR, CI xanh, công cụ duyệt, gộp, CI deploy, không có thao tác của chủ dự án.
2. Bảng trạng thái máy đủ ba dòng, cùng một bản mẫu.
3. Test của công cụ và hook phủ các ca chặn nhầm ở mục 3 dòng 6.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
