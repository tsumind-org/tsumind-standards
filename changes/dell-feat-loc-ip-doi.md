muc: minor

- Token bị chặn vì mạng đổi IP (`SECURITY_BASELINE.md` 12.6 điểm 7): agent nhận ra mã `9109`, nhắc chủ dự án thêm IP, không gợi ý bỏ lọc; áp cho mọi tài khoản, kể cả của khách.
- `theo-doi-ip.py` thêm `chep` (chủ dự án chép IP vào bộ nhớ tạm, không hiện ra) và `che` (che IP trong đầu ra của lệnh).
- `scripts/kv/README.md`: mục 1.6 thêm IP vào token, mục 1.7 bỏ quyền tài khoản máy mà không xoá nhầm tài khoản.
