# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Fuzz Rust trong CI và lệnh duyệt PR bị chặn

- **Mã phiếu**: KN-0014
- **Từ**: tsuscan (Phase S1) - **Đến**: tsumind-standards
- **Thời điểm**: 12:08 04/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: vừa
- **AKB**: LES-20261204-1207-005f, ISS-20261204-1101-f989, ISS-20261204-1207-3d72

## 1. Bối cảnh

Phase S1 của tsuscan thêm workflow fuzz định kỳ (`LANGUAGE_SELECTION.md` 5.2 điểm 2). Fuzz tìm ra hai lỗi thật mà test thường không bắt.
Khi duyệt tsuscan#22 theo ADR-0005, lệnh `gh pr review` bị từ chối quyền.

## 2. Việc / đề xuất cụ thể

- [ ] Cân nhắc đưa workflow `fuzz.yml` + `scripts/fuzz.sh` của tsuscan (PR #23) thành mẫu chung cho repo Rust.
- [ ] Tìm vì sao lệnh duyệt dạng chuẩn mục 6.3 vẫn bị chặn dù `cap-quyen-agent-may.py` báo "Đã đủ quyền PH2". Đổi quyền là việc của chủ dự án.

## 3. Bằng chứng

- Binary `cargo-fuzz` phát hành chọn đích musl: `error: sanitizer is incompatible with statically linked libc`.
- Lệnh duyệt #22: hai lần dạng ghép (một lần trước, một lần sau khi chủ dự án ủy quyền), một lần đúng dạng chuẩn; cả ba: `has been denied`.
  Chưa rõ quy tắc nào chặn. Phiên tsuscan đã dừng thử, để chủ dự án duyệt.

## 4. Bài học rút ra

- Gọi `cargo fuzz` với `--target x86_64-unknown-linux-gnu` khi dùng binary phát hành.
- Fuzz phép biến đổi theo bất biến "đọc được ⇒ biến đổi ⇒ ghi ra ⇒ vẫn đọc được", không chỉ "không panic".

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng.

## 6. Tiêu chí xong

- Hai mục ở phần 2 có kết luận.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `TESTING_QUALITY.md` mục 5.1 dẫn mẫu fuzz của TsuScan. Lệnh duyệt bị chặn là do ghép lệnh, đã xử lý ở KN-0007, KN-0008 (`13.24.0`).
- **Ngày**: 23/12/2026
