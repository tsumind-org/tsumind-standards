# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Chống can thiệp mức ngân hàng cho mọi app, chốt ADR-0056

- **Mã phiếu**: XD-0115
- **Từ**: tsumind-org/tsumind (phiên điều phối WEB-0055) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 30/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - chặn phát hành bản 1.1.1 của năm trò chơi (cổng cập nhật) nếu chưa chốt
- **AKB**: không

## 1. Bối cảnh

Chủ dự án (30/12/2026) uỷ quyền chọn phương án an toàn nhất và yêu cầu hai việc cho MỌI app/phần mềm/tool của hệ:
(1) app bị sửa, có công cụ thứ ba, hoặc bật chế độ nhà phát triển/gỡ lỗi USB thì từ chối mở; (2) áp dụng cách làm mạnh nhất
giống app ngân hàng, và cập nhật vào bộ quy ước. ADR-0056 (HD-0261) đang ĐỀ XUẤT, nên repo sản phẩm chưa được tự thêm mã chặn.
Phiên game-kit đang làm cổng cập nhật 1.1.1 cho năm game và cần biết có được thêm mã chặn không.
Chủ dự án đã uỷ quyền chọn phương án; phiếu này ghi lựa chọn đó để repo quy ước chuyển ADR sang CHẤP NHẬN.

## 2. Việc / đề xuất cụ thể

- [ ] Chuyển ADR-0056 sang CHẤP NHẬN theo **phương án B** (đã chọn thay cho chủ dự án theo uỷ quyền 30/12/2026): chặn khi chữ ký gói khác khoá ghim,
      trình gỡ lỗi đang gắn vào app, Frida/Xposed trong tiến trình; máy root chỉ cảnh báo một lần. Sửa `APP_INTEGRITY.md` mục 0.1, 2.3, 3, I7.
- [ ] Sửa mục 2 của ADR: tài liệu Android ghi `ADB_ENABLED` đọc ra 0 với app bên thứ ba; một bài báo (một nguồn, chưa đối chiếu AOSP) nói
      từ Android 17 QPR1 cả `DEVELOPMENT_SETTINGS_ENABLED` cũng bị che. Ghi rõ là **chưa đo**, cần đo trên máy thật: Android 10-16 (đọc được?) và 17 (bị che?).
- [ ] Thêm cơ chế "chế độ nhà phát triển / gỡ lỗi USB" ở mức **cố gắng tối đa, không hứa tuyệt đối**: đọc `Settings.Global` khi hệ điều hành trả giá trị thật
      (Android cũ hơn bị che), và coi giá trị bị che là "không biết", KHÔNG coi là "an toàn" và KHÔNG khoá. Chặn khi đọc được bật, trừ bản dựng thử/CI.
      Cân nhắc rủi ro khoá nhầm: người dùng cá nhân thường bật chế độ nhà phát triển; chủ dự án đã chấp nhận ở mức này, ghi vào ADR.
- [ ] Đánh giá các lớp mà ngân hàng dùng, ghi mỗi lớp là dùng được/không và vì sao, theo ràng buộc ADR-0008 (không máy chủ, không gửi dữ liệu thiết bị):
      (a) Play Integrity API và chứng thực khoá phần cứng (Key Attestation, `verifiedBootState`): cần bên kiểm ở máy chủ; sản phẩm không máy chủ thì chỉ tự kiểm cục bộ, kẻ sửa app vượt được;
      (b) bộ bảo vệ tự chạy (RASP) của bên thứ ba: trái "không SDK bên thứ ba có mạng" và rủi ro bị antivirus báo nhầm (xem KN-0102, LO-0094);
      (c) kiểm chữ ký gói + chống hạ cấp + bản kê có chữ ký: đã có; (d) phát hiện gỡ lỗi/hook, phát hiện giả lập, kiểm toàn vẹn mã nguồn gốc (native), làm rối mã (R8, Dart `--obfuscate --split-debug-info`);
      (e) chống chụp/ghi màn hình (`FLAG_SECURE`) ở màn có dữ liệu nhạy cảm, tắt sao lưu và gỡ lỗi trong manifest (`allowBackup=false`, `debuggable=false`).
- [ ] Viết mô-đun dùng chung ở `tsumind_ui` hoặc gói tương đương, thêm trường khai + luật vào `check-install-update.sh`/`check-standards.sh`, rồi gửi phiếu con cho từng repo (đúng mục 5 của ADR).
      Game (5 repo) dùng gói chung `goi/tsumind_game_kit`; phiên game-kit đã được báo phương án B và sẽ làm mô-đun ở đó, cần tái dùng khi có mô-đun chuẩn.
- [ ] Cập nhật mục 0 "Nói thật về giới hạn": mọi phép kiểm trong app đều vượt được bởi người đã sửa app; chống thật nằm ở khoá, chữ ký, bản kê, máy chủ (khi có).

## 3. Bằng chứng

- `.standards/docs/adr/0056-chan-dung-khi-bi-can-thiep.md` (mục 2: "Chế độ nhà phát triển, gỡ lỗi USB: Không", dẫn tài liệu Settings.Global).
- Tài liệu Android `Settings.Global`: https://developer.android.com/reference/android/provider/Settings.Global (ADB_ENABLED đọc ra 0 với app bên thứ ba).
- Bài báo một nguồn về Android 17 QPR1 che cả hai cờ: https://www.comss.ru/page.php?id=22075 (chưa đối chiếu AOSP).
- Game-kit: 5 repo chưa có `app-integrity.json`, mã app chưa đọc bản kê (đo 30/12/2026); cổng cập nhật làm ở bản 1.1.1.

## 4. Bài học rút ra

- Yêu cầu "tuyệt đối" không thực hiện được trên máy nằm trong tay kẻ tấn công; nói đúng giới hạn quan trọng hơn hứa suông, và dễ gây khoá nhầm người dùng thật.
- Một nguồn tài liệu/báo chưa đo thì ghi "chưa đo", đừng đưa vào quy ước như sự thật.
- Quy ước nên có sẵn mô-đun dùng chung trước khi bắt từng repo tự viết, vì tự viết dễ lệch và dễ bị antivirus báo nhầm.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Giữ như hiện nay (chỉ chữ ký sai) | Ít khoá nhầm | Không đáp ứng yêu cầu chủ dự án | ADR-0056 |
| **B. Chữ ký + gỡ lỗi + Frida/Xposed, root chỉ cảnh báo; thêm cờ chế độ nhà phát triển khi đọc được** (chọn) | Chặn đúng hành vi can thiệp, ít khoá nhầm, khớp yêu cầu ở mức đo được | Chế độ nhà phát triển bị che trên Android mới, chỉ cố gắng tối đa | ADR-0056 + phiếu này |
| C. Chặn rộng (thêm root, giả lập) | Gần app ngân hàng nhất | Khoá nhầm người dùng hợp lệ, máy thử, CI, Windows chạy app Android; kẻ sửa app vẫn vượt | ADR-0056 |
| D. Thêm Play Integrity/RASP bên thứ ba | Mạnh nhất kiểu ngân hàng | Cần máy chủ và gửi dữ liệu đi (trái ADR-0008), SDK ngoài, dễ bị antivirus báo nhầm | chưa chọn, cần chủ dự án |

## 6. Tiêu chí xong

- ADR-0056 ở trạng thái CHẤP NHẬN, `APP_INTEGRITY.md` sửa mục 0.1, 2.3, 3, I7 kèm số đo thật trên máy Android.
- Có mô-đun dùng chung và luật kiểm trong `check-install-update.sh`; phiếu con gửi cho các repo sản phẩm (game-kit trước).
- Phương án D được chủ dự án quyết riêng (nó đổi ADR-0008).
