# PHIẾU KN-0095 - huong-dan-keo-va-canh-sao-luu-khoa-ky

- **Mã phiếu**: KN-0095
- **Trạng thái**: HOÀN THÀNH (còn việc 👤 diễn tập)
- **Ngày**: 27/12/2026
- **Gửi từ**: phiên trên máy `lm`
- **Nhận**: phiên điều phối `tsumind-org/tsumind-standards`
- **Ưu tiên**: vừa

## 1. Bối cảnh

KN-0079 phần hai máy đã chạy: máy `dell` kéo bản sao lưu khoá ký đã mã hoá của `lm` qua khoá SSH chỉ đọc. Chủ dự án đồng ý thêm khoá trong phiên trên `lm` ngày 27/12/2026.
Máy kéo báo đạt qua SSH thật: kéo được và khớp mã băm; ghi, xin shell, ra ngoài thư mục, chuyển tiếp cổng đều bị từ chối. `LO-0077` đã xong.
Hướng dẫn đầy đủ ở `TsuGameLabs/tsumind-game-kit`, `docs/SAO_LUU_KHOA_KY.md` (repo riêng tư). Bộ quy ước chưa có phần dùng chung tương ứng.

## 2. Đề xuất

- [x] `docs/MACHINE_REBUILD.md`: thêm mục "Sao lưu khoá ký giữa hai máy", lấy khung từ tài liệu trên và bỏ chi tiết riêng của máy. Gồm: cấu hình khoá kéo
      (`restrict`, `from=`, `command="/usr/bin/rrsync -ro <thư mục>"`), cách thu hồi, diễn tập hằng tháng, khôi phục khi mất máy, bảng xử lý lỗi.
- [x] `SECURITY_BASELINE.md` 12.12: thêm khoá SSH cho máy khác kéo là quyền truy cập, `MUST` có chủ dự án đồng ý trong phiên trên máy cho kéo; phiếu không thay được, lượt tự động không làm.
- [x] `sao-luu-khoa-ky.sh --cai-dat`: cài thêm bộ canh. Hiện lượt trượt chỉ ghi trạng thái, không ai được báo nếu không tự chạy `--kiem`, nên chưa đạt 12.12 điểm 4.
      `lm` đã tự thêm `--kiem` vào bộ canh 30 phút có sẵn, báo tối đa một lần mỗi 24 giờ; máy khác chưa có.
- [x] `sao-luu-khoa-ky.sh`: thêm lệnh diễn tập cho chủ dự án (giải mã bằng khoá cất ngoài máy vào tmpfs, so với nguồn, chỉ in tên tệp khác, tự dọn). Hiện phải gõ tay năm lệnh.
- [x] Đưa công cụ kéo vào `scripts/sao-luu/`: đã đề nghị ở `KN-0091`.

## 3. Bài học

- Bước kiểm "thư mục có tệp lạ" phải tính tới tệp trạng thái của chính công cụ (`.khoa`, `.cuoi`), và liệt kê đúng tên thay vì dùng mẫu rộng.
- Đổi công cụ mà lịch systemd đang gọi bản cũ: cài và kiểm bản mới trước, rồi mới xoá bản cũ. Làm ngược thì sao lưu dừng mà không ai biết.
- Công cụ tạo khoá phải chạy thử sao lưu **trước** khi tạo, và thoát lỗi khi sao lưu trượt sau khi tạo.

## 4. Kết quả (phiên nhận điền)

- 27/12/2026, phiên điều phối trên `vp`: làm đủ năm đề xuất, bản 13.173.0.
- `MACHINE_REBUILD.md` mục 22; `SECURITY_BASELINE.md` 12.12 điểm 8, 9; `sao-luu-khoa-ky.sh --canh` và `--dien-tap`; công cụ kéo dùng chung `keo-khoa-ky.sh`.
- Máy đã cài trước bản này chạy lại `sao-luu-khoa-ky.sh --cai-dat` để có bộ canh 30 phút. `lm` đang có bộ canh riêng thì giữ một trong hai, kẻo báo hai lần.
- 👤 Còn lại: diễn tập lần đầu trên từng máy, bằng khoá cất ngoài máy.
