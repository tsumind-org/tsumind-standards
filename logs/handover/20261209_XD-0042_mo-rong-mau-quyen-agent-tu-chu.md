# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Mở rộng mẫu quyền máy cho agent tự chủ (chủ dự án yêu cầu 09/12/2026)

- **Mã phiếu**: XD-0042
- **Từ**: `tsumind-org/lotus-share` (phiên Phase CN2) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 22:40 09/12/2026
- **Trạng thái**: ĐÓNG (13.72.0) - còn 👤 áp vào máy
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Trong phiên lotus-share 09/12/2026, chủ dự án viết (nguyên văn): "bổ sung thêm quyền để agent có thể thực hiện/thao tác trên máy này mà
không cần hỏi lại tôi nhằm tiết kiệm thời gian xây dựng/phát triển sản phẩm/dự án/project", kèm uỷ quyền làm hết Phase (push, PR, duyệt,
gộp, tạo và xoay khoá). Mẫu quyền của máy (`~/.claude/settings.json`) do `ap-mau-quyen.py` của bộ quy ước quản lý tập trung; phiên repo con
sửa tay sẽ thành "lệch mẫu" (`[12.9]`) và bị ghi đè ⇒ phiên lotus-share KHÔNG tự sửa, chuyển yêu cầu về đây.

## 2. Việc / đề xuất cụ thể

- [x] Rà các lệnh agent hay bị hỏi lại trên máy (`/fewer-permission-prompts` hoặc nhật ký `quyen-guard.py`) và thêm vào mẫu quyền các lệnh
      build/test/git/gh không phá huỷ cho mọi repo `~/projects/*`.
- [x] GIỮ chặn: Zero Secret Exposure (hook `noleak-guard.py`), `--admin`/force-push `main`, xoá/đổi tên repo, tên repo bất khả xâm phạm, khoá
      ký phát hành chỉ với uỷ quyền đích danh - nới quyền KHÔNG được làm yếu các rào chắn này (`SECURITY_BASELINE` 12.4).
- [x] Phát hành mẫu mới; nhắc chủ dự án chạy một dòng `ap-mau-quyen.py --ghi`.

## 3. Bằng chứng

- Hook đầu phiên lotus-share 09/12/2026: `[12.9] May lech mau quyen/hook (1 thay doi ...)`.

## 4. Bài học rút ra

- Yêu cầu nới quyền gửi vào phiên repo con phải đi về mẫu quyền tập trung, không sửa tay `settings.json` (sẽ bị coi là lệch và ghi đè).

## 4b. Bài học thêm (phiên nhận)

- Đổi bộ phân tích của hook bảo mật: đừng viết lại để "hiểu đúng shell" - giữ luật cũ làm nền, chỉ mở một ngữ pháp nhỏ đã kiểm trọn, kèm rà
  độc lập nhiều vòng với bộ so sánh cũ/mới (KN trong CHANGELOG 13.72.0).
- Glob thật trên `/mnt` của WSL treo trong lời gọi hệ thống, `signal.alarm` không ngắt được: so mẫu bằng `glob.translate` thay vì duyệt ổ.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Mở rộng mẫu quyền tập trung (chọn) | Một nguồn sự thật, mọi máy/phiên đồng bộ, giữ rào chắn | Chờ phiên điều phối | lotus-share |
| Phiên repo con sửa `settings.json` tay | Nhanh | Lệch mẫu, bị ghi đè, có thể vô tình bỏ rào chắn | - |

## 6. Tiêu chí xong

- Mẫu quyền mới phát hành, chủ dự án đã `--ghi`, hook không còn báo `[12.9]`; rào chắn mục 2 giữ nguyên.

## 7. Kết quả (phiên nhận điền)

- **Căn cứ**: quét nhật ký phiên 5 ngày. Phần lớn lần chặn nhầm do `quyen-guard.py`; các lần bị danh sách quyền chặn đa số đúng rào chắn (token
  người duyệt, thư mục bí mật, `gh auth switch`) nên giữ.
- **Đã làm** (13.72.0, PR #368): hook bớt chặn nhầm nhờ ngữ pháp nhỏ kiểm được trọn (ngoài đó giữ nguyên luật cũ); `allow` thêm `gh run
  cancel` và lệnh `gh` chỉ đọc; chặn thêm: agent tự chạy `--ghi`/`--sua`, đường dẫn bảo vệ qua biến/ống/lệnh lồng, glob và ngoặc nhọn,
  hook lỗi hoặc quá 5 giây. `deny` và 4 rào chắn ADR-0024 không đổi.
- **Rà độc lập (opus)**: vòng 1 KHÔNG ĐẠT (bản viết lại bộ phân tích lọt nhiều lệnh ghi) ⇒ đổi thiết kế; vòng 2 KHÔNG ĐẠT (5 lỗi ngữ pháp);
  vòng 3, 4, 5 ĐẠT. 207 ca thử. Lỗ có từ trước còn để ngỏ: symlink tới `~/.claude` tạo trong lệnh khác, `grep --sa` (ugrep), hàm/biến ghép
  `f+=`. Hook chỉ là lưới an toàn (SECURITY_BASELINE 12.9 điểm 3a).
- **Còn 👤**: chủ dự án chạy `! /usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi`; trước đó máy vẫn dùng hook cũ.
