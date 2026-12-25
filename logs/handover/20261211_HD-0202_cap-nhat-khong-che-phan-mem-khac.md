# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - yêu cầu cập nhật chỉ khoá giao diện sản phẩm, không che phần mềm khác

- **Mã phiếu**: HD-0202
- **Từ**: tsumind-org/tsufiles (phiên TsuFiles) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 11/12/2026
- **Trạng thái**: ĐÓNG (25/12/2026)
- **Ưu tiên / hạn**: cao - mọi sản phẩm đang có modal khoá toàn màn hình gây hại người dùng
- **AKB**: không

## 1. Bối cảnh

Chủ dự án (11/12/2026) báo: khi sản phẩm có bản mới, modal khoá của `APP_INTEGRITY.md` mục 2.2 ("Toàn màn, không đóng được")
che toàn màn hình, người dùng không dùng được cả giao diện lẫn các phần mềm khác. TsuFiles cài đúng chữ của mục 2.2: cửa sổ
phóng to + luôn trên cùng + không thu nhỏ + chặn X/Alt+F4/Esc. Chữ "Toàn màn" trong quy ước là nguyên nhân gốc; mọi sản phẩm
làm theo quy ước đều mắc cùng lỗi.

## 2. Việc / đề xuất cụ thể

- [x] Sửa `APP_INTEGRITY.md` mục 2.2 (và 2.6, ACCESSIBILITY nếu nhắc modal) thay "Toàn màn, không đóng được" bằng nguyên tắc `MUST`:
  1. Modal/thông báo yêu cầu cập nhật CHỈ khoá vùng giao diện của chính sản phẩm (chặn thao tác với cửa sổ/màn của sản phẩm,
     bẫy focus trong sản phẩm), KHÔNG hiện/che khuất phần mềm khác: desktop không phóng to toàn màn, không luôn-trên-cùng
     (`Topmost`) so với cửa sổ ứng dụng khác, không chiếm toàn bộ màn hình, không chặn chuyển cửa sổ; di động dùng màn
     hình/sheet trong app, không overlay hệ thống đè lên app khác; web chỉ phủ trang của mình.
  2. KHÔNG ngăn người dùng đóng hoặc ẩn sản phẩm: thu nhỏ được; nút X/Alt+F4/Back chỉ ẩn modal vào khay/nền (mở lại từ khay
     hoặc lần chạy thứ hai), "Thoát" ở khay đóng hẳn; hệ điều hành tắt máy/đóng app thì đóng thật.
  3. Vẫn nguyên: sản phẩm bản cũ không dùng được chức năng cho tới khi cập nhật (dừng dịch vụ nền, ẩn cửa sổ khác của sản phẩm),
     nội dung nguyên văn và hai nút, đọc được bằng trình đọc màn hình.
- [x] Thêm kiểm vào cổng `check-install-update.sh` (mục 8.1) / bản kê test (mục 6): modal không `Topmost`, không phóng to
  toàn màn, `CanMinimize` đúng, X ẩn chứ không bị chặn - mẫu test ở `tests/TsuFiles.App.Tests/VersionGateModalTests.cs` (TsuFiles).
- [x] Phát hành bộ quy ước mới và gửi phiếu `HD` tới mọi repo có modal khoá (tsulink, tsutmylink, lotus-share, tsucontact,
  tsuswico, tsucwico, tsutramon, sound-db...) kiểm và sửa; Android: dùng In-App Updates `IMMEDIATE`/màn trong app, không overlay.
- [x] Bản `docs/vi/CAP-NHAT-BAT-BUOC.md` các repo sửa cùng chữ.

## 3. Bằng chứng

- TsuFiles trước sửa: `src/TsuFiles.App/Services/ForcedUpdateService.cs` `ShowDialog` (`WindowState.Maximized`, `Topmost = true`,
  `CanMinimize = false`, `Closing` huỷ mọi lần đóng, chặn Esc/Alt+F4).
- TsuFiles sau sửa: cửa sổ 640x420 giữa màn hình, không Topmost, thu nhỏ được, X ẩn vào khay; test
  `An_older_build_sees_the_lock_modal_with_the_two_standard_buttons` đã đổi theo (PR của TsuFiles, đã gộp khi phiếu này gửi).

## 4. Bài học rút ra

- Quy ước ghi "toàn màn/luôn trên cùng" biến thành lỗi trải nghiệm ở mọi sản phẩm cùng lúc. Chữ "khoá" phải gắn với phạm vi
  (khoá sản phẩm, không khoá máy người dùng); luôn để lối ra (thu nhỏ/ẩn/thoát) cho người dùng.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng (phiếu HD).

## 6. Tiêu chí xong

- Quy ước phát hành bản mới có nguyên tắc `MUST` trên; cổng kiểm có mục tương ứng; phiếu `HD` đã gửi mọi repo có modal khoá.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `APP_INTEGRITY.md` v2.8.0 (v13.88.0). Cổng `check-install-update.sh` chưa kiểm modal (không phân tích tĩnh được tin cậy); thay bằng test bắt buộc mục 6.
- **Ngày**:
- **Ghi chú cho phiên gửi**:
- 25/12/2026: quét `main` 12 repo có cổng cập nhật, không màn khoá nào luôn trên cùng, phóng to toàn màn hay phủ hệ thống. Chỗ cuối là `tsudisk`, sửa ở #158 kèm ca E2E. Cổng
  không kiểm tĩnh việc này; `APP_INTEGRITY.md` mục 6 đòi test ở từng repo.
