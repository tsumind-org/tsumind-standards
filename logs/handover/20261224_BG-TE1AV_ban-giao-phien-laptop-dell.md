# PHIẾU BÀN GIAO - Phiên kênh LM trên laptop DELL, 24/12/2026

- **Mã phiếu**: BG-TE1AV
- **Từ**: phiên kênh LM trên laptop DELL - **Đến**: phiên điều phối `tsumind-standards`
- **Thời điểm**: 24/12/2026
- **Trạng thái**: MỞ
- **Nhánh git**: không còn nhánh dở; riêng `tsumind-org/tsureclip` PR #1 đang mở

## 1. Việc đã làm xong

- Dời đủ 44/44 repo trên laptop DELL, dọn gốc `~/projects` (kết quả ở HD-0254 mục 6).
- Environment ký chỉ `nguyentrangtinhsu` duyệt (`v13.141.0`), khoá Render đã xoay, Tsu Guard đã lên website và Scoop.
- Dọn build: ~3,04 GB (`tsufiles` 1,88 GB, `tsutmylink` 1,16 GB).

## 2. Việc dang dở + bước tiếp theo CỤ THỂ

- [ ] **Sao lưu 21 giờ ngày 24/12/2026**: lượt đầu theo lịch mới. Chạy `trang-thai-sao-luu --ngan`; tệp `SAOLUU_DELL.md` phải có trên kênh LM.
- [ ] **`tsureclip` PR #1**: GitHub không khởi động job vì thanh toán hoặc hạn mức Actions của org (repo Private, `tsumind-infra` cũng vậy). Có lại hạn mức thì chạy lại check rồi gộp. Không gộp khi
      check chưa xanh. Sau đó làm Phase R0 trong `docs/PLAN.md` của repo đó.
- [ ] **Áp mẫu quyền trên LM** (HD-0255): chủ dự án chạy. Hai máy còn lại xong.
- [ ] **`TSUMIND-DEV`** dời thư mục: `PROJECTS_MIGRATION.md`, cần G1 riêng.
- [ ] **winget của Tsu Guard**: `microsoft/winget-pkgs#516027` được gộp thì gửi phiếu `WEB` để thêm lệnh cài.
- [ ] **Tsu Guard dòng lệnh trên laptop DELL** còn `0.1.0`: nâng lên bản phát hành khi chủ dự án đồng ý.
- [ ] **Trước 23/01/2027**: sửa các nơi còn trỏ đường cũ rồi gỡ symlink. Đã biết: `tsumind-infra` (chú thích `scripts/nhap-*-token.sh`), `tsucwico` (`scripts/host-manifest.sh`), `lotus-share`
      (`scripts/nhap-token-cloudflare.sh`), `linux-packages` (`tools/tao-khoa-gpg-kho.sh`), tài liệu trỏ `~/projects/logs/`.
- [ ] **`PROJECTS_MIGRATION.md` mục 1** còn ghi 39/44: sửa thành 44/44 ở lần phát hành kế (tệp thuộc MANIFEST).
- [ ] **Lỗi nhỏ của công cụ**: mẫu tên `sign` trong `duyet-moi-truong.py` và `cau-hinh-phat-hanh.py` khớp nhầm `design-*`; `dat-versions-env.sh` tìm nhãn tài khoản không có trên laptop DELL;
      `projects-move.py` in traceback khi hoàn tác lỗi.

## 3. Cảnh báo

- `~/archive` KHÔNG nằm trong phạm vi sao lưu. Thứ còn cần giữ để ở `~/.local/share/tsumind/`.
- Nhiều repo có phiếu chưa vào git, nội dung khác bản trên `main`, là của phiên khác: chưa xử lý, không xoá.
- Sổ mã phiếu trên laptop DELL cấp trùng `BG-0027` (đã có ở `tsumind-infra`), nên phiếu này dùng mã tạm.
