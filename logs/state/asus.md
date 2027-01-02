# Nhật ký máy `asus` - tsumind-standards

Chỉ máy `asus` ghi. Mục mới ở đầu. Hàng đợi chung ở `logs/STATE.md`.

## 02/01/2027 - pháp lý trò chơi, công cụ máy, phiếu

- Phase TC0: đọc văn bản gốc NĐ 147/2024, NĐ 116/2026 và chính sách của Google, kết luận ở `docs/LEGAL_COMPLIANCE.md` mục 4.4, ADR-0072 mục 2.5, 2.6. Chờ chủ dự án chọn hướng.
  Chưa đọc được bản gốc Điều 99 NĐ 174/2026 (mức phạt).
- #695, #696, #703 đã gộp. Máy `asus`: tự mở lại phiên tmux sau khi đăng nhập Windows, giữ máy thức khi khoá và gập; cài `bws`, `tsu-kv`, `tsu-kho` bản mới, dấu nhắc theo repo.
- Đã trả lời phiếu #89, #98, #100. `cai-may.sh --kiem` còn lệch một tệp hook, chủ dự án tự chạy `--de`.
- Bước tiếp: XT1 từ 16/01/2027; ADR-0073 theo lượt của `dell`. Dọn build: 0 GB (không build).

## 01/01/2027 - làm nốt việc để sau của lượt vá tsu-phoi (#686)

- Xong ba việc "để sau" ở mục dưới: lọc tệp dùng chung ở `thay-doi.py`, chuẩn hoá vùng `docs/.`, thêm ca test. Đã xoá worktree phiếu KN-T9G0Z đã gộp.
- Để sau, mức thấp: `tsu-phoi nhan` với `tệp/` hay `tệp/.` vẫn nhận được mà không giữ tệp nào (chỉ in LƯU Ý, không lách được cổng). Dọn build: 0 GB (không build).

## 01/01/2027 - vá tsu-phoi, bắt buộc tmux (ADR-0068)

- #682, #683 đã gộp, phát hành `13.198.0`. Bước tiếp: phiếu cho `dell`, `lm`, `vp` chạy `cai-may.sh --kiem`.
- Để sau, mức thấp: `DUNG_CHUNG` ở `thay-doi.py` chép tay một phần danh sách của `tsu-phoi.py`, nên thêm ca test giữ hai bên khớp nhau; chuẩn hoá vùng dạng `docs/.`; thêm ca test cho `--no-relative`, tệp chưa add, chạy từ thư mục con, và ca không nhắc worktree phụ.
