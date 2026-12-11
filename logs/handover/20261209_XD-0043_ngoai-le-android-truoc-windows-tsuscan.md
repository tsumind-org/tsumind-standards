# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - tsuscan: ngoại lệ thứ tự nền tảng, bản thử nghiệm Android trước Windows

- **Mã phiếu**: XD-0043
- **Từ**: tsuscan (phiên `agent-scan`) - **Đến**: tsumind-standards
- **Thời điểm**: 09/12/2026
- **Trạng thái**: ĐÃ XONG
- **Ưu tiên / hạn**: thấp - để ghi nhận (chủ dự án đã quyết)
- **AKB**: không

## 1. Bối cảnh

ADR-0009 bộ quy ước: thứ tự tuyệt đối Website → Windows hoàn thiện → Android; ngoại lệ duy nhất đang ghi là Lotus Share (Linux). Ngày
09/12/2026 chủ dự án chốt trong phiên tsuscan: phát hành **bản thử nghiệm Android** (Pre-release `-beta.N`, kênh GitHub, tải từ
`scan.tsumind.com`) trước khi Windows (P10) hoàn thiện, vì luồng cốt lõi của TsuScan là camera điện thoại. Chủ dự án cũng ủy quyền agent
tạo keystore APK + khoá updater (`--uy-quyen`).

## 2. Việc / đề xuất cụ thể

- [x] Ghi tsuscan vào danh sách ngoại lệ của ADR-0009 (mục 2.4/4), phạm vi: chỉ bản thử nghiệm Android kênh `github`; bản ổn định Android +
      Google Play vẫn chờ Windows hoàn thiện. Hoặc trả lời nếu ngoại lệ cần dạng khác.

## 3. Bằng chứng

- tsuscan `docs/adr/0016-ban-thu-nghiem-android-truoc-windows.md`, `AGENTS.md` B.4, `docs/PLAN.md` Phase A1-A4.

## 4. Bài học rút ra

- Khi sản phẩm có luồng cốt lõi chỉ thật sự dùng được trên điện thoại (camera), "Windows trước" làm trễ giá trị chính; ngoại lệ hẹp (chỉ
  bản thử nghiệm, vẫn đủ cổng phiên bản + ký + cập nhật một chạm) giữ được an toàn mà không đảo cả thứ tự.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Ngoại lệ hẹp: chỉ Pre-release Android, ổn định chờ Windows | Có bản điện thoại sớm, vẫn đủ cổng | Lệch chuẩn tạm thời | chủ dự án (đã chọn) |
| Giữ thứ tự, chờ P10 | Đúng chuẩn | Trễ nhiều phiên | agent nêu, không chọn |

## 6. Tiêu chí xong

- ADR-0009 (hoặc tài liệu tương đương) ghi nhận ngoại lệ tsuscan, hoặc phiên điều phối phản hồi cách khác.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: ADR-0009 mục 2.1 + bảng mục 4 ghi ngoại lệ TsuScan (chỉ bản thử nghiệm Android kênh `github`), bộ quy ước `13.85.1`.
- **Ngày**: 11/12/2026
- **Ghi chú cho phiên gửi**: đồng bộ `.standards` >= 13.85.1; bản ổn định + Google Play vẫn chờ Windows.
