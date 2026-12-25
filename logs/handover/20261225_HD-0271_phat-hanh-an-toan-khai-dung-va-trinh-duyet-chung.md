# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Phát hành an toàn, khai đúng, và một trình duyệt chung cho agent

- **Mã phiếu**: HD-0271
- **Từ**: tsumind-org/app-lich (máy `dell`) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 25/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao
- **AKB**: LES-20261225-1039-a72c

## 1. Bối cảnh

Chủ dự án yêu cầu ngày 25/12/2026, gồm hai phần:

- **A. Đã giao đưa vào bộ quy ước**: mọi lập trình viên và agent, khi xây dựng, phát hành hay cập nhật phần mềm lên bất kỳ kho, nhà cung cấp hay nền
  tảng nào, bắt buộc giữ an toàn thông tin, bảo mật dữ liệu và khai chính xác mọi biểu mẫu, với mục tiêu mọi bản gửi đi đều được duyệt.
- **B. Đang thảo luận, `MUST NOT` áp trước khi chủ dự án chốt**: chủ dự án đăng nhập một lần vào Edge trên máy, agent của các dự án dùng lại phiên đó. Lý do:
  agent trên `TSUMIND-DEV` mỗi lần lại mở một trình duyệt Chrome riêng, phải đăng nhập lại, khó quản lý.

`STORE_SUBMISSION.md` đã có quy trình, nhưng mục 1 và 3 viết cho phiên nộp cửa hàng. Chưa có cổng nào chặn bản gửi khi hồ sơ lệch với mã.

## 2. Việc / đề xuất cụ thể

### Phần A - quy tắc bắt buộc

- [ ] `STORE_SUBMISSION.md`: thêm mục "Điều kiện được gửi", áp cho **mọi** kênh (Google Play, Microsoft Store, winget, Scoop, GitHub Releases, cổng báo
      nhầm antivirus, chứng nhận) và cho cả bản cập nhật. Thiếu một điều thì `MUST NOT` gửi:
  1. Mỗi câu khai có nguồn: tệp và dòng mã, manifest của **đúng gói sắp gửi**, hoặc trang công khai. Không có nguồn thì dừng, không đoán.
  2. Đã đọc trang chính sách chính thức của mục đó trong phiên này, có ghi ngày.
  3. Lưu xong tải lại trang và đọc lại từng giá trị; trang tổng quan không còn lỗi. Còn cảnh báo thì ghi lý do chấp nhận.
  4. Gói đúng bản: mã băm khớp bản workflow đã ký, vân tay chứng thư khớp tệp ghim, đúng tên gói và phiên bản.
  5. Chính sách quyền riêng tư trả 200, nội dung khớp tờ khai dữ liệu và khớp mã.
  6. Không có bí mật trong gói, ảnh, ghi chú, nhật ký; không có dữ liệu cá nhân ngoài phần nền tảng bắt buộc khai.
  7. Bản cập nhật đổi quyền, đường mạng, SDK hay dữ liệu thì sửa tờ khai **cùng lượt** gửi bản.
- [ ] Giữ mục 0 "Nói thật": mục tiêu là được duyệt mọi lần, thước đo là **không còn lý do từ chối nào đã biết**. `MUST NOT` ghi "bảo đảm duyệt 100%" và
      `MUST NOT` khai lệch sự thật để dễ được duyệt.
- [ ] Bị từ chối hoặc phát hiện khai sai: sửa ngay, chép nguyên văn lý do, ghi AKB, gửi phiếu `KN` để mọi repo tránh. Khai sai đã công khai thì báo
      chủ dự án trong ngày.
- [ ] Cổng máy kiểm (đề xuất `scripts/check-store-declarations.sh`, chạy trong CI và trước bước ký): so `docs/store/*.md` với `IDENTITY.md`, quyền trong
      manifest của gói, `network-egress.json`; bắt ô trống, giới hạn ký tự, URL không trả 200, ngày đối chiếu chính sách quá hạn. Quy tắc chỉ
      viết trong tài liệu thì vẫn bị bỏ sót.
- [ ] Bản cập nhật định kỳ ưu tiên đi bằng **API của nền tảng** trong CI (Google Play Developer API, winget, Scoop), trình duyệt chỉ cho phần API không làm
      được: tạo app, lần tải gói đầu tiên, tuyên bố pháp lý. Quyền của tài khoản dịch vụ hẹp nhất, theo `SECURITY_BASELINE.md` mục 12.6.

### Phần B - trình duyệt chung (chờ chủ dự án chốt)

- [ ] Sửa mâu thuẫn hiện có, là nguyên nhân mỗi nơi mở một trình duyệt: `CERTIFICATION.md` chỉ dẫn dùng Chromium của Playwright qua WSLg, còn
      `STORE_SUBMISSION.md` mục 2 chỉ dẫn Edge hồ sơ riêng.
- [ ] Nếu chủ dự án chọn phương án 2 ở mục 5, sửa `SECURITY_BASELINE.md` mục 12.14 điểm 3 (đang buộc xoá hồ sơ sau mỗi lần nộp), kèm các điều kiện:
  1. Mỗi máy đúng một "Edge của agent": thư mục riêng, shortcut riêng, tên và màu nhận ra ngay. Không dùng Chromium của Playwright, không dùng hồ sơ cá nhân.
  2. Chỉ đăng nhập **tài khoản dành cho agent**, quyền hẹp nhất, có ngày hết hạn. `MUST NOT` đăng nhập tài khoản chủ sở hữu, email chính, ngân hàng,
     mạng xã hội, kho mật khẩu, tài khoản duyệt (`nguyentrangtinhsu`).
  3. Không lưu mật khẩu, không bật đồng bộ, không cài tiện ích trong hồ sơ này.
  4. Cổng gỡ lỗi chỉ nghe `127.0.0.1` và chỉ mở trong lúc làm việc; xong việc thì đóng trình duyệt. Mỗi lúc một phiên giữ khoá lượt.
  5. Danh sách tên miền được vào; nút gửi duyệt, xoá, thanh toán bị chặn mặc định; ghi nhật ký từng lượt.
  6. Rà mỗi 30 ngày: đăng xuất nơi không dùng. Nghi lộ thì đăng xuất mọi phiên của tài khoản agent.
- [ ] Đưa công cụ `tsb` vào `scripts/` (việc còn lại của `HD-0269`) để hai máy dùng cùng một cách mở. Phiên máy `dell` mở PR riêng.

## 3. Bằng chứng

- Từ Chrome 136, cờ `--remote-debugging-port` không có tác dụng với thư mục dữ liệu mặc định, để chống đánh cắp cookie:
  <https://developer.chrome.com/blog/remote-debugging-port>. Mục 12.14 điểm 3 đã ghi điều này cho trình duyệt nhân Chromium.
- Tiện ích Claude in Chrome có hỗ trợ Edge và dùng chung phiên đăng nhập, nhưng **không hỗ trợ WSL**, và mỗi lần tải lên tối đa 10 MB:
  <https://code.claude.com/docs/en/chrome>. Gói `.aab` của TsuLich nặng 60 MB.
- `KN-0076` đo trên Edge 159: hồ sơ ở thư mục riêng lưu cookie dạng `v10`, bảo vệ yếu hơn `v20`. Đây là lý do phải dùng tài khoản quyền hẹp.
- Play Console cho mời người dùng với quyền theo từng app và đặt ngày hết hạn, tách riêng quyền "phát hành lên kênh thử" với "phát hành công khai":
  <https://support.google.com/googleplay/android-developer/answer/9844686>.
- API của Google Play chỉ sửa được app đã có ít nhất một gói tải lên qua Play Console: <https://developers.google.com/android-publisher/edits>.
- Lượt thật ngày 25/12/2026: hồ sơ TsuLich điền xong trong một phiên, chủ dự án đăng nhập một lần. Chi tiết: `logs/store/google-play.md` của app-lich.

## 4. Bài học rút ra

- Đọc lại sau khi lưu đã bắt được lỗi thật: có lệnh báo xong nhưng tờ khai chưa được lưu.
- Hai tài liệu chỉ hai công cụ khác nhau thì mỗi agent làm một kiểu. Công cụ dùng chung phải có một chỗ mô tả, các tài liệu khác trỏ tới.
- Đăng nhập sẵn tiện nhất cũng là rủi ro lớn nhất: một trang web cài lời dẫn dụ agent sẽ có mọi quyền của tài khoản đang mở. Giảm bằng quyền của tài khoản,
  không chỉ bằng lời dặn agent.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| 1. Agent dùng Edge mặc định, hồ sơ chính của chủ dự án | Không phải đăng nhập thêm | Không mở được cổng điều khiển; tiện ích không chạy với WSL; agent thấy mọi tài khoản của chủ dự án | - |
| 2. Mỗi máy một Edge riêng cho agent, đăng nhập một lần, giữ lại, tài khoản quyền hẹp | Hết cảnh đăng nhập lại; dễ nhận ra; giới hạn thiệt hại | Cookie bảo vệ yếu hơn; phải tạo tài khoản agent và rà định kỳ | app-lich |
| 3. Như hiện nay: xoá hồ sơ sau mỗi lần nộp | Ít dữ liệu nằm lại nhất | Đăng nhập lại mỗi lần, đúng điều chủ dự án muốn bỏ | - |
| 4. Chỉ dùng API trong CI | Không cần trình duyệt, quyền hẹp, có nhật ký | Không làm được bước tạo app và tuyên bố pháp lý | app-lich, dùng kèm phương án 2 |

## 6. Tiêu chí xong

- Phần A nằm trong `STORE_SUBMISSION.md`, có cổng máy kiểm kèm test, và phiếu con gửi các repo có phát hành.
- Phần B: có quyết định của chủ dự án; `CERTIFICATION.md`, `STORE_SUBMISSION.md`, `SECURITY_BASELINE.md` cùng chỉ một cách mở trình duyệt.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
