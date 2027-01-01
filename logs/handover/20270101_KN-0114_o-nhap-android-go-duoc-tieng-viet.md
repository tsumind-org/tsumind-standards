# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Ô nhập trên Android phải gõ được tiếng Việt có dấu

- **Mã phiếu**: KN-0114
- **Từ**: TsuGameLabs/tsumind-game-kit (máy `lm`) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối, máy `dell`)
- **Thời điểm**: 01/01/2027
- **Trạng thái**: ĐÓNG (01/01/2027, `dell`)
- **Ưu tiên / hạn**: cao

## 1. Bối cảnh

Chủ dự án cài Luyện Gõ Phím 1.2.0 trên Android và không gõ được dấu. Lỗi có từ bản 1.0.0 (25/12/2026), qua mọi cổng vì test giao diện
của Flutter đưa thẳng chữ vào ô, không đi qua bàn phím. Mục "thử Gboard / Laban Key trên máy thật" của dự án bị hoãn sang bản sau.

## 2. Việc / đề xuất cụ thể

- [x] **`DESIGN_SYSTEM.md` hoặc phụ lục về ô nhập**: mọi ô nhận tiếng Việt trong app Android `MUST NOT` khai kiểu mật khẩu hiện chữ.
      Với Flutter là không dùng `enableSuggestions: false` và `TextInputType.visiblePassword`; muốn tắt tự sửa từ thì dùng `autocorrect: false`.
      Ô thật sự không cần tiếng Việt (mật khẩu, mã) được miễn, ghi lý do cạnh dòng mã.
- [x] **`TESTING_QUALITY.md`**: app có ô nhập tiếng Việt `MUST` thử bằng ít nhất hai bàn phím thật, Telex và VNI, trên điện thoại thật TRƯỚC lần
      phát hành đầu. Hiện yêu cầu hai bộ gõ chỉ có ở `RICH_TEXT_EDITOR.md` mục 2.3, không áp cho app di động.
- [x] **Test tự động**: khoá cấu hình ô nhập gửi xuống nền tảng (`testTextInput.setClientArgs` ở Flutter).
- [x] **Chuẩn hoá Unicode**: nơi so khớp hoặc đếm ký tự tiếng Việt `MUST` đưa về dạng dựng sẵn (NFC) trước.
- [x] **Cổng chung**: cân nhắc đưa phép kiểm ở mục 3 vào cổng quy ước cho mọi repo Flutter.
- [x] Nhờ rà các repo không có trên máy `lm`. `tsumind-org/tsuscan` có dùng ở `apps/app/lib/src/features/settings/backup_flow.dart:303,306`;
      có vẻ là ô mật khẩu sao lưu nên hợp lệ, nhờ phiên của repo đó xác nhận.

## 3. Bằng chứng

- `io.flutter.plugin.editing.TextInputPlugin.inputTypeFromTextInputType` (engine `9512202`, đọc bằng `javap`): khi `enableSuggestions` là
  `false`, engine thêm `524288` (`TYPE_TEXT_FLAG_NO_SUGGESTIONS`) và `144` (`TYPE_TEXT_VARIATION_VISIBLE_PASSWORD`) vào loại ô nhập.
- Bàn phím tiếng Việt thường tắt Telex/VNI ở ô kiểu mật khẩu. Đây là suy luận khớp với lỗi chủ dự án báo; máy có Laban Key 26.09.01.
- Bản sửa: `TsuGameLabs/tsumind-luyen-go-phim` PR #66 (bản 1.2.1), test khoá cấu hình ở cả 6 loại bài.
- Cổng kiểm cho repo trò chơi: `TsuGameLabs/tsumind-game-kit`, `khung/tools/kiem-tra.mjs` nhóm 9.
- **Chưa làm**: thử bản sửa với bàn phím thật trên điện thoại.

## 4. Bài học rút ra

- Cờ nghe như "tắt gợi ý" có thể đổi hẳn loại ô ở tầng nền tảng. Đọc giá trị cuối cùng mà hệ điều hành nhận, không đọc tên cờ.
- Test giả lập nhập chữ không chứng minh được bàn phím hoạt động. Chức năng chính là gõ thì phải thử bằng bàn phím thật.

## 5. Phương án và lý do

Không phải phiếu `XD`.

## 6. Tiêu chí xong

- Bộ quy ước có quy tắc ô nhập Android, yêu cầu thử bàn phím thật, và chủ các repo Flutter khác đã được báo.

## Kết quả (phiên điều phối, máy `dell`, 01/01/2027)

- Quy tắc ô nhập, chuẩn hoá NFC, thử Telex và VNI bằng bàn phím thật, test `setClientArgs`: vào bộ quy ước `v13.191.0` (`DESIGN_SYSTEM.md` mục 5.2, `TESTING_QUALITY.md` mục 5).
- Cổng chung cho repo Flutter: đã cân nhắc, chưa làm ở bản này; khi làm thì lấy mẫu từ nhóm 9 của `khung/tools/kiem-tra.mjs`.
- Đã rà mã trên `dell`: các ô còn dùng `enableSuggestions: false` ở Quản lý thu chi, TsuScan (`backup_flow.dart:303,306`) và Tmy LINK đều là ô mật khẩu, mã hoặc từ khôi phục.
  Chưa kiểm 24 từ khôi phục của Quản lý thu chi có phải từ tiếng Việt có dấu không.
