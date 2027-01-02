# Xếp hạng trò chơi dùng chung - thiết kế

- **Trạng thái**: đã duyệt ngày 02/01/2027 ([ADR-0075](adr/0075-may-chu-xep-hang-tro-choi.md)). Máy chủ chưa chạy; trò chơi chỉ được gửi điểm khi có dòng ở mục 4 ADR đó.
- **Cập nhật**: 02/01/2027. Căn cứ: [ADR-0072](adr/0072-tro-choi-dang-nhap-google-va-che-do-khach.md) mục 2.4, 2.6; `PLAN.md` Phase TC1.

## 1. Phạm vi

Một máy chủ nhận điểm của người chơi đã đăng nhập Google và trả bảng xếp hạng theo từng trò chơi. Không có: trò chuyện, kết bạn, ảnh đại diện, vật phẩm, thông báo, quảng cáo, thống kê hành vi.
Chế độ khách không gọi máy chủ này.

## 2. Điều kiện mở

**Kỹ thuật, `MUST` đủ trước khi mở cho người dùng thật:** trang quyền riêng tư, mục An toàn dữ liệu, nút và trang xoá dữ liệu khớp mục 5; cách ly theo nhóm tuổi ở mục 3; phép thử ở mục 7 đạt.

**Pháp lý, không chặn Phase:** chủ dự án tự quyết thời điểm mở và tự xử lý nghĩa vụ (ADR-0062). Agent không nộp hồ sơ, không ghi là đã được cấp phép. Các điểm đã xác minh:

| Nghĩa vụ | Căn cứ |
| --- | --- |
| Giấy tờ phát hành của doanh nghiệp | NĐ 147/2024 Điều 37; `LEGAL_COMPLIANCE.md` mục 4.4 |
| Ít nhất một hệ thống máy chủ đặt tại Việt Nam. Cloudflare D1 chỉ cho gợi ý vùng, không có lựa chọn Việt Nam, nên kiến trúc ở mục 4 chưa đáp ứng | NĐ 147/2024 Điều 54 khoản 1 |
| Đăng ký và xác thực người chơi, gồm người dưới 16 và dưới 18 tuổi. Đăng nhập Google không thay được | NĐ 147/2024 Điều 54, 56 |

## 3. Ai được xếp hạng

| Loại trò chơi | Xếp hạng trên hệ thống |
| --- | --- |
| Chủ yếu cho trẻ em | Không. Chỉ có bảng điểm trên máy |
| Cho cả trẻ em và người lớn | Không mở. Google buộc trò chơi dùng được toàn bộ mà không cần đăng nhập; xếp hạng chỉ cho người đăng nhập có thể trái yêu cầu này |
| Khai từ 13 tuổi trở lên | Chỉ người chơi từ đủ 16 tuổi theo bước hỏi tuổi trung lập. Người dưới 16 tuổi dùng bảng điểm trên máy |

Cách này bỏ được luồng xin đồng ý của cha mẹ ở bản đầu. Câu trả lời về tuổi chỉ giữ trên máy. Hạn chế: tuổi do người chơi tự khai.

## 4. Kiến trúc

Trò chơi -> Worker (`rank.tsumind.com`) -> D1, gợi ý vùng châu Á - Thái Bình Dương. Luật tính điểm và truy vấn tách khỏi phần gắn với Cloudflare,
để chuyển được sang máy chủ tại Việt Nam mà không sửa trò chơi.

1. Trò chơi xin một mã thách thức dùng một lần, sống 5 phút.
2. Trò chơi đăng nhập Google với quyền `openid`, đưa mã đó vào `nonce`.
3. Máy chủ kiểm chữ ký, `iss`, `aud`, `exp`, `nonce`, đánh dấu mã đã dùng, rồi cấp phiên ngẫu nhiên sống 1 giờ. Máy chủ chỉ lưu băm của phiên, không lưu ID token hay `sub`.
4. Bắt đầu ván: máy chủ cấp mã ván và hạt giống ngẫu nhiên.
5. Kết thúc ván: trò chơi gửi điểm và tóm tắt ván. Máy chủ chạy lại ván rồi mới ghi điểm cao mới; tóm tắt ván không được lưu. Mỗi mã ván chỉ nhận một lần.

Mỗi trò chơi có `aud` riêng. Phiên của trò chơi này không dùng được cho trò chơi khác.

### 4.1. Hạn mức

Gói miễn phí, đọc ngày 02/01/2027: Worker [100.000 yêu cầu/ngày, 10 ms CPU mỗi yêu cầu](https://developers.cloudflare.com/workers/platform/limits/); D1
[100.000 hàng ghi/ngày, 5 triệu hàng đọc/ngày](https://developers.cloudflare.com/d1/platform/pricing/). Hạn mức dùng chung với dịch vụ khác của cùng tài khoản.

- Dành cho xếp hạng tối đa 20.000 yêu cầu/ngày. Một ván dùng 2 yêu cầu, nên khoảng 8.000 ván/ngày, phần còn lại cho đăng nhập và xem bảng.
- Mỗi tài khoản có trần riêng trong ngày cho đăng nhập, ván, xem hạng và đổi biệt danh, kiểm trước trần chung. Xoá dữ liệu rồi đăng nhập lại không đặt lại trần này.
- Chạm trần chung hay đang tạm ngừng thì chỉ chặn người chơi mới và điểm. Người chơi cũ vẫn `MUST` đăng nhập được để xem và xoá dữ liệu của mình.
- Trò chơi xem bảng tối đa 5 phút một lần, không hỏi liên tục. Chạm trần thì ngừng nhận điểm tới hôm sau, trò chơi vẫn chơi bình thường.
- Thời gian CPU của bước kiểm chữ ký và số hàng ghi thật của mỗi ván: `MUST` đo ở bản thử trước khi chốt con số trên.

## 5. Dữ liệu

| Dữ liệu | Nội dung | Thời hạn |
| --- | --- | --- |
| Nhận tài khoản | HMAC-SHA256 của `sub`, tách theo trò chơi; phiên bản khoá; mã nội bộ ngẫu nhiên | Tới khi người chơi xoá, hoặc 12 tháng không đăng nhập |
| Biệt danh | Ghép từ danh sách từ có sẵn và số ngẫu nhiên | Như trên |
| Điểm cao nhất | Điểm, thời điểm | Như trên |
| Ván đang chơi | Mã ván, hạt giống, lúc bắt đầu | Xoá ngay khi gửi điểm; ván bỏ dở tối đa 2 ngày |
| Bộ đếm trong ngày | HMAC của `sub` như trên, loại thao tác, số lần | Tối đa 2 ngày, **kể cả khi người chơi đã xoá dữ liệu**, để không né được trần |
| Mã thách thức, phiên | Băm | 5 phút và 1 giờ, dọn hằng ngày |

- Không lưu email, tên, ảnh, tuổi, mã thiết bị. Ứng dụng không ghi địa chỉ IP; nhà cung cấp hạ tầng có xử lý IP để chuyển yêu cầu và trang quyền riêng tư `MUST` nói rõ.
- HMAC của `sub` vẫn là dữ liệu cá nhân, không phải dữ liệu ẩn danh.
- **Biệt danh**: bản đầu người chơi đổi bằng cách chọn lại từ danh sách, không gõ tự do. Nhờ vậy không có nội dung do người chơi viết phải lọc và xử lý báo cáo. Cho gõ tự do thì phải có lọc, báo cáo và người xử lý trước.
- **Xoá**: nút trong trò chơi xoá ngay mọi hàng ở bảng trên, trừ bộ đếm trong ngày và băm của mã thách thức (không nối được với người chơi). Trang quyền riêng tư `MUST` ghi bộ đếm này. Website có trang xoá, đăng nhập bằng chuyển hướng phía máy chủ, không nạp thư viện của Google. Bản khôi phục của D1 còn tối đa [7 ngày](https://developers.cloudflare.com/d1/platform/limits/) ở gói miễn phí, trang quyền riêng tư `MUST` ghi điều này.

### 5.1. Xoay khoá HMAC

Máy chủ không lưu `sub` nên không tính lại hàng loạt được. Điểm gắn với mã nội bộ, còn HMAC chỉ dùng để tìm ra mã đó:

1. Thêm khoá mới. Ai đăng nhập thì tìm bằng khoá mới, không thấy thì tìm bằng khoá cũ rồi ghi lại theo khoá mới. Thứ hạng giữ nguyên.
2. Xoay thường lệ: giữ khoá cũ 12 tháng, bằng thời hạn lưu, nên không ai đang chơi bị mất hạng.
3. Nghi lộ khoá: rút còn 30 ngày, báo trong trò chơi; sau đó xoá khoá cũ và các hàng chưa chuyển. Lập phiếu `XK`.

Khoá cất theo `SECURITY_BASELINE.md` mục 12, không nằm trong repo hay cơ sở dữ liệu.

## 6. Mô hình đe doạ

| Đe doạ | Biện pháp | Còn lại |
| --- | --- | --- |
| Gửi điểm giả | Mã ván do máy chủ cấp, hạt giống, trần điểm theo thời gian, thứ tự sự kiện; mọi điểm cao mới chỉ được ghi sau khi chạy lại ván từ tóm tắt ra đúng điểm | Trò chơi chạy trên máy người chơi nên không chặn được hết. Xếp hạng không có giải thưởng |
| Dùng lại yêu cầu cũ | Mã thách thức và mã ván dùng một lần | - |
| ID token của ứng dụng khác | Kiểm `aud` theo từng trò chơi, `iss`, `exp`, `nonce` | - |
| Lộ cơ sở dữ liệu | Không email, tên, `sub`; phiên chỉ lưu băm; khoá để nơi khác | Lộ cả khoá thì người biết sẵn `sub` dò được một tài khoản |
| Làm cạn hạn mức | Giới hạn theo nguồn trước bước kiểm chữ ký, không lưu IP; giới hạn theo tài khoản ngay sau bước đó; trần mỗi ngày theo tài khoản và chung; công tắc tắt | Vẫn có thể ngừng nhận điểm trong ngày |
| Xem hay xoá dữ liệu người khác | Mã người chơi lấy từ phiên, không nhận từ trò chơi; bảng công khai chỉ có hạng, biệt danh, điểm | - |
| Lộ dữ liệu qua nhật ký | Không ghi token, mã người chơi hay nội dung yêu cầu | - |

## 7. Cổng mạng và phép thử

`network-egress.json` có khối `game_leaderboard` (ADR-0075 mục 3): máy chủ, tệp ADR, nhóm tuổi khai, mục đích. `check-network-egress.sh`:

- Có khối và trò chơi có tên trong bảng cho phép thì mới được dùng `openid` và ID token. `email`, `profile` vẫn bị cấm.
- Trò chơi chủ yếu cho trẻ em, hoặc cho cả trẻ em và người lớn, mà có khối này thì trượt.
- Tên miền trong mã khác tên miền đã khai thì trượt.

Phép thử bắt buộc: mỗi trường hợp token sai đều bị từ chối; gửi lại mã ván; điểm vượt trần; phiên của trò chơi khác; xoay khoá giữ hạng; xoá xong chỉ còn bộ đếm trong ngày;
chế độ khách không gọi máy chủ; máy chủ ngừng thì trò chơi vẫn chơi được.

## 8. Đã chốt ngày 02/01/2027

Chủ dự án giao agent tự chọn phương án sau khi nhận bốn đề xuất: chỉ trò chơi khai từ 13 tuổi và người chơi từ đủ 16 tuổi; biệt danh chọn từ danh sách; giữ dữ liệu 12 tháng kể từ lần đăng nhập cuối;
chưa thuê máy chủ tại Việt Nam ở bản đầu. Đổi một trong bốn điểm thì sửa ADR-0075.
