# ADR-0076: TsuClass mở cho giáo viên và phụ huynh, học sinh vào qua phụ huynh hoặc mã PIN

- **Trạng thái**: ĐỀ XUẤT - chưa có hiệu lực, chờ chủ dự án duyệt trực tiếp. Tới lúc đó [ADR-0071](0071-lop-hoc-co-tai-khoan-giao-vien.md) vẫn áp dụng nguyên vẹn
- **Ngày**: 02/01/2027
- **Liên quan**: ADR-0071, [ADR-0008](0008-du-lieu-tuyet-doi-o-thiet-bi.md) mục 2.2, [`LEGAL_COMPLIANCE.md`](../LEGAL_COMPLIANCE.md), phiếu XD-0126

## 1. Bối cảnh

ADR-0071 chỉ cho giáo viên và quản trị viên được cấp quyền có tài khoản, và cấm đăng ký tự do. Phiếu XD-0126 báo hướng mới: TsuClass thành nền tảng giáo dục mở, giáo viên, phụ huynh và học sinh kể cả tiểu học đều đăng nhập bằng Google,
người dùng tự tạo lớp, về sau gửi bài viết và có ô tài trợ.

Quyết định "không cần phụ huynh xác nhận" ở ADR-0071 mục 2.7 được đưa ra khi chỉ nhà trường dùng và học sinh không có tài khoản. Mở cho mọi người thì phải xét lại. Kết quả đối chiếu văn bản:

| Văn bản | Nội dung | Mức chắc chắn |
| --- | --- | --- |
| Luật 91/2025/QH15 Điều 9, Điều 24 | Người đại diện theo pháp luật thực hiện quyền thay trẻ; sự đồng ý phải rõ ràng, theo từng mục đích, chứng minh được, im lặng không phải là đồng ý | Đã đọc nội dung điều |
| Nghị định 56/2017/NĐ-CP Điều 33, 36 | Tên, tuổi, trường, lớp, kết quả học tập là bí mật đời sống riêng tư của trẻ; đưa lên mạng cần cha mẹ hoặc người chăm sóc đồng ý, và cả trẻ từ đủ 7 tuổi | Đã đọc ở bản thứ cấp, chưa đối chiếu hiệu lực ở cơ sở dữ liệu nhà nước |
| Nghị định 147/2024/NĐ-CP Điều 3, 24, 25 | Nơi người dùng tự đăng, trao đổi với nhau là mạng xã hội; chỉ cơ quan, tổ chức, doanh nghiệp được cung cấp, và phải có giấy phép hoặc giấy xác nhận thông báo. Không có ngoại lệ cho nhóm kín hay bài duyệt trước | Đã đọc nội dung điều; việc TsuClass có thuộc diện này không là suy luận |
| Trang trợ giúp của Google | Ở Việt Nam, từ 15 tuổi mới tự quản tài khoản Google; nhỏ hơn cần phụ huynh | Đã đọc |

Đây là nội dung tra cứu để chọn thiết kế, không phải ý kiến của luật sư.

## 2. Đề xuất

### 2.1. Ai có tài khoản

| Vai trò | Vào bằng | Làm được |
| --- | --- | --- |
| Khách | Không cần | Dùng nội dung và trò chơi, dữ liệu chỉ ở thiết bị |
| Giáo viên, người từ 18 tuổi | Google, tự đăng ký | Tạo một lớp chủ nhiệm, duyệt yêu cầu tham gia, mở phòng PIN |
| Phụ huynh, người giám hộ | Google, tự đăng ký | Tạo hồ sơ cho con, xin vào lớp thay con, xem, sửa, xoá, rút đồng ý |
| Học sinh | Mã PIN, hoặc hồ sơ do phụ huynh mở | Chơi và làm bài. Không có tài khoản riêng, không có nút tự đăng ký |
| Quản trị viên trường | Như ADR-0071 | Như ADR-0071, sau khi quản trị hệ thống duyệt đơn đăng ký trường |

- Người đăng ký tự khai đủ 18 tuổi. Chỉ xin `openid email`, `MUST NOT` xin thêm `profile`; tên hiển thị do người dùng tự nhập.
- Phụ huynh mở hồ sơ của con trên thiết bị của con bằng mã hoặc liên kết dùng một lần. Phiên đó chỉ thấy phần của con, không vào được tài khoản phụ huynh.
- Tài khoản Google riêng của học sinh là bước sau, cần sửa ADR này.

### 2.2. Sự đồng ý của phụ huynh

- Phụ huynh tạo hồ sơ cho con thì phải tự bấm đồng ý cho từng mục đích, không đánh dấu sẵn. Học sinh từ đủ 7 tuổi bấm đồng ý ở màn riêng, lời ngắn và dễ hiểu.
- Máy chủ lưu ai đồng ý, lúc nào, bản nội dung nào. Rút đồng ý thì xoá theo thời hạn của ADR-0071 mục 2.5.
- Lớp tự tạo: giáo viên chỉ nhập được tên gọi hoặc số thứ tự. Họ tên, năm sinh và điểm gắn với học sinh chỉ lưu khi có hồ sơ do phụ huynh tạo.
- Lớp của trường đã được duyệt: giữ quyết định của chủ dự án ở ADR-0071 mục 2.7.

### 2.3. Dữ liệu tối thiểu

- Giáo viên: tên hiển thị, email, mã `sub`, lớp. Phụ huynh: tên hiển thị, email, mã `sub`, quan hệ với con, nhật ký đồng ý.
- Học sinh trong hồ sơ do phụ huynh tạo: tên, năm sinh, lớp, điểm. Không lưu ngày sinh đầy đủ.
- Những thứ ADR-0071 mục 2.3 cấm thu vẫn cấm. Bên xử lý vẫn là ba bên ở ADR-0071 mục 2.4.

### 2.4. Lớp tự tạo

- Chỉ vào bằng liên kết hoặc mã lớp, `MUST` chặn máy tìm kiếm lập chỉ mục, `MUST NOT` đặt tên như một trường. Chỉ trường đã duyệt mang dấu "đã xác minh".
- Khách có liên kết thấy tên lớp và tên hiển thị của giáo viên. Chỉ thành viên đã duyệt thấy danh sách lớp, và phụ huynh chỉ thấy điểm của con mình.
- Giới hạn: một lớp chủ nhiệm, tham gia tối đa 10 lớp, 5 yêu cầu đang chờ, bị từ chối thì 7 ngày sau mới xin lại, sĩ số mặc định 60.
- `MUST NOT` có tin nhắn, bình luận, bảng tin hay trang cá nhân giữa người dùng.

### 2.5. Bài viết và tài trợ

- **Bài viết do người dùng gửi: chưa mở.** Kể cả khi duyệt trước, tính năng này có thể biến website thành mạng xã hội, loại mà cá nhân không được cung cấp. Mở lại khi chủ dự án đã có ý kiến của luật sư hoặc có tổ chức đứng tên, và sửa ADR này.
  Trong lúc chờ, chỉ đội ngũ phát triển đăng bài.
- **Ô tài trợ: cho phép**, với điều kiện cố định, có nhãn "Tài trợ", thuộc ngành giáo dục, tự quản. `MUST NOT` dùng mạng quảng cáo, mã theo dõi, dữ liệu người dùng để chọn nội dung, hoặc hiện ở màn hình học sinh.
  Liên kết ra ngoài theo quy tắc modal của `PRODUCT_POLICY.md`.

## 3. Trước khi mở đăng ký tự do

1. Đạt ba điều kiện của ADR-0071 mục 2.6, cộng phép thử: phụ huynh A không đọc được dữ liệu con của phụ huynh B; phiên của học sinh không vào được tài khoản phụ huynh; giáo viên lớp tự tạo không lưu được họ tên học sinh chưa có hồ sơ phụ huynh.
2. Trang quyền riêng tư, điều khoản và nội dung đồng ý viết xong, có kênh báo cáo và yêu cầu xoá.
3. Chủ dự án biết luật có quy định về hồ sơ đánh giá tác động xử lý dữ liệu (Luật 91/2025 Điều 21). Agent không tự gửi hồ sơ và không coi đây là điều kiện chặn (ADR-0062).

## 4. Phương án khác

- **Học sinh tự đăng nhập Google ngay**: đa số học sinh tiểu học và THCS chưa đủ tuổi tự quản tài khoản Google, và đăng nhập Google không chứng minh được cha mẹ đồng ý.
- **Không hỏi phụ huynh**: ít bước hơn, nhưng trái với nội dung Luật 91/2025 và Nghị định 56/2017 đã nêu ở mục 1, trong khi ai cũng có thể tạo lớp.
- **Giữ nguyên ADR-0071**: ít rủi ro nhất, nhưng không thành nền tảng mở.

## 5. Hệ quả

- Được duyệt thì phát hành `MINOR`, sửa ADR-0071 mục 2.1 và 2.7, ADR-0008 mục 2.2 và `AGENTS.md` mục 7.2 trong cùng PR. Danh sách máy chủ ở ADR-0071 mục 4 không đổi.
- Thêm một bước cho phụ huynh, đổi lại học sinh không cần tài khoản và dữ liệu trẻ em chỉ được lưu khi có người đồng ý.
