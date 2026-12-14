# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bắt buộc TỰ MỞ LẠI app sau khi cập nhật (mọi sản phẩm, mọi nền tảng)

- **Mã phiếu**: HD-0214
- **Từ**: tsuscan (phiên agent-scan P12) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 15/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: cao - chủ dự án yêu cầu trực tiếp 15/12/2026
- **AKB**: ghi sau khi thử thật ở tsuscan

## 1. Bối cảnh

Chủ dự án yêu cầu ngày 15/12/2026: mọi lập trình viên và agent, khi xây dựng hay phát triển bất kỳ sản phẩm, dự án, phần mềm, tool hay app
nào, PHẢI tuân thủ nguyên tắc: **cập nhật lên phiên bản mới xong thì app TỰ MỞ LẠI**.

`APP_INTEGRITY.md` 2.7 bước 4 đã có câu "Tự khởi động lại; mở lại đúng màn hình", cùng test (a) của mục 2.7, nhưng thực tế vẫn bị lọt:

- TsuScan 26.12.1402 (Android, kênh github) cập nhật một chạm trên Galaxy M32 thành công. Cài xong, app đóng về màn hình chính và không
  tự mở lại.
- Không cổng nào bắt được lỗi này: `update_gate.silent_test` chỉ kiểm có tệp test, không kiểm có bước mở lại.
- Từ Android 10, hệ điều hành chặn mở activity từ nền. Vì vậy cách làm ngây thơ "nghe sự kiện gói vừa được thay rồi mở app" không chạy.

## 2. Việc / đề xuất cụ thể

- [ ] `APP_INTEGRITY.md`: tách thành mục riêng **2.7.2 Tự mở lại sau cập nhật (`MUST`)**. Áp cho MỌI kênh tự cập nhật: Windows, Android,
  Web, CLI chạy dài, dịch vụ nền có giao diện. Nội dung gồm:
  - App mở lại tự động, người dùng KHÔNG cần bấm biểu tượng.
  - Mở đúng màn hình hoặc tài liệu đang dùng trước khi cập nhật (lưu trạng thái trước khi cài).
  - Chỉ mở lại khi chính cơ chế cập nhật của app gây ra. Cài qua adb, cửa hàng, trình quản lý gói, hoặc người dùng tự chạy bộ cài thì
    KHÔNG bật app.
  - Mở đúng một lần.
  - Lỗi khi mở lại ⇒ ghi log, và người dùng vẫn mở tay bình thường được.
- [ ] Bảng cách làm theo từng nền tảng (mục 2.7):
  - **Windows**: Velopack dùng `UpdateManager.ApplyUpdatesAndRestart`; Tauri gọi `relaunch()` sau `downloadAndInstall`; winget/Scoop
    chạy lại app sau lệnh cập nhật.
  - **Android GitHub/APK**: kết quả phiên `PackageInstaller` gửi tới một **activity trung chuyển** qua `PendingIntent.getActivity`. Hệ
    thống gửi intent này nên được phép mở activity trong tiến trình của bản mới.
    - Dự phòng: `ACTION_MY_PACKAGE_REPLACED`, chỉ khi `installingPackageName` là chính app và `lastUpdateTime` vừa xong.
    - KHÔNG gọi `startActivity` trần từ receiver: Android 10+ chặn im lặng.
    - Mẫu tham khảo: tsuscan `Relaunch.kt` + `InstallResultActivity` (PR sắp tới).
  - **Android Google Play**: In-App Updates `IMMEDIATE` tự khởi động lại; với `FLEXIBLE` thì gọi `completeUpdate()` để Play khởi động lại.
  - **Web/PWA**: `skipWaiting` + `clients.claim` + `location.reload()`.
  - Giới hạn thật của nền tảng (đã thử thật rồi mới kết luận) ghi rõ trong bảng; không tự cho là "không làm được".
- [ ] `app-integrity.json` mục 8.1: thêm trường `update_gate.relaunch`:
  - Dạng `{ "test": "<tệp test>", "device_check": "<ngày + máy thử thật>" }`.
  - Thư viện hoặc CLI chạy một lượt khai `{"na": "<lý do>"}`.
  - Cổng `check-install-update.sh` báo đỏ khi `silent_update = true` mà thiếu `relaunch`.
- [ ] Danh sách nghiệm thu phát hành (`APP_INTEGRITY.md` mục danh sách kiểm, `TESTING_QUALITY.md`): thêm ca thử thật trên thiết bị:
  "cập nhật từ bản N-1 ⇒ app tự mở lại, đúng màn hình, dữ liệu còn". Ca này bắt buộc trước mỗi bản chính thức có đổi cơ chế cập nhật.
- [ ] `AGENT_PROTOCOL.md` hoặc `AGENTS.md` chung:
  - Thêm một dòng nhắc nguyên tắc này cho mọi agent.
  - Phát phiếu con `HD` tới mọi repo có `silent_update`.

## 3. Bằng chứng

- **Thử thật**: Galaxy M32 (SM-M325FV, Android 13), 15/12/2026 00:46.
  - TsuScan 26.12.1301-beta.2 hiện modal "Cần cập nhật ứng dụng" ⇒ bấm "Cập nhật ngay" ⇒ tải và kiểm gói ⇒ hộp xác nhận của Android.
  - Cài đè lên 26.12.1402 thành công, nhưng màn hình về launcher, app không mở lại.
- **Nguyên nhân** nằm ở tsuscan `apps/app/android/app/src/github/kotlin/com/tsumind/tsuscan/UpdateBridge.kt` (bản 1402):
  - Mã ghi chú "cài xong hệ điều hành dừng tiến trình".
  - Kết quả phiên cài gửi tới một BroadcastReceiver, và không có bước mở lại app.

## 4. Bài học rút ra

- Một `MUST` chỉ nằm trong văn bản, không có trường khai + cổng + ca thử thật, thì sẽ bị lọt. Mỗi `MUST` về hành vi lúc chạy cần một bằng
  chứng kiểm được: test, và ngày thử trên máy thật.
- Android: mở activity từ nền bị chặn từ Android 10. Hãy dùng PendingIntent do hệ thống gửi, không dùng receiver + `startActivity`.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Mục 2.7.2 riêng + trường `update_gate.relaunch` + cổng + ca thử thật (đề xuất) | Bắt được ở CI, rõ cho mọi agent | Thêm một trường khai | tsuscan |
| Chỉ nhắc lại trong 2.7 bước 4 | Ít thay đổi | Đã chứng minh bị lọt | - |

## 6. Tiêu chí xong

- Bộ quy ước phát hành bản mới có:
  - mục 2.7.2 và bảng cách làm theo nền tảng;
  - trường `update_gate.relaunch`;
  - cổng báo đỏ khi thiếu trường này.
- Đã phát phiếu con tới mọi repo có `silent_update`.
- tsuscan khai `update_gate.relaunch` ngay khi bộ quy ước có trường này.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (bộ quy ước v13.95.0, `APP_INTEGRITY.md` v2.12.0): mục 2.7.2 MỚI (tự mở lại `MUST` mọi kênh tự cập nhật; đúng một lần, đúng màn hình, chỉ khi app tự cập nhật, lỗi ⇒ nhật ký cục bộ) + bảng theo nền tảng (Velopack, Tauri theo người dùng `relaunch()`, **Tauri theo máy dùng `/R` của bộ cài - KHÔNG `downloadAndInstall` vì TOCTOU 1A.5**, winget/Scoop, Android `PendingIntent.getActivity` tới activity trung chuyển, Play, PWA); trường `update_gate.relaunch` {test, device_check} hoặc {na}; cổng `check-install-update.sh` luật H (LƯU Ý tới hết 31/01/2027, TRƯỢT từ 01/02/2027 - cùng lộ trình luật F/G để các repo kịp làm; `relaunch.test` trỏ tệp không có thì TRƯỢT ngay); DoD 8 thêm dòng; `AGENTS.md` bảng điểm vào nhắc nguyên tắc. Phiếu con `HD-0214.<repo>` ở 8 repo (tsucwico, tsufiles, tsuguard, tsuscan, tsutmylink, sound-db, lotus-share, tsudisk).
- **Ngày**: 15/12/2026
- **Ghi chú cho phiên gửi**: khai `relaunch` ngay khi thử thật đạt; mẫu `Relaunch.kt` + `InstallResultActivity` đã được dẫn trong bảng - báo lại đường dẫn chính xác sau khi gộp.
