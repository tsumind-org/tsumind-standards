# ADR-0075: Máy chủ xếp hạng trò chơi dùng chung

- **Trạng thái**: ĐÃ CHẤP NHẬN - chủ dự án giao agent tự chọn phương án ngày 02/01/2027, sau khi nhận bốn đề xuất ở `GAME_LEADERBOARD.md` mục 8
- **Ngày**: 02/01/2027
- **Liên quan**: [ADR-0072](0072-tro-choi-dang-nhap-google-va-che-do-khach.md) mục 2.4, 2.6; [ADR-0070](0070-sao-luu-van-choi-vao-google-drive-cua-nguoi-choi.md); [ADR-0008](0008-du-lieu-tuyet-doi-o-thiet-bi.md); thiết kế ở [`GAME_LEADERBOARD.md`](../GAME_LEADERBOARD.md)

## 1. Bối cảnh

ADR-0072 cho trò chơi xếp hạng người chơi đã đăng nhập Google, nhưng chỉ sau khi có thiết kế máy chủ và cổng kiểm. Cổng hiện chặn mọi cách lấy định danh Google trong trò chơi.

## 2. Quyết định

1. Một máy chủ dùng chung cho mọi trò chơi: `rank.tsumind.com`. Kiến trúc, dữ liệu, thời hạn lưu và mô hình đe doạ theo `GAME_LEADERBOARD.md`.
2. Chỉ trò chơi khai từ 13 tuổi trở lên. Trong đó chỉ người chơi từ đủ 16 tuổi được gửi điểm; người khác dùng bảng điểm trên máy.
3. Biệt danh chọn từ danh sách có sẵn, không gõ tự do.
4. Dữ liệu xoá sau 12 tháng không đăng nhập, hoặc ngay khi người chơi yêu cầu.
5. Bản đầu dùng gói miễn phí của Cloudflare, chưa thuê máy chủ tại Việt Nam. Phần luật tính điểm tách khỏi phần gắn với Cloudflare để chuyển được.
6. Chỉ trò chơi có dòng ở mục 4 được gọi máy chủ này. Agent tự thêm dòng bằng PR của bộ quy ước khi trò chơi đã: chốt nhóm tuổi từ 13 trở lên đúng với nội dung và hình ảnh thật;
   có dòng ở mục 4 ADR-0070; có test chế độ khách không gọi máy chủ. Khai tuổi cao hơn thực tế để được xếp hạng là vi phạm.

## 3. Cổng kiểm

`network-egress.json` khai `"game_leaderboard": {"adr", "hosts": ["rank.tsumind.com"], "audience": "13+", "purpose"}`, kèm `game_cloud_save` vì dùng chung đăng nhập Google. `check-network-egress.sh`:

- sản phẩm `MUST` có dòng ở mục 4; ADR của repo `MUST` nhắc ADR-0075;
- chỉ khi có khối này mới được dùng `openid` và ID token; `email`, `profile` và ghi ID token ra nơi lưu thường vẫn trượt;
- app chưa khai mà nhắc `rank.tsumind.com` thì trượt, kể cả khi đã khai miền cha `tsumind.com`;
- `http://`, `Uri.http` và tên miền con của máy chủ này đều trượt; không khai máy chủ này ở danh sách khác.

Cổng tĩnh không kiểm được: điểm chỉ gửi sau đăng nhập, bước hỏi tuổi, việc xoá dữ liệu, quyền ở máy chủ. Cần test của repo và rà độc lập.

## 4. Trò chơi được duyệt

| Trò chơi | `product` | Ngày thêm |
| --- | --- | --- |

Chưa có trò chơi nào: nhóm tuổi của từng trò chơi chốt ở Phase TC0.

## 5. Phương án đã loại

- **Google Play Games Services**: chỉ chạy trên Android, kèm hồ sơ người chơi và thống kê.
- **Mỗi trò chơi một máy chủ**: nhân số khoá, số nơi giữ dữ liệu và số nơi phải xoá.
- **Cho gõ biệt danh tự do**: phải có lọc, báo cáo và người xử lý.
- **Mở cho trò chơi có trẻ em**: cần luồng xin đồng ý của cha mẹ, và có thể trái chính sách Gia đình của Google Play.

## 6. Hệ quả

- (+) Một nơi giữ dữ liệu, một bộ test, một cổng kiểm.
- (-) Hệ giữ dữ liệu cá nhân của người chơi, dù rất ít.
- (-) Kiến trúc bản đầu chưa đáp ứng yêu cầu máy chủ tại Việt Nam (`GAME_LEADERBOARD.md` mục 2).
