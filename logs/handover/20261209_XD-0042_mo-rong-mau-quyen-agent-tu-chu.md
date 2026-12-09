# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Mở rộng mẫu quyền máy cho agent tự chủ (chủ dự án yêu cầu 09/12/2026)

- **Mã phiếu**: XD-0042
- **Từ**: `tsumind-org/lotus-share` (phiên Phase CN2) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 22:40 09/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Trong phiên lotus-share 09/12/2026, chủ dự án viết (nguyên văn): "bổ sung thêm quyền để agent có thể thực hiện/thao tác trên máy này mà
không cần hỏi lại tôi nhằm tiết kiệm thời gian xây dựng/phát triển sản phẩm/dự án/project", kèm uỷ quyền làm hết Phase (push, PR, duyệt,
gộp, tạo và xoay khoá). Mẫu quyền của máy (`~/.claude/settings.json`) do `ap-mau-quyen.py` của bộ quy ước quản lý tập trung; phiên repo con
sửa tay sẽ thành "lệch mẫu" (`[12.9]`) và bị ghi đè ⇒ phiên lotus-share KHÔNG tự sửa, chuyển yêu cầu về đây.

## 2. Việc / đề xuất cụ thể

- [ ] Rà các lệnh agent hay bị hỏi lại trên máy (`/fewer-permission-prompts` hoặc nhật ký `quyen-guard.py`) và thêm vào mẫu quyền các lệnh
      build/test/git/gh không phá huỷ cho mọi repo `~/projects/*`.
- [ ] GIỮ chặn: Zero Secret Exposure (hook `noleak-guard.py`), `--admin`/force-push `main`, xoá/đổi tên repo, tên repo bất khả xâm phạm, khoá
      ký phát hành chỉ với uỷ quyền đích danh - nới quyền KHÔNG được làm yếu các rào chắn này (`SECURITY_BASELINE` 12.4).
- [ ] Phát hành mẫu mới; nhắc chủ dự án chạy một dòng `ap-mau-quyen.py --ghi`.

## 3. Bằng chứng

- Hook đầu phiên lotus-share 09/12/2026: `[12.9] May lech mau quyen/hook (1 thay doi ...)`.

## 4. Bài học rút ra

- Yêu cầu nới quyền gửi vào phiên repo con phải đi về mẫu quyền tập trung, không sửa tay `settings.json` (sẽ bị coi là lệch và ghi đè).

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Mở rộng mẫu quyền tập trung (chọn) | Một nguồn sự thật, mọi máy/phiên đồng bộ, giữ rào chắn | Chờ phiên điều phối | lotus-share |
| Phiên repo con sửa `settings.json` tay | Nhanh | Lệch mẫu, bị ghi đè, có thể vô tình bỏ rào chắn | - |

## 6. Tiêu chí xong

- Mẫu quyền mới phát hành, chủ dự án đã `--ghi`, hook không còn báo `[12.9]`; rào chắn mục 2 giữ nguyên.
