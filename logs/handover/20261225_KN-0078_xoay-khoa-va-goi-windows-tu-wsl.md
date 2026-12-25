# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Kinh nghiệm xoay khóa R2 và gọi Windows từ WSL

- **Mã phiếu**: KN-0078
- **Từ**: phiên máy DELL (chủ dự án giao) - **Đến**: phiên điều phối `tsumind-org/tsumind-standards`
- **Thời điểm**: 25/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: vừa
- **AKB**: không

> Repo này công khai: phiếu chỉ ghi cách làm chung, không nêu khóa nào của dự án nào. Tình trạng từng khóa chỉ ở `XD-0096`, repo riêng tư.

## 1. Bối cảnh

Phiên máy DELL ngày 24-25/12/2026 làm trình duyệt theo tài khoản, xoay khóa R2 và sửa lỗi login. Các phần khác đã có phiếu riêng (HD-0260, HD-0262, HD-0263, HD-0270, KN-0075, KN-0076).
Các mẹo dưới đây chưa có trong `docs/` hay `scripts/` khi tìm trên `main` ngày 25/12/2026.

## 2. Việc / đề xuất cụ thể

- [x] `scripts/kv/README.md` mục 4 hoặc `SECURITY_BASELINE.md` mục 12: thêm cách xoay khóa R2 (mục 3.1).
- [x] `SECURITY_BASELINE.md` mục 12.3: thêm các bẫy kết luận nhầm khi kiểm kê khóa (mục 3.2).
- [x] `docs/MACHINE_REBUILD.md` mục 9: thêm bẫy gọi Windows từ WSL và cách viết lệnh hợp với hook (mục 3.3, 3.4).
- [x] Mẫu phiếu hoặc `AGENT_PROTOCOL.md`: cách dẫn chủ dự án thao tác khóa (mục 3.5).

## 3. Nội dung

### 3.1. Xoay khóa R2 qua API, không in giá trị

1. Với token Cloudflare dùng cho S3, `Access Key ID` là **id của token**, `Secret Access Key` là **SHA-256 (hex) của giá trị token**. Vì vậy token gốc tạo được khóa S3 mới mà không cần mở trang web.
2. Tìm nơi đang dùng: đọc giá trị `ACCESS_KEY` của nền tảng trong bộ nhớ, so với id các token, chỉ in **tên** token khớp. Không khớp token nào thì khóa có thể thuộc danh sách khác, ví dụ token cá nhân.
3. Chép quyền từ token cũ, kiểm phạm vi đúng một bucket rồi mới tạo.
4. Thử khóa mới trước khi đặt: liệt kê 200, ghi 200, xóa 204, bucket khác 403. Khóa mới có thể cần vài giây mới có hiệu lực nên thử lại có giới hạn.
5. Đặt khóa, deploy lại **đúng commit đang chạy**, kiểm `/health`. Script giữ khóa cũ trong bộ nhớ để trả lại khi đặt hoặc deploy lỗi.
6. Chỉ thu hồi khóa cũ sau khi nơi dùng đã chạy với khóa mới. Đối chiếu cả tên lẫn ngày tạo trước khi xóa.

### 3.2. Kết luận dễ sai khi kiểm kê khóa

- `last_used_on` trống ở token R2 **không** có nghĩa là không ai dùng: gọi qua S3 không cập nhật trường này.
- Tên token giống mục đích chưa chắc là khóa đang dùng. Phải so id.
- Ngày đặt secret trên GitHub là ngày đặt, không phải ngày tạo khóa.
- Token Vercel giới hạn theo dự án trả 403/404 ở `v2/teams`, `v2/user`, nhưng `v9/projects` vẫn chạy. Đừng vội kết luận token hỏng.
- Bản token trong kho và bản trong tệp trên máy có thể khác nhau: kiểm từng bản.
- Trang trả lỗi ngay sau khi thu hồi khóa: phân giải DNS trước. Lần này tên miền chưa từng có bản ghi web, không liên quan tới khóa.
- Muốn biết phiên nào vừa tạo hay đặt khóa: đối chiếu giờ trên nền tảng với `~/.local/state/tsumind/kv-nhat-ky.tsv` (có thư mục gọi). Tên khóa đặt theo khuôn chung nên hai phiên dễ trùng tên.
- Lượt CI đang chờ duyệt Environment có thể giữ cả hàng đợi `concurrency`: tạo lượt chạy thử thì báo chủ dự án duyệt ngay.

### 3.3. Gọi Windows từ WSL

- `powershell.exe -Command -` đọc từ stdin: khối nhiều dòng (`foreach`, `function`) cần **dòng trống ở cuối**. Thiếu thì khối bị bỏ qua mà không báo lỗi.
- Script có nhiều dấu nháy: đưa qua stdin hoặc tệp, đừng lồng trong `-Command '...'`.
- Chữ tiếng Việt: đặt `[Console]::OutputEncoding=[Text.Encoding]::UTF8`; tệp `.ps1` lưu UTF-8 có BOM.
- Lỗi `UtilAcceptVsock ... accept4 failed 110` là lỗi tạm của cầu nối WSL: chạy lại một lần với `timeout`.
- Đứng ở `/mnt/c` khi gọi lệnh Windows để tránh cảnh báo đường dẫn UNC.

### 3.4. Viết lệnh hợp với hook (không phải để lách)

- Hook chặn thì đọc lý do và làm theo hướng nó chỉ. Lệnh thật sự bị cấm thì dừng và báo.
- Mẫu đường dẫn rộng như `*/*/` bị từ chối: viết thẳng từng repo. Bộ lọc `--jq` có `[.a,.b]` cũng bị hiểu là mẫu đường dẫn: dùng `--json` không kèm bộ lọc đó.
- Nội dung PR hay phiếu có nhắc lệnh cấu hình quyền: soạn bằng công cụ Write rồi truyền `--body-file`, và diễn đạt không kèm lệnh.
- Tách lệnh nhắc tới thư mục hook ra khỏi lệnh có heredoc.

### 3.5. Dẫn chủ dự án thao tác khóa

- Mỗi tin nhắn một bước: mở gì, bằng tài khoản nào, bấm gì, thấy gì là đúng, khi nào dừng.
- Chủ dự án gõ `!` trong phiên nào thì lệnh chạy trên máy của phiên đó. Cần chạy ở máy khác thì nói rõ phải mở phiên trên chính máy đó.
- Phiếu nêu khóa chưa xoay đặt ở repo riêng tư; repo công khai chỉ giữ phiếu trỏ.

## 4. Bằng chứng

- Mục 3.1 đã chạy thật cho hai nơi dùng ngày 25/12/2026, cả hai đạt; kết quả ở `XD-0096`.
- Mục 3.3 và 3.4 lấy từ lỗi gặp trong phiên. Mục "UtilAcceptVsock" chỉ thấy vài lần, chưa rõ nguyên nhân gốc.

## 5. Tiêu chí xong

- Bốn việc ở mục 2 đã vào tài liệu, hoặc ghi lý do không làm.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**: cả bốn việc ở mục 2, bản `v13.157.0`.
- **Ngày**: 25/12/2026
- **Ghi chú cho phiên gửi**:
