# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - noleak-guard chặn nhầm `so-han.py them` (tên biến bị coi là tệp bí mật)

- **Mã phiếu**: LO-0026
- **Từ**: wedding-sumy - **Đến**: tsumind-standards (hook `noleak-guard.py`)
- **Thời điểm**: 08/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên**: thấp (có đường vòng: chủ dự án tự chạy lệnh)

## 1. Bối cảnh

Sau khi nhận 4 token quản trị, agent ghi sổ hạn theo `SECURITY_BASELINE.md` 12.6 điểm 4:
`python3 ~/.claude/hooks/so-han.py them <tep> <bien> ...`. Hook PreToolUse chặn cả hai cách:
- `<tep>` = `$C/wedding-sumy-resend.env` ⇒ "python3 đọc nội dung tệp bí mật" (so-han chỉ GHI tên tệp, không đọc tệp);
- `<tep>` = `wedding-sumy-resend` (không đường dẫn) ⇒ chặn vì tham số `RESEND_ADMIN_API_KEY` bị coi là "tệp bí mật".

## 2. Đề xuất

- Miễn trừ `python3 ~/.claude/hooks/so-han.py them|kiem|ics` khỏi luật "python3 đọc tệp bí mật" (công cụ chỉ ghi siêu dữ liệu, chính
  bộ quy ước bắt dùng); hoặc chỉ coi tham số là tệp khi nó tồn tại trên đĩa.
- Thêm test hook cho ca này.

## 3. Bằng chứng

Hai thông báo chặn nguyên văn: "`python3` doc noi dung tep bi mat `$C/wedding-sumy-resend.env` ..." và "... tep bi mat `RESEND_ADMIN_API_KEY` ...".

## 4. Bài học rút ra

- Công cụ chỉ ghi siêu dữ liệu nhưng nhận tên biến làm tham số dễ khớp mẫu "tệp bí mật" của hook - cần danh sách miễn trừ theo công cụ.

## Kết quả

(phiên nhận điền)
