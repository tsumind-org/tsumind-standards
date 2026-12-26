# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Phát hành an toàn, khai đúng, và một trình duyệt chung cho agent

- **Mã phiếu**: HD-0271
- **Từ**: tsumind-org/app-lich (máy `dell`) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 25/12/2026
- **Trạng thái**: ĐANG XỬ LÝ
- **Ưu tiên / hạn**: cao
- **AKB**: LES-20261225-1039-a72c

## 1. Bối cảnh

Chủ dự án yêu cầu ngày 25/12/2026, gồm hai phần:

- **A. Đã giao đưa vào bộ quy ước**: mọi lập trình viên và agent, khi xây dựng, phát hành hay cập nhật phần mềm lên bất kỳ kho, nhà cung cấp hay nền
  tảng nào, bắt buộc giữ an toàn thông tin, bảo mật dữ liệu và khai chính xác mọi biểu mẫu, với mục tiêu mọi bản gửi đi đều được duyệt.
- **B. Đã chốt ngày 25/12/2026**: chủ dự án muốn đăng nhập một lần rồi agent của các dự án dùng lại, và uỷ quyền cho agent chọn phương án an toàn nhất, gồm cả
  dùng tài khoản Google riêng cho agent. Phương án chọn: **2 kèm 4** ở mục 5. Lý do có yêu cầu này: agent trên `TSUMIND-DEV` mỗi lần lại mở một trình duyệt Chrome riêng, phải đăng nhập lại, khó quản lý.

`STORE_SUBMISSION.md` đã có quy trình, nhưng mục 1 và 3 viết cho phiên nộp cửa hàng. Chưa có cổng nào chặn bản gửi khi hồ sơ lệch với mã.

## 2. Việc / đề xuất cụ thể

### Phần A - quy tắc bắt buộc

- [x] `STORE_SUBMISSION.md`: thêm mục "Điều kiện được gửi", áp cho **mọi** kênh (Google Play, Microsoft Store, winget, Scoop, GitHub Releases, cổng báo
      nhầm antivirus, chứng nhận) và cho cả bản cập nhật. Thiếu một điều thì `MUST NOT` gửi:
  1. Mỗi câu khai có nguồn: tệp và dòng mã, manifest của **đúng gói sắp gửi**, hoặc trang công khai. Không có nguồn thì dừng, không đoán.
  2. Đã đọc trang chính sách chính thức của mục đó trong phiên này, có ghi ngày.
  3. Lưu xong tải lại trang và đọc lại từng giá trị; trang tổng quan không còn lỗi. Còn cảnh báo thì ghi lý do chấp nhận.
  4. Gói đúng bản: mã băm khớp bản workflow đã ký, vân tay chứng thư khớp tệp ghim, đúng tên gói và phiên bản.
  5. Chính sách quyền riêng tư trả 200, nội dung khớp tờ khai dữ liệu và khớp mã.
  6. Không có bí mật trong gói, ảnh, ghi chú, nhật ký; không có dữ liệu cá nhân ngoài phần nền tảng bắt buộc khai.
  7. Bản cập nhật đổi quyền, đường mạng, SDK hay dữ liệu thì sửa tờ khai **cùng lượt** gửi bản.
- [x] Giữ mục 0 "Nói thật": mục tiêu là được duyệt mọi lần, thước đo là **không còn lý do từ chối nào đã biết**. `MUST NOT` ghi "bảo đảm duyệt 100%" và
      `MUST NOT` khai lệch sự thật để dễ được duyệt.
- [x] Bị từ chối hoặc phát hiện khai sai: sửa ngay, chép nguyên văn lý do, ghi AKB, gửi phiếu `KN` để mọi repo tránh. Khai sai đã công khai thì báo
      chủ dự án trong ngày.
- [~] Cổng máy kiểm (đề xuất `scripts/check-store-declarations.sh`, chạy trong CI và trước bước ký): so `docs/store/*.md` với `IDENTITY.md`, quyền trong
      manifest của gói, `network-egress.json`; bắt ô trống, giới hạn ký tự, URL không trả 200, ngày đối chiếu chính sách quá hạn. Quy tắc chỉ
      viết trong tài liệu thì vẫn bị bỏ sót.
- [x] Bản cập nhật định kỳ ưu tiên đi bằng **API của nền tảng** trong CI (Google Play Developer API, winget, Scoop), trình duyệt chỉ cho phần API không làm
      được: tạo app, lần tải gói đầu tiên, tuyên bố pháp lý. Quyền của tài khoản dịch vụ hẹp nhất, theo `SECURITY_BASELINE.md` mục 12.6.

### Phần B - trình duyệt chung

- [x] Sửa mâu thuẫn hiện có, nhiều khả năng là nguyên nhân mỗi nơi mở một trình duyệt: `CERTIFICATION.md` chỉ dẫn dùng Chromium của Playwright qua WSLg,
      còn `STORE_SUBMISSION.md` mục 2 chỉ dẫn Edge hồ sơ riêng. Phiên máy `TSUMIND-DEV` kiểm lại trên máy đó.
- [x] `SECURITY_BASELINE.md` mục 12.14 điểm 3: cho **giữ** hồ sơ Edge của agent giữa các lần dùng khi đủ mọi điều kiện dưới đây. Thiếu một điều thì vẫn đăng
      xuất và xoá hồ sơ sau mỗi đợt nộp như cũ:
  1. Mỗi máy đúng một "Edge của agent": thư mục riêng, shortcut, tên và màu riêng. Không dùng Chromium của Playwright, không dùng hồ sơ của chủ dự án.
  2. Chỉ đăng nhập **tài khoản dành riêng cho agent**: không phải chủ sở hữu nền tảng nào, không là địa chỉ khôi phục của tài khoản khác, không dùng cho thư cá
     nhân hay GitHub. `MUST NOT` đăng nhập tài khoản chủ sở hữu, ngân hàng, kho mật khẩu, tài khoản duyệt.
  3. Quyền theo từng app và có ngày hết hạn, tối đa 90 ngày. Trên Google Play: phát hành lên kênh thử, quản lý kênh thử và danh sách người thử, quản lý trang cửa
     hàng, quản lý nội dung khai báo. `MUST NOT` cấp quyền quản trị, tài chính, phát hành công khai.
  4. Xác minh hai bước bằng khoá truy cập hoặc ứng dụng xác thực do chủ dự án giữ. Không lưu mật khẩu, không đồng bộ, không cài tiện ích trong hồ sơ.
  5. Ổ chứa hồ sơ đã mã hoá (BitLocker hoặc mã hoá thiết bị), máy có khoá màn hình.
  6. Cổng gỡ lỗi chỉ nghe `127.0.0.1` và chỉ mở trong lúc làm việc; xong việc thì đóng trình duyệt.
  7. Một phiên giữ khoá lượt; danh sách tên miền được vào; nút gửi duyệt, xoá, thanh toán bị chặn mặc định.
  8. Rà mỗi 30 ngày. Nghi lộ thì đăng xuất mọi phiên và gỡ quyền của tài khoản agent.
- [x] Phát hành công khai, xoá, thanh toán, khoá ký, mời người dùng: vẫn do tài khoản chủ sở hữu, chủ dự án xác nhận từng lần.
- [x] Nhật ký mỗi lượt ghi máy, repo và mã phiên Claude để truy vết. Đây là **nhật ký, không phải xác thực**: tiến trình khác trên cùng tài khoản Windows giả được.
- [ ] Lọc IP: bật ở nền tảng có hỗ trợ cho token API. Không mở thêm luật tường lửa cho cổng gỡ lỗi, vì cổng không nghe ra ngoài máy.
- [ ] Thử điều khiển qua `--remote-debugging-pipe` thay cho cổng, để tiến trình khác trên máy không nối vào được. Chưa thử; đạt thì thay điểm 6.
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

- Máy `dell` 25/12/2026: cổng gỡ lỗi chỉ nghe `127.0.0.1`; thư mục hồ sơ chỉ người dùng Windows đó, quản trị viên và hệ thống đọc được.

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
| 3. Như hiện nay: xoá hồ sơ sau mỗi lần nộp | Ít dữ liệu nằm lại nhất | Đăng nhập lại mỗi lần, đúng điều chủ dự án muốn bỏ | dùng khi thiếu điều kiện |
| 4. Chỉ dùng API trong CI | Không cần trình duyệt, quyền hẹp, có nhật ký | Không làm được bước tạo app và tuyên bố pháp lý | app-lich, dùng kèm phương án 2 |

## 6. Tiêu chí xong

- Phần A nằm trong `STORE_SUBMISSION.md`, có cổng máy kiểm kèm test, và phiếu con gửi các repo có phát hành.
- Phần B: `CERTIFICATION.md`, `STORE_SUBMISSION.md`, `SECURITY_BASELINE.md` cùng chỉ một cách mở trình duyệt.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: phần A ở `v13.155.0`: `STORE_SUBMISSION.md` mục 3.1, cổng `check-store-declarations.py` kèm test, chạy thử trên bốn hồ sơ thật (phần chạy trong CI: cả bốn đều đạt; phần trước khi gửi: chưa app nào đủ, TsuLich thiếu `IDENTITY.md` và bảng đúng mẫu, Quly Thu Chi, TsuScan và TsuTmyLINK thiếu ngày đối chiếu). `CERTIFICATION.md` đã nói rõ phạm vi của Chromium. TSUMIND-DEV không có
  bộ công cụ `~/projects/logs/tools`, nên chưa có gì phải chuyển ở máy này.
- **Còn lại phần A** (phần so `network-egress.json` với tờ khai dữ liệu xong ở `v13.167.0`): cổng chưa gắn vào trước bước ký của workflow phát hành.
- **Phần B**: chủ dự án đồng ý trong phiên điều phối ngày 25/12/2026, quy tắc ở `SECURITY_BASELINE.md` mục 12.14 điểm 3 (`v13.156.0`).
- **Còn lại phần B**: 👤 tạo tài khoản riêng cho agent; máy `dell` đưa công cụ `tsb` vào `scripts/`, chặn bằng máy các nút gửi duyệt, xoá, thanh toán, và thử `--remote-debugging-pipe`; phiếu con cho các repo có phát hành.
- **Ngày**: 25/12/2026 (phần A)
- **Ghi chú cho phiên gửi**:
