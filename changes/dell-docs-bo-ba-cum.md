muc: minor

- **Lời giới thiệu bỏ ba cụm từ "mã nguồn mở", "không quảng cáo", "miễn phí"** (chủ dự án 02/01/2027, phiếu kênh #68): `PRODUCT_POLICY.md` mục 3.7.4, 3.7.7. Chính sách không quảng cáo, không bán gì giữ nguyên.
- Cổng mới `scripts/check-ba-cum.py` (mục 5t): LƯU Ý tới hết 14/02/2027, TRƯỢT từ 15/02/2027. Miễn theo dòng `BACUM-MAY: <lý do>` hoặc tệp `.standards-ba-cum-bo-qua`. Repo ngoài hệ TsuMIND không xét.
- Mẫu điều khoản, thông tin chủ sở hữu, trang tải về và `APPLE_CICD.md` (R14, X20) viết lại theo quy tắc mới.
- **Mọi máy chạy agent dùng cùng giao diện terminal** (chủ dự án 02/01/2027, ADR-0068 mục 2 điểm 4): bảng màu, phông JetBrainsMono Nerd Font, dấu nhắc `starship`. Lệnh mới `scripts/terminal/giao-dien.py --kiem|--ghi`, `cai-may.sh` cài kèm `starship.toml`.
- `tsu-kho them-may ... --chi-ky` (phiếu kênh #79): chỉ tin chữ ký của máy kia, không cho nó mở mục máy này cất. Chủ dự án chưa chốt máy nào mở được mục của máy nào thì bắt buộc dùng (`SECURITY_BASELINE.md` mục 12.15 điểm 6). Bản `tsu-kho` cũ không hiểu lựa chọn này: cập nhật công cụ ở máy trước khi dùng.
- `AGENTS.md`: nhắc hạn token ở mọi phiên (khớp `AGENT_PROTOCOL.md` mục 7.5), thêm câu về ba cụm từ. `SECURITY_BASELINE.md` mục 12.8 nêu ngoại lệ ADR-0071.
