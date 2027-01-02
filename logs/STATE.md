# STATE.md - Trạng thái project

> Agent đọc file này ở đầu mỗi phiên và cập nhật ở cuối mỗi phiên.
> Quy trình: `docs/AGENT_PROTOCOL.md`.

<!-- LUU-Y:DAU -->
- Máy giao việc: `dell` (02/01/2027). Hàng đợi: `BG-0050`, rồi `BG-0049` mục 3, uỷ quyền ở mục 0 và BG-0026 mục 0. Phase XK-DP (`XD-0096` ở `tsumind-infra`): mỗi tin nhắn một bước. Phiếu riêng tư BG-0027 ở `tsumind-infra`, không chép ra ngoài.
- Từ `v13.195.0` (ADR-0066) nhiều máy cùng ghi repo này: `tsu-phoi nhan` trước khi sửa, `tsu-phoi giu` trước khi chọn số bản và gộp, `tsu-phoi so-adr` lấy số ADR. Repo chưa bật bảng vẫn một máy ghi (ADR-0055), chạy `kiem-mot-may.py`.
- Environment ký chỉ `nguyentrangtinhsu` duyệt, bằng tay (`v13.141.0`). Agent không duyệt thay.
- Kho Bitwarden: cả bốn máy đã nối; khoá cả bốn máy hết hạn 02/04/2027. Token chỉ lấy từ kho (ADR-0058): `tsu-kv xac-minh` xem bó nào sống; `dell` kiểm 02/01/2027 không có bó cần sửa.
- Website được dùng chung giao diện `tokens/web-default.json` (ADR-0051). Trước khi bỏ trường nào trong `tokens/products/<id>.json`, repo đó phải biết gộp giá trị mặc định.
- Repo UBND thuộc phiên khác: chỉ gửi phiếu. Nhắc hạn token ở mọi phiên, từ 3 ngày trước hạn (`AGENT_PROTOCOL.md` mục 7.5); gần nhất 07/01/2027.
<!-- LUU-Y:CUOI -->

> Bảng trên: tối đa 6 dòng, mỗi dòng 300 ký tự, chỉ giữ điều còn hiệu lực (`scripts/luu-y.py --kiem`). Lịch sử trước 23/12/2026 và việc đã xong ở
> `logs/STATE_LUU_TRU.md`; tìm mọi nơi bằng `python3 scripts/luu-y.py --tim <chữ>`.

> **02/01/2027 - `14.4.0`** (`dell`): máy chủ xếp hạng trò chơi, ADR-0075 (`asus`, #718, #719); một tên TsuMIND, giới thiệu không có thông tin cá nhân (`lm`, #720);
> xử lý token bị chặn khi mạng đổi IP (#721); tách PR đồng bộ lần đầu (#722).
> **Bước tiếp**: chủ dự án làm bước 5a của ADR-0073 và duyệt hoặc sửa ADR-0076 (#723). Dọn build: 0 GB (không build).

> **02/01/2027 - `14.3.0`** (`dell`): bỏ nhãn OPEN/PRIVATE ở mọi website và phần mềm; dấu nhắc terminal hiện đúng ở cửa sổ mới trên Ubuntu, `giao-dien.py --kiem` mở thử cửa sổ mới (#715). Mọi máy chạy lại `--ghi`.

> **02/01/2027 - `14.2.0`** (`dell`): phần mềm và bộ cài Windows dùng kiểu phẳng hoàn toàn, ADR-0074 (#710); khuôn bộ cài ít màn và cổng 5y (#712); phiếu chưa đọc chỉ chặn trong cùng repo (#711);
> dấu nhắc terminal chỉ đổi ký tự (#708). Cổng 5y chỉ LƯU Ý tới 01/03/2027. Bảy repo đã sửa bộ cài; tmylink và nuicam3d có phiếu HD-0342, HD-0346.
>
> **02/01/2027 - `14.1.0`** (`dell`): chữ của bộ cài Windows phải là tiếng Việt (#705); kiểm lỗi web trên trình duyệt thật (`asus`, #703); `tsu-kho khoa-may` (#704); dọn góp ý nhỏ (#706).
> Bảy app Windows của hệ đã có bộ cài chỉ tiếng Việt trong mã, chờ bản phát hành kế của từng app.
> **Bước tiếp** (ADR-0073 mục 3 bước 2): chờ `lm`, `asus` cài lại công cụ kho; chờ khoá công khai của TSUMIND-DEV để lập `inventory/khoa-may.tsv`; đủ thì gửi chủ dự án bước 3. Dọn build: 0 GB (không build).
>
> **02/01/2027 - `14.0.0`** (`dell`): khoá khôi phục ở ngăn riêng Bitwarden, bản mã hoá trên OneDrive (ADR-0073, #700); mọi trò chơi có đăng nhập Google và chế độ khách
> (ADR-0072, #696, #701). Chủ dự án đã dời hai mục IP sang `tsumind-ghi`, đối chiếu đủ.
> **Bước tiếp** (ADR-0073 mục 3, đúng thứ tự): bốn máy cài lại `scripts/kv/cai-kv.sh` và `scripts/kho/cai-kho.sh`; rồi chủ dự án thu hồi access token `may-dieu-phoi`. Chưa dán khoá khôi phục trước khi thu hồi xong. Dọn build: 0 GB (không build).
>
> **02/01/2027 - `13.200.0`** (`dell`): bỏ ba cụm từ quảng bá, cổng 5t trượt từ 15/02/2027 (#697); giao diện terminal chung cho mọi máy (ADR-0068, #697);
> `tsu-kho` thêm `--chi-ky`, `--thay-may` (#697); TsuClass có tài khoản giáo viên (ADR-0071, #694, #697); nhắc hạn khoá ở mọi phiên (#695); tên `Sound dB` (#698).
> **Bước tiếp**: `tsu-kho` cho mở từng mục theo máy, đường kéo khoá `lm` về `dell`; rà lại #696 của `asus`. Chờ chủ dự án: chuyển repo TsuClass, Google OAuth, luật nhánh. Dọn build: 0 GB (không build).
>
> **02/01/2027 - `13.199.0`** (`dell`): chặn app bị can thiệp (ADR-0056 phương án B, #692); quảng cáo có thưởng ở bản quốc tế và sao lưu Google Drive cho trò chơi
> (ADR-0069, ADR-0070, #691); máy giao việc (#685); ngưỡng khung hình 90 Hz (#688); liên kết duyệt PR (#689). **Bước tiếp**: báo `lm` (kênh #60, #65, #70); mô-đun chung dò can thiệp.
> Chờ chủ dự án: terminal giống `asus`, bỏ ba cụm từ quảng bá (kênh #68), máy giao việc, ngoại lệ TsuClass (XD-0122). Dọn build: 0 GB (không build).
>
> **01/01/2027 - `13.197.0`** (`dell`): trò chơi được lùi khoá cập nhật tới hết ván, tối đa 10 phút, chủ dự án đồng ý (`APP_INTEGRITY.md` mục 2.2.3, #680).
> **Bước tiếp**: `lm` sửa game-kit cho đủ bốn điều kiện (kênh #55); rà PR của `asus` (kênh #52). Dọn build: 0 GB (không build).
>
> **01/01/2027 - `13.196.0`** (`dell`): mỗi PR một mẩu ở `changes/`, số bản chỉ sinh ở PR phát hành, nhật ký theo máy ở `logs/state/` (ADR-0067, #678).
>
> **01/01/2027 - `13.195.0`** (`asus`): `tsu-phoi` và ADR-0066, nhiều máy cùng làm một repo. Báo trước ba máy bằng phiếu kênh #52.
> **Bước tiếp**: mỗi máy cài lại công cụ và hook (`cai-may.sh`), chạy `tsu-phoi cai`; xem phiếu #52 có ai báo vướng không. Dọn build: 0 GB (không build).
>
> **01/01/2027 - `13.191.0` đến `13.193.0`** (`dell`): bảng nơi lưu khoá và token, ô nhập tiếng Việt; `tsu-kho van-tay`, `doi-chieu` (khoá trong kho so với khoá công khai đã phát hành); `cau-hinh-phat-hanh.py --kiem` báo repo mất người được tạo thẻ,
> việc phải làm khi repo chuyển chủ (`PROJECTS_LAYOUT.md` mục 7.3 điểm 4). Microsoft đã nhận hồ sơ báo nhầm của tsucontact (xem kết quả 04/01-08/01/2027). Khoá updater 2026B của tsucwico đã tạo và cất kho, thẻ `v27.1.0101` đã đẩy.
> Tmy LINK chuyển về `tsumind-org/tmylink` (phiếu kênh #50): thư mục trên `dell` đã dời; `tsumind` #889, #892 và `scoop-bucket` #98 đã gộp, chờ lượt triển khai website kế tiếp.
> **`13.194.0`** (PR #675, đã gắn thẻ): máy thứ tư nhãn `asus`, ADR-0065 tên và vai của phiên, lệnh `ten-phien`. Phiếu dựng máy của `asus` đã gộp (#673) và đóng. Mỗi máy còn phải cài lại `tsu-kenh`, `tsu-phieu`, `ten-phien` và hook.
> ADR-0066 đã gộp (#677). `dell` làm bước kế: mỗi PR một mẩu thay đổi, nhật ký từng máy (ADR-0067, nhánh `dell/feat/mau-thay-doi`).
> **Chờ 👤**: duyệt Environment `ky-updater` cho hai lượt tsucwico (ký tuyên bố khoá 53122275885, Release 53122285206), CHƯA Publish; kho khoá giữa các máy (phiếu kênh #45, #48).
> **Bước tiếp**: sau khi ký xong, đưa chữ ký tuyên bố vào tsucwico và phiếu `WEB`, website triển khai TRƯỚC Publish, thử nâng cấp trên Windows Sandbox; ADR-0006 bước 4 hạn 31/03/2027. Dọn build: 0 GB (không build).
>
> **01/01/2027 - `13.185.4` đến `13.190.3`** (`dell`): `ap-mau-quyen` gỡ biến ghim mã phiên bản mô hình, `tsu-kenh nghe` 15 giây, cổng chạy mượt cho trò chơi (KN-0110), `trinh-duyet-nop` thêm `wdsi`, `EMAIL.md` v1.4.1 (thư an ninh gửi từ `@tsumind.com`).
> Đã công bố tsuscan `26.12.3102`, tsudisk `26.12.3101`. Còn NHÁP vì cờ antivirus: tsucontact `26.12.3102`, tsuswico `26.12.3101`, sound-db `26.12.3102`. 01/01/2027 đã gửi DeepInstinct, Arctic Wolf, Skyhigh từ `security@tsumind.com`; còn Microsoft cho tsucontact (hạn 02/01/2027, chờ chủ dự án). Đo lại 04/01-08/01.
> **Chờ 👤**: xác nhận khoá khôi phục `--chu` của `tsu-kho` (`dell` và `TSUMIND-DEV` khai hai khoá khác nhau, chưa đổi bên nào); hồ sơ Edge cũ của phiên `dell-google`.
> **Bước tiếp**: kênh #40 (`lm`), báo các repo chuyển nâng bản kê sang OIDC (`13.190.0`), đo lại antivirus 04/01-08/01/2027 (hồ sơ nộp 30/12 từ 02/01), thêm luật nhận `no-reply@tsumind.com` (auth của website chính đang gửi từ địa chỉ này). Dọn build: 0 GB (không build).
> Đã gộp bản vá phụ thuộc ở tsutramon, app-la-ban, tsucwico, app-lich (#88; #89 đang chờ CI), qulythuchi và 3 PR phiếu `tsumind-infra`. Hoãn TypeScript 7 ở app-la-ban (`typescript-eslint` chưa hỗ trợ). `ws` còn `8.23.1` ở `tsumind-game-kit`.
>
> **31/12/2026 - `13.185.3`** (`dell`): `lich-do.py` ưu tiên `~/.local/bin/gh` (timer gọi nhầm bản cũ của Ubuntu), giữ kết quả lần trước khi không quét được; đóng LO-0034, PH2 (BG-0024 còn mục 3 chờ 👤), ghi hiện trạng HD-0025, DP-0001, DP-0004, HD-0249. 👤 cài lại hook `lich-do.py`.
>
> **31/12/2026 - `13.185.2`** (`dell`): cổng 5e nhận đường OIDC (KN-0107), đo lại VirusTotal đỏ khi còn cờ (LO-0118, `.github` #26), máy CI thôi bóp bộ nhớ (kênh #31). 👤 `sudo bash scripts/runner-ci/cai-dat.sh` từ `main`,
> lúc `tsu-ci` không chạy job. **Bước tiếp**: năm repo `TsuGameLabs` đồng bộ trước 01/01/2027; rà phiếu cũ theo `BG-0050`. Dọn build: 0 GB (không build).
>
> **31/12/2026 - bàn giao** (`dell`): việc còn lại ở `logs/handover/20261231_BG-0050_phien-dieu-phoi-31-12.md`. Dọn build: 0 GB (không build).
>
> **31/12/2026 - `13.185.1`** (`dell`): `nang-ban-ke.py` tự thử lại khi backend chưa thức (LO-0114 từ tsufiles). HD-0330: `tsutmylink` dừng phát hành tới 30/01/2027. Dọn build: 0 GB.
>
> **31/12/2026 - rà PLAN** (`dell`): đóng 15 mục đã có bằng chứng (TM6, TM8, TM-L, DUY1, KN9, HD18, AD22, BQ23, CT0, HD-0252). Đo độ trễ phát hành 15 repo: 8 repo quá trần, đã gửi phiếu con `HD-0330`
> (hạn 07/01/2027; phiếu con còn ở máy, phiên repo commit). `tsudisk` khai `version_files` (PR #174).
> **Bước tiếp**: theo dõi `HD-0330`, `HD-0007` (TM10), `DP-0002` (`lotus-share`). Dọn build: 0 GB (không build).
>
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
