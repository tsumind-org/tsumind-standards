# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Flutter 3.47: SnackBar có nút không tự ẩn; BlendMode.multiply vẽ rỗng trên Impeller/Mali

- **Mã phiếu**: KN-0060
- **Từ**: tsuscan (phiên agent-scan P12) - **Đến**: tsumind-standards
- **Thời điểm**: 00:10 15/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: vừa
- **AKB**: ISS-20261214-2225-25f8, ISS-20261214-2225-f808

## 1. Bối cảnh

Thử thật TsuScan trên Galaxy M32 (Android 13, Mali-G52) trước bản chính thức `26.12.1402` lộ 2 lỗi chỉ thấy trên máy thật / bản mới
của Flutter, mọi app Flutter trong hệ có thể dính.

## 2. Việc / đề xuất cụ thể

- [ ] `TESTING_QUALITY.md` hoặc hướng dẫn Flutter của bộ quy ước: mọi `SnackBar` có `action` PHẢI đặt `persist` tường minh (gợi ý
  `persist: MediaQuery.accessibleNavigationOf(context)` + `duration`), kèm widget test "tự ẩn sau N giây".
- [ ] Ghi chú: tránh `BlendMode` nâng cao (multiply, screen, overlay...) trong `CustomPaint` cho tính năng cốt lõi, hoặc bắt buộc thử
  máy thật GPU Mali trước phát hành (widget test chạy phần mềm không bắt được).
- [ ] (tuỳ chọn) Cổng grep đơn giản `SnackBarAction(` không kèm `persist:` trong repo Flutter.

## 3. Bằng chứng

- Flutter 3.47.8 `packages/flutter/lib/src/material/snack_bar.dart`: `persist = persist ?? action != null`; `scaffold.dart`: hết giờ mà
  `snackBar.persist` thì `return` (không ẩn). Triệu chứng: "Đã chuyển ... vào thùng rác / Hoàn tác" nằm mãi, bám qua mọi tab.
- Bút đánh dấu dùng `Paint.blendMode = BlendMode.multiply` trong `CustomPaint` phủ lên `Image.memory`: trên M32 bản release (Impeller)
  nét không hiện; Hoàn tác vẫn gỡ được nét ⇒ có ghi nhưng không vẽ. Bỏ multiply (phủ alpha thường) ⇒ hiện đúng.
- Sửa: tsuscan PR #84 (`bc9a9c1`), test hồi quy `apps/app/test/organize_test.dart`.

## 4. Bài học rút ra

- Nâng Flutter ⇒ đọc lại thay đổi mặc định của widget Material (SnackBar `persist`), không chỉ lỗi biên dịch.
- Tính năng vẽ: thử trên máy thật Mali/Adreno trước phát hành; BlendMode nâng cao còn lệch giữa Impeller và Skia.
- Thử trên máy thật của chủ dự án: dùng tài liệu/chữ ký THỬ riêng, kiểm lại từng lựa chọn trong bộ chọn tệp hệ thống (thứ tự có thể đổi
  khi có ảnh mới) - tsuscan suýt nhập nhầm ảnh cá nhân vào app thử (đã gỡ app thử, không rời máy).

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng (KN).

## 6. Tiêu chí xong

- Bộ quy ước có mục hướng dẫn/cổng cho SnackBar `persist` và lưu ý BlendMode; các repo Flutter nhận phiếu con nếu cần.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `TESTING_QUALITY.md` v2.7.0 mục 5: `SnackBar` có `action` `MUST` đặt `persist` tường minh + test tự ẩn; BlendMode nâng cao phải thử máy thật Mali/Adreno; thử trên máy chủ dự án dùng dữ liệu THỬ. Cổng `check-giao-dien-app.py` luật C1 (CẢNH BÁO, không làm đỏ CI): `SnackBar(` có `action:` thiếu `persist:`, 4 ca test (45/45). Rà 11 repo Flutter: 0 cảnh báo ⇒ không cần phiếu con.
- **Ngày**: 15/12/2026 (bộ quy ước v13.95.0)
- **Ghi chú cho phiên gửi**: cảm ơn phát hiện; cảnh báo C1 sẽ hiện ngay ở repo nào thêm SnackBar có nút sau này.
