# ADR-0072: Mọi trò chơi có đăng nhập Google và chế độ khách

- **Trạng thái**: ĐÃ CHẤP NHẬN - chủ dự án yêu cầu trực tiếp 02/01/2027 ở phiên bộ quy ước
- **Ngày**: 02/01/2027
- **Liên quan**: [ADR-0008](0008-du-lieu-tuyet-doi-o-thiet-bi.md), [ADR-0070](0070-sao-luu-van-choi-vao-google-drive-cua-nguoi-choi.md),
  [`INSTALL_LOCATIONS.md`](../INSTALL_LOCATIONS.md) mục 1, [`LEGAL_COMPLIANCE.md`](../LEGAL_COMPLIANCE.md)

## 1. Bối cảnh

Người chơi có tài khoản Google cần được xếp hạng và giữ tiến độ khi đổi máy. Người không có tài khoản vẫn phải chơi đủ và lưu được điểm.

Lời chủ dự án ngày 02/01/2027 (nguyên văn phần quyết định):

> "bắt buộc mọi lập trình viên/agent trong quá trình xây dựng/phát triển các dự án/project/repo/phần mềm/tool/app trò chơi phải tuân thủ
> nguyên tắc xây dựng/phát triển hoàn thiện tính năng đăng nhập bằng tài khoản Google và tính năng "Không có tài khoản, tham gia chế độ
> khách" nhưng chế độ khách sẽ không được xếp hạng/đồng bộ dữ liệu trên hệ thống [...] (hoặc có thể sử dụng tên nút chuyên nghiệp hơn [...])"

Cùng ngày, theo phiên ở máy `asus` ghi lại: điểm số và xếp hạng của chế độ khách sẽ bị xoá khi xoá hoặc cài lại app. Câu này chỉ nói về chế độ
khách; dữ liệu của tài khoản vẫn theo quy tắc chung.

## 2. Quyết định

Áp cho **mọi** sản phẩm là trò chơi, trên mọi nền tảng đang phát triển, trừ bản chạy trên trình duyệt (mục 2.3), bản chủ yếu dành cho trẻ em và bản chưa chắc về chính sách Gia đình (mục 2.6): các loại này chỉ có chế độ khách. Lập trình viên và agent `MUST` hoàn thiện cả hai lối vào.

### 2.1. Màn hình chọn lối vào

- Lần mở đầu tiên hiện hai nút ngang hàng: **"Đăng nhập bằng Google"** và **"Chơi với tư cách khách"**. Bản quốc tế `.global` dịch hai nhãn
  này sang ngôn ngữ của bản đó, giữ nguyên nghĩa.
- Bản chạy trên trình duyệt chưa có đăng nhập (mục 2.3): vào thẳng chế độ khách, không hiện nút đăng nhập.
- Dưới nút khách có một dòng: "Điểm chỉ lưu trên máy này, không đồng bộ. Gỡ trò chơi là mất." Khi đã có xếp hạng (mục 2.4) thêm chữ "không xếp hạng".
- Đã chọn khách thì `MUST NOT` hỏi hay nhắc đăng nhập lại. Nút đăng nhập còn ở Cài đặt và màn hình bảng xếp hạng.
- Trước khi mở trang của Google có hộp thoại ngắn: gửi gì, lưu ở đâu, xoá thế nào. Không mạng thì lối khách vẫn chạy.
- Trò chơi cho cả trẻ em và người lớn theo mục 2.6, áp cho mọi chỗ có nút đăng nhập.
- Không nhà cung cấp nào khác. Facebook vẫn bị cấm.

### 2.2. Chế độ khách

- Chơi đủ mọi nội dung. Điểm, kỷ lục, tiến độ và bảng điểm trên máy chỉ lưu ở thiết bị.
- `MUST NOT` gọi mạng tới Google hay máy chủ xếp hạng, không cấp định danh, không xếp hạng trên hệ thống, không đồng bộ.
- Gỡ hoặc cài lại trò chơi thì dữ liệu khách mất. Android: `allowBackup="false"`. Windows: trình gỡ cài đặt xoá thư mục dữ liệu khách
  (ngoại lệ của `INSTALL_LOCATIONS.md` mục 1 điểm 3). Website: mất khi xoá dữ liệu trình duyệt.
- Android thêm `dataExtractionRules` chặn chuyển dữ liệu máy sang máy. Trình gỡ Windows chỉ xoá khi người dùng gỡ thật, không xoá khi chạy
  trong lúc cập nhật. Bản Scoop hay di động không chạy trình gỡ, nên Cài đặt `MUST` có nút "Xoá dữ liệu trên máy này".
- Dữ liệu tách riêng cho khách và cho từng tài khoản. Đăng nhập tài khoản khác `MUST NOT` tự ghép dữ liệu của tài khoản trước; ghép dữ liệu
  khách chỉ sau khi người chơi xác nhận. Đăng xuất không biến dữ liệu tài khoản thành dữ liệu khách.
- **Cập nhật** phiên bản `MUST NOT` làm mất dữ liệu khách.
- Nhận ra tài khoản mà không lấy định danh: app sinh một mã ngẫu nhiên, cất trong `appDataFolder` của người chơi và dùng mã đó đặt tên kho
  trên máy. `MUST NOT` lưu email, tên hay `sub` vào việc này.
- Nút "Xoá bản sao lưu trên Drive" xoá nội dung ván chơi nhưng giữ mã này (hộp thoại `MUST` nói rõ còn giữ mã nhận kho và có lựa chọn xoá cả mã), để lần đăng nhập sau mở lại đúng kho trên máy. "Ngắt kết nối" cũng
  giữ kho trên máy. Drive trống mà máy còn kho của một tài khoản thì `MUST` hỏi người chơi có dùng lại kho đó không, `MUST NOT` lặng lẽ tạo kho mới.
- Dữ liệu đã có trên máy khi nâng lên bản có hai lối vào, mà chưa đăng nhập, là dữ liệu khách. Ghi chú phát hành `MUST` nói rõ từ bản này
  gỡ trò chơi là mất.
- Gỡ trò chơi xoá mã truy cập trong kho khoá; kho của tài khoản theo quy tắc chung của `INSTALL_LOCATIONS.md`.
- "Không đồng bộ" nghĩa là không gửi lên Drive hay máy chủ. Xuất, nhập tệp và TsuLink vẫn được.
- Bản Scoop và di động ghi thêm dưới nút khách: xoá bằng nút trong Cài đặt.
- Khách đăng nhập sau: giữ dữ liệu trên máy, được sao lưu khi đã xác nhận ghép, nhưng điểm đạt ở chế độ khách không đưa lên bảng xếp hạng.
  Điểm khách mang dấu nguồn gốc, giữ qua sao lưu và khôi phục; chỉ ván bắt đầu sau khi đăng nhập mới được gửi, máy chủ vẫn tự kiểm.

### 2.3. Đăng nhập Google: sao lưu

Theo ADR-0070 (thư mục `drive.appdata`, không máy chủ của hệ). Yêu cầu ở mục 1 là "bắt buộc mọi [...] trò chơi" nên hiểu là
chủ dự án đã duyệt cho mọi trò chơi: khi làm, agent thêm dòng vào bảng
mục 4 ADR-0070 trong PR của bộ quy ước, không cần hỏi lại. Thứ tự bắt buộc: PR thêm dòng, phát hành bộ quy ước, repo trò chơi đồng bộ,
rồi mới dựng được (cổng đọc bảng ở `.standards/`). `check-central-login.sh` khai ngoại lệ theo ADR-0070 mục 3. Mục này thay ADR-0070 ở điểm "nút đăng nhập chỉ nằm trong Cài đặt".

**Trò chơi chạy trên trình duyệt: chưa làm đăng nhập.** Thư viện đăng nhập của Google cho web là mã tải từ máy chủ Google lúc chạy, trái
ADR-0008 mục 2.2. Cổng mạng bắt đoạn nạp thư viện viết thẳng trong mã, nhưng KHÔNG thấy phần gói `google_sign_in_web` tự nạp lúc chạy. Vì vậy
bản web `MUST` có CSP không cho tải từ máy chủ Google và có phép thử rằng mở trang không gọi máy chủ Google nào. Muốn mở thì phải có ADR chốt luồng riêng. Khi đó vẫn giữ: mã truy cập chỉ ở bộ nhớ (không
`localStorage`, không cookie), CSP chỉ mở máy chủ Google cần dùng, không One Tap, không tự bật đăng nhập.

Mỗi trò chơi, và bản quốc tế `.global` của nó, dùng **dự án Google Cloud riêng** để hai bản không đọc được dữ liệu sao lưu của nhau
(ADR-0069 mục 2.2). Trang quyền riêng tư của bản quốc tế nêu cả đăng nhập và sao lưu Drive.

### 2.4. Đăng nhập Google: xếp hạng trên hệ thống

Xếp hạng cần máy chủ nhận dữ liệu người chơi, là đường mạng mới. Điều kiện:

1. Dữ liệu tối thiểu: mã người chơi là HMAC-SHA256 của `sub` Google với khoá chỉ có ở máy chủ, tách theo từng trò chơi, không công khai;
   biệt danh; điểm; thời điểm. Không email, tên thật, ảnh. Biệt danh mặc định ngẫu nhiên, đổi bằng cách chọn lại từ danh sách
   có sẵn, không gõ tự do; có thời hạn lưu (ADR-0075).
2. Quyền Google thêm duy nhất là `openid`. Máy chủ kiểm chữ ký, `iss`, `aud`, `exp`, `nonce` của ID token rồi tự tính mã người chơi, không
   nhận mã do máy gửi; không tin điểm do máy gửi lên mà không kiểm.
3. Người chơi xoá được dữ liệu xếp hạng ngay trong trò chơi và trên website (yêu cầu của cửa hàng).
4. Trang quyền riêng tư, mục An toàn dữ liệu và hồ sơ cửa hàng khai đúng việc này.
5. Máy chủ dùng gói miễn phí, vùng gần Việt Nam. Thiết kế một lần, dùng chung (Phase TC1 ở `PLAN.md`), kèm sửa `check-network-egress.sh`.
   Trò chơi chưa có dòng ở mục 4 [ADR-0075](0075-may-chu-xep-hang-tro-choi.md) thì `MUST NOT` gửi điểm đi đâu; bảng điểm chỉ ở máy.

### 2.5. Pháp lý khi phát hành trò chơi tại Việt Nam

Đã đối chiếu văn bản gốc ngày 02/01/2027, chi tiết ở [`LEGAL_COMPLIANCE.md`](../LEGAL_COMPLIANCE.md) mục 4.4. Nghị định 147/2024/NĐ-CP còn hiệu lực. Theo chữ của Điều 37, trò chơi tải về, không
tương tác với máy chủ là loại G4: cũng chỉ doanh nghiệp được phát hành, khi có Giấy chứng nhận cung cấp dịch vụ và Giấy xác nhận thông báo phát hành. Nghĩa vụ này
**không phụ thuộc** việc trò chơi có đăng nhập hay không (một điểm về định nghĩa dịch vụ còn cần luật sư xác nhận). Xếp hạng trên máy chủ nhiều khả năng thành loại G2. Trò chơi thuộc diện áp dụng thì
phần đăng ký người chơi phải theo nghị định, không dùng nguyên khuôn ở mục 2.2.

Dữ liệu người chơi còn theo Luật 91/2025. Chủ dự án `MUST` nhận kết luận này và chọn hướng trước lần phát hành đầu có nút đăng nhập tại Việt Nam (Phase TC0) và trước khi mở
xếp hạng (Phase TC1). Agent không tự nộp hồ sơ (ADR-0062).

Chủ dự án nhận kết luận ngày 02/01/2027 và chốt: việc xây dựng, phát triển mọi trò chơi tiếp tục liên tục, không gián đoạn.

### 2.6. Trẻ em

Không hỏi tuổi chỉ để bật đăng nhập sao lưu (ADR-0070 mục 2.6). Nhóm tuổi khai trên cửa hàng phải đúng với nội dung thật. Trò chơi khai có
người chơi dưới 13 tuổi thì theo chính sách Gia đình của Google Play: đọc lại chính sách đó và ghi ngày đọc trước khi bật đăng nhập; chưa chắc
thì bản đó chỉ có chế độ khách. Bản quốc tế có quảng cáo chỉ dành cho người từ 13 tuổi (ADR-0069 mục 2.3). Xếp hạng giữ dữ liệu trên máy chủ nên trẻ em cần người đại diện đồng ý
(`LEGAL_COMPLIANCE.md`; NĐ 147/2024: dưới 16 tuổi do cha mẹ hoặc người giám hộ đăng ký, dưới 18 tuổi giới hạn giờ chơi). Vì vậy xếp hạng chỉ mở theo [ADR-0075](0075-may-chu-xep-hang-tro-choi.md) mục 2: trò chơi khai từ 13 tuổi, người chơi từ đủ 16 tuổi; không có luồng xin đồng ý của cha mẹ.

Đã đọc ngày 02/01/2027 ([chính sách dữ liệu của Google API](https://developers.google.com/terms/api-services-user-data-policy), [chính sách Gia đình của Google Play](https://support.google.com/googleplay/android-developer/answer/9893335)):

- Trò chơi **chủ yếu dành cho trẻ em**: Google không cho dùng đăng nhập Google hay API nào đọc dữ liệu tài khoản Google. Bản đó `MUST` chỉ có chế độ khách.
- Trò chơi cho **cả trẻ em và người lớn**: đăng nhập chỉ được là tuỳ chọn, chơi được toàn bộ mà không cần đăng nhập. Trên Google Play, nút đăng nhập `MUST` nằm sau bước hỏi tuổi trung lập
  (không gợi ý đáp án) và không hiện cho trẻ em. Bước này thay câu "không hỏi tuổi" ở trên cho riêng loại này; tuổi chỉ dùng trên máy, không gửi đi.
  Google còn cho cách khác (không thu dữ liệu của trẻ); hệ chọn bước hỏi tuổi vì dễ kiểm. Loại này không mở xếp hạng ([ADR-0075](0075-may-chu-xep-hang-tro-choi.md) mục 2): xếp hạng chỉ cho người đăng nhập có thể trái yêu cầu "chơi được toàn bộ".
- Trò chơi chỉ khai từ 13 tuổi trở lên: theo mục 2.1. Nhóm tuổi phải đúng với nội dung và hình ảnh, khai cao hơn để né chính sách là vi phạm.

### 2.7. Sửa điểm nào của ADR cũ

| ADR | Điểm sửa | Giữ nguyên |
| --- | --- | --- |
| ADR-0008 mục 2.1, 2.2, 2.7 | Trò chơi được đăng nhập Google; xếp hạng là đường mạng mới, chỉ mở sau Phase TC1 | E1-E5, cấm telemetry và SDK theo dõi |
| ADR-0044 mục 4 | Không đổi: danh sách app công việc không dính tới trò chơi | toàn bộ |
| ADR-0070 mục 2.1, 2.2, 2.3, 2.5, 2.6, 4 | Nút ở màn hình đầu; hỏi tuổi với trò chơi cho cả trẻ em và người lớn; thêm quyền `openid` chỉ cho xếp hạng; mã nhận tài khoản trong bản sao lưu; cho phép xếp hạng theo mục 2.4; mọi trò chơi được duyệt sẵn | `drive.appdata`, ba máy chủ Google, cấm Facebook |

- Nơi lưu điểm xếp hạng: máy chủ dùng chung do Phase TC1 thiết kế, **không** phải Drive của người chơi. Chưa có máy chủ thì chưa có xếp hạng.
- `network-egress.json` và cổng mạng: sao lưu dùng khối `game_cloud_save` sẵn có; xếp hạng dùng khối `game_leaderboard` ([ADR-0075](0075-may-chu-xep-hang-tro-choi.md)). Mọi trò chơi
  `MUST` có `network-egress.json`. Với trò chơi đã khai `game_cloud_save`, cổng bắt các cách viết thường gặp của: `openid` và ID token, thư viện
  đăng nhập web của Google, mã truy cập hoặc email ghi vào nơi lưu không mã hoá, miền con của `tsumind.com` chưa khai. Cổng chỉ đọc mã nguồn: không thấy giá trị đi
  qua biến trung gian, tên miền ghép lúc chạy, hay đường dẫn gửi điểm trên tên miền đã khai. Vì vậy trò chơi vẫn `MUST` có phép thử rằng không gửi
  điểm đi đâu.

## 3. Áp dụng

Bản quốc tế theo ADR-0069 cũng là trò chơi, cũng có hai lối vào.

- Làm theo Phase TC0, không chờ xếp hạng (Phase TC1).
- Trò chơi mới: có hai lối vào từ bản đầu. Trò chơi đã có: thêm ở Phase kế tiếp, trước lần phát hành kế (trừ bản vá bảo mật hoặc lỗi nghiêm trọng).
- Test bắt buộc: chế độ khách không có lượt mạng nào tới Google và máy chủ xếp hạng; cập nhật giữ điểm; gỡ cài đặt xoá dữ liệu khách; từ chối
  quyền hay mất mạng không mất dữ liệu; đổi tài khoản không trộn dữ liệu.

## 4. Hệ quả

- (+) Ai cũng chơi được; người có tài khoản giữ được tiến độ và sẽ có xếp hạng.
- (-) Xếp hạng là dữ liệu người dùng đầu tiên mà hệ phải giữ cho trò chơi: thêm nghĩa vụ bảo vệ, xoá dữ liệu và pháp lý.
- (-) Đảo một phần ADR-0070 (không bảng xếp hạng, nút chỉ trong Cài đặt) và thêm ngoại lệ cho ADR-0008.
