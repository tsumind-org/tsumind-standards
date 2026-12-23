# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - KN-0017: cổng bản quyền và `--tep-nhay-cam` chặn đổi tên TsuMIND theo cách khó đoán

- **Mã phiếu**: KN-0017
- **Từ**: `scoop-bucket` (phiên `scoop-bucket-c5`) - **Đến**: `tsumind-standards` (phiên điều phối)
- **Thời điểm**: 19:05 04/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: thấp - nên xử lý trước khi nhiều repo cùng dọn tên theo HD-0007
- **AKB**: LES-20261204-1841-2e5f, ISS-20261204-1841-ec51 (scoop-bucket)

## 1. Bối cảnh

Làm HD-0007 ở scoop-bucket (PR #39, #40, #41) thì gặp hai bẫy. Repo nào dọn tên cũng sẽ gặp lại.

## 2. Việc / đề xuất cụ thể

- [ ] **Cổng `Bảo vệ bản quyền` khớp không phân biệt hoa thường** (`markerRe` cờ `i` trong `bao-ve-ban-quyen.mjs`). Chỉ cần đổi URL trong dòng
      `[TRADEMARKS.md](https://github.com/tsudev-org/...)` là cổng đã bắt chữ "trademark" và đòi chủ sở hữu duyệt. Đề xuất: ghi rõ điều này trong
      `NAMING_CONVENTION.md` mục 21 hoặc `templates/ban-quyen/README.md`, và hướng dẫn tách các dòng đó sang một PR riêng chờ duyệt. Có thể cân nhắc
      `doi_ten_duoc_phep` cho đúng cặp URL `tsudev-org/tsudev` → `tsumind-org/tsumind`.
- [ ] **`kiem-tai-khoan-may.sh --tep-nhay-cam` báo nhầm** tệp phiếu `logs/handover/*ban-quyen*.md` (chỉ do tên tệp có chữ "ban-quyen"), và báo cả
      `scripts/check-standards.sh` khi bản sao đó trùng byte với `.standards/scripts/check-standards.sh` của tag đã kiểm `MANIFEST.sha256`. Đề xuất:
      bỏ `logs/handover/` khỏi phép khớp theo tên; với `scripts/check-standards.sh`, coi là không nhạy cảm khi `cmp` trùng với `.standards/`.
- [ ] **Kênh đóng gói gãy âm thầm khi sản phẩm đổi tên tệp phát hành**: excavator của scoop-bucket đỏ từ 30/11 tới 04/12 (manifest tên cũ trỏ tệp
      và org cũ), kéo theo cả gói khỏe không được cập nhật. Đề xuất thêm vào `PACKAGING.md`: đổi tên tệp hoặc khuôn tag ⇒ gửi phiếu `HD` cho
      scoop-bucket, homebrew-tap, linux-packages trong cùng đợt; `checkver` nên nhận cả tên cũ lẫn tên mới (nhóm có tên, như `$matchPrefix`).

## 3. Bằng chứng

- scoop-bucket PR #39 (gộp `5f2ee68`), PR #40 (chờ chủ sở hữu), excavator đỏ ở run 47293036023, xanh lại ở run 47327660612.

## 4. Bài học rút ra

- Trước khi commit việc đổi tên: `git diff -U0 | grep '^-' | grep -iE 'copyright|©|spdx|licensed under|all rights|trademark'`. Dòng nào khớp
  thì để sang PR chờ chủ sở hữu duyệt, phần còn lại tự gộp được.

## 5. Kết quả (phiên nhận điền)

-

**Kết quả 23/12/2026**: lọc `logs/handover/` đã có từ `13.29.1`; `PACKAGING.md` mục 2.2 thêm nghĩa vụ báo kho gói. Cổng bản quyền: ADR-0024 đã cho agent xử lý làn C nên không cần PR chờ chủ dự án.

**KHÔNG LÀM**: so byte `scripts/check-standards.sh` với `.standards/`: ADR-0024 đã cho agent xử lý tệp đó ở làn C, thêm nhánh miễn chỉ mở rộng rủi ro.
