# ADR-0073: Khoá khôi phục ở ngăn riêng trên Bitwarden, agent tự lấy khi khôi phục hoặc diễn tập

- **Trạng thái**: CHẤP NHẬN - chủ dự án quyết trong phiên điều phối ngày 02/01/2027, bộ quy ước `v@BAN_KE@`
- **Ngày**: 02/01/2027
- **Thay**:
  - [ADR-0060](0060-kho-khoa-ma-hoa-tren-onedrive.md) mục 2 điểm 4 và mục 3, phần "agent không mở khoá khôi phục", "chủ dự án tự giữ".
  - [ADR-0007](0007-kho-bi-mat-cli-may-agent.md) mục 3 điểm 2: project `tsumind-dieu-phoi` và tài khoản `may-dieu-phoi` đổi việc.
  - [ADR-0052](0052-ba-may-agent-cung-quyen.md) mục 2 điểm 1, phần tài khoản `may-dieu-phoi`.
- **Liên quan**: `SECURITY_BASELINE.md` mục 12.7, 12.12, 12.15; `scripts/kho/README.md`, `scripts/kv/README.md`

## 1. Bối cảnh

Khoá khôi phục mở được mọi mục trong kho khoá (ADR-0060), trừ mục của khách. Trước đây chỉ chủ dự án giữ, nên mỗi lần diễn tập hay khôi phục đều phải chờ chủ dự án tự gõ lệnh, và trên thực tế chưa diễn tập đều.
Chủ dự án đã được nêu rõ rủi ro (khoá này mở mọi khoá ký và token trong kho) và quyết ngày 02/01/2027: Bitwarden có một ngăn riêng chỉ chứa khoá này, agent tự lấy ra khi khôi phục hoặc diễn tập, mỗi lần đều ghi nhật ký;
OneDrive giữ bản đã mã hoá và vẫn dùng được bình thường.

Gói Bitwarden Free cho 3 project, 3 machine account, và mỗi người chỉ sở hữu một tổ chức Free. Ba suất đã dùng hết, nên ngăn riêng lấy lại suất của `tsumind-dieu-phoi`, vốn chỉ còn giữ danh sách IP.

## 2. Quyết định

1. **Ba nơi giữ khoá khôi phục**:

   | Nơi | Dạng | Ai lấy | Dùng khi |
   | --- | --- | --- | --- |
   | Bitwarden Secrets Manager, project `tsumind-khoi-phuc` | mục duy nhất `KHOI_PHUC__AGE_SECRET_KEY` | agent, qua `tsu-kho` | khôi phục, diễn tập |
   | OneDrive, trong `tsu-kho` | đã mã hoá, mục `tsumind-org/tsumind-infra/khoi-phuc/khoa-khoi-phuc` | agent trên máy đã cất, qua `tsu-kho` | Bitwarden không vào được |
   | Bản giấy | chữ in | chủ dự án | mất cả hai nơi trên |

2. **Ngăn riêng**: project `tsumind-khoi-phuc` `MUST` chỉ chứa đúng một mục trên. Machine account `may-khoi-phuc` chỉ đọc đúng project đó; hai tài khoản còn lại `MUST NOT` đọc được project đó.
   `tsu-kv khoi-phuc-khoa` kiểm điều thứ nhất mỗi lần lấy, `tsu-kv kiem` kiểm điều thứ hai ở từng tài khoản; sai thì dừng.
3. **Khi nào được lấy**: chỉ khi khôi phục (`tsu-kho khoi-phuc`), diễn tập (`tsu-kho dien-tap`), cất bản OneDrive (`tsu-kho cat-khoi-phuc`) hoặc đổi khoá nhận (`tsu-kho doi-chu`). Mỗi lệnh bắt buộc có `--ly-do`.
   `MUST NOT` lấy khoá này cho việc hằng ngày: việc đó dùng khoá máy. `MUST NOT` gọi `tsu-kv khoi-phuc-khoa` trực tiếp, in khoá, ghi khoá ra tệp hay đưa vào biến môi trường.
4. **Nhật ký**: công cụ ghi giờ, máy, việc, nguồn, lý do vào `~/.local/state/tsumind/khoi-phuc-nhat-ky.tsv` **trước** khi lấy khoá và ghi kết quả sau đó; không ghi được nhật ký thì không lấy. `tsu-kv` ghi thêm một dòng ở nhật ký của nó.
   Nhật ký nằm trên máy, chương trình cùng người dùng sửa được, nên đây là sổ theo dõi chứ không phải bằng chứng chống giả.
5. **Bản OneDrive** chỉ mã hoá cho khoá của máy cất nó, `MUST NOT` mã hoá cho chính khoá khôi phục (thành vòng kín, không mở được). `MUST NOT` có bản rõ trên OneDrive hay ổ Windows.
6. **Máy nào**: access token `may-khoi-phuc` bình thường chỉ đặt ở `dell`. Khi `dell` hỏng, chủ dự án tạo access token mới cho máy thay thế; `MUST NOT` chép access token giữa hai máy.
   Máy khác (`lm`, `vp`, `asus`) không vào được ngăn, nên khi đổi khoá nhận thì chạy `tsu-kho doi-chu <age1...> --khong-doi-chieu --ly-do "..."`. Chuỗi `age1...` là khoá công khai, `MUST` lấy từ chủ dự án hoặc khớp kết quả diễn tập đã đạt ở `dell`.
7. **Đưa khoá lên lần đầu**: chủ dự án tự dán trên trang Bitwarden. Khoá `MUST NOT` đi qua chat, phiếu hay tin nhắn. Sau đó `dell` diễn tập; công cụ so khoá công khai với khoá nhận đang khai trên máy, lệch thì dừng.
8. **Diễn tập** mỗi tháng và sau mỗi lần đổi khoá: `tsu-kho dien-tap --ly-do "diễn tập tháng <MM/YYYY>"`. Lệnh mở thử từng mục trong bộ nhớ, không in nội dung. Mã khác 0 thì báo chủ dự án.
9. **Mục của khách** (`xanuicam`) không nằm trong lượt chạy cả kho; chỉ mở khi gọi đích danh, ở phiên của repo đó.
10. **Máy dựng lại sau khi hỏng ổ** có khoá máy mới. Dùng đúng tên cũ thì các bản nó từng ghi có chữ ký của khoá cũ: chạy `them-may <tên> "<khoá công khai cũ>" --khoa-cu` để nhận từng bản theo mã băm, khoá cũ không được tin cho bản mới nào.
    `MUST NOT` dùng cách này khi máy bị mất, bị trộm hoặc nghi lộ. Khoá công khai của bốn máy ghi ở `inventory/khoa-may.tsv` của repo riêng tư `tsumind-infra` và in kèm bản giấy, vì không được lấy từ OneDrive.
11. **Danh sách IP hợp lệ** (bó `ip-tsumind-hop-le`, ADR-0053) và nhóm token hạ tầng nhạy chuyển sang project `tsumind-ghi`, đọc bằng `may-agent-ghi`. Quy tắc "chỉ phiên điều phối dùng nhóm hạ tầng nhạy" giữ nguyên.

## 3. Thứ tự chuyển (`MUST` đúng thứ tự)

1. 👤 Trên web: dời mọi mục đang ở `tsumind-dieu-phoi` sang `tsumind-ghi`. Agent so `tsu-kv liet-ke` trước và sau khi dời, rồi chạy `tsu-kv --tai-khoan may-agent-ghi xac-minh`. Làm trước khi cài công cụ mới, vì bản mới không còn đọc `tsumind-dieu-phoi`.
2. Phát hành bộ quy ước có công cụ mới; bốn máy chạy `scripts/kv/cai-kv.sh` và `scripts/kho/cai-kho.sh` (`vp` trước, vì bản `tsu-kho` cũ báo mục khoá khôi phục là tệp lạ).
3. 👤 Thu hồi **mọi** access token của `may-dieu-phoi`, đổi tên tài khoản thành `may-khoi-phuc`, bỏ quyền ở `tsumind-doc` và `tsumind-ghi`.
4. 👤 Đổi tên project (đã trống) thành `tsumind-khoi-phuc`; kiểm `may-agent-doc`, `may-agent-ghi` không có quyền ở đó.
5. 👤 Dán khoá khôi phục vào mục `KHOI_PHUC__AGE_SECRET_KEY`; tạo access token `may-khoi-phuc` cho `dell`, đặt bằng `tsu-kv dat-khoa may-khoi-phuc` ở terminal riêng.
6. Agent ở `dell`: `doi-chu` nếu khoá nhận đang khai khác khoá trong ngăn, `cat-lai` các mục của máy, `dien-tap <owner>/<repo>` cho các mục đó, rồi `cat-khoi-phuc`. Khoá nhận vừa đổi thì mục do ba máy kia ghi chưa mở được cho tới hết bước 7.
7. Ba máy còn lại: `doi-chu --khong-doi-chieu` nếu khoá nhận đang khai khác, rồi `cat-lai` các mục của máy đó.
8. Agent ở `dell`: `dien-tap` cả kho hai lần, `--nguon bitwarden` và `--nguon onedrive`. Cả hai đạt mới coi là chuyển xong. Lượt cả kho bỏ qua mục của khách hàng (`xanuicam/*`): phiên của repo đó diễn tập đích danh.
9. Bốn máy: xoá tệp access token cũ của `may-dieu-phoi` và dòng tương ứng trong sổ hạn.

ADR này chỉ nói về kho khoá (`tsu-kho`). Bản sao lưu cả thư mục của từng máy (`scripts/sao-luu/sao-luu-khoa-ky.sh`, mục 12.12) vẫn do chủ dự án mở và diễn tập như cũ.

Chưa xong bước 3 thì `MUST NOT` làm bước 5: access token cũ trên các máy sẽ đọc được khoá.

## 4. Rủi ro chấp nhận

- **Ai lấy được khoá này thì mở được mọi mục đã mã hoá cho nó**, gồm khoá ký. Ngăn riêng, một máy giữ access token và nhật ký chỉ giảm khả năng lấy nhầm. Chương trình chạy cùng người dùng trên `dell` vẫn đọc được
  access token và bỏ qua được công cụ.
- **Đổi khoá khôi phục không thu hồi bản cũ**: tệp đã mã hoá cho khoá cũ vẫn mở được bằng khoá cũ. Nghi lộ thì coi mọi mục là đã lộ: xoay token, khoá ký theo `SECURITY_BASELINE.md` mục 12.3, và mở phiếu `XK`.
- **Bitwarden và OneDrive cùng mất** thì còn bản giấy. Chủ dự án `MUST` giữ bản giấy; không có bản đó thì chưa coi là xong việc chuyển.
- Bản OneDrive chỉ máy đã cất mở được. Máy đó hỏng mà Bitwarden cũng không vào được thì dùng bản giấy.

## 5. Phương án đã loại

- **Tổ chức Bitwarden riêng cho khoá này**: mỗi người chỉ sở hữu một tổ chức Free; gói trả phí trái nguyên tắc chi phí 0 đồng.
- **Để chung ở `tsumind-ghi`**: mọi máy và mọi phiên đang đọc project đó đều lấy được khoá.
- **Chỉ chủ dự án giữ** (quyết định trước đó cùng ngày): an toàn hơn, nhưng mỗi lần diễn tập và khôi phục đều phải chờ. Chủ dự án chọn đổi.
