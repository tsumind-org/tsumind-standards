# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bí mật nâng bản kê nay RIÊNG từng sản phẩm (cập nhật KN-0050)

- **Mã phiếu**: HD-0210
- **Từ**: `tsumind-org/tsumind` - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 13/12/2026
- **Trạng thái**: HOÀN THÀNH (bộ quy ước 13.91.0)
- **Ưu tiên / hạn**: vừa - trước 15/01/2027
- **AKB**: không

## 1. Bối cảnh

VR1 (HD-0065, PR tsumind-org/tsumind#627) đã triển khai: `TSU_VERSIONS_TOKEN` ở mỗi repo KHÔNG còn là `VERSIONS_RAISE_TOKEN` chung.

## 2. Việc / đề xuất cụ thể

- [x] Sửa KN-0050 và mẫu `templates/versions-raise/`, `nang-ban-ke.py`: nguồn `TSU_VERSIONS_TOKEN` là bí mật RIÊNG của sản phẩm, do phiên
      `tsumind` cấp bằng `scripts/bi-mat-nang-ban-ke.sh --dat <sp> <repo> <kênh,...>`. Repo sản phẩm KHÔNG tự nạp bí mật chung.
- [x] Repo mới cần kênh tự nâng ⇒ gửi phiếu cho `tsumind` (mã sản phẩm, repo có Environment `versions`, danh sách kênh).

## 3. Bằng chứng

Đo production 13/12: 4 bí mật đúng sản phẩm được xác thực; bí mật tsudisk dùng cho tsufiles 401; kênh ngoài danh sách 403.
Đã cấp: tsudisk, tsufiles, tsucwico (`github,scoop,winget`), tsuscan (`github,play`).

## 4. Bài học rút ra

- Bộ đọc cấu hình quyền phải fail closed theo TỪNG chủ thể: mục sai mà bị bỏ qua thì chủ thể rơi về đường dự phòng rộng hơn.

## 6. Tiêu chí xong

- KN-0050 + mẫu ghi đúng nguồn bí mật; không repo nào được hướng dẫn dùng bí mật chung.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (bộ quy ước `13.91.0`, 14/12/2026): `APP_INTEGRITY.md` v2.10.0 mục 2.1.3 điểm 1 (bí mật RIÊNG sản phẩm, máy chủ giữ băm + kênh,
  cấm `VERSIONS_RAISE_TOKEN` chung) và điểm 5 (quy trình: `dat-versions-env.sh --chi-moi-truong` → phiếu cho tsumind → `bi-mat-nang-ban-ke.sh
  --dat` → `--kiem`). `dat-versions-env.sh`: thêm `--chi-moi-truong`, TỪ CHỐI `VERSIONS_RAISE_TOKEN`, nhận `VERSIONS_RAISE_SECRET` của tệp riêng;
  test thêm 3 ca (11 ca đạt). Mẫu `templates/versions-raise/` (README bước 3, thông báo lỗi 401/403 trong `nang-latest.job.yml`). KN-0050
  thêm dòng cập nhật trỏ về mục 2.1.3. `nang-ban-ke.py` không đổi (vẫn đọc `TSU_VERSIONS_TOKEN` của Environment).
- **Ghi chú**: tsuscan được đặt bí mật chung lúc 13/12 (XD-0056) trước khi VR1 cấp riêng; theo phiếu này tsuscan đã được cấp riêng (`github,play`).
- **Ngày**: 14/12/2026
