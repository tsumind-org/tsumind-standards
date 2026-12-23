# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bản đồng bộ thiếu don-ban-build.sh và trang-thai-sao-luu.sh

- **Mã phiếu**: LO-0064
- **Từ**: tsufiles - **Đến**: tsumind-standards
- **Thời điểm**: 23/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Đồng bộ tsufiles lên `v13.114.1` (tsufiles#391). Tài liệu bắt buộc repo con chạy hai script từ `.standards/scripts/`, nhưng bản đồng bộ không có chúng.

## 2. Việc / đề xuất cụ thể

- [ ] Thêm `don-ban-build.sh` và `trang-thai-sao-luu.sh` vào `scripts/sync-scripts.list`.
- [ ] Cổng của bộ quy ước: script mà tài liệu nói repo con có bản sao thì phải nằm trong `sync-scripts.list`.
- [ ] `tsu-phieu moi` in đường dẫn `~/projects/tsudev-standards/tsudev-standards/logs/handover` (lặp thư mục, tên cũ) thay vì `~/projects/tsumind-standards/logs/handover`.

## 3. Bằng chứng

- `docs/DISK_AND_WSL_SAFETY.md:221` và `docs/AGENT_PROTOCOL.md:771` ghi có bản sao ở `.standards/scripts/`.
- `grep -n "don-ban-build\|trang-thai-sao-luu" scripts/sync-scripts.list`: rỗng.
- Ở tsufiles: `.standards/scripts/don-ban-build.sh: No such file or directory`. Tạm chạy bản trong clone tsumind-standards.

## 4. Bài học rút ra

- Script được tài liệu bắt buộc phải có trong danh sách đồng bộ ngay ở PR thêm nó, nếu không repo con không làm theo được.
