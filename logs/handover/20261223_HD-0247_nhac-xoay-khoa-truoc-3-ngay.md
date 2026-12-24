# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Chỉ nhắc xoay khoá/token/secret trước 3 ngày hoặc khi có nguy cơ lộ

- **Mã phiếu**: HD-0247

- **Từ**: tsumind (`tsumind-org/tsumind`) - **Đến**: tsumind-standards (phiên điều phối hệ TsuMIND)
- **Thời điểm**: 23/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: cao - mỗi phiên của mọi repo đang tốn ngữ cảnh vì việc này
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu ngày 23/12/2026: mọi lập trình viên/agent "chỉ nhắc nhở yêu cầu cập nhật token/khóa/secret trước 3 ngày hoặc chỉ khi
khóa/token/secret có nguy cơ bị lộ hoặc mất an toàn". Lý do: phiên nào agent cũng nhắc xoay khoá khi chưa cần, tốn ngữ cảnh và loãng nội dung.

## 2. Quy tắc đề xuất

1. Agent `MUST NOT` nhắc, hỏi, đề nghị hay liệt kê việc xoay/gia hạn khoá trong câu trả lời, STATE, phiếu, mô tả PR, trừ hai trường hợp:
   a. **Còn từ 3 ngày trở xuống** tới ngày hết hạn, hoặc đã hết hạn.
   b. **Có nguy cơ lộ hoặc mất an toàn**, nêu được dấu hiệu cụ thể: giá trị xuất hiện ở log, chat, commit, ảnh chụp; cổng quét bí mật báo; thiết bị
      hay tài khoản bị xâm nhập; người giữ khoá rời dự án; nhà cung cấp báo sự cố. Trường hợp này báo NGAY, không chờ.
2. Nhắc MỘT lần mỗi phiên, một dòng: tên khoá, ngày hết hạn, chỗ thay. Không lặp ở các lượt sau hay ở phần tổng kết.
3. Khoá đang làm hỏng việc (401/403, thiếu quyền) là **báo lỗi chặn việc**, không phải nhắc xoay: vẫn báo ngay như `AGENT_PROTOCOL.md` hiện hành.
4. Ngày hết hạn chỉ ghi ở sổ hạn, không chép sang STATE hay phiếu. Khoá không có hạn thật: không nhắc vì lý do "không có hạn"; hạn nhân tạo trong sổ
   cũng theo mốc 3 ngày.
5. Quy tắc này đổi **lúc nhắc**, không đổi chu kỳ xoay tối đa ở `SECURITY_BASELINE.md` 3.3 và không nới quy trình xử lý khi lộ khoá.

## 3. Chỗ cần sửa (đo trên `v13.125.0`)

- [x] `docs/SECURITY_BASELINE.md`, điểm "Sổ hạn (HT1)": "Ngày nhắc = hết hạn - 14 ngày" thành 3 ngày; bỏ vế "hoặc khi token không có hạn".
- [x] `docs/API_ACCESS.md` dòng 29: "hook nhắc trước 14 ngày"; dòng 30, 80, 102, 135: hạn nhân tạo.
- [x] `docs/AGENT_PROTOCOL.md` dòng 687: "sổ hạn nhắc" phải khớp mốc 3 ngày. Thêm quy tắc ở mục 2 vào đây và một dòng ở `AGENTS.md`.
- [x] Hook đầu phiên và `so-han.py`: đổi mốc 14 thành 3. Agent không được sửa hook của máy: soạn sẵn thay đổi, **chủ dự án tự áp**.
- [ ] (từng repo tự dọn khi đồng bộ `v13.139.0`) Dọn các dòng nhắc xoay khoá đang có trong `logs/STATE.md`. Đếm theo mẫu chữ, có thể lẫn dòng không phải lời nhắc: `tsumind` 12, `tsumind-standards` 9,
  `qulythuchi` 4, `app-lich` 3, `tsudisk` 3, `tsufiles` 2; `qlld`, `sumy-wedding`, `tsucwico`, `tsuswico`, `tsutramon` mỗi repo 1.
- [x] **Sổ hạn đang mất**: `~/.local/share/tsumind/so-han.tsv` không có trên máy này. Không có sổ thì mốc 3 ngày không có gì để dựa vào.
  Dựng lại TRƯỚC khi dọn STATE, lấy ngày hạn từ STATE và API chỉ đọc; chỉ siêu dữ liệu, `MUST NOT` ghi giá trị.

## 4. Tiêu chí xong

- Bộ quy ước mới đã phát hành; không còn chỗ nào ghi mốc 14 ngày hay yêu cầu nhắc khoá không có hạn.
- Sổ hạn có lại trên máy và nhắc đúng khi thử với một hạn còn 3 ngày, im lặng khi còn 4 ngày.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**: làm chung với HD-0257 ở `v13.139.0` (`AGENT_PROTOCOL.md` mục 7.5); nơi và tần suất nhắc theo HD-0257. STATE của repo này đã dọn hai dòng nhắc; phần còn lại là nhật ký cũ.
- **Ngày**: 24/12/2026
- **Ghi chú cho phiên gửi**: repo khác dọn dòng nhắc trong STATE của mình khi đồng bộ bản này, `MUST NOT` dọn hộ (tệp của phiên khác).
