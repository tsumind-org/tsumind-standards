# ADR-0071: Ngoại lệ "lớp học của trường có tài khoản giáo viên"

- **Trạng thái**: ĐÃ CHẤP NHẬN - chủ dự án duyệt trực tiếp ở phiên bộ quy ước ngày 02/01/2027, kèm yêu cầu đăng nhập đơn giản bằng Google hoặc email đã được cấp quyền, không bắt buộc passkey hay MFA
- **Ngày**: 02/01/2027
- **Liên quan**: [ADR-0008](0008-du-lieu-tuyet-doi-o-thiet-bi.md) mục 2.2, [ADR-0044](0044-he-thong-lam-viec-nhom-cua-to-chuc.md), [ADR-0054](0054-duong-mang-website-chinh-hub-web.md);
  [`AUTH_AND_ACCOUNT.md`](../AUTH_AND_ACCOUNT.md); [`LEGAL_COMPLIANCE.md`](../LEGAL_COMPLIANCE.md); phiếu XD-0122

## 1. Bối cảnh

TsuClass là website lớp học: giáo viên đăng nhập, dùng chung lớp giữa nhiều thiết bị và nhiều giáo viên trong một trường, học sinh vào phòng bằng mã PIN. Máy chủ giữ họ tên và email giáo viên,
tên, ngày sinh và điểm học sinh. ADR-0008 cấm cả hai việc: có tài khoản và để máy chủ giữ dữ liệu người dùng. ADR-0044 dành cho công việc nội bộ của tổ chức, không xét tới dữ liệu của trẻ em, nên không dùng lại được.

Người dùng là giáo viên và quản trị viên trường, không rành công nghệ. Họ phải vào được chỉ bằng tài khoản Google hoặc địa chỉ email sẵn có, không phải cài đặt gì.

## 2. Quyết định

### 2.1. Phạm vi

- Chỉ sản phẩm ở bảng mục 4. Chỉ giáo viên và quản trị viên có tài khoản. Học sinh không có tài khoản. `MUST NOT` mở đăng ký tự do.
- Quản trị hệ thống cấp quyền cho email của quản trị viên trường và giáo viên; quản trị viên trường cấp quyền cho giáo viên trong đúng trường mình. Cấp quyền là nhập họ tên, email và vai trò, không cần mã mời.
- Khu quản trị hệ thống (`/system`) đứng sau Cloudflare Access, chỉ cho danh sách email người vận hành. Mã qua email ở khu này do Cloudflare gửi.
  Máy chủ `MUST` tự kiểm JWT của Access ở từng yêu cầu, không chỉ dựa vào việc trang nằm sau Access. Cho phép bật lớp xác thực thứ hai ở khu này.
  Phiên Access ở khu này tối đa 1 giờ. Thao tác nhạy cảm vẫn theo quy tắc mã trong 5 phút ở mục 2.2: máy chủ gửi mã tới email lấy từ JWT của Access đã kiểm (`MUST NOT` lấy từ nội dung yêu cầu), mã gắn với email và thao tác đó, dùng một lần.
- Khu `/teacher` cũ (đăng nhập qua Access) `MUST` gỡ trước khi nhập dữ liệu thật, để giáo viên chỉ còn một trang đăng nhập.

### 2.2. Đăng nhập

Trang đăng nhập có hai cách, không có mật khẩu:

1. **"Tiếp tục với Google"** là nút chính. Trình duyệt chuyển hướng tới Google rồi quay về; máy chủ đổi mã lấy `id_token`. Dùng PKCE, `state`, `nonce`; kiểm `iss`, `aud`, `exp`, `nonce`, `email_verified`.
   Chỉ xin `openid email`. `MUST NOT` nhúng script của Google, `MUST NOT` giữ `access_token`, `refresh_token`.
   Chỉ tin `id_token` máy chủ nhận trực tiếp qua TLS từ `oauth2.googleapis.com`; `MUST NOT` nhận `id_token` do trình duyệt gửi lên.
2. **Mã 6 chữ số gửi qua email**, cho người không dùng Google. Mã hết hạn sau 10 phút, dùng một lần, tối đa 5 lần nhập sai, chỉ lưu bản băm có khoá, chỉ dùng được trên trình duyệt đã yêu cầu mã.
   Mỗi trình duyệt và email chỉ có một mã còn dùng được, xin mã mới thì mã cũ hết hiệu lực.
   Thư chỉ có mã và tên sản phẩm, không có tên trường, tên lớp hay dữ liệu học sinh.

Passkey là tuỳ chọn cho người muốn dùng. `MUST NOT` bắt buộc passkey hay MFA với giáo viên và quản trị viên trường.

Vì không có lớp xác thực thứ hai, máy chủ `MUST`:

- Chỉ cho vào khi email đã được cấp quyền và tài khoản không bị khoá. Email chưa được cấp nhận cùng một câu trả lời với email đã được cấp, và không có thư nào được gửi. Việc gửi thư chạy ở nền, sau khi đã trả lời, để thời gian trả lời không cho biết
  email nào có tài khoản.
- Lần đầu vào bằng Google thì gắn tài khoản với mã `sub`, từ đó so theo `sub`. Chỉ tự gắn khi Google là bên quản lý địa chỉ đó: email `@gmail.com`, hoặc `hd` trùng tên miền của email. Trường hợp khác phải nhập
  mã gửi qua email một lần trước khi gắn. `sub` khác với `sub` đã gắn thì từ chối; quản trị viên gỡ gắn được, gỡ thì thu hồi mọi phiên.
  Đổi email của tài khoản thì gỡ cả `sub` lẫn mọi passkey và thu hồi mọi phiên, để người giữ email cũ không vào lại được.
- Giới hạn tần suất, mức mặc định (đổi thì ghi lý do vào `docs/THREAT_MODEL.md` của repo): mỗi email tối đa 5 mã và 10 lần nhập sai trong một giờ, 15 mã và 20 lần nhập sai trong một ngày, tính chung mọi trình duyệt; mỗi IP tối đa 100 yêu cầu đăng nhập
  trong 10 phút, vì cả trường thường chung một IP. Chạm trần theo email thì trang vẫn trả cùng một câu như khi gửi được. Giới hạn theo email `MUST NOT` khoá đường Google, passkey hay phiên đang mở.
  Chạm trần ngày thì báo cho quản trị viên của trường. Rủi ro còn lại được chấp nhận: người biết email của một giáo viên có thể cố ý dùng hết trần của email đó, và trong ngày ấy giáo viên phải vào bằng Google hoặc passkey. Giáo viên không có cả hai thì nhờ quản trị viên của trường bấm mở lại trần cho email đó; mỗi lần mở được ghi nhật ký.
  Trang đăng nhập nêu hai lối này ngay dưới ô nhập mã.
  Bộ đếm đặt ở nơi dùng chung như Durable Object; biến trong bộ nhớ của Workers tách theo từng bản chạy nên không tính.
- Phiên ở cookie `__Host-`, `HttpOnly`, `Secure`, `SameSite=Lax`, tối đa 8 giờ; yêu cầu ghi phải kiểm `Origin`. Khoá tài khoản, đổi vai trò, đổi email thì thu hồi mọi phiên ngay.
- Thêm passkey phải xác nhận bằng mã gửi qua email hoặc passkey đã có, rồi gửi thư báo cho chủ tài khoản. Thiếu bước này, người dùng nhờ máy đang mở phiên có thể gắn passkey của họ và vào lại mãi.
- Thao tác nhạy cảm đòi nhập mã gửi qua email (hoặc passkey) trong 5 phút gần nhất: thêm passkey, gỡ gắn Google, cấp hay đổi vai trò quản trị viên, đổi email, xoá tài khoản, xuất toàn bộ dữ liệu của trường, xoá hẳn trước hạn. Xoá lớp chỉ cần hỏi lại,
  vì khôi phục được.
- Trang không gọi thẳng máy chủ của bên thứ ba: CSP `connect-src 'self'`; `script-src` và `default-src` chỉ có `'self'`, `'none'`, băm hoặc nonce (được kèm `'strict-dynamic'`), không có `'unsafe-inline'`, `'unsafe-eval'`, `data:`, `blob:`.

#### Phòng của học sinh (mã PIN)

Học sinh vào phòng bằng mã PIN, không có tài khoản, nên máy chủ `MUST`:

- Sinh PIN ngẫu nhiên bằng bộ sinh an toàn, ít nhất 6 chữ số, không trùng phòng đang mở. PIN hết hiệu lực khi đóng phòng, và chậm nhất 12 giờ sau khi mở.
- Trả lời giống nhau khi PIN sai và khi phòng đã đóng. Giới hạn số PIN sai: 30 lần trong 10 phút mỗi IP, và trần chung cho cả hệ thống 1000 lần trong 10 phút để chặn dò từ nhiều IP (đổi số thì ghi lý do vào `docs/THREAT_MODEL.md` của repo); chạm trần thì chỉ chậm lại việc vào phòng mới,
  không đẩy học sinh đang ở trong phòng ra.
- Học sinh chỉ thấy phần cần cho hoạt động đang chạy. `MUST NOT` trả về email giáo viên, tên trường, điểm đã lưu hay danh sách lớp đầy đủ, tức là tên kèm điểm, mã nội bộ, hoặc học sinh của lớp khác.
  Chỉ hoạt động mà giáo viên bật chọn tên mới trả danh sách tên gọi của đúng lớp đó, và chỉ những tên chưa có người chọn.
  Giáo viên chủ động chiếu bảng xếp hạng của lượt chơi thì được.
- Giáo viên đóng phòng, đổi PIN và mời một người ra khỏi phòng được.

### 2.3. Dữ liệu tối thiểu

- Giáo viên: họ tên, email, trường, vai trò, mã `sub` của Google, khoá công khai của passkey nếu có. Học sinh: họ tên hoặc tên gọi, ngày sinh (không bắt buộc) và điểm.
- **Ngày sinh học sinh** (chủ dự án 02/01/2027): chỉ giáo viên và quản trị viên trường có quyền với lớp đó xem được. `MUST NOT` hiện ở phòng PIN, trả về cho học sinh hay ghi vào nhật ký.
- Dữ liệu vận hành: bộ câu hỏi, mã tài khoản nội bộ, bản băm của mã đăng nhập (xoá khi dùng xong hoặc hết hạn), nhật ký quản trị (tối đa 365 ngày), nhật ký sửa lớp và đăng nhập (tối đa 180 ngày). Nhật ký `MUST NOT` chứa
  điểm, ngày sinh hay tên đầy đủ của học sinh. Địa chỉ IP và email trong bộ đếm giới hạn tần suất chỉ ở dạng băm có khoá,
  tự xoá trong 24 giờ sau lần đếm cuối, không đưa vào nhật ký. Sổ các lần xoá chỉ giữ mã nội bộ, thời điểm và người xoá, tối đa 60 ngày như mục 2.5.
- Bản trước của danh sách lớp, giữ tối đa 30 ngày để khôi phục, có tên, ngày sinh và điểm học sinh. Đây là dữ liệu học sinh chứ không phải nhật ký: cùng mức bảo vệ và quyền xem như bản đang dùng, và trang quyền riêng tư phải nêu.
- `MUST NOT` thu: địa chỉ, số điện thoại, ảnh, mã định danh của học sinh, vị trí, dữ liệu sức khoẻ.
- Giao diện nhập danh sách lớp nhắc giáo viên có thể dùng tên gọi ngắn hoặc số thứ tự thay cho họ tên đầy đủ.
- Không quảng cáo, không đo lường, không script của bên thứ ba.

### 2.4. Nơi xử lý

| Bên | Nhận gì | Để làm gì |
| --- | --- | --- |
| Cloudflare | Toàn bộ dữ liệu ở mục 2.3 | Chạy website và giữ dữ liệu, bên duy nhất giữ dữ liệu lớp học |
| Google | Việc giáo viên đăng nhập TsuClass, khi giáo viên bấm nút Google | Xác nhận danh tính |
| Resend | Địa chỉ email giáo viên và nội dung thư có mã | Gửi mã đăng nhập |

`MUST NOT` gửi tên trường, tên lớp hay dữ liệu học sinh cho Google và Resend. Khoá Resend là khoá chỉ gửi, giới hạn đúng tên miền gửi, của riêng TsuClass.

### 2.5. Quyền xoá và thời hạn

| Ai | Xoá được gì |
| --- | --- |
| Giáo viên | Lớp riêng do mình tạo và chưa giao cho trường quản lý; gỡ passkey của mình; yêu cầu xoá tài khoản qua quản trị viên trường |
| Quản trị viên trường | Mọi lớp và tài khoản giáo viên của trường mình; không xoá được quản trị viên cuối cùng |
| Quản trị hệ thống | Cả trường, sau khi đã khoá trường đủ 24 giờ |

- Xoá là xoá mềm: biến mất khỏi giao diện ngay, khôi phục được trong 30 ngày, sau đó máy chủ tự xoá hẳn. Xoá tài khoản thì thu hồi phiên và quyền vào ngay lúc đó.
- Quản trị viên trường xoá hẳn trước hạn được, khi có yêu cầu của phụ huynh hoặc giáo viên.
- Bản sao lưu mã hoá giữ tối đa 30 ngày. Khôi phục từ bản sao lưu thì `MUST` xoá lại những gì đã xoá hẳn trước đó,
  dựa vào sổ xoá: chỉ có mã nội bộ, thời điểm và người xoá (cũng là mã nội bộ), không có tên, cất ngoài cơ sở dữ liệu được sao lưu, giữ 60 ngày.
- Trang quyền riêng tư nêu đủ: dữ liệu thu, ba bên ở mục 2.4, các thời hạn trên, cách yêu cầu xoá. Nêu rõ thời gian dài nhất từ lúc bấm xoá tới khi hết mọi bản sao là 60 ngày.

### 2.6. Ba điều kiện trước khi nhập dữ liệu thật

1. **Giữ và xoá**: đúng mục 2.3 và 2.5; bản sao lưu mã hoá và đã thử khôi phục.
2. **Chỉ người được cấp quyền mới vào được**: máy chủ kiểm quyền ở từng yêu cầu theo trường và lớp; có phép thử email chưa cấp quyền bị từ chối ở cả hai cách đăng nhập, và giáo viên trường A không đọc được dữ liệu trường B;
   giới hạn tần suất ở mọi đường `/api/`; PIN sai, PIN hết hạn và dò nhiều PIN đều bị chặn, người có PIN không đọc được điểm hay danh sách lớp đầy đủ; tài khoản đã đổi email không vào lại được bằng passkey hay Google cũ.
3. **Rà bảo mật độc lập** toàn bộ phần đăng nhập, phân quyền và lưu trữ; không còn lỗi mức cao hay trung bình chưa xử lý.

Đạt cả ba thì repo ghi bằng chứng vào `docs/THREAT_MODEL.md` và trả lời phiếu XD-0122 trước khi gỡ nhãn DEMO.

### 2.7. Dữ liệu trẻ em và pháp lý

- **Chủ dự án chốt 02/01/2027**: không có bước xác nhận đồng ý của cha mẹ hay người giám hộ trong sản phẩm, và việc đó không chặn nhập dữ liệu thật. Đổi lại chỉ nhập họ tên, ngày sinh và điểm, không nhập thông tin nhạy cảm.
  Ba điều kiện kỹ thuật ở mục 2.6 vẫn phải đạt trước.
- Rủi ro còn lại: `LEGAL_COMPLIANCE.md` ghi dữ liệu trẻ em cần sự đồng ý của người đại diện (Luật 91/2025 Điều 24 khoản 2). Sản phẩm không lấy thay, nên trang quyền riêng tư `MUST` nêu rõ dữ liệu nào của học sinh được lưu,
  ai xem được, lưu bao lâu và cách yêu cầu xoá. Agent `MUST NOT` viết rằng đã có sự đồng ý khi chưa có.
- Nghi lộ dữ liệu thì báo chủ dự án ngay và làm theo mục xử lý sự cố của `SECURITY_BASELINE.md`.
- Đổi loại dữ liệu thu thập phải sửa trang quyền riêng tư và tài liệu dữ liệu của repo trong cùng PR; thêm loại dữ liệu ngoài mục 2.3 hoặc thêm bên ở mục 2.4 phải sửa ADR này.

## 3. Cổng kiểm

- `check-network-egress.sh`: repo khai `"kind": "class-web"`. Khuôn `server_egress` như `hub-web` của ADR-0054: từng máy chủ và `from` phải khớp bảng mục 4, không mở đích bằng danh sách khác, `scan_exclude` chỉ nhận `scripts/`.
  Riêng `class-web` cấm thêm script đăng nhập của Google, và `connect-src`, `script-src`, `default-src` không được có tên máy chủ nào.
  Địa chỉ `.internal` của service binding được chấp nhận khi có dấu `/` ngay sau tên máy chủ (`https://kho.internal/${duong}`); nối chuỗi liền sau tên thì trượt, vì không biết chắc máy chủ là gì.
- `check-central-login.sh`: repo khai trang đăng nhập của mình ở `.central-login-allow` với luật `L5-trang-dang-nhap`, lý do nhắc ADR này. `MUST NOT` khai các luật khác (ô mật khẩu, SDK nhà cung cấp, WebView, password grant).
- Cổng tĩnh không kiểm được mục 2.2, 2.5 và 2.6: repo phải có phép thử riêng và lượt rà độc lập. Cổng cũng không biết tệp nào chạy ở trình duyệt, không thấy chuỗi ghép qua nhiều dòng hay nhiều biến,
  không báo khi thiếu hẳn CSP, không tính được giá trị của biến hay `${...}` trong `script-src`, chuỗi CSP ghép bằng dấu `+`, mảng lồng nhau, tên máy chủ một chữ như `intranet`, tệp `.mts`, giá trị CSP đặt qua `new Set`, biểu thức điều kiện, phép gán `csp["connect-src"] = ...` hay `.push(...)`, CSP đứng sau ` // ` trên cùng dòng,
  và không xét `img-src`, `frame-src`, `form-action`. Vì vậy repo `MUST` có hai phép thử: gói JavaScript gửi tới trình duyệt không chứa tên `api.resend.com`, `oauth2.googleapis.com`; và tiêu đề CSP của trang đã dựng đúng mục 2.2.

## 4. Sản phẩm được duyệt

Mỗi dòng `MUST` do chủ dự án duyệt. Agent không tự thêm.

| Repo | `product` | Máy chủ | Từ | Dùng cho | Duyệt |
| --- | --- | --- | --- | --- | --- |
| `tsumind-org/tsuclass` | `tsuclass` | `accounts.google.com` | browser | Trang đăng nhập Google mà trình duyệt được chuyển tới | Chủ dự án, 02/01/2027 |
| `tsumind-org/tsuclass` | `tsuclass` | `oauth2.googleapis.com` | server | Đổi mã lấy `id_token` | Chủ dự án, 02/01/2027 |
| `tsumind-org/tsuclass` | `tsuclass` | `api.resend.com` | server | Gửi mã đăng nhập | Chủ dự án, 02/01/2027 |

## 5. Phương án khác

- **Chỉ lưu tại thiết bị**: đúng ADR-0008, không có rủi ro lộ dữ liệu ở máy chủ, nhưng mất dùng chung giữa nhiều giáo viên, phân quyền theo trường và phòng PIN.
- **Bắt buộc passkey hoặc MFA**: chống lừa đảo tốt hơn, nhưng giáo viên phải tự cài đặt và dễ bị khoá ngoài khi đổi máy. Chủ dự án bỏ; rủi ro còn lại là người chiếm được hộp thư của giáo viên thì vào được tài khoản.
- **Đặt mật khẩu riêng**: thêm một mật khẩu để quên và để lộ, mà vẫn phải có đường khôi phục qua email.
- **Mã hoá đầu cuối để máy chủ không đọc được tên học sinh**: an toàn hơn, nhưng mất khoá là mất dữ liệu và phải viết lại phần phân quyền. Xét lại khi số trường tăng.
- **Dùng lại ADR-0044**: thiếu quy định cho dữ liệu trẻ em.

## 6. Hệ quả

- Phát hành `MINOR`: ngoại lệ đích danh, không thêm mục vào danh sách đóng E1-E5.
- TsuMIND giữ dữ liệu cá nhân của trẻ em, nên trách nhiệm pháp lý và hậu quả khi lộ dữ liệu cao hơn mọi sản phẩm khác của hệ.
- Repo TsuClass đổi thiết kế đã có: bỏ passkey bắt buộc và mã mời, thêm Google và mã email, rồi rà bảo mật lại phần đăng nhập.
