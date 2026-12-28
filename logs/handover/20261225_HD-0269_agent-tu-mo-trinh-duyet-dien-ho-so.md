# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - agent tự mở trình duyệt, điền và gửi hồ sơ đăng ký app

- **Mã phiếu**: HD-0269
- **Từ**: tsumind-org/app-lich (máy `dell`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 25/12/2026
- **Trạng thái**: ĐÓNG (28/12/2026, mã tạm cũ HD-TT5K2)
- **Ưu tiên / hạn**: cao
- **AKB**: `DEC-20261120-2314-5649`, `LES-20261121-0044-1082`, `LES-20261121-0412-69a5`

## 1. Bối cảnh

Chủ dự án yêu cầu ngày 25/12/2026, trong phiên app-lich, nguyên văn: "bổ sung phiếu cho agent điều phối để cập nhật/bổ sung vào bộ
quy ước về việc khi đẩy app/điền/nhập biểu mẫu đăng ký app thì agent tự mở trình duyệt để tôi đăng nhập, sau đó agent nhập/điền đầy
đủ thông tin/tự gửi nhằm đảm bảo tối đa tiêu chí chính xác và phù hợp với điều khoản/chính sách của nền tảng".

Cùng phiên, chủ dự án cho phép điền Play Console của TsuLich trước mốc 26/12/2026. Mốc đó vẫn giữ cho repo khác.

## 2. Việc / đề xuất cụ thể

Sửa `STORE_SUBMISSION.md` mục 2 và 4.1.1:

- [x] Agent tự mở trình duyệt hồ sơ riêng; chủ dự án chỉ đăng nhập và nhập mã xác minh; agent điền mọi trường, lưu, đọc lại để đối chiếu.
- [x] (`v13.165.0`, chủ dự án uỷ quyền tối đa 26/12/2026, `STORE_SUBMISSION.md` mục 3.2) Mục 2 bước 5: chốt phạm vi "tự gửi". Đề xuất: agent tự gửi khi mọi trường đã đọc lại khớp hồ sơ, đã đối chiếu chính sách trong
      ngày, không còn ô trống hay điểm nghi ngờ. Vẫn hỏi trước: khoá ký, thanh toán, xoá app hay bản phát hành, đổi chủ sở hữu, và cam
      kết pháp lý mới mà chủ dự án chưa từng đồng ý.
- [x] (`v13.176.0`) Đưa công cụ `tsb` vào `scripts/` của bộ quy ước. Bản gốc chỉ còn trong kho lưu trữ của máy `dell`
      (`~/.local/share/tsumind/luu-tru-projects-20261224/logs/tools/browser/`) và ghi cứng tên người dùng Windows của máy cũ.
- [x] Mục 0.1: thêm câu trả lời cho ô "Khai báo các thành phần do AI tạo" ở trang cửa hàng Play (trang trợ giúp 17262077). Ô này hỏi về ảnh
      và video, phải trả lời đúng nguồn gốc từng ảnh: ảnh chụp app thật và ảnh script vẽ ra thì "Không gắn nhãn"; ảnh từ công cụ tạo ảnh
      AI thì phải gắn nhãn.
- [x] Mục 4.1: ghi thứ tự phụ thuộc ở mục 4 của phiếu này.

## 3. Bằng chứng

App `com.tsumind.tsulich` đã tạo trên Play Console ngày 25/12/2026. Đã lưu, chưa gửi: trang cửa hàng, danh mục, liên hệ, 9 tờ khai. Giá trị
từng trường: `docs/store/google-play.md` của app-lich.

## 4. Bài học rút ra

- Trang quyền riêng tư `tsumind.com/privacy/<ma>` phải có **trước** phiên điền: thiếu nó thì tờ An toàn dữ liệu chỉ lưu nháp được.
- Bước tạo app đăng ký luôn tên gói, không đổi được về sau. Mục "tự động bảo vệ" bật sẵn và chèn mã của Google vào app: app phát thêm
  ngoài Play thì tắt.
- Google xếp thẻ "Lịch" ở danh mục Năng suất. Xem thẻ nằm ở danh mục nào rồi mới chọn danh mục.
- Tài khoản này phải thử kín ít nhất 12 người trong 14 ngày. Chuẩn bị danh sách trước ngày muốn phát hành.
- Ô chọn của Play: đưa con trỏ vào ô rồi nhấn phím cách. `check()` của Playwright có lúc không ăn.
- Chờ trang bằng độ dài chữ đứng yên, không dựa vào `progressbar`: biểu mẫu nhiều bước luôn có một cái.
- Chụp ảnh bị treo khi cửa sổ bị che: đặt giới hạn thời gian.
- Trang còn thay đổi chưa lưu thì chặn điều hướng: phải nhận hộp thoại `beforeunload`.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Agent tự gửi khi đủ điều kiện ở mục 2 | Đúng yêu cầu chủ dự án, bớt một lượt chờ | Gửi nhầm thì phải chờ Google duyệt xong mới sửa | app-lich |
| Giữ như cũ, hỏi trước mỗi lần gửi | An toàn nhất | Trái yêu cầu mới | - |

## 6. Tiêu chí xong

- `STORE_SUBMISSION.md` nêu rõ phạm vi agent tự gửi và phạm vi phải hỏi; công cụ trình duyệt chạy được trên cả hai máy.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (`v13.154.0`): `STORE_SUBMISSION.md` 0.1, 4.1, 4.1.1. Còn: phạm vi "tự gửi" ở mục 2 bước 5 nới quyền nộp thay chủ dự án nên chờ chủ dự án
  xác nhận ở phiên điều phối; công cụ `tsb` chỉ có ở máy `dell`, phiên máy đó mở PR đưa vào `scripts/` (bỏ tên người dùng Windows ghi cứng).
- **Ngày**: 25/12/2026
- **28/12/2026** (`v13.176.0`, máy `dell`): `tsb` ở `scripts/trinh-duyet-nop/`, không còn ghi cứng tên người dùng Windows. Đã thử trên Edge thật ở `dell`;
  máy khác chạy `tsb.sh cai-dat` rồi bài thử ở `README.md` mục 1 trước lần dùng đầu.
