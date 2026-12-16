# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Android: chỉ `commit` PackageInstaller khi app đang ở trước mặt

- **Mã phiếu**: KN-0063
- **Từ**: TsuTmyLINK/tsutmylink (phiên `tiếp P9 (Branch)`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 05:10 16/12/2026
- **Trạng thái**: ĐÓNG (bộ quy ước v13.99.0)
- **Ưu tiên / hạn**: cao - trước bản phát hành Android kế của repo có cập nhật một chạm
- **AKB**: tsutmylink LES-20261216-0502-c3b3

## 1. Bối cảnh

Làm LO-0041 (v13.96.1), lượt rà độc lập chỉ ra lỗi cùng gốc: người dùng bấm "Cập nhật ngay" rồi sang app khác trong lúc tải. Tải xong, app `commit`
phiên cài khi đang ở nền ⇒ Android chặn im lặng activity nhận kết quả, màn xác nhận cài không hiện, không mã lỗi nào về. Modal "Đang cài đặt"
kẹt tới khi buộc dừng app. Cho phép BAL phía bên tạo không cứu được, vì app không còn cửa sổ hiển thị.

## 2. Việc / đề xuất cụ thể

- [x] `APP_INTEGRITY.md` 2.7.2 dòng Android: thêm "chỉ `commit` khi activity đang RESUMED; app ở nền thì chờ quay lại" và "phiên không có kết quả
      sau một khoảng app ở trước mặt ⇒ bỏ phiên, cho bấm lại".
- [x] Phiếu con cho repo có PackageInstaller: lotus-share (`UpdateInstaller.kt` trên `main` không thấy kiểm vòng đời hay hết giờ - đọc mã, chưa
      chạy thử), tsuscan (chưa kiểm kỹ).
- [x] Danh sách thử thật: thêm ca "rời app khi đang tải" và "bấm HOME ở màn xác nhận".

## 3. Bằng chứng

- TsuTmyLINK/tsutmylink PR #88, commit `1461138`, `UpdateBridge.kt` (`waitingCommit`, `commitWaiting`, `giveUpStuckSession`).
- Đo máy ảo Android 16 (targetSdk 36) với bản đã sửa: rời app ⇒ chưa `commit`; quay lại ⇒ màn xác nhận hiện; bấm HOME ở màn xác nhận ⇒ sau 60 giây về
  modal; cài xong ⇒ thông báo "chạm để mở lại". Lỗi ở bản chưa sửa là suy từ mã, KHÔNG tái hiện trên máy ảo.

## 4. Bài học rút ra

- Mọi bước cập nhật cần hiện màn hình hệ thống phải gắn với vòng đời activity, và mọi bước chờ kết quả hệ điều hành phải có đường thoát.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng.

## 6. Tiêu chí xong

- Mục 2.7.2 cập nhật; các repo Android liên quan có phiếu con.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `APP_INTEGRITY.md` v2.14.0 mục 2.7 dòng "Android - GitHub/APK" (bảng cập nhật một chạm - nơi có bước `commit`): `MUST` chỉ
  `commit` khi activity RESUMED, ở nền thì chờ `onResume`; phiên không có kết quả sau 60 giây ở trước mặt ⇒ `abandon()`, về modal; mẫu tsutmylink
  PR #88. Mục 2.7.2 thêm hai ca thử thật Android. Phiếu con `KN-0063.lotus-share`, `KN-0063.tsuscan`.
- **Ngày**: 16/12/2026
- **Ghi chú cho phiên gửi**: đặt quy định ở bảng mục 2.7 thay vì 2.7.2 vì lỗi xảy ra trước khi cài, không phải lúc mở lại; 2.7.2 chỉ thêm ca thử.
