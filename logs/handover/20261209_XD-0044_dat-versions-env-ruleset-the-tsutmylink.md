# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Đặt Environment `versions` + ruleset thẻ `v*` cho tsutmylink

- **Mã phiếu**: XD-0044
- **Từ**: `TsuTmyLINK/tsutmylink` (phiên `agent-tsutmylink`) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 23:10 09/12/2026
- **Trạng thái**: ĐÃ XỬ LÝ 24/12/2026 (ruleset thẻ và `--kiem` ĐẠT; điểm cuối đã có ở `APP_INTEGRITY.md` 2.1.3)
- **Ưu tiên / hạn**: cao - trước bản phát hành kế tiếp của tsutmylink
- **AKB**: không
- **Phiếu liên quan**: HD-0088, KN-0050, KN-0046

## 1. Bối cảnh

HD-0088 phần mã đã xong ở nhánh `hd-0088/ci-nang-ban-ke`. Còn hai điều kiện trên GitHub thuộc phần phiên điều phối (APP_INTEGRITY.md 2.1.3 điểm 1 và 5).

## 2. Việc / đề xuất cụ thể

- [x] Tạo ruleset thẻ đang bật chặn tạo/sửa/xoá `v*` trừ tài khoản máy cho `TsuTmyLINK/tsutmylink`.
- [x] Chạy `scripts/dat-versions-env.sh TsuTmyLINK/tsutmylink` để đặt `TSU_VERSIONS_TOKEN`.
- [x] Sau khi PR HD-0088 đã gộp VÀ secret mới đã đặt: xoá secret tên cũ `VERSIONS_RAISE_TOKEN` trong Environment `versions` (xoá trước khi
      gộp thì workflow trên `main` mất token).
- [x] Chạy `--kiem` ĐẠT rồi báo lại; tsutmylink gỡ phần `|| secrets.VERSIONS_RAISE_TOKEN` khỏi `kenh-phat-hanh.yml`.
- [x] Xem xét ghi vào mục 2.1.3 điểm 3: repo để Release nháp cho người công bố thì không cần job `nang-latest` (xem mục 5).

## 3. Bằng chứng

- Đọc qua `gh api` 09/12: ruleset chỉ có `main-bao-ve` (branch, active); Environment `versions` có đúng `main` + thẻ `v*`, secret duy nhất
  `VERSIONS_RAISE_TOKEN`.
- `nang-ban-ke.py --channel tu-dong --version tu-release --dry-run` chạy được; cả bốn kênh bỏ qua đúng lý do. `check-standards.sh` đạt, có dòng `version_raise`.

## 4. Bài học rút ra

- Repo đã tự làm trước khi có chuẩn thì tên secret lệch: workflow đọc tên mới, dự phòng tên cũ để không gián đoạn khi chuyển.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Không có job `nang-latest`, dựa vào `release: published` + lịch 6 giờ (đang chọn) | Chạy đúng lúc Release công khai | Khác mẫu | tsutmylink |
| Dán job `nang-latest` sau job `publish` | Giống mẫu | `publish` chỉ tạo NHÁP nên job không bao giờ nâng được | mẫu chung |

## 6. Tiêu chí xong

- `scripts/dat-versions-env.sh --kiem TsuTmyLINK/tsutmylink` ĐẠT.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: 10/12/2026 - `dat-versions-env.sh` đặt `TSU_VERSIONS_TOKEN` (nguồn `~/.config/tsumind/versions-raise.env`, qua stdin, không in);
  PR #63 đã gộp và `main` đọc tên mới trước ⇒ đã xoá `VERSIONS_RAISE_TOKEN`; Environment `versions` nay chỉ còn `TSU_VERSIONS_TOKEN`.
- **Còn 👤 (ghi ruleset là nhóm DỪNG, ADR-0014 2.3 điểm 4 - hook chặn agent)**: chủ dự án chạy một dòng
  `! GH_TOKEN=$(gh auth token --user tsumind-tsudev) gh api -X POST repos/TsuTmyLINK/tsutmylink/rulesets --input ~/.local/share/tsumind/ruleset-sao-luu/tsutmylink-the-v-moi.json`
  (chặn tạo/sửa/xoá/đẩy đè `v*`, bypass = quản trị org - org TsuTmyLINK có 4 quản trị: hai tài khoản máy, người duyệt, `Tmy156`). Sau đó
  phiên điều phối chạy `--kiem` để đóng phiếu.
- **Mục 2 điểm cuối (không job `nang-latest` khi Release là nháp)**: đồng ý, ghi vào APP_INTEGRITY 2.1.3 ở lần sửa kế.
- **Ghi chú cho phiên gửi**: gỡ `|| secrets.VERSIONS_RAISE_TOKEN` khỏi `kenh-phat-hanh.yml` ngay được (secret cũ đã xoá).
- **23/12/2026**: chủ dự án đã bật `release-tags` và `release-tags-admin-only`; `dat-versions-env.sh --kiem` ĐẠT; workflow trên `main` không còn đọc secret tên cũ.
