# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Cache Gradle cho job build APK để tránh 429 Maven Central

- **Mã phiếu**: KN-0043
- **Từ**: `tsumind-org/tsuscan` (phiên agent-scan P11) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 09/12/2026
- **Trạng thái**: ĐÓNG (09/12/2026, bộ quy ước v13.68.0)
- **Ưu tiên / hạn**: thấp
- **AKB**: ISS-20261209-1441-7dbf (tsuscan)

## 1. Bối cảnh

Job CI Flutter của tsuscan đỏ ngẫu nhiên ở `flutter build apk` (08/12 và 09/12): `Error resolving plugin [id: 'dev.flutter.flutter-plugin-loader']`,
gốc là `Could not GET 'https://repo.maven.apache.org/...kotlin-gradle-plugins-bom-2.2.20.pom'. Received status code 429 from server: Too Many Requests`.
Workflow không cache Gradle ⇒ mỗi lượt tải lại toàn bộ classpath plugin từ Maven Central trên IP runner dùng chung.

## 2. Việc / đề xuất cụ thể

- Thêm vào hướng dẫn CI Flutter/Android của bộ quy ước (vd. `TESTING_QUALITY.md` hoặc mục CI): job build Android trên GitHub Actions `SHOULD` bật
  `actions/setup-java` `cache: gradle`, `cache-dependency-path` gồm `android/**/*.gradle*`, `android/gradle.properties`,
  `android/gradle/wrapper/gradle-wrapper.properties`, `pubspec.lock`.
- Job dựng bản KÝ PHÁT HÀNH `SHOULD NOT` dùng cache Gradle (phụ thuộc tải sạch), cân nhắc `gradle/verification-metadata.xml`.
- Repo gần quota cache 10 GB: dọn cache `refs/pull/*` của PR đã đóng (tsuscan đã dọn 10,7 GB ⇒ 2,5 GB qua API `DELETE /actions/caches/<id>`).

## 3. Bằng chứng

tsuscan run 48251613013 (log 429); PR `ci/cache-gradle` (rà độc lập làn C: ĐẠT - cache PR chỉ PR đó đọc, `main` mới ghi cache dùng chung).

## 4. Bài học rút ra

Lỗi `Error resolving plugin ... flutter-plugin-loader` chỉ ở CI ⇒ xem `Caused by` tìm `429`/`Could not GET`, đừng sửa mã; gốc là thiếu cache.

## 5. Phương án và lý do

Cache Gradle chuẩn của `setup-java` (không thêm action mới, giữ SHA ghim) thay vì `gradle/actions/setup-gradle` - ít phụ thuộc hơn.

## 6. Tiêu chí xong

Bộ quy ước có dòng hướng dẫn trên; các repo Flutter (tsutmylink, qulythuchi, lotus-share...) được nhắc khi sync.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `TESTING_QUALITY.md` v2.6.0 mục 6.1 (bộ quy ước v13.68.0) - đủ 3 ý của mục 2 kèm khối YAML mẫu và cách nhận ra lỗi; repo Flutter
  nhận qua lượt đồng bộ bộ quy ước định kỳ (CHANGELOG nêu rõ).
- **Ngày**: 09/12/2026
- **Ghi chú cho phiên gửi**: cảm ơn - không cần thêm gì.
