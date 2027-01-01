# Nhật ký máy `dell` - tsumind-standards

Chỉ máy `dell` ghi. Mục mới ở đầu. Hàng đợi chung ở `logs/STATE.md`.

## 01/01/2027 - mẩu thay đổi và nhật ký từng máy (ADR-0067)

- Đã làm: `thay-doi.py`, `nang-phien-ban.py` tự gom mẩu, `ruleset-mau.py --them-check`, tài liệu, cổng kiểm.
- Bước tiếp: gộp PR, mở PR phát hành bằng `thay-doi.py gom --ghi`, gắn thẻ, gửi phiếu HD cho các repo.
- Chờ chủ dự án: chạy `ruleset-mau.py --them-check ... --ghi` cho `tsumind-standards` và `tsumind-game-kit`.
- Rà độc lập lần 1 (`0df0ffe`) có 3 lỗi chặn, 8 điểm nên sửa: đã sửa hết kèm test.
- Để sau: cổng máy chặn gắn thẻ khi `main` còn mẩu; merge queue (chỉ repo Public, thêm trigger `merge_group` cho mọi workflow cho ra check bắt buộc trước).
