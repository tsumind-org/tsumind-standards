# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Rà soát nguyên tắc bắt buộc cập nhật và chặn dùng khi bị can thiệp

- **Mã phiếu**: HD-0261
- **Từ**: `tsumind-org/lotus-share` - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 21:30 24/12/2026
- **Trạng thái**: ĐANG XỬ LÝ - phần bắt buộc cập nhật xong ở `v13.151.0`; phần chặn can thiệp đã chốt phương án B của ADR-0056 (01/01/2027), còn chờ mô-đun chung (PLAN Q16)
- **Ưu tiên / hạn**: cao - chủ dự án yêu cầu trực tiếp 24/12/2026, không nêu ngày hạn
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu (nguyên văn, trong phiên lotus-share 24/12/2026):

> bổ sung phiếu cho agent của phiên điều phối thực hiện rà soát/kiểm tra bộ quy ước hệ sinh thái TsuMIND đã có đầy đủ nguyên tắc bắt buộc mọi
> lập trình viên/agent trong suốt quá trình xây dựng và phát triển sản phẩm/dự án/project/phần mềm/tool/app phải tuân thủ tuyệt đối nguyên tắc
> xây dựng hoàn thiện cơ chế/cấu hình bắt buộc cập nhật phần mềm/tool/app khi có phiên bản mới đã phát hành hay chưa (bao gồm nguyên tắc khi
> phần mềm/tool/app có dấu hiệu chỉnh sửa/can thiệp hoặc thiết bị sử dụng công cụ/nền tảng thứ ba hoặc bật chế độ nhà phát triển thì phần
> mềm/tool/app sẽ cấm/chặn tuyệt đối việc mở/sử dụng phần mềm/tool/app)

Phiên lotus-share đọc nhanh `docs/APP_INTEGRITY.md` v2.15.0 để phiếu có điểm bắt đầu; đây không phải kết quả rà đầy đủ.

| Yêu cầu | Chuẩn hiện hành | Nhận xét |
| --- | --- | --- |
| Có bản mới ⇒ bắt buộc cập nhật | Có: I2 "khoá ngay, không nút bỏ qua", mục 2.2, 2.7, 6, 8.1 | Chuẩn đủ chữ, nhưng cổng không bắt được app vẫn có "Để sau" (mục 3) |
| App bị sửa ⇒ chặn dùng | Một phần: mục 2.3 modal "Phiên bản không chính thức" (Android, Windows) | Cần xác nhận modal này có khoá hẳn việc dùng không; Linux và Windows chưa ký Authenticode đang `na` |
| Có công cụ/nền tảng thứ ba (root, Frida/Xposed, giả lập, trình gỡ lỗi) ⇒ chặn | **Ngược lại**: mục 3 (lịch sử) "`MUST NOT` làm treo/thoát app"; mục 0.1 "`MUST NOT` hiểu thành DRM/anti-debug/RASP"; 2.3 "không chống gỡ lỗi" | Mâu thuẫn trực tiếp với yêu cầu |
| Bật chế độ nhà phát triển ⇒ chặn | **Chưa có** quy tắc nào | Khoảng trống |

## 2. Việc / đề xuất cụ thể

- [ ] Rà toàn bộ quy ước (`APP_INTEGRITY`, `PRODUCT_POLICY`, `SECURITY_BASELINE`, `AGENT_PROTOCOL`, mẫu `AGENTS.md`, cổng CI) theo 4 dòng bảng trên; trả lời
      từng dòng "đủ / thiếu / mâu thuẫn" kèm mục.
- [ ] Bắt buộc cập nhật: thêm cổng bắt app còn đường bỏ qua khi có bản mới (vd. trường khai + test "có bản mới, chưa dưới mức tối thiểu ⇒ khoá, không có nút
      bỏ qua" trong `app-integrity.json`), vì khai `update_gate.test` hiện không chứng minh điều đó.
- [ ] Dấu hiệu can thiệp, công cụ thứ ba, chế độ nhà phát triển: soạn ADR thay phần mâu thuẫn, trình **chủ dự án chốt** các điểm dưới rồi mới đổi chuẩn. Tới khi
      ADR được duyệt, repo sản phẩm giữ chuẩn hiện hành, không tự thêm mã chặn.
  - Chế độ nhà phát triển trên Android đọc được cục bộ, không cần mạng, nhưng nhiều người dùng bình thường bật nó, và chính việc thử máy bằng USB của hệ cũng cần
    nó. Cần chốt: chặn hẳn hay cảnh báo, có ngoại lệ cho bản dựng thử không.
  - "Công cụ/nền tảng thứ ba" cần danh sách đóng theo từng nền tảng. Trên Windows/Linux trình gỡ lỗi và quyền quản trị là bình thường; chặn rộng dễ khoá nhầm.
  - Giới hạn phải nói thật (mục 0): kiểm trong app luôn vượt được bởi người đã sửa app; không hứa "tuyệt đối".
  - Giữ các rào hiện có: không gửi dữ liệu thiết bị đi (ADR-0008), không SDK bên thứ ba có mạng (I5), không kỹ thuật khiến antivirus coi là mã độc (I7), luôn có Xuất
    dữ liệu khi khoá (I6).
  - Chính sách cửa hàng và khả năng tiếp cận: kiểm tra trước khi đưa thành `MUST`.
- [ ] Sau khi chốt: phiếu con cho mọi repo có sản phẩm phát hành, kèm hạn và cổng.
- [ ] Ghi kết quả vào phiếu này và báo chủ dự án.

## 3. Bằng chứng

- Lotus Share: `app-integrity.json` khai đủ và qua cổng 8.1, nhưng `app/lib/widget/dialogs/update_dialog.dart` trên `main` vẫn cho "Để sau" khi bản đang dùng chưa dưới
  mức tối thiểu, trái I2. Đang sửa ở tsumind-org/lotus-share#232 (chưa gộp lúc viết phiếu; đã gộp khi kiểm lại 25/12/2026). Repo này cũng chưa đọc bản kê chung có chữ ký và chưa kiểm lại định kỳ.
- Đọc `app-integrity.json` trong `~/projects` trên máy này 24/12/2026 (chỉ xem tệp khai, chưa đọc mã; bản trên máy có thể cũ hơn GitHub):

| Repo | Test bản cũ | Test bản không chính thức | Ngày thử máy thật |
| --- | --- | --- | --- |
| `tsumind-org/lotus-share` | có | có | trống |
| `tsumind-org/sound-db` | trống | trống | trống |
| `tsumind-org/tsucwico` | có | trống | trống |
| `tsumind-org/tsufiles` | có | `na` | có |
| `tsumind-org/tsuguard` | có | `na` | trống |
| `tsumind-org/tsuscan` | có | trống | trống |
| `TsuTmyLINK/tsutmylink` | có | có | có |

- Có workflow tên phát hành nhưng không thấy `app-integrity.json`: `qulythuchi`, `tsucontact`, `tsudisk`, `tsuswico`, `tsutramon` (đều trong `tsumind-org`). Cần kiểm từng repo có
  thuộc phạm vi không.

## 4. Bài học rút ra

- Tệp khai và đường dẫn test có thật chưa chứng minh hành vi đúng chuẩn: cổng nên đòi test nêu đúng tình huống của luật.
- Khi chỉ đạo của chủ dự án trái một `MUST NOT` hiện hành thì ghi mâu thuẫn và đưa ADR cho chủ dự án chốt, không để từng repo tự diễn giải.

## 5. Kết quả (bên nhận điền)

Rà 25/12/2026, `v13.151.0`:

| Yêu cầu | Kết luận | Xử lý |
| --- | --- | --- |
| Có bản mới ⇒ bắt buộc cập nhật | Đủ chữ, **thiếu cổng** | `APP_INTEGRITY.md` I2, 2.2 nêu rõ cấm "Để sau"; luật I đòi đúng ca test (`no_skip_test`), hạn 01/03/2027 |
| App bị sửa ⇒ chặn dùng | Có modal, **chưa nói rõ khoá** | Mục 2.3: khoá như mục 2.2 |
| Công cụ thứ ba ⇒ chặn | **Mâu thuẫn** với mục 0.1, 3 | ADR-0056, đã chốt phương án B |
| Chế độ nhà phát triển ⇒ chặn | **Không làm được**: Android luôn trả 0 cho app bên thứ ba | Ghi nguồn ở ADR-0056 mục 2. Nhận định "đọc được cục bộ" ở mục 2 của phiếu này không còn đúng |

- Đo mã trên `main`: `lotus-share` đã sửa; `app-la-ban` còn nút "Để sau" (`packages/app_shell/lib/src/cap_nhat.dart`), gửi phiếu riêng.
- Chưa có `app-integrity.json`: `app-la-ban`, `qulythuchi`, `tsucontact`, `tsudisk`, `tsulink`. `sound-db`, `tsuswico` có tệp mà thiếu `update_gate.test`.
- Không gửi phiếu con hàng loạt: repo nhận luật I qua lần đồng bộ quy ước, cổng tự nhắc.
