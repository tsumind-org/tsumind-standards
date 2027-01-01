# ADR-0069: Ngoại lệ "quảng cáo có thưởng ở bản quốc tế của trò chơi"

- **Trạng thái**: ĐÃ CHẤP NHẬN - chủ dự án duyệt trực tiếp 01/01/2027 ở phiên bộ quy ước, bộ quy ước `v13.199.0`
- **Ngày**: 01/01/2027
- **Liên quan**: [ADR-0008](0008-du-lieu-tuyet-doi-o-thiet-bi.md) mục 2.2; [ADR-0021](0021-chi-tieng-viet-uu-tien-toc-do.md) mục 3;
  [ADR-0047](0047-khong-nhan-tien-ung-ho.md); [`PRODUCT_POLICY.md`](../PRODUCT_POLICY.md) mục 1, 3; phiếu kênh #65

## 1. Bối cảnh

Bộ quy ước cấm mọi quảng cáo, mọi SDK quảng cáo và chỉ làm tiếng Việt. Chủ dự án muốn một số trò chơi có thêm bản cho người chơi nước ngoài, có
doanh thu từ quảng cáo có thưởng. Người chơi ở Việt Nam vẫn được hứa "không quảng cáo", nên hai bản phải tách hẳn nhau ở mức gói cài.

SDK Google Mobile Ads trên Android tự thu và chia sẻ địa chỉ IP (suy ra vị trí chung), tương tác với quảng cáo, chẩn đoán và định danh thiết bị
(mã quảng cáo, app set ID). Tắt mã quảng cáo và cá nhân hoá không tắt được phần còn lại. Bản quốc tế vì vậy không được nói là "không thu dữ liệu".

## 2. Quyết định

### 2.1. Loại quảng cáo

- Chỉ quảng cáo **có thưởng**, chỉ mở sau khi người chơi tự bấm nút ghi rõ "xem quảng cáo" và phần thưởng nhận được.
- `MUST NOT` dùng biểu ngữ, quảng cáo xen kẽ (kể cả loại xen kẽ có thưởng), quảng cáo lúc mở app, quảng cáo tự nhiên. `MUST NOT` tự hiện lời mời xem.
- Chơi đủ mọi màn và mọi tính năng khi không xem lần nào. Phần thưởng chỉ là tiện ích phụ trong ván, không phải vật phẩm ngẫu nhiên. Không tải được quảng cáo thì trò chơi vẫn chạy bình thường.
- Chỉ dùng gói `google_mobile_ads`. Gói hoà giải và SDK quảng cáo khác vẫn bị cấm.
- Vẫn cấm bán hàng, gói VIP, trả tiền để bỏ quảng cáo, kêu gọi ủng hộ (ADR-0047).

### 2.2. Tách bản build

- Bản quốc tế là **một gói app riêng trong thư mục riêng** của repo (ví dụ `app-quoc-te/`), có `pubspec.yaml` và `pubspec.lock` riêng, dùng chung phần lõi
  trò chơi qua một gói nội bộ không có SDK. Không dùng flavor: plugin khai ở một `pubspec.yaml` chung thì có mặt trong mọi flavor.
- Tên gói Android là tên gói bản Việt Nam thêm đuôi `.global`. Hai bản không dùng chung khoá ký tải lên, không đọc dữ liệu của nhau.
- Bản quốc tế chỉ phát hành trên Google Play và `MUST NOT` chọn Việt Nam ở danh sách nước. Không đưa lên website, winget, Scoop hay GitHub Release.
- Bản Việt Nam `MUST NOT` chứa SDK, mã ứng dụng AdMob hay quyền liên quan, kể cả ở dạng tắt sẵn.
- Ngôn ngữ của bản quốc tế là ngoại lệ của ADR-0021: được có tiếng Anh và ngôn ngữ của nước đã mở bán. Bản Việt Nam vẫn chỉ tiếng Việt.

### 2.3. Dữ liệu và độ tuổi

- Chỉ quảng cáo không cá nhân hoá: mọi `AdRequest` đặt `nonPersonalizedAds: true`; mức nội dung quảng cáo tối đa `G`.
- Gỡ bốn quyền `com.google.android.gms.permission.AD_ID`, `android.permission.ACCESS_ADSERVICES_AD_ID`, `android.permission.ACCESS_ADSERVICES_ATTRIBUTION` và
  `android.permission.ACCESS_ADSERVICES_TOPICS` bằng `tools:node="remove"`.
- App chỉ gọi khởi tạo SDK khi người chơi bấm xem quảng cáo lần đầu trong phiên. Gói Android của SDK có `MobileAdsInitProvider` tự chạy lúc mở app, nên `MUST` đo trên
  bản release: mở app, chơi hết một ván, không bấm xem thì không có lượt gọi nào tới máy chủ quảng cáo. Còn lượt gọi thì gỡ provider đó khỏi manifest đã gộp rồi đo lại.
- Đối tượng khai trên Google Play là từ 13 tuổi trở lên, và phải đúng với nội dung thật. Hình ảnh, nhân vật hay lời mô tả nhắm tới trẻ em thì `MUST NOT` phát hành
  bản có quảng cáo; báo chủ dự án để chọn lại.
- Google Play khai "Có chứa quảng cáo" = Có; mục An toàn dữ liệu khai đủ những gì SDK thu theo trang công bố của Google cho đúng phiên bản SDK đang dùng.
- Trang quyền riêng tư của bản quốc tế là trang riêng, nêu Google thu gì, để làm gì, và cách từ chối (không bấm xem). Câu "không quảng cáo", "không thu dữ liệu" trên
  website và cửa hàng chỉ được nói về bản Việt Nam.

### 2.4. Nước mở bán

- Đợt đầu chỉ **New Zealand**. Thêm nước thì hỏi chủ dự án, kèm kết quả rà luật của nước đó.
- Chưa mở ở EEA, Anh và Thuỵ Sĩ: nơi đó cần công cụ xin đồng ý được Google chứng nhận, tức là thêm một luồng dữ liệu và một màn hình nữa.
- Chủ dự án tự tạo tài khoản AdMob và khai thông tin nhận tiền, thuế. Agent không nhập các thông tin này.
- AdMob có thể đòi xác minh app bằng tệp `app-ads.txt` ở gốc tên miền khai là website nhà phát triển trên Google Play. Tệp đặt ở đúng tên miền đó, chỉ chứa dòng AdMob cấp;
  đây là thông tin công khai. Website ghi trên hồ sơ bản quốc tế là tên miền của trò chơi, không dùng `tsumind.com`, để tệp không nằm trên website chính.

## 3. Cổng kiểm

- `network-egress.json` khai `"rewarded_ads": {"adr", "dir", "purpose"}`; `dir` là thư mục gói app quốc tế. `check-network-egress.sh` từ chối khi sản phẩm không có ở
  bảng mục 4, gói `google_mobile_ads` nằm ngoài `dir` (kể cả bị kéo vào `pubspec.lock`), có SDK quảng cáo khác, có kiểu quảng cáo bị cấm, `AdRequest` không tắt cá nhân hoá,
  thiếu dòng gỡ quyền, hoặc tên miền quảng cáo bị khai ở danh sách khác. `dir` phải có `applicationId` đuôi `.global` và `pubspec.lock`. Repo đã khai `rewarded_ads` thì
  `scan_exclude` không che được mã, tệp phụ thuộc và manifest ở bất kỳ thư mục nào, bản Việt Nam cũng phải có `pubspec.lock` và không được phụ thuộc vào gói trong `dir`.
- Cổng tĩnh không thấy thứ được gộp lúc dựng. Trước mỗi lần phát hành `MUST` soi APK/AAB đã dựng của **cả hai bản**: bản Việt Nam không có lớp `com.google.android.gms.ads`,
  không có mã ứng dụng AdMob; cả hai bản không có bốn quyền ở mục 2.3 trong manifest đã gộp. Ghi kết quả vào STATE của repo.
- Phép thử của repo: chơi hết một ván ở chế độ máy bay; không bấm thì không có lượt gọi mạng nào tới máy chủ quảng cáo (đo qua proxy, trên bản release).

## 4. Sản phẩm được duyệt

Mỗi dòng `MUST` do chủ dự án duyệt. Agent không tự thêm.

| Trò chơi | `product` | Nước mở bán | Duyệt |
| --- | --- | --- | --- |
| Hợp Nhất Hình Tròn | `hop-nhat-hinh-tron` | New Zealand | 01/01/2027 |

## 5. Phương án đã loại

- **Một bản build, tắt quảng cáo theo nước hoặc theo ngôn ngữ**: SDK vẫn nằm trong gói của người chơi Việt Nam, không chứng minh được lời hứa.
- **Flavor Flutter**: cùng lý do, plugin vẫn được đăng ký ở mọi flavor.
- **Quảng cáo cá nhân hoá để tăng doanh thu**: cần mã quảng cáo và hộp thoại xin đồng ý, trái ADR-0008.
- **Bán bản trả tiền**: trái ADR-0047.

## 6. Hệ quả

- Phát hành `MINOR`: ngoại lệ đích danh cho sản phẩm ở mục 4, không thêm mục vào danh sách đóng E1-E5, không đổi gì với repo khác.
- Repo trò chơi phải giữ thêm một gói app, một hồ sơ cửa hàng và một trang quyền riêng tư.
