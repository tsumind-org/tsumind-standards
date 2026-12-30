# STATE.md - Trạng thái project

> Agent đọc file này ở đầu mỗi phiên và cập nhật ở cuối mỗi phiên.
> Quy trình: `docs/AGENT_PROTOCOL.md`.

<!-- LUU-Y:DAU -->
- Máy ghi: `dell` (28/12/2026). Hàng đợi: `BG-0049` mục 3, uỷ quyền ở mục 0 và BG-0026 mục 0. Phase XK-DP (`XD-0096` ở `tsumind-infra`): mỗi tin nhắn một bước. Phiếu riêng tư BG-0027 ở `tsumind-infra`, không chép ra ngoài.
- Từ `v13.150.0` (ADR-0055) mỗi repo một lúc chỉ một máy có phiên ghi: chạy `kiem-mot-may.py` trước khi sửa. Phiên khác cùng máy vẫn phát hành repo này: `git fetch` rồi mới chọn số bản, số ADR.
- Environment ký chỉ `nguyentrangtinhsu` duyệt, bằng tay (`v13.141.0`). Agent không duyệt thay.
- Kho Bitwarden: đã nối `vp`; `lm` báo đã nối 26/12/2026 (khoá máy hết hạn 26/03/2027); `dell` đọc được kho 28/12/2026. Token chỉ lấy từ kho (ADR-0058): `tsu-kv xac-minh` xem bó nào sống; tối 26/12 không còn bó lệch.
- Website được dùng chung giao diện `tokens/web-default.json` (ADR-0051). Trước khi bỏ trường nào trong `tokens/products/<id>.json`, repo đó phải biết gộp giá trị mặc định.
- Repo UBND thuộc phiên khác: chỉ gửi phiếu. Nhắc hạn token chỉ ở phiên này; gần nhất 04/01/2027.
<!-- LUU-Y:CUOI -->

> Bảng trên: tối đa 6 dòng, mỗi dòng 300 ký tự, chỉ giữ điều còn hiệu lực (`scripts/luu-y.py --kiem`). Lịch sử trước 23/12/2026 và việc đã xong ở
> `logs/STATE_LUU_TRU.md`; tìm mọi nơi bằng `python3 scripts/luu-y.py --tim <chữ>`.

> **31/12/2026 - `13.185.0`** (`dell`, chủ dự án cho làm liền các việc đang chờ): MTA-STS `enforce` ở hai tên miền; Pillow đóng `not_used`; gỡ 50 symlink bố cục cũ trên `dell` (dựng lại bằng
> `~/.local/state/tsumind/migration/go-symlink-20261231.json`). Đã gửi phiếu `tsu-kenh` tới `vp` (dời nốt repo, kể cả UBND) và `lm`. TM13, TM14: miễn trừ có lý do ở `scoop-bucket`, `tsumind-infra`.
> **Bước tiếp**: chờ `vp` và `lm` trả lời; Change of Address `tsudev.com` thử lại từ 01/01/2027; đo antivirus 02-06/01/2027. Dọn build: 0 GB (không build).
>
> **BÀN GIAO 23/12/2026** (chủ dự án uỷ quyền làm liền mạch, đọc mục 0 của phiếu trước): phiên kế tiếp làm theo `logs/handover/20261223_BG-0026_phien-ke-tiep-24-12.md` (kèm phiếu riêng tư BG-0027 ở `tsumind-infra`).
>
> **28/12/2026 - giao phiên điều phối cho máy `dell`** (chủ dự án chọn): làm theo `logs/handover/20261227_BG-0049_chuyen-phien-dieu-phoi-sang-may-khac.md`, gồm nộp sitemap cho 12 website còn lại. Trên `vp`: kho
> `tsu-kho` đã chạy (26 mục, 0 lỗi), `sao-luu-khoa-ky.sh --cai-dat` đã chạy lại, không còn worktree. Dọn build: 0 GB (không build).
>
> **29/12/2026 - máy chạy CI `13.179.2`** (`dell`): đã cài và chạy được nhiều job liên tiếp (#626, #627 sửa hai lỗi của bản đầu). Đã bật ở `tsureclip`, 7 repo `TsuGameLabs`, `tsumind-infra` (biến `CI_RUNNER=tsu-ci`, chỉ job cổng kiểm; job dựng Android,
> triển khai, job dùng token giữ trên máy GitHub). Hết phút thì APK thử chưa dựng được trên máy này (chưa có Android SDK). Dọn build: 0.
>
> **28/12/2026 - `13.179.0`** (`dell`): máy chạy CI dự phòng (ADR-0064, #624), chín phiếu đã vào repo (#623; bản đầy đủ của ba phiếu lược ở `~/.local/state/tsumind/phieu-ban-day-du-20261228/`). 👤 chạy `sudo bash scripts/runner-ci/cai-dat.sh`
> trên `dell`. **Sau đó**: `python3 scripts/runner-ci/dieu-phoi.py --cai` (danh sách 9 repo đã ghi ở máy), sửa `runs-on` theo ADR-0064 mục 2.4 và đặt `CI_RUNNER=tsu-ci`, thử ở `tsumind-infra` trước (repo do `lm` làm: kiểm `kiem-mot-may.py`).
> Ba repo cá nhân của hệ UBND và `dancu` đang cho fork nên bộ điều phối từ chối. Dọn build: 0.
>
> **28/12/2026 - đồng bộ `13.177.0`** (`dell`, mục 10 của `BG-0049`): đã gộp 16 repo con trừ `tsuscan#106` (chờ CI). Chưa đồng bộ, do phiên hoặc máy khác giữ (kênh `#14`): `tsufiles`, `tsumind-infra`,
> `tsuguard`, `tsutmylink`, `lotus-share`, `app-lich`, TsuGameLabs. Phiếu HD-0278: `HD-0294` (`lotus-share`), `HD-0298` (`tsucwico`), `HD-0302` (`tsumind`), `HD-0306` (`linux-packages`), `HD-0310` (`sound-db`);
> bốn phiếu sau còn ở máy, commit khi làm việc ở repo đó. 👤 duyệt lượt `xuat-ban` 52240278138 của `linux-packages`. Dọn build: 0.
>
> **28/12/2026 - `13.178.0`** (`dell`): HD-0278 (ADR-0063, một bộ tên Environment, cổng 5x mức LƯU Ý), KN-0090 (script triển khai theo vị trí của nó), các góp ý rà còn lại của #620. `~/projects/CLAUDE.md`
> trên `dell` đã đổi sang mẫu ADR-0061. **Bước tiếp**: phiếu con HD-0278 cho `lotus-share`, `tsucwico`, `tsumind`, `linux-packages`, `sound-db`; repo con nhận bản này ở lần đồng bộ kế. Dọn build: 0.
>
> **28/12/2026 - `13.177.0`** (`dell`, mục 10 của `BG-0049`): HD-0289 (Lotus Share làm iOS song song), HD-0290 (trang Tải về theo thiết bị), HD-0282 (ADR-0062), các góp ý rà còn lại của `tsb`.
> Kèm KN-0091 điểm 4: không làm hook `PreCompact`, vì tiến độ đã ghi vào PLAN/STATE sau mỗi mốc và hook SessionStart nạp lại vị trí sau khi nén. **Bước tiếp**: đồng bộ xuống repo con. Dọn build: 0.
>
> **28/12/2026 - `13.176.0`** (`dell`, mục 9 của `BG-0049`): đưa `tsb` vào `scripts/trinh-duyet-nop/`, đã thử rào chắn trên Edge thật ở `dell`; đóng HD-0269. Thư mục cũ `tsudev-edge-nop-duyet` trên máy: 👤 đăng xuất rồi xoá.
>
> **28/12/2026 - `13.175.1`** (`dell`, mục 7, 8 của `BG-0049`): sửa `tsu-phieu` (worktree, dấu `·`), nhắc loại `.standards/**` khỏi bộ test, HD-0287. Rà sâu 28/12: `tsuguard` báo 1 chuỗi giả ở `scripts/kv/test-tsu-kv.py`, đã ghim ngoại lệ; Pillow chưa có bản vá, giữ theo `THREAT_MODEL.md` mục 3.
>
> **28/12/2026 - `13.175.0`** (`dell`, mục 1 của `BG-0049`): `KN-0097`, `HD-0288`, `KN-0099` làm xong phần mã và tài liệu (ADR-0061, cổng 5w, ngưỡng nén 200K). Đo lại bốn ca nạp `CLAUDE.md` trên `dell`: khớp phiếu.
> 👤 Áp lại bộ hook một lần ở mỗi máy (lệnh ở `scripts/agent-hooks/README.md`). **Bước tiếp**: đổi `~/projects/CLAUDE.md` sang mẫu mới ở từng máy, rút gọn `AGENTS.md` (391 dòng), rồi mục 2 của `BG-0049`. Dọn build: 0 GB (không build).
>
> **27/12/2026 - `13.171.0` đến `13.173.0`**: `LM-134` xong (nhắc kho đầu phiên, lịch kiểm token thứ Hai, đã cài trên `vp`), `HD-0265` xong, `KN-0095` và mục 2, 7 của `KN-0091` xong; mỗi bản đều rà độc lập.
> Bộ quy ước đã dời sang `~/projects/tsumind-org/tsumind-standards`, đường cũ là symlink. #602 đã gộp. Bộ hook đã áp lại trên `vp`.
> **Bước tiếp**: chạy lại `sao-luu-khoa-ky.sh --cai-dat` trên `vp`, `lm`; máy `dell` đổi sang `keo-khoa-ky.sh` chung (`MACHINE_REBUILD.md` mục 22); mục 4 của `KN-0091`; phiếu kênh #5 của `lm` (tệp L1b). `XD-0110` xong: đã nộp sitemap `guard` ở Google và Bing 27/12/2026.
> 👤 Còn chờ: xác nhận mục 3 của `KN-0091` (thứ tự nền tảng và tên miền trò chơi), diễn tập khôi phục khoá lần đầu. Dọn build: 0 GB (không build).
>
> **27/12/2026 - rà phiếu từ DELL và LM** (chủ dự án yêu cầu): kênh phiếu trực tiếp của ADR-0048 mục 2.2 chỉ nối DELL và LM, `TSUMIND-DEV` không đọc được, nên `LM-133`, `LM-134`, `LM-135` chưa kiểm được từ máy này.
> Hai phiếu gửi cho máy `vp` còn bỏ sót: `XD-0102` (ở `tsumind-infra`, cho `tsucwico`, đang chặn giai đoạn 2 của `XD-0096`) và `HD-0282` (chỉ có trên nhánh `lm/phieu/HD-0282` của `linux-packages`, chưa có PR).
>
> **27/12/2026 - `13.169.0`**: đọc xong `LM-133`, `LM-134`, `LM-135` qua phiếu `KN-0091` (`tsumind-infra` #48). `LM-133` đóng, `LM-135` xong phía LM, `LM-134` làm phần tài liệu.
> **Bước tiếp** (cần rà độc lập): hook báo trạng thái kho đầu phiên, câu lỗi `tsu-kv.py`, lịch `tsu-kv xac-minh`, `dat-khoa-may.sh`; mục 2, 3, 4, 7, 8 của `KN-0091`.
> Chủ dự án quyết 27/12/2026: **giữ quy tắc hiện hành về khoá ký phát hành**, không theo đề xuất ở mục 1 của `KN-0091`. **Đã thay cùng ngày** bằng ADR-0060 (`13.174.0`): agent tạo, cất, dùng khoá ký của repo mình qua `tsu-kho`.
> CI `tsumind-infra` hết hạn mức tháng (chủ dự án xác nhận): PR #46, #47, #48 chờ hạn mức mới, chạy lại CI rồi mới gộp, không vượt cổng.
>
> **27/12/2026 - `13.168.0`** (chủ dự án duyệt): kênh phiếu chung ba máy `tsu-kenh` (ADR-0059) trên Issues của `agent-kb`. `HD-0282`: gỡ gói ở `linux-packages` #70, 👤 duyệt lượt `xuat-ban` để kho công khai bỏ gói.
> `TSUMIND-DEV` đã dời 34 repo sang `~/projects/<owner>/<repo>`, 0 lỗi, còn symlink ở đường cũ tới khoảng 27/01/2027. Chưa dời: `tsumind`, bộ quy ước này và repo UBND vì có phiên đang mở; đã nhắn và gửi phiếu.
> Nhật ký dời và bản `git bundle` ở `~/.local/state/tsumind/migration/`. `XD-0102` xong (`tsucwico` #238), PR đóng phiếu `tsumind-infra` #47 chờ hạn mức CI. `tsu-kenh mo-coi` tìm ra `HD-0265`, `XD-0110`, `KN-0086` nằm trên nhánh, nay đã vào `main`.
> Đã gửi phiếu kênh #1, #2, #3 cho DELL và LM (cài `tsu-kenh`, gửi lại `LM-133`, `LM-134`, `LM-135`). **Bước tiếp**: đọc trả lời bằng `tsu-kenh xem`; `XD-0110` (hạn 07/01/2027); `HD-0265` chỉ sửa sau khi đối chiếu
> toàn văn NĐ 392/2026 ở nguồn chính thức; dời bộ quy ước từ phiên mở ở `~`; 👤 duyệt lượt `xuat-ban`, áp lại bộ hook. Dọn build: 0 GB (không build).
>
> **27/12/2026 - `13.167.0`**: cổng 5u so bản khai mạng với tờ khai dữ liệu (HD-0271 phần A), bắt lỗi thật ở `tsutmylink` (phiếu `LO-0081`). Đầu phiên điều phối tự nhắc khi canh DNS hỏng
> (XD-0095), 👤 áp lại bộ hook mới có hiệu lực. Rà quét 26/12: chỉ còn Pillow chưa có bản vá. Dọn build: 0 GB (không build).
> `tsumind` giữ deploy từ máy (chủ dự án chọn 27/12/2026, HD-0253). **Bước tiếp**: BG-0041 mục 2, các việc còn lại đều chờ ngày hoặc bên ngoài.
>
> **26/12/2026 (22 giờ) - `13.165.0`**: chủ dự án uỷ quyền agent tự gửi duyệt cửa hàng (HD-0269), chọn Bitwarden làm kho mật khẩu chính, cho agent chạy sao lưu khoá ký. `TSUMIND-DEV` đã có bản sao
> lưu mã hoá, chạy mỗi giờ; bản `.age` đã chép lên OneDrive của chủ dự án (mã băm khớp), khoá giải mã chủ dự án báo đã cất ở Bitwarden; có khoá mới thì phải chép lại. Xoá `WINGET_TOKEN` ở `tsucontact` (LO-0053). Dọn build: 0 GB (không build).
>
> **BÀN GIAO 26/12/2026**: phiên điều phối kế tiếp làm theo `logs/handover/20261226_BG-0041_phien-dieu-phoi-ke-tiep.md`. La bàn do máy `dell` làm (`XD-0109`).
>
> **26/12/2026 - `13.166.0`**: chủ dự án cho `may-agent-ghi` ghi vào `tsumind-ghi`, qua `tsu-kv ghi` (HD-0286, ADR-0007 mục 3 điểm 10). Máy `dell`, `lm` cần chạy lại `scripts/kv/cai-kv.sh`.
>
> **26/12/2026 - đồng bộ `v13.164.0`** xuống 16 repo con. Chưa làm: `app-la-ban`, `app-lich`, `lotus-share`, `tsufiles`, `tsuguard`, `tsutmylink`, `sumy-wedding` (phiên khác đang làm),
> `tsusync`, `tsumind-infra` và repo UBND. Trang quyền riêng tư của La bàn đã chạy. Website `tsucontact` deploy qua CI (HD-0253); website `qulythuchi` thêm nhật ký phiên bản và hỏi đáp.
> Bẫy: đã thử nới cổng đường mạng cho lời văn trên website (PR #590) nhưng bỏ, vì xét từng dòng thì chuỗi nhiều dòng lách được. Trang web không nêu tên máy chủ bản đồ.
>
> **26/12/2026 - `13.164.0`**: `sao-luu-khoa-ky.sh` (KN-0079). HD-0286: script triển khai của qulythuchi #169, tsuswico #152, tsutramon #204, tsudisk #168 lấy token từ kho;
> phiếu con ở tsumind, tsumind-infra #46, tsufiles #425. Bản sao ngoài máy của TSUMIND-DEV: đã cất 26/12.
>
> **26/12/2026 - `13.163.0`**: ADR-0058, agent chỉ dùng token lấy từ kho (HD-0286); `tsu-kv xac-minh`, `chay --tep`, cổng 5v; quy tắc sao lưu từ KN-0079, KN-0082.
> **Bước tiếp**: phiếu con cho các repo còn đọc thẳng tệp token. **Chờ chủ dự án**: nơi sao lưu phần ngoài git của TSUMIND-DEV.
>
> **26/12/2026 - `13.162.0`**: phiên nộp cửa hàng dùng hai tài khoản, agent tự chọn (`STORE_SUBMISSION.md` mục 2.1). La bàn: phiên nộp Google Play làm theo phiếu `BG-0037` ở `app-la-ban`.
>
> **26/12/2026 - `13.161.2`**: app mới trên Google Play có ba khoá ký (`DISTRIBUTION_TRUST.md` mục 1.3). La bàn đổi mã gói `com.tsumind.laban`, bỏ màn chặn, bản đồ ở máy chủ riêng
> `compass-map.tsumind.com` (#165), website đã lên. **Chờ chủ dự án**: tạo mục app mới trên Google Play; sau khi phát hành mới xin duyệt dừng máy chủ giám sát cũ. Khoá upload không có ở máy `vp`.
>
> **26/12/2026 - `13.161.1`**: bỏ `support@`, `hello@tsumind.com` khỏi tài liệu và bộ lọc Gmail (đã gỡ ở Cloudflare, XD-0091). 👤 Nhập lại bộ lọc Gmail khi tiện.
>
> **26/12/2026 - `13.161.0`**: ADR-0057, La bàn được tải ô bản đồ từ máy chủ riêng không lưu nhật ký (chủ dự án duyệt). Trang Quyền riêng tư và Điều khoản của Tsu Contact, Tsu Cwico đã đăng.
> La bàn: đã gỡ giám sát thiết bị (#163) và chuyển chỉ tiếng Việt (#164), website đã lên; đang đổi mã gói sang `com.tsumind.laban`, bỏ màn chặn chế độ nhà phát triển (chủ dự án duyệt).
> CodeQL của `app-la-ban` bỏ `c-cpp` vì repo hết mã C++. **Chưa duyệt**: dừng máy chủ giám sát và xoá dữ liệu của nó.
>
> **25/12/2026 (23 giờ) - `13.160.1`**: Sound Db đã triển khai (#138, #139), 301 đúng 20/20, không còn chờ duyệt. Câu hỏi thường gặp (NN1) chạy thật ở Tsu Swico, Tsu Cwico, Tsu Contact;
> Tsu Contact có trang mô hình đe dọa. **Chờ chủ dự án đọc nội dung pháp lý**: <https://github.com/tsumind-org/tsucontact/pull/93>, <https://github.com/tsumind-org/tsucwico/pull/236>.
>
> **25/12/2026 (22 giờ) - `13.160.0`**: quy tắc gửi liên kết khi cần chủ dự án duyệt hay thao tác (`AGENT_PROTOCOL.md` mục 6.8).
>
> **25/12/2026 (22 giờ) - `13.159.3`**: đường dẫn website chuẩn (HD-0245) đã chạy thật ở Tsu Swico, Tsu Disk, Tsu Cwico, Quly Thu Chi, La bàn, Tsu Contact, Tsu Scan; mọi 301 kiểm đúng.
> `contact.tsumind.com` hoạt động, SSL Labs và Observatory A+. Mã gói (HD-0217) xong ở 5 repo. KN5R, NN1 đóng ở 5 repo. Winget: đã nộp `tsumind.TsuContact` (winget-pkgs #517278), đóng #486443.
> Đã gộp: qulythuchi #168 (logo mẫu A, không nền), tsucwico #234 (thay #227, #228), tsumind #830 (phiếu WEB-0053). **Đang mở**:
> `tsumind-infra` #37 (301 cho `contact`, `disk` tên miền cũ, chờ hạn mức CI 01/01/2027).
>
> **25/12/2026 (19 giờ) - `13.159.0`**: làm liên tục, không chờ ngày tự đặt (HD-0281). Tsu Link v0.13.2 đã phát hành (LO-0025). Đã đồng bộ xuống 21 repo, UBND đã nhận phiếu.
> RQ1 xong phần đo lại. **Bước tiếp**: MTA1 chờ báo cáo TLS đầu tiên (0 báo cáo trong 16 ngày).
>
> **25/12/2026 (18 giờ 30) - `13.158.0`**: `ruleset-mau.py` bắt ruleset chỉ có check mà còn quyền vượt; `gh-ra-quet.sh --sau` chạy trong worktree. Đã xoá dữ liệu tài khoản cũ
> của Sound Db (run 51769404296) và gỡ hai secret Worker. Chủ dự án đã chạy `ruleset-mau.py --ghi`, bốn repo khớp mẫu.
>
> **25/12/2026 (18 giờ) - `13.157.0`**: liên kết đăng nhập không tự mở trình duyệt (HD-0270), kinh nghiệm xoay khoá (KN-0078), `ci-cho.sh` không báo XANH khi còn việc (LO-0071).
> `13.156.0`, chủ dự án đồng ý: ruleset thẻ `v*` do agent tạo (ADR-0050 2.1.1, HD-0277 ĐÓNG, đã tạo cho 4 repo còn thiếu), trình duyệt agent giữ đăng nhập có điều kiện (HD-0271 B).
> PR #570, làn C (cổng kiểm), rà độc lập: đạt ở lần hai. Đã triển khai La bàn (máy chủ, hai website, CORS đạt) và Sound Db (#130).
> **Bước tiếp**: 👤 tạo tài khoản riêng cho agent.
> Laptop LM, DELL: kéo bản mới; LM cài `mo-trinh-duyet`. Dọn build: không có bản build mới.
>
> **25/12/2026 (12 giờ 15)**: LO-0044 ĐÓNG, `privacy@` nhận được thư (nằm ở Thư rác, chủ dự án nhập lại bộ lọc Gmail). HD-0277 (ruleset thẻ `v*` cho mọi repo) chờ 👤
> quyết phần "agent tự tạo" vì trái ADR-0011. Dọn build: ~9 GB (`tsucwico`, `sound-db`, `qulythuchi`).
>
> **25/12/2026 (12 giờ) - `13.155.0`** (HD-0271 phần A): bảy điều kiện được gửi lên cửa hàng, cổng 5u. **Bước tiếp**: 👤 xác nhận phần B (giữ hồ sơ trình duyệt của agent).
> `sound-db` #130, #131 đã gộp, website chờ 👤 duyệt triển khai. `tsutramon` #202: luôn kiểm bản mới.
>
> **25/12/2026 (11 giờ 30) - sau `13.154.0`**: năm repo dùng chung đã đồng bộ `v13.154.0` (`tsulink`, `linux-packages`, `homebrew-tap`, `scoop-bucket`, `tsumind-ui-flutter`).
> `tsucwico` #209, #210, #221, #223: sao lưu registry hỏng thì giữ khoá, fuzz, ảnh tiếng Việt, đóng HD-0007 và DP-0005. `qulythuchi` #162: bản Google Play mở Google Play.
> `sound-db` #130 gỡ đăng nhập khỏi website và máy chủ, đang rà; nhánh gỡ công tắc ngoại tuyến không tác dụng chờ sau đó. `tsutramon` #201: Phase CN2, hai công tắc đang cho bỏ
> qua cập nhật bắt buộc. LO-0044: thư tới `contact@`, `privacy@` đã `delivered`, chờ chủ dự án thấy thư. Website La bàn vẫn CHƯA deploy. Kho AKB đã có ở TSUMIND-DEV.
> Dọn build: ~1 GB (bản kiểm Windows và corpus fuzz trong thư mục tạm).
>
> **25/12/2026 (10 giờ) - `13.154.0`**: mỗi máy một dãy số phiếu (XD-0100 xong); hồ sơ Play Console bổ sung theo HD-0269, còn phạm vi "tự gửi" chờ chủ dự án và công cụ
> `tsb` ở máy `dell`. Đã gộp `tsudisk` #160, `tsucontact` #83, `app-la-ban` #155, `tsucwico` #208, `app-lich` #76. XK-DP giai đoạn 3 xong.
>
> **25/12/2026 (9 giờ 30) - theo dõi sau `13.153.0`**: gói chung `tsumind_update_gate` v2.3.0 có huy hiệu bản cũ và khoá bản Android không ký bằng khoá chính thức
> (APP_INTEGRITY 2.3, 2.6), đã vào `sound-db` #129, `qulythuchi` #161, `app-la-ban` #154. Huy hiệu ở `tsudisk` #160, `tsucontact` #83. `tsudisk` #158, #159: màn khoá không che phần
> mềm khác. `tsuswico` #142: `--no-update-check` hết tác dụng. Bản kê đã có `sounddb`, `qulythuchi`, `tsuswico`; `compass` đã cấp bí mật, KHÔNG nâng tới khi bản đầu tiên có cổng xuất bản
> (HD-0267). Chưa kiểm trên máy Android và Windows thật. Website La bàn: mã sẵn ở `main`, CHƯA deploy vì bộ kiểm quyền chặn, chờ chủ dự án duyệt; tới lúc đó trang gọi máy chủ vẫn lỗi.
> Dọn build: ~1,4 GB.
>
> **25/12/2026 (sáng) - `13.153.0`**: khoá chờ cập nhật phải dừng cả việc chạy ngoài lớp phủ (`APP_INTEGRITY.md` 2.2.1), cờ `--phat-hanh`. Cổng cập nhật đã nối ở
> `qulythuchi` #159, `sound-db` #127, `tsucontact` #80; gói dùng chung `tsumind_update_gate` ở `tsumind-ui-flutter` v2.1.1. Bản kê chờ website chính cấp bí mật cho ba app
> (phiếu `HD-0266` ở `tsumind`, chủ dự án quyết). 12 repo đã lên v13.152.0. Website La bàn gọi máy chủ bị chặn vì đổi tên miền: `app-la-ban` #152.
>
> **25/12/2026 (sáng) - `13.152.0`**: luật J chặn phát hành app chưa có cổng cập nhật; sửa cổng vỡ trên máy Windows. Đã đối chiếu phiếu ở 16 repo với kết quả đo;
> `tsuswico` có workflow deploy (token `tsuswico-ci-workers-20261225`, hạn 23/01/2027). `tsucontact`, `qulythuchi` chưa có cổng cập nhật: Phase CN1 trong PLAN của repo đó.
> Dọn build: 0 GB (không build).
>
> **25/12/2026 - `13.151.0`**: HD-0261: cấm "Để sau" khi có bản mới, luật I `no_skip_test` của `check-install-update.sh` (hạn 01/03/2027), ADR-0056 chờ chủ dự án chốt. Dọn build: 0 GB (không build).
>
> **25/12/2026 - `13.150.0`**: xử lý HD-0263 (ADR-0055 một repo một máy), HD-0260, HD-0262, KN-0075, KN-0076. HD-0263 đã đóng 25/12/2026, máy DELL xong mục 7 (PR #555).
> [OWNER] mỗi máy chạy một lần `/usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi` để hook mới có hiệu lực. Kế tiếp: ngoại lệ DeployKey của scoop-bucket trong `ruleset-mau.py`.
> Dọn build: 0 GB (không build).
>
> **25/12/2026 (0 giờ) - `13.149.0`**: loại khai `hub-web` cho website chính (ADR-0054, XD-0094); website #806 đã gộp: báo động che dữ liệu cá nhân trước khi gửi, có
> `network-egress.json`. Phiên tsumind deploy console, id, frontend, cron. Còn `contact.tsudev.com` chờ tsucontact có DNS mới, xong mới bỏ `tsudev.com` (cổng chặn từ 01/02/2027).
> Token CI của lotus-share, tsufiles đã xoay, hạn 23/01/2027. Quly Thu Chi `26.12.2401-beta.1`: trang tải và ba tệp tải đều chạy.
> Dọn build: ~1 GB (cây làm việc website, cơ sở dữ liệu tạm).
>
> **24/12/2026 (23 giờ) - `13.148.1`**: Tsu Cwico #195 đã gộp: chủ dự án chạy `scripts/sinh-khoa-updater-2026b.py` ở laptop DELL, tới khi có khoá mới thì không phát hành được bản Tsu Cwico.
> Quly Thu Chi `26.12.2401-beta.1` đã công bố, website ở #157. Website sound, kho gói Linux chạy đạt. La bàn #148 thay #137. IP cơ quan đã có trong kho, còn thiếu IP nhà.
> Thanh toán GitHub: ngân sách Actions của org đặt 0 đồng và chặn khi vượt (phiên tsutramon đo), nên CI repo private dừng; tsumind-infra #33 chờ chủ dự án.
>
> **24/12/2026 (khuya) - `13.148.0`**: ADR-0053 lọc IP cho token trên máy. TSUMIND-DEV theo dõi IP từ 24/12, xem lại **31/12/2026** rồi bật cho token DNS trước, token gốc sau. Chờ chủ dự án nhập
> bó `ip-tsumind-hop-le`; laptop DELL và LM chạy `theo-doi-ip.py cai` khi có phiên.
>
> **24/12/2026 (khuya) - `13.147.0`**: `tsuswico` hết kẹt (#132, #134, gồm bản vá bảo mật). Website tsudisk và tsucwico deploy qua CI (token `tsudisk-ci-workers-20261224`,
> `tsucwico-ci-workers-20261224`, hạn 23/01/2027). XD-0093 xong. Đã xoá `KHOA_QUYEN_LOI`, `KHOA_QUYEN_LOI_CU` ở hai Worker La bàn (0 dòng người mua). Quly Thu Chi thẻ `v26.12.2401-beta.1`
> chờ duyệt Environment. **Chờ chủ dự án**: GitGuardian rồi gộp tsucwico #195, ba script khoá, thanh toán GitHub (tsumind-infra #33 đang chờ), Play Console. Dọn build: 0.
>
> **24/12/2026 (tối) - `13.145.2`, NÂNG CÔNG CỤ VÀ GỠ ỦNG HỘ GẦN XONG** (HD-0241, HD-0251): chi tiết và việc chờ chủ dự án ở BG-0026 mục 7. **Bước tiếp**: gộp tsuscan #94, rồi đồng bộ các repo thiếu tính năng thật. Dọn build: ~21 GB.
>
> **24/12/2026 - LAPTOP DELL DỜI XONG 44/44 REPO** (HD-0254 mục 6, Phase CT5). Việc còn lại của phiên này: `logs/handover/20261224_BG-TE1AV_ban-giao-phien-laptop-dell.md`. Dọn build: ~3,04 GB.
>
> **24/12/2026 - `13.145.0` KIỂM VIỆC TRÙNG** (Phase UB1 xong, `viec-trung.py`). **Bước tiếp**: đồng bộ bộ quy ước xuống từng repo (BG-0026 mục 2.0a). Dọn build: 0.
>
> **24/12/2026 - `13.144.0` BẢNG LƯU Ý ĐẦU PHIÊN** (Phase UB2): bảng tối đa 6 dòng ở đầu STATE, hook chèn bảng thay cho việc đọc cả tệp; STATE 229 KB còn khoảng 33 KB.
> 👤 Chạy lại lệnh áp mẫu một lần để cài hook. Dọn build: 0.
>
> **24/12/2026 - `13.143.0` GIAO DIỆN WEBSITE CHUNG** (ADR-0051, chủ dự án duyệt trực tiếp): bỏ luật cấm trùng bố cục; giao diện chung ở `tokens/web-default.json`,
> muốn khác thì khai riêng. Website đang chạy giữ nguyên. Dọn build: 0.
>
> **24/12/2026 - `13.142.0` QUÉT OSV** (Phase UB3): `scripts/quet-osv.py`. Quét `main` của 18 repo: `qulythuchi`, `sound-db` (domutils), `tsuswico` (domutils, ws; PR vá kẹt RI2), `tsusync`
> (cross-spawn, ws, 2 gói NuGet, 2 crate), `lotus-share` (2 crate) có cảnh báo diện chặn. Đã vá `qulythuchi` #151, `sound-db` #119; `tsusync` đã lưu trữ, `lotus-share` chưa có bản vá
> (hai crate không dùng nhánh lỗi mặc định hoặc chờ upstream). KN-0074 đóng ở `13.142.1`. Dọn build: 0.
>
> **24/12/2026 - `13.140.0` NHẮC HẠN TOKEN** (HD-0257, HD-0247): chỉ phiên điều phối, từ 3 ngày trước hạn, mỗi ngày một lần; hook `nhac-han.py`; sổ hạn dựng lại 15 dòng.
> 👤 Chạy lại lệnh áp mẫu một lần để cài hook. **Bước tiếp**: BG-0026 mục 7. Dọn build: 0.
>
> **24/12/2026 - `13.130.0` tới `13.138.0`**: trần trễ phát hành và `nang-phien-ban.py` (HD-0252), ba địa chỉ email (XD-0089), Android 13 (KN-0072), `kiem-deploy.py` (UB4), `thu-muc-tam.py`
> (KN-0073), gỡ luật hỏi còn sót khi gộp PR (HD-0255). **Bước tiếp**: BG-0026 mục 7 (bảng việc còn lại từng repo), rồi Phase UB2, UB3; gắn `kiem-deploy.py` vào workflow deploy khi repo đồng bộ `v13.136.0`.
> Dọn build: ~7,5 GB (41 worktree đã gộp).
>
> **23/12/2026 - `13.128.0` KHÔNG DONATE** (HD-0251, ADR-0047): cổng 5s `check-ung-ho.py`, bãi bỏ ADR-0038. **Bước tiếp**: BG-0026 mục 2.0a, mỗi repo con đồng bộ và sửa
> giao diện một lượt; PR Node #501 nay lấy số `13.129.0`. Dọn build: 0.
>
> **23/12/2026 - `13.126.0` HẠN CHẾ TIẾP CẬN MÃ NGUỒN**: ADR-0046 (HD-0248), giấy phép AGPL-3.0, `quet-lien-ket-web.py`. Đo web: còn liên kết GitHub ở cwico, disk, swico, tramon,
> qulythuchi, compass, pkg. **Bước tiếp**: phiếu con cho từng repo; PR Node #501 lấy số `13.127.0`; PR phiếu con: còn 7 repo CI đỏ sẵn, bảng ở BG-0026 mục 2.1. Dọn build: 0.
> **23/12/2026 - `13.126.1`**: 8 repo Private giữ Private (chủ dự án chốt). `duyet-pr.py`, `duyet-moi-truong.py` đọc tên tài khoản agent từ `tai-khoan-may.tsv` (HD-0249 2.1).
> Đã cài trên máy TSUMIND-DEV. **`13.126.2`**: tài khoản `agent` nay là `tsumind-dev`. Tên cũ đã giữ bằng Org trống. **`13.127.0`**: lệnh cài chuẩn qua
> `tsumind.com`, cổng 5r, nhãn `gh` `tsumind-dev`. **Bước tiếp**: BG-0026 mục 2.0; PR Node #501 nay lấy số `13.128.0`. Dọn build: 0.
>
> **24/12/2026 - `13.129.0` NODE 26.15.1**: mức chuẩn 26.15.1, N-1 26.15.0, tối thiểu bảo mật 26.15.0 (4 CVE mức High). `ci-cho.sh` xử lý xong LO-0066, mã thoát mới 6.
> **Bước tiếp**: phiếu con HD-0241 của từng repo đổi số Node cần ghim; hạn 23/01/2027. Hàng đợi kế: `KN-0072` + điểm cuối XD-0044 (`APP_INTEGRITY.md` 2.7.2 và 2.1.3),
> Phase HD-0252 (tự phát hành). Dọn build: 0.
>
> **23/12/2026 - `13.125.0` BẢN QUYỀN CHỈ GHI TsuMIND**: ADR-0043 mục 2 sửa theo HD-0246 (chủ dự án xác nhận). **Bước tiếp**: 25 repo làm phiếu con HD-0243 bản đính chính.
> Dọn build: 0.
>
> **23/12/2026 - `13.124.0` URL + NGOẠI LỆ UBND**: ADR-0045, cổng `check-url-terms.py`, ADR-0043 mục 3 sửa theo chủ dự án, đóng HD-0014, HD-0019, TM7XR-CK2. **Bước tiếp**:
> bảy website làm HD-0245; PR Node #501 gộp từ 24/12 với số bản kế tiếp. Dọn build: 0.
>
> **23/12/2026 - `13.123.0` DỌN PHIẾU TỒN**: đóng 15 phiếu (KN-0014, 0015, 0017, 0018, 0023, 0025, 0026, 0027, 0030, 0037; LO-0007, 0014, 0015; XD-0010, 0079).
> Còn mở có lý do: XD-0018, XD-0044, LO-0044 chờ 👤; KN-0067 chờ UB1-UB4; LO-0034 chờ LM; phiếu mẹ nhiều repo chờ phiếu con. Dọn build: 0.
>
> **23/12/2026 - `13.123.0` XD-0088 XONG**: ADR-0044, khối `org_workspace` + `push_wake` trong cổng egress. **Bước tiếp**: tsutmylink đồng bộ và khai tệp; 👤 nơi lưu dữ liệu,
> hợp đồng xử lý dữ liệu, hồ sơ đánh giá tác động trước khi dùng dữ liệu thật (ADR-0044 mục 2.3). Dọn build: 0.
>
> **23/12/2026 - `13.121.0` DANH TÍNH + BA PHIẾU KN**: ADR-0043 (tên commit `TsuMIND`, dòng bản quyền có tên pháp lý), `kiem-may.sh`, 5 cron Workers, cổng
> `[patch]` cargo. **Bước tiếp**: phiếu con HD-0243 cho từng repo; thêm `info@` vào `EMAIL.md` 3.1 khi XD-0089 xong; cổng kiểm tên cũ sau khi các repo sửa. Dọn build: 0.
>
> **23/12/2026 - `13.119.1` LƯỢC THÔNG TIN NỘI BỘ**: sổ tay dựng lại máy và `trang-thai-sao-luu.sh` không còn địa chỉ mạng, độ dài mật khẩu (đề nghị của
> tsumind). Máy agent cần khai `Host tsumind-lm` trong `~/.ssh/config` thì script mới đo được LM. Lịch sử git và thẻ cũ giữ nguyên. Dọn build: 0.
>
> **23/12/2026 - RÀ ĐỊNH KỲ + PR #493, #495**: rà sâu còn 1 vi phạm: Scorecard *Vulnerabilities* do Pillow GHSA-rr9w-vmjp-9cg9, chưa có bản vá, đường mã lỗi
> không dùng (`THREAT_MODEL.md` mục 3 điểm 3). #493: phiếu trùng mã đổi thành `LO-0065` (đã đóng), `HD-0243`; phiếu XK-0009 chỉ giữ ở `tsumind-infra` (repo này
> công khai). #495 đổi số thành `13.119.0`. **Bước tiếp**: nâng Pillow khi có bản > 13.0.0; phiếu mới chờ xử lý: `XD-0088`, `HD-0243`, `KN-0071`, `KN-0070`, `KN-0068`.
> Hàng đợi: nâng mức chuẩn Node lên 26.15.1 (`truoc` 26.15.0) theo đề nghị của tsumind, sớm nhất 24/12/2026 vì ADR-0041 bắt chờ 7 ngày.
> 👤 XK-0009 (việc ở mục 2 của phiếu, bản đủ ở nhánh `bao-mat/ban-sao-phieu-xk` của `tsumind-infra`, chưa vào `main`). Dọn build: ~0 GB.
>
> **23/12/2026 - HD-0242 mục 2.2 (app-lich) XONG**: Environment `versions` (nhánh `main` + thẻ `v*`, chưa có secret) + ruleset thẻ `release-tags`,
> `release-tags-admin-only` (chủ dự án chạy lệnh, hook chặn agent ghi ruleset). **Bước tiếp**: website chính đặt `TSU_VERSIONS_TOKEN` rồi `--kiem`.
> **23/12/2026 - `13.118.0` LO-0064 ĐÓNG**: mẫu ghim Node 26.15.0/Flutter 3.50.3, 5p quét `templates/`, 5d chấp nhận bản Node đủ X.Y.Z, thêm hai script vào
> `sync-scripts.list`, 5p TRƯỢT từ 17/01/2027. **Bước tiếp**: tsumind, homebrew-tap, linux-packages, scoop-bucket đồng bộ + ghim Node (HD-0241). Dọn build: 0.
>

## Hàng đợi task (làm từ trên xuống)

- [~] 30/12 (`dell`): đổi tên máy thành `TSUMIND-DELL` (`v13.181.1`, `MACHINE_REBUILD.md` mục 23); `~/.claude/CLAUDE.md` máy `dell` đã khớp HD-0314; thẻ `v13.181.0` đã đẩy; phiếu kênh cho `vp`, `lm`. Chủ dự án đã bấm Yes 30/12, Windows đã nhận tên mới. **Bước tiếp**: 👤 khởi động lại máy khi các phiên đã nghỉ; sau đó kiểm mục 23 và lượt sao lưu 21 giờ (tối 29/12 trượt ở bước kiểm kho vì khoá sót; `chay-dinh-ky.sh` của máy thiếu bước `unlock` của ADR-0040, đã thêm 30/12).
  23:02 30/12: máy đã khởi động lại, `hostname` ra `TSUMIND-DELL`, `kiem-mot-may.py` ra nhãn `dell`, 7 timer còn lịch. Còn lại: lượt sao lưu 21:00 31/12 đạt (chạy lâu hơn do đổi tên máy) thì đánh `[x]`.
- [x] 31/12 (`dell`): LO-0110 từ tsufiles, `check-do-tre-phat-hanh.py` không còn tính commit chỉ chạm tệp ngoài sản phẩm (`v13.184.1`). Dọn build: 0.
- [x] 30/12 (`dell`): `tsudev-tsudev` chỉ còn Member ở ba org, đã gỡ quyền trực tiếp ở 25 repo (một tháng qua không đẩy lần nào; LM đẩy game bằng `tsumind-dev`).
- [x] 30/12 (`dell`): chủ dự án giao tự chọn cách tách mã và bí mật giữa `dell` và `lm`: giữ sao lưu 21:00, mã chỉ qua GitHub, thêm `scripts/keo-moi-repo.sh` (`v13.184.0`, ADR-0040 mục 2.7). Đo trên `dell`: 49 repo, 23 chậm, 0 lệch hướng,
  `dancu` không fetch được. `lm` báo xong 31/12 (phiếu kênh #25): 17 repo kéo, 0 lỗi, chưa đặt lịch hằng ngày. `tsu-kho` chưa cài trên `dell`: chưa có khoá nào cần chia, cài khi cần. 9 tệp bí mật (5 repo khách và cá nhân) không có mục trong kho khoá; phạm vi sao lưu LM có phủ. Dọn build: 0.
- [x] 30/12 (`dell`): KN-0106 vào `APP_INTEGRITY.md` v2.20.0 (`v13.183.0`); phiếu con đã đặt ở `app-lich`, `tsutmylink`. `tsuscan` chưa có receiver này trong mã Kotlin trên `main`.
- [ ] 30/12 (`dell`), Change of Address `tsudev.com` sang `tsumind.com`: đã thêm TXT xác minh và xác minh `tsudev.com` ở Search Console, tài khoản Google thứ hai trong trình duyệt (`/u/1/`, cùng tài khoản giữ `tsumind.com`). Chủ dự án
  đồng ý gửi; đã bấm ba lần, Google đều báo "Không thể tìm nạp trang http://tsudev.com/", yêu cầu CHƯA được nhận. Đo cùng lúc: `http` và `https` đều 301, Cloudflare ghi Googlebot nhận 301 lúc 16:54 UTC, tường lửa không chặn lượt nào từ
  mạng Google. Cộng đồng Google báo lỗi này nhiều, khuyên chờ 24-48 giờ. **Bước tiếp**: thử lại từ 01/01/2027, cần 👤 đăng nhập lại (hồ sơ Edge đã xoá sau phiên). Không nới tường lửa vì lỗi này. Khởi động lại máy: xong.
  00:42 31/12: chủ dự án đăng nhập lại, bấm lần thứ tư, cùng lỗi. Công cụ kiểm tra URL của Google thì đã tải được `http://tsudev.com/` ngày 28/12, thấy chuyển hướng và chọn `https://tsumind.com/` làm trang chính tắc: chuyển hướng đã có tác dụng, còn thiếu bước báo Google.
  "GitHub CLI" của `nguyentrangtinhsu`: thu hồi có hiệu lực 00:41 31/12, sau đó 👤 đăng nhập `gh` lại; `kiem-tai-khoan-may.sh` đạt đủ 5 nhãn, active `tsumind-tsudev`. Dọn build: 0.
- [x] 30/12 (`dell`), ba phiếu từ tsuguard: LO-0102 xong (`homebrew-tap` #44, "Doi chieu kenh goi" xanh lại); LO-0098 xong (`tsutramon` #210) và LO-0106 xong (`nguyentrangtinhsu/mieubathuong` #19, #20), workflow trên `main` xanh lại. Dọn worktree.
- [ ] HD-0318 (30/12, `dell`): `v13.182.0` chốt một sổ `docs/store/antivirus.md`; workflow VirusTotal chung đã sửa lỗi báo sạch nhầm (`.github` #23, #24), thêm workflow đo lại (#25), phiếu `HD-0322` gửi 16 repo.
  Đo lại 30/12 xong 58 tệp: 6 còn cờ, 12 chưa từng quét; La bàn hết cờ cả hai APK. Đã gửi 10 thư và 3 biểu mẫu SecureAge (kết quả ở `20261230_HD-0318.ho-so-gui-hang.md`). **Bước tiếp**: đo lại 02/01-06/01; Rising trả thư từ cả hai hộp Gmail (`550 5.7.1`), biểu mẫu web cũ 404: còn cờ sau khi đo lại thì 👤 gửi từ `security@tsudev.com` qua Resend (`docs/EMAIL.md` mục 6).
  Phiếu kênh #24 xong phần `dell` (30/12): `vp` đã nhận và mở được, bản mã hoá trên `dell` đã xoá.
  Sau đó làm phần còn lại của phiếu `KN-0102`: bảng tổng, quét tệp bên trong bộ cài, đo lại định kỳ.
- [x] 29/12 (`dell`): HD-0314 (`v13.181.0`): chọn mô hình hai chiều, mọi máy mặc định `opusplan`. Còn: 👤 mỗi máy chạy một lần dòng lệnh `[12.9]` hook in đầu phiên; `~/.claude/CLAUDE.md` từng máy còn quy tắc cũ (300K, `/model opus`), 👤 quyết việc sửa.
- [x] 29/12 (`dell`): đã thu hồi phiên GitHub của `bp-profile`; rà bảo mật repo/org: đóng 6 cảnh báo có lý do, bật quét bí mật ở 4 kho `TsuGameLabs/*-releases`, phiếu `LO-0086` (tsutramon). Còn: 👤 ruleset 4 kho đó, 👤 bắt buộc 2FA ở TsuTmyLINK (sau khi mọi quản trị viên đã bật), repo UBND chưa rà.
- [x] 29/12 (`dell`): sitemap Google/Bing 15/15 (BG-0049 mục 4); phiếu `LO-0082`; canh DNS chạy tại `dell` khi Actions hết phút; cài lại `sao-luu-khoa-ky.sh`. Còn: 👤 diễn tập khoá ở terminal riêng, Change of Address. Phiếu KN tsuguard 29/12: CI `lotus-share`, `tsufiles` hạn 23/01 (không phải 01/01); 401/403 thì kiểm token `tsumind-workers-deploy-20261202` đã vô hiệu trước; còn bổ sung sổ hạn, xét thu hồi token turnstile.
- [x] **DL1 - bẫy thư mục dữ liệu khi đổi định danh** ĐÃ VÀO `TSUMIND_MIGRATION.md` v1.2 mục 0.5.1 (v10.11.0, 02/12; phiếu con
  thêm tsufiles, tsutramon) (01/12, từ qulythuchi #100/#111; phiếu `logs/handover/20261201-DL1_*`). Đưa bảng + quy tắc
  vào `TSUMIND_MIGRATION.md` mục 0.5 ở bản bộ quy ước kế tiếp (sau PR ADR-0003 TK1 để tránh đụng phiên bản). Phiếu con: lotus-share, sound-db, tsuscan
  (qulythuchi đặt) + tsucwico, tsuswico (ĐÓNG #112 - có bước chép + test), tsucontact, tsudisk (điều phối đặt). ⚠ tsucwico `identifier` còn `com.tsudev.cwico` - đổi là mất `appDataDir`.
- [ ] **B10S scoop-bucket** đổi URL `tsudev-org` → `tsumind-org` cả bucket (P8-T04; phiếu `scoop-bucket/logs/handover/20261201-B10S_*`). Không gấp
  (URL cũ còn chuyển hướng). Chưa có phiên scoop-bucket.
- [x] **Token hết hạn `~/.config/tsudev/cloudflare.env` ĐÃ XOÁ** (`shred` 19:2x 01/12) sau khi game-kit #19, nuicam3d #149, tsumind #447 gỡ tham chiếu.
  👤 `~/.config/tsudev/cloudflare-access.env` cũng hết hiệu lực: khi cần sửa Access, chủ dự án tạo token (Access: Organizations/IdP/Groups Edit + Access: Apps and
  Policies Edit) vào `~/.config/tsumind/cloudflare-access.env`, rồi xoá tệp cũ.
- [x] (thay bằng HD-0257, `v13.140.0`) **HT1 sổ hạn token** (phiếu `~/projects/logs/handover/20261201-HT1_*`, phiên tsudev): công cụ `scripts/agent-hooks/so-han.py`
  + nhắc ở `phase-context.py` (<= 14 ngày/đã hết/không hạn, mọi phiên) ĐÃ CÀI. Sổ máy `~/.local/share/tsumind/so-han.tsv` (9 dòng; hạn
  Cloudflare đo bằng API verify chỉ đọc). Lịch gộp `Downloads/tsumind-lich-han-khoa-nen-tang.ics`. Gần nhất: `tsu2015-cloudflare`
  30/12 (nhắc 16/12), `cloudflare-tsumind-pages` 31/12 (nhắc 17/12). 02/12 (chủ dự án ủy quyền): đã xoá sổ cũ
  `so-han-token.tsv` (shred, không đọc) + `.ics` lẻ; đủ hạn 9/9 - winget PAT `public_repo` 24/02/2027 (header GitHub), Resend
  (sending access) + VirusTotal không hỗ trợ hạn ⇒ hạn tự đặt xoay 90 ngày 02/03/2027; lịch gộp sinh lại (18 sự kiện) và đã mở để
  nhập. Chủ dự án đã nhập lịch vào Outlook 02/12. Còn: quy tắc 12.6 điểm 4 trong PR #134; phiếu con HT1 phát cùng phiếu con
  TK1 sau khi ADR chấp nhận. 02/12 (góp ý phiên tsudev): sổ thêm cột `ten_hien_thi` + `trang_quan_ly` (chủ dự án tìm token
  trên dashboard theo tên, không theo tên tệp); pages = "tsumind-pages-deploy-20261201" (Account API Tokens); tsu2015 = user
  token, không đọc được tên. Theo TK1 mục 69 (ghi production <= 30 ngày) KHÔNG gia hạn sớm: pages gia hạn Edit TTL <= 30 ngày
  vào 17/12; tsu2015 chuyển sang token pages tầng 1 trước 30/12, chưa kịp thì gia hạn <= 30 ngày vào 16/12.
  ~~HẠN CỨNG 16/12~~ (hết hiệu lực: token tsu2015 gia hạn tới 02/03/2027): phát phiếu con TK1/HT1 cho tsu2015 (ADR #134 chưa gộp thì vẫn phát phiếu riêng phần chuyển token
  deploy tsu2015, không chờ) - không thì deploy tsu2015 gãy 31/12. 02/12: ĐÃ ghi hạn này vào phiếu sẵn có của tsu2015
  `logs/handover/20261201-TK1_chuyen-token-tang-1-va-deploy-ci.md` (chưa theo dõi bởi git ở repo đó; phiên tsu2015 đọc khi mở).
- [x] 👤 **Sao `AGE_IDENTITY`** ngoại tuyến: XONG 02/12 theo báo cáo phiên tsucwico (chủ dự án sao rồi đồng ý xoá bản rõ khoá updater tsucwico).
- [ ] **⛔ SỰ CỐ MH1 01/12/2026 (HARD STOP 4b) - chờ chủ dự án.** Khi khảo sát MH1, `noleak-inspect.py` in nhầm dòng bí mật thô
  (base64 có `=`) như tên khoá ⇒ lộ trong output phiên (KHÔNG lộ ra git/log/tệp công khai). Đã sửa công cụ (#135) + cài lại `~/.claude/hooks`.
  Phiếu XK2 (chưa commit, repo con tự commit): app-la-ban `logs/handover/20261201-XK2_xoay-khoa-quyen-loi-prod.md` (khoá quyền lợi
  production LỘ TOÀN BỘ - đề xuất xoay + đổi tệp sang KEY=VALUE); tsucwico `logs/handover/20261201-XK2_ban-ma-hoa-khoa-updater-hien-trong-phien.md`
  (chỉ bản ĐÃ MÃ HOÁ khoá updater lộ, mật khẩu không lộ - khoá ký: KHÔNG xoay, tách tệp mật khẩu khỏi thư mục khoá).
  Đã quyết (ủy quyền 01/12): (1) XOAY khoá la-ban; (2) GIỮ khoá tsucwico - giao repo qua phiếu XK2. Còn 👤: (3) 3 tệp RAW_TOKEN cần đổi KEY=VALUE:
  `~/.tsudev-pkg-gpg/PASSPHRASE-KHOA-CHINH.txt`, `~/khoa-ky/qulythuchi/qulythuchi-upload.pass`, `~/khoa-ky/qulythuchi/qulythuchi-apk.pass`
  (tự sửa hoặc ủy quyền rõ `noleak-inspect.py --to-env`); (4) `sudo apt install age minisign`.
- [ ] **MH1 tiếp**: phiếu con ĐÃ PHÁT 18:2x 01/12 cho 17 repo (bảng `logs/MH1_TRACKER.md`); repo con tự làm + commit phiếu. Quyết định XK2 đã ghi
  (la-ban: XOAY không gián đoạn; tsucwico: GIỮ khoá updater). Phiên điều phối: cập nhật tracker khi repo báo xong.
  **02/12**: phiên điều phối làm xong tsu2015, tsuscan, tsucontact, tsumind-infra, tsuguard, tsudisk (không có việc mã hoá), lotus-share
  (lotus-share #139 đã gộp); linux-packages XONG (khoá GPG chuyển ra `.tar.age` trên E:, xoá khỏi máy); UBND XK5 đóng. **Còn: app-la-ban** (XK2 xoay khoá quyền lợi
  prod TRƯỚC, rồi PEM/service account) - ngữ cảnh riêng, Opus, gõ "tiếp MH1 app-la-ban".

- [x] **TK1 agent**: PR tài liệu #140 đã gộp (kiểm kê, đoạn thay CLAUDE.md, bản nháp phiếu con). PR ADR #134 để mở, đã cập nhật
  theo main, thêm 12.6 điểm 4 (sổ hạn HT1). 👤 chủ dự án duyệt/merge #134.
- [x] **TB1 - `.tsubak` trong ràng buộc Dart** XONG: tsulink #13 gộp (main `91fa03e`, CI xanh). Điều phối làm nốt sau khi agent dừng
  vì hạn mức, sửa: alias `R` trùng (mã sinh không biên dịch), tệp hỏng báo `Io` ⇒ `Corrupt` (+ test sửa từng byte), báo nhầm
  GitGuardian (tham số `password` đặt cuối, gộp một commit; `.gitguardian.yaml` #14). Phiếu ghi đúng trạng thái tag (#15).
  **Release `v0.7.0` tsulink ĐÃ CÓ** (02/12 00:12, đích `f245a3b` = sau sửa TB2: tên gói `tsulink_dart` để cargokit đóng gói
  thư viện + job CI dựng app Flutter Linux thật, #17). sound-db #88 đã ghim `f245a3b` (= v0.7.0; phiên sound-db tự đổi chữ ghim + xử lý GitGuardian). qulythuchi: phiếu thông
  tin `logs/handover/20261202-TL2_tsulink-v0.7.0-tsubak-cho-dart.md` (02/12).

- [x] **TK1 - ADR-0003 ĐÃ CHẤP NHẬN 02/12/2026** (chủ dự án tự merge PR #134). Bộ quy ước `v10.11.0` (ADR trạng thái, `SECURITY_BASELINE`
  v3.4.0 12.6, CHANGELOG). `~/.claude/CLAUDE.md` đã áp khối "🔑 Token nền tảng theo (tài khoản × nhóm quyền)" (+ dòng sổ hạn HT1).
  Phiếu con TK1+HT1 ĐÃ PHÁT 02/12 (13 repo, `logs/handover/20261202-TK1-ADR3_*`, chưa commit ở repo con); phiếu cũ qulythuchi, tsutramon,
  tsu2015 đổi trạng thái "làm được ngay". Token tầng 1 Pages `cloudflare-tsumind-pages.env` sẵn (hết 31/12, gia hạn <= 30 ngày 17/12).
- [ ] **TK1 theo dõi**: repo con báo token cũ hết chỗ dùng ⇒ 👤 thu hồi; ghi sổ hạn token mới (`so-han.py`). 02/12: chủ dự án gia hạn
  `tsumind-pages-deploy-20261201` + `tsu2015-agent` 90 ngày (đo `tokens/verify`: hết 02/03/2027, nhắc 16/02/2027) ⇒ hết hạn chót 16/12;
  lưu ý 12.6 đặt token ghi production <= 30 ngày - đây là ngoại lệ chủ dự án chọn, lần gia hạn sau theo 12.6.
- [x] **XK2 ĐÓNG** 02/12: chủ dự án bỏ quyền "Account API Tokens Write" khỏi token Pages; xoá 2 token đã hết hạn (`20261111-access`,
  `20261116-Workers`). Còn 👤: xoá tệp vô hiệu `~/.config/tsudev/cloudflare-access.env` (agent bị chặn xoá - chủ dự án `shred -u`);
  `tsudev/scripts/cloudflare-access-console.sh` cần token Access mới (tầng 1 nhóm hạ tầng nhạy) khi dùng lại; `20261130-tokens`
  (Access Custom Pages +5) chưa rõ nơi dùng. `nuicam3d/agents.sh` vẫn trỏ tệp đã xoá (phiếu TK1 ban-do-3d).
- [x] **TK1 tsutramon XONG** (PR #133 `e9bac93`): deploy đọc `cloudflare-tsumind-pages.env`, `--kiem` + deploy thật ĐẠT; workflow
  tầng 0 `website-deploy.yml` (environment production chỉ `main`, chưa có secret thì bỏ qua). DL1 tsutramon XONG (PR #134).
  👤 (1) tạo token CI Account API "Cloudflare Pages: Edit" <= 30 ngày ⇒ secret `CLOUDFLARE_API_TOKEN` environment production
  `tsumind-org/tsutramon` + ghi sổ hạn; (2) thu hồi user token `tsutramon-cloudflare` (sổ đã đánh dấu CHỜ THU HỒI).
  Kiểm kê (3): Account API tokens còn 4 token chưa ai đụng - `pkg-tsudev-s3-access`, `sumy-media-upload` (dự án khách, chỉ ghi nhận),
  `20260816-tsudev-s3-access` (có thể cũ/trùng), `R2 Account Token` (có thể phạm vi rộng).
  Kèm: TM-L (đổi thư mục `~/projects/tsugamelabs/tsudev-*`) chưa chạy, game-kit đang chờ.

- [ ] **MH1 - mã hoá mọi khoá/bí mật lúc lưu trữ, toàn hệ** (chủ dự án yêu cầu 01/12/2026, phiếu
  `logs/handover/20261201-MH1_ma-hoa-du-lieu-bi-mat-luc-luu-tru-toan-he.md`, chuyển từ repo tsumind sang đây). Việc phiên điều phối: phát phiếu
  con `20261201-MH1_*` cho từng repo (như AM1) + bảng theo dõi; agent repo tự kiểm kê/mã hoá lại CÙNG khoá, ký thử trước khi `shred`. Mẫu: tsufiles
  PR #165. Làm ở NGỮ CẢNH RIÊNG (chạm khoá ký phát hành ⇒ Opus), gõ "tiếp MH1".

- [ ] **TMD1 còn mở (01/12 15:1x: qulythuchi + swico gắn xong và đã 301 cùng tramon; Bot Fight Mode tắt - ADR-0003 infra; TM5: báo qulythuchi đổi PUBLIC_ORIGIN khi IdP đăng ký `https://qulythuchi.tsumind.com/auth/callback`) (01/12/2026 tối)** - phiếu chủ `logs/handover/20261201-TMD1_*` mục 7:
  1. ~~**Deploy lại website tsufiles**~~ XONG 01/12 (c6ba9dd2, version `19495c29`, kiểm đạt) - giữ lệnh làm mẫu cho lần sau; trước đây chờ `tsumind-org/tsufiles#160` (B9) gộp: worktree sạch từ `origin/main`, `npm ci` trong `website/`,
     `TSUFILES_CF_ENV=~/.config/tsumind/cloudflare.env tools/deploy-website.sh --kiem` rồi chạy lại không `--kiem`; kiểm
     `tsumind-infra/scripts/check-hosts.sh files` + `/phien-ban.json` 200 ở cả hai host.
  2. ~~**DS `tsumind.com`**~~ XONG 02/12 12:14 (verify-public đạt toàn bộ). Ghi cũ: sau 16:08 02/12 chạy `tsumind-infra/scripts/verify-public.sh tsumind.com`; vẫn trượt ⇒ điều tra Registrar (không tắt/bật DNSSEC).
  3. Host Worker do repo tự gắn (cwico, swico, contact, disk, lotus, sound, qulythuchi, compass-api(-stg), phong-nuicam3d, id/TM5) - đo + ghi tracker khi repo báo.
  4. `pkg.tsumind.com`: gắn R2 domain bucket `pkg-tsudev` khi linux-packages sẵn sàng thêm route.
  5. Workflow lệch định kỳ + sao lưu DNS tuần ở tsumind-infra (cần token chỉ-đọc trong GitHub Secrets - Phụ lục A).
  6. Rà updater tắt tự theo chuyển hướng (tsutramon, tsuswico, tsucwico, tsucontact) để bổ sung `exempt_host_paths` trước TM10.
  8. ~~**Bật 301 `tramon.tsudev.com`**~~ XONG 01/12 (chủ dự án cho phép trong phiên điều phối; tsumind-infra PR feat/tm10-tramon-301-ap; kiểm đạt). Ghi cũ: **👤 Bật 301 `tramon.tsudev.com` → `tramon.tsumind.com`** (TM10, host đầu tiên): tsutramon báo xong TM7 + TMD1 (PR #114), không cần
     miễn trừ. Kế hoạch đã kiểm: đúng 1 rule `tsumind_redirect_hosts`. Lệnh `apply-zone.sh tsudev --apply` bị trình kiểm duyệt quyền chặn ⇒ chủ dự án
     duyệt/tự chạy: thêm `"tramon.tsudev.com"` vào `redirect_ready_hosts` (iac/zone-tsudev/zone.json) rồi `scripts/apply-zone.sh tsudev --apply`.
     `trafficmonitor.tsudev.com` cần rule riêng (nhãn khác) - chưa làm. Đã thêm miễn trừ `tsudev.com/oidc/`, `/api/` cho lúc bật apex.
  9. **TM7U** (phiếu `logs/handover/20261201-TM7U_check-naming-bo-qua-tep-utf16.md`, từ tsutramon): `check-naming.sh` dùng `git grep -I` bỏ qua tệp
     UTF-16 (.rc) ⇒ xanh giả. Việc của bộ quy ước - làm ở ngữ cảnh riêng (mẫu: bước CI của tsutramon).
  7. Tệp bí mật còn chờ chủ dự án quyết: bảng ngay dưới (render, resend cũ, winget, neon, cloudflare cũ còn script trỏ).

- [ ] **UIF1/UIF2 (từ tsumind-ui-flutter, 01/12/2026)** - điều kiện còn lại của TM7b thư viện; phiếu đã đặt (chưa commit) ở repo đích,
  CHƯA có phiên nào ở 3 repo này (ListAgents 01/12) ⇒ chủ dự án mở phiên khi cần, gõ "tiếp UIF1"/"tiếp UIF2":
  `tsudev/logs/handover/20261201-UIF1_*` (repo tsumind, đi cùng TM5: issuer + scope `tsumind.*`),
  `qulythuchi/logs/handover/20261201-UIF2_*`, `sound-db/logs/handover/20261201-UIF2_*` (tsudev_ui v0.4.0 → tsumind_ui v0.12.0).
  Xong mục nào ⇒ phiên repo nhắn `tsudev-ui-flutter-4c` (hoặc ghi STATE tsumind-ui-flutter). Xong cả 3 ⇒ TM11 thư viện mở khoá.

- [x] **TS-15** XONG trong v3.4.0 (10/11/2026): `tsudev-contact` xếp hạng C ở `AUTH_AND_ACCOUNT.md` mục 1.

- [x] **v3.4.0** XONG - nhãn + Release `v3.4.0` đã có (kiểm lại 21/11/2026).

- [x] **TS-18** XONG 09/11/2026 - thay bằng đồng bộ thẳng lên `v3.2.0`: tsudev #208, tsudev-contact #8,
      tsudev-cwico #35, tsudev-swico #10 (đóng #13/#9 v3.1.1 treo). Cả 4 xanh CI, `.standards/scripts/` đủ 2 file.

**Từng chờ chủ project quyết (đã giao agent chọn 21/11/2026):**

- [x] **MAJOR v5.0.0** XONG 21/11/2026 - chủ dự án giao agent chọn phương án ("mỗi dự án có đặc trưng riêng"):
      lớp nền chung đen tuyền + lớp bản sắc `tokens/products/` cho 11 sản phẩm, gỡ `color.warm`.
- [x] **TS-8** ĐÓNG 21/11/2026 trong v5.0.0 - logo 13/11/2026 có chữ "dev" **xanh**; dải cam `--color-dev-*` ở
      `tsucwico` là di sản, gỡ theo phiếu STD50 của repo đó (`BRAND_ASSETS.md` mục 5).

**Việc của repo con (theo phiếu STD50, mỗi repo hai PR):** tsudev, tsucwico, tsuswico, tsucontact, tsufiles,
lotus-share, tsudev-trafficmonitor, qulythuchi, tsudisk, sound-db, app-la-ban. Repo này không làm hộ.

**Theo dõi STD50 (đo 21/11/2026 22:45 từ phiếu `logs/handover/20261121-STD50_*` của từng repo):**

| Repo | Trạng thái |
| --- | --- |
| tsudev | ĐÓNG - PR 1 #356, PR 2 #358 |
| lotus-share | PR 1 #114 + PR 2 #115 xong |
| tsucwico | PR 1 đang trên nhánh `feat/pro-jws-gia-han` (commit `7f97999`) |
| qulythuchi | phiên repo đó đang làm (AKB SES-20261121-2242-2012) |
| tsuswico, tsucontact, tsufiles, tsudev-trafficmonitor, tsudisk, sound-db, app-la-ban | chưa nhận |

Repo con đọc phiếu của chính mình; repo này chỉ cập nhật bảng khi đo lại, không nhắc hộ. Chưa repo nào phản hồi lỗi
ngược về `tokens/products/` - có thì mở việc TS mới ở đây.

## Đang thực hiện

| Task | Agent | Bắt đầu |
| --- | --- | --- |

## Đã hoàn thành (mới nhất trên cùng)

> Mục cũ: `logs/STATE_LUU_TRU.md`.

## Quyết định quan trọng

> Quyết định kiến trúc lớn thì viết ADR riêng theo `docs/templates/ADR.md` và chỉ
> ghi một dòng tham chiếu ở đây.

- 25/08/2026 - **Cổng kiểm thuộc bộ quy ước, không phải file riêng của repo con.**
  `scripts/check-standards.sh` bị lần đồng bộ ghi đè, và `--check` bắt lỗi nếu nó
  cũ đi. Đổi lấy: repo con mất quyền sửa cổng kiểm cho hợp cảnh của mình. Chấp
  nhận đánh đổi đó, vì cổng kiểm tự cũ đi trong im lặng còn tệ hơn không có cổng
  kiểm - nó phát tín hiệu "đạt chuẩn" sai. Muốn đổi cổng kiểm thì đổi ở trung tâm.
- 25/08/2026 - **`--check` trả lời "bản sao của tôi có bị sửa trộm không", KHÔNG
  trả lời "tôi đã nâng cấp chưa".** Câu thứ hai là việc của PR định kỳ ở
  `docs/SYNC.md` mục 5.2, không phải của cổng chặn merge. Trộn hai câu vào một
  cổng là lý do việc ghim theo nhãn chưa bao giờ có tác dụng thật.

- 25/08/2026 - **Repo này `MUST` đẩy mã bằng tài khoản `tsudev-tsudev`.** Máy có
  hai tài khoản `gh` cùng đăng nhập; `credential.helper` toàn cục lấy token của
  tài khoản **đang hoạt động**, không lấy theo `user.name` của repo. Đặt sai tài
  khoản thì `git push` trả `403` chứ không báo gì rõ hơn. Kiểm bằng
  `gh auth status`, đổi bằng `gh auth switch --user tsudev-tsudev`.

- 24/08/2026 - **`logo-tsudev.png` KHÔNG được dùng cho sản phẩm** (chủ project
  quyết lại 24/08/2026, khẳng định quyết định cũ). File đó là bản sao đúng từng
  byte của `assets/brand/variants/tsudev-badge-cyan.png` (md5 `00c334bc...`).
  Yêu cầu "áp logo này cho mọi project" được hiểu là **siết quy tắc bắt buộc**:
  mọi sản phẩm phải đủ bộ logo/favicon/icon/ảnh chia sẻ sinh từ dây chuyền chính
  thức cam/navy, có cổng kiểm CI canh. Nhận diện **không đổi**.
  Chi tiết: `docs/BRAND_ASSETS.md` mục 12 và 13.
- 24/08/2026 - **Trần `page_size` nâng từ 100 lên 200** (chủ project quyết). Đây
  là nới lỏng nên nó có giá: `MUST` có giới hạn tần suất riêng cho `page_size` từ
  100 trở lên, và `MUST` chuyển sang phân trang con trỏ khi tập dữ liệu vượt
  100.000 bản ghi. Hai ràng buộc đó là **điều kiện** của việc nâng trần, không
  phải khuyến nghị kèm theo. Chi tiết: `docs/DATA_TABLE.md` mục 8.
- 24/08/2026 - **`tsudev.com` là Nhà cung cấp danh tính duy nhất của hệ sinh
  thái.** Google và GitHub nối vào IdP đó, `MUST NOT` nối thẳng vào từng project.
  Lý do: mỗi `client_id` thừa là một bề mặt tấn công thừa, và nối thẳng thì cùng
  một người ở hai sản phẩm thành hai tài khoản khác nhau. Chi tiết:
  `docs/AUTH_AND_ACCOUNT.md` mục 2.
- 24/08/2026 - **Bản này là MAJOR, không phải MINOR.** Ba tài liệu mới đều mang
  quy tắc mức `MUST` buộc repo con sửa mã (thêm bộ chọn số bản ghi, thêm cơ chế
  xác minh, bổ sung tài sản nhận diện). Theo `docs/VERSIONING.md` mục 1, buộc sửa
  mã là định nghĩa của thay đổi phá vỡ. CHANGELOG có mục "Hướng dẫn nâng cấp" 4
  bước, trong đó bước 1 (dọn em-dash) `MUST` làm **trước** khi đồng bộ.

- 24/08/2026 - **Repo chuyển Private sang Public.** Private buộc mỗi repo con giữ
  một token để đồng bộ (đẻ thêm secret phải quản lý), trong khi Public mở khóa
  Actions không giới hạn phút, CodeQL, Secret Scanning và Push Protection miễn phí.
  Nội dung repo là quy ước và mã màu, không chứa bí mật nào.
- 24/08/2026 - **`.standards/` được COMMIT vào repo con**, không phải submodule.
  Lý do: đọc được offline, CI kiểm được không cần gọi mạng, và lịch sử git của repo
  con truy nguyên được nó tuân bản quy ước nào tại thời điểm nào. Chi tiết:
  `docs/SYNC.md` mục 2.
- 24/08/2026 - **Quyền chỉ-đọc của `.standards/` chỉ là rào chắn nhẹ**, không phải
  lớp bảo vệ. Git không lưu bit đó nên nó bị trả lại sau mỗi lần checkout. Cơ chế
  phát hiện sửa trộm thật sự là `sync-standards.sh --check`. Ba lỗi liên tiếp
  (`v2.2.1`, `v2.2.2`, và lần hỏng `rm -rf`) đều đến từ việc coi quyền file là lớp
  bảo vệ chính.
- 08/12/2026 - **TS-4 BỊ THAY bởi [ADR-0028](../docs/adr/0028-web-su-kien-rieng-tu-wedding-sumy.md)**: chủ dự án chốt `sumy-wedding` thuộc
  TsuMIND (loại web sự kiện riêng tư có máy chủ), được đồng bộ `.standards/`. Đoạn TS-4 dưới đây chỉ còn là lịch sử.
- 24/08/2026 - **`sumy-wedding` KHÔNG thuộc hệ sinh thái tsudev** (TS-4, đã quyết,
  phiên sau không hỏi lại). Đó là trang thiệp cưới cá nhân cho một sự kiện một
  lần, Private, không mang nhận diện tsudev, không có người dùng ngoài, và đã ngủ
  từ 27/07/2026. `MUST NOT` đồng bộ `.standards/` xuống đó: bộ quy ước sẽ thêm
  `logs/`, cổng kiểm CI và nghĩa vụ bàn giao cho một repo không có phiên làm việc
  nào nữa - chi phí ròng, không lợi ích.
  Ngoại lệ duy nhất, và là điều kiện của quyết định này: repo đó là Next.js có
  Prisma và lưu dữ liệu khách mời (mức **D2** theo `SECURITY_BASELINE.md` mục 2),
  nên nếu **mở lại để sửa**, việc đầu tiên `MUST` là ghép
  `templates/gitignore/base.gitignore` + `node.gitignore` và soát `.env` chưa lọt
  vào lịch sử git. Không đồng bộ toàn bộ quy ước, chỉ đúng phần đó.
- 24/08/2026 - **Số người duyệt PR phụ thuộc quy mô đội, không phải hằng số.**
  Repo một người `MUST` đặt `0` vì GitHub không cho tự duyệt; phần chặn thật là
  cổng kiểm bắt buộc + áp cả với admin, không phải con số duyệt. Chi tiết:
  `docs/GIT_WORKFLOW.md` mục 4.4.
- 24/08/2026 - **Huy hiệu xanh cyan KHÔNG phải nhận diện chính thức** (chủ project
  quyết 24/08/2026). Cam/navy giữ nguyên. File giữ ở `assets/brand/variants/` có
  nhãn "không dùng cho sản phẩm" - giữ để không mất, không phải để dùng. Chuyển hệ
  sinh thái sang nó là một cuộc đổi nhận diện, `MUST` làm đồng loạt website + app +
  favicon + avatar + ảnh chia sẻ. Chi tiết: `docs/BRAND_ASSETS.md` mục 11.
- 24/08/2026 - **Bản gốc thiết kế được commit vào repo quy ước, ở `assets/brand/`.**
  Đó là thứ duy nhất trong hệ sinh thái không dựng lại được nếu mất, mà lại đang chỉ
  nằm trên một máy. Đặt ngoài `docs/tokens/templates/scripts` nên không vào
  `MANIFEST.sha256` và không đi theo `sync-standards.sh` - repo con không gánh thêm
  1.7MB. Chi tiết: `docs/BRAND_ASSETS.md` mục 1.
- 24/08/2026 - **Màu thương hiệu tách khỏi token giao diện.** Xanh `tsu` và cam
  `dev` lấy mẫu từ logo, chỉ dùng cho phần nhận diện, `MUST NOT` ghi đè token ngữ
  nghĩa trong `tokens/design-tokens.json`. Kèm theo: bộ quy ước trung tâm không giữ
  file ảnh - `MANIFEST.sha256` băm từng byte và repo con tải toàn bộ về.
  Chi tiết: `docs/BRAND_ASSETS.md` mục 5 và 11.
- 24/08/2026 - **Ngưỡng tương phản `text-primary` tách theo loại bề mặt**: ≥ 10:1
  trên nền ổn định, ≥ 7:1 trên nền hover. Chế độ Tối đo được 9.77 trên `bg-hover`;
  chọn làm rõ quy tắc (vốn viết mơ hồ là "trên nền") thay vì đổi một mã màu đang
  chạy production cho khoảng cách 0.23 mà bản thân nó đã vượt AAA 40%.
- 24/08/2026 - **Không tự di trú `tokens/` ở repo con.** 26 file mã nguồn trên 3
  repo đang đọc token cục bộ; đổi là thay đổi phá vỡ cần kiểm thử giao diện riêng
  từng repo. Đã ghi thành việc `QU-STD-1` trong hàng đợi của từng repo theo đúng
  `docs/ONBOARDING.md` mục 2.4 ("chỉ liệt kê, chưa sửa").

## Sự cố bảo mật

> Ghi theo `docs/SECURITY_BASELINE.md` mục 9. Để trống nếu chưa có.

- 24/08/2026 - **Không phải sự cố, nhưng cần theo dõi.** Cổng kiểm phát hiện
  `apps/frontend-main/.env.production` đang được commit trong repo `tsudev` (Public).
  Đã kiểm nội dung **không đọc giá trị**: 20 dòng chú thích và đúng một biến
  `NEXT_PUBLIC_MAIN_URL`. Tiền tố `NEXT_PUBLIC_` được Next.js biên dịch thẳng vào
  bundle trình duyệt nên công khai theo thiết kế - **không có secret nào bị lộ**.
  Đã khai `.standards-allow` với hạn **31/12/2026** và ghi việc sửa dứt điểm
  (`QU-STD-4` ở repo `tsudev`).
  Rủi ro còn lại: người sau có thể thêm một biến thật sự bí mật vào chính file đó
  và nó sẽ được commit mà không ai báo. Cột hạn tồn tại để buộc nhìn lại.
- 24/08/2026 - Đã quét toàn bộ lịch sử git trước khi chuyển repo sang Public:
  10 file từng tồn tại, đều là tài liệu, không có mẫu secret nào.
