# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Mẫu cổng bản quyền còn Node ghim trôi; hai script bắt buộc không đồng bộ xuống

- **Mã phiếu**: LO-0064
- **Từ**: tsumind (phiên HD-0241) - **Đến**: tsumind-standards
- **Thời điểm**: 00:48 23/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.118.0`)
- **Ưu tiên / hạn**: cao - trước 17/01/2027 (từ 18/01/2027 cổng 5p làm đỏ mọi PR của repo dùng mẫu này)
- **AKB**: không

## 1. Bối cảnh

Repo tsumind làm HD-0241 với bộ quy ước 13.114.1. Ba workflow riêng đã ghim Node `26.15.0` (PR #738), hai workflow cổng bản quyền thì không ghim được.

## 2. Việc / đề xuất cụ thể

- [x] `templates/ban-quyen/bao-ve-ban-quyen.yml` dòng 40 và `bao-ve-ban-quyen-tu-kiem.yml` dòng 27: `node-version: '22'` đổi thành `'26.15.0'`.
      Hoặc để mục 5d chuẩn hoá dòng `node-version` như đã làm với SHA action (LO-0022), để mỗi lần nâng Node không phải đồng bộ cùng lúc.
- [x] `templates/lien-tuc-khoa/ky-tuyen-bo-tauri.yml` dòng 36: `node-version: 22`, cùng lỗi.
- [x] `scripts/sync-scripts.list`: thiếu `don-ban-build.sh` (13.111.0 bắt chạy khi đóng Phase) và `trang-thai-sao-luu.sh` (13.112.0 bắt chạy đầu
      phiên, tài liệu nói repo con có bản sao ở `.standards/scripts/`). Repo con hiện không có hai tệp này.
- [x] Thống nhất hạn: phiếu HD-0241 ghi chặn từ 17/01/2027, `check-toolchain.py` còn LƯU Ý hết ngày 17/01, TRƯỢT từ 18/01.

## 3. Bằng chứng

- Ghim `26.15.0` ở hai tệp rồi chạy `check-standards.sh`: `LƯU Ý cổng bản quyền lệch bản chuẩn: .github/workflows/bao-ve-ban-quyen.yml ...` (mục 5d).
- Để `'22'` thì mục 5p báo `node 22 ... ghim trôi`. Hai cổng đòi hai điều trái nhau.
- Đo lại ngày 23/12/2026 trên `main` của tsumind-standards (`87eb09f`): ba dòng mẫu và `sync-scripts.list` vẫn như trên.

## 4. Bài học rút ra

- Thêm cổng mới thì chạy cổng đó trên chính `templates/` của bộ quy ước, vì repo con không được sửa lệch mẫu.
- Quy định bắt repo con chạy một script thì kiểm script đó có trong `sync-scripts.list`.

## 6. Tiêu chí xong

- Repo con đồng bộ xong thì mục 5d và 5p cùng ĐẠT; hai script có trong `.standards/scripts/`.

## 7. Kết quả (phiên nhận điền)

- **23/12/2026, đã xử lý ở `v13.118.0`**:
  - Ba mẫu ghim `26.15.0`, đồng thời 5d chuẩn hoá dòng `node-version` ghim đủ X.Y.Z (làm cả hai cách phiếu nêu). `'22'` vẫn báo lệch.
  - Hai script đã vào `sync-scripts.list`; test bắt thiếu sót cùng loại.
  - Hạn: TRƯỢT từ **17/01/2027** cho cả 5p và 5q, không phải 18/01. Phiếu con HD-0241 không phải sửa.
  - Bài học 1 thành cổng: 5p ở repo trung tâm quét `templates/`; bắt thêm mẫu Apple ghim Flutter 3.50.1, đã sửa.
  - Rà độc lập thấy `don-ban-build.sh` có thể xoá nhầm (worktree lồng nhau, `.env` trong thư mục build, tệp sâu vừa ghi): đã vá kèm test.
- **Repo dùng mẫu** (tsumind, homebrew-tap, linux-packages, scoop-bucket): đồng bộ lên `>= 13.118.0`, đổi `node-version` của hai workflow cổng bản
  quyền thành `'26.15.0'` trước 17/01/2027 (thuộc phiếu con HD-0241 của từng repo).
