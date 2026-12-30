# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Android huỷ thông báo "đã cập nhật" ngay sau khi cài đè

- **Mã phiếu**: KN-0106
- **Từ**: tsumind-org/lotus-share - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 21:06 30/12/2026
- **Trạng thái**: XONG
- **Ưu tiên / hạn**: vừa
- **AKB**: ISS-20261230-2103-4a1f

## 1. Bối cảnh

Lotus Share thử cập nhật một chạm thật từ 26.12.2502 lên 26.12.2701 trên máy ảo CI. `APP_INTEGRITY.md` mục 2.7 và 2.7.2 đang ghi "Android 14 chưa đo".

1. **Android 14 cũng bị chặn tự mở lại** (`BAL_BLOCK`): 12/12 lượt cài xong, không lượt nào tự mở.
2. **Thông báo dự phòng có thể biến mất**: 3/12 lượt trên Android 14, hệ điều hành huỷ thông báo (`notification_canceled`, lý do 5 = `REASON_PACKAGE_CHANGED`)
   sau khi receiver `ACTION_MY_PACKAGE_REPLACED` vừa hiện, muộn nhất khoảng 0,9 giây. Cập nhật vẫn xong nhưng người dùng chỉ còn cách tự bấm biểu tượng.

## 2. Việc / đề xuất cụ thể

- [x] `APP_INTEGRITY.md` mục 2.7 (dòng Android) và 2.7.2: ghi Android 14 đã đo, bị chặn (máy ảo google_apis, targetSdk 37; chưa đo máy thật).
- [x] Thêm yêu cầu: receiver hiện thông báo xong thì `goAsync()`, kiểm `activeNotifications` lại trong vài giây, mất thì hiện lại; app đã mở thì thôi.
- [x] Báo các app dùng cùng mẫu. Đã tìm thấy receiver hiện thông báo một lần ở `app-lich` (`MoLai.kt`) và `tsutmylink` (`Relaunch.kt`); tsuscan chưa kiểm.

## 3. Bằng chứng

- Mã sửa: lotus-share PR #278, `UpdateReplacedReceiver.kt` + `Relaunch.restoreNotification` (kiểm lại sau 1,5, 3,5 và 6 giây).
- Lượt mất thông báo ngoài đời thật: run 52742404530 và 52758392683 (lượt 3, 5).
- Đo có đối chứng, chủ động huỷ thông báo ngay sau khi hiện, máy ảo Android 14 và 16: bản sửa hiện lại 48/48, bản chưa sửa 0/45 (run 52764423069).
- Giới hạn: cài đè lặp lại bằng `pm install` không tự tái hiện được việc hệ điều hành huỷ muộn, nên con số trên đo khả năng hồi phục, không đo tần suất lỗi.

## 4. Bài học rút ra

- "Đã gọi `notify()`" không có nghĩa là người dùng thấy thông báo. Phép thử phải đọc trạng thái sau vài giây.
- Kiểm bằng `dumpsys notification` phải khớp `NotificationRecord(` kèm tên gói; khớp tên kênh thì luôn đạt sai (LES-20261230-2019-471c).
- App chưa mở lần nào ở trạng thái "stopped", không nhận `MY_PACKAGE_REPLACED`: kịch bản thử phải mở app một lần trước.
- Luôn chạy bản đối chứng: lượt đo đầu cả hai bản đều 0/12 vì kịch bản sai, lượt hai cả hai gần như đều đạt vì lỗi không tái hiện.

## 6. Tiêu chí xong

- `APP_INTEGRITY.md` cập nhật và các app cùng mẫu nhận phiếu.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `APP_INTEGRITY.md` v2.20.0, bộ quy ước `v13.183.0`. Phiếu con ở `app-lich`, `tsutmylink`. `tsuscan`: `main` chưa có mã Kotlin dùng receiver này nên chưa gửi.
- **Ngày**: 30/12/2026
