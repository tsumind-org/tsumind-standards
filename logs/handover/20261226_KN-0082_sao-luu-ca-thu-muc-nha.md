# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Sao lưu cả thư mục nhà, không liệt kê từng thư mục

- **Mã phiếu**: KN-0082 (trước là KN-0079, trùng mã với phiếu của máy `lm` ở PR #585; hai phiếu bổ sung nhau)
- **Từ**: app-la-ban (laptop DELL) - **Đến**: tsumind-standards
- **Thời điểm**: 25/12/2026 22:50
- **Trạng thái**: ĐANG XỬ LÝ - quy tắc đã vào `v13.163.0` (`SECURITY_BASELINE.md` 12.12 điểm 5-8, `MACHINE_REBUILD.md` mục 6)
- **Ưu tiên / hạn**: cao
- **AKB**: ISS-20261225-0819-98e1

## 1. Bối cảnh

Bản sao lưu hằng ngày liệt kê từng thư mục, không có `~/.config/la-ban`. SSD hỏng 21/12 làm mất thư mục này
mà 3 ngày sau mới phát hiện. Lấy lại được chỉ vì còn bản xuất WSL 18/12 trên LM.

## 2. Đã làm trên DELL (chủ dự án duyệt 25/12)

- `~/tsumind-lien-may/chay-dinh-ky.sh` lấy cả thư mục nhà; `loai-tru.txt` chỉ bỏ thứ tải/dựng lại được. Snapshot `e6664be4` ĐẠT, khôi phục thử khớp từng tệp.
- Mẫu `**/build`, `**/dist` từng bỏ cả mã nguồn được git theo dõi (`tools/build`, `support/build`, `assets/brand/**/dist`): đã thêm ngoại lệ.
- Sổ tay `~/tsumind-lien-may/SO_TAY_VAN_HANH.md` mục 3 đã sửa; bản cũ ở `du-phong-20261225-pham-vi-ca-thu-muc-nha/`.

## 3. Đề nghị bộ quy ước

- [x] ADR-0040 mục 2 và `MACHINE_REBUILD.md` mục 6: khôi phục **mọi** thư mục con của `~/.config`, đối chiếu danh sách trước/sau.
- [x] Repo cất khoá ngoài repo thì để trong `~/.config/tsumind/` hoặc khai đường dẫn trong `AGENTS.md`.
- [ ] (đã thành quy tắc; script chỉ có ở máy `dell`, phiên máy đó sửa) `dien-tap-khoi-phuc.sh`: luôn có ít nhất một tệp trong `~/.config/<repo>`, không chỉ mẫu ngẫu nhiên.
- [ ] (đo 26/12/2026 ở `TSUMIND-DEV`: chưa có lượt sao lưu nào, chưa có `~/sao-luu`; chờ chủ dự án chọn nơi cất) Xác nhận phần ngoài git của `TSUMIND-DEV` và LM được sao lưu ở đâu. Phiên này không tìm thấy bằng chứng.
- [ ] Bản sao thứ hai ngoài LM (3-2-1): chủ dự án yêu cầu 25/12 có dự phòng hoàn chỉnh khi một máy hỏng; quyết định 07/12 đang hoãn. Cần chủ dự án chốt nơi cất.

## 4. Bài học rút ra

- Phạm vi sao lưu phải là "lấy hết, trừ danh sách", vì danh sách thiếu thì không có gì báo lỗi.
- Bản sao lưu ĐẠT không có nghĩa là đủ: phải thử lấy lại đúng tệp quan trọng nhất.
