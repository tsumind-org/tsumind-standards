# Nhật ký máy `asus` - tsumind-standards

Chỉ máy `asus` ghi. Mục mới ở đầu. Hàng đợi chung ở `logs/STATE.md`.

## 01/01/2027 - làm nốt việc để sau của lượt vá tsu-phoi (#686)

- Xong ba việc "để sau" ở mục dưới: lọc tệp dùng chung ở `thay-doi.py`, chuẩn hoá vùng `docs/.`, thêm ca test. Đã xoá worktree phiếu KN-T9G0Z đã gộp.
- Để sau, mức thấp: `tsu-phoi nhan` với `tệp/` hay `tệp/.` vẫn nhận được mà không giữ tệp nào (chỉ in LƯU Ý, không lách được cổng). Dọn build: 0 GB (không build).

## 01/01/2027 - vá tsu-phoi, bắt buộc tmux (ADR-0068)

- #682, #683 đã gộp, phát hành `13.198.0`. Bước tiếp: phiếu cho `dell`, `lm`, `vp` chạy `cai-may.sh --kiem`.
- Để sau, mức thấp: `DUNG_CHUNG` ở `thay-doi.py` chép tay một phần danh sách của `tsu-phoi.py`, nên thêm ca test giữ hai bên khớp nhau; chuẩn hoá vùng dạng `docs/.`; thêm ca test cho `--no-relative`, tệp chưa add, chạy từ thư mục con, và ca không nhắc worktree phụ.
