# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Gói đồng bộ thiếu `check-install-update.sh` (và 2 script khác)

- **Mã phiếu**: LO-0033
- **Từ**: `tsumind-org/lotus-share` - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 10/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - trước 23/12/2026 (cổng 5e chuyển TRƯỢT)

## 1. Bối cảnh

`APP_INTEGRITY.md` 8.1 yêu cầu workflow phát hành chạy `.standards/scripts/check-install-update.sh`, `check-standards.sh` 5e chạy
`$STD_DIR/scripts/check-install-update.sh`. Nhưng `scripts/sync-scripts.list` (v13.74.0 và `main`) KHÔNG có tệp này ⇒
`./scripts/sync-standards.sh --ref v13.74.0` không chép ⇒ 5e luôn báo "thiếu ... chạy ./scripts/sync-standards.sh" (chạy lại cũng
không hết), và workflow theo mẫu YAML của 8.1 sẽ lỗi "No such file".

## 2. Việc / đề xuất cụ thể

- [ ] Thêm vào `scripts/sync-scripts.list`: `check-install-update.sh`, `check-kien-truc-phu.py` (check-standards.sh gọi qua
      `$STD_DIR`), `kiem-lan-a.py` (tài liệu nhắc `.standards/scripts/kiem-lan-a.py`).
- [ ] Test chéo trong `test-sync-standards`: mọi `$STD_DIR/scripts/<x>` trong `check-standards.sh` và mọi `.standards/scripts/<x>`
      trong `docs/` phải có trong `sync-scripts.list`.

## 3. Bằng chứng

- Tái hiện: repo lotus-share, `./scripts/sync-standards.sh --ref v13.74.0` rồi `ls .standards/scripts/check-install-update.sh` ⇒
  không có; `MANIFEST.sha256` lại có dòng `scripts/check-install-update.sh`.
- Cách tạm ở lotus-share: `scripts/cong-cai-dat.sh` tải đúng commit ghim ở `.standards-version` và chỉ chạy khi SHA-256 trùng
  `MANIFEST.sha256`; tự dùng bản trong `.standards/` khi đã có.

## 4. Bài học rút ra

- Script mới mà chỉ thêm vào MANIFEST không thêm vào danh sách đồng bộ ⇒ cổng `MUST` không chạy được ở repo con; cần test chéo tự động.

## 6. Tiêu chí xong

- Bản quy ước mới đồng bộ có `.standards/scripts/check-install-update.sh`; 5e không còn LƯU Ý "thiếu".

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
