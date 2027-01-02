# ADR-0070: Ngoại lệ "trò chơi sao lưu ván chơi vào Google Drive của người chơi"

- **Trạng thái**: ĐÃ CHẤP NHẬN - chủ dự án duyệt trực tiếp 01/01/2027 ở phiên bộ quy ước, bộ quy ước `v13.199.0`
- **Ngày**: 01/01/2027
- **Sửa bởi**: [ADR-0072](0072-tro-choi-dang-nhap-google-va-che-do-khach.md) (02/01/2027): mọi trò chơi được duyệt đăng nhập; nút đăng nhập có ở màn hình đầu; xếp hạng theo ADR-0072 mục 2.4
- **Liên quan**: [ADR-0008](0008-du-lieu-tuyet-doi-o-thiet-bi.md) mục 2.2; [`PRODUCT_POLICY.md`](../PRODUCT_POLICY.md) mục 7;
  [`AUTH_AND_ACCOUNT.md`](../AUTH_AND_ACCOUNT.md) mục 3; phiếu kênh #60

## 1. Bối cảnh

Người chơi đổi máy thì mất tiến độ, vì dữ liệu chỉ ở thiết bị. Chủ dự án muốn người chơi đăng nhập để giữ tiến độ. Hai điều cần giữ: TsuMIND không lập tài khoản và
không có máy chủ nào nhận dữ liệu người chơi; ai không đăng nhập vẫn chơi đủ.

## 2. Quyết định

### 2.1. Tuỳ chọn thật sự

- Nút đăng nhập nằm ở màn hình chọn lối vào lần đầu (ADR-0072 mục 2.1) và trong Cài đặt. `MUST NOT` tự mở hộp đăng nhập, tự nhắc, hay đặt nút ở cuối ván.
- Không đăng nhập thì chơi đủ mọi thứ. Đăng nhập không kèm phần thưởng.
- Trước khi mở trang của Google phải có hộp thoại ngắn nói rõ sao lưu gì, lưu ở đâu, xoá thế nào.


### 2.2. Dữ liệu và quyền

- App gọi thẳng từ máy tới Google, không qua máy chủ của hệ, không qua `id.tsumind.com`. Đây không phải tài khoản TsuMIND.
- Phạm vi quyền duy nhất: `https://www.googleapis.com/auth/drive.appdata` (thư mục riêng của app trong Drive người chơi; không thấy được tệp khác). Không xin email, tên, ảnh;
  nếu thư viện trả về thì không hiển thị ngoài màn hình Cài đặt, không lưu, không ghi nhật ký.
- Chỉ sao lưu tiến độ, kỷ lục và cài đặt trò chơi. Không có định danh thiết bị, không có dữ liệu sử dụng.
- Mã truy cập do dịch vụ của Google trên máy giữ, hoặc nằm ở kho khoá của hệ điều hành; `MUST NOT` ghi ra tệp thường.
- Bản tải về là dữ liệu không tin cậy: kiểm kích thước, phiên bản và từng trường trước khi ghép. Ghép lỗi thì giữ nguyên dữ liệu trên máy.

### 2.3. Máy chủ được gọi

Chỉ ba máy chủ `accounts.google.com`, `oauth2.googleapis.com`, `www.googleapis.com`, qua https, và chỉ sau khi người chơi đã bấm đăng nhập. Sau đó app được tự đồng bộ khi
mở app và khi xong ván, cho tới lúc người chơi đăng xuất.

### 2.4. Xoá và ngắt

Cài đặt `MUST` có ba việc tách riêng, mỗi việc nói rõ xoá gì: **xoá bản sao lưu trên Drive**, **ngắt kết nối** (thu hồi quyền và xoá mã truy cập trên máy), **xoá dữ liệu trên máy này**.
Website của trò chơi chỉ hướng dẫn cách làm trong app và trong trang quản lý tài khoản Google, vì TsuMIND không có quyền vào Drive của người chơi.

### 2.5. Không làm

- **Chưa làm đăng nhập Facebook.** Facebook chỉ cho biết người dùng là ai, không có nơi lưu ván chơi, nên phải có máy chủ riêng giữ dữ liệu; SDK của Meta lại tự gửi dữ liệu. SDK Facebook vẫn bị cấm.
- Không danh sách bạn, không Google Play Games. Xếp hạng trên hệ thống chỉ theo ADR-0072 mục 2.4, chưa mở.


### 2.6. Trẻ em và khai báo

- Không hỏi tuổi chỉ để bật nút (trừ trò chơi cho cả trẻ em và người lớn, ADR-0072 mục 2.6). Tài khoản Google của trẻ do phụ huynh quản lý thì Google quyết định cho hay không; app coi từ chối là bình thường.
- Trang quyền riêng tư, mục An toàn dữ liệu và hồ sơ cửa hàng khai việc truyền dữ liệu trò chơi sang Google Drive của chính người chơi, do người chơi tự bật.
- Màn hình xin quyền OAuth của Google đứng tên TsuMIND, mỗi trò chơi một mã ứng dụng riêng. Mã bí mật của ứng dụng (nếu loại ứng dụng có) không được coi là bí mật khi nằm trong app; dùng PKCE.

## 3. Cổng kiểm

- `network-egress.json` khai `"game_cloud_save": {"adr", "hosts", "purpose"}`; `hosts` chỉ lấy trong ba máy chủ ở mục 2.3. `check-network-egress.sh` từ chối khi sản phẩm không có ở bảng mục 4,
  máy chủ khác hoặc miền con, khai các máy chủ này ở danh sách khác, lối không mã hoá, phạm vi quyền khác `drive.appdata` (kể cả `email`, `profile`, `openid`), yêu cầu hay đọc ID token, thư viện đăng nhập web của Google, mã truy cập hoặc email ghi vào `localStorage`, cookie, `SharedPreferences` hay tệp thường (chỉ các cách viết thường gặp, không thấy giá trị qua biến trung gian), miền con của `tsumind.com` chưa khai, gói `google_sign_in` mà chưa khai, gói Facebook, và mọi máy chủ khác của Google hay Facebook ở các danh sách còn lại.
- `tsumind-game-kit` chỉ chứa phần không chạm mạng: giao diện kho sao lưu, khuôn dữ liệu, kiểm và ghép bản sao lưu. Lớp gọi Google (`google_sign_in`, Drive) nằm ở gói riêng
  trong repo của trò chơi đã duyệt, vì `game_cloud_save` chỉ nhận `kind` là `app`. Nhờ vậy trò chưa được duyệt không bị kéo theo thư viện đăng nhập qua phụ thuộc.
- `check-central-login.sh` sẽ nêu `google_sign_in` ở luật `L2-sdk-nha-cung-cap`. Repo đã duyệt khai trong `.central-login-allow`: `L2-sdk-nha-cung-cap <đường dẫn gói đăng nhập>  # ADR-0070`.
- Phép thử của repo: chưa bấm đăng nhập thì không có lượt gọi mạng nào tới Google; từ chối quyền, mất mạng, bản sao lưu hỏng đều không làm mất dữ liệu trên máy; đăng xuất rồi thì dừng đồng bộ.
- Rà độc lập mã đăng nhập và ghép dữ liệu trước lần phát hành đầu.

## 4. Sản phẩm được duyệt

Chủ dự án đã yêu cầu cho mọi trò chơi (ADR-0072 mục 2.3), nên agent tự thêm dòng bằng PR của bộ quy ước. Sản phẩm không phải trò chơi thì `MUST NOT` thêm. Trò chơi chưa có dòng ở đây thì không hiện nút đăng nhập.

| Trò chơi | `product` | Duyệt |
| --- | --- | --- |
| Hợp Nhất Hình Tròn | `hop-nhat-hinh-tron` | 01/01/2027 |

## 5. Phương án đã loại

- **Tài khoản TsuMIND và máy chủ giữ ván chơi**: trái ADR-0008, thêm dữ liệu cá nhân phải bảo vệ.
- **Google Play Games Services**: chỉ chạy trên Android, kèm hồ sơ người chơi và thống kê.
- **Chỉ xuất, nhập tệp bằng tay**: vẫn giữ làm đường chính không cần mạng, nhưng nhiều người chơi không làm trước khi đổi máy.

## 6. Hệ quả

- Phát hành `MINOR`: ngoại lệ đích danh cho sản phẩm ở mục 4, không thêm mục vào danh sách đóng E1-E5.
- `AUTH_AND_ACCOUNT.md` không áp cho đăng nhập này, vì không có tài khoản nào được tạo ở phía TsuMIND.
