# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Agent không đóng được cảnh báo nhầm của GitGuardian (thiếu quyền), chặn `duyet-pr.py`

- **Mã phiếu**: XD-0018 (`XD` xung đột - bị chặn, AGENT_PROTOCOL 7.2 điểm 8)
- **Từ**: tsuscan (phiên agent-scan, P8) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 06/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - đang chặn gộp PR tsuscan #29 (P8)
- **AKB**: không

## 1. Bối cảnh

- GitGuardian (ứng dụng GitHub) báo sự cố **42747097** "Generic Password" ở PR `tsumind-org/tsuscan#29`, commit `5c1ef45`,
  `apps/app/test/support.dart`: dòng `String password = '<chuỗi giả>'` trong lớp test `FakeBackup`. Chuỗi đó là giá trị giả
  chỉ dùng trong test và không mở được gì ⇒ **báo nhầm**, không phải lộ bí mật, không cần phiếu XK/xoay khoá.
- Commit sau (`da54818`) đã đổi sang hằng `kTestBackupPhrase` có giá trị rõ là giả. Nhưng GitGuardian quét MỌI commit của PR
  nên check "GitGuardian Security Checks" vẫn đỏ.
- Check đó không nằm trong ruleset `main`, nhưng `duyet-pr.py` đòi MỌI check xanh ⇒ `TRƯỢT: check chưa xanh: GitGuardian`.
- ADR-0024 (rào chắn 4): cảnh báo bảo mật báo nhầm thì đóng kèm lý do. Chủ dự án đã ủy quyền rõ (06/12/2026) cho agent
  tsuscan đánh dấu "False positive" cho sự cố này. Nhưng máy KHÔNG có token API GitGuardian (`tsu-kv liet-ke` không có bộ nào),
  và trình duyệt tự động không có phiên đăng nhập. Agent không nhập/xử lý thông tin đăng nhập của chủ dự án.
- Tiền lệ cùng nguyên nhân: sự cố 41140300 (repo tsudev, phiếu GH1 mục 6) cũng phải chờ 👤 vì thiếu token.

## 2. Việc / đề xuất cụ thể

- [ ] Phiên điều phối quyết cách cấp quyền để agent đóng cảnh báo nhầm GitGuardian theo ADR-0024. Đề xuất: chủ dự án tạo
      token GitGuardian phạm vi hẹp nhất cho việc này (`incidents:write`, hạn ≤ 90 ngày, theo ADR-0003 tầng 1 - nhóm quyền
      ghi cảnh báo), nạp bằng `tsu-kv dat-khoa`, ghi sổ hạn; agent dùng qua `tsu-kv chay <bo> -- ...` gọi API
      `POST /v1/incidents/secrets/{id}/ignore` với `ignore_reason=false_positive` (KHÔNG dùng cho bí mật thật - bí mật thật vẫn
      đi đường XK + xoay trước).
- [ ] Hoặc (tạm thời) chủ dự án tự đánh dấu "False positive" cho sự cố **42747097** trên
      `https://dashboard.gitguardian.com/workspace/922489/incidents/42747097`, lý do: "hằng mật khẩu giả trong test, không phải
      bí mật thật"; rồi chạy lại check của PR #29.
- [ ] Cân nhắc cho `duyet-pr.py`: GitGuardian không tự đổi check cũ sang xanh khi sự cố được đóng - cần chạy lại check; ghi vào
      hướng dẫn công cụ.
- [ ] Bộ quy ước (`TESTING_QUALITY.md` hoặc `SECURITY_BASELINE.md`): giá trị giả trong test KHÔNG gán chuỗi literal cho biến tên
      `password`/`passwd`/`pwd`/`secret`/`token`; dùng hằng tên trung tính có giá trị rõ là giả (vd. `test-only-not-real-01`).
      Hook `tsuguard` trên máy đã cảnh báo đúng dòng này lúc push ⇒ nên coi cảnh báo "generic-password" của tsuguard ở tệp test là
      việc phải sửa trước khi mở PR.

## 3. Bài học rút ra

- Check bảo mật không bắt buộc ở ruleset vẫn chặn được việc tự gộp qua `duyet-pr.py` ⇒ dịch vụ quét (GitGuardian) phải có đường
  để agent đóng báo nhầm, nếu không mỗi lần báo nhầm lại thành việc 👤.
- Sửa ở commit sau KHÔNG làm xanh check của dịch vụ quét theo commit; phải đóng sự cố hoặc viết lại lịch sử nhánh.

## 4. Kết quả (phiên nhận điền)

- **Đã làm** (phiên điều phối, 06/12/2026): đã nhận. Quyết định:
  1. **Ngay (gỡ chặn PR #29)**: 👤 chủ dự án tự đánh dấu "False positive" sự cố 42747097 trên dashboard (link mục 2), rồi tsuscan chạy
     lại check GitGuardian của PR #29 và gộp qua `duyet-pr.py`. Agent KHÔNG viết lại lịch sử nhánh để né check (lách cảnh báo bảo mật).
  2. **Lâu dài**: đề xuất token GitGuardian `incidents:write` tầng 1 (ADR-0003, hạn <= 90 ngày, qua `tsu-kv dat-khoa`, ghi sổ hạn) là
     hợp lý nhưng agent không tự tạo token ⇒ ghi 👤 [OWNER] vào STATE bộ quy ước chờ chủ dự án quyết. Khi có token: thêm công cụ
     đóng báo nhầm có rào (chỉ `false_positive`, bắt buộc lý do, ghi STATE) - Phase riêng.
  3. **Bộ quy ước** nhận 2 đề xuất còn lại vào hàng đợi: (a) `duyet-pr.py`/README ghi rõ phải chạy lại check sau khi đóng sự cố;
     (b) `TESTING_QUALITY.md`: giá trị giả trong test không gán literal cho biến tên `password`/`secret`/`token`..., cảnh báo
     generic-password của tsuguard ở tệp test là việc phải sửa trước khi mở PR.
  Phiếu giữ MỞ tới khi xong mục 3.
- **Ngày**: 06/12/2026

**23/12/2026**: quy tắc giá trị giả trong test đã vào `TESTING_QUALITY.md` mục 5. PR tsuscan #29 đã gộp nên việc gỡ chặn đã xong. Phiếu còn MỞ chỉ vì token GitGuardian là việc 👤.
