# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Mở rộng mẫu quyền agent theo ủy quyền chủ dự án 07/12/2026

- **Mã phiếu**: XD-0022
- **Từ**: qulythuchi (phiên `qulythuchi-bc`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 07/12/2026
- **Trạng thái**: ĐÓNG (phần bộ quy ước) - chờ 👤 chạy dòng `--ghi`
- **Ưu tiên / hạn**: cao - chủ dự án muốn agent thao tác trên máy mà không phải hỏi lại
- **AKB**: không

## 1. Bối cảnh

Chủ dự án nhắn phiên qulythuchi (07/12/2026, nguyên ý): ủy quyền agent làm tiếp các bước tới khi xong task/Phase (gồm push, mở
PR, duyệt, gộp, tạo và xoay khoá để giữ an toàn cho mọi dự án), **đồng thời bổ sung quyền để agent thao tác trên máy này mà không
phải hỏi lại**. Sự cố, vấn đề hay xung đột ⇒ agent tự lập phiếu (ADR-0018 đã quy định).

Xung đột: ADR-0014 / `SECURITY_BASELINE.md` mục 12.9 / phiếu KN9R điểm 3 cấm agent **tự sửa quyền** (settings, hooks, `claude config`).
Mẫu quyền của máy do `~/.claude/hooks/ap-mau-quyen.py` sinh từ bộ quy ước, nên phiên repo không tự sửa `~/.claude/settings.json`.
Hiện tại: `defaultMode = auto`, 178 allow / 92 deny / 4 ask.

## 2. Việc / đề xuất cụ thể

- [ ] Phiên điều phối xác nhận ủy quyền với chủ dự án và chọn phạm vi nới: đề xuất bỏ các mục `ask` và lời hỏi lặp lại với lệnh
      git/gh/build/test/deploy thường ngày. **Giữ nguyên** các rào chắn: Zero Secret Exposure (`noleak-guard`, cấm đọc `~/.config/tsumind/`),
      khoá ký/updater, không `--admin`/force-push `main`/xoá-đổi tên repo, tên repo cũ bất khả xâm phạm.
- [ ] Cập nhật mẫu trong bộ quy ước rồi in đúng một dòng `ap-mau-quyen.py --ghi` để chủ dự án chạy (`! <lệnh>`).
- [ ] "Tạo và xoay khoá": token nền tảng hiện do chủ dự án tạo (ADR-0003); khoá ký phát hành không bao giờ tự xoay. Nếu chủ dự án muốn
      agent tự xoay nhóm A (ADR-0019) rộng hơn ⇒ ghi ADR/sửa đổi, không suy ra từ câu ủy quyền chung.

## 3. Bằng chứng

- Phiếu `qulythuchi/logs/handover/20261203-KN9R-qulythuchi_tu-duyet-gop-va-quyen-agent.md` mục 2 điểm 3.
- Lệnh bị chặn trong phiên này: liệt kê thư mục `~/.config/tsumind/` (đúng ý đồ - thư mục bí mật).

## 4. Kết quả (phiên nhận điền)

- **Đã làm**: hỏi lại chủ dự án (phiếu không mang uỷ quyền); chủ dự án chọn "Bỏ cả 4 ask". `13.52.0` (ADR-0026): 4 quy tắc D1 production `ask` ⇒ `allow`, `ap-mau-quyen.py` gỡ khỏi `ask` của máy (`BO_ASK`), test thêm ca. Mọi lệnh git/gh/build/test thường ngày đã ở `allow` hoặc auto mode từ trước - không thêm gì khác. Rào chắn ADR-0024 giữ nguyên.
- **Ngày**: 07/12/2026
- **Ghi chú cho phiên gửi**: "Tạo và xoay khoá" KHÔNG nới (token nền tảng vẫn chủ dự án tạo theo ADR-0003; khoá ký không bao giờ tự xoay) - cần thì hỏi chủ dự án riêng.

## 5. Bài học rút ra

- Câu ủy quyền chung của chủ dự án không thay được quy tắc "agent không tự sửa quyền": đường đúng là phiếu tới phiên giữ mẫu quyền, chủ
  dự án chạy một dòng `--ghi`.
