# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Environment ký cần tài khoản agent làm người duyệt thì `duyet-moi-truong.py` mới dùng được

- **Mã phiếu**: KN-0038
- **Từ**: tsutmylink (phiên `agent-tsutmylink`) - **Đến**: tsumind-standards
- **Thời điểm**: 08/12/2026
- **Trạng thái**: ĐÓNG 08/12/2026 (bộ quy ước `13.63.0`)
- **Ưu tiên / hạn**: vừa
- **AKB**: ISS-20261208-1702-6415 (tsutmylink)

## 1. Bối cảnh

Sau XD-0030 (13.60.0), `duyet-moi-truong.py` nhận lượt chạy theo thẻ của tsutmylink nhưng vẫn TRƯỢT:
`tài khoản agent không có quyền duyệt Environment release`. Environment do `scripts/tao-khoa-updater.sh` của repo tạo (khuôn trước ADR-0022):
người duyệt duy nhất `nguyentrangtinhsu`, `prevent_self_review: true`. Công cụ duyệt bằng `tsumind-tsudev` - cũng là tài khoản đẩy thẻ ⇒
vướng cả hai lớp. ADR-0022 mục 2.2 để việc sửa người duyệt Environment ngoài ủy quyền agent ⇒ chủ dự án chốt trực tiếp, agent sửa
(ADR-0013 tsutmylink): thêm `tsumind-tsudev`, tắt `prevent_self_review`, giữ chính sách `tag:v*`.

## 2. Việc / đề xuất cụ thể

- [ ] ADR-0022 mục 2.2 (hoặc README `agent-hooks`) ghi rõ điều kiện cấu hình: Environment phải có tài khoản agent trong Required reviewers và
      `prevent_self_review: false` (agent thường là người đẩy thẻ/gộp PR) - nếu không công cụ luôn trượt ở `current_user_can_approve`.
- [ ] Công cụ in gợi ý cụ thể khi trượt ở điểm này (người duyệt hiện có + `prevent_self_review`), để phiên khác không phải dò.
- [ ] Rà các script tạo Environment ở repo sản phẩm (khuôn `tao-khoa-*.sh` đặt `NGUOI_DUYET` một người + `prevent_self_review`) - cập nhật
      khuôn hoặc ghi chú rằng chủ dự án phải chốt riêng từng repo.

## 3. Bằng chứng

- `gh api repos/TsuTmyLINK/tsutmylink/environments/release` trước khi sửa: `required_reviewers` = `[nguyentrangtinhsu]`, `prevent_self_review: true`.
- Sau khi sửa: `duyet-moi-truong.py --run 48003659740` ⇒ `ĐÃ DUYỆT: TsuTmyLINK/tsutmylink run 48003659740 - Environment release`.

## 4. Bài học rút ra

- "Toàn quyền tự động" cần thêm lớp thứ tư ngoài ba lớp XD-0003: cấu hình GitHub của từng repo (người duyệt Environment). Kiểm trước bằng
  `duyet-moi-truong.py --thu` ngay khi tạo Environment, không đợi tới lượt phát hành.
- Sửa người duyệt Environment ký là quyết định của chủ dự án, ghi ADR repo kèm đường lùi.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng (phiếu KN).

## 6. Tiêu chí xong

- Tài liệu bộ quy ước nói rõ điều kiện cấu hình Environment cho `duyet-moi-truong.py`; công cụ in gợi ý khi trượt `current_user_can_approve`.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: ADR-0022 mục 2.2 thêm đoạn "Điều kiện cấu hình Environment" (agent trong Required reviewers + `prevent_self_review: false`; đổi người duyệt Environment ký là quyết định chủ dự án từng repo, ghi ADR repo; kiểm `--thu` ngay khi tạo Environment). `duyet-moi-truong.py` trượt `current_user_can_approve` ⇒ chỉ đọc `GET environments/<tên>`, in người duyệt + `prevent_self_review` + điểm vướng. Test 57/57. Việc 3 (khuôn `tao-khoa-*.sh` ở repo sản phẩm): bộ quy ước không có khuôn chung - ADR-0022 ghi rõ khuôn cũ = đường lùi "tắt ủy quyền", chủ dự án chốt riêng từng repo.
- **Ngày**: 08/12/2026
- **Ghi chú cho phiên gửi**: nâng `.standards` lên 13.63.0; chủ dự án chạy `ap-mau-quyen.py --ghi` để cài bản sao công cụ mới.
