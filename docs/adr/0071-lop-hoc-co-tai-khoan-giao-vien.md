# ADR-0071: Ngoại lệ "lớp học của trường có tài khoản giáo viên"

- **Trạng thái**: ĐÃ CHẤP NHẬN - chủ dự án duyệt trực tiếp ở phiên bộ quy ước ngày 02/01/2027, kèm yêu cầu đăng nhập đơn giản bằng Google hoặc email đã được cấp quyền, không bắt buộc passkey hay MFA
- **Ngày**: 02/01/2027
- **Liên quan**: [ADR-0008](0008-du-lieu-tuyet-doi-o-thiet-bi.md) mục 2.2, [ADR-0044](0044-he-thong-lam-viec-nhom-cua-to-chuc.md), [ADR-0054](0054-duong-mang-website-chinh-hub-web.md);
  [`AUTH_AND_ACCOUNT.md`](../AUTH_AND_ACCOUNT.md); [`LEGAL_COMPLIANCE.md`](../LEGAL_COMPLIANCE.md); phiếu XD-0122

## 1. Bối cảnh

TsuClass là website lớp học: giáo viên đăng nhập, dùng chung lớp giữa nhiều thiết bị và nhiều giáo viên trong một trường, học sinh vào phòng bằng mã PIN. Máy chủ giữ họ tên và email giáo viên,
tên và điểm học sinh. ADR-0008 cấm cả hai việc: có tài khoản và để máy chủ giữ dữ liệu người dùng. ADR-0044 dành cho công việc nội bộ của tổ chức, không xét tới dữ liệu của trẻ em, nên không dùng lại được.

Người dùng là giáo viên và quản trị viên trường, không rành công nghệ. Họ phải vào được chỉ bằng tài khoản Google hoặc địa chỉ email sẵn có, không phải cài đặt gì.

## 2. Quyết định

### 2.1. Phạm vi

- Chỉ sản phẩm ở bảng mục 4. Chỉ giáo viên và quản trị viên có tài khoản. Học sinh không có tài khoản. `MUST NOT` mở đăng ký tự do.
- Quản trị hệ thống cấp quyền cho email của quản trị viên trường và giáo viên; quản trị viên trường cấp quyền cho giáo viên trong đúng trường mình. Cấp quyền là nhập họ tên, email và vai trò, không cần mã mời.
- Khu quản trị hệ thống (`/system`) đứng sau Cloudflare Access, chỉ cho danh sách email người vận hành. Mã qua email ở khu này do Cloudflare gửi.
- Khu `/teacher` cũ (đăng nhập qua Access) `MUST` gỡ trước khi nhập dữ liệu thật, để giáo viên chỉ còn một trang đăng nhập.

### 2.2. Đăng nhập

Trang đăng nhập có hai cách, không có mật khẩu:

1. **"Tiếp tục với Google"** là nút chính. Trình duyệt chuyển hướng tới Google rồi quay về; máy chủ đổi mã lấy `id_token`. Dùng PKCE, `state`, `nonce`; kiểm `iss`, `aud`, `exp`, `nonce`, `email_verified`.
   Chỉ xin `openid email`. `MUST NOT` nhúng script của Google, `MUST NOT` giữ `access_token`, `refresh_token`.
2. **Mã 6 chữ số gửi qua email**, cho người không dùng Google. Mã hết hạn sau 10 phút, dùng một lần, tối đa 5 lần nhập sai, chỉ lưu bản băm có khoá, chỉ dùng được trên trình duyệt đã yêu cầu mã.
   Thư chỉ có mã và tên sản phẩm, không có tên trường, tên lớp hay dữ liệu học sinh.

Passkey là tuỳ chọn cho người muốn dùng. `MUST NOT` bắt buộc passkey hay MFA.

Vì không có lớp xác thực thứ hai, máy chủ `MUST`:

- Chỉ cho vào khi email đã được cấp quyền và tài khoản không bị khoá. Email chưa được cấp nhận cùng một câu trả lời với email đã được cấp, và không có thư nào được gửi.
- Lần đầu vào bằng Google thì gắn tài khoản với mã `sub`, từ đó so theo `sub`. Chỉ tự gắn khi Google là bên quản lý địa chỉ đó: email `@gmail.com`, hoặc `hd` trùng tên miền của email. Trường hợp khác phải nhập
  mã gửi qua email một lần trước khi gắn. `sub` khác với `sub` đã gắn thì từ chối; quản trị viên gỡ gắn được. Đổi email của tài khoản thì gỡ gắn và thu hồi mọi phiên.
- Giới hạn tần suất theo địa chỉ IP và theo email ở cả hai cách. Giới hạn theo email `MUST NOT` khoá luôn đường Google.
- Phiên ở cookie `__Host-`, `HttpOnly`, `Secure`, tối đa 8 giờ. Khoá tài khoản, đổi vai trò, đổi email thì thu hồi mọi phiên ngay.
- Thao tác nhạy cảm đòi nhập mã gửi qua email (hoặc passkey) trong 5 phút gần nhất: cấp hay đổi vai trò quản trị viên, đổi email, xoá tài khoản, xuất toàn bộ dữ liệu của trường, xoá hẳn trước hạn. Xoá lớp chỉ cần hỏi lại,
  vì khôi phục được.
- Trang không gọi thẳng máy chủ của bên thứ ba: CSP `connect-src 'self'`.

### 2.3. Dữ liệu tối thiểu

- Giáo viên: họ tên, email, trường, vai trò, mã `sub` của Google, khoá công khai của passkey nếu có. Học sinh: tên hiển thị trong lớp và điểm.
- Dữ liệu vận hành: bộ câu hỏi, mã tài khoản nội bộ, bản băm của mã đăng nhập (xoá khi dùng xong hoặc hết hạn), nhật ký quản trị (tối đa 365 ngày), nhật ký sửa lớp và đăng nhập (tối đa 180 ngày). Nhật ký `MUST NOT` chứa
  điểm hay tên đầy đủ của học sinh. Địa chỉ IP chỉ ở bộ nhớ để giới hạn tần suất, không lưu.
- Bản trước của danh sách lớp, giữ tối đa 30 ngày để khôi phục, có tên và điểm học sinh. Đây là dữ liệu học sinh chứ không phải nhật ký: cùng mức bảo vệ và quyền xem như bản đang dùng, và trang quyền riêng tư phải nêu.
- `MUST NOT` thu: ngày sinh, địa chỉ, số điện thoại, ảnh, mã định danh của học sinh, vị trí, dữ liệu sức khoẻ.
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
| Giáo viên | Lớp do mình tạo; gỡ passkey của mình; yêu cầu xoá tài khoản qua quản trị viên trường |
| Quản trị viên trường | Mọi lớp và tài khoản giáo viên của trường mình; không xoá được quản trị viên cuối cùng |
| Quản trị hệ thống | Cả trường, sau khi đã khoá trường đủ 24 giờ |

- Xoá là xoá mềm: biến mất khỏi giao diện ngay, khôi phục được trong 30 ngày, sau đó máy chủ tự xoá hẳn. Xoá tài khoản thì thu hồi phiên và quyền vào ngay lúc đó.
- Quản trị viên trường xoá hẳn trước hạn được, khi có yêu cầu của phụ huynh hoặc giáo viên.
- Bản sao lưu mã hoá giữ tối đa 30 ngày. Khôi phục từ bản sao lưu thì `MUST` xoá lại những gì đã xoá hẳn trước đó.
- Trang quyền riêng tư nêu đủ: dữ liệu thu, ba bên ở mục 2.4, các thời hạn trên, cách yêu cầu xoá.

### 2.6. Ba điều kiện trước khi nhập dữ liệu thật

1. **Giữ và xoá**: đúng mục 2.3 và 2.5; bản sao lưu mã hoá và đã thử khôi phục.
2. **Chỉ người được cấp quyền mới vào được**: máy chủ kiểm quyền ở từng yêu cầu theo trường và lớp; có phép thử email chưa cấp quyền bị từ chối ở cả hai cách đăng nhập, và giáo viên trường A không đọc được dữ liệu trường B;
   giới hạn tần suất ở mọi đường `/api/`.
3. **Rà bảo mật độc lập** toàn bộ phần đăng nhập, phân quyền và lưu trữ; không còn lỗi mức cao hay trung bình chưa xử lý.

Đạt cả ba thì repo ghi bằng chứng vào `docs/THREAT_MODEL.md` và trả lời phiếu XD-0122 trước khi gỡ nhãn DEMO.

### 2.7. Dữ liệu trẻ em và pháp lý

- Trước khi nhập dữ liệu thật, đối chiếu phần dữ liệu cá nhân của trẻ em trong `LEGAL_COMPLIANCE.md`: căn cứ xử lý, ai lấy sự đồng ý của cha mẹ hoặc người giám hộ, và vai trò của trường với TsuMIND.
- Nghi lộ dữ liệu thì báo chủ dự án ngay và làm theo mục xử lý sự cố của `SECURITY_BASELINE.md`.
- Đổi loại dữ liệu thu thập phải sửa trang quyền riêng tư và tài liệu dữ liệu của repo trong cùng PR; thêm loại dữ liệu ngoài mục 2.3 hoặc thêm bên ở mục 2.4 phải sửa ADR này.

## 3. Cổng kiểm

- `check-network-egress.sh`: repo khai `"kind": "class-web"`. Khuôn `server_egress` như `hub-web` của ADR-0054: từng máy chủ và `from` phải khớp bảng mục 4, không mở đích bằng danh sách khác, `scan_exclude` chỉ nhận `scripts/`.
  Riêng `class-web` cấm thêm script đăng nhập của Google và máy chủ bên thứ ba trong `connect-src`.
  Địa chỉ `.internal` của service binding được chấp nhận khi có dấu `/` ngay sau tên máy chủ (`https://kho.internal/${duong}`); nối chuỗi liền sau tên thì vẫn trượt, vì không biết chắc máy chủ là gì.
- `check-central-login.sh`: repo khai trang đăng nhập của mình ở `.central-login-allow` với luật `L5-trang-dang-nhap`, lý do nhắc ADR này. `MUST NOT` khai `L1-o-mat-khau` hay `L4-password-grant`.
- Cổng tĩnh không kiểm được mục 2.2, 2.5 và 2.6: repo phải có phép thử riêng và lượt rà độc lập.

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
