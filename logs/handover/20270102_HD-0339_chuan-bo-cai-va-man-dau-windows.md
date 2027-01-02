# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Chuẩn bộ cài và màn đầu phần mềm Windows, đăng ký repo tsumind-kiem-dinh

- **Mã phiếu**: HD-0339
- **Loại**: HD (đổi hợp đồng dùng chung)
- **Từ**: `tsumind-org/tsumind-kiem-dinh` - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 13:15 02/01/2027
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa
- **Phiếu liên quan**: ADR-0033, HD-0141 và các phiếu cùng loạt

## 1. Bối cảnh

Ngày 02/01/2027 chủ dự án đồng ý lập repo riêng tư `tsumind-org/tsumind-kiem-dinh` để thử app và phần mềm như người dùng, rồi gửi phiếu cho
repo sở hữu. Chủ dự án cũng yêu cầu bộ cài và phần mềm Windows sau khi cài phải đơn giản, sạch, tối giản, ưu tiên bố cục kiểu phần mềm
diệt virus Kaspersky, và không dùng dáng mẫu do AI sinh.

Kiểm định đã cài thử bản công khai của 8 phần mềm trên máy Windows sạch. Cùng một nhóm lỗi lặp lại ở nhiều repo, nên sửa ở chuẩn chung
rẻ hơn sửa từng nơi.

## 2. Việc cụ thể (đề xuất)

- [ ] **Đăng ký repo** `tsumind-kiem-dinh` (không phát hành cho người dùng, mức dữ liệu D0, giữ bởi `lm`) vào danh mục và bản đồ dự án.
- [ ] **Chuẩn bộ cài** (`PACKAGING.md` 3.2): tối đa 3 lần bấm từ mở tệp tới khi thấy cửa sổ phần mềm; lựa chọn nâng cao nằm trong "Tuỳ chọn";
      cấm ảnh mặc định của Inno Setup/NSIS; ô "Mở <phần mềm>" ở màn cuối phải làm hiện một cửa sổ dùng được; lối tắt phải mở được trên
      Windows mới cài.
- [ ] **Bộ cài mẫu dùng chung** trong `templates/`: lấy `src/TsuFiles.Setup` làm gốc (một lần bấm, tiến độ thật), bỏ nền loang màu; kèm khuôn
      Inno Setup và khuôn NSIS cho Tauri đã có ảnh, phông `Segoe UI`, chuỗi tiếng Việt.
- [ ] **Chuẩn màn đầu** (`DESIGN_SYSTEM.md` 5.1): cột trái 4-6 mục, màn đầu có một câu trạng thái và một nút chính, chi tiết sau một lần bấm.
- [ ] **Cần chốt**: mục 5.1 đang yêu cầu nút gradient, bóng mềm, kính nhẹ (chủ dự án chọn 10/12/2026). Yêu cầu ngày 02/01/2027 nghiêng về nền
      phẳng, nút một màu. Hai bên lệch nhau nên đề nghị phiên điều phối hỏi lại chủ dự án kèm mẫu so sánh trước khi đổi ADR-0033.
      Trong lúc chờ, kiểm định không báo lỗi sản phẩm vì làm đúng 5.1.
- [ ] **Cổng CI tuỳ chọn**: bắt tệp `.iss` thiếu `WizardImageFile`, thiếu `UninstallDisplayName`.

## 3. Bằng chứng

| Phần mềm (bản công khai) | Bộ cài | Ảnh mặc định của công cụ | Sau màn cuối |
| --- | --- | --- | --- |
| TsuFiles 26.12.3101 | 1 lần bấm, tiếng Việt | không | mở được, hộp thoại chắn màn đầu |
| Luyện Gõ Phím 1.3.0 | 3 màn, tiếng Việt | có | mở được |
| TsuTramon 26.12.2403 | 5 màn, giấy phép tiếng Anh | có | chỉ thấy thanh nhỏ |
| Lotus Share 26.12.2701 | 7 bước | có | giao diện tiếng Anh |
| Tsu Guard 26.12.2701 | 5 màn | không | không hiện cửa sổ nào |
| TsuCwico 26.11.1002 | tiếng Anh, tên cũ | không | mở được |
| TsuSwico 26.11.2201 | tiếng Anh, 7 bước | không | cửa sổ dòng lệnh tắt ngay |
| TsuDisk 26.12.3101 | không có bộ cài | - | mở được |

- Cả 8 tệp chưa có chữ ký Authenticode, đã biết là việc chờ chứng chỉ.
- Ảnh: repo `tsumind-kiem-dinh`, workflow "Giao diện Windows", lượt 53256987566, 53257983746, 53257980007.
- Từng repo đã nhận phiếu `LO` riêng cho phần của mình (`LO-0131` trở đi, chủ đề `kiem-dinh-giao-dien-windows`).

## 4. Bài học rút ra

- Kiểm "cài xong" chưa đủ: 4 trên 7 bộ cài xong việc nhưng người dùng gặp trục trặc ngay sau màn cuối.

## 6. Tiêu chí xong

- Repo kiểm định có trong danh mục; chuẩn bộ cài và màn đầu có số phiên bản để repo con đồng bộ; điểm lệch với ADR-0033 được chủ dự án chốt.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
