# Nhật ký máy `dell` - tsumind-standards

Chỉ máy `dell` ghi. Mục mới ở đầu. Hàng đợi chung ở `logs/STATE.md`.

## 02/01/2027 - phát hành `14.4.0`

- Gom #718, #719, #720, #721, #722 và phiếu xếp hạng của `asus`. ADR-0075 (máy chủ xếp hạng trò chơi) có hiệu lực từ bản này.
- `app-la-ban` #188 đã gộp, lượt tự triển khai đầu đạt: 41 đường dẫn trùng bản build, trang tải đủ nút APK (#80 đóng).
- TsuClass mở (XD-0126): đề xuất ADR-0076 ở PR nháp #723. Chưa hiệu lực, chờ chủ dự án duyệt trực tiếp; tới lúc đó ADR-0071 giữ nguyên.

## 02/01/2027 - nối lại kho Bitwarden, website La bàn

- Hai tài khoản máy `may-agent-doc`, `may-agent-ghi` bị xoá nhầm khi gỡ quyền trên web; chủ dự án đã tạo lại. `dell`, `vp`, `asus` kiểm đạt; `lm` chưa báo lại (#106). Cách tránh: `scripts/kv/README.md` mục 1.7 (#721).
- ADR-0073 mục 3: xong bước 1-4, đang chờ chủ dự án làm bước 5a.
- `compass.tsumind.com` đã lên bản mới; `app-la-ban` #188 thêm tự triển khai. Khoá CI hết hạn 01/02/2027. Gói cấu hình web ký hết hạn 21:24 02/02/2027, cần chủ dự án ký lại trước ngày đó (`docs/runbook/khien-web.md` của repo đó).

## 02/01/2027 - phát hành `14.3.0`

- Gom #715. Chủ dự án chốt bỏ nhãn OPEN/PRIVATE; repo còn nhãn thì gỡ ở lần sửa kế, giữ phần ghi công giấy phép.
- Đã gỡ 4 liên kết cũ và thư mục trống `TsuTmyLINK/` trong `~/projects` của `dell` (chủ dự án đồng ý). Kiểm kê 51/52; còn `tsumind-giai-do-nui-cam`, chờ phiên đang mở đóng.
- Để bản sau (`giao-dien.py`): báo đạt sai khi `.bashrc` đặt lại `PS1` sau dòng nạp; báo thiếu sai khi `.bashrc` tự `exec tmux`; lỗi ghi in traceback. Chữ `PRIVATE` còn ở `00-INDEX.md`, `DISTRIBUTION_TRUST.md`, `APP_INTEGRITY.md`, chỉ lệch thuật ngữ.
- Bài học: kiểm cấu hình shell phải chạy với PATH mặc định của hệ thống. Shell đang mở đã có sẵn PATH nên che lỗi: `.profile` của Ubuntu nạp `.bashrc` trước khi thêm `~/.local/bin`.

## 02/01/2027 - xong đợt kiểu phẳng (ADR-0074)

- Đã gộp: tsumind-ui-flutter `v3.0.0`, app-la-ban #187, qulythuchi #181, sound-db #157, tsuguard #141 và #142, tsufiles #485, tsuscan #116, lotus-share #291. Không làm trùng tmylink (HD-0342) và nuicam3d (HD-0346): hai repo đó đã có phiếu.
- Chưa phát hành app nào. Lần phát hành kế của từng app: ghi CHANGELOG "giao diện phẳng", nhìn app và bộ cài trên Windows thật; tsuguard thử thêm việc mở khay hai lần. Ảnh bộ cài tsufiles chụp ở CI Windows đã xem, đạt.
- Trên Linux của `dell`, tsufiles có 9 ca test bộ máy chuyển đổi trượt sẵn ở `main`; nhiều ca test bộ cài cần Windows. Lấy kết quả ở CI.
- Bài học: test quét mã nguồn không tìm gốc repo bằng `CallerFilePath`, vì bản dựng CI ánh xạ đường dẫn thành `/_/`; đi ngược từ thư mục chạy tới tệp `.slnx`.

## 02/01/2027 - phát hành `14.2.0`

- Gom #708, #710, #711, #712. Chủ dự án chốt kiểu phẳng hoàn toàn cho mọi phần mềm và bộ cài Windows; website không đổi.
- Bộ cài ít màn đã gộp ở tsucontact #111, sound-db #156, tsutramon #220, tsuswico #169, lotus-share #290, tsuguard #140, tsucwico #263. Chưa nhìn bộ cài nào trên Windows thật: làm khi phát hành từng app.
- Việc kế: khay Tsu Guard chỉ chạy một bản (tsuguard #141); app Flutter nâng ghim `tsumind-ui-flutter` `v3.0.0`.
- Bài học: cổng đọc nhiều tệp cấu hình phải kiểm từng tổ hợp riêng; gộp hết một lượt thì tệp này che lỗi của tệp kia.

## 02/01/2027 - phát hành `14.1.0`

- Gom #703 (`asus`), #704, #705, #706. Đã gộp bộ cài chỉ tiếng Việt ở tsucontact #110, tsuswico #166, sound-db #155, tsucwico #259, tsuguard #137, lotus-share #287; tsutramon đạt sẵn.
- Còn nhỏ: ghim Tauri CLI trong `release.yml` của tsucwico; kiểm đủ 28 tên chuỗi ở bài kiểm tệp dịch của tsucwico, tsuguard; xem tận mắt giao diện bộ cài khi phát hành.
- Bài học: bộ cài Inno còn nhiều tiếng mà tắt hộp chọn ngôn ngữ thì phải thêm `UsePreviousLanguage=no`, nếu không người từng cài bằng tiếng Anh vẫn thấy tiếng Anh khi nâng cấp.

## 02/01/2027 - phát hành `14.0.0`

- Đã gộp #700 (ADR-0073), #701 (sửa ADR-0072 và cổng mạng của trò chơi).
- Chủ dự án đổi quyết định về khoá khôi phục: để ở ngăn riêng trên Bitwarden, agent tự lấy khi khôi phục hoặc diễn tập, có nhật ký; OneDrive giữ bản đã mã hoá. Câu "chủ dự án tự giữ" ở mục `13.200.0` hết hiệu lực.
- Chủ dự án đã dời `ip-tsumind-hop-le__IP_CO_QUAN` và `__IP_NHA` sang `tsumind-ghi`; `may-agent-ghi` đọc đủ 31 mục, không mất mục nào.
- Bài học: bản vá biểu thức chính quy của cổng phải được rà lại như mã mới; lượt vá đầu của #701 tự sinh bốn lỗi.

## 02/01/2027 - phát hành `13.200.0`

- Đã gộp #694, #695, #697, #698.
- Chủ dự án chốt: khoá khôi phục kho do chủ dự án tự giữ, agent không đọc; `dell` mở được mục của cả bốn máy, máy khác chỉ mở mục cần dùng; TsuClass không cần bước xác nhận của phụ huynh, học sinh chỉ có họ tên và ngày sinh.
- #696 của `asus` (ADR-0072) rà chưa đạt: tài liệu gốc còn luật cũ, trình gỡ tự xoá dữ liệu khách. Đã gửi 12 điểm ở kênh #82.
- Bài học: trường quyền mới trong tệp cấu hình mà bản công cụ cũ bỏ qua im lặng thì đặt ở trường riêng, để bản cũ hỏng về phía an toàn.

## 02/01/2027 - phát hành `13.199.0`

- Đã gộp #685, #686, #688, #689, #690, #691, #692.
- CI của #692 trượt một lần vì dữ liệu thử của `test-check-app-integrity.sh` chưa khai trường mới. Sửa cổng nào thì chạy thêm bộ thử của mọi cổng gọi tới nó.
- TsuCwico `v27.1.0102` còn ở bản nháp vì cờ VirusTotal: đã nộp báo nhầm, chờ nộp Microsoft, đo lại 04/01-08/01/2027.
- Sổ hạn token đã sửa theo kênh #72, #73.

## 01/01/2027 - khoá cập nhật của trò chơi, luật nhánh, TsuCwico

- #680 đã gộp, phát hành `13.197.0`. Góp ý để bản sau: điều kiện 3 nói rõ trò chơi không chia ván vẫn khoá ngay khi mở app; định nghĩa "ván kết thúc".
- Luật nhánh: `tsumind-standards`, `tsumind-game-kit` đã bật và kiểm qua API. Chờ chủ dự án chạy lệnh cho 17 repo còn lại.
- TsuCwico `v27.1.0102`: chờ duyệt `ky-updater`; sau đó kiểm chữ ký, Sandbox, triển khai website (#894 đã gộp, chưa triển khai), rồi Publish.

## 01/01/2027 - mẩu thay đổi và nhật ký từng máy (ADR-0067)

- Đã làm: `thay-doi.py`, `nang-phien-ban.py` tự gom mẩu, `ruleset-mau.py --them-check`, tài liệu, cổng kiểm.
- #678 đã gộp, phát hành `13.196.0`. Bước tiếp: phiếu HD cho các repo, `APP_INTEGRITY.md` mục 2.2.3 (kênh #55), rà PR của `asus` (kênh #52).
- Chủ dự án đã chạy `ruleset-mau.py --them-check ... --ghi` cho `tsumind-standards` và `tsumind-game-kit`.
- Rà độc lập lần 1 (`0df0ffe`) có 3 lỗi chặn, 8 điểm nên sửa: đã sửa hết kèm test. Ba lượt sau không còn lỗi chặn.
- Để sau: `tsu-phoi cai` in lưu ý khi hook vẫn trỏ vào worktree phụ; cổng máy chặn gắn thẻ khi `main` còn mẩu; merge queue (chỉ repo Public, thêm trigger `merge_group` cho mọi workflow cho ra check bắt buộc trước).
