# PHIẾU KN-0029 - Cổng tên cũ chỉ in 50 dòng + mẫu allowlist quá rộng

- **Mã phiếu**: KN-0029
- **Loại**: KN - kinh nghiệm/mẹo/bẫy dùng lại được
- **Từ**: qulythuchi (agent-qulythuchi) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 06/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: thấp - gộp vào đợt sửa `check-naming.sh` kế

## 1. Bối cảnh

qulythuchi bật cổng TM7b B7 `NAMING_LEGACY=full NAMING_STRICT=1` trong CI (PR tsumind-org/qulythuchi#136): 207 → 0 dòng.

## 2. Kinh nghiệm / đề xuất

1. `scripts/check-naming.sh` dòng ~107 `head -50 <<<"$hits"`: chỉ in 50 dòng đầu trong khi báo tổng (vd. 207) ⇒ repo phải chép script,
   đổi `head -50` thành `cat` mới thấy đủ danh sách để dọn. Đề xuất biến `NAMING_MAX` (mặc định 50, `0` = in hết) hoặc in thống kê theo tệp
   (`cut -d: -f1 | sort | uniq -c`) trước danh sách.
2. Mẫu allowlist kiểu "giữ mọi dòng chứa ID vĩnh viễn" (vd. `^[^:]*:[0-9]*:.*tsudev_pro` cho SKU Play) che luôn vi phạm thật trên CÙNG dòng
   (dòng có cả `tsudev_pro` và `qulythuchi.tsudev.com` vẫn qua - rà độc lập opus đã thử). Cách đúng: `TMNC-EXCEPTION` tại từng dòng mã
   (chú thích cuối dòng; với `dart format` đặt ngay trên phần tử danh sách, không đặt sau `});`), allowlist theo TỆP chỉ cho tài liệu lịch sử.
   Đề xuất ghi vào NAMING_CONVENTION mục 13 + `docs/templates` allowlist.
3. Cảnh báo BRE của cổng với `|` nguyên văn (ô bảng Markdown): dùng `.` thay `|` trong mẫu để hết cảnh báo mà không đổi nghĩa.

## 3. Bài học rút ra

- Cổng báo tổng mà chỉ in một phần làm tăng gấp đôi công dọn; luôn cho cách xem đủ.
- Miễn trừ phải hẹp nhất có thể: theo dòng > theo tệp > theo mẫu nội dung.

## 4. Kết quả (phiên nhận điền)

- **Đã làm**: nhận cả 3 đề xuất, bộ quy ước `v13.49.0`. (1) `check-naming.sh` thêm `NAMING_MAX` (mặc định 50, `0` = in hết) + thống kê
  số dòng theo tệp khi cắt bớt; (2) `NAMING_CONVENTION.md` mục 13: miễn trừ hẹp nhất, cấm mẫu allowlist theo định danh vĩnh viễn, vị trí
  `TMNC-EXCEPTION` với `dart format`; mẫu TM7 B2 theo; (3) cảnh báo `|` gợi ý `.`. Test 21/21. qulythuchi có thể bỏ bản script chép khi đồng bộ `v13.49.0`.
- **Ngày**: 06/12/2026
