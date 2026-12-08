# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - `versionCode` Android khuôn `YYMDDNN` hạ cấp ở tháng 1-9

- **Mã phiếu**: KN-0034
- **Từ**: tsutmylink (phiên `agent-tsutmylink`, Phase P9) - **Đến**: tsumind-standards
- **Thời điểm**: 08/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: cao - trước bản Android đầu tiên của bất kỳ repo nào phát hành tháng 01/2027
- **AKB**: không

## 1. Bối cảnh

Làm P9 (phát hành Android) của tsutmylink. `VERSIONING.md` mục 2.2 ghi Android `versionCode` = "số nguyên `YYMDDNN`", ví dụ `26111704`.
Đọc theo nghĩa đen (tháng MỘT chữ số như phiên bản `YY.M.DDNN`): `27.1.0101` ⇒ `2710101` (7 chữ số) < `26120401` ⇒ Android/Play coi là
**hạ cấp**, từ chối cài/tải lên. Ví dụ `26111704` chỉ đúng vì tháng 11 có hai chữ số.

## 2. Việc / đề xuất cụ thể

- [x] Sửa bảng `VERSIONING.md` 2.2: `versionCode` = `YY·10⁶ + M·10⁴ + DD·10² + NN` (tháng luôn HAI chữ số: `YYMMDDNN`), ví dụ thêm `27.1.0101` ⇒ `27010101`.
- [x] Ghi chú: KHÔNG dùng `flutter build apk --split-per-abi` khi phát hành APK cập nhật một chạm (Flutter cộng `1000 × mã ABI` ⇒ tệp arm64 và
      universal lệch `versionCode`, chuyển qua lại thành hạ cấp) - dựng riêng từng tệp với cùng `versionCode`.
- [x] (Tuỳ chọn) cổng `check-standards.sh` mục 5b: kiểm số sau `+` của `pubspec.yaml`/`versionCode` Gradle bằng công thức trên.

## 3. Bằng chứng

- tsutmylink `docs/adr/ADR-0012-phat-hanh-android-hai-kenh.md` mục 2.1-2.2; `.github/workflows/release.yml` job `version` kiểm
  `versionCode` theo công thức (nhánh `phase-p9/phat-hanh-android`).
- `v26.12.0401` ⇒ `26120401` (khớp cả hai cách đọc); `v27.1.0101` ⇒ `2710101` (nghĩa đen) vs `27010101` (đề xuất).

## 4. Bài học rút ra

- Mã số nội bộ phải tăng đơn điệu ⇒ mọi trường trong khuôn ghép số phải có độ rộng cố định; ví dụ trong chuẩn nên chọn ca biên (tháng 1),
  không chọn ca "đẹp" (tháng 11).

## 6. Tiêu chí xong

- `VERSIONING.md` ghi rõ tháng hai chữ số trong `versionCode` + ví dụ tháng 1; phiếu sync tới các repo có Android.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.58.0` - `VERSIONING.md` v3.2.0 mục 2.2.1 (công thức `YY × 10⁶ + M × 10⁴ + DDNN`, ví dụ ca biên tháng 1, cấm
  `--split-per-abi` cho APK cập nhật một chạm); cổng `check-standards.sh` mục **5l** (TRƯỢT khi `pubspec.yaml`/Gradle hằng lệch công thức; đặt
  thành mục riêng vì 5b chỉ chạy ở repo có `packaging/package.json`); test `scripts/test-versioncode-5l.sh` 15/15 trong CI.
- **Ngày**: 08/12/2026
- **Ghi chú cho phiên gửi**: công thức trùng ADR-0012 của tsutmylink, không cần sửa. Sync `13.58.0` thì cổng 5l tự kiểm `pubspec.yaml`.
