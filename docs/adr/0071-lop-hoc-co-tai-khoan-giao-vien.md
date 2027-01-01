# ADR-0071: Ngoại lệ "lớp học của trường có tài khoản giáo viên"

- **Trạng thái**: ĐỀ XUẤT - chưa có hiệu lực, chờ chủ dự án duyệt trực tiếp ở phiên bộ quy ước
- **Ngày**: 02/01/2027
- **Liên quan**: [ADR-0008](0008-du-lieu-tuyet-doi-o-thiet-bi.md) mục 2.2, [ADR-0044](0044-he-thong-lam-viec-nhom-cua-to-chuc.md);
  [`AUTH_AND_ACCOUNT.md`](../AUTH_AND_ACCOUNT.md); [`LEGAL_COMPLIANCE.md`](../LEGAL_COMPLIANCE.md); phiếu XD-0122

> Khi còn ở trạng thái ĐỀ XUẤT: không nhập dữ liệu thật, không chuyển repo vào `tsumind-org`, không trỏ `class.tsumind.com`. Không repo nào được viện dẫn ADR này.

## 1. Bối cảnh

TsuClass là website lớp học: giáo viên đăng nhập, dùng chung lớp giữa nhiều thiết bị và nhiều giáo viên trong một trường, học sinh vào phòng bằng mã PIN. Máy chủ giữ họ tên và email giáo viên,
tên và điểm học sinh. ADR-0008 cấm cả hai việc: có tài khoản và để máy chủ giữ dữ liệu người dùng. ADR-0044 dành cho công việc nội bộ của tổ chức, không xét tới dữ liệu của trẻ em, nên không dùng lại được.

## 2. Quyết định đề xuất

### 2.1. Phạm vi

- Chỉ sản phẩm ở bảng mục 4. Chỉ giáo viên và quản trị viên có tài khoản, do người quản trị của trường hoặc hệ thống cấp. `MUST NOT` mở đăng ký tự do. Học sinh không có tài khoản.
- Giáo viên và quản trị viên trường đăng nhập bằng passkey; quản trị viên trường bắt buộc dùng passkey.
- Khu quản trị hệ thống (`/system`) đứng sau Cloudflare Access, chỉ cho danh sách email người vận hành. Mã qua email ở đây do Cloudflare gửi, không đi qua bên thứ ba khác và không dùng cho giáo viên.
- Khu `/teacher` cũ (đăng nhập qua Access) `MUST` gỡ trước khi nhập dữ liệu thật, để chỉ còn một đường đăng nhập cho giáo viên.

### 2.2. Dữ liệu tối thiểu

- Giáo viên: họ tên, email, trường, vai trò, khoá công khai của passkey. Học sinh: tên hiển thị trong lớp và điểm.
- Dữ liệu vận hành: bộ câu hỏi, mã tài khoản nội bộ, bản băm của mã mời và mã khôi phục, nhật ký quản trị (tối đa 365 ngày), nhật ký sửa lớp và đăng nhập (tối đa 180 ngày). Nhật ký `MUST NOT` chứa
  điểm hay tên đầy đủ của học sinh. Địa chỉ IP chỉ ở bộ nhớ để giới hạn tần suất, không lưu.
- Bản trước của danh sách lớp, giữ tối đa 30 ngày để khôi phục, có tên và điểm học sinh. Đây là dữ liệu học sinh chứ không phải nhật ký: cùng mức bảo vệ và quyền xem như bản đang dùng, xoá lớp thì
  xoá theo đúng hạn này, và trang quyền riêng tư phải nêu.
- `MUST NOT` thu: ngày sinh, địa chỉ, số điện thoại, ảnh, mã định danh của học sinh, vị trí, dữ liệu sức khoẻ.
- Giao diện nhập danh sách lớp nhắc giáo viên có thể dùng tên gọi ngắn hoặc số thứ tự thay cho họ tên đầy đủ.
- Không quảng cáo, không đo lường, không script của bên thứ ba.

### 2.3. Nơi xử lý

- Cloudflare là bên duy nhất giữ dữ liệu.
- Gửi mã đăng nhập qua email cho giáo viên **chưa được phép** trong đề xuất này. Chủ dự án đồng ý thì thêm vào cột "Gửi email" ở mục 4. Khi đó bên gửi chỉ nhận địa chỉ email giáo viên và mã dùng một lần, không nhận
  tên trường, tên lớp hay bất kỳ dữ liệu học sinh nào; mã hết hạn ngắn, dùng một lần, có giới hạn số lần thử; phiên mở bằng mã không được xoá dữ liệu.

### 2.4. Ba điều kiện trước khi nhập dữ liệu thật

1. **Giữ và xoá**: dữ liệu đúng mục 2.2; bản sao lưu mã hoá và đã thử khôi phục; quản trị viên trường xoá được lớp và tài khoản, quản trị hệ thống xoá được trường, giáo viên yêu cầu xoá qua quản trị viên trường; trang quyền riêng tư ghi thời hạn giữ, gồm cả bản sao lưu.
2. **Chỉ người được cấp tài khoản mới vào được**: máy chủ kiểm quyền ở từng yêu cầu theo trường và lớp, có phép thử giáo viên trường A không đọc được dữ liệu trường B; giới hạn tần suất ở mọi đường `/api/`.
3. **Rà bảo mật độc lập** toàn bộ phần đăng nhập, phân quyền và lưu trữ; không còn lỗi mức cao hay trung bình chưa xử lý.

Đạt cả ba thì repo ghi bằng chứng vào `docs/THREAT_MODEL.md` và trả lời phiếu XD-0122 trước khi gỡ nhãn DEMO.

### 2.5. Dữ liệu trẻ em và pháp lý

- Trước khi nhập dữ liệu thật, đối chiếu phần dữ liệu cá nhân của trẻ em trong `LEGAL_COMPLIANCE.md`: căn cứ xử lý, ai lấy sự đồng ý của cha mẹ hoặc người giám hộ, và vai trò của trường với TsuMIND.
- Nghi lộ dữ liệu thì báo chủ dự án ngay và làm theo mục xử lý sự cố của `SECURITY_BASELINE.md`.
- Đổi loại dữ liệu thu thập phải sửa trang quyền riêng tư và tài liệu dữ liệu của repo trong cùng PR; thêm loại dữ liệu ngoài mục 2.2 phải sửa ADR này.

## 3. Cổng kiểm

Khi được duyệt, PR đưa ADR sang ĐÃ CHẤP NHẬN `MUST` kèm: dòng ở mục 4, sửa các tài liệu nêu danh sách ngoại lệ, và phần khai tương ứng của `check-network-egress.sh`, `check-central-login.sh` cùng bộ thử.

## 4. Sản phẩm được duyệt

Mỗi dòng `MUST` do chủ dự án duyệt. Agent không tự thêm.

| Sản phẩm | `product` | Gửi email | Duyệt |
| --- | --- | --- | --- |
| _(chưa có)_ | - | - | - |

## 5. Phương án khác

- **Chỉ lưu tại thiết bị**: đúng ADR-0008, không có rủi ro lộ dữ liệu ở máy chủ, nhưng mất dùng chung giữa nhiều giáo viên, phân quyền theo trường và phòng PIN.
- **Mã hoá đầu cuối để máy chủ không đọc được tên học sinh**: an toàn hơn, nhưng mất khoá là mất dữ liệu và phải viết lại phần phân quyền. Xét lại khi số trường tăng.
- **Dùng lại ADR-0044**: thiếu quy định cho dữ liệu trẻ em.

## 6. Hệ quả nếu được duyệt

- Phát hành `MINOR`: ngoại lệ đích danh, không thêm mục vào danh sách đóng E1-E5.
- TsuMIND giữ dữ liệu cá nhân của trẻ em, nên trách nhiệm pháp lý và hậu quả khi lộ dữ liệu cao hơn mọi sản phẩm khác của hệ.
