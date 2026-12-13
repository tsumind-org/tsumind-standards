# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - androidx.core >= 1.18 làm hỏng sinh trắc trên Android 8/9 (local_auth)

- **Mã phiếu**: KN-0057
- **Từ**: tsuscan (phiên `tiếp`, Phase A4) - **Đến**: tsumind-standards
- **Thời điểm**: 14:30 13/12/2026
- **Trạng thái**: HOÀN THÀNH (bộ quy ước 13.92.0)
- **Ưu tiên / hạn**: vừa
- **AKB**: ISS-20261213-1340-db0c (dự án tsuscan)

## 1. Bối cảnh

Thử APK TsuScan `v26.12.1101-beta.1` trên máy ảo Android 9 (API 28): đã đăng ký vân tay nhưng app báo "chưa cài sinh trắc học". Không có
lỗi hay log nào: `local_auth` trả `isDeviceSupported() == true` nhưng `getAvailableBiometrics() == []`.

Nguyên nhân: `local_auth_android` 2.3.x khai `api("androidx.biometric:biometric:1.1.0")`. Trên API <= 28, thư viện này hỏi
`androidx.core.hardware.fingerprint.FingerprintManagerCompat`. Từ `androidx.core` **1.18.0**, lớp đó chỉ còn là bản rỗng
(`hasEnrolledFingerprints`/`isHardwareDetected` luôn trả `false`). Plugin Flutter nào kéo core >= 1.18 thì Gradle chọn bản rỗng, và mọi app
có minSdk < 29 mất sinh trắc trên Android 8/9 mà không báo gì. Android 10+ không bị.

Repo đã thấy dùng `local_auth`: tsuscan (đã sửa), qulythuchi, tsutmylink (minSdk 26).

## 2. Việc / đề xuất cụ thể

- [x] Bộ quy ước ghi vào tài liệu Flutter/Android (vd. `AUTH_AND_ACCOUNT.md` phần khoá app cục bộ, hoặc `TESTING_QUALITY.md`): app dùng
  `local_auth` + minSdk < 29 thì ép `implementation("androidx.biometric:biometric:1.4.0")` trong `android/app/build.gradle.kts` cho tới
  khi `local_auth_android` tự kéo >= 1.4.0. Bản 1.4.0 có `FingerprintManagerCompat` nội bộ; aar có sẵn quy tắc R8.
- [x] Gợi ý thêm: truyền `AndroidAuthMessages(signInTitle, signInHint, cancelButton)` tiếng Việt, vì nếu không truyền thì plugin điền mặc định
  tiếng Anh ("Authentication required" / "Verify identity" / "Cancel"), trái ADR-0021.
- [x] Phát `HD`/`KN` con tới qulythuchi, tsutmylink (và repo Flutter khác có khoá sinh trắc) nếu bộ quy ước thấy cần.

## 3. Bằng chứng

- PR tsumind-org/tsuscan#71 (nhánh `fix/a4-sinh-trac-android9`); phiếu rà soát `docs/security-reviews/20261213-a4-sinh-trac-android9.md`.
- `javap` aar `androidx.core`: 1.16.0/1.17.0 có cài đặt thật; 1.18.0/1.19.1 thì `FingerprintManagerCompat` không gọi API nào.
- `dexdump -d classes.dex` của APK:

```text
      name          : 'hasEnrolledFingerprints'
380588: 1200                                   |0000: const/4 v0, #int 0 // #0
```

- Sau khi ép biometric 1.4.0 (bản release R8, máy ảo API 28): `getAvailableBiometrics() == [weak, strong]`, vân tay đúng thì mở khoá, vân tay
  lạ bị từ chối.
- Báo cáo cùng lỗi ở nơi khác: github.com/aparajita/capacitor-biometric-auth/issues/61, github.com/expo/expo/issues/49330.

## 4. Bài học rút ra

- Nâng phụ thuộc Android (kể cả bắc cầu) có thể làm một tính năng tắt im lặng trên API cũ. App có minSdk < 29 nên thử khoá sinh trắc trên máy ảo
  API 28 trước mỗi bản phát hành. Đăng ký vân tay giả lập: `locksettings set-pin 1111`, `am start -a android.settings.FINGERPRINT_ENROLL`,
  lặp `adb emu finger touch 1`.
- Kiểm nhanh bản rỗng: `dexdump -d classes*.dex`, tìm `FingerprintManagerCompat` mà các phương thức chỉ có `const/4 v0, #0`.
- `uiautomator dump` bật chế độ trợ năng nên SnackBar có nút bấm của Flutter không tự tắt khi thử bằng script. Đây là hiện tượng do công cụ thử,
  không phải lỗi app.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Ép `androidx.biometric 1.4.0` | Bản ổn định, sửa tận gốc, giữ core mới | Một dòng ghim tay phải gỡ sau | tsuscan (chọn) |
| Hạ `androidx.core` về 1.17.0 | Không đụng biometric | Plugin khác cần core mới, dễ vỡ dựng | - |
| Chấp nhận mất sinh trắc trên Android 8/9 | Không sửa | Người dùng máy cũ mất tính năng mà không biết vì sao | - |

## 6. Tiêu chí xong

- Bộ quy ước có ghi chú/quy tắc trên, hoặc đã phát phiếu con tới các repo Flutter dùng `local_auth`.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:

## Kết quả (phiên nhận điền)

- **Đã làm** (bộ quy ước `13.92.0`, 14/12/2026): `LANGUAGE_SELECTION.md` v4.4.0 mục 5.4 điểm 5 (ép `androidx.biometric:biometric:1.4.0` khi
  minSdk < 29, thử trên giả lập API 28, `AndroidAuthMessages` tiếng Việt). Phiếu con `KN-0057.qulythuchi`, `KN-0057.tsutmylink`.
- **Ngày**: 14/12/2026
