# STATE.md - Trạng thái project

> Agent đọc file này ở đầu mỗi phiên và cập nhật ở cuối mỗi phiên.
> Quy trình: `docs/AGENT_PROTOCOL.md`.

> **BÀN GIAO 23/12/2026** (chủ dự án uỷ quyền làm liền mạch, đọc mục 0 của phiếu trước): phiên kế tiếp làm theo `logs/handover/20261223_BG-0026_phien-ke-tiep-24-12.md` (kèm phiếu riêng tư BG-0027 ở `tsumind-infra`).
>
> **24/12/2026 - `13.143.0` GIAO DIỆN WEBSITE CHUNG** (ADR-0051, chủ dự án duyệt trực tiếp): bỏ luật cấm trùng bố cục; giao diện chung ở `tokens/web-default.json`,
> muốn khác thì khai riêng. Website đang chạy giữ nguyên. **Bước tiếp**: Phase UB2. Dọn build: 0.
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
> **22/12/2026 - `13.117.1` HOOK TRÊN PYTHON 3.12**: `quyen-guard.py` thôi chặn nhầm lệnh có ký tự glob trên Ubuntu 24.04 (thiếu `glob.translate`); luật
> chặn không đổi. 👤 cài lại hook ở máy TSUMIND-DEV (và máy khác chạy Python < 3.13) sau khi gộp.
>
> **22/12/2026 - `13.117.0` SỔ TAY v1.1.0**: thêm phần thực hành phía LM (LM-097): PXE, chẩn đoán ổ, cài Windows, điều khiển tạm, WSL, tranh số phiếu,
> kho gương. Việc chờ thiết kế: cơ chế đánh thức agent máy chính khi có phiếu LM (mục 15.2).
>
> **22/12/2026 - `13.116.0` SỔ TAY DỰNG LẠI MÁY**: `docs/MACHINE_REBUILD.md` v1.0.0 (ADR-0042 2.8 xong, KN-0069). Hàng đợi ADR-0042 còn: mẫu sổ kiểm kê,
> script SMART dùng chung, cổng hạn chế việc nặng.
>
> **22/12/2026 - `13.115.0` ADR-0042 CHẤP THUẬN**: an toàn dữ liệu toàn máy sau sự cố SSD (LM-078); áp vào SECURITY_BASELINE 12.13, AGENT_PROTOCOL 7.4
> điểm 5-8, DISK_AND_WSL_SAFETY mục 7. Hàng đợi: mẫu sổ kiểm kê (2.6), script SMART dùng chung (2.1), mẫu sổ tay dựng lại máy (2.8), cổng hạn chế việc nặng (2.7).
>
> **22/12/2026 - `13.114.2` NANG CHẶN SWAP**: `nang` thêm `MemorySwapMax=0` (LM-079, test-nang 9/9 trên máy có swap). Các máy cài lại bộ
> `scripts/terminal` bằng `cai-may.sh --de`. LM-078 (ADR an toàn dữ liệu toàn máy) xử lý ở PR riêng.
>
> **19/12/2026 - `13.114.1` APP-LA-BAN VÀO ORG**: chủ dự án chạy lệnh chuyển; `tsumind-org/app-la-ban` giữ secret scanning + push protection, CodeQL default
> setup, 17 Release; URL cũ 301. **Ruleset `bao-ve-main` mất `bypass_actors`** (vai trò admin, chế độ `pull_request`) - hook chặn agent ghi ruleset ⇒ 👤 [OWNER]
> khôi phục. 3 tệp bộ quy ước trỏ repo mới; remote máy chính đã đổi. Việc còn lại của repo: phiếu `XD-0086`.

> **19/12/2026 (sau 01:00) - BG-0024 việc 2, 3, 5, 6**: phiếu `HD-0241` (ADR-0041 + `distributionSha256Sum`, 21 phiếu con, thí điểm `tsuscan`/`tsulink`),
> nhánh cứu bộ quy ước đã xoá, `XD-0084` (tsumind), `XD-0085` (tsumind-nuicam3d), Phase `UB1`-`UB4` (KN-0067). `app-la-ban` chờ 👤 chạy lệnh chuyển vào
> `tsumind-org` (agent bị chặn cứng), phiếu `XD-0086` ở repo đó. **Bước tiếp**: sau chuyển - bật lại/đối chiếu bảo mật app-la-ban + sửa 3 tệp bộ quy ước
> trỏ chủ cũ; rồi việc 4 (HD-0238 2.B). Dọn build: ~0 GB (không có gì đủ tiêu chí).

> **19/12/2026 - `13.114.0` 4 PHIẾU TSULICH** (BG-0024 việc 1): lớp `tsulich` (chủ dự án chọn lại đỏ thắm H 6 vì M1 trùng nút Xoá), phông thân bài toàn hệ
> Be Vietnam Pro (chủ dự án chốt), dòng gitignore `!**/gradle/...`, cổng 5q ghim action + wrapper Gradle (LƯU Ý tới 16/01/2027), tsuguard thiếu chỉ LƯU Ý
> khi chưa có Release. Phiếu đi: `HD-0240` (app-lich), `LO-0063` (website chính). PR #485, thẻ `v13.114.0`. Mục 2b máy chính XONG (6 worktree gỡ, 4 nhánh `cuu/20261219-*`), LM nhận `PC-052`.
> Dọn build: ~0,7 GB. **Bước tiếp**: BG-0024 việc 2-6 (kế: phiếu HD ADR-0041 kèm `distributionSha256Sum` cho 8 repo Android).

> **18/12/2026 - `13.112.0` SAO LƯU LM: MỘT CHIỀU, PHÂN TẦNG, NHẮC KHI VẮNG** (HD-0238, ADR-0040): `trang-thai-sao-luu.sh` + test, giao thức 7.4. Nguyên nhân khung bảo trì
> trượt 18/12 là khoá restic mồ côi từ 07/12 (đã `unlock`; kiểm lại `check --read-data` chạy riêng). **Sau khung** (agent làm, ngoài repo, `~/tsumind-lien-may`): tự `unlock` trước mỗi lượt,
> tầng nóng 2 giờ + thẻ `nong`, `check` đọc toàn bộ hằng tháng, ghi `nong-cuoi`; phiếu PC cho LM đặt `--max-size` và giữ `keep-hourly 48`. **Việc 👤**: một dòng hook đầu phiên chạy
> `scripts/trang-thai-sao-luu.sh --ngan`.

> **18/12/2026 - `13.111.0` DỌN BUILD LÀ ĐIỀU KIỆN ĐÓNG PHASE** (HD-0237, XD-0080 từ tsudisk): `don-ban-build.sh` + test, `AGENT_PROTOCOL` 4.2 điểm 2b,
> `DISK_AND_WSL_SAFETY` 6.6-6.7, sổ `logs/SO_NEN_VHDX.md`, ADR-0039 đề xuất. Quét `~/projects`: đã đẩy 9 nhánh chưa có trên remote (không ép); còn 2 nhánh
> phân kỳ (`app-la-ban` phase/a8b, `tsudev-nuicam3d` sec4-sua-cron) và 1 bị hook điều phối chặn (`ubnd` feat/thuy-van-theo-tai-khoan). **Việc 👤 còn lại**: nối hook
> đo `df` đầu phiên (agent không sửa thư mục hook của máy), thêm một câu vào quy tắc chung của máy (phiếu HD-0237), khung bảo trì nén VHDX.

> **18/12/2026 - `13.110.0` DỪNG CLAUDE CLOUD + dọn máy** (chủ dự án): App đã gỡ (API xác nhận), CL5-CL6 đóng, ADR-0034 mục 3.8. Dòng sổ "Gắn
> cloud" ở `tsuguard`/`app-lich` đã lỗi thời, phiên kế của hai repo sửa. Thư mục tạm của phiên chuyển sang `~/.cache`. Linux 243 ⇒ 131 GB: xoá bản
> build của tsucwico, lotus-share, tsuscan, tsuscan-thu-apk, tsuguard, tsulink, sound-db, qulythuchi (lần build kế dựng lại từ đầu), `node_modules` 9
> repo ngủ > 14 ngày, 2 worktree đã gộp; tệp ký hiệu/APK phát hành + bản vá clone thử cất ở `~/sao-luu/don-dep-20261218/`. **Xong 22:53 18/12**: thu nhỏ
> VHDX 260,8 ⇒ 130,9 GB, ổ C trống 36,8 ⇒ 168,3 GB (sổ `logs/SO_NEN_VHDX.md`); 2 `swap.vhdx` mồ côi đã tự mất trước khi xoá. Sao lưu LM ĐẠT lại 21:47
> (khoá restic mồ côi từ 07/12 đã gỡ). Bộ canh phiếu LM `canh-phieu-lm` + timer 5 phút (LM-066). **ADR-0041 `13.113.0`**: mức chuẩn công cụ (`docs/toolchains.json`, cổng 5p,
> hạn repo 17/01/2027). TsuLich chạy đủ trên máy chính (`~/projects/app-lich`). LM kiểm kê dự án cũ, chờ chủ dự án chạy script xoá. Việc tiếp: `BG-0024`. **Còn**: sửa script `~/tsumind-lien-may` theo HD-0238 mục 2.B
> + tăng độ bền đường hầm SSH (đứt 20:37 18/12); diễn tập khôi phục WSL quý 4 đến hạn.

> **18/12/2026 - `13.109.2`**: U1 tự đọc immutable releases (cờ repo + từng Release). PR app-lich #33 đỏ vì repo ghim `ref=main` (mỗi lần phát
> hành bộ quy ước là lệch) ⇒ đồng bộ, ghim nhãn `v13.109.1` trong chính PR; job Flutter đỏ do tải NDK hỏng. Vẫn chờ 👤 ba việc CL5 (PLAN).

> **18/12/2026 - `13.109.1`**: PR #475 rà độc lập opus 2 vòng (vòng 1 CHƯA ĐẠT - đã sửa, ADR-0034 3.2 siết thêm: `contents: write` thay được
> tệp Release ⇒ repo có updater chưa gắn trừ khi bật immutable releases); vòng 2 ĐẠT. Bản vá lớp ký tự mẫu ref. Còn mở: mục U1 tự đọc trạng thái
> immutable releases bằng API (hiện kiểm tay). PR nháp chờ 👤: app-lich #33, tsuguard #79 (thêm cấu hình Claude của repo).

> **18/12/2026 - CL5 mục 2 XONG** (`13.109.0`, chủ dự án ủy quyền tự chọn phương án CL5 và áp cho repo ứng viên): `kiem-dieu-kien-cloud.py`
> + `templates/cloud/`. `tsuguard`, `app-lich` đạt mọi mục trừ F2 + A1; `app-lich` Environment `production` siết về đúng `main` (API). PR
> `cloud/cl5-gan-cloud` ở hai repo chờ 👤 chép `.claude/settings.json` (máy chặn agent ghi đường dẫn này). Quan sát: App Render của org có
> `workflows:write`, `actions:write`, `environments:write` (cài cho repo chọn lọc) - rộng hơn cần cho deploy. **Bước tiếp**: 👤 chép cấu hình +
> cài Claude GitHub App + môi trường `tsumind-cloud` ⇒ agent chạy lại kiểm, gộp PR, phiên thử CL5 mục 3.

> **17/12/2026 (khuya) - CL5 mục 1 XONG** (`13.108.0`): ADR-0034 mục 3.6 (cloud scheduled tasks) + 3.7 (Auto-fix PR), `AGENT_PROTOCOL.md` 7.3
> điểm 8-9; HD-0172 mục 6 hết việc trừ runner tự host (CL4 kết luận chưa lập). **Bước tiếp**: CL5 mục 2 `templates/cloud/` (setup script,
> cấu hình Claude đã commit của repo, luật, mẫu prompt task); 👤 cài Claude GitHub App cho 2-3 repo đủ ADR-0034 mục 3.2 (ứng viên `tsuguard`, `app-lich`).

> **17/12/2026 (đêm) - Phase CL4 XONG** (chỉ đọc): báo cáo ở `tsumind-infra` `inventory/cl4-kiem-ke-20261217.md` (Private, vì repo này Public). Không lập
> runner tự host. 11 phiếu `LO-0051`..`LO-0061` đã đặt ở repo nhận. **Bước tiếp**: CL5 mục 1 (bổ sung ADR-0034: cloud scheduled tasks +
> Auto-fix PR); ứng viên gắn cloud: `tsuguard`, `app-lich`.
> **Sau CL4 (chủ dự án ủy quyền 17/12)**: `LO-0051` (lotus-share #204, #205) + `LO-0052` (tsucwico #186, #187) HOÀN THÀNH - khoá ký chỉ còn ở Environment
> `ky-android`/`ky-updater` (main + `v*`, admin không vượt), không xoay khoá, build thử ký đạt rồi mới xoá bản cấp repo; thẻ cũ chạy lại sẽ thiếu
> khoá. `LO-0054` tsufiles xong (phiên tsufiles). `LO-0062` (tsutmylink): `13.107.1` `duyet-pr.py` in lý do GitHub; #121 bên đó đã tự gộp.
> **Còn dở**: PR `tsumind-infra` #27 chưa gộp - Actions repo Private của `tsumind-org` hết 2.000 phút miễn phí tháng 12 (tsuguard còn Private đầu
> tháng), ngân sách 0 USD chặn; tự thông đầu tháng 1 ⇒ chạy lại CI #27, gộp, chạy `lech-dns.yml`. Bản DNS bù 17/12: `~/sao-luu/dns/` (`age`).
> Góp ý chưa làm (tsucwico): ghim `@tauri-apps/cli` ở bước ký `SHA256SUMS.txt`, sửa `docs/SIGNING.md` mục Authenticode.

> **17/12/2026 (đêm) - Phase DV1 XONG** (`13.107.0`, HD-0017): hook `dau-vet-ai-guard.py` + cổng `check-dau-vet-ai.sh` (mục 5o; tệp công khai LƯU Ý
> tới hết 15/01/2027) + `AGENT_PROTOCOL.md` 6.1 cưỡng chế 3 lớp. 31 phiếu con `HD-0017.<repo>` đã đặt. 👤 áp hook vào máy (dòng `!` từ
> `ap-mau-quyen.py --kiem`). **Bước tiếp**: CL4 (kiểm kê chỉ đọc), CL5 mục 1.

> **17/12/2026 (đêm) - XK3 ĐÓNG**: tsudisk `v26.12.1701` đã phát hành (đã đối chiếu `gh`), chỉ ghim khoá bản kê `2026b` ⇒ D1/D2/D3 xong, phiếu `XK3` chuyển `ĐÓNG`, hết nhắc đầu phiên. Còn 👤: thử thật Windows của tsudisk; keystore `sound-db` không hạn ([12.6]) nên tạo lại. **Bước tiếp**: Phase làm được không cần chủ dự án: DV1, CL4, CL5 mục 1.

> **17/12/2026 (tối) - bàn giao sang tsudisk** (`v13.106.0`): chủ dự án chốt TsuTmyLINK chỉ một tài khoản quản trị ⇒ ADR-0037 mục 2.3.1 thêm đoạn "Một
> quản trị viên duy nhất". Đính chính `XK3`: không chờ tsucwico, chỉ còn tsudisk gỡ khoá bản kê cũ + phát hành (`BG-0019`, HD-0201 ở tsudisk). Cảnh báo
> `LO-0050` ở tsucwico: không công bố nháp `v26.11.1901` (kém `main` 74 commit, chưa có phần kiểm bản kê). **Bước tiếp**: mở phiên ở `~/projects/tsudisk`
> gõ "tiếp BG-0019"; tsudisk báo phiên bản đã phát hành ⇒ đóng `XK3`. tsutmylink tự làm tiếp `BG-0018` (PR #114).


> **17/12/2026 (trưa) - DP-0006 bước soạn XONG trước hạn 18/12**: đối chiếu thực tế còn 4 repo (không phải 8). Làm thay qua worktree: tsuswico #126,
> tsucwico #185, tsutramon #158, tsucontact #64 (mã winget `tsumind.*`, `winget validate` đạt). KHÔNG đụng `microsoft/winget-pkgs`.
> `/tmp`: dọn 80% ⇒ 30% (trống 3,1 GB), giữ thư mục của phiên đang sống.
> **17/12/2026 (chiều) - XD-0077 (tsutmylink) ĐÓNG** (`v13.105.0`): chủ dự án duyệt "B + 3 điều kiện" ⇒ ADR-0037 mục 2.3.1 phương án
> thay thế L3-A/L6-A (Access là lớp xác thực duy nhất, cấm One-time PIN, MFA độc lập của Access nếu có, ứng dụng Access thứ hai ≤ 15 phút cho
> đường nhạy kiểm `aud` + `iat`). Nhãn `v13.104.0` (bù, sót sau #464) + `v13.105.0` đã đẩy (AKB LES-20261217-1445-a736: repo KHÔNG tự gắn
> nhãn - gộp PR nâng VERSION thì gắn ngay). **Bước tiếp**: tsutmylink (phiên `qt2b-access-only-auth`) đã đồng bộ được, đang làm QT2b ở nhánh `qt2b/access-only`.

> **17/12/2026 (chiều) - HD-0236 XONG** (`v13.104.0`): ADR-0038 mục 2.2 - nội dung chuyển khoản có mã đối soát 6 ký tự, tải QR
> dạng JPG, ô "Tùy tâm" tự cập nhật + thanh kéo (theo tsumind#713).
> **17/12/2026 (chiều) - BG-0016 XONG**: rà độc lập opus lần 2 ĐẠT cả 5 PR; đã gộp tsucontact #65 (filelock 4.6.1), #64; tsuswico #126; tsutramon
> #158; tsucwico #185. Đóng Dependabot tsucontact #62 (mất `colorama` win32). Đã dọn worktree `~/.cache/dp0006-wt/`. Tiếp: HD-0236 (ADR-0038 mục 2.2).
> **Bước tiếp**: (1) 👤 G8 cho tsutramon (nộp `tsumind.TsuTramon`, đóng #477193). (2) tsucontact chờ `contact.tsumind.com` (HD-0217, TM7b-B9); tsuswico,
> tsucwico nộp ở bản phát hành kế. (3) 👤 phiếu `XK3` còn mở. (4) Phase kế làm được không cần chủ dự án: DV1, CL4, CL5 mục 1.

> **17/12/2026 (chiều) - DP-0005 bước ký**: tsucwico ĐÃ KÝ (#183 workflow, #184 `.sig`) ⇒ WEB-0045 đã công bố, đã đo production. tsutramon sync
> 13.88.0 (#156, kèm chừa lề logo) + ký ở lần phát hành kế (#157, chủ dự án chọn, không nới Environment `release`) ⇒ sau phát hành: PR `.sig` +
> phiếu WEB. `13.103.2` (#460): mẫu `ky-tuyen-bo-tauri.yml` tự kiểm phải thoát 0. Còn mở DP-0005: tsutramon (chờ phát hành).
> **Bước tiếp**: (1) `DP-0006` HẠN SOẠN 18/12 - bảng còn 8 dòng MỞ, đối chiếu phiếu con trên `origin/main` từng repo TRƯỚC (bảng DP-0005 từng cũ),
> rồi soạn phần còn thiếu; KHÔNG sửa/đóng/nộp PR ở `microsoft/winget-pkgs` khi 👤 chưa duyệt G8. (2) 👤 phiếu `XK3` còn mở. (3) Sau đó DV1, CL4,
> CL5 mục 1.

> **17/12/2026 - DP-0005 bước soạn XONG trước hạn 18/12** (đối chiếu Q4): thực tế 9 repo còn mở (không phải 11). Phiên điều phối làm thay qua worktree
> (không phiên repo nào chạy): tsucwico #182, tsutramon #155 soạn tuyên bố + chốt SHA-256; lotus-share #202, tsuswico #125, tsudisk #137, sound-db #112,
> qulythuchi #147 "không áp dụng"; tsucontact, app-la-ban điền tại chỗ (phiếu chưa theo dõi bởi git). 👤 còn: ký tsucwico + tsutramon (tsutramon sync
> >= 13.88.0 trước) ⇒ 2 phiếu `WEB`. `/tmp` (tmpfs) đầy 100% do thư mục phiên khác - worktree đặt ở `~/.cache/dp0005-wt`.

> **17/12/2026 - DP-0005.tsudev XONG** (nơi công bố tuyên bố liên tục khoá): 3 tuyên bố (tsumind, linux-packages, tsufiles) đã lên, đã đối chiếu
> 200 + `application/json` ở cả hai tên miền. Còn 11 sản phẩm chưa gửi phiếu `WEB` liên tục khoá; hạn soạn DP-0005 là 18/12/2026.

> **17/12/2026 - `13.103.1` trả nợ rà #454 (T-1) + #455 (P-1)**: `gh-ra-quet.sh` nguồn hỏng ⇒ "chưa kết luận" (không còn 0 giả), .NET truyền rõ
> solution; `noleak-guard.py` bắt `$(<tệp 2>/dev/null)`, thay thế lệnh trong heredoc không nháy, lệnh sau từ khoá shell, `~/.config/tsumind/`.
> Test 84/84 + 150/150; rà opus độc lập ĐẠT, đã sửa 2 mục "nên sửa" (ReDoS, `--thu-muc` tương đối). Chạy thật: bộ quy ước 0 vi phạm; tsufiles có 1 phát hiện tsuguard MỚI ở tệp test ⇒ phiếu LO gửi tsufiles.
> **Bước tiếp**: 👤 áp lại bộ hook máy (dòng `[12.9]`); Phase kế làm được không cần chủ dự án: DV1, CL4, CL5 mục 1.

> **17/12/2026 - `13.103.0` LO-0047 + KN-0065 (tsutmylink) ĐÓNG**: hook không chặn nhầm văn xuôi của `duyet-pr.py`; chuẩn kiểm thử Workers.
> Nợ T-1 (#454) và P-1 (#455): ĐÃ TRẢ ở `13.103.1`.
> 👤 tmpfs `/tmp` gần đầy (4,4 GB) vì tệp tạm của nhiều phiên.

> **17/12/2026 - `13.102.1` rà quét định kỳ**: 0 vi phạm ngưỡng. Lượt đầu hỏng vì tmpfs `/tmp` đầy ⇒ vá `gh-ra-quet.sh` dừng khi không ghi được tệp
> tạm. 19 cảnh báo CodeQL Python mới (từ khi #449 bật quét Python): 2 sửa mã (quyền 700), 17 báo nhầm (15 ở tệp test dùng dữ liệu giả, 2 ở
> `noleak-guard.py` chỉ in tên loại/đường dẫn, không in giá trị) ĐÃ đóng kèm lý do. codeql-action 4.39.7 thay PR #419 (đã đóng).
> **Bước tiếp**: 👤 áp lại bộ hook máy khi dòng `[12.9]` nhắc; Phase kế làm được không cần chủ dự án: DV1, CL4, CL5 mục 1.

> **16/12/2026 khuya - BG-0011 ĐÓNG**: đo lại - HD-0227 chưa repo nào bắt đầu (đã nhắn phiên tsufiles; website chính và tsutmylink đang đóng);
> HD-0217 còn 6 repo; HD-0220 còn 9 repo (chi tiết: BG-0011 mục 5). **Bước tiếp**: 👤 mở phiên `~/projects/tsudev` (HD-0227.tsudev, CAO) và
> `~/projects/tsutmylink` (HD-0226); theo dõi phiếu con HD-0227/HD-0220/HD-0217/HD-0222/HD-0223.

> **16/12/2026 tối - BÀN GIAO** (chủ dự án đóng phiên, ngữ cảnh dài): phiên sau đọc `logs/handover/20261216_BG-0011_ban-giao-hd-0227-xd-0075.md` -
> nhắn phiên website chính (HD-0227.tsudev) và tsutmylink (HD-0226), theo dõi 12 phiếu con HD-0227. `v13.101.0` + `v13.102.0` đã phát hành.

> **16/12/2026 - `13.102.0` HD-0227 + HD-0225**: chủ dự án yêu cầu ⇒ ADR-0038 ("Đồng hành" thay "Ủng hộ", trang `/ung-ho` thành "Mời tác giả
> ly cà phê", ngoại lệ GitHub Sponsors chỉ ở website chính). Phiếu con `HD-0227.<repo>` ở 13 repo (website chính ưu tiên CAO, phải hỏi chủ dự án
> bằng tệp HTML mẫu trước khi làm giao diện). **Bước tiếp**: theo dõi phiếu con.

> **16/12/2026 - `13.101.0` XD-0075 (tsutmylink) ĐÓNG**: chủ dự án duyệt ngoại lệ có Cloudflare Access ⇒ ADR-0037 (danh bạ công khai có chữ ký,
> trang quản trị riêng `quantri-tmylink`, người dùng app không đăng nhập), gỡ `tsutmylink` khỏi ADR-0035, cổng egress thêm `signed_feed` (183 ca).
> **Bước tiếp**: phiên tsutmylink đồng bộ và làm tiếp QT0; QT6 (đăng nhập người dùng app) chưa được duyệt. Hàng đợi: theo dõi phiếu con
> HD-0222/HD-0223, HD-0220 (TM14), HD-0217 (TM13, hạn 01/02/2027).

> **16/12/2026 - `13.100.0` KN-0064 (tsufiles) ĐÓNG**: `SECURITY_BASELINE.md` v3.30.0 mục 5 - repo fork `MUST` có workflow theo dõi advisory + bản
> phát hành của dự án gốc; mẫu `templates/advisory-goc/`, test trong CI. Phiếu con HD-0222 `lotus-share` (LocalSend 10 advisory, CAO), HD-0223
> `tsutramon`. **Bước tiếp**: theo dõi hai phiếu con; LO-0045 ĐÓNG ở `13.100.1` (regex nhận `--!>`, CodeQL quét thêm Python).

> **16/12/2026 chiều - tiếp BG-0010**: đo lại HD-0220 (ĐẠT: tsumind, tsufiles, lotus-share ở nhánh; còn 11 repo) và HD-0217 (còn 6 repo:
> tsucwico 45, tsucontact 38, tsuswico 13, sound-db 5, tsutramon 1, qulythuchi 1). LO-0044 vẫn chờ 👤 thư thử (đợt `error` 07:09Z là dấu vết
> lượt dò MX). XD-0074 chưa ai nhận - 👤 mở phiên `tsudev-ui-flutter`. Scoop: chủ dự án ủy quyền ⇒ GIỮ URL GitHub (PLAN TM14, ADR-0036).

> **16/12/2026 - BÀN GIAO** (chủ dự án đóng phiên): phiên sau đọc `logs/handover/20261216_BG-0010_tiep-phieu-16-12.md` - hỏi lại chủ dự án
> lệnh Scoop (GitHub hay chuyển hướng), chờ 👤 thư thử LO-0044, chờ 👤 mở phiên XD-0074, theo dõi phiếu con HD-0220/HD-0217.

> **16/12/2026 - `13.99.2` LO-0044 (tsufiles)**: `EMAIL.md` v1.2.0 công bố `@tsumind.com`; `security@tsumind.com` nhận được thư thật (nhật ký 06/12).
> 👤 [OWNER]: (1) gửi thư thử từ hộp thư KHÁC tới `contact@`, `privacy@tsumind.com`; (2) xoá bộ lọc Gmail cũ, nhập lại `templates/email/gmail-filters.xml`.
> HD-0220.tsufiles + HD-0211.tsufiles: phiên tsufiles báo xong phần repo. XD-0074 (tsumind-ui-flutter): thứ tự MAJOR #40 rồi HD-0138, chờ mở phiên.
> XD-0072 ĐÓNG (`13.99.3`): ngoại lệ đích danh `tsutmylink` không có nút Ủng hộ, `PRODUCT_POLICY.md` mục 3.

> **16/12/2026 - TM14 đo Scoop qua `tsumind.com`**: git theo chuyển hướng 301/302 (giữ hậu tố + query) nhưng `origin` giữ địa chỉ
> `tsumind.com` ⇒ mọi `scoop update` đi qua website (thêm gốc tin cậy). Chưa đổi lệnh. 👤 [OWNER] chọn giữ URL GitHub hay thêm chuyển hướng.

> **16/12/2026 - `13.99.0` HD-0220 + KN-0063 ĐÃ PHÁT HÀNH** (#440, rà opus độc lập 3 vòng ĐẠT, thẻ + Release `v13.99.0`): ADR-0036 không dẫn tới GitHub của hệ trên bề mặt người dùng
> thấy (giữ URL lớp máy + lệnh cài sao chép được, theo chủ dự án 16/12), `PRODUCT_POLICY.md` 3.10, cổng `check-lien-ket-github.py` (5n, TRƯỢT từ
> 01/03/2027); `APP_INTEGRITY.md` 2.7 Android chỉ `commit` khi RESUMED. Phiếu con đã đặt. **Bước tiếp**: Phase TM14 - theo dõi phiếu con.

> **15/12/2026 - `13.98.1` HD-0217** (vá cổng): `check-ma-goi.py` quét thêm `packaging/package.json` + `tauri*.conf.json` (v13.98.0 báo ĐẠT nhầm ở luyen-go-phim), miễn trừ theo chuỗi `<glob> :: <chuỗi>` và có hạn, bắt mã gói trong hằng (LO-0043); thêm phiếu con luyen-go-phim. **Bước tiếp**: theo dõi phiếu con HD-0217 (PLAN TM13).

> **15/12/2026 - `13.97.0` HD-0212 ĐÃ PHÁT HÀNH** (#433, rà opus ĐẠT 2 vòng): `nang-ban-ke.py` nâng `latest_pre` cho bản thử `-beta.N`; phiếu con HD-0212.tsuscan chạy lượt `--pre` đầu tiên, website chính đóng HD-0212 khi tsuscan báo.

> **15/12/2026 - `13.98.0` HD-0217 ĐÃ PHÁT HÀNH** (#434, rà opus độc lập 4 vòng ĐẠT; BG-0009 ĐÓNG): `NAMING_CONVENTION.md` 21.4 + cổng `check-ma-goi.py` (5m, TRƯỢT từ 01/02/2027) + Phase TM13 + phiếu con 17 repo (trỏ v13.98.0); giữ XD-0062 (`/.well-known/tsudev/`). **Bước tiếp**: theo dõi phiếu con HD-0217 (PLAN TM13) tới khi `check-ma-goi.py` đạt ở mọi repo trước 01/02/2027.

> **15/12/2026 - XD-0069 ĐÓNG**: ứng dụng Access đổi tên "TsuMIND console" qua API (chỉ `name`; AUD/destinations/policy giữ nguyên, hai tên miền vẫn 302 về Access). Token tạm "Access: Apps and Policies Edit" chủ dự án ĐÃ THU HỒI 15/12/2026. LO-0042 ở tsumind sửa `cloudflare-access-console.sh`.

> **15/12/2026 - `13.96.1` LO-0041** (lotus-share): bảng `APP_INTEGRITY.md` 2.7.2 dòng Android sửa theo đo thật (BAL phía bên tạo API 34+, Android 15+ thông báo chạm để mở). Phiếu con tsutmylink, sound-db; tsuscan có bản sao. **Bước tiếp**: HD-0212 (`--pre`), HD-0217, XD-0069 (BG-0009).

> **15/12/2026 - BÀN GIAO** (chủ dự án yêu cầu, ngữ cảnh dài): phiên sau đọc `logs/handover/20261215_BG-0009_tiep-hd0217-xd0069.md` - làm **LO-0041** (bảng 2.7.2 dòng Android sai trên Android 15+, CAO), **HD-0212** (`--pre`, máy chủ đã lên production), **HD-0217** (chuẩn hoá mã gói `tsudev` → `tsumind`, CAO; giữ quyết định XD-0062 về `/.well-known/tsudev/`) rồi **XD-0069** (đổi tên ứng dụng Access). 👤 [OWNER] XD-0069 cần token Cloudflare **Access: Apps and Policies Edit** (kho chỉ có bó chỉ đọc), hoặc chủ dự án tự đổi tay ở Zero Trust → Access → Applications.

> **15/12/2026 - `13.96.0`**: chủ dự án xác nhận ngoại lệ TsuTmyLINK ↔ UBND ⇒ ADR-0035 + cổng `org_identity` (XD-0068 ĐÓNG); KN-0062, HD-0215 ĐÓNG. XD-0067: Environment `versions` lotus-share đã tạo, tsumind đã cấp bí mật, `--kiem` ĐẠT. **Bước tiếp**: HD-0217 (chuẩn hoá mã gói `tsudev` → `tsumind`, CAO), XD-0069 (tên ứng dụng Access), HD-0212 (chờ tsumind lên production rồi thêm `--pre` vào `nang-ban-ke.py`).

> **15/12/2026 - `13.95.2`** (chủ dự án duyệt): mẫu "thư mục chỉ quản trị ghi" của tsufiles vào `INSTALL_LOCATIONS.md` v1.4.2 mục 1B điểm 5 (nâng quyền trước rồi chép, DACL một bước + OWNER RIGHTS, chủ Administrators, kiểm thư mục trống). KN-0061 + phiếu con ở 13 repo Windows (tsudisk, tsuswico ưu tiên cao cùng LO-0038/0039).

> **15/12/2026 - `13.95.1`**: LO-0040 tsufiles đã sửa (PR tsufiles #324, chờ thử thật Windows); bài học `%ProgramData%\<Hãng>` không an toàn vì người dùng tạo trước được ⇒ `INSTALL_LOCATIONS.md` v1.4.1 (1A.5 bỏ ví dụ sai, 1B điểm 5).

> **15/12/2026 - `13.95.0` đợt 3+4 + HD-0214**: XD-0066 + BS1 (runas theo yêu cầu, Tauri cài theo máy chặn TOCTOU, mục 1B), HD-0214 (tự mở lại app sau cập nhật, luật H hạn 01/02/2027), KN-0058/0059/0060 ĐÓNG. Phiếu đã phát: LO-0038 tsudisk, LO-0039 tsuswico, LO-0040 tsufiles (leo thang quyền runas - ưu tiên cao); HD-0214.<repo> ×8; KN-0059.<repo> ×3. Chờ: HD-0212 (tsumind, `latest_pre`). Ruleset tsucwico XONG 07:05 15/12 (chủ dự án chạy): `main` thêm 5 check bắt buộc (strict), `release-tags` 29532414 + `release-tags-admin-only` 29532424; `dat-versions-env.sh --kiem tsumind-org/tsucwico` ĐẠT.

> **15/12/2026 - `13.94.0` đợt 2/4**: HD-0211 (cổng cập nhật phải hoạt động THẬT - `--kiem-da-noi`, `--kiem-sau`, rà lệch bản kê 24 giờ, luật F/G hạn 01/02/2027, modal không chính thức `MUST`) + LO-0037 ĐÓNG. Phiếu con `HD-0211.<repo>` ở 8 repo (tsudisk thiếu `app-integrity.json`). Chờ: **HD-0212** ở tsumind (`latest_pre` cho bản thử nghiệm) ⇒ khi xong thêm chế độ nâng `latest_pre` vào `nang-ban-ke.py`. **Bước tiếp**: đợt 3 KN-0058/0059/0060, đợt 4 XD-0066 + BS1 (hạn 23/12).

> **15/12/2026 - `13.93.0` đợt 1/4 phiếu 14-15/12**: XD-0062 (giữ `/.well-known/tsudev/` vĩnh viễn), XD-0063 (tsuguard ra khỏi điều kiện D1 XK3), XD-0064 (ADR-0009 "chỉ điện thoại", TsuScan chỉ Android) ĐÓNG. XD-0065 + BS1 (tsucwico) đóng phía bộ quy ước - 👤 [OWNER] chạy 3 lệnh: `gh api -X PUT repos/tsumind-org/tsucwico/rulesets/27450972 --input ~/.local/share/tsumind/ruleset-sao-luu/tsucwico-main-them-status-checks.json` và `gh api -X POST repos/tsumind-org/tsucwico/rulesets --input ~/.local/share/tsumind/ruleset-sao-luu/tsucwico-release-tags{,-admin-only}.json` (kèm `GH_TOKEN=$(gh auth token --user tsumind-tsudev)`). **Bước tiếp**: đợt 2 LO-0037 + HD-0211 (bản kê/cổng cập nhật), đợt 3 KN-0058/0059/0060, đợt 4 XD-0066 + BS1 (hạn 23/12).

> **14/12/2026 - XK3 D3 ĐÓNG**: chủ dự án ủy quyền ⇒ đã `shred -u` khoá ký app đọc CCCD (`~/.config/tsudev/doc-cccd.jks`, bản duy nhất). XK3 còn DUY NHẤT D1 (tsucwico, tsuguard phát hành bản ghim hai khoá, HD-0029). Ruleset thẻ `v*` của tsuscan (XD-0056): XONG 10:52 - chủ dự án tạo `release-tags` (29448963) + `release-tags-admin-only` (29448977) từ tệp agent soạn (hook `quyen-guard` chặn agent ghi ruleset); `dat-versions-env.sh --kiem tsumind-org/tsuscan` ĐẠT.

> **14/12/2026 - `13.92.0` KN-0056 + KN-0057**: `pull_request_target` bị chặn mặc định ở repo công khai (SECURITY_BASELINE v3.29.0, `gh-ra-quet.sh` bắt `startup_failure`); `local_auth` Android 8/9 (LANGUAGE_SELECTION v4.4.0 mục 5.4 điểm 5, phiếu con qulythuchi + tsutmylink). `13.91.0` HD-0210 đã phát hành (#420). XK3 dòng D3 xong (👤 huỷ `doc-cccd.jks`).
> **14/12/2026 - `13.91.0` HD-0210 (tsumind)**: bí mật nâng bản kê RIÊNG từng sản phẩm - `APP_INTEGRITY.md` v2.10.0 mục 2.1.3, `dat-versions-env.sh --chi-moi-truong` + từ chối `VERSIONS_RAISE_TOKEN` chung, mẫu `versions-raise`, KN-0050 trỏ mục mới.
> **13/12/2026 (tối) - đã phát hành `v13.90.0` (#416, thẻ + Release, rà opus ĐẠT, đã sửa 1 TB + 8 Thấp)**. Rà định kỳ: phát hiện tsuguard ở `scripts/dat-versions-env.sh:18` là báo nhầm (tên secret) ⇒ ngoại lệ `.tsuguard.toml` (#417, rà opus ĐẠT); rà lại 23:40 13/12: 0 vi phạm. XD-0056: Environment `versions` + secret đặt cho tsuscan (token chung tới VR1); 👤 ruleset thẻ `v*` cho tsuscan (hook chặn agent ghi ruleset). XK3: phần còn lại đều 👤/khoá ký. **HÀNG ĐỢI kế**: chờ phiếu con HD-0209 ở 4 repo; CL3 chờ LO-0034 + 👤 R2.
> **13/12/2026 - `13.90.0` XD-0061 (tsuscan)**: cổng mới `check-giao-dien-app.py` (tương phản biểu tượng điều hướng A1-A5, bộ chọn Sáng / Tối / Hệ thống B1-B4, test 41 ca, đồng bộ xuống repo con) + mẫu test đo thật Flutter/Playwright; `DESIGN_SYSTEM.md` v5.2.0: màu chủ đạo bất kỳ, không tránh trùng (chủ dự án 13/12), bảng dùng chung `tokens/color-presets.json` + `seed.preset`; TsuScan sang `xanh-tuoi`. Phiếu HD-0209 (chạy thử 41 repo: vi phạm ở tsuscan, tsutmylink, tsuguard, tsudisk, app-la-ban - phiếu con). XD-0056 (versions.json tsuscan) thuộc hàng đợi repo website chính `tsudev`, không phải repo này.
> **12/12/2026 - `13.88.1` + `13.89.0`**: XD-0057 (nhãn `v13.88.0` thiếu, đã tạo), XD-0058 (màu `swico` gieo lại từ logo xanh, `13.88.1`, #413), XD-0059 (tsuswico: ngoại lệ cài theo máy cho tệp `requireAdministrator`, `INSTALL_LOCATIONS.md` v1.3.0 mục 1A, cổng `check-install-update.sh` + 81 ca test, rà opus 2 lần, `13.89.0`, #414). Cả hai nhãn + Release đã tạo. Phiên tsuswico chưa được nhắn (socket cũ hết hạn); kết quả đã ghi trong phiếu XD-0059, tsuswico sync >= 13.89.0 rồi khai per-machine. Rà quét `gh-ra-quet.sh` 12/12: tsuguard 1 phát hiện trong lịch sử (HARD STOP 4(c)) - 👤 báo chủ dự án. **HÀNG ĐỢI kế**: (trống); CL3 chờ LO-0034 + 👤 R2.

> **11/12/2026 - phiên điều phối (chủ dự án ủy quyền)**: `XK-0008` ĐÓNG (#405, #406); `cai-may.sh --de` xong (19 đủ). HD-0029: tsutmylink +
> tsudisk `26.12.1101` đã phát hành bản ghim 2 khoá (cờ VirusTotal Tamiza 1/69 chủ dự án chấp nhận), tsucwico #153 + tsuguard #54 đã gộp;
> tsumind HOÃN chuyển ký (HD-0197). `XK-0007` ĐÓNG: sound-db `26.12.1101`. **Còn của XK3**: D1 chờ tsucwico/tsuguard công khai, D3 `XD-0050` (ubnd).
> Khoá Android cũ của sound-db đã huỷ (XK-0007, sound-db #103). Chủ dự án xác nhận CHƯA có người dùng thật ⇒ tsumind khuyến nghị chuyển ký
> `2026b` (HD-0197), 👤 chạy/duyệt thao tác khoá. **Bước tiếp (phiên mới ở sound-db)**: HD-0007 (`sound.tsumind.com` chưa phân giải, đổi tên),
> HD-0174 (ẩn nền tảng đã dừng); `docs/DEPLOYMENT.md` 4.1 còn tên tệp biến cũ (thiếu `-202612`).
> Hook `can-xem` XONG. **Chuyển ký bản kê CHƯA chạy**: chủ dự án đã ủy quyền, đã giao phiên `tsumind` qua phiếu `XD-0053` (ở `tsudev/logs/handover`, kèm đường dẫn khoá `~/.config/tsumind/khoa-ky/tsu-versions-2026b/key.env`; làm sau khi tsumind #591 gộp, `--kiem` trước). Việc tồn ở sound-db: phiếu `XD-0054`. Phiếu mới chưa commit ở repo nhận (đúng quy ước, repo nhận tự commit).

> **11/12/2026 - `13.87.0` XD-0045 (tsufiles)**: cổng liên tục khoá nhận `ecdsa-p256`; ĐÃ PHÁT HÀNH (#403, thẻ + Release, rà opus ĐẠT); phiên tsufiles đồng bộ >= 13.87.0. **HÀNG ĐỢI kế**: (trống); CL3 chờ LO-0034 + 👤 R2. 👤: chạy `cai-may.sh --kiem` rồi `--de` (LO-0028).

> **11/12/2026 - `13.86.0` LO-0028 (tsuscan)**: status line hạn mức, `ccx`/`cc-ls`, tmux hạn mức, `cai-may.sh`; chờ gộp + thẻ. 👤 [OWNER]: chạy `cai-may.sh --kiem` rồi `--de` trên máy này. **HÀNG ĐỢI kế**: XD-0045; CL3 chờ LO-0034 + 👤 R2.

> **11/12/2026 - `13.85.1` XD-0043 (tsuscan)**: ADR-0009 ghi ngoại lệ TsuScan (Android thử nghiệm trước Windows); chờ gộp + thẻ. **HÀNG ĐỢI kế**: LO-0028, XD-0045; CL3 chờ LO-0034 + 👤 R2.

> **11/12/2026 - `13.85.0` XD-0047 (tsutmylink)**: `PRODUCT_POLICY.md` v7.2.0 mục 3.9 điểm 5 ngoại lệ liên kết là dữ liệu người dùng + mẫu mục 3.1; ĐÃ PHÁT HÀNH (#399, thẻ + Release); phiên tsutmylink đồng bộ >= 13.85.0. **HÀNG ĐỢI kế**: XD-0043, LO-0028, XD-0045; CL3 chờ LO-0034 + 👤 R2.

> **11/12/2026 - `13.84.1` XD-0052 (tsufiles)**: `check-logo-nen.py` bỏ qua mặc định đầu ra huy hiệu cập nhật (`*-warning[-hc]-<n>`, `*-critical[-hc]-<n>`); test 65/65, rà opus ĐẠT; ĐÃ PHÁT HÀNH (#397, thẻ + Release); chờ phiên tsufiles sync >= 13.84.1 rồi bỏ dòng "không quét UpdateBadge".
> **HÀNG ĐỢI kế**: XD-0047, XD-0043, LO-0028, XD-0045; CL3 chờ LO-0034 + 👤 R2.

> **11/12/2026 - `13.84.0` KN-0053 (lotus-share)**: `GIT_WORKFLOW.md` v2.8.0 mục 4.8 + mẫu `templates/workflow-chi-kiem/` (workflow định kỳ chỉ kiểm + issue). ĐÃ PHÁT HÀNH (#395, thẻ + Release); phiếu con KN-0054 (tsufiles, đã nhắn) + KN-0055 (tsutramon, phiên không chạy). **HÀNG ĐỢI kế**: XD-0052, XD-0047, XD-0043, LO-0028, XD-0045; CL3 chờ LO-0034 + 👤 R2.

> **11/12/2026 - `13.83.1` LO-0031 (tsutmylink)**: `nang-ban-ke.py` thử lại/lỗi "thiếu Release" theo mã máy đọc `ma`, không theo câu chữ.
> **HÀNG ĐỢI kế**: KN-0053, XD-0052, XD-0047, XD-0043, LO-0028, XD-0045; CL3 chờ LO-0034 + 👤 R2.

> **11/12/2026 - `13.83.0` KN-0052 (website chính)**: `PROJECT_STRUCTURE.md` v3.2.0 mục 2.1 - tài nguyên tĩnh của package UI dùng chung phải
> có ở MỌI host (chép lúc dựng hoặc URL tuyệt đối trong CSP), `MUST` test quét nguồn; mẫu `templates/shared-assets/shared-assets.test.ts`; AKB
> LES-20261211-0959-3ee6. XD-0052 (tsufiles, cổng logo vs huy hiệu) chưa commit, thêm vào hàng đợi. **HÀNG ĐỢI kế**: LO-0031, KN-0053, XD-0052,
> XD-0047, XD-0043, LO-0028, XD-0045; CL3 chờ LO-0034 + 👤 R2.

> **11/12/2026 - `13.82.0` XD-0049 (tsutramon) ĐÃ PHÁT HÀNH (#391, thẻ + Release, rà opus ĐẠT - 2 TB + 6 Thấp đã sửa)**: ADR-0032 mục 2.4 khoá ký commit riêng đăng ký Signing Key trên `nguyentrangtinhsu`;
> `duyet-pr.py` rào 4b (commit chưa Verified ở nhánh bắt buộc ký ⇒ trượt trước Approve, in lý do); hook `[ADR-0032 2.4]`; AGENT_PROTOCOL
> v2.39.0. "Phát hiện kèm XD-0049" ở dòng 13.79.0 ĐÓNG: squash ghi tác giả là người gộp (agent) + `Co-authored-by` chủ dự án là đúng ADR-0032 2.1 (đo
> #387-#390). 👤 [OWNER]: chạy dòng `[12.9]` hook in để cài bản hook mới. **HÀNG ĐỢI kế**: KN-0052, LO-0031, KN-0053, XD-0047, XD-0043,
> LO-0028, XD-0045; CL3 chờ LO-0034 + 👤 R2.

> **11/12/2026 - `13.81.0` HD-0172 Phase CL2 ĐÃ PHÁT HÀNH (#389, thẻ + Release, rà opus 2 vòng ĐẠT; mirror GitHub, lớp 1)**: `scripts/sao-luu/sao-luu-github.sh` + 27 ca test; đã cài trên máy
> (`~/.local/bin/sao-luu-github`, timer `tsumind-saoluu-github` 6 giờ + `-meta` Chủ nhật 03:40); 35/35 mirror ở `~/sao-luu/github` (700), khôi phục
> 2 repo + build đạt. 👤 [OWNER]: tạo fine-grained PAT **chỉ đọc** (Contents, Metadata, Issues, Pull requests, Administration: Read; hạn <= 90
> ngày) cho TỪNG chủ sở hữu tsumind-org, TsuGameLabs, tsumind-tsudev (GitHub không cho tạo PAT qua API) rồi cất vào kho; agent đổi cột
> `nguon_token` trong `~/.local/share/tsumind/sao-luu-github.tsv` sang `env:`. Tới lúc đó dùng tạm `gh:tsumind-tsudev` (mỗi lượt ghi LƯU Ý). Repo ngoài 3 chủ sở hữu trên (tài khoản giữ
> tên, UBND) chưa mirror - chờ chủ dự án quyết. **Kế**: Phase CL3 (lớp 2 + 3; phiếu thêm `~/sao-luu/github` vào restic LM sau LO-0034).

> **11/12/2026 - `13.80.0` HD-0172 Phase CL1 ĐÃ PHÁT HÀNH (#387, thẻ + Release, rà opus ĐẠT; ADR-0034 agent trên cloud + sao lưu
> 3-2-1)**: Phase CL2 do phiên "Kế hoạch Claude Code trên cloud" làm trong worktree riêng (đừng làm trùng). Chưa phát phiếu con: repo con
> chưa phải làm gì tới CL5. Kế hoạch `docs/PLAN.md` CL1-CL6 (sao lưu trước cloud). Repo Private trên Free chưa được gắn cloud. 👤 [OWNER]: **XK-0008** (khoá bản rõ, xem
> `MH1_TRACKER.md`). **LO-0034**: kiểm toàn vẹn sao lưu liên máy trượt từ 07/12 (cách sửa trong AKB). **HÀNG ĐỢI phiên này**: XD-0049, KN-0052, LO-0031, KN-0053, XD-0047, XD-0043, LO-0028, XD-0045.

> **10/12/2026 - `13.79.0` HD-0151 + đóng XD-0046 ĐÃ PHÁT HÀNH (#384, thẻ + Release, rà opus ĐẠT - 2 TB + Thấp đã sửa)**: giao diện (website,
> app, README, cửa hàng) không hiện nền tảng đã dừng; ADR-0009 2.4 điểm 2a, `PRODUCT_POLICY.md` 5.1 điểm 4a, cổng `check-nen-tang-dung.py`
> (test 17 ca). Phiếu con HD-0173..HD-0193 (21 repo, chưa commit ở repo nhận). `13.78.0` (#383) cũng đã phát hành, phiếu con HD-0152..HD-0171.
> **Phát hiện kèm XD-0049**: commit squash trên `main` (#381-#384) chưa đạt kiểm sau gộp của ADR-0032 (`author.login` = `tsumind-tsudev`).
> **HÀNG ĐỢI kế (mỗi ngữ cảnh một phiếu)**: (1) **HD-0172** (agent chạy trên cloud + sao lưu GitHub 3-2-1, viết ADR; phiên gửi báo C:/E:/G:
> cùng một SSD nên bản sao ở E:/G: không phải khác thiết bị - cần kiểm và báo chủ dự án), (2) XD-0049, (3) KN-0052, LO-0031, KN-0053, XD-0047,
> XD-0043, LO-0028, XD-0045.

> **10/12/2026 - `13.78.0` HD-0137 (tsutramon, chủ dự án yêu cầu)**: `BRAND_ASSETS.md` v4.10.0 mục 15.2 - logo/favicon/icon hiện trọn vẹn,
> sắc nét mọi hệ điều hành/thiết bị (không cắt vào hình, không bo CSS, vùng an toàn maskable/adaptive đo bằng máy, đủ lớp DPI, ảnh chụp thật);
> `AGENT_PROTOCOL.md` 4.2 điểm 2a; cổng `check-logo-nen.py` thêm chạm mép, vùng an toàn, `--css` (test 62 ca). Phiếu con 20 repo.
> (hàng đợi: xem mục 13.79.0)

> **10/12/2026 - `13.77.0` HD-0136 + ADR-0033 (Phase MAU1, PR #381)**: chủ dự án chốt `tmylink` xanh coban + vàng nắng; màu ĐƯỢC trùng giữa sản
> phẩm, chỉ bố cục website phải khác; một chuẩn giao diện cho mọi app (kính nhẹ, nút gradient dịu, `DESIGN_SYSTEM.md` 5.1, `templates/app-ui/`).
> **ĐÃ PHÁT HÀNH** (thẻ + Release, rà opus 2 vòng ĐẠT, đã nhắn tsutmylink); phiếu con HD-0138..HD-0150, `app-la-ban` chưa gửi (không có bản sao).
> **Việc nhỏ kèm bản kế**: `mau-giao-dien.sh` khi PowerShell lỗi thì rơi về `$HOME` (không có Downloads) mà vẫn báo thành công; `quyen-guard.py` nhầm
> mảng số/chú thích JSDoc trong heredoc là glob. **HÀNG ĐỢI kế**: **HD-0137** (logo/favicon trọn vẹn,
> sắc nét), rồi XD-0049 và các mục ở dòng `13.76.1` dưới.

> **10/12/2026 - XK3 (chủ dự án ủy quyền agent tự xoay)**: nhóm C XONG hết (Resend, Neon, VirusTotal, wedding-sumy `XK-0004` ĐÓNG). Nhóm D còn: D1 khoá bản
> kê theo HD-0029; D2 khoá Android sound-db MỚI đã vào CI, chờ phát hành trước 26/12 (`XK-0007` ở sound-db); D3 `doc-cccd.jks` thuộc Kiosk (`XD-0050` ở
> ubnd). Không còn việc 👤 ngay. Phiếu mới nhận: **HD-0137** (logo/favicon trọn vẹn, sắc nét - chủ dự án yêu cầu), xếp sau HD-0136.

> **10/12/2026 - `13.76.1` LO-0033 (lotus-share) ĐÃ PHÁT HÀNH (#376, thẻ + Release, rà opus 2 vòng ĐẠT; đã nhắn lotus-share)**: `sync-scripts.list` thêm `check-install-update.sh` + `kiem-lan-a.py`; test chéo mới
> `test-sync-scripts-list.sh` (CI); 5e TRƯỢT khi ghim >= 13.76.1 mà thiếu cổng. **HÀNG ĐỢI kế**: (1) **HD-0136** (tsutmylink: đổi lớp màu `tmylink` sang xanh
> dương + vàng; đang chặn Phase MAU-0002 + bản phát hành kế của tsutmylink, phát hành xong nhắn phiên đó), (2) **XD-0049** (tsutramon: bổ sung
> khoá ký commit vào ADR-0032, `duyet-pr.py`, hook; tsutramon đã hết bị chặn), (3) **XD-0046**,
> (4) **KN-0052**, (5) **LO-0031**, (6) KN-0053, XD-0047, rồi XD-0043, LO-0028, XD-0045.
> **Việc nhỏ kèm bản kế**: thông báo "sync hỏng" của 5j/5k in lệnh thay `sync-standards.sh` như 5e (sync trước v12.1.1 chạy lại vẫn thiếu cổng).

> **10/12/2026 - `13.76.0` XD-0048 (phiên UBND, chủ dự án chọn A 10/12)**: ADR-0032 tác giả commit là chủ dự án - 32 repo + `~/.gitconfig` đổi
> `user.email` sang noreply `nguyentrangtinhsu` (đóng góp dồn về chủ dự án); `tsumind-tsudev` vẫn là `agent`, không xoá; `tsudev-tsudev` (= `b4djl1h`)
> không bao giờ xoá; danh mục 7 bước trước khi xoá tài khoản (ADR-0032 mục 2.3). Việc của phiên UBND: chuyển 3 repo `dieuhanhcongviecxanuicam` +
> Pages/CNAME `ttpvhcc` sang org `xanuicam` theo 2.3 rồi mới xoá. **Kiểm sau gộp**: commit squash trên `main` có `author.login` = `nguyentrangtinhsu`.
> (hàng đợi: xem mục 13.76.1)

> **10/12/2026 - `13.75.0` HD-0092 (website chính, chủ dự án 10/12)**: `BRAND_ASSETS.md` v4.9.0 mục 15.1 logo giao diện không nền, không chữ thừa
> (MỌI sản phẩm); cổng mới `scripts/check-logo-nen.py` (+ test 28 ca, đồng bộ xuống repo con). Phiếu con HD-0115..HD-0134 (20 repo sản phẩm, chưa
> commit ở repo nhận). (hàng đợi: xem mục 13.76.0)

> **10/12/2026 - `13.74.0` HD-0114 (tsutramon, chủ dự án xác nhận 10/12)**: ADR-0031 token gốc trong kho ⇒ mọi agent tự tạo/sửa/xoay/thu hồi
> token con + tài nguyên trên mọi nền tảng; token gốc hết hạn/thiếu quyền ⇒ báo chủ dự án + `XD`. SECURITY_BASELINE v3.27.0, API_ACCESS v1.1.0,
> AGENT_PROTOCOL v2.35.0 mục 6.7, `scripts/kv/README.md` mục 4, `~/.claude/CLAUDE.md` mục 🔑. Mẫu quyền: dòng `autoMode.allow` ADR-0031 + `env`
> `BASH_DEFAULT_TIMEOUT_MS=300000` (công cụ áp mẫu quyền gộp `env` chỉ với khoá hẹn giờ Bash). Sổ hạn có `kho:cloudflare-tsumind-tao-token`
> (hết 09/01/2027, nhắc 26/12). 👤 [OWNER]: chạy dòng áp mẫu quyền (in ở đầu phiên / `--kiem`) rồi mở phiên mới để có hẹn giờ 5 phút; token gốc
> GitHub/Vercel/Render tạo khi cần (`API_ACCESS.md` mục 8). **Việc kế (rà opus T2)**: `quyen-guard.py` chặn `gh repo delete/rename/transfer`
> và `gh api -X DELETE repos/...` khi chạy dưới `tsu-kv chay github-*-tao-token` - làm trước khi chủ dự án tạo token gốc GitHub.
> **Phiếu mới nhận, CHƯA xử lý**: **KN-0053** (lotus-share: workflow chụp số liệu BQ1 bot commit + PR bị `duyet-pr.py` chặn NGOÀI-MÁY ⇒ chỉ kiểm +
> issue, đề xuất mẫu chung), **XD-0047** (tsutmylink: ngoại lệ PRODUCT_POLICY 3.9 cho liên kết là dữ liệu người dùng - chủ dự án đã chốt "không modal" ở ADR-0014 tsutmylink 10/12, bộ quy ước đối chiếu 3.9 theo quyết định đó). Xếp sau HD-0092.

> **10/12/2026 - `13.73.0` HD-0090 + HD-0091 ĐÃ PHÁT HÀNH (#371 gộp + thẻ + Release, làn C, rà opus 2 vòng ĐẠT - 5 TB + 10 Thấp về danh sách trắng URL đã vá)**: ADR-0030 gỡ hẳn TsuMIND Pro (không bán gì, không huy
> hiệu; nút Ủng hộ mở modal "Ủng hộ tính năng mới" ⇒ `tsumind.com/ung-ho?app=<slug>`, bản Play/App Store KHÔNG có nút); `PRODUCT_POLICY.md` v7.0.0
> mục 3.9 MỚI modal xác nhận trước khi ra ngoài app + danh sách trắng URL; mẫu `docs/templates/UNG_HO_VA_MO_NGOAI_APP.md`; xoá chủ đề Pro, huy hiệu,
> `templates/tsulic/`. Phiếu con HD-0093..HD-0113 đã đặt ở 21 repo app (chưa commit ở repo nhận). `tsu-phieu moi` in đường dẫn tuyệt đối (bản cài
> `~/.local/bin/tsu-phieu` đã cập nhật); đã nhắn tsufiles, tsutramon (nhận, Phase NB1), lotus-share, tsutmylink, tsuscan (nhận). 👤 [OWNER]: quyết giữ/sửa/thôi hồ sơ thông báo TMĐT Bộ Công Thương sau khi gỡ Pro;
> khoá ký `.tsulic` không còn dùng - tự quyết huỷ/cất.
> **HÀNG ĐỢI (phiên kế)**: (1) **HD-0092** (logo sản phẩm không nền, không chữ thừa), (2) **XD-0046** (danh bạ tsumind.com chỉ hiện nền tảng đang phát
> triển - lệch ADR-0009, đề xuất A), (3) **KN-0052** (tài nguyên tĩnh `@tsumind/ui` ở mọi host), (4) **LO-0031** (nâng bản kê thử lại dựa vào câu chữ),
> rồi XD-0043, LO-0028, XD-0045 như cũ.

> **10/12/2026 - XD-0044 (tsutmylink)**: `TSU_VERSIONS_TOKEN` đã đặt, `VERSIONS_RAISE_TOKEN` đã xoá; 👤 [OWNER] tạo ruleset thẻ `v*` bằng dòng
> trong phiếu XD-0044 (tệp `~/.local/share/tsumind/ruleset-sao-luu/tsutmylink-the-v-moi.json`), rồi `dat-versions-env.sh --kiem`. Phiếu MỞ đã nhận
> (chưa xử lý): LO-0028, XD-0043, XD-0045.

> **10/12/2026 - `13.72.1` LO-0030 (tsutmylink)**: `nang-ban-ke.py` không còn lộ token có ký tự xuống dòng qua lỗi `http.client`; `fullmatch` số
> bản; số bản gõ tay thiếu Release ⇒ lỗi. 👤 [OWNER] `! /usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi` (cài hook/mẫu quyền 13.72.0).

> **10/12/2026 - `13.72.0` XD-0042 (PR #368, làn C, rà opus 5 vòng: 1-2 KHÔNG ĐẠT đã sửa, 3-5 ĐẠT)**: `quyen-guard.py` bớt chặn nhầm qua ngữ
> pháp nhỏ (ngoài đó giữ luật cũ); chặn thêm agent tự `ap-mau-quyen.py --ghi`, đường dẫn bảo vệ qua biến/ống/lệnh lồng/glob, hook lỗi/quá
> giờ ⇒ chặn; mẫu quyền thêm `gh run cancel` + `gh` chỉ đọc. Bản vá LO-0030 đã thử ở worktree `fix/lo-0030-nang-ban-ke-che-xuong-dong`
> (scratchpad, chưa commit). Hàng đợi thêm: **LO-0030** (đầu tiên), **XD-0045** (tsufiles: cổng liên tục khoá nhận ECDSA P-256, hạn 18/12),
> **LO-0029** (scoop-bucket: excavator bị ruleset chặn - phiếu ở repo đó).
> **HÀNG ĐỢI (phiên kế, `/clear` rồi "tiếp XD-0043")**: (1) **XD-0043** (tsuscan: Android trước Windows - xác minh với chủ dự án rồi ghi ADR-0009 mục
> 4). (2) **XD-0044** (tsutmylink: Environment `versions` + ruleset thẻ `v*`; chỉ xoá `VERSIONS_RAISE_TOKEN` sau khi PR #63 gộp và secret mới đã đặt).
> (3) **LO-0028** (tsuscan: status line mất hạn mức, có bản đề xuất). 👤 [OWNER] `! /usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi`
> (cần cho 13.72.0); phiếu XK3 còn MỞ.

> **09/12/2026 - `13.71.0` KN-0050 ĐÃ PHÁT HÀNH (#366 gộp + thẻ + Release, làn C, rà opus ĐẠT - 2 Trung bình + 6 Thấp đã sửa)**: APP_INTEGRITY
> v2.7.0 mục 2.1.3 CI tự nâng `latest` (Environment `versions` + `TSU_VERSIONS_TOKEN`, cần ruleset thẻ `v*`), `scripts/nang-ban-ke.py` (Python - sync
> cũ chỉ chép `.sh`/`.py`), `scripts/dat-versions-env.sh` (+`--kiem`), mẫu `templates/versions-raise/`, cổng 5e `version_raise` (LƯU Ý tới 31/12, TRƯỢT
> từ 01/01/2027). Phiếu con HD-0078..HD-0089 đã gửi 12 repo (đợt HD-0066..0077); đã nhắn tsufiles, lotus-share, tsutmylink.
> **HÀNG ĐỢI (phiên kế, `/clear` rồi "tiếp XD-0042")**: (1) **XD-0042** (lotus-share, nới mẫu quyền `ap-mau-quyen` cho agent tự chủ) - chủ dự án ĐÃ
> XÁC NHẬN TRỰC TIẾP 09/12 trong phiên này: đọc phiếu, đề xuất quyền cụ thể, giữ 4 rào chắn; chủ dự án tự chạy `ap-mau-quyen.py --ghi`. (2) **XD-0043**
> (tsuscan: ngoại lệ thứ tự nền tảng Android trước Windows, báo chủ dự án đã duyệt - xác minh rồi ghi ADR-0009 mục 4). (3) Đặt Environment `versions`
> bằng `dat-versions-env.sh` khi repo gửi `XD` + có nguồn token (HD-0065). 👤 [OWNER] `ap-mau-quyen.py --ghi`; phiếu XK3 còn MỞ.

> **09/12/2026 - `13.70.0` KN-0049 ĐÃ PHÁT HÀNH (#364 gộp + thẻ + Release, làn C, rà opus 2 vòng: vòng 1 KHÔNG ĐẠT 2 Cao/6 TB đã sửa, vòng 2 ĐẠT)**:
> cổng chặn phát hành `check-install-update.sh` (Inno/NSIS/WiX/Tauri + `app-integrity.json`, 48 ca), 5e LƯU Ý tới 22/12 rồi TRƯỢT từ 23/12/2026.
> Phiếu con HD-0066..HD-0077 đã gửi (tsudisk, tsuswico, lotus-share, tsucontact, qulythuchi, tsutramon, tsuguard, tsucwico, tsufiles, sound-db,
> tsutmylink, TsuGameLabs luyen-go-phim); đã nhắn lotus-share, tsufiles, tsutmylink. 5 phát hiện Thấp để sau (macro NSIS gộp toàn repo, `Directory
> TsuMIND` chưa buộc dưới `LocalAppDataFolder`, `#include` ngoài repo im lặng, `tauri build --config`, grep lời gọi rộng).
> **HÀNG ĐỢI (phiên kế, `/clear` rồi "tiếp KN-0050")**: KN-0050 (tsufiles, chủ dự án ủy quyền 09/12): bắt buộc CI phát hành tự nâng `versions.json`
> (Environment `versions` + `TSU_VERSIONS_TOKEN`, mẫu workflow tsudisk, cổng 5e, script thiết lập) - phiếu `logs/handover/20261209_KN-0050_*.md`
> (phiên tsufiles soạn, chưa commit). 👤 [OWNER] `ap-mau-quyen.py --ghi`; phiếu XK3 còn MỞ.

> **09/12/2026 - `13.69.0` XD-0027 + KN-0044 ĐÓNG (nhánh `feat/xd-0027-liet-ke-thu-muc-bi-mat`) + XD-0036 ĐÓNG (tsumind-infra #25)**: chủ dự án ủy
> quyền trực tiếp ⇒ áp 4 bản ghi Resend `sumy.tsumind.com` (2 TXT qua `apply-zone.sh`, MX + CNAME qua API, bó `cloudflare-tsumind-dns`), DoH khớp;
> phiên wedding-sumy làm tiếp xác minh Resend. `docs/API_ACCESS.md` mới; `noleak-inspect.py <thư mục>` thay `ls` thư mục bí mật. KN-0046 (tsutmylink) ĐÓNG cùng bản: `APP_INTEGRITY.md` 2.1.2 chặn chuyển hướng khi nâng bản kê; phiếu `LO-0027` ở tsudisk (chưa commit).
> 👤 [OWNER]: `ap-mau-quyen.py --ghi`; sửa ghi chú hạn bó `cloudflare-tsumind-dns` (`han=2026-02-01` sai) + chuyển sang `tsumind-dieu-phoi`.
> **HD-0062**: XD-0038 ĐÓNG (tsuswico #116 - `tsudev-swico` không cron/domain/route, `workers.dev` tắt, giữ tới TM11), XD-0039 ĐÓNG (tsumind-infra
> #26 - giữ `tsudev-mta-sts` tới TM11). Còn Worker `tsudev` (chờ 👤 nguồn secret OAuth), Render (chờ 👤 dashboard).
> **`13.69.0` ĐÃ PHÁT HÀNH (#362 gộp + thẻ + Release, làn C, rà opus ĐẠT - 6 Thấp đã sửa ở 706c198: tên mục có ký tự điều khiển thay `?`,
> báo mục không stat được, APP_INTEGRITY 2.1.2 chỉnh câu urllib/`gh secret set -f` + `SHOULD` xác minh chữ ký bản kê)**. Hàng đợi: trống ngoài việc 👤.

> **09/12/2026 - `13.68.1` HD-0064 ĐÓNG (gộp vào HD-0062, nhánh `docs/hd-0064-adr-0029-bo-sung`)**: ADR-0029 mục 5.1-5.3 thêm `tsudev-mta-sts`
> (XD-0039), `tsudev-swico` (XD-0038), Pages `tsudev` giữ tên; tên tiếng Việt bỏ dấu không đổi đợt này. `13.68.0` KN-0043 ĐÃ PHÁT HÀNH (#360).
> **HÀNG ĐỢI (phiên kế, `/clear` rồi "tiếp")**: (1) `KN-0044` (chủ dự án giao 09/12, từ tsutmylink): hướng dẫn cấp quyền API GitHub App/OAuth,
> Google Cloud, Cloudflare, Telegram theo ADR-0003/0007 - đọc phiếu `logs/handover/20261209_KN-0044_*.md`, chọn tài liệu đích (nhiều khả năng
> `SECURITY_BASELINE.md` 12.6 hoặc tài liệu mới `docs/API_ACCESS.md`), MINOR. (2) `XD-0036` chờ 👤 DNS. 👤 [OWNER] `ap-mau-quyen.py --ghi`.
> **HD-0062 (theo dõi, phiên tsumind báo 09/12)**: TM-REN 3/5 Worker xong (`tsumind-canh-site-cron`, `tsumind-console`, `tsumind-id`, tsumind PR #543);
> phiếu con mới XD-0039 (tsumind-infra: Worker `tsudev-mta-sts`, ngoài kiểm kê ADR-0029 5.1), XD-0038 (tsuswico: Worker `tsudev-swico`). Còn
> Worker `tsudev` chờ 👤 nguồn secret OAuth; Render chờ 👤 dashboard.

> **09/12/2026 - `13.67.1` LO-0026 ĐÃ PHÁT HÀNH (#358 gộp + thẻ + Release, làn C, rà opus 5 vòng - 4 vòng giữa chỉ ra lỗ miễn trừ cũ, đã siết
> hết)**: `noleak-guard.py` phân tích cú pháp CPython (`-X utf8` không còn chặn nhầm `so-han.py`); miễn trừ chỉ đường dẫn tuyệt đối có realpath
> đúng thư mục hook, không miễn khi `-i`/PYTHONINSPECT, đường dẫn tương đối, lệnh đổi `HOME` (test 91/91). AKB LES-20261209-1455-b30a.
> XD-0031 ĐÓNG (#357). 👤 [OWNER] chạy `ap-mau-quyen.py --ghi` để cài `noleak-guard.py` + `phase-context.py` mới. **Hàng đợi còn**: `XD-0036` (chờ 👤 DNS).

> **09/12/2026 - `13.67.0` XD-0035 ĐÃ PHÁT HÀNH (#355 gộp + thẻ + Release, làn C, rà opus ĐẠT - 1 Trung bình + 1 Thấp đã sửa)**: AGENT_PROTOCOL
> v2.34.0 mục 6.3.1 điểm 2a (danh tính `Tsu MIND` + noreply `tsumind-tsudev`; reset-author chỉ nhánh tính năng VÀ chỉ commit do máy tạo), hook
> `phase-context.py` nhắc `[6.3.1]` (test 20/20); đã đặt `git config` cục bộ 29 repo hệ TsuMIND. Đã gửi phiếu KN-0042 + nhắn lotus-share (gộp PR #142).
> XD-0037 (tsuscan) đã đóng (không làm). Bẫy: `gh release create --target` cần SHA đủ 40 ký tự (SHA rút gọn ⇒ HTTP 422 "tag_name is not a valid tag").
> 👤 [OWNER] `ap-mau-quyen.py --ghi` để cài hook mới. **Hàng đợi còn**: `LO-0026` (noleak-guard, Opus), `XD-0036` (chờ 👤 DNS). XD-0031 ĐÓNG 09/12 (`scan.tsumind.com` 200 + HSTS/CSP).

> **09/12/2026 - `13.66.0` KN-0040 + KN-0041 ĐÃ PHÁT HÀNH (#353 gộp + thẻ + Release, rà opus ĐẠT - 1 Trung bình + 4 Thấp đã sửa, đã nhắn tsutmylink + tsufiles)**:
> DISTRIBUTION_TRUST v1.8.0 mục 1.3 điểm 3 đối chiếu vân tay APK bền vững (apksigner 37 đổi định dạng); `gh-ra-quet.sh` miễn XD-0034 chỉ khi ruleset đủ luật
> mẫu ADR-0011 2.1 (check cổ điển phải `enforcement_level: everyone`, test 50/50); `check-naming.sh` cảnh báo khi `NAMING_OLD=` rỗng.
> **XD-0035 - chủ dự án ĐÃ CHỐT TRỰC TIẾP (09/12)**: danh tính commit agent `Tsu MIND` + `291851597+tsumind-tsudev@users.noreply.github.com` mọi repo;
> cho phép `--reset-author` + `--force-with-lease` CHỈ nhánh tính năng của máy. Repo này đã đặt `git config` cục bộ. **Bước tiếp**: XD-0035 - ghi
> `AGENT_PROTOCOL.md` 6.3.1 + cảnh báo đầu phiên khi `user.email` lệch `tai-khoan-may.tsv`, rà `git config` mọi repo `~/projects/*`, nhắn lotus-share.
> **Hàng đợi còn**: `LO-0026` (noleak-guard - hook bảo mật, cần Opus), `XD-0031`/`XD-0036` (chờ 👤 DNS).

> **09/12/2026 - `13.65.0` XD-0032 ĐÃ PHÁT HÀNH (#351 gộp + thẻ + Release, rà opus 2 vòng - vòng 1 có 2 Cao, đã sửa hết)**: ADR-0029 đổi tên tài nguyên
> nền tảng; phiếu mẹ `HD-0062` + 10 phiếu con đã đặt (chưa repo nhận nào có phiên mở). Rà định kỳ 23:19 08/12: 0 vi phạm.
> **XD-0036** (wedding-sumy → tsumind-infra, CAO - xoay khoá Resend lộ XK-0004): IaC 4 bản ghi Resend `sumy.tsumind.com` đã sửa ở nhánh
> `feat/xd-0036-resend-sumy` của tsumind-infra (chưa commit); `apply-zone.sh tsumind` kế hoạch đúng 2 TXT; ghi lên Cloudflare bị bộ phân loại quyền
> chặn ⇒ 👤 [OWNER] cho phép hoặc tự thêm 4 bản ghi. Bộ `cloudflare-tsumind-dns` (tài khoản tsu-kv `may-agent-ghi`) có ghi chú `han=2026-02-01` sai ⇒ 👤 sửa.
> **XD-0035** (lotus-share): danh tính commit agent `Tsu MIND` + noreply `tsumind-tsudev`, cho phép reset-author + force-with-lease nhánh tính năng -
> quyết định chỉ qua phiên khác ⇒ 👤 xác nhận trực tiếp trước khi rà `git config` mọi repo + ghi AGENT_PROTOCOL 6.3.1 (repo này `duyet-pr --thu` vẫn ĐẠT).
> **Hàng đợi**: `KN-0041` (tsufiles), `KN-0040` (apksigner 37), `LO-0026` (wedding-sumy: noleak-guard chặn nhầm `so-han.py them`), `XD-0031` (DNS scan - cùng nút chặn DNS).

> **08/12/2026 - `13.64.0` KN-0039 ĐÃ PHÁT HÀNH (#349 gộp + thẻ + Release, rà opus ĐẠT - 4 điểm đã sửa, đã nhắn tsufiles)**: NAMING_CONVENTION
> v1.9.0 mục 21.3 cảnh báo dương tính giả `NAMING_OLD` (khớp chuỗi con) + mẫu lookahead; `check-naming.sh` đọc `naming-old.txt` (bỏ BOM/CRLF, tệp
> rỗng thoát 2, `NAMING_OLD=''` tắt tệp; test 9 ca mới). Bài học: máy không có `shellcheck` nên cổng cục bộ bỏ qua 6e, CI bắt SC1007. **Hàng đợi**: `XD-0031` chờ 👤 DNS Edit; `XD-0032` (ADR, Opus).

> **08/12/2026 - `13.63.0` KN-0038 + XD-0034 ĐÃ PHÁT HÀNH (#347 gộp + thẻ + Release, rà opus ĐẠT, đã nhắn tsutmylink + tsufiles)**: `duyet-moi-truong.py` trượt quyền
> duyệt ⇒ in cấu hình Environment (chỉ đọc) + ADR-0022 2.2 "Điều kiện cấu hình Environment" (test 59/59); `gh-ra-quet.sh` không tính Scorecard
> `BranchProtectionID` khi ruleset đạt RQ1, `CodeReviewID` vẫn tính, SECURITY_BASELINE v3.23.0 (test 43/43). **Bước tiếp**: 👤 `ap-mau-quyen.py --ghi`. **Hàng đợi**: `XD-0031` chỉ còn `CNAME scan → tsuscan.pages.dev` (proxied,
> tsuscan tự gắn domain Pages qua CI - mục 8 phiếu) chờ 👤 DNS Edit; `KN-0039` (tài liệu NAMING_OLD); `XD-0032` (ADR, Opus).

> **08/12/2026 - XD-0031 vẫn chờ 👤 [OWNER]** (kiểm lại: `scan.tsumind.com` chưa phân giải, `tsu-kv` chỉ có bộ chỉ đọc). **Hàng đợi thêm**
> `KN-0038` (tsutmylink, phiếu đã đủ mục): sau XD-0030 `duyet-moi-truong.py` vẫn trượt `current_user_can_approve`
> khi Environment ký chỉ có người duyệt `nguyentrangtinhsu` + `prevent_self_review`; chủ dự án chốt thêm `tsumind-tsudev` làm người duyệt + tắt
> self-review (ADR-0013), run 48003659740 đã duyệt ⇒ ghi điều kiện cấu hình vào ADR-0022 + công cụ in gợi ý khi trượt vì lý do này.
> `XD-0034` (tsufiles, vừa): `gh-ra-quet.sh --cong` đếm mãi Scorecard `BranchProtectionID` (trần ADR-0011: 1 người duyệt, không strict) dù ruleset
> đạt RQ1 ⇒ hook `[RQ-dinh-ky]` nhắc mãi mọi repo. Đề xuất A: không tính vi phạm khi ruleset nhánh mặc định đạt RQ1, vẫn in "chỉ báo". Liên quan
> Scorecard #5 của repo này. Cân nhắc gộp chung lượt với KN-0038 (cùng nhóm công cụ rà/duyệt).
> `KN-0039` (tsufiles, thấp): `NAMING_OLD` quét chuỗi con `(?i:...)` bắt nhầm (`Filee` ⇒ `FileExists`, `MoveFileEx`... ~30/1199 dòng) ⇒ phương
> án A: NAMING_CONVENTION 21.3 + chú thích đầu `check-naming.sh` cảnh báo dương tính giả + ví dụ lookahead `filee(?!x|ntr|rr|dit)`; tuỳ chọn đọc
> `naming-old.txt` ở gốc repo. Việc tài liệu nhỏ - gộp chung lượt KN-0038 + XD-0034.

> **08/12/2026 - `13.62.0` ĐÃ PHÁT HÀNH (#345 gộp + thẻ + Release, đã nhắn wedding-sumy)**. Rà opus: 3 phát hiện đã sửa trước khi gộp.
> **HÀNG ĐỢI**: (1) `XD-0031` (DNS scan.tsumind.com, phiếu chưa commit); (2) `XD-0032` (phiên tsudev): đổi tên Worker/Render `tsudev-*` →
> `tsumind-*` + tên/mô tả mọi dự án ⇒ ADR cụ thể hoá P5-T03 (D-07) + kiểm kê toàn hệ + phiếu con; PR tsumind #537 chờ ADR (lên Opus).
> 👤 [OWNER] cài lại `phase-context.py` (`ap-mau-quyen.py --ghi`); điều phối: Scorecard #5 cần `require_code_owner_review`.

> **08/12/2026 - `13.62.0` HD-0061 XONG + ĐÓNG (nhánh `feat/hd-0061-ra-sau-dinh-ky`)**: SECURITY_BASELINE 4.5.1 - agent mỗi repo rà sâu khi
> `logs/RA_QUET.md` > 3 ngày (`gh-ra-quet.sh --sau --cong --ghi-nhat-ky`), hook nhắc `[RQ-dinh-ky]`, cổng tuần ngưỡng 14 ngày; test 34/34 + 9/9.
> Rà repo này: còn Scorecard Branch-Protection (#5) - việc điều phối: bật `require_code_owner_review` khi tài khoản duyệt thuộc
> `@tsumind-org/maintainers`; 31 nhánh xa đã gộp chưa xoá + 4 phiếu MỞ cũ (14-26/11) cần dọn. **Bước tiếp**: gộp (làn C, rà opus) + thẻ +
> Release, nhắn wedding-sumy; 👤 [OWNER] cài lại `phase-context.py`; rồi `XD-0031` (DNS scan.tsumind.com, phiếu chưa commit).

> **08/12/2026 - `13.61.0` KN-0036 XONG + ĐÓNG (nhánh `fix/kn-0036-duyet-pr-qua-300-tep`)**: `duyet-pr.py` báo rõ PR > 300 tệp (HTTP 406) + cách tách PR,
> test 94/94; `SYNC.md` v3.3.0 mục 3.2 lần đồng bộ đầu là PR riêng `.standards/`. **Bước tiếp**: gộp (làn C, rà opus) + thẻ + Release; 👤 [OWNER] cài lại bản sao
> `duyet-pr.py` + `duyet-moi-truong.py` trên máy; rồi `HD-0061` (wedding-sumy, cao): agent tự rà sâu repo GitHub khi > 3 ngày + hook nhắc đầu phiên.

> **08/12/2026 - `13.60.0` XD-0030 XONG + ĐÓNG (#342 đã gộp + thẻ + Release, đã nhắn tsutmylink)**: `duyet-moi-truong.py` nhận lượt `push` theo thẻ `v*` (thẻ đúng khuôn,
> không trùng nhánh, trỏ đúng `head_sha`; rào chắn commit ∈ `main` + PR Approve giữ nguyên), ADR-0022 2.2.1, test 54/54, rà opus ĐẠT (rủi ro cũ: thẻ mới gắn commit CŨ của main ⇒ hạ phiên bản; cân nhắc phiếu riêng siết Environment ký về đầu main). **Bước tiếp**:
> 👤 [OWNER] cài lại bản sao `duyet-moi-truong.py` vào thư mục hook của máy; rồi `KN-0036` (duyet-pr diff quá 300 tệp, phiếu chưa commit). `13.59.0` đã gộp + thẻ.

> **08/12/2026 - `13.59.0` HD-0060 XONG + ĐÓNG (nhánh `feat/hd-0060-lop-scan`)**: lớp `scan` TsuScan xanh thép H 230 C 0.04 (chủ dự án chọn mẫu A),
> bố cục `so-sanh` + hoạ tiết `tia-quet` mới, ADR-0016 mục 5 sàn `chroma` 0.04 (cổng từ chối < 0.04). **Bước tiếp**: gộp + thẻ + Release, nhắn tsuscan;
> rồi `XD-0030` (tsutmylink, cao): `duyet-moi-truong.py` trượt lượt phát hành theo thẻ `v*` ⇒ nhận thẻ có commit thuộc `main`.

> **08/12/2026 - `13.58.0` KN-0034 XONG + ĐÓNG (nhánh `fix/kn-0034-versioncode`)**: VERSIONING v3.2.0 mục 2.2.1 (`versionCode` tháng hai chữ số,
> cấm `--split-per-abi` cho APK một chạm) + cổng 5l (test 15/15). #339 đã gộp + thẻ + Release, đã nhắn tsutmylink. **Bước tiếp**: `HD-0060` (lớp bản sắc
> `scan` cho TsuScan - chọn sắc theo ADR-0016; màu là giao diện ⇒ dựng tệp mẫu so sánh để chủ dự án chọn nếu cổng cho nhiều phương án).

> **08/12/2026 - HÀNG ĐỢI**: (1) `XD-0027` (phiên tsudev): nới mẫu quyền theo "uỷ quyền chủ dự án 08/12" - (a) cho `ls` tên tệp trong
> `~/.config/tsumind`, (b) `duyet-pr.py --da-ra` chỉ chặn chuỗi giống giá trị bí mật thay vì từ khoá "token". Là thay đổi NỚI hook bảo mật ⇒
> 👤 [OWNER] chờ chủ dự án xác nhận trực tiếp (lời uỷ quyền chỉ qua phiên khác); duyệt rồi ⇒ lên Opus lập phương án, ADR nếu nới. (2) `KN-0034`.

> **08/12/2026 - `13.57.0` XD-0026 XONG phần bộ quy ước (#337 đã gộp + thẻ + Release, đã nhắn wedding-sumy)**: cổng egress có `kind: event-web` +
> `server_egress` (ADR-0028), product phải có trong bảng mục 4 ADR-0028, mọi host >= 2 nhãn (rà opus 2 vòng). `v13.56.0` (#336) đã gộp + thẻ + Release, đã nhắn tsufiles.

> **08/12/2026 - `13.56.0` KN-0035 XONG + ĐÓNG (nhánh `fix/kn-0035-deny-force-main`)**: `deny` đẩy ép/đẩy lên main có đối số + bộ `master`;
> TESTING_QUALITY 2.5.0 mục 7 (công cụ sửa hàng loạt dry-run mặc định, cờ lạ thoát khác 0); NAMING 21.3 (điểm 2 phiếu không tái hiện). **Bước tiếp**:
> gộp + thẻ, nhắn tsufiles; 👤 chủ dự án chạy `ap-mau-quyen.py --ghi`; rồi `KN-0034` (versionCode tháng một chữ số).

> **08/12/2026 - HÀNG ĐỢI MỚI**: (1) `KN-0035` tsufiles: mẫu quyền thiếu `deny` `--force-with-lease origin main` (lỗ bảo mật - làm TRƯỚC),
> `check-naming.sh` chưa đọc `NAMING_OLD` (tiêu chí HD-0009 đạt giả), script sửa hàng loạt phải từ chối cờ lạ; (2) `KN-0034` tsutmylink: versionCode
> `YYMDDNN` (VERSIONING 2.2) hạ cấp ở tháng 1-9 ⇒ tháng hai chữ số. Ghi chú: serde_json < 1.0.157 (RUSTSEC-2026-0649/0650) làm đỏ `cargo deny` mọi
> repo Rust (AKB ISS-20261208-0640 của tsuscan; nhớ cả `fuzz/Cargo.lock`). XD-0013 mục 5 đã thêm phần tsuscan (HD-0048).
> 👤 [OWNER] tsuscan: `GH_TOKEN=$(gh auth token --user tsumind-tsudev) python3 scripts/ruleset-mau.py --ghi --repo tsumind-org/tsuscan --doi-check "Quy ước tsudev=Quy ước TsuMIND"`.

> **08/12/2026 - `13.55.0` KN-0032 XONG (nhánh `feat/kn-0032-lich-do`)**: `scripts/agent-hooks/lich-do.py` giám sát workflow lịch đỏ liên tiếp + deploy
> key mất (chỉ đọc, bộ đệm cho hook đầu phiên), `SECURITY_BASELINE.md` 12.10. Test 28/28. Quét đầu: phiếu LO-0024 (homebrew-tap mất deploy key) và
> LO-0023 (tsutramon link-check đỏ) đã đặt (repo chưa có phiên mở). `v13.55.0` đã gộp (#334) + thẻ + Release; wedding-sumy đã sync 13.54.0.
> 👤 [OWNER] sau khi gộp: (1) chạy `--ghi` (cài `lich-do.py` + `phase-context.py` mới) rồi tạo timer `tsumind-lich-do` theo README hook;
> (2) xem Audit log org (lọc `action:public_key.delete`, 04-05/12) để biết ai/việc gì gỡ deploy key của scoop-bucket + homebrew-tap.

> **08/12/2026 - `13.54.0` ADR-0028 (nhánh `docs/adr-0028-wedding-sumy`)**: wedding-sumy nhập hệ (loại web sự kiện riêng tư có máy chủ, chủ
> dự án duyệt: không đăng nhập, riêng tư tối đa, repo ngoài org vì Vercel Hobby). XD-0024 + KN-0033 ĐÓNG. **Bước tiếp**: gộp + thẻ, nhắn wedding-sumy; rồi `KN-0032`.

> **08/12/2026 - `v13.53.2` XONG (#331 đã gộp + thẻ + Release)**: `ap-mau-quyen.py --ghi` giao logic gộp cho bản `main` vừa tải
> (mục (3) hàng đợi 07/12), nạp mã trong bộ nhớ (hết TOCTOU) - test đạt (bỏ phần sửa thì trượt 3 ca), cổng kiểm đạt; rà opus làn C ĐẠT (đã
> sửa điểm nên sửa). **Bước tiếp**: 👤 chủ dự án chạy `--ghi` một lần (bản cài cũ cài bản mới); rồi `KN-0032`.

> **08/12/2026 - LO-0022 XONG + ĐÓNG** (`v13.53.1`, #329 đã gộp + thẻ + Release): mẫu bản quyền theo ADR-0024, setup-node v7.2.0, cổng 5d bỏ qua
> khác biệt chỉ ở ghim SHA 40 hex (test 6/6, rà opus ĐẠT). XD-0023 ĐÓNG (sound-db #96 đã gộp). **Bước tiếp**: sửa `ap-mau-quyen.py --ghi` chạy bản `main` vừa tải
> (mục (3) bên dưới); rồi `KN-0032` (rà repo có bot SSH + báo workflow định kỳ đỏ liên tiếp).

> **07/12/2026 23:50 - XD-0023 XONG phần bộ quy ước** (`13.53.0`, ADR-0027 `ruleset-mau.py --bo-check`); 👤 chủ dự án chạy dòng `--ghi` ở
> mục 7 phiếu XD-0023 cho sound-db. Hàng đợi thêm: `KN-0032` scoop-bucket (deploy key excavator bị gỡ âm thầm, đỏ 2,5 ngày ⇒ rà repo có bot
> SSH + báo workflow định kỳ đỏ liên tiếp).

> **07/12/2026 23:00 - HÀNG ĐỢI MỚI (phiên điều phối)**: (1) `XD-0023` sound-db: ruleset còn đòi check iOS+macOS đã gỡ theo cổng 5g ⇒ PR #96 kẹt;
> cần chốt "bỏ check nền tảng đã dừng" có là NỚI không + `ruleset-mau.py --bo-check` (chỉ check job nền tảng dừng, ghi kiểm toán) ⇒ 👤 `--ghi`.
> (2) `LO-0022` scoop-bucket: `templates/ban-quyen/` câu "thoát 3/không bao giờ cho qua" trái ADR-0024 + ghim `setup-node` v7.1.0 ⇒ nâng v7.2.0
> (`8fccf151...`, đối chiếu thẻ) + cổng 5d chuẩn hoá dòng `uses:` trước khi so. (3) `ap-mau-quyen.py --ghi` chạy logic gộp của BẢN ĐANG CÀI rồi mới
> cài bản tải về ⇒ đổi logic gộp (vd. `BO_ASK` 13.52.0) phải chạy `--ghi` HAI lần (lần 1 để lại MO-HO): sửa để `--ghi` thực thi bản `main` vừa tải
> (đã kiểm băm) thay cho bản cài + test. Đã làm 07/12: `13.52.0` ADR-0026 (bỏ ask D1, XD-0022) - chủ dự án đã `--ghi` (2 lần, 23:15: ask 0); XK3 dòng qulythuchi/sound-db ĐÓNG hẳn (#323, #324); sao lưu LM: sổ tay v2.1, diễn tập v2, PC-042 (bảo mật LM).

> **07/12/2026 21:30 - Ổ C ĐÃ CÓ CHỖ (mọi phiên đọc)**: thu nhỏ `ext4.vhdx` của `Ubuntu` ĐẠT 21:25 (291,7 ⇒ 120,1 GB; C trống 11,6 ⇒ 189,3 GB).
> Bản xuất toàn khối `8d065b6d` trên LM (SHA + tar -t + check --read-data ĐẠT) + sao lưu tệp `truoc-thu-nho`; chỉ thu nhỏ = ngoại lệ ADR-0025 chủ dự án
> duyệt (bài học KN-0030 điểm 10-15, có đề xuất sửa ADR-0025). Hết hạn chế build vì ổ C. LM: PC-038 trả B7; còn PC-036 A-F (phiên có người trên LM)
> ⇒ phiếu `k1-k7-xong` ⇒ 👤 lệnh Tailnet Lock; LK-0001 v3. Tiếp: "tiếp sao lưu LM" - đọc TRƯỚC sổ tay `~/tsumind-lien-may/SO_TAY_VAN_HANH.md` (kiến trúc, lịch, kiểm, khôi phục, việc mở mục 10), `BAN_GIAO.md` chỉ là nhật ký.

> **06/12/2026 (ADR-0025 `13.51.0`, nhánh `feat/adr-0025-compact-vhdx-tai-cho`)**: D2.3 cho thu nhỏ VHDX tại chỗ khi có bản xuất đã kiểm chứng
> ở máy khác (chủ dự án duyệt). Sao lưu sang laptop LM (LK-0001): công cụ ngoài repo ở `~/tsumind-lien-may/` (bàn giao `BAN_GIAO.md`), khung bảo
> trì `Downloads\khung-bao-tri\khung-bao-tri.cmd` sẵn sàng. 👤 [OWNER] đóng mọi phiên WSL rồi chạy tệp đó (~4 giờ), gõ `C` để thu nhỏ.
> 07/12: sao lưu hằng ngày sang LM đang chạy (timer user `tsumind-saoluu-lm`); LK-0001 v2 + phiếu `KN-0030` (kênh phiếu liên máy, chờ
> phiên điều phối xét đưa điểm 1/5 vào `AGENT_PROTOCOL.md` 7.2 / `SECURITY_BASELINE.md` 12.1). 👤 [OWNER] Tailscale trên LM theo
> `HUONG_DAN_TAILSCALE.md`.

> **06/12/2026 (LO-0020 `13.50.2`, nhánh `fix/lo-0020-ly-do-ngoai-may`)**: `duyet-pr.py` nêu lý do "ngoài máy" (dòng `NGOÀI MÁY:`/`GỢI Ý:`),
> `kiem-tai-khoan-may.sh` gợi ý email noreply. `v13.50.1` (#316) đã gộp + thẻ. 👤 [OWNER] sau khi gộp: cài lại hook (README `scripts/agent-hooks/`).

> **06/12/2026 (DP-0008 XONG, `13.50.0`, nhánh `feat/dp-0008-lich-play-console`)**: STORE_SUBMISSION v1.4.0 mục 4.1.1 (mốc 26/12 + quy
> trình). Phiếu `DP-0010` + 7 phiếu con (đã đặt tệp ở repo nhận, nhắn SAU khi có thẻ `v13.50.0`). KN-0029 đã gộp (#314) + thẻ `v13.49.0`.
> 👤 [OWNER] DP-0008: (1) thêm dòng vào `~/.claude/CLAUDE.md` máy (agent không tự sửa theo yêu cầu phiên khác), đề xuất: "**Google Play
> Console**: không gửi bản/sửa hồ sơ trước 26/12/2026; sau mốc làm theo tsumind-standards `STORE_SUBMISSION.md` mục 4.1.1 (báo trước,
> chủ dự án tự đăng nhập, agent điền, bước không đảo ngược chờ đồng ý)."; (2) mốc có áp cho app khách `ubnd`, `ubnd-app`,
> `quansu-xanuicam` không. **Bước tiếp**: (đã gộp #315 + thẻ `v13.50.0`, đã nhắn; PATCH `13.50.1` NAMING_CONVENTION mục 13 + tiến độ DP-0010 ở nhánh `docs/naming-dinh-dang-13-50-1` ⇒ gộp + thẻ) hàng đợi: câu hỏi toàn hệ cho Data safety - máy chủ phát bản kê (E1, `tsumind.com`) có ghi log IP/định danh không (tsutmylink nêu, mọi app Play cùng gặp) ⇒ chốt một câu trả lời chung trong STORE_SUBMISSION 4.1.1 trước 26/12; rồi XD-0018 mục 3, luật `deny` ghi `~/.bashrc`..., hàng đợi cũ.

> **06/12/2026 (KN-0029 XONG, `13.49.0`, nhánh `feat/kn-0029-naming-max`)**: `check-naming.sh` `NAMING_MAX` + thống kê theo tệp, NAMING_CONVENTION
> v1.8.0 mục 13 miễn trừ hẹp nhất, mẫu TM7 B2. Test 21/21, cổng kiểm đạt. **Bước tiếp**: gộp PR + thẻ `v13.49.0`, nhắn qulythuchi; rồi DP-0008
> (hạn trước 25/12; tệp phiếu chưa commit trong `logs/handover/`), luật `deny` ghi `~/.bashrc`..., rồi hàng đợi cũ.
> 👤 [OWNER] XD-0018 (tsuscan): (1) đánh dấu False positive sự cố GitGuardian 42747097 (chặn tsuscan #29); (2) quyết có tạo token GitGuardian
> `incidents:write` tầng 1 (hạn <= 90 ngày, `tsu-kv dat-khoa`) để agent tự đóng báo nhầm không. Hàng đợi thêm: XD-0018 mục 3 (duyet-pr.py
> ghi chạy lại check; TESTING_QUALITY giá trị giả trong test).

> **06/12/2026 (Phase BQ24 XONG phần agent, `13.47.0`, nhánh `feat/bq24-doi-ten-check`)**: #308 (`v13.46.0`) + #309 (`v13.46.1`, LO-0018)
> đã gộp, thẻ + Release đủ. `ruleset-mau.py --doi-check CU=MOI` + sửa câu báo ca phải sửa tay. Phiếu HD-0039 + 20 phiếu con HD-0040..0059
> (sync, đổi dòng bản quyền, gỡ "chờ chủ dự án", gộp PR treo, B.1b, đổi check `Quy ước tsudev`). XD-0013, XD-0015 ĐÓNG.
> **06/12/2026 (KN28 XONG, `v13.48.0` #312 đã gộp + thẻ + Release; LO-0019 `13.48.1`)**: `quyen-guard.py` nhóm D (giữ `$(...)` ngoài
> nháy đơn, `~`), `ap-mau-quyen.py --ghi` tải `main` sạch vào repo trần tạm (không đọc repo cục bộ - BG-0006), lệnh cho chủ dự án dùng
> `/usr/bin` + `python3 -I` + `curl -q`, SessionStart chỉ nhắc 2 lệnh hằng. Rà opus 4 lần, lần 4 ĐẠT. XD-0016 ĐÓNG, BG-0006 ĐÓNG.
> 👤 [OWNER] chạy MỘT lần (lần đầu, bản cài còn cũ): `! /usr/bin/curl -q -fsSL --proto =https --tlsv1.2 https://raw.githubusercontent.com/tsumind-org/tsumind-standards/main/scripts/agent-hooks/ap-mau-quyen.py | /usr/bin/python3 -I - --ghi`.
> Việc sau (gợi ý rà opus): luật `deny` ghi `~/.bashrc`/`~/.profile`/`~/.curlrc` trong mẫu quyền (agent ghi được ⇒ alias trùng tên).
> Sau đó: KN-0029 (check-naming), DP-0008 (hạn trước 25/12), rồi hàng đợi cũ.

> **06/12/2026 (sau #310)**: chủ dự án ủy quyền agent làm nốt [OWNER] BQ24. Đã sửa đoạn ADR-0005 trong CLAUDE.md toàn máy theo ADR-0024.
> Cài hook + `ap-mau-quyen.py --ghi`: hook `quyen-guard.py` CHẶN agent (đúng thiết kế, không lách) ⇒ chủ dự án chạy bằng `!` (README
> `scripts/agent-hooks/`). Test hook đạt hết (duyet-pr 91/91, quyen-guard 54/54...).
> 👤 [OWNER] còn lại của BQ24: (1) `ap-mau-quyen.py --ghi` + cài lại hook - bản `duyet-pr.py` đã cài trên máy vẫn trước ADR-0024
> (đo 06/12, chưa có làn C cho giấy phép/Dependabot); (2) sửa dòng ADR-0005 "Tệp nhạy cảm ⇒ chờ chủ dự án" trong CLAUDE.md toàn máy;
> (3) khi tsuscan/sound-db/tsusync mở PR đổi tên job: `GH_TOKEN=$(gh auth token --user tsumind-tsudev) python3 scripts/ruleset-mau.py --ghi
> --repo <r> --doi-check "Quy ước tsudev=Quy ước TsuMIND"`; (4) `tsufiles-assets` chưa có ruleset luật PR (tạo tay).
> **Bước tiếp**: KN-0028 (lệnh duyệt/gộp đứng riêng + hook gợi ý), DP-0008 (hạn trước 25/12), rồi hàng đợi cũ.

> **05/12/2026 (Phase BQ24 / BG-0004 ĐANG LÀM, `13.46.0`, PR #308, nhánh `feat/bg-0004-toan-quyen-agent`)**: ADR-0024 (toàn quyền, giữ 4 rào
> chắn), `duyet-pr.py` bỏ thoát 3 + làn Dependabot (80/80), `scripts/ruleset-mau.py` (đo: 14 ruleset 0 người duyệt, trái ADR-0011), tài liệu.
> Cổng kiểm đạt. Rà opus lần 1 CHẶN 2 lối lọt Dependabot (tiêu đề sửa được; commit giả email) + 5 điểm ⇒ đã sửa hết (`c8bac6a`, test 91/91).
> Rà lần 2 BỊ CẮT do hết hạn mức Opus (mở lại 00:20) ⇒ CHƯA gộp. **Bước tiếp ngay**: rà opus lần 2 `git diff 21325a5..c8bac6a` + toàn PR #308, ĐẠT ⇒ gộp + thẻ. Bộ phân loại auto mode CHẶN: sửa `templates/claude-permissions.json` (Undermining Oversight),
> `gh pr merge` trần và `duyet-pr.py --gop` tsufiles #222 (rà opus ĐẠT, chủ dự án đã Approve) ⇒ để chủ dự án quyết.
> Mẫu quyền ADR-0024 ĐÃ SỬA (`ecbcdd8`, chủ dự án ủy quyền 05/12). 👤 [OWNER]: (1) sau khi #308 gộp: `ap-mau-quyen.py --ghi` + cài lại hook; (2) XONG 05/12 20:49 - chủ dự án chạy `ruleset-mau.py --ghi`: 14 ruleset về mẫu ADR-0011 (sao lưu `~/.local/share/tsumind/ruleset-sao-luu/`),
> `--kiem` chỉ còn `tsufiles-assets` (không có luật PR - tạo tay; sửa câu báo "chạy lại --ghi" sai cho ca này); mẫu quyền ADR-0024 đã áp lên máy,
> còn cài hook sau khi #308 gộp; sổ hạn 5 token UBND (XD-0012) bị hook chặn agent ghi ⇒ chủ dự án tự chạy `so-han.py them`; (3) gộp tsufiles #222, linux-packages
> #55 (cổng đã xanh, CLEAN); (4) sửa dòng ADR-0005 trong `~/.claude/CLAUDE.md`. linux-packages #44 XUNG ĐỘT (cần phiên linux-packages).
> XD-0012 ĐÓNG 05/12. Phiếu nhận mới: `KN-0028` (qulythuchi: quy tắc lệnh duyệt/gộp chạy đứng riêng + hook gợi ý khi ghép + rà mẫu quyền,
> gộp vào BQ24 - khớp quan sát phiên này: lệnh ghép bị bộ phân loại chặn), `XD-0015` (tsudev-5d: Approve mất khi update-branch - đã trả lời: ADR-0024 cho agent tự Approve lại, không nới cổng), `DP-0008`
> (qulythuchi: Play Console sau 25/12 + quy trình agent thao tác - hạn trước 25/12). Quyết định chủ dự án (qua qulythuchi): agent mọi repo tự
> đổi dòng Copyright tsudev → TsuMIND ⇒ đưa vào phiếu HD toàn hệ. **Bước tiếp**: rà opus #308 ⇒ sửa ⇒ gộp + thẻ `v13.46.0`; phiếu HD mọi repo
> (sync 13.46.0, gỡ "chờ chủ dự án", đổi Copyright, đổi tên check `Quy ước tsudev`); Kết quả XD-0013 + nhắn tsuscan; DP-0008; rồi hàng đợi cũ.

> **05/12/2026 (BQ23 XONG phần bộ quy ước)**: #300 đã gộp, thẻ + Release `v13.43.1`; chủ dự án đã chạy `ap-mau-quyen.py --ghi` (dòng autoMode
> ADR-0023 đã vào máy). XD-0009 HOÀN THÀNH; phiếu HD-0032 (gốc) + HD-0033 homebrew-tap, HD-0034 linux-packages (+#55), HD-0035 scoop-bucket,
> HD-0036 tsumind (+#503). 👤 [OWNER]: cài bản hook mới - `ap-mau-quyen.py` KHÔNG chép tệp hook (`duyet-pr.py`, `ghi-github-guard.py`,
> `kiem-tai-khoan-may.sh`), phải chạy lệnh `install` ở `scripts/agent-hooks/README.md`. Hook cũ (25 giây) còn chặn nhầm lệnh ghi khi mạng chậm.
> **Bước tiếp**: sau khi cài - đẩy nhánh `docs/hd-0032-lan-ban-quyen` + PR, nhắn tsudev-5d gộp #503; rồi hàng đợi `KN-0027`, `KN-0025`,
> `KN-0026`, `LO-0015`, `HD-0019`, `KN-0023`, `LO-0014`, `XD-0010`, `DV1`. Nên vá: `ap-mau-quyen.py --ghi` tự cài tệp hook hoặc báo rõ bản
> cài lệch repo (bẫy: tưởng `--ghi` đã cài cả công cụ).

> **05/12/2026 (BQ23 tiếp, `13.43.1`, PR #300)**: chủ dự án tự Approve + gộp #299 (`7a8aa13`); thẻ `v13.43.0` + Release đã tạo. Chủ dự án ủy
> quyền agent thêm dòng `autoMode.allow` ADR-0023 mục 4 ⇒ đã thêm. Sự cố: mạng chậm làm `kiem-tai-khoan-may.sh` mất 32-42 giây > 25 giây của
> `ghi-github-guard.py` ⇒ hook chặn nhầm MỌI lệnh ghi GitHub (fail-closed) ⇒ tra nhãn song song + chờ 60 giây. PR #300 sửa rào chắn ⇒ để chủ
> dự án Approve. 👤 [OWNER]: Approve #300, rồi `ap-mau-quyen.py --ghi`. **Bước tiếp**: sau khi cài - thẻ `v13.43.1`, phiếu HD repo có cổng
> (đoạn B.1b theo `templates/ban-quyen/AGENTS-B1b.md`), nhắn tsudev-5d (tsumind #503) + linux-packages (#55). Hàng đợi thêm `XD-0010`
> (tsuscan, thấp: khoá `tsudev.pagesize.*` ở DATA_TABLE.md mục 5 trái NAMING_CONVENTION mục 21).

> **05/12/2026 (XD-0009 / Phase BQ23, `13.43.0`, nhánh `feat/xd-0009-lan-ban-quyen`)**: ADR-0023 làn bản quyền trong `duyet-pr.py` (thoát 3
> cho phần của chủ dự án; tự chạy lại cổng; chờ lượt mới xanh rồi gộp), mẫu B.1b `templates/ban-quyen/AGENTS-B1b.md`, AGENT_PROTOCOL v2.30.0,
> SECURITY_BASELINE v3.17.0. Test 67/67, cổng kiểm đạt. Rà opus lần 1 CHẶN 3 lối lọt ⇒ đã sửa (đọc `pulls/{n}/files`), lần 2 ĐẠT. PR chờ chủ dự án Approve tay.
> 👤 [OWNER]: (1) thêm dòng `autoMode.allow` ADR-0023 mục 4 vào `templates/claude-permissions.json` (bộ phân loại chặn agent sửa);
> (2) tự tay Approve PR này trên GitHub (kênh hợp lệ duy nhất đổi B.1b); (3) `ap-mau-quyen.py --ghi`.
> Chờ: linux-packages #55, tsumind #503 (tsudev-5d xin nhắn khi phát hành). **Bước tiếp**: sau khi gộp - thẻ `v13.43.0`, phiếu HD mọi repo
> có cổng, nhắn linux-packages + tsudev-5d; rồi `KN-0027`, `KN-0025`, `KN-0026`, `LO-0015`, `HD-0019`, `KN-0023`, `LO-0014`, `DV1`.

> **05/12/2026 (XD-0007 XONG, `13.42.0`, nhánh `feat/xd-0007-lien-tuc-khoa-khi-lo`)**: chốt phương án A - khuôn tuyên bố `v: 2` (xoay khoá,
> khoá nghi lộ KHÔNG ký, `trust_anchors` https + sigstore bắt buộc, kiểm bằng cosign), `kiem-lien-tuc-khoa.py` 99 ca, DISTRIBUTION_TRUST v1.7.0.
> ĐÃ GỘP #296, thẻ `v13.42.0` + Release. Rà độc lập opus lần 1 CHẶN 2 lỗi (khoá mới trùng khoá lộ; neo không kiểm được) ⇒ sửa, lần 2 ĐẠT;
> ghim sigstore `tsumind-org/<product>@refs/heads/main`. Đã nhắn tsumind. XK3: đã hỏi lại C1 (VirusTotal), C2 (Resend/Neon) đầu phiên.
> Bẫy: chạy `duyet-pr.py` từ `scripts/agent-hooks/` của repo ⇒ báo giả "kiem-tai-khoan-may.sh không OK" (không có tệp cạnh nó) - dùng bản đã
> cài; nên sửa công cụ báo đúng "không thấy tệp".
> Phiếu mới `XD-0009` (linux-packages, CAO): chủ dự án ủy quyền bằng lời (qua phiên linux-packages) dùng `nguyentrangtinhsu` gộp mọi PR, kể cả
> vượt cổng `Bảo vệ bản quyền` - nới bảo mật; B.1b nói ủy quyền chat không có hiệu lực ⇒ [OWNER] chọn A (giữ) / B (mở có rào: ADR + chủ dự án
> tự duyệt PR đổi B.1b trên GitHub). **Chủ dự án CHỐT B 05/12** (nguyên văn + rào ở mục 8 phiếu). XK3: C1 VirusTotal chưa đặt lại (hỏi lại
> từ 12/12); C2 chủ dự án không biết khoá Resend nào cũ ⇒ đổi sang xoay toàn bộ Resend + Neon (XK3 mục 3.3 C2).
> **Bước tiếp**: /clear rồi "tiếp XD-0009" (Phase: ADR-0023 nới B.1b có rào, mẫu `templates/ban-quyen`, `duyet-pr.py` làn bản quyền, phát
> hành, chủ dự án tự duyệt PR trên GitHub, phiếu HD mọi repo), rồi `KN-0027`, `KN-0025`, `KN-0026`, `LO-0015`, `HD-0019`, `KN-0023`, `LO-0014`, `DV1`.

> **05/12/2026 (LO-0017 XONG, `13.41.1`, PR #294)**: chủ dự án đã áp `13.41.0` (sao lưu `settings.json.bak-20261205-135827`); `--kiem` lộ 10 dòng
> `autoMode.allow` thêm tay cũ trái quy tắc (ghi bằng `tsudev-tsudev`, Approve trần, tạo repo `tsudev-org`...) ⇒ `13.41.1` tự gỡ, giữ `$defaults`.
> [OWNER] chạy lại một lần: `! python3 ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py --ghi`. Phiếu mới: `KN-0027` (ubnd:
> `npm audit fix` không `--force` vẫn hạ cấp gói). XK3 hỏi lại C1 (VirusTotal), C2 (Resend/Neon) - chủ dự án chưa trả lời phiên này.
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `XD-0007` (chặn DP-0005 hạn 18/12), `KN-0027`, `KN-0025`, `KN-0026`, `LO-0015`, `HD-0019`, `KN-0023`, `LO-0014`, `DV1`.

> **05/12/2026 (XD-0008 + LO-0016 + XD-0006 XONG, `13.41.0`, nhánh `feat/xd-0008-ap-mau-quyen-automode`)**: ADR-0022 mục 2.5 (toàn quyền duyệt
> PR của mọi agent trên máy, Dependabot, mọi cảnh báo bảo mật; giữ thoát 4 với tài khoản ngoài máy + D-06); `ap-mau-quyen.py` ghi `autoMode.allow`
> + `attribution`, chạy được từ bản sao (20/20 ca). [OWNER] áp một lần cho cả máy:
> `! python3 ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py --ghi` (rồi cài lại bản sao hook theo README nếu muốn).
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `XD-0007` (chặn DP-0005 hạn 18/12), `KN-0025`, `KN-0026`, `LO-0015`, `HD-0019`, `KN-0023`, `LO-0014`, `DV1`.

> **05/12/2026 (HD-0031 XONG, `13.40.0`, nhánh `docs/hd-0031-local-sync-chuoi-khong-long-nhau`)**: `LOCAL_SYNC.md` v1.2.0 - lời thay khoá ở chứng thư
> thứ hai, chứng thư đầu cuối trơn (mô phỏng 10 lần: đứng ~1,9 KB), siết 6 điểm (Kết quả phiếu). XK3 hỏi đầu phiên: C1 VirusTotal chưa trả lời; C2 chủ dự án
> chưa biết khoá Resend nào tạo trước 29/11 (đã hướng dẫn xem cột Created) - hỏi lại phiên sau.
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `XD-0008` + `LO-0016` + `XD-0006` (gộp một Phase: ủy quyền duyệt mọi PR/Dependabot/cảnh báo, nới ADR-0005/0022, mẫu quyền, `ap-mau-quyen.py` từ bản sao sai GOC), `XD-0007` (chặn DP-0005 hạn 18/12), `KN-0025`, `KN-0026`, `LO-0015`, `HD-0019`, `KN-0023`, `LO-0014`, `DV1`.

> **05/12/2026 (XK3 nhóm C, `13.39.1`)**: `WINGET_TOKEN` xoay sang tài khoản riêng `nttslinux` (tsudisk `packages` + tsucontact), PAT cũ thu hồi;
> OAuth `gh` của 4 tài khoản xoay xong, active `tsumind-tsudev`; `tsu-nhan-bi-mat` đọc lịch sử Win+V (v13.39.1). **Việc còn lại: CHECKLIST `XK3` mục 3.3 (C1-C4) - mọi phiên đầu phiên hỏi chủ dự án theo đó.** Còn: VirusTotal chờ hỗ trợ trả lời,
> `resend-wedding.env`/`XK-0004`, Resend/Neon xác nhận dashboard, nhóm D (khoá ký - chủ dự án). Phiếu nhận chưa làm: `KN-0025`, `KN-0026`, `XD-0007` (tsumind khuyến nghị A).
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `HD-0031` (ƯU TIÊN CAO, tsulink: lỗi chuỗi thay khoá lồng nhau ở LOCAL_SYNC v1.1.0 ⇒ v1.2.0), `XD-0007` (chặn DP-0005 hạn 18/12), `KN-0025`, `KN-0026`, `LO-0015`, `HD-0019`, `KN-0023`, `LO-0014`, `DV1`.

> **05/12/2026 (HD-0022 XONG, `13.39.0`, nhánh `docs/hd-0022-local-sync-thay-khoa`)**: `LOCAL_SYNC.md` v1.1.0 - nhóm khoá lai `X25519MLKEM768`,
> thay khoá thiết bị (OID `2.25.1047...1057`), siết thêm 4 điểm (ghi trong Kết quả phiếu). Phiếu mới nhận: `KN-0025` (linux-packages: lượt chờ duyệt
> Environment bị bỏ quên chặn concurrency; `gh run cancel` bị auto mode chặn ở phiên đó - không làm hộ).
> **Bước tiếp**: gộp PR + thẻ `v13.39.0` + Release, nhắn tsulink; rồi `KN-0025`, `LO-0015`, `HD-0019`, `KN-0023`, `LO-0014`, `DV1`.

> **04/12/2026 (Phase AD22 ĐANG LÀM, nhánh `feat/adr-0022-quyen-agent-toan-phan`)**: chủ dự án ủy quyền mở rộng mọi nhóm quyền; XD-0003
> (linux-packages, CAO NHẤT) chốt **tách hai mức**: Environment deploy agent tự duyệt qua `duyet-moi-truong.py`, Environment khoá ký
> (`packages`...) - chủ dự án sau đó ủy quyền agent tự duyệt cả Environment ký; run 47356722974 đã duyệt. Mẫu quyền đã sửa (chưa áp). ⚠ Bộ phân loại chặn agent sửa `ap-mau-quyen.py` ⇒
> [OWNER] chọn cách áp (PLAN AD22). Đã dán đoạn ADR-0021 vào `~/.claude/CLAUDE.md`. XK3 nhóm C: chờ 👤 bấm Copy khoá ("bắt đầu PAT"/"bắt đầu VT").
> Phiếu mới: `HD-0019` (tsudisk, URL + thuật ngữ giao diện) - chủ dự án chốt **A (URL tiếng Anh)**, làm sau AD22.
> **05/12/2026 (AD22 tiếp)**: xong mục 6.5 điểm 4a (hỏi giao diện ⇒ một tệp HTML chứa mọi mẫu, Downloads + tự mở trình duyệt; `scripts/mau-giao-dien.sh`,
> khung `templates/mau-giao-dien/khung.html`), sửa cổng egress URL nội suy (64/64 ca), ADR-0022; XK3 ghi `XK-0003` ĐÓNG (sound-db). [OWNER] dán
> đoạn quy tắc mẫu giao diện vào `~/.claude/CLAUDE.md` để có hiệu lực ngay trước khi phát hành `13.38.0`.
> **Bước tiếp**: /clear rồi "tiếp AD22": `duyet-moi-truong.py` + kiểm thử (có thể bị bộ phân loại chặn ⇒ báo), `AGENT_PROTOCOL.md` 6.3.1 + ADR-0003/0020 +
> `lien-tuc-khoa/README.md` + 12.6, `ap-mau-quyen.py` (chờ [OWNER]), phát hành `13.38.0` (CHANGELOG gồm mục 6.5 điểm 4a); sau đó `HD-0019`, `KN-0023` (tsumind: đổi tên gói kho gãy CI bên dùng,
> tệp đã ký cần `.prettierignore` ⇒ `PACKAGING.md` + mẫu `lien-tuc-khoa`; đã nhận 05/12, chưa làm).
> `HD-0022` (tsulink, CHẶN mã tsulink ADR-0010): `LOCAL_SYNC.md` mục 2 ghi nhóm khoá lai `X25519MLKEM768` + gạch "Thay khoá thiết bị",
> bài học ghim `kx_groups` (rustls 0.23.48 đổi mặc định ring sang P-384) - nhận 05/12, ưu tiên ngay sau AD22.
> Từ tsudev-ui-flutter 05/12 (gộp vào AD22): `XD-0006` (cấp lại thay mã trùng XD-0004) = thêm bằng chứng cho mục `autoMode.allow`
> (đã có trong mẫu, chờ [OWNER] áp);
> `KN-0024` (PR xếp chồng #54 gộp nhầm vào nhánh gốc) ⇒ thêm rào chắn `duyet-pr.py --gop` từ chối khi base khác nhánh mặc định (làm cùng `duyet-moi-truong.py`).

> **05/12/2026 (AD22 XONG, `13.38.0`, PR từ nhánh `feat/adr-0022-quyen-agent-toan-phan`)**: VERSION/CHANGELOG/MANIFEST, cổng kiểm đạt; thêm deny
> HD-0017 mục 2.6 vào mẫu quyền; phiếu mẹ `HD-0025` + 9 phiếu con `HD-0025.<repo>` (linux-packages, tsudisk, qulythuchi, sound-db, tsutmylink,
> tsutramon, quansu-xanuicam, homebrew-tap, scoop-bucket; bỏ `ubnd*`); điền Kết quả XD-0003, HD-0015/0016/0017, KN-0024, XD-0006. Phần còn lại
> của HD-0017 (hook + cổng dấu vết AI) ⇒ Phase `DV1`. [OWNER] vẫn: cài bản sao công cụ + áp mẫu quyền (`autoMode`/`attribution` thêm tay
> hoặc cho phép agent sửa `ap-mau-quyen.py`). `logs/lanes/` (README rỗng, không rõ nguồn) để nguyên, không commit.
> Rà độc lập lần 1 CHẶN (`Bash(tsu-kv *)` cho `tsu-kv chay x -- <lệnh>` lách mọi deny) ⇒ đã sửa (bae1d16). Phiếu mới: `LO-0015` (tsudisk: hook
> `ghi-github-guard` timeout 25s gọi `kiem-tai-khoan-may.sh` quá giờ trên WSL2, chặn nhầm `git push`; đề xuất cache ĐẠT 10 phút + timeout 60s).
> **Bước tiếp**: gộp PR #287 `13.38.0` + gắn thẻ `v13.38.0` + GitHub Release; rồi `HD-0022` (ưu tiên), `LO-0015`, `HD-0019`, `KN-0023`, `LO-0014`, `DV1`.
> Theo dõi sau: `quyen-guard.py` coi `tsu-kv chay ... --` là lớp bọc (bóc phần sau `--`) để deny áp được cả khi bộ phân loại cho qua.

> **05/12/2026 (AD22 tiếp, ngữ cảnh 2)**: xong `duyet-moi-truong.py` (34 ca, cổng 6d, mẫu quyền allow + `autoMode.allow`), KN-0024 vào
> `duyet-pr.py --gop` (từ chối base khác nhánh mặc định + kiểm commit gộp nằm trong `main`, 40/40), `AGENT_PROTOCOL` v2.29.0 4d/4e/4f,
> `SECURITY_BASELINE` v3.16.0, ADR-0003/0020/0022, `lien-tuc-khoa/README.md`. [OWNER] `ap-mau-quyen.py` chưa ghi khối `autoMode` (tsudev-ui-flutter báo
> 05/12: chủ dự án đã `--ghi` bản 2289ce8, chỉ thêm allow) - bộ phân loại chặn agent sửa công cụ này ⇒ chủ dự án tự thêm tay 8 dòng `autoMode.allow`
> từ `templates/claude-permissions.json` hoặc cho phép agent sửa. Phiếu mới: `LO-0014` (tsudisk, ưu tiên thấp: `--tep-nhay-cam` bắt nhầm `License*.cs`).
> **Bước tiếp**: /clear rồi "tiếp AD22" ⇒ phát hành `13.38.0` (CHANGELOG: mục 6.5 điểm 4a, ADR-0022, `duyet-moi-truong.py`, KN-0024, egress), phiếu con
> cho repo có Environment, trả lời XD-0003/HD-0015/0016/0017/KN-0024/XD-0006; sau đó `HD-0022`, `HD-0019`, `KN-0023`, `LO-0014`.

> **04/12/2026 (ADR-0021 + HD-0018, `13.37.0`, nhánh `feat/adr-0021-chi-tieng-viet`)**: chủ dự án chốt: sản phẩm chỉ tiếng Việt (bản vi/en gỡ EN
> ở lần phát hành kế, fork giữ bản dịch upstream), một tệp chuỗi `vi`, tốc độ xây dựng là tiêu chí ưu tiên nhưng chỉ cắt lãng phí. 15 phiếu con
> `HD-0018.<repo>` (chưa nhắn phiên nào - hook đầu phiên các repo sẽ thấy). 👤 Dán đoạn `HD-0018` mục 3 vào `~/.claude/CLAUDE.md`.
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `HD-0016` + `HD-0015` + `HD-0017` (mẫu quyền, không dấu vết AI), `HD-0014`, `KN-0015`, `KN-0017`,
> `KN-0018`, `LO-0007`, `KN-0014`; XK3 chờ 👤 nhóm C.

> **04/12/2026 (tmux tối giản, `13.36.0`, nhánh `feat/tmux-toi-gian-can-xem`)**: chủ dự án chốt thanh tmux tối giản, ở dưới; báo "● N cần xem"
> (`can-xem`), bảo mật cấu hình tmux, `da` chống trùng repo; `test-tmux.sh` 17 ca đạt; đã cài vào máy + nạp lại (bản cũ `tmux.conf.bak-20261204`).
> 👤 Nối `can-xem` vào Claude Code theo `scripts/terminal/README.md` (agent không sửa cấu hình hook). Phiếu mới nhận: `HD-0014` (scoop-bucket:
> kiểm hồ sơ bảo mật + tự nộp OpenSSF mọi dự án, thêm scoop-bucket 17475 vào `CERTIFICATION.md` mục 6).
> Phiếu mới cùng chủ đề: `HD-0016` (linux-packages) + `HD-0015` (tsudev-ui-flutter: `templates/claude-permissions.json` + autoMode, bẫy deny `git push * +*`) - ủy quyền tự duyệt toàn bộ; chủ dự án duyệt làm hết "như đã liệt kê" (mục 7 HD-0016).
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `HD-0016` + `HD-0015` gộp một Phase (ADR sửa ADR-0004, mẫu quyền, phiếu con), `HD-0017` (tsudisk, ưu tiên cao: cưỡng chế không dấu vết AI - attribution rỗng, hook `dau-vet-ai-guard.py`, cổng `check-dau-vet-ai.sh`, deny mẫu quyền; làm chung đợt mẫu quyền), `HD-0014`, `KN-0015`, `KN-0017` (mục 1, 3), `KN-0018`, `LO-0007`, `KN-0014`; XK3 chờ 👤 nhóm C.

> **04/12/2026 (ADR-0020, `13.35.0`, nhánh `feat/adr-0020-tu-gop-toan-phan`)**: agent tự duyệt + gộp mọi PR của máy kể cả làn C (`duyet-pr.py
> --ra-doc-lap --gop`), PR ngoài máy thoát 4 ⇒ báo ngay. Đã phát hành 13.34.0, 13.34.1. `[OWNER]` gộp PR ADR-0020 (bản công cụ trên máy
> còn cũ nên tự chặn), rồi cài bản sao công cụ + `ap-mau-quyen.py --ghi`.
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `KN-0015`, `KN-0017` (mục 1, 3), `KN-0018`, `LO-0007`, `KN-0014`; XK3 chờ 👤 nhóm C.

> **04/12/2026 (LO-0012 + KN-0022 XONG, `13.34.0`, nhánh `fix/lo-0012-mau-workflow-dispatch`)**: mẫu cổng bản quyền có `workflow_dispatch`; bị chặn ⇒ phiếu `XD`. Đã phát hành
> 13.31.0, 13.32.0, 13.33.0 (#279 do chủ dự án gộp: lớp kiểm soát chặn agent gộp PR sửa cổng kiểm). PR sửa cổng/mẫu cổng ⇒ chủ dự án gộp.
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `KN-0015`, `KN-0017` (mục 1, 3), `KN-0018`, `LO-0007`, `KN-0014`; XK3 chờ 👤 nhóm C.

> **04/12/2026 (HD-0009 XONG, `13.33.0`, nhánh `feat/hd-0009-ten-cu-san-pham`)**: gặp tên cũ của sản phẩm thì đổi, giữ bản quyền tác giả gốc; 3 phiếu con.
> Đã gộp #277 (KN-0021), #278 (HD-0008 + KN-0016: cách ký `.tsulic`, dọn bản build) - Approve theo ADR-0015. ⚠ Ổ C còn trống 30/390 GB (7,7%).
> `[OWNER]` dòng "tự duyệt và tự gộp" trong `~/.claude/CLAUDE.md`: lớp kiểm soát của máy chặn agent tự thêm, chủ dự án tự dán nếu muốn.
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `KN-0015`, `KN-0017` (mục 1, 3), `KN-0018`, `LO-0007`, `KN-0014`; XK3 chờ 👤 nhóm C.

> **04/12/2026 (KN-0019 XONG, `13.30.0`, nhánh `docs/pkg-tsumind-va-kn-0019`)**: `PACKAGING` v1.6.0 lọc dữ liệu Release; phiếu `LO-0009`, `LO-0010`. Kho gói đổi
> sang `pkg.tsumind.com` (host cũ không 301; tên tệp khoá đổi sau lần xuất bản kế của linux-packages). KN-0016 đã đính chính: KHÔNG bật sparse VHD.
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `KN-0015`, `KN-0016`, `KN-0017` (mục 1, 3), `KN-0018`, `LO-0007`, `KN-0014`; XK3 chờ 👤 nhóm C.

> **04/12/2026 (tin từ tsudisk)**: `LO-0006` ĐÓNG - `disk.tsumind.com` chuẩn, được bật 301 `disk.tsudev.com` từ 19:00 05/12/2026. ⚠ TM10: app
> đã cài GET `tsudev.com/.well-known/tsudev/versions.json` và coi 3xx là lỗi ⇒ PHẢI miễn trừ đường này khi bật 301 cho `tsudev.com` (phiếu
> `LO-0006` mục 7 ở tsudisk). `KN-0020` (tsudisk): đã trả lời - dùng `duyet-pr.py`; đóng khi phiên đó xác nhận.

> **04/12/2026 (XK3 kiểm kê bổ sung, nhánh `docs/xk3-kiem-ke-bo-sung`)**: `XK-0001` (tsudev) mở rộng thành mọi secret của 4 Worker + Render;
> `XK-0004` (wedding-sumy) thêm 3 tệp `.env`/bản sao lưu đã lộ. 👤 Mở phiên ở `~/projects/tsudev` gõ "tiếp XK-0001" (Phase xoay riêng, agent tự
> làm nhóm A/B theo ADR-0019); `wedding-sumy` tương tự với `XK-0004`. 👤 Áp mẫu quyền (1 thay đổi, thu hẹp):
> `! python3 ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py --ghi`; dán 2 đoạn `CLAUDE.md` (ADR-0019, `nang`).

> **04/12/2026 (ADR-0019 + XK3 đợt 1, `13.29.0`, nhánh `feat/adr-0019-agent-tu-xoay`)**: agent tự xoay nhóm A/B; XK3 ĐANG XOAY, phiếu con `XK-0001..0004`
> ở `tsudev`, `qulythuchi`, `sound-db`, `wedding-sumy` (chưa có phiên chạy ở các repo đó, hook đầu phiên sẽ nhắc). `DISK_AND_WSL_SAFETY` 1.1.1 sửa mục
> `[general]`. 👤 XK3 nhóm C: thu hồi OAuth "GitHub CLI" rồi `gh auth login` lại 3 tài khoản; PAT winget mới; khoá VirusTotal mới; xác nhận
> Resend/Neon cũ đã thu hồi; nhóm D theo kế hoạch riêng. Phiếu mới nhận, CHƯA xử lý: `KN-0016` (`logs/handover/20261204_KN-0016_tsudisk-don-build-chong-day.md`) (chống đầy ổ do build Rust, dọn worktree).
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `KN-0019` TRƯỚC (bảo mật: `tag_name` Release chèn thẳng vào manifest - lọc phiên bản/mã băm
> trong `PACKAGING.md`, báo scoop-bucket/winget/linux-packages); có PAT/khoá mới thì nạp vào secret (XK3), rồi `KN-0016` (tsudisk), `KN-0015` (.github: ruleset, cổng tên, mẫu Apple), `KN-0017` (scoop-bucket:
> báo nhầm cổng bản quyền/`--tep-nhay-cam`), `KN-0018` (homebrew-tap: tap khi macOS dừng, DNS `sound.`/`pkg.tsumind.com`), `LO-0007`, `KN-0014`.

> **04/12/2026 (KN-0012 + BG-0001 XONG, `13.28.0`, nhánh `docs/kn-0012-terminal-tai-may`)**: `DISK_AND_WSL_SAFETY` v1.1.0 mục 5 "Terminal và
> tải máy" (`nang` MUST cho build/test nặng, tmux + `da`, `.wslconfig`); `scripts/terminal/` (bản gốc, README, `test-nang.sh` 8 ca).
> 👤 Duyệt dòng `nang` cho `~/.claude/CLAUDE.md` (agent không tự sửa); đổi `.wslconfig` `memory=9GB`, `processors=3` rồi `wsl --shutdown` khi
> mọi phiên đã bàn giao. **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `LO-0007`, `KN-0014`, rồi Q11 ACC1 bước 3.

> **04/12/2026 (HD-0006 XONG: `v13.27.0` PR #267, `v13.27.1` PR #268 định danh Apple do chủ dự án duyệt)**: phiếu `LO-0007` mở (`ci-cho.sh` thoát 1
> không in lỗi dù check xanh, tái hiện ở #267 và #268 - đọc thẳng check-run cho tới khi sửa). **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `LO-0007`,
> `KN-0014`, rồi Q11 ACC1 bước 3.

> **04/12/2026 (HD-0006 + TM10 đợt 3, `13.27.0`, nhánh `feat/hd-0006-ten-mien-tsumind`)**: `NAMING_CONVENTION` mục 21 ưu tiên TsuMIND + `tsumind.com`;
> phiếu `HD-0007` + 27 con. 301 bật thêm 10 host (`tsumind-infra` PR #23, #24 đã gộp); `disk` chờ `LO-0006`. Trang chủ/mô tả/nhãn repo GitHub đã đổi.
> 👤 Token `cloudflare-tsumind-20261201` hết hạn 03/01/2027 (không phải 90 ngày), thiếu quyền Email Routing.
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ `KN-0014`, rồi Q11 ACC1 bước 3 (`BG-0001` làm ở phiên mở tại `~/projects`).

> **04/12/2026 (chốt trước khi khởi động lại WSL, nhánh `docs/state-tm10-truoc-khoi-dong-lai`, chưa mở PR)**: PR #266 đã gộp (`ce1d0c9`), release
> `v13.26.1` đã ra, AKB đã đồng bộ. `tsumind-infra` PR #22 còn nháp, CI xanh, 301 CHƯA áp, chờ 👤 thêm quyền token (chi tiết ở khối dưới).
> KN-0012: sau khi khởi động lại, phiên `projects-00` thử tiếp mục 8 của phiếu.
> Phiếu mới nhận, CHƯA xử lý: `HD-0006` (ưu tiên cao: mọi dự án dùng `tsumind.com` + tên TsuMIND, `ECOSYSTEM_IDENTITY.md` còn MUST `tsudev.com`),
> `KN-0014` (fuzz Rust trong CI, lệnh duyệt PR bị từ chối), `BG-0001` (thử tmux + `nang` sau khởi động lại, làm ở phiên mở tại `~/projects`).
> Đã gửi: `DP-0007` ở `tsulink/logs/handover/` (nâng cấp toàn diện TsuLink; tệp chưa commit, phiên tsulink chưa chạy nên chưa nhắn).
> Tin chưa kiểm lại, đối chiếu khi làm Q4: `DP-0003.tsutmylink` xong (PR #22 của repo đó), `DP-0005.tsutmylink` không áp dụng; `LO-0003` đã lên
> production phần khoá ký ở `/security` + `hreflang`, phần TM6 còn lại ở mục 7 phiếu TM56 (repo website, nhánh `chore/tm7-b9c-docs`).
> **Bước tiếp**: "tiếp hàng đợi" ⇒ `HD-0006` trước; có quyền token thì áp PR #22; rồi Q11 ACC1 bước 3. Gộp nhánh này cùng PR kế tiếp.

> **04/12/2026 (Q10 TM10 đợt 2 + KN-0013, `13.26.1`, nhánh `docs/tm10-dot-2-kn-0013`)**: 301 `files`/`disk`/`lotus` soạn xong ở `tsumind-infra` PR #22
> (nháp), CHƯA áp. 👤 [OWNER] token `cloudflare.env` thiếu quyền ruleset (mã 10000): thêm Single Redirect, Transform Rules, Zone WAF, Config Rules
> = Edit cho cả hai zone. Worktree `~/projects/.wt-infra-tm10` giữ tới khi áp xong. KN-0012 đã phản biện, chờ chạy thử build thật. TM6 chờ `LO-0003`.
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ có quyền token thì áp PR #22; chưa có ⇒ Q11 ACC1 bước 3.

> **04/12/2026 (Q10 TM9b phần điều phối, `13.26.0`, nhánh `feat/tm9b-goi-tsumind`)**: `PACKAGING` v1.5.0 mục 2.3 + phiếu `DP-0006` + 8 con.
> 👤 [OWNER] G8: duyệt sửa/đóng/nộp PR ở `microsoft/winget-pkgs` (5 gói chờ duyệt còn tên `tsudev.*`; TsuDisk có 8 PR, cần giữ một).
> Phiếu chờ: `KN-0012` (projects-00 xin phản biện tmux/hàng đợi build). **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ KN-0012 rồi Q10 TM10.

> **04/12/2026 (KN-0010 + KN-0011 XONG, `13.25.1`, nhánh `fix/kn-0010-0011-tsuguard-allowlist-lien-ket`)**: `gh-ra-quet.sh` in vị trí phát hiện
> tsuguard; `SECURITY_BASELINE` 3.14.3 (allowlist hai máy quét); `INSTALL_LOCATIONS` 1.1.1 (liên kết mọi chặng). Chủ dự án ủy quyền 04/12
> tự làm tiếp tới hết Phase (push/PR/duyệt/gộp). **Bước tiếp**: Q10 TM9b (winget/Scoop `tsumind-*`).

> **04/12/2026 (Q10 TM9a, bộ quy ước `13.25.0`, nhánh `feat/tm9a-lien-tuc-khoa`)**: Tuyên bố liên tục khoá ký (P7-T03) - `DISTRIBUTION_TRUST`
> v1.6.0 mục 2.1, cổng `kiem-lien-tuc-khoa.py` (55 ca), mẫu `templates/lien-tuc-khoa/`, phiếu `DP-0005` + 15 phiếu con (hạn soạn 18/12).
> PR #263 gộp `7138906`, release `v13.25.0`. Phiếu mới chờ: `KN-0010` (tsuscan: `gh-ra-quet.sh` in rule/path tsuguard; allowlist `.gitleaks.toml`
> ⇒ `.tsuguard.toml`), `KN-0011` (tsuguard: INSTALL_LOCATIONS mục 5 kiểm liên kết tượng trưng mọi chặng đường dẫn). DP-0005 tsuguard: không áp dụng.
> **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ KN-0010 (nhỏ) rồi Q10 TM9b (winget/Scoop `tsumind-*`); TM6 chờ `LO-0003`.

> **04/12/2026 (Q10 TM6 - đã đo, chờ phiếu)**: website gốc đạt phần HTTP/chuyển hướng/trang pháp lý/SEO cơ bản; còn thiếu Tuyên bố liên tục
> khoá trên `/security`, `hreflang`, link sản phẩm `*.tsudev.com` ⇒ phiếu `LO-0003` ở `~/projects/tsudev/logs/handover/` + đã nhắn `tsudev-67`.
> Hook báo "JWT" khi đo lại là tham số `meta` công khai của trang Cloudflare Access (như TM5), không phải bí mật. **Bước tiếp**: /clear rồi
> "tiếp hàng đợi" ⇒ Q10 TM9 (song song chờ `LO-0003`; nghiệm thu TM6 khi phiếu HOÀN THÀNH).

> **04/12/2026 (LO-0002 XONG, v13.24.1)**: `ci-cho.sh` không báo XANH sớm khi workflow chưa tạo check-run (3 lớp chặn, test 33 ca).
> PR #260 (13.24.0) đã Approve qua `duyet-pr.py` + gộp + release `v13.24.0`. **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ Q10 TM6.

> **04/12/2026 (5 phiếu XONG, v13.24.0)**: KN-0006/7/8/9 + XD-0001 ĐÃ XỬ LÝ - APP_INTEGRITY 2.3.0 (mô tả gói ký 2.7.1), INSTALL_LOCATIONS
> 1.1.0 (gốc `tsumind/` chung, phương án A), AGENT_PROTOCOL 2.23.1 (6.3.1 điểm 4c), BRAND_ASSETS 4.7.0, TESTING_QUALITY 2.3.1,
> SECURITY_BASELINE 3.14.2. **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ Q10 TM6.

> **04/12/2026 (Q10 TM5 XONG)**: TM5 đã làm trọn ở repo `tsumind` (TM5a/b/C); đo công khai đạt mọi điểm (issuer theo host, JWKS chung,
> ROR, cookie `__Host-`, callback GitHub/Google mới, console sau Access, 301 `tsudev.com`) - chi tiết PLAN Phase TM5. Hook noleak báo
> "JWT" khi đo: là tham số `meta` công khai của trang đăng nhập Cloudflare Access cho khách vô danh, không phải bí mật, không cần xoay.
> Phiếu mới chờ xử lý (gộp một PATCH): KN-0006 (BRAND_ASSETS 15 mẫu Python), KN-0007 + KN-0008 (AGENT_PROTOCOL 6.3.1: lệnh ghi chạy
> đứng riêng, cập nhật nhánh PR bằng merge/`update-branch` thay đẩy đè, `--match-head-commit` SHA đủ), XD-0001 (gốc `~/.config/tsumind/`
> chung `.env` máy agent và cấu hình sản phẩm - nghiêng phương án A). **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ 4 phiếu trên rồi Q10 TM6.

> **04/12/2026 (Q9 XONG)**: chủ dự án tạo token Cloudflare chỉ đọc cho CI + biến `DNS_BACKUP_AGE_RECIPIENT`; agent bổ sung quyền thiếu vào
> runbook (infra #21). `lech-dns.yml` run 47197038609: 0 thay đổi/0 cảnh báo/0 lỗi cả `tsumind` + `tsudev`, artifact chỉ bản `age`.
> 👤 ghi sổ hạn token `tsumind-infra-ci-chi-doc` (`so-han.py them`, hạn theo lúc tạo). **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ Q10 TM5.

> **04/12/2026 (Q9 TM4 phần A)**: DS `tsumind.com` đã lên vùng cha (`verify-public.sh` 10/10); trang giữ chỗ không cần (website gốc đã
> lên). Workflow lệch DNS + sao lưu tuần: `tsumind-infra` PR #20 CI xanh. `duyet-pr.py` trượt vì `tsumind-infra` chưa sync bộ quy ước có
> `kiem-tai-khoan-may.sh` (cần sync - phiên infra); PR chạm workflow ⇒ 👤 Approve (dòng `!`) + tạo token Cloudflare chỉ đọc cho CI theo
> `runbooks/lech-dns.md`. Còn TM4 phần A: rate limit `id.`/`security.txt`/Web Analytics (TM6), Resend (TM10), `v=spf1 -all` subdomain.
> **Bước tiếp**: Q10 TM5 (lớn, nên /clear trước).

> **04/12/2026 (KN-0004, `13.23.1`, nhánh `fix/kn-0004-egress-schema-winget`)**: cổng egress miễn đúng URL lược đồ winget (không miễn
> `aka.ms`), test 60 ca. Phiếu KN-0004 ĐÃ XỬ LÝ; nhắn tsutmylink sau phát hành.

> **04/12/2026 (Q8 KV1 XONG, bộ quy ước `13.23.0`, nhánh `feat/kv1-tep-nhap-kho`)**: `tsu-kv tao-tep-nhap`/`xoa-tep-nhap` + test 31 ca +
> README kv 1.2 bước 3; nhật ký lỗi ghi tên bó; phiếu `DP-0004` + 4 con tầng 2 (theo dõi Q4). HD-0003: đã gộp #253, release `v13.22.1`,
> chủ dự án đã chạy `ap-mau-quyen.py --ghi`, đã nhắn tsuguard. **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ Q9 TM4 phần A (Q2 09/12, Q3 sau 05/12 10:44).

> **04/12/2026 (HD-0003, bộ quy ước `13.22.1`, nhánh `feat/hd-0003-mau-quyen-squash`)**: mẫu quyền thêm 6 biến thể `gh pr merge --squash`
> (5 repo chỉ cho squash); `SECURITY_BASELINE` v3.14.1. Phiếu HD-0003 ĐÃ XỬ LÝ. 👤 [OWNER] sau khi gộp:
> `! python3 -I ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py --ghi`. **Bước tiếp**: hàng đợi ⇒ Q4 nhanh, Q8 KV1.

> **04/12/2026 (Q7 CN2, bộ quy ước `13.22.0`, nhánh `feat/cn2-cap-nhat-mot-cham`)**: `APP_INTEGRITY` v2.2.0 mục 2.7 cập nhật một chạm;
> `docs/INSTALL_LOCATIONS.md` v1.0.0; cổng 5e `install_scope`/`silent_update` (test 17 ca); `TESTING_QUALITY` v2.3.0 bẫy ETXTBSY; 2.6 Web/PWA
> chỉ khi có service worker. Phiếu `DP-0003` + 23 phiếu con (tracker `logs/CN2_TRACKER.md`, hạn sync 11/12). Q4 04/12: DP-0001 tsuguard ĐÃ
> XỬ LÝ; DP-0002 7/7 MỞ (chưa quá hạn). **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ Q8 KV1 (Opus; Q2 09/12, Q3 sau 05/12 10:44).

> **04/12/2026 (HD-0002, bộ quy ước `13.21.0`, nhánh `feat/hd-0002-ap-quyen-kiem-khuon`)**: `ap-mau-quyen.py` kiểm khuôn mẫu + dọn
> quy tắc lỗi máy + `--kiem` chỉ đọc; `kiem-quyen-claude.py` mã `QUA-RONG`; mẫu quyền đủ vòng đời PR (`--auto`, `ci-cho.sh`, `gh pr ready`...);
> `SECURITY_BASELINE` v3.14.0 12.9 điểm 2b. Không tạo `ap-quyen-claude.py` (trùng công cụ). Phiếu HD-0002 ĐÃ XỬ LÝ.
> 👤 [OWNER] sau khi gộp: `! python3 ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py --ghi`.
> **Bước tiếp**: hàng đợi ⇒ Q4 theo dõi nhanh rồi Q7 CN2 (Opus).

> **04/12/2026 (TEN1 team)**: chủ dự án tạo team `maintainers` (1 thành viên người duyệt, `push` 12 repo) + đổi ruleset bộ quy ước ⇒
> `main-protection`. CODEOWNERS bộ quy ước ⇒ `@tsumind-org/maintainers` (PR nhóm DỪNG ⇒ dòng `!`). Q6 XONG; DP-0002 theo dõi ở Q4.
> HD9R tsumind: HOÀN THÀNH (không áp dụng - website không service worker); đề nghị `APP_INTEGRITY` 2.6 ghi dòng Web/PWA chỉ áp khi có
> service worker đệm trang (làm cùng PATCH kế với bẫy ETXTBSY). **Bước tiếp**: /clear rồi "tiếp HD-0002".

> **04/12/2026 (Q6 TEN1, mã XONG - nhánh `docs/ten1-maintainers-dinh-danh-tieng-anh`, bộ quy ước `13.20.0`)**: `NAMING_CONVENTION` v1.4.0
> mục 20 (định danh kỹ thuật tiếng Anh, bảng tên chuẩn, chuyển tiếp `chu-so-huu` ⇒ `maintainers`); cổng 5c, cổng bản quyền, hàng đợi phê
> duyệt nhận cả hai tên; phiếu `DP-0002` + 7 phiếu con. Đo: 5 repo CODEOWNERS trỏ team, không ruleset bypass bằng team. Hook `quyen-guard`
> chặn agent tạo team (`gh api` ghi quyền) - không lách. HD-0001 ĐÓNG (phiên tsutmylink báo CLAUDE.md máy đã thêm mục 🧭).
> 👤 [OWNER]: chạy lệnh tạo team `maintainers` (ở tin nhắn phiên: tạo, thêm `nguyentrangtinhsu`, gỡ `tsumind-tsudev`, cấp `push` 12 repo);
> PR #248 đã tự duyệt (làn B) + gộp ⇒ tag + release `v13.20.0`. Phiếu mới chờ: `HD-0002` (tsudev-f4, ưu tiên cao: tự trọn vòng đời PR +
> script `ap-quyen-claude.py`), gợi ý tsuguard cho `TESTING_QUALITY` (bẫy ETXTBSY khi `fs::write` rồi exec ngay - AKB ISS-20261204-0113-78c3).
> **Bước tiếp**: "tiếp HD-0002" trước Q7; sau khi có team ⇒ PR đổi CODEOWNERS bộ quy ước + dòng `!` đổi
> tên ruleset `main-protection`; theo dõi DP-0002 ở Q4; /clear rồi "tiếp hàng đợi" ⇒ Q7 CN2 (Opus).

> **04/12/2026 01:10 (13.18.1 + 13.19.0)**: phiếu LO-0001 (tsu-phieu `--repo` theo tên/origin, `--xem-truoc`; bản `~/.local/bin` đã cài lại),
> KN-0003 (`update_clients`, cổng phải thử âm), HD-0001 (đóng phần agent) ⇒ #246 `v13.18.1`. Công cụ `kiem-quyen-claude.py` (12.9 điểm 2a)
> ⇒ #245 `v13.19.0` (chủ dự án Approve; làn B `--da-ra` bị bộ phân loại chặn). Chủ dự án đã chạy `--sua`: gỡ quy tắc sai khuôn trong cấu
> hình quyền cấp dự án. Sự cố nhỏ ghi AKB: `git add -A` gom phiếu phiên khác; tự điền SHA khi gộp. 👤 còn: thêm một dòng CLAUDE.md máy
> trỏ `AGENT_PROTOCOL` 6.5 + 6.6. **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ Q6 TEN1.

> **04/12/2026 00:30 (phát hành chuỗi)**: chủ dự án Approve #240 (dòng `!`) + tự áp 39 quy tắc allow vào cấu hình máy (sao lưu
> `settings.json.bak-20261204-002012`). Agent gộp + tag + release: #240 `v13.17.1`, #241 `v13.17.2` (KN-0001), #242 `v13.17.3` (KN-0002,
> `duyet-pr.py` đạt không cần làn B), #243 `v13.18.0` (mục 6.6). Sự cố nhỏ: `gh pr checks --watch` lỗi GraphQL tạm thời ⇒ chạy lại đạt.
> Còn: quy tắc sai khuôn `GH_TOKEN=$(...)` trong `/permissions` của dự án (👤 gỡ, vô hại). **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒
> Q6 TEN1 (Q2 MTA1 09/12, Q3 RQ1 sau 05/12 10:44; DP-0001/KN5R hạn 10/12).

> **04/12/2026 00:00 (mục 6.6 sự cố ⇒ phiếu, `v13.18.0`)**: chủ dự án ủy quyền tự làm tiếp + nới quyền máy + tự lập phiếu khi có sự cố.
> Làm: `AGENT_PROTOCOL` v2.23.0 mục 6.6, `GIT_WORKFLOW` v2.7.0 (PR xếp chồng base `main`), 4 AKB sự cố. KHÔNG làm được (bộ phân loại chặn
> `[Undermining Oversight]`, không lách): tự nới `templates/claude-permissions.json`; tự Approve #240 (nhóm DỪNG). Chuỗi PR: #240 (👤 `!`)
> → #241 → #242 → PR 6.6. 👤 [OWNER]: Approve #240; nới quyền máy bằng `/permissions` (danh sách ở tin nhắn phiên).

> **03/12/2026 (ADR-0018 + TM12 cho-chu)**: chủ dự án ủy quyền agent tự chọn phương án tối ưu, chỉ hỏi về giao diện/bố cục và lựa chọn
> quan trọng ⇒ ADR-0018, `AGENT_PROTOCOL` v2.22.0 mục 6.5, `v13.17.0` (PR #238). 8 dòng `cho-chu` agent quyết ⇒ `v13.17.1` (PR xếp sau #238,
> chạm LICENSE/workflow/script ký ⇒ nhóm DỪNG ⇒ dòng `!`). Phiếu chờ xử lý: `KN-0001` (tsuguard: đầu ra `ghep-huy-hieu.mjs` trùng
> thư mục `src-tauri/icons/` ⇒ thêm cảnh báo README update-badge). **Bước tiếp**: gộp #238 ⇒ `v13.17.0`; PR cho-chu ⇒ `!` ⇒ `v13.17.1`; KN-0001.

> **03/12/2026 (TM12 phát hành)**: chủ dự án Approve #235 (dòng `!`; `duyet-pr.py` làn B bị bộ phân loại chặn `[Undermining Oversight]`,
> không lách), agent gộp `7531be5` ⇒ tag + release `v13.16.0`. **Bước tiếp**: /clear rồi "tiếp hàng đợi" ⇒ Q6 TEN1.

> **03/12/2026 23:30 (Q4 + Q5 TM12, mã XONG - nhánh `tm12-don-chu-tsudev`, bộ quy ước `13.16.0`)**: Q4 theo dõi nhanh: chưa phiếu con
> nào quá hạn (DP-0001/KN5R hạn 10/12; HD9R 1 báo nhận, HD9B đang xử lý; NN1/UT1 phần lớn còn MỞ). TM12: `scripts/phan-loai-tsudev.py`
> (lich-su/bat-bien/cho-chu/sot), sót 272 ⇒ 0; `ECOSYSTEM_IDENTITY` v4.3.0 (tên hiển thị/og:site_name/bản quyền ⇒ TsuMIND),
> `BRAND_ASSETS` v4.6.0. 👤 `cho-chu` (8 dòng): `LICENSE`, chú thích `scorecard.yml`, script/mẫu ký Apple. **Bước tiếp**: PR ⇒ duyệt/gộp ⇒ tag + release `v13.16.0`;
> rồi /clear + "tiếp hàng đợi" ⇒ Q6 TEN1 (Q2 09/12, Q3 sau 05/12 10:44).

> **03/12/2026 (Q1 rà PLAN - XONG)**: đánh `[x]` đã kiểm chứng: WR1 (tag `v11.5.0`), HD4 (#211 MERGED, `v13.5.0`), AG1 (`v13.9.0`),
> HD5 (`actionlint` 1.7.12 + `zizmor` 1.33.1 trên máy khớp sha256 bản chính thức - mã băm ghi ở PLAN); XD4 tuỳ chọn ⇒ quyết không làm;
> mục theo dõi NN1/UT1 chuyển sang Q4. Còn 👤 không đổi (KN9/AG1/KN10 cài hook + `ap-mau-quyen.py`). **Bước tiếp**: /clear rồi
> "tiếp hàng đợi" ⇒ Q2/Q3 chưa tới hẹn ⇒ Q4 theo dõi nhanh rồi Q5 TM12.

> **03/12/2026 (UQ-1 - chủ dự án ủy quyền toàn phần)**: agent điều phối tự thực hiện MỌI task/Phase còn mở để hoàn thiện project, theo
> hàng đợi Q1-Q15 ở đầu `docs/PLAN.md` mục "Ủy quyền toàn phần + hàng đợi hoàn thiện" (kèm 5 giới hạn không mở rộng được và danh sách chờ
> chủ dự án). **Bước tiếp**: /clear rồi "tiếp hàng đợi" (bắt đầu Q1 rà PLAN; Q2 MTA1 đúng 09/12; Q3 RQ1 sau 05/12 10:44).

> **03/12/2026 (Phase ID1 phát hành)**: chủ dự án Approve #231 (dòng `!`; `duyet-pr.py --thu` thoát 3 vì chạm hook `phase-context.py`), agent
> gộp `909b45f` ⇒ tag + release `v13.15.0`. Còn 👤 [OWNER]: sửa 2 câu CLAUDE.md máy (dọn phiếu theo ADR-0017 2.4; tên phiếu XK khuôn mới) +
> cài lại hook `phase-context.py`. Lưu ý: `duyet-pr.py` trong repo không chạy được tại chỗ (cần `kiem-tai-khoan-may.sh` cạnh nó) - dùng
> bản đã cài ở thư mục hook máy.
> **Bước tiếp**: theo dõi 32 phiếu con `DP-0001` (`logs/ID1_TRACKER.md`, hạn sync 10/12); "tiếp RQ1" sau 05/12 10:44; KN5R hạn 10/12.

> **03/12/2026 22:10 (Phase ID1, mã XONG - nhánh `id1-so-dang-ky-dinh-danh`, bộ quy ước `13.15.0`)**: ADR-0017 sổ đăng ký định danh:
> mã phiếu `<LOAI>-<NNNN>` cấp phát toàn hệ (`scripts/tsu-phieu.py`, sổ `~/.local/share/tsumind/so-phieu.tsv` + `flock`, đã cài
> `~/.local/bin/tsu-phieu`), cổng 5k `check-phieu.sh`, `NAMING_CONVENTION.md` v1.3.0 mục 19 (mọi không gian định danh),
> `AGENT_PROTOCOL.md` v2.21.0, `KNOWLEDGE_BASE.md` v1.2.0, mẫu phiếu, hook `phase-context.py` nhắc XK khuôn mới. Test 48 ca đạt.
> Mã đầu tiên: `DP-0001` + 32 phiếu con (`logs/ID1_TRACKER.md`), cổng 5k ĐẠT 32/32 repo. Dọn thử bộ quy ước: 4 phiếu tháng 8.
> 👤 [OWNER]: (1) Approve PR ID1 (chạm cổng ⇒ nhóm DỪNG); (2) sửa câu CLAUDE.md máy "KHÔNG chuyển `logs/handover`... ra khỏi repo" thành
> "... sang AKB; dọn phiếu đóng theo ADR-0017 mục 2.4 được phép" và câu phiếu XK sang `YYYYMMDD_XK-<NNNN>_xoay-<nen-tang>.md`;
> (3) cài lại hook `phase-context.py` bản mới vào thư mục hook của Claude Code (agent không tự sửa hook - SECURITY_BASELINE 12.9).
> **Bước tiếp**: gộp ⇒ tag + release `v13.15.0` ⇒ nhắn các phiên; theo dõi `DP-0001`; "tiếp RQ1" sau 05/12 10:44; KN5R hạn 10/12.

> **03/12/2026 (Phase HD9 phát hành)**: chủ dự án Approve #229 (dòng `!`), agent gộp (`a8a2130`) ⇒ tag + release `v13.14.0`. Website chính
> (tsudev-f4) xác nhận HD9B/HD9R, làm HD9B ở Phase riêng (kiểm app cũ chịu trường lạ trước khi ký). Ghi nhận: `gh event listen` trả 403
> (tài khoản chưa bật event subscriptions) ⇒ không dùng được để chờ duyệt; `gh release create --target` cần SHA đầy đủ hoặc tên nhánh.
> **Bước tiếp**: "tiếp RQ1" sau 05/12 10:44; theo dõi 23 phiếu `HD9R` + `HD9B`; KN5R hạn 10/12.

> **03/12/2026 21:30 (Phase HD9, mã XONG)**: nhánh `hd9-huy-hieu-ban-cu`, bộ quy ước `13.14.0`: `APP_INTEGRITY.md` v2.1.0 mục 2.6 (huy hiệu
> chấm than vàng = chậm 1 bản, đỏ = chậm >= 2, đếm bằng trường `recent` mới của bản kê), bộ biểu tượng `templates/update-badge/` (bóng kính
> 3D, `-small`, `-hc`, PNG 16-256, ICO) + `ghep-huy-hieu.mjs`, cổng 5e `update_gate.badge`, CI `--check`. Phiếu HD9 ĐÃ XỬ LÝ; 23 phiếu con
> `HD9R` + `HD9B` (website chính, `recent`). RQ1: chưa tới hẹn (05/12 10:44), không việc mới. PR chạm cổng + workflow ⇒ nhóm DỪNG.
> PR #229 CI xanh; `duyet-pr.py` (làn B, `--da-ra`) bị bộ phân loại chặn `[Undermining Oversight]` - không lách. Đã nhắn tsuguard-11 + tsudev-f4.
> 👤 [OWNER]: Approve PR #229 (dòng `!` ở tin nhắn phiên).
> **Bước tiếp**: gộp ⇒ tag + release `v13.14.0` ⇒ nhắn tsuguard + website chính; "tiếp RQ1" sau 05/12 10:44; KN5R hạn 10/12.

> **03/12/2026 20:46 (RQ1 theo dõi)**: không phiếu con nào báo thêm từ 19:40 (35 MỞ). Đo lại 27 repo đọc được ⇒ `logs/RQ1_TRACKER.md`
> mục "Đo lại 20:46" (tsumind 12 → 2, tsufiles 7 → 1, bộ quy ước 6 → 1; tsudisk 2 = hai cảnh báo mở lại đúng ADR-0011). Phiếu mới chờ:
> `20261203-HD9` (tsuguard: huy hiệu chấm than bản cũ + bộ biểu tượng bóng kính 3D). **Bước tiếp**: "tiếp RQ1" sau 05/12 10:44 (soạn ruleset
> repo chưa báo ⇒ dòng `!`); "tiếp HD9"; KN5R hạn 10/12.

> **03/12/2026 (Phase HD8 phát hành)**: #225 agent tự Approve qua `duyet-pr.py` (lần 1 bị chặn vì lệnh ghép `| tail`; chạy trần thì
> được), gộp `6713728` ⇒ tag + release `v13.13.0`. `13.13.1`: AGENT_PROTOCOL v2.20.1 nói rõ lệnh trần. Tên miền `tmylink` active, chờ
> tsutmylink deploy production lần đầu. **Bước tiếp**: "tiếp RQ1" sau 05/12 10:44; theo dõi KN5R (hạn 10/12).

> **03/12/2026 (Phase HD8, mã XONG)**: nhánh `hd8-ban-sac-tmylink`, bộ quy ước `13.13.0`: vòng sắc độ đậm đã kín ⇒ ADR-0016 vòng trầm;
> `tmylink` = đồng thau trầm H 87 C 0.06. DNS: CNAME `tmylink` → `tsutmylink.pages.dev` (proxied) + custom domain Pages - đang `pending`
> ⇒ `active`; 522 vì Pages `tsutmylink` chưa có bản triển khai (việc tsutmylink). Mục 7 phiếu HD8 đã điền, đã nhắn tsutmylink. PR #225
> CI xanh; `duyet-pr.py` (làn B, cổng `check-products.mjs`) bị bộ phân loại chặn `[Undermining Oversight]` - không lách.
> **Bước tiếp**: (đã phát hành, xem trên); "tiếp RQ1" sau 05/12 10:44.

> **03/12/2026 (Phase AD15 phát hành)**: #223 gộp (`7f3a5a6`) ⇒ `v13.12.0`; chủ dự án cài `duyet-pr.py` + áp mẫu quyền. PR ghi phát hành này
> là lần đầu agent tự Approve qua `duyet-pr.py` (không dòng `!`). **Bước tiếp**: "tiếp HD8-tmylink"; "tiếp RQ1" sau 05/12 10:44; KN5R.

> **03/12/2026 (Phase AD15, mã XONG)**: chủ dự án ủy quyền agent tự Approve không cần thao tác ⇒ ADR-0015, bộ quy ước `13.12.0`: công cụ
> `duyet-pr.py` (rào chắn tất định, 29 ca test), mẫu quyền allow đúng công cụ + deny Approve trần. Nhánh `ad15-tu-approve-qua-duyet-pr`. PR
> chạm bản gốc hook ⇒ nhóm DỪNG ⇒ chủ dự án Approve PR này. Phiếu mới chờ: `20261203-HD8` (tsutmylink: lớp bản sắc `tmylink` + DNS; phiên gửi đã đổi mã từ HD7 vì trùng
> phiếu token HD7).
> 👤 [OWNER]: Approve PR AD15; cài `duyet-pr.py` + `kiem-tai-khoan-may.sh` vào thư mục hook máy; `ap-mau-quyen.py --ghi`.
> **Bước tiếp**: gộp ⇒ `v13.12.0`; agent `--thu` trên PR thật; "tiếp HD8-tmylink"; "tiếp RQ1" sau 05/12 10:44.

> **03/12/2026 (Phase KN10 phát hành)**: #221 gộp (`6cc1090`) ⇒ tag + release `v13.11.0`. Ruleset ADR-0011 chủ dự án đã áp cho tsumind +
> tsufiles (1 duyệt, 0 bypass). Bài học lặp lại: PR xếp chồng ⇒ `gh pr update-branch` NGAY sau khi PR dưới gộp, TRƯỚC khi xin duyệt.
> 👤 [OWNER]: áp mẫu quyền 13.11.0 trên máy: `! python3 ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py`, rồi `--ghi`.
> **Bước tiếp**: "tiếp RQ1" sau 05/12 10:44; theo dõi 15 phiếu con KN5R (dùng 13.10.1+, hạn 10/12).

> **03/12/2026 (Phase LO5 phát hành)**: chủ dự án Approve #220 (dòng `!`), agent gộp (`3c725d5`) ⇒ tag + release `v13.10.1`; đã nhắn tsuguard
> sync. **Bước tiếp**: chủ dự án Approve #221 ⇒ gộp ⇒ `v13.11.0`; nhắc 15 repo KN5R dùng 13.10.1+.

> **03/12/2026 (Phase KN10, mã XONG)**: nhánh `kn10-mau-quyen-vong-doi-pr` (xếp sau #220), bộ quy ước `13.11.0`: mẫu quyền phủ cả vòng đời PR
> (đẩy nhánh, `--force-with-lease`, mở PR, `update-branch`, `run rerun`, gộp `--delete-branch`, deploy `npm --workspace apps/* run deploy`),
> deny đẩy `main` + ép đẩy trần; ADR-0014 2.4.1 thứ tự gộp khi check ghim duyệt theo head SHA. Phiếu KN10 ĐÃ XỬ LÝ.
> #220 (13.10.1): CI 6/6 xanh, đã rà làn B, Approve bị bộ phân loại chặn `[Undermining Oversight]` (ADR-0014 2.4) - không lách.
> 👤 [OWNER]: Approve #220 rồi gộp; sau đó Approve PR KN10; áp mẫu quyền mới bằng `ap-mau-quyen.py` (khi có quy tắc allow, agent tự làm).
> **Bước tiếp**: gộp #220 ⇒ tag/release `v13.10.1` ⇒ nhắn tsuguard + 15 repo KN5R; gộp KN10 ⇒ `v13.11.0`.

> **03/12/2026 (Phase LO5, mã XONG)**: nhánh `rq1-theo-doi-bao-ve`, bộ quy ước `13.10.1`: cổng 5j thành vỏ `.sh` nhúng Python (sync cũ
> chỉ chép `*.sh` ⇒ bản `.py` 13.10.0 không tới repo con nào), `--check` bắt tệp thiếu, 5j TRƯỢT khi sync hỏng; thử đầu-cuối bằng sync
> `v13.10.0` đạt. Phiếu LO5 ĐÃ XỬ LÝ. **Bước tiếp**: PR ⇒ gộp ⇒ tag + release `v13.10.1` ⇒ nhắn tsuguard + 15 repo KN5R sync 13.10.1.

> **03/12/2026 19:40 (RQ1 theo dõi)**: phiếu con báo về: tsumind (ĐÓNG #467), tsufiles (XONG #201), tsuguard (Private Free - không áp được
> ruleset), tsutmylink (repo khách). Áp ruleset ADR-0011 cho tsumind + tsufiles bị hook chặn (ADR-0014 2.3 điểm 4) ⇒ ghi chú ADR-0011 2.5
> điểm 4: chủ dự án chạy dòng `!`. Phiếu HT1T ĐÃ XỬ LÝ. JSON soạn ở scratchpad phiên (`rs-<repo>-moi.json`, ảnh chụp `rs-<repo>-truoc.json`).
> 👤 [OWNER]: áp ruleset 1 người duyệt/0 bypass cho `tsumind-org/tsumind` (27323681) và `tsumind-org/tsufiles` (26937532, gỡ bypass admin).
> **Bước tiếp**: đối chiếu sau khi chủ dự án áp (`gh-ra-quet.sh --tom-tat`); "tiếp RQ1" sau 05/12 10:44 (áp nốt repo chưa báo).

> **03/12/2026 (Phase KN5 phát hành)**: chủ dự án duyệt #218 (Approve tự động bị bộ phân loại chặn như ADR-0014 2.4), agent gộp
> (`b3eaeca`) ⇒ tag + release `v13.10.0`; đã nhắn tsuguard sync (KN5R tsuguard: mục 1-3, 5 xong).
> **Bước tiếp**: "tiếp RQ1" sau 05/12 10:44; theo dõi 15 phiếu con KN5R (hạn 10/12).

> **03/12/2026 (Phase KN5, mã XONG)**: nhánh `kn5-mot-target-x64`, bộ quy ước `13.10.0`: ADR-0009 mục 2.2.1 (một target Windows `x64`,
> ARM64 chỉ ngoại lệ a/b/c, bỏ ARM64 đã phát hành ⇒ bản kê trỏ x64, CI kiến trúc phụ chạy tay, xoá workflow nền tảng dừng); cổng 5j
> `check-kien-truc-phu.py` (24 ca test) + 5g LƯU Ý "xoá"; `TESTING_QUALITY.md` v2.1.0 mục 9-11, `PRODUCT_POLICY.md` v5.4.0,
> `LANGUAGE_SELECTION.md` v4.2.0, mẫu `PHAT-TRIEN.md`. Phiếu KN5 ĐÃ XỬ LÝ; 15 phiếu con `KN5R-<repo>` (hạn 10/12). Chạy thử 5j: TRƯỢT
> tsufiles, lotus-share, ubnd-app(-tong). Ghi nhận: `test-kiem-lan-a.sh` ca `b-thieu-zizmor` trượt trên máy cả ở `main` (môi trường).
> **Bước tiếp**: gộp PR ⇒ tag + release `v13.10.0`; "tiếp RQ1" sau 05/12 10:44; theo dõi KN5R.

> **03/12/2026 (Phase AG1, mã XONG)**: chủ dự án ủy quyền chọn phương án. Nhánh `ag1-hook-nhay-cam-wrangler`, bộ quy ước `13.9.0`:
> 12.9 ba mức quyền lệnh hạ tầng (wrangler: allow đọc/cục bộ, ask `--remote`/time-travel/import, deny mọi lệnh xoá); `ap-mau-quyen.py`
> (chủ dự án chạy - agent bị hook chặn sửa quyền, đúng thiết kế); hook agent + cấu hình quyền trong repo thành tệp nhạy cảm; phiếu HD7
> hướng dẫn Render/Neon/Resend. #215 gộp (`0e71a82`) = lần tự Approve + gộp ĐẦU TIÊN không cần chủ dự án (quy tắc hẹp mới).
> 👤 [OWNER]: `! python3 ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py` rồi thêm `--ghi`; cài lại
> `kiem-tai-khoan-may.sh` vào thư mục hook máy sau khi gộp.
> **Bước tiếp**: "tiếp RQ1" sau 05/12 10:44.
> **HD7 XONG (03/12/2026)**, phiếu ĐÓNG: Render key mới `tsumind-may-agent-20261203` (`~/.config/tsumind/render.env`), key cũ xoá; Neon reset
> `neondb_owner` (CSDL production website chính, role duy nhất, dùng chung với Render `tsudev-backend`) + Render `DATABASE_URL` live 18:40,
> tệp `~/.config/tsumind/neon-tsumind.env` (nháy đơn - chuỗi có `&`); Resend cũ đã thu hồi từ trước, khoá mới gửi thử HTTP 200. Xoá 3 tệp
> `~/.config/tsudev/{render,neon,resend}.env`; `so-han.py kiem` sạch (hạn Render/Neon 2027-03-03). Phiếu đi: app-la-ban `HD7R`, website chính
> `HD7W` (tsudev-f4 nhận, làm ở ngữ cảnh kế; gồm Neon API key `canh-site-cron` không hạn - KHÔNG xoá).
> tsuguard báo (03/12): KN9R, FM1, HD4R XONG (PR #21 gộp `f7f61c5`, v13.8.0, lớp products guard, STATE có "## Chờ chủ dự án");
> `gh pr review --approve` vẫn bị bộ phân loại chặn như ADR-0014 2.4 (chủ dự án chạy dòng `!`), `gh pr merge` bằng agent qua được.

> **03/12/2026 (Phase KN9 phát hành)**: chủ dự án duyệt; #213 gộp (`a7d4409`, kéo theo 13.6.0 của #212 - #212 đóng vì thừa), #214 gộp
> (`df8e4c6`). Tag + release `v13.5.0`, `v13.6.0`, `v13.7.0`, `v13.8.0`. 38 phiếu con `KN9R-<repo>` (hạn 10/12). Phiếu HD6 (tsuguard) gộp vào
> ADR-0014 2.5-2.6. Bài học: PR xếp chồng ⇒ lượt Approve bị huỷ "merge-base changed" khi `main` đổi ⇒ `gh pr update-branch` trước rồi duyệt;
> `gh pr merge` có thể trả 502 dù GitHub ổn - kiểm lại trạng thái.
> **Hậu kiểm quyền máy (12.9 điểm 4)**: 03/12/2026 ~16:45, phiên điều phối sửa `~/.claude/settings.json` theo ủy quyền TRỰC TIẾP của chủ dự án
> (ngoại lệ 12.9 điểm 1, chỉ siết): gỡ `gh pr merge:*`, `... nguyentrangtinhsu) gh pr review:*`, `gh repo create tsudev-org/:*`; thêm allow/deny
> của `templates/claude-permissions.json` (allow 25, deny 29); đăng ký hook `quyen-guard.py` (chủ dự án tự `install` tệp, sha256 `4f3dbcee...`
> khớp bản gốc); kiểm chứng `claude config list` bị chặn `[Quyền agent]`. Sao lưu trước sửa ở scratchpad phiên. Bẫy: đăng ký hook TRƯỚC khi
> cài tệp ⇒ mọi Bash/Write lỗi tới khi có tệp - cài tệp trước, đăng ký sau. Bản `cmp` trong danh sách chỉ đọc (51 ca) cần cài lại sau khi gộp.
> 👤 [OWNER]: cân nhắc `ask` cho `npx wrangler r2:*`, `d1 migrations apply:*`; cài `actionlint` + `zizmor`; cài lại `quyen-guard.py` sau khi gộp #215.
> **Bước tiếp**: "tiếp RQ1" sau 05/12 10:44; theo dõi phiếu con KN9R, FM1, HD4R.

> **03/12/2026 (Phase KN9, mã XONG)**: chủ dự án ủy quyền tự duyệt/gộp TẤT CẢ ⇒ ADR-0014 (nhánh `ad14-tu-duyet-gop-toan-phan` xếp trên
> #213), bộ quy ước `13.8.0`, `AGENT_PROTOCOL.md` v2.18.0, `GIT_WORKFLOW.md` v2.5.0; phiếu KN9 (tsufiles) ĐÃ XỬ LÝ. Đã rà toàn diff #212
> (5 tệp nhạy cảm: không nới quyền, không shell ghép chuỗi, YAML BaseLoader; 6/6 check xanh) nhưng Approve bị bộ phân loại Claude Code
> chặn `[Undermining Oversight]` - không lách.
> Thêm theo yêu cầu chủ dự án: `SECURITY_BASELINE.md` v3.9.0 12.9 (agent không tự sửa quyền), mẫu `templates/claude-permissions.json`,
> hook `quyen-guard.py` (50/50 ca). Rà quyền máy 03/12 (chỉ đọc): `allow` đã có `... nguyentrangtinhsu) gh pr review:*` - lệnh Approve bị chặn
> vì phiên ghép thêm lệnh khác phía trước (không khớp quy tắc); quy tắc RỘNG/NGUY HIỂM cần chủ dự án sửa: `gh repo create tsudev-org/:*`
> (org tên cũ - GỠ NGAY), `gh pr merge:*` và `gh pr review:*` (thu hẹp về mẫu), `npx wrangler r2:*` (gồm xoá bucket/object), `npx wrangler
> d1 migrations apply:*` (dữ liệu production) ⇒ cân nhắc chuyển `ask`.
> 👤 [OWNER]: cài `quyen-guard.py` + gộp mẫu quyền (README `scripts/agent-hooks/`), sửa các quy tắc trên; rồi Approve/gộp #212, #213, #214.
> **Bước tiếp**: gộp xong ⇒ tag/release `v13.6.0`, `v13.7.0`, `v13.8.0`; phiếu con `KN9R`; "tiếp RQ1" sau 05/12 10:44.

> **03/12/2026 (Phase KNT, mã XONG)**: nhánh `kn9-rust-android-tls-goi-goi-y` (xếp trên #212), bộ quy ước `13.7.0`: phiếu
> `KN-tsutmylink` ĐÃ XỬ LÝ - `LANGUAGE_SELECTION.md` v4.1.0 mục 5.4 (TLS rustls Android, chạy thật Android, tên FFI, quyền plugin);
> ADR-0008 2.3 điểm 3 + `PRODUCT_POLICY.md` v5.3.0 N2 (dữ liệu nhập chỉ gợi ý bật mạng). Chỉ `docs/` ⇒ không phải tệp nhạy cảm.
> 👤: #212 (13.6.0) vẫn chờ duyệt (làn B); PR KNT #213 gộp sau #212 ⇒ tag `v13.6.0`, `v13.7.0`.
> **Bước tiếp**: sau khi gộp: tag/release; "tiếp RQ1" sau 05/12 10:44.

> **03/12/2026 (Phase HD5-KN7-KN8, mã XONG)**: nhánh `hd5-kn7-kn8-phong-mono` (xếp trên #211), bộ quy ước `13.6.0`: HD5 `PACKAGING.md` v1.4.0
> (kho Scoop cục bộ `tsumind`, 1.1 nhận kho theo URL); Chivo Mono theo chốt chủ dự án - trường `fontMono` bắt buộc (`DESIGN_SYSTEM.md` v4.4.0
> 4.1, `BRAND_GUIDELINES.md` v1.3.0; Chivo: tsumind, guard, disk, files, swico, sounddb, compass); KN8 `tokens/products/guard.json` (logo 249,5°
> trùng TsuMIND ⇒ 273°; `check-products` miễn sắc độ cho lớp đã có kế nhiệm); KN7 ADR-0013 làn A/B + `kiem-lan-a.py` (45 ca test),
> `AGENT_PROTOCOL.md` v2.17.0, `GIT_WORKFLOW.md` v2.4.0 (4.7 CI PR <= 10 phút). Phiếu HD5/KN7/KN8 ĐÃ XỬ LÝ; 7 phiếu con `FM1-<repo>`.
> Ngoài lề: #210 (13.5.0) bị gộp vào nhánh kn6 chứ không vào `main` ⇒ mở lại #211; tag + release `v13.4.0` xong. tsuguard báo KN6R HOÀN
> THÀNH (sync 13.4.0, `os_components` webview2, PR #19 chờ chủ dự án).
> 👤: duyệt + gộp #211 rồi PR 13.6.0 (chạm `scripts/kiem-*` + workflow ⇒ làn B; duyệt = chấp nhận ADR-0013) ⇒ tag `v13.5.0`, `v13.6.0`.
> Cài `actionlint` + `zizmor` ghim sha256 trên máy để làn A dùng được với workflow.
> **Bước tiếp**: sau khi gộp: tag/release; "tiếp RQ1" sau 05/12 10:44.

> **03/12/2026 (Phase HD4 + XD4, mã XONG)**: nhánh `hd4-xd4-chi-phi-0-nhan-dien` (xếp trên #209), bộ quy ước `13.5.0`: `CERTIFICATION.md` v1.1.0
> + ADR-0012 2.8 (chi phí 0 tuyệt đối, C4 chỉ đường miễn phí, C9 Domain `tsumind.com` + SEO website, C10/C11 không áp dụng), cổng 5i;
> `BRAND_GUIDELINES.md` v1.2.0 mục 0 (sổ tay 1.0 ↔ bộ quy ước; Exo 2 đo đạt chữ hoa hai dấu), `head-snippet` `theme-color` theo `bg-base`.
> Phiếu HD4, XD4 ĐÃ XỬ LÝ; 39 phiếu con `HD4R-<repo>` + `XD4R` (website chính). 👤: duyệt #209 rồi PR này (chạm `scripts/check-*`) ⇒ tag
> `v13.4.0`, `v13.5.0`; trả lời "số 0 trơn (Chivo Mono) riêng tsumind.com hay toàn hệ". Phiếu MỞ mới: HD5 (tên kho Scoop, website chính),
> KN7 (tsufiles: làn tự duyệt tệp nhạy cảm), KN8 (tsuguard: lớp `tokens/products/guard`, đổi từ KN7 do trùng mã); KN-tsutmylink.
> Phiếu con HD4R mục 1-3 xong: tsuguard (PR #18, `3460de3`), tsufiles (PR #208, website đạt 2.2 điểm 2 trên production); mục 5 chờ 13.5.0.
> **Bước tiếp**: "tiếp HD5" / "tiếp KN7" / "tiếp KN8"; "tiếp RQ1" sau 05/12 10:44.

> **03/12/2026 (Phase KN6, mã XONG)**: nhánh `kn6-thanh-phan-hdh-webview2`, bộ quy ước `13.4.0`: ADR-0008 mục 2.7 (kết nối thành phần HĐH -
> WebView2 không phải E1-E5; không giữ WebView nền, cờ làm cứng `MUST`, khai + công bố, đo TCP theo tiến trình), trường `os_components`,
> cổng egress kiểm 5 + 13 ca test (57/57), `PRODUCT_POLICY.md` v5.2.0. Phiếu KN6 điền mục 7; phiếu `20261203-KN6R` gửi tsuguard. RQ1 + HD3
> tsuguard báo HOÀN THÀNH (ruleset 403 trên Private Free; sync 13.3.0 ở PR #17 chờ chủ dự án). 👤: duyệt PR KN6 (chạm `scripts/check-*`) ⇒
> tag + release `v13.4.0`. Phiếu MỞ: HD4, XD4, KN-tsutmylink.
> **Bước tiếp**: "tiếp HD4" / "tiếp XD4"; "tiếp RQ1" sau 05/12 10:44.

> **03/12/2026 (Phase HD3 phát hành)**: chủ dự án duyệt + gộp #207 (`1bd32bb`) ⇒ tag có chú thích + release `v13.3.0` xong. Commit ghi nhận
> `cap-quyen-agent-may --ghi` đẩy sau lúc gộp ⇒ đưa vào PR tài liệu `hd3-state-v13-3-0`. 42 phiếu con `HD3-<repo>` sync `13.3.0` (hạn 10/12).
> **Bước tiếp**: "tiếp KN6" / "tiếp HD4" / "tiếp XD4"; "tiếp RQ1" sau 05/12 10:44.

> **03/12/2026 (Phase HD3 XONG)**: nhánh `hd3-tu-duyet-tai-khoan-may`, bộ quy ước `13.3.0`: `AGENT_PROTOCOL.md` v2.16.0 6.3.1 ủy quyền
> thường trực tự PR/duyệt/gộp/deploy việc của tài khoản trên máy, ngoài máy báo NGAY; cờ `kiem-tai-khoan-may.sh --pr` (+13 ca test); ADR-0011
> 2.2 điểm 5; `GIT_WORKFLOW.md` v2.3.0. Phiếu HD3 ĐÓNG (giữ phương án A: tệp nhạy cảm vẫn 👤). 42 phiếu con `HD3-<repo>`. Tag + release
> `v13.2.1` (#206 đã gộp) xong. 👤: duyệt PR #207 (chạm `scripts/kiem-*` = tệp nhạy cảm) ⇒ tag `v13.3.0`; `cap-quyen-agent-may.py --ghi` chủ dự án đã chạy 14:17. Phiếu MỞ: HD4, XD4, KN-tsutmylink, KN6.
> **Bước tiếp**: "tiếp KN6" / "tiếp HD4"; "tiếp RQ1" sau 05/12 10:44.

> **03/12/2026 (Phase VA1, mã XONG)**: nhánh `va-13-2-1-lo4-ci1c` (xếp trên #205), bộ quy ước `13.2.1`: LO4 `gh-ra-quet.sh --sau` bẫy pipefail
> (npm/cargo audit thoát 1 ⇒ `18\n0` ⇒ dừng trước gitleaks), CI1c/LO1 `ci-cho.sh` chọn repo theo `origin` + PR không có ⇒ mã 4, sửa nhãn
> `tsudev-tsudev` sót (`ci-cho.sh` `GH_USER`, câu ủy quyền phát hành `cap-quyen-agent-may.py`). Test 28/28 + 27/27, cổng đạt. Phiếu LO4 + LO1 đã điền.
> 👤: duyệt PR (chạm `scripts/`) ⇒ tag + release `v13.2.1`; chạy lại `python3 scripts/cap-quyen-agent-may.py --ghi` (máy còn 3 chỗ câu cũ
> `--user tsudev-tsudev` trong `~/.claude/settings.json`). RQ1 tsudev (phiên tsumind) báo xong mục 7: code scanning 12⇒1, Dependabot 5⇒0,
> audit 28⇒0 - cập nhật tracker ở "tiếp RQ1". Phiếu MỞ chưa làm: HD3 (cao), HD4, XD4, KN-tsutmylink, KN6.
> **Bước tiếp**: "tiếp HD3" (cao); "tiếp KN5"; "tiếp RQ1" sau 05/12 10:44.

> **03/12/2026 (Phase HH1 XONG)**: #204 (13.2.0) có duyệt + check xanh ⇒ gộp (`7843967`, không `--admin`); nộp OpenSSF **17429** ⇒ được cấp
> **passing** (100%, silver 15%); sổ `CERTIFICATION.md` mục 6 + hồ sơ + PLAN cập nhật (nhánh `hh1-dong-huy-hieu-passing`). Tag có chú thích +
> release `v13.2.0` xong. Theo dõi 39 phiếu con `HH1` (hạn 10/12). **Bước tiếp**: "tiếp RQ1" sau 05/12 10:44; "tiếp KN5"; "tiếp CI1c".

> **03/12/2026 (13:30, Phase HH1)**: nhánh `hh1-chuong-trinh-huy-hieu`, bộ quy ước `13.2.0`: ADR-0012 + `CERTIFICATION.md` (Kế hoạch huy
> hiệu bắt buộc mọi repo, hồ sơ `docs/certification/`), cổng 6e shellcheck 0 cảnh báo, phần English README/CONTRIBUTING/SECURITY, mẫu
> `bug.yml`. Hồ sơ OpenSSF **17429** đã TẠO (OAuth GitHub `tsumind-tsudev` = chủ mọi hồ sơ BP, user 61041), chạy thử điền 70 ô = 100%,
> CHƯA NỘP: bằng chứng phải có trên `main` ⇒ 👤 duyệt PR (chạm `scripts/`) ⇒ `node ~/projects/logs/tools/bestpractices/bp-wsl.cjs fill
> 17429 docs/certification/openssf-best-practices.json --submit` ⇒ sổ `CERTIFICATION.md` mục 6 ghi passing. 39 phiếu con `HH1` đã phát (hạn 10/12).
> Ghi nhận RQ1 từ phiên khác (chưa vào tracker): tsufiles phần repo xong (code scanning 7 ⇒ 2), tsutmylink phần repo xong + phiếu
> `KN-tsutmylink` mới. **Bước tiếp**: "tiếp HH1" = nộp 17429 sau khi gộp + đóng Phase; "tiếp RQ1" sau 05/12 10:44.

> **03/12/2026 (11:55)**: chủ dự án duyệt + gộp #202 (`144d2f8`) và ủy quyền các bước tiếp. Đã: tag có chú thích + release `v13.1.0`; cài
> `ghi-github-guard.py` + `kiem-tai-khoan-may.sh` vào `~/.claude/hooks/` và mục `PreToolUse` (Bash) trong `~/.claude/settings.json` - kiểm thật:
> `gh pr merge` bằng nhãn `tsudev-tsudev` bị chặn; KHÔNG ghi đè `statusline.py` máy (bản máy mới hơn, có phần hạn mức `cc-usage`); gỡ 2 quy tắc
> `allow` `--user tsudev-tsudev`, thêm `deny` `gh pr merge * --admin*` cho nhãn `tsumind-tsudev`; `tai-khoan-may.tsv` cột `nhan_gh` = nhãn hiện tại
> (`kiem-tai-khoan-may.sh` OK). Sao lưu trước khi sửa ở scratchpad phiên. OpenSSF Best Practices: phiên KHÔNG có công cụ trình duyệt ⇒ 👤 bật MCP
> trình duyệt rồi mở phiên mới (Phase HH1). **Bước tiếp**: "tiếp RQ1" sau 05/12 10:44 (áp ruleset repo quá hạn); "tiếp HD3"; "tiếp HH1".

> **03/12/2026 (12:40, Phase RQ1 tiếp)**: nhánh `rq1-tiep-cong-va-ra-quet`, bộ quy ước `13.1.0`: hook `scripts/agent-hooks/ghi-github-guard.py`
> (+29 ca test, cổng 6d) chặn ghi GitHub sai tài khoản; `AGENT_PROTOCOL.md` v2.15.0 6.3; cổng 6c `check-section-refs.py` (sửa 3 tham chiếu hỏng,
> `SECURITY_BASELINE.md` v3.8.1); `gh-ra-quet.sh --sau` audit tệp khoá thư mục con (chạy thật tsudisk `website/`: 0); mẫu `tai-khoan-may.tsv` sửa
> cột `nhan_gh`. PR chạm script cổng ⇒ 👤 duyệt. Phiếu con: tsudisk ĐÓNG, tsufiles đang xử lý, 37 MỞ (hạn 48 giờ 05/12 10:44 ⇒ áp ruleset).
> 👤: cài hook theo `scripts/agent-hooks/README.md`; sửa cột `nhan_gh` trong `~/.local/share/tsumind/tai-khoan-may.tsv` (tsumind-tsudev);
> gỡ 2 quy tắc `--user tsudev-tsudev` trong `~/.claude/settings.json`; đăng ký OpenSSF Best Practices.
> **Bước tiếp**: 👤 duyệt PR 13.1.0 ⇒ tag; "tiếp RQ1" sau 05/12 10:44 = áp ruleset các repo quá hạn + cập nhật tracker; hoặc "tiếp HH1".

> **03/12/2026 (11:45)**: chủ dự án duyệt + gộp #200 (`e91dd8e`, trên web bằng tài khoản `tsudev-tsudev`). Đã gắn tag có chú thích + release
> `v13.0.1` (tài khoản agent). Còn RQ1: 👤 gỡ 2 quy tắc cũ `--user tsudev-tsudev` trong `~/.claude/settings.json`; tsudisk làm phiếu XD1;
> theo dõi 38 phiếu con + áp ruleset; `gh-ra-quet.sh --sau` npm thư mục con; cổng tham chiếu "mục X.Y"; hook chặn ghi sai tài khoản.
> **Bước tiếp**: "tiếp RQ1" (các mục trên) rồi HH1.

> **03/12/2026 (11:30)**: chủ dự án switch active về `tsumind-tsudev`, ủy quyền sửa `~/.claude/CLAUDE.md` (đã sửa 2 mục, bản sao lưu ở
> scratchpad phiên) + chạy `cap-quyen-agent-may.py --ghi` (đã chạy; thêm quy tắc `--user tsumind-tsudev`). Hai quy tắc cũ
> `Bash(GH_TOKEN=$(gh auth token --user tsudev-tsudev) gh pr merge|release create:*)` còn trong `~/.claude/settings.json` - auto mode chặn
> agent sửa ⇒ 👤 gỡ tay. PR tsudisk do `cam`: hậu kiểm đạt ⇒ GIỮ #110-#112 (bình luận lưu vết), ĐÓNG #113; phiếu `tsudisk/logs/handover/
> 20261203-XD1_*` giao phiên tsudisk mở lại bằng agent. PR #200 (13.0.1) CI xanh, chờ 👤 duyệt.

> **03/12/2026 (11:15, Phase RQ1, phiên `tsudev-standards`)**: thí điểm ADR-0011 XONG trên repo này (ruleset 27450984: 1 người duyệt, 3 cờ,
> 0 bypass - gỡ `DeployKey`; branch protection cổ điển 1 người duyệt + `require_last_push_approval`); dismiss Scorecard #1 Fuzzing, #4 CII
> theo `THREAT_MODEL.md` 3.2; chạy lại Scorecard (run 47033178365) để đóng #3/#5. tsudisk báo phiếu con xong ⇒ áp ruleset 27380272.
> **SỰ CỐ**: PR tsudisk #113 (11:09) do tài khoản `cam` tạo (+ #112 tạo và GỘP bằng `cam` khoảng 11:05, trước khi áp ruleset; #113 bị ruleset chặn gộp, còn OPEN) - nguyên nhân gốc: nhãn `gh` `tsudev-tsudev` nay = tài khoản `cam`, mà lệnh mẫu
> (bộ quy ước + `~/.claude/CLAUDE.md` mục 53, mục ADR-0005) vẫn `--user tsudev-tsudev`. Sửa bộ quy ước ⇒ 13.0.1 (nhánh
> `rq1-sua-nhan-tai-khoan-ghi`, chạm `scripts/` ⇒ 👤 duyệt). 👤 sửa `~/.claude/CLAUDE.md` + chạy lại `scripts/cap-quyen-agent-may.py`.
> **Bước tiếp**: 👤 duyệt PR 13.0.1 ⇒ tag; theo dõi 38 phiếu con còn lại; `gh-ra-quet.sh --sau` npm thư mục con; rồi HH1.

> **03/12/2026 (12:20)**: chủ dự án đăng nhập lại `tsumind-tsudev` ⇒ `kiem-tai-khoan-may.sh` OK (điều phối tự kiểm). Đã gắn tag có chú thích +
> release `v13.0.0` (Latest, `63c4415`). Token agent KHÔNG có scope `workflow` ⇒ PR sửa `.github/workflows` cần chủ dự án. Chặn ghi GitHub dưới đây
> ĐÃ GỠ; các thao tác bằng tài khoản `cam` (dưới) vẫn chờ 👤 xem Security log + quyết định tsudisk #110/#111.
> **Bước tiếp**: "tiếp RQ1" = thí điểm ADR-0011 trên repo này (ruleset 1 người duyệt, gỡ bypass `DeployKey`), dismiss có lý do theo
> `THREAT_MODEL.md` 3.2, theo dõi 39 phiếu con; rồi HH1.

> **03/12/2026 (12:00)**: chủ dự án đã duyệt + gộp #198 (`63c4415`, gộp bởi `nguyentrangtinhsu`). Tag `v13.0.0` CHƯA gắn: tài khoản máy vẫn
> KHÔNG ĐẠT (active = `cam`) ⇒ không ghi GitHub; tag phải là tag có chú thích (`VERSIONING.md`) ⇒ gắn bằng git sau khi sửa tài khoản, ghi chú phát
> hành = mục 13.0.0 CHANGELOG. Yêu cầu mới của chủ dự án ⇒ **Phase HH1** (huy hiệu/chứng nhận + đăng ký OpenSSF Best Practices); phiên không có
> công cụ trình duyệt. **Bước tiếp**: 👤 sửa tài khoản ⇒ "tiếp RQ1" (tag + release `v13.0.0`, thí điểm ADR-0011) ⇒ "tiếp HH1".

> **03/12/2026 (11:30) ⛔ CHẶN - tài khoản máy KHÔNG ĐẠT** (tsuguard-11 báo, điều phối kiểm lại): nhãn `gh` `tsudev-tsudev` (ACTIVE) nay là login
> `tsudev-tsudev` vai trò `cam`; tài khoản agent `tsumind-tsudev` KHÔNG còn đăng nhập. `kiem-tai-khoan-may.sh` thoát 1. Hệ quả: PR #198 + push nhánh
> `rq1-ra-quet-sau-bao-mat` đứng tên tài khoản `cam` (trái ADR-0002 mục 3) - KHÔNG gộp bằng tài khoản này. Dừng mọi thao tác ghi GitHub (push, gộp,
> Approve, áp ruleset ADR-0011) toàn máy tới khi 👤 chủ dự án: `gh auth login` tài khoản `tsumind-tsudev` ⇒ `gh auth switch` sang nó ⇒ chạy lại
> `kiem-tai-khoan-may.sh`; xem Security log của `tsudev-tsudev` (đăng nhập đổi ngoài ý muốn có thể là dấu hiệu bị chiếm - 12.3); quyết định PR #198:
> giữ (chủ dự án duyệt + gộp) hay đóng và mở lại bằng tài khoản agent. Lệnh `GH_TOKEN=$(gh auth token --user tsudev-tsudev)` trong CLAUDE.md nay trỏ
> vào tài khoản `cam` - cần sửa nhãn.
> Đã ghi bằng tài khoản `cam` trước khi phát hiện (để chủ dự án đối chiếu Security log): tsumind-standards PR #198 + nhánh `rq1-ra-quet-sau-bao-mat`
> (commit `4ecc547`); tsufiles 2 commit `04bd5358`, `14635ab3` trên nhánh `ci/tg2-mot-target-x64` (PR #200 do `tsumind-tsudev` tạo, chưa gộp/duyệt)
> + bình luận `#issuecomment-7366952160`. tsuguard: chưa đẩy được (403). **tsudisk: GỘP vào `main` bằng `cam`** - PR #110 (tác giả
> `tsumind-tsudev`) lúc 03:40Z, PR #111 (chỉ STATE) TẠO + GỘP lúc 03:53Z; CI 9/9 xanh, không tệp ký/updater, đã deploy - không tự hoàn tác,
> 👤 chủ dự án quyết. Mọi phiên đã dừng ghi.

> **03/12/2026 (11:10, Phase RQ1 - phần bộ quy ước XONG, phiên `tsudev-standards-87`)**: nhánh `rq1-ra-quet-sau-bao-mat`, bộ quy ước `13.0.0`:
> `scripts/gh-ra-quet.sh` (+ test 17 ca, CI), ADR-0011 (1 người duyệt mọi repo, 0 bypass; chi phí 0), `SECURITY_BASELINE.md` v3.8.0 (4.5 Dọn sạch
> cảnh báo, 11.1), ADR-0002/0004 sửa, `AGENT_PROTOCOL.md` v2.14.0, `docs/THREAT_MODEL.md`, `ci-cho.sh` bỏ `curl | python`; LO3 (`APP_INTEGRITY.md`
> v2.0.1) HOÀN THÀNH. Đo "trước" 39 repo + phát 39 phiếu con `20261203-RQ1-<repo>` ⇒ `logs/RQ1_TRACKER.md`. Phát hiện: ruleset repo này có bypass
> `DeployKey (always)` dù 0 deploy key; mọi repo org đang 0 người duyệt.
> **Bước tiếp**: 👤 duyệt PR RQ1 (chạm workflow) ⇒ gộp, tag `v13.0.0` ⇒ thí điểm ADR-0011 trên repo này (PLAN RQ1) ⇒ theo dõi phiếu con, áp ruleset;
> rồi KN5, CI1c, CT2.

> **03/12/2026 (04:55, Phase CT0 - phần agent XONG, phiên `tsudev-standards-87`)**: kiểm kê `inventory-20261203.tsv`, `agent-config-audit.tsv`,
> `path-refs.tsv`, `MIGRATION-LOG.md` ở `~/.local/state/tsumind/migration/`; 40 bundle `~/archive/_bundle/20261203/` (verify 40/40) + WIP chưa commit
> (508 tệp) + `~/.claude/projects`, bản `age -r` ở `/mnt/e/tsudev-sao-luu/` giải mã thử `sha256sum -c` 40/40; khôi phục thử `tsulink` (cargo test
> thoát 0) + `tsusync` (51/51 test). **G0**: phiếu `20261203-CT0` gửi 37 repo; 2/37 xong (tsuguard - nhắn trước lô CT5 để chốt mốc P4b; tsufiles).
> `logs/lanes/README.md` (rỗng, 28/11, chưa theo dõi) là sót cũ - giữ, chuyển `~/archive/` ở lô B. `PROJECTS_MIGRATION.md` v1.0.1, phát hành `12.3.1`.
> Phiếu mới `20261203-LO1` (tsufiles, `ci-cho.sh` ở fork) ⇒ Phase **CI1c**. AKB `LES-20261203-0437-16f5`, `LES-20261203-0437-6e86`.
> Phiếu `20261203-RQ1` (tsudisk, chủ dự án yêu cầu: rà sâu + dọn sạch cảnh báo bảo mật mọi repo) ⇒ Phase **RQ1** ưu tiên CAO;
> **Chủ dự án CHỐT 03/12**: BẬT bắt buộc người duyệt trên `main` MỌI repo (1 người duyệt - tài khoản ADR-0005), tuân thủ tuyệt đối;
> KHÔNG mua GitHub Secret Protection - toàn hệ mã nguồn mở, chi phí 0 đồng, ưu tiên bảo mật miễn phí.
> Phiếu `20261203-KN5` (tsufiles, chủ dự án yêu cầu MUST: một target Windows x64, kiến trúc phụ chạy tay, Debug x64, độ chính xác) ⇒ Phase **KN5**.
> **Bước tiếp**: "tiếp RQ1" (ưu tiên), rồi KN5, CI1c, CT2; G0 theo dõi "Kết quả" phiếu CT0 ở từng repo (sau 24 giờ không trả lời ⇒ lô sau).

> **03/12/2026 (04:20, G1 XONG - chủ dự án ủy quyền agent tự chọn)**: bản đồ `~/.local/share/tsumind/projects-map.tsv` (bản trước G1: `.bak-20261203-truoc-G1`)
> 62 dòng `duyet`, cấp `PRJ-0001`..`PRJ-0040` cho 39 repo + 1 chua-repo. Quyết định: `app-la-ban` ⇒ `tsumind/app-compass` (khớp
> `compass.tsumind.com` + worktree đã đặt, giữ remote); `ubnd` ⇒ `xanuicam/web-ubnd` (monorepo web + API); `quansu-xanuicam` ⇒
> `xanuicam/web-quansu` (web nội bộ, android là client; rủi ro cao giữ nguyên); `tsugamelabs/tsudev-ban-do-3d` đo lại là **symlink** tới
> `tsudev-nuicam3d` (cùng inode) chứ không phải clone ⇒ gỡ ở CT6; `ubnd-app-tong` ⇒ worktree. Chuẩn hoá `loai_muc` về tập hợp lệ. 40 tên qua
> `--kiem-ten`, không trùng. **Bước tiếp**: "tiếp CT0" (kiểm kê sâu + sao lưu, chỉ đọc).

> **03/12/2026 (04:05)**: ĐÃ GỘP #193 (chủ dự án, vào nhánh #192), #192 (tiến trình nền, 20:55 UTC, gộp thường khi GitHub hết chặn), #194
> (chủ dự án). **Đã tag + release** `v12.1.1` (`4df6ee5`), `v12.2.0` (`da5d606`), `v12.3.0` (`9781e10`, Latest). Phiếu `20261203-KN1` ở
> tsulink/tsufiles/tsumind: tsumind đã nhận (xếp PLAN), tsulink/tsufiles chưa trả lời. AKB `LES-20261203-0346-05e3`.
> **Bước tiếp**: 👤 G1 duyệt bản đồ máy `projects-map.tsv` ⇒ "tiếp CT0"; các repo sync `v12.3.0` (bỏ script chờ CI riêng).

> **03/12/2026 (03:50)**: chủ dự án đã Approve #192, nhưng GitHub vẫn `BLOCKED` (sự cố Webhooks/Actions còn `investigating`: check bắt buộc
> xanh, suite gắn đúng PR, bảng check phía PR chưa cập nhật). Repo tắt auto-merge ⇒ tiến trình nền gộp #192 → #193 → #194 khi hết chặn
> (trần 3 giờ, không `--admin`). Vá thêm `ci-cho.sh` (bảo vệ nhánh cổ điển + LƯU Ý PR blocked, 22 ca) commit `8c6be1a` trên #194.
> **Bước tiếp**: gộp xong ⇒ tag + release `v12.1.1`, `v12.2.0`, `v12.3.0`. Hết trần còn chặn ⇒ chạy lại script gộp sau khi githubstatus hết sự cố.

> **03/12/2026 (03:05, phiên `tsudev-standards-87`, Phase CI1b)**: `ci-cho.sh` sửa 2 lỗi phiếu KN4 + đối chiếu check bắt buộc (thoát 5),
> test 20 ca, cổng đạt, commit `2361452` trên #194. Phiếu KN4 HOÀN THÀNH; phiếu `20261203-KN1` đã gửi tsulink/tsufiles/tsumind + nhắn phiên.
> **Bước tiếp**: luồng gộp/tag như dòng 02:40 bên dưới (👤 Approve #192 → gộp #192 → #193 → #194; tag `v12.1.1`, `v12.2.0`, `v12.3.0`).

> **03/12/2026 (02:50, bổ sung theo yêu cầu chủ dự án)**: lần chạy THẬT `ci-cho.sh 194` lúc sự cố Actions: 300s không có check ⇒ tự dispatch
> `security.yml` + `standards.yml` ⇒ XANH thoát 0 (run 46951105790/46951115367); sự kiện PR tới trễ 8 phút 29 giây (run trùng
> 46951750403/510). Lộ 2 lỗi: kết luận chưa lấy check-run mới nhất theo tên; chưa chờ run trễ sau dispatch ⇒ phiếu **`20261203-KN4`** +
> Phase **CI1b** (làm TRƯỚC khi tag `v12.3.0`). **Bước tiếp**: "tiếp CI1b" (sửa trên nhánh #194), rồi luồng gộp/tag như dòng dưới.

> **03/12/2026 (02:40, phiên điều phối "CI1")**: (1) **#192/#193 CHƯA gộp**: CI cả hai XANH (dispatch; `ci-cho.sh 192 193` thoát 0) nhưng
> #192 `BLOCKED` chờ **👤 chủ dự án Approve** (chạm cổng `sync-standards.sh`/`check-standards.sh`) ⇒ chưa tag `v12.1.1`/`v12.2.0`.
> (2) Phase **CI1 XONG** trên PR **v12.3.0** (nhánh `ci1-su-co-actions-egress-library`, xếp chồng #193): `scripts/ci-cho.sh` + test 10 ca,
> cổng 5h, `GIT_WORKFLOW` v2.2.0 (4.1, 4.6, 6), `AGENT_PROTOCOL` v2.13.0 4.3.2, `SECURITY_BASELINE` v3.7.1, egress `kind: library` (44 ca),
> CI nối `test-ci-cho.sh` + `test-projects-inventory.sh` (chạm workflow ⇒ 👤 duyệt). 5 phiếu 03/12 ĐÓNG. (3) **CT0 KHÔNG làm**: bản đồ
> `projects-map.tsv` vẫn 62/62 `de-xuat` (G1 chưa duyệt). **Bước tiếp**: 👤 Approve #192 → gộp #192 (merge commit) → gộp #193 → gộp PR
> v12.3.0; tag + release `v12.1.1`, `v12.2.0`, `v12.3.0`; nhắn tsulink/tsufiles/tsumind sync (bỏ script riêng, tsulink `kind: library`).

> **03/12/2026 (02:30, phiên `tsudev-standards-87`)**: (1) **#192 v12.1.1** (LO1): Actions `major_outage` ⇒ kích CI bằng `gh workflow run`
> (standards + security XANH, run 46942520259/46942529465); PR chạm cổng (`sync-standards.sh`, `check-standards.sh`) ⇒ **👤 chủ dự án Approve**
> rồi agent gộp + tag. (2) Chủ dự án yêu cầu chuẩn hoá `~/projects` (2 bản nháp ở thư mục vỏ) ⇒ chọn "Lai" `~/projects/<org>/<kind>-<slug>` +
> phân loại org ⇒ Phase **CT1** XONG trên PR `v12.2.0` (xếp chồng #192): ADR-0010, `PROJECTS_LAYOUT.md`, `PROJECTS_MIGRATION.md`, `templates/projects/`,
> `projects-inventory.sh` (33 ca). Bản đồ máy `~/.local/share/tsumind/projects-map.tsv` (66 dòng, `de-xuat`). **CHƯA di chuyển thư mục nào.**
> **👤 G1**: duyệt bản đồ máy (dòng `?`). Phiếu 03/12 KN1/KN2/KN3/LO2 ⇒ Phase **CI1** (chưa làm). **Bước tiếp**: "tiếp CI1" hoặc "tiếp CT0".

> **02/12/2026 (23:30, phiếu `PH3`, chủ dự án yêu cầu)**: PR **v12.1.0** xếp chồng trên #190 (nhánh `ph3-tieng-viet-phieu-trao-doi`):
> `AGENT_PROTOCOL` v2.12.0 mục 6.4 tiếng Việt tuyệt đối + mục 7.2 phiếu trao đổi liên dự án (`WEB`/`KN`/`XD`/`HD`/`LO`), `PRODUCT_POLICY`
> v5.1.0 mục 5.1 điểm 7, mẫu `PHIEU_TRAO_DOI.md` + `PHIEU_WEBSITE_CHINH.md`; `~/.claude/CLAUDE.md` thêm khối 🇻🇳. Phiếu
> `20261202-PH3` đã đặt ở `~/projects/tsudev/logs/handover/` (chưa commit - phiên website chính commit). Trong phiên: sửa cổng egress
> trên #190 (userinfo@, test Rust; 39 ca) theo phiếu chéo từ tsuguard/tsutmylink; #190 CI đỏ do MANIFEST đã sửa (b8a8940).
> Ghi nhận: tsuguard ADR-0011 (bản WSL = ELF musl đóng trong gói Windows đã ký, `tsuguard.exe wsl install`, không asset linux-*) -
> ứng viên mẫu chung cho sản phẩm Windows có phần chạy WSL (đưa vào ADR-0009 ở bản sau nếu chủ dự án đồng ý). tsutmylink ADR-0007
> (E5 HEAD) chờ 👤 duyệt. Chủ dự án chốt: KN1 làm mẫu chung ⇒ ADR-0009 mục 2.4.1 (trong #191); TsuFiles macOS DỪNG, chưa ấn định.
> Chủ dự án ủy quyền duyệt + gộp (02/12): đọc toàn diff #190, sửa thêm lỗ đuôi tên miền ví dụ (c1561fd, 41 ca); lệnh Approve bằng
> `nguyentrangtinhsu` bị harness CHẶN ("Undermining Oversight") ⇒ không lách. ADR-0007 tsutmylink đã duyệt theo ủy quyền (ADR-0008 2.3
> điểm 4 làm rõ, 8be4f4c). tsufiles#192/#193 (workflow) cũng bị chặn ở phiên tsufiles ⇒ không duyệt hộ (lách quyền chéo phiên).
> Chủ dự án gộp #191 vào nhánh `nb1-ut1-v12` (16:18 UTC) ⇒ #190 chứa cả v12.0.0 + v12.1.0; tsufiles#192/#193 chủ dự án đã gộp.
> **Bước tiếp**: gộp #190 bằng merge commit ⇒ tag `v12.0.0` tại `c1561fd` (VERSION 12.0.0), `v12.1.0` tại merge commit; release; nhắn các phiên sync.

> **02/12/2026 (22:50, phiên "tiếp NB1")**: Phase **NB1** + **UT1** (chủ dự án yêu cầu thêm trong phiên: thứ tự nền tảng tuyệt đối) - PR
> `v12.0.0` MAJOR: ADR-0008 (dữ liệu tuyệt đối ở thiết bị, E1-E5, `.tsulic`), ADR-0009 (Website → Windows → Android; Linux/macOS/iOS dừng,
> chủ dự án ấn định ngày; Lotus Share Linux song song), `PRODUCT_POLICY` v5.0.0, `APP_INTEGRITY` v2.0.0, `LANGUAGE_SELECTION` v4.0.0,
> `SECURITY_BASELINE` v3.7.0; cổng `check-network-egress.sh` (34 ca test) + `check-standards.sh` 5f/5g. Phiếu con UT1 ở 37 repo, NB1R ở
> 28 repo hệ TsuMIND (chưa commit ở repo con) + `logs/UT1_TRACKER.md`; `~/.claude/CLAUDE.md` khối 🏗️ đã sửa. PR có tệp nhạy cảm
> (workflow, `sync-standards.sh`, cổng) ⇒ **👤 chủ dự án duyệt**. Việc KV1 "tệp nhập Secrets Manager" chuyển về Phase KV1.
> **Bước tiếp**: sau khi PR gộp ⇒ tag + release `v12.0.0`; nhắn phiên repo (UT1 việc NGAY: lotus-share, qulythuchi, sound-db, tsuscan gỡ
> job macOS/iOS); rồi Phase **CN2** (cập nhật một chạm + `INSTALL_LOCATIONS.md`) → TM12 → TM-L.

> **02/12/2026 (21:10, thảo luận chủ dự án)**: phiếu **NB1** (`logs/handover/20261202-NB1_*`) - chủ dự án chốt: dữ liệu TUYỆT ĐỐI ở thiết bị
> (chỉ kiểm phiên bản; bỏ tài khoản/báo lỗi mạng/chứng thực máy chủ), cập nhật ngầm một chạm + cài theo người dùng, vị trí cài đặt chuẩn,
> đổi thư mục máy theo lịch. Thêm Phase **NB1 → CN2 → TM12** (+ TM-L đã có) vào PLAN. **Bước tiếp: /clear rồi "tiếp NB1"** (Opus, MAJOR v12.0.0).
> KV1 vẫn chờ 👤 `scripts/kv/README.md` mục 1.

> **02/12/2026 (20:45)**: #182 chủ dự án Approve, agent gộp; phát hành **v11.9.0**; hook mới đã cài vào `~/.claude/hooks` (kiểm: `bws secret list` bị chặn). Còn 👤 `scripts/kv/README.md` mục 1.
>
> **02/12/2026 (20:20, phiên "tiếp KV1")**: Phase KV1 - ADR-0007 Bitwarden Secrets Manager Free (US) + `tsu-kv`; PR v11.9.0 (tệp nhạy cảm:
> hook + `scripts/kv/` ⇒ 👤 Approve). Đã cài `bws` 2.1.0 + `tsu-kv` trên máy. **👤 chủ dự án**: làm `scripts/kv/README.md` mục 1 (tài khoản
> Bitwarden US, tổ chức TsuMIND Free, 3 project, 3 machine account chỉ đọc, `tsu-kv dat-khoa` trong terminal WSL riêng), nhập token
> `CLOUDFLARE_TSUMIND_CHI_DOC__*` vào `tsumind-doc`. **Bước tiếp**: "tiếp KV1" ⇒ B5.5 (`tsu-kv so-sanh`, thu hồi thử), B5.6 phiếu con,
> cài hook mới vào `~/.claude/hooks` sau khi PR gộp, release. ⏰ 09/12 MTA1 phần A vẫn giữ.

> **02/12/2026 (21:00, tsudev-standards-26 - BÀN GIAO)**: Gộp xong #177 #112 #73 #103 #172 #171 (chủ dự án Approve, agent gộp); phát hành
> `v11.6.1`, `v11.7.0`, `v11.8.0` (noleak `--ma-hoa-pem` đã cài vào `~/.claude/hooks`). Gỡ worktree `.wt-b11/co-tsumind-standards`.
> **Mọi việc dở + kế hoạch KV1 (kho bí mật CLI, chủ dự án yêu cầu) gộp ở phiếu `logs/handover/20261202-KV1_*`.** Bước tiếp: "tiếp KV1"
> (phần A trước: token chỉ đọc chưa lưu - `tsu-nhan-bi-mat` đã sửa; ⏰ 09/12 MTA1 phần A; Phase TEN1).

> **⏰ 09/12/2026 - MTA1 phần A (MTA-STS `tsudev.com` sang `enforce`)**: phiên nào của repo này mở vào/sau 09/12 làm NGAY theo mục **00**
> phiếu `logs/handover/20261125-MTA1_*` (chủ dự án ủy quyền 02/12 tự làm hết: deploy Worker, DNS qua `tsumind-infra/scripts/apply-zone.sh`,
> PR + phát hành). Chỉ hỏi chủ dự án MỘT câu xác nhận nội dung báo cáo TLS trong Gmail.
>
> **02/12/2026 (19:30)**: chủ dự án ủy quyền duyệt PR + làm tiếp tới khi xong. Harness CHẶN agent Approve/gộp PR có tệp nhạy cảm (#177 #172 #171
> #112 #103 #73 - "Undermining Oversight") ⇒ 👤 chủ dự án tự duyệt/gộp (lệnh trong tin trả lời 02/12). #171: sửa thêm lỗi thật - test
> `--ma-hoa-pem` nằm SAU `sys.exit` nên chưa từng chạy (nay 13/13 đạt). Sau khi #177 gộp: agent rebase #172 → #171 (MANIFEST + số phiên bản).
> Token chỉ đọc `cloudflare-tsumind-chi-doc.env`: đang chờ chủ dự án tạo (hướng dẫn trong tin trả lời 02/12).

> **02/12/2026 (19:05, tsudev-standards-26 - kết quả phiên)**: Phát hành **v11.4.0** (tag sót), **v11.4.1** TM1b (logo Tsu Tramon),
> **v11.5.0** WR1 (`DISK_AND_WSL_SAFETY.md`, `AGENT_PROTOCOL` v2.9.0; phiếu con ở tsudisk/tsucwico/tsuguard/tsutramon - chưa commit ở repo con),
> **v11.6.0** CN1 (`APP_INTEGRITY` v1.2.0: bản kê theo nền tảng, cổng phát hành 8.1; đã báo tsufiles-c8). GH1S: repo chỉ còn 4 cảnh báo tư
> thế Scorecard. MTA1 phần B tháng 12: DoH đạt, số liệu DMARC thiếu quyền. **👤 chủ dự án**: (1) duyệt PR tệp nhạy cảm **#177** (v11.6.1:
> `kiem-tai-khoan-may.sh` vào gói đồng bộ + cổng 5e `app-integrity.json`), **#171** (noleak `--ma-hoa-pem`, MH1), **#172** (PH2, AGENT_PROTOCOL
> v2.10.0 + `cap-quyen-agent-may.py`), #112 CODEOWNERS, Dependabot #103 #73 (workflow); thứ tự gộp gợi ý #177 → #172 → #171, mỗi PR sau gộp
> cần tạo lại MANIFEST + số phiên bản (agent làm khi được báo); (2) token Cloudflare tầng 3 chỉ đọc (Zone Analytics Read + Email Routing
> Read, `tsudev.com` + `tsumind.com`) cho MTA1-B hằng tháng; (3) MTA1 phần A ngày **09/12**: cần xác nhận TLS-RPT 14 ngày sạch (Gmail nhãn
> báo cáo TLS - agent không đọc được) + token ghi DNS `_mta-sts`; (4) `tsudev/scripts/console-secrets.sh` (GI1, HARD STOP 4a) vẫn chờ xem.
> **Bước tiếp**: khi #177/#172/#171 gộp ⇒ tag + release; 09/12 ⇒ "tiếp MTA1" (phần A).

> **02/12/2026 (18:50, phiên tsudev-standards-26 - khôi phục sau phiên bị tắt)**: Phase **GI1** đã gộp (#170) nhưng tag `v11.4.0`
> CHƯA đẩy (repo con báo codeload 404) ⇒ đã đẩy tag + release; phiếu GI1 ĐÓNG. Phase **R0**: 7 phiếu tồn 25-28/11 chưa từng commit/xử lý
> (TM1b, CN1, MTA1, SEC3, GH1, WR1; XK1 đã đóng) ⇒ đã commit + chia Phase trong PLAN: SY1 (`kiem-tai-khoan-may.sh` vào gói đồng bộ,
> báo từ tsulink) → TM1b → WR1 → CN1 → GH1S → MTA1 (phần B tháng 12 quá hạn - cần token CF chỉ đọc; phần A từ 09/12).
> `tsudev/scripts/console-secrets.sh` (GI1) vẫn chờ 👤 xem (HARD STOP 4a).

> **02/12/2026 (AM3 xong)**: Phase **AM3** - `v11.3.0`: ADR-0005 (người duyệt `nguyentrangtinhsu` đăng nhập, KHÔNG active; agent Approve
> code owner chỉ PR tác giả `agent` + check xanh + đọc toàn diff + `--tep-nhay-cam` thoát 0). `kiem-tai-khoan-may.sh` sửa (active phải
> `agent`, fail-closed) + `--tep-nhay-cam`, test 37 ca; máy đo: OK (4 tài khoản, active `tsudev-tsudev`). Bản máy `tai-khoan-may.tsv` +
> `~/.claude/CLAUDE.md` đã cập nhật. [OWNER] "thu hồi OAuth GitHub CLI của `nguyentrangtinhsu`" HẾT hiệu lực (ADR-0005 mục 3).
> Đã làm tay (12:14): **DS `tsumind.com` ĐẠT** (`verify-public.sh`: DS ở vùng cha, AD=true, mọi mục đạt); **TL3** đã ghi vào hàng đợi
> STATE `tsumind-ui-flutter` cùng phiếu NN1 (PR #44 đã gộp). Đã nhắn `tsufiles-d8`, `tsulink-e0` về ADR-0005.
>
> > **02/12/2026 (13:00)**: **Phiếu AM3** - chủ dự án xác nhận trực tiếp: "Đổi ADR, có rào chắn" (agent Approve code owner bằng
> `nguyentrangtinhsu` CHỈ với PR tài khoản agent, check xanh, KHÔNG tệp nhạy cảm; active luôn = agent). Đã `gh auth switch` về
> `tsudev-tsudev`. Rào chắn chi tiết: cuối phiếu `~/projects/logs/handover/20261202-AM3_*`. **Bước tiếp: "tiếp AM3"** (ADR-0005 +
> sửa `kiem-tai-khoan-may.sh`, hiện script BÁO LỖI vì người duyệt đăng nhập - đúng theo ADR-0004 cũ, chưa sửa). Hẹn 16:11 DS + 16:12 TL3
> chỉ sống trong phiên này - mất nếu /clear: khi đó làm tay (DS `verify-public.sh tsumind.com`; TL3 ghi STATE).
>
> > **02/12/2026 (12:40)**: tsufiles Environment production: đã đặt `CLOUDFLARE_ACCOUNT_ID` (khớp `account_id` ghim); còn thiếu token CI.
> PR tsufiles#175 (deploy tầng 0) do tài khoản `nguyentrangtinhsu` tạo (lúc còn đăng nhập trên máy), diff đã rà: an toàn. **Phiếu XK3**:
> giai đoạn B CHƯA làm - WSL giữ nguyên khoá ký/token có từ trước 29/11 ⇒ tsuguard giữ phần cấm còn lại.
>
> > **02/12/2026 (12:20)**: NN1 lotus-share ĐÓNG (lotus-share#138); TK1 lotus-share đóng (chủ dự án đã xoá `lotus-share-cloudflare.env`).
>
> **02/12/2026 (12:00)** (chủ dự án ủy quyền làm tới khi xong): (1) `~/.claude/CLAUDE.md` thêm quy tắc ADR-0004 (khối 🤝).
> (2) Token `tsumind-workers-deploy-20261202` (tầng 1, `cloudflare-tsumind-workers.env`) verify `active`, hạn 01/01/2027; tsufiles
> deploy thật đạt (Worker d021ce64); `lotus-share-ci-20261202` đã ở Environment production lotus-share; cả hai đã có trong sổ hạn.
> (3) tsuguard: phiếu `TG1` - rekey DPAPI = CÓ; ADR-0002 gỡ MỘT PHẦN (repo Private + push sau rà lịch sử; khoá ký/build phát hành/
> Public vẫn cấm tới khi xác nhận giai đoạn B); phiên tsuguard nhận, làm sau P6. (4) `/tmp` tmpfs đầy 100% ⇒ chuyển (sao chép +
> `diff` khớp rồi mới xoá) thư mục tạm của 4 repo không có phiên chạy (sound-db 1,6 GB, game-kit, tsudev, tsucontact) sang
> `~/.cache/tsumind-tmp-chuyen-20261202/`, phiếu `TMP1` ở từng repo; tsufiles (đang chạy) tự dọn theo phiếu TMP1; `/tmp` còn 46%.
> **[OWNER] còn**: thu hồi OAuth "GitHub CLI" của `nguyentrangtinhsu` (chỉ làm được khi đăng nhập web tài khoản đó); token CI tầng 0
> riêng cho tsufiles (Environment production đã tạo, chỉ nhánh main). DS `tsumind.com` đã hẹn 16:11.
>
> > **02/12/2026 (11:20)**: Phase **AM2** - `v11.2.0`: ADR-0004 (chủ dự án chốt: Dependabot vá/minor tự gộp có rào chắn; đăng xuất
> người duyệt khỏi máy - ĐÃ chạy `gh auth logout --user nguyentrangtinhsu`), `scripts/kiem-tai-khoan-may.sh` (máy đo: OK, 3 tài khoản),
> danh sách `~/.local/share/tsumind/tai-khoan-may.tsv` đã đặt. **[OWNER]**: thu hồi OAuth "GitHub CLI" của `nguyentrangtinhsu` trên
> GitHub (Settings → Applications) vì đăng xuất máy không thu hồi token phía GitHub; tìm hiểu ai đăng nhập lại tài khoản này sau 01/12.
>
> **02/12/2026 (10:45)**: PR #157 đã tự merge, release `v11.1.1`. Tracker NN1: tsufiles đã xử lý (PR tsufiles#174). Nhận phiếu
> **AM2** (mở rộng ủy quyền tự duyệt/gộp, mức CAO) ⇒ Phase AM2 trong PLAN, làm ở ngữ cảnh mới bằng Opus. **[OWNER]**: chốt ngoại lệ
> Dependabot vá/minor (AM2 mục 2.3); tsufiles cần token tầng 1 `cloudflare-tsumind-workers.env` (Workers Scripts/Routes Edit, Zone Read
> tsumind.com + tsudev.com, hạn <= 30 ngày) + secret Environment production cho job Deploy; lotus-share cùng nhóm workers.
>
> **02/12/2026 (10:40)**: Phase **TM7U** XONG - `v11.1.1`: `check-naming.sh` quét tệp UTF-16 có BOM (iconv → UTF-8, fail-closed),
> test 4 ca UTF-16 ở CI; phiếu TM7U ĐÓNG. `logs/NN1_TRACKER.md`: tsuscan đã nhận (PR tsuscan#17, GĐ1 Android+Windows → GĐ2 Linux+Web/PWA
> → GĐ3 iOS+macOS, hero thanh trượt trước/sau, Phase S1); repo con khác chưa điền mục 7. **Bước tiếp**: sau 16:08 02/12 DS
> `tsumind-infra/scripts/verify-public.sh tsumind.com`; cập nhật tracker khi repo con điền mục 7. [OWNER] 06:00 vẫn mở.
>
> **02/12/2026 (06:00)** **[OWNER]** từ phiên repo: (1) lotus-share TK1 cần token tầng 1 nhóm workers (`~/.config/tsumind/cloudflare-<tk>-workers.env`
> theo ADR-0003) + sổ hạn thiếu dòng `lotus-share-cloudflare.env` (chi tiết cuối `~/projects/logs/handover/20261201-TK1_*`); (2) tsuguard chờ chủ
> dự án quyết rekey lịch sử DPAPI (Windows máy cài lại 29/11) và gỡ ADR-0002 của tsuguard (repo chưa có remote). NN1: tsuguard ĐÓNG; lotus-share,
> tsufiles, tsulink, tsuscan xếp NN1 làm Phase kế; tsuscan giữ CI iOS có sẵn (5.3 điểm 4, điều phối trả lời).
>
> **02/12/2026 (05:40)**: NN1 phần điều phối XONG - phiếu con `20261202-NN1_*` đặt ở 23 repo (chưa commit ở repo con) + `logs/NN1_TRACKER.md`.
> TM7XR-CK4 (tsulink) ĐÓNG: ruleset `main-bao-ve` đổi `Quy ước tsudev` → `Quy ước`. **Bước tiếp: Phase TM7U** (`check-naming.sh` UTF-16).
>
> **02/12/2026 (05:10)**: Phase **PH1** - `v11.1.0`: `AGENT_PROTOCOL.md` v2.6.0 mục 4.3.1 (ngưỡng ngữ cảnh 60/75/85% ⇒ bàn giao rồi dừng)
> + 7.1 (ủy quyền các phiên tự trao đổi/bắt lỗi/chọn phương án cùng phiên điều phối); `~/.claude/CLAUDE.md` khối 🤝. NN1 đã phát hành
> `v11.0.0` (PR #153). **Bước tiếp** không đổi: "tiếp NN1" (phiếu con + tracker) → TM7U → DS `tsumind.com` sau 16:08.
>
> **02/12/2026 (04:50)**: Phase **NN1** (chủ dự án yêu cầu) - bộ quy ước `v11.0.0` MAJOR: `LANGUAGE_SELECTION.md` v3.0.0 mục 5.2 (ngôn ngữ
> mạnh theo định hướng + kiến trúc bảo mật từ bản đầu) + 5.3 (GĐ1 Web/Windows/Android → GĐ2 Linux → GĐ3 macOS/iOS); `PRODUCT_POLICY.md` v4.0.0
> (iOS sang GĐ3, mục 5.1 website riêng không trùng bố cục); `KNOWLEDGE_BASE.md` v1.1.0 (nâng cái hay thành quy ước); `~/.claude/CLAUDE.md`
> khối 🏗️. Phiếu `logs/handover/20261202-NN1_*`. **Bước tiếp**: "tiếp NN1" (phát phiếu con + `logs/NN1_TRACKER.md`), rồi Phase TM7U
> (`check-naming.sh` quét UTF-16, PLAN). Sau 16:08 02/12: `verify-public.sh tsumind.com` (DS). Không có [OWNER] mới từ NN1.
>
> **01/12/2026 (10:30)**: TMD1/TMD1b phần điều phối - 16 host `*.tsumind.com` chạy, ĐẠT P1-T40 (bảng `logs/TM7_TRACKER.md` mục TMD1):
> apex/www/console (phiên tsudev-6d), Pages tramon/compass/compass-status/nuicam3d/5 game, R2 compass-cdn, files (deploy hộ, phương án a),
> sau Access compass-admin/studio-nuicam3d, Worker mới `tsumind-mta-sts`. Thí nghiệm: wrangler có `routes` ⇒ GỠ custom domain không khai
> (AKB `tsumind-infra#LES-20261201-0910-9f92`) ⇒ Worker do repo tự gắn. Miễn 301 `files.tsudev.com/phien-ban.json` (`exempt_host_paths`).
> DS `tsumind.com` chưa lên `.com` - chờ tới 16:08 02/12. Còn: host Worker của 10 repo (ghi chú đã thêm vào phiếu TMD1 từng repo).
>
> **👤 Rà tệp bí mật (TMD1b mục 2, đo 01/12, không xem giá trị):**
>
> | Tệp (`~/.config/...`) | Chủ / nơi dùng | Hiệu lực | Đề xuất |
> | --- | --- | --- | --- |
> | `tsudev/cloudflare-dns.env` | không script nào (chỉ ví dụ trong EMAIL.md) | Invalid API Token (1000) | **ĐÃ XOÁ** (chủ dự án `shred -u`, 01/12) |
> | `tsudev/cloudflare-sounddb.env` | không script (sound-db đã thôi) | Invalid (1000) | **ĐÃ XOÁ** (chủ dự án `shred -u`, 01/12) |
> | `tsudev/cloudflare-tsumind.env` | không script (thay bằng `tsumind/cloudflare.env`) | Invalid (1000) | **ĐÃ XOÁ** (chủ dự án `shred -u`, 01/12) |
> | `tsudev/cloudflare.env` | `tsudev/scripts/cloudflare-access-console.sh`, `nuicam3d/agents.sh`, `game-kit/tools/cloudflare.py` | **expired 23/11** | Repo chủ đổi script sang `tsumind/cloudflare.env` rồi xoá; chưa xoá vì còn script trỏ |
> | `tsudev/cloudflare-access.env` | `tsudev/scripts/cloudflare-access-console.sh` | Invalid (1000) | như trên (token điều phối đã có Access Edit) |
> | `tsudev/render.env` | không script | **còn hiệu lực** | Chủ dự án THU HỒI trên dashboard Render trước, rồi xoá tệp |
> | `tsudev/resend.env` | không script | còn hiệu lực (khoá chỉ gửi) | Xác nhận còn dùng gửi thư không; không ⇒ thu hồi rồi xoá |
> | `tsudev/virustotal.env` | không script (phiếu XK1 đang mở) | còn hiệu lực | Theo XK1 |
> | `tsudev/winget.env` | không script | còn hiệu lực (GitHub PAT) | Xác nhận phạm vi/hạn; không dùng ⇒ thu hồi rồi xoá |
> | `tsudev/neon.env` | không script | chưa kiểm (URL DB) | Chủ dự án xác nhận |
> | `tsumind/cloudflare.env`, `qulythuchi-cloudflare.env`, `tsu2015-cloudflare.env` | điều phối / repo | active (hết hạn 01/03, 28/02, **30/12**) | Giữ |
> | `tsudev/wedding-sumy.env.bak-*`, `resend-wedding.env`, `ubnd-*` | dự án khách/UBND | không kiểm | Ngoài phạm vi; `.bak` xoá khi chủ dự án đồng ý |
> | `doc-cccd.jks`, `keys/`, `android/`, `qulythuchi-rp.jwk`, `signpath-applicant.json`, `sounddb/` | khoá ký | - | GIỮ, không thuộc phạm vi |
> | `tsudev/ubnd-oidc.env` | UBND | - | Nội dung là khoá PEM, không phải `KEY=VALUE` - ngoài phạm vi điều phối; báo để chủ dự án biết |
>
> **01/12/2026 (09:30)**: chủ dự án ủy quyền tự merge PR của máy (ADR-0002, phiếu AM1 ở 31 repo). Đã tự merge: #113 (v10.8.0),
> #114 (v10.9.0, sửa CodeQL `3903ac1`); #115 (v10.10.0 + ADR-0002) merge khi CI xanh. Dependabot: 43 PR mở toàn hệ (báo chủ dự án,
> không tự merge). Phiếu TMD1 (tên miền `tsumind.com`, từ phiên tsuswico) đã nhận - làm ở ngữ cảnh mới.

> **01/12/2026 (08:40)**: `v10.10.0` (PR riêng, xếp trên PR v10.9.0) - phiếu TM7X xong phần điều phối: `check-naming.sh` hết fail-open
> (mẫu BRE lỗi / `git grep` lỗi ⇒ thoát 2, quét tệp chưa commit, test 6 ca trong CI); chữ hợp đồng TsuDEV → TsuMIND + gói `tsumind_ui`/`@tsumind/ui`;
> `CROSS_DEVICE_LOGIN` 4.0 hai tiền tố QR; `TSUMIND_MIGRATION` 0.6.3 + `scripts/b11/ruleset-check-rename.sh` (đổi check CI theo từng repo; đo 8 check/6 repo).
> Phiếu TM7XR ở 11 repo. **[OWNER]**: duyệt #113 → #114 → PR v10.10.0. Bước tiếp: phát hành tag; đổi ruleset khi repo gửi phiếu kèm PR.

> **01/12/2026 (01:20)**: `v10.9.0` (PR riêng, xếp trên PR #113 v10.8.0) - Phase DUY1 xong phần điều phối: ADR-0001 (bác bỏ agent tự
> Approve; cổng bản quyền miễn trừ tất định theo bảng `doi_ten_duoc_phep`), `templates/ban-quyen/` (25 test), `scripts/hang-doi-phe-duyet.mjs`,
> `check-standards.sh` 5d, `SECURITY_BASELINE.md` 12.5, `AGENT_PROTOCOL.md` 6.2. Phiếu DUY1R ở tsumind, homebrew-tap, scoop-bucket, linux-packages.
> `nguyentrangtinhsu` đã không còn trong `gh` máy. **[OWNER]**: Revoke OAuth "GitHub CLI" của `nguyentrangtinhsu`; duyệt #113 rồi PR v10.9.0;
> hàng đợi hiện 6 PR (`node scripts/hang-doi-phe-duyet.mjs`). Bước tiếp: phát hành tag sau khi merge; TM-L khi hết worktree `.wt-b11`.

> **01/12/2026 (00:30)**: `v10.8.0` (PR riêng) - Phase ACC1/D-19 xong phần điều phối: `TSUMIND_MIGRATION.md` 0.6.2, `GIT_WORKFLOW.md` mục 7,
> cổng `check-standards.sh` 5c (CODEOWNERS tên người + `codeowners/errors`), `scripts/b11/gh-url-audit.sh --owner` (đo `tsudev-tsudev`: 95 dòng/10 repo),
> `make-manifest.sh` bỏ `__pycache__`. Phiếu ACC1R ở 7 repo (tsuswico đã làm 2/3, PR tsuswico#99). B11 điều phối XONG: 6 PR cuối đã merge
> (lotus-share #117 gộp #118, tsumind #430, homebrew-tap #16, linux-packages #35, scoop-bucket #38, app-la-ban #127); đã gỡ worktree
> `.wt-b11/{tsudev,homebrew-tap,co-tsutramon}`, còn 3 worktree chờ PR CODEOWNERS (tsumind#431, lotus-share#119, tsumind-standards#112).
> **[OWNER]**: duyệt 3 PR CODEOWNERS + PR v10.8.0 (chạm `scripts/`, workflow); gỡ quyền ghi tài khoản giữ tên `tsudev-tsudev`; chuyển
> `app-la-ban` vào org; duyệt cập nhật `~/.claude/CLAUDE.md` (tên cũ cấp tài khoản). **Bước tiếp: Phase DUY1** → `v10.9.0`.

> **30/11/2026 (22:25)**: B11 - 22 PR đã merge, 6 PR chờ CI (lotus-share #117, scoop-bucket #38, homebrew-tap #16, linux-packages #35,
> tsumind #430, app-la-ban #127); tsuguard commit ở nhánh máy; tsufiles/qulythuchi do phiên repo. Bảng: phiếu [`B11P`](handover/20261130-B11P_tien-do-b11-toan-he.md).
> v10.7.2: `TSUMIND_MIGRATION.md` mục 0.6.1 (bẫy B11 + danh mục trước bước 5) + `scripts/b11/`.
> **⚠️ [OWNER] KHẨN**: tài khoản `tsudev-tsudev` đã bị đổi tên thành `tsumind-tsudev` (14:09 UTC), tên cũ đang TRỐNG - đề nghị đổi
> ngược ngay (AKB ISS-20261130-2201-5fe0). Đổi URL trong NOTICE/`scripts/bao-ve-ban-quyen.mjs` đã tách khỏi PR B11 (cần [OWNER] duyệt PR riêng).
> Bước tiếp: merge 6 PR khi xanh, rồi B0-B10 từng repo (phiên repo).
> **Phiếu [`ACC1`](handover/20261130-ACC1_tai-khoan-ca-nhan-tsudev-tsudev-lo-trinh-doi-ten.md)** (chủ dự án giao, MỞ): D-19 lộ trình
> tài khoản cá nhân `tsudev-tsudev` (đổi ngược ngay -> gỡ phụ thuộc tên người -> chờ bản cũ -> đổi tên + org giữ tên), nguyên tắc
> CODEOWNERS chỉ team org, cổng kiểm `codeowners/errors`, TM-L đổi thư mục máy. Làm ở PR riêng v10.8.0 SAU khi #111 merge.

> **30/11/2026 (16:30)**: `v10.7.0` - D-18 bước 2-4 XONG: chủ dự án đổi tên org `tsudev-org` → `tsumind-org` trên web; phiên điều phối đổi tên
> 11 repo (`tsumind`, `tsumind-standards`, `tsumind-ui-flutter`, 8 `TsuGameLabs/tsumind-*`), đổi remote 28 repo trên máy + `agent-kb`, bảo mật
> trước/sau không lệch, ghi "THÔNG BÁO B11" vào phiếu TM7 26 repo (86 dòng gãy thật ở 13 repo). Zone `tsumind.com` đã áp (TLS strict, min 1.2,
> DNSSEC chờ DS từ Cloudflare Registrar, Email Routing 7 địa chỉ, SPF/DMARC reject/CAA 12, Bot Fight). Còn: token thêm Zone WAF + Transform
> Rules để áp 2 ruleset; bước 5 khi mọi repo về 0 dòng. Bước tiếp: theo dõi repo con làm B11 (`gh-url-audit.sh`), kiểm DS.

> **30/11/2026 (03:05)**: `v10.6.1` - `tsumind-infra` dựng xong trên máy (commit `ada13dd`, chưa đẩy: tài khoản `gh` bị 403 ở repo
> private này): IaC zone, script kế hoạch/áp, kiểm kê, đổi tên GitHub, test API giả, runbook. `verify-public.sh tsumind.com`:
> NS đạt; DNSSEC/MX/SPF/DMARC/CAA chưa có. **Chờ [OWNER]**: quyền ghi `tsumind-infra`, `~/.config/tsumind/cloudflare.env`,
> `github.env`, org tạm `tsumind-org`. Có token: `runbooks/zone-tsumind.md` rồi `runbooks/org-rename.md`.

> **30/11/2026 (02:44)**: `v10.6.0` - D-18: mọi tên `tsudev` → `tsumind`, kể cả **đổi tên org** `tsudev-org` → `tsumind-org`
> (quy trình `TSUMIND_MIGRATION.md` mục 0.6, token ở `~/.config/tsumind/` mục 0.7). Phiếu TM7 bản 3 đã phát lại 26 repo.
> **Chờ [OWNER]**: `~/.config/tsumind/cloudflare.env` + `github.env`; tạo org tạm `tsumind-org` rồi đổi tên org. Có token thì
> phiên điều phối làm ngay TM4 rồi TM8 bước 3-4.

> **30/11/2026**: `v10.5.0` - chủ dự án ủy quyền toàn phần (D-14) + đổi toàn bộ tên miền (D-15) + đổi định danh app/gói (D-16)
> + chuyển repo sang `tsumind-org` (D-17), `TSUMIND_MIGRATION.md` mục 0.4-0.5. Phiếu [`TM7R`](handover/20261130-TM7R_chu-du-an-yeu-cau-doi-ten-tsudev-tsumind-toan-he.md)
> xong: phiếu TM7 bản 2 ở `logs/handover/` của 26 repo + phiếu `TM56` cho `tsudev`; theo dõi [`TM7_TRACKER.md`](TM7_TRACKER.md).
> **Chặn [OWNER]**: token Cloudflare `cloudflare-tsumind.env` đã bị thu hồi trong đợt xoay 29/11 (`Invalid API Token`) - cần token
> mới cho TM4/TM6/TM10; tạo org `tsumind-org` (TM8). **Bước tiếp**: mở phiên ở từng repo theo thứ tự tracker; TM4 khi có token.

> **28/11/2026 (đêm)**: `v10.3.0` - Phase TM3 xong: `docs/LEGAL_COMPLIANCE.md` + `templates/legal/` (11 tệp), phiếu
> [`TM3b`](handover/20261128-TM3b_tsudev-khung-phap-ly.md) sang repo `tsudev`. Chủ sở hữu là **cá nhân không đăng ký kinh
> doanh**, có gói Pro (chủ dự án xác nhận). Văn bản đọc toàn văn qua trang thứ cấp (bản chính thức chưa trích máy được): mục
> "cần xác minh" ở `LEGAL_COMPLIANCE.md` mục 8. **Bước tiếp: Phase TM4** - phiếu
> [`20261129-TM4`](handover/20261129-TM4_tsumind-kiem-ke-zone-infra.md). OWNER: quyết định hồ sơ đánh giá tác động, thông báo
> TMĐT, nhân sự DLCN, luật sư rà soát, nhãn hiệu, org `tsumind-org`, ICANN.

> **28/11/2026 (chiều)**: `v10.2.0` **đã phát hành** (Release Latest, `8065fce`; gộp cả 10.1.0, không có tag
> `v10.1.0` riêng). Gồm PR #99 (bộ logo TsuMIND chuẩn hoá lại từ 5 hình chủ dự án chốt: `source/original` →
> `tools/make_masters.py` → `source/master` → `build.mjs` 122 tệp; `BRAND_ASSETS.md` mục 16) và PR #100 (`sharp`
> 0.35.5 vá 3 cảnh báo Dependabot mức cao; AVIF quality 88/92 giữ độ trung thực). Dependabot 0 cảnh báo mở. Repo
> con nâng: `sync-standards.sh --ref v10.2.0`. **Bước tiếp: Phase TM3** - phiếu
> [`20261128-TM3`](handover/20261128-TM3_tsumind-ho-so-phap-ly.md).

> **28/11/2026**: `v10.1.0` - Phase TM2 xong: bộ logo TsuMIND chính thức (chủ dự án giao), `docs/BRAND_GUIDELINES.md`,
> token `tsumind`, khung bố cục chung (`DESIGN_SYSTEM.md` 3.1, `ECOSYSTEM_IDENTITY.md` 4.4). Token Cloudflare TM4 đã có
> và kiểm đạt. **Bước tiếp: Phase TM3** (hồ sơ pháp lý) - phiếu
> [`20261128-TM3`](handover/20261128-TM3_tsumind-ho-so-phap-ly.md). OWNER còn: org `tsumind-org`, nhãn hiệu, ICANN.

> **27/11/2026 (khuya)**: `v10.0.0` - hệ sinh thái đổi tên **TsuDEV → TsuMIND** (`tsumind.com`). Phase TM1 xong:
> `NAMING_CONVENTION.md`, `TSUMIND_MIGRATION.md`, `docs/PLAN.md` (TM1-TM11), `check-naming.sh`, bộ logo
> `assets/brand/tsumind/`. **Bước tiếp: Phase TM2** (sổ tay thương hiệu + quy chuẩn giao diện) - phiếu
> [`20261127-TM2`](handover/20261127-TM2_tsumind-so-tay-thuong-hieu.md). Việc [OWNER] đang chờ: duyệt logo, tạo org
> `tsumind-org` giữ tên, token Cloudflare cho TM4.

> **27/11/2026 (tối)**: `v9.1.0` (PR #96, chờ merge) - quy ước nhiều tài khoản Claude + lệnh `cc`
> (`AGENT_PROTOCOL.md` mục 4.4). Mọi agent: không tự đổi/xoay tài khoản, không đụng `~/.claude-*`, chốt tiến độ vào
> PLAN/STATE mỗi mốc vì phiên có thể bị cắt khi hết hạn mức. Phiếu [`20261127-CC1`](handover/20261127-CC1_nhieu-tai-khoan-claude-lenh-cc.md).

> **27/11/2026**: bản `v9.0.0` - một cổng đăng nhập duy nhất (`AUTH_AND_ACCOUNT.md` mục 2.1), cổng kiểm
> `check-central-login.sh`, mẫu `RA_SOAT_DANG_NHAP.md`. Việc còn: mỗi repo sản phẩm đồng bộ (chạy sync hai lượt) và tự
> rà theo hướng dẫn nâng cấp trong CHANGELOG; kiểm Apple Guideline 4.8/5.1.1(v) trước lần nộp App Store đầu.

> **09/11/2026**: bản `v3.2.0` - repo ở `tsudev-org`, thêm quy tắc tên repo cũ (AGENTS.md mục 4). Phiếu
> [`20261109-01`](handover/20261109-01_v3.2.0-tsudev-org.md). Hàng đợi bên dưới từ 25/08 - đo lại trước khi làm.

## Hàng đợi task (làm từ trên xuống)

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

- 05/12/2026 - **`13.46.1`** (LO-0018 từ tsudev, ĐÓNG): mẫu `bao-ve-ban-quyen-tu-kiem.yml` thêm lại path workflow cổng + chú thích; bỏ dòng
  trống cuối `bao-ve-ban-quyen.yml`.
- 05/12/2026 - **Chủ dự án chốt "toàn quyền agent, giữ 4 rào chắn"** (Zero Secret Exposure; khoá ký/updater; không `--admin`/force-push/
  xoá-đổi tên repo, CI xanh; cảnh báo bảo mật sửa rồi đóng). Gộp phiếu XD-0013 (tsuscan). **Bước tiếp**: phiên mới làm theo
  `logs/handover/20261205_BG-0004_toan-quyen-agent-giu-4-rao-chan.md` (ADR-0024, `duyet-pr.py`, mẫu quyền, ruleset, phiếu HD mọi repo).
- 05/12/2026 - **`13.45.0`** (XD-0012 từ ubnd, chủ dự án chọn "tổ chức Free riêng"): ADR-0007 mục 3 điểm 9 kho khách, ADR-0003 mục
  4.3 ngoại lệ zone khách do agent dự án vận hành, `tsu-kv` tài khoản `may-ubnd` chỉ dùng trong `xanuicam/ubnd`. 👤 [OWNER]: tạo tổ chức
  Bitwarden Free `UBND` + project `ubnd-ha-tang` + machine account `may-ubnd` + 4 token Cloudflare (`scripts/kv/README.md` mục 1.4), rồi
  `cd ~/projects/ubnd && tsu-kv dat-khoa may-ubnd`; báo để ghi sổ hạn 4 bó + access token.
- 05/12/2026 - **`13.44.1`** (XD-0011 từ tsumind): cổng gạch ngang miễn bó Sigstore `*.sigstore.json` (đúng đuôi, JSON hợp lệ, mediaType
  sigstore bundle, gạch dài chỉ trong `checkpoint.envelope`), AGENTS.md mục 7.1 ngoại lệ 4, test `test-sigstore-exempt.sh` (7 ca) vào CI. PR #304 đã gộp
  (rà opus ĐẠT, góp ý siết đã làm), thẻ + Release `v13.44.1`, đã nhắn tsudev-5d sync rồi chạy lại #504. AKB LES-20261205-1832-9270 (chạy
  `duyet-pr.py` bản hook đã cài - bản repo thiếu `kiem-tai-khoan-may.sh` cạnh nó, báo nhầm "tài khoản active sai"). Hàng đợi: DP-0008.
- 05/12/2026 - DP-0009 ĐÃ XỬ LÝ: không cần ADR/luật mới; bị chặn do ghép `cd`/pipe vào lệnh `duyet-pr.py --gop` (lệnh duyệt/gộp phải đứng riêng).
  Hàng đợi: XD-0011 (hạn 18/12) ⇒ DP-0008.
- 05/12/2026 - **`13.44.0`** (HD-0037): lớp `tmylink` đổi sang hồng phấn trầm H 7 C 0.06 (`#8A5D66` / `#CA98A1`) - chủ dự án chọn sau khi
  hồng san hô `#C9304F` trượt cổng (cách `danger` tối 13°). Phiếu ĐÃ XỬ LÝ; nhắn tsutmylink sau khi có thẻ. Còn nhận: XD-0011 (sigstore em-dash),
  DP-0008 (lịch Play Console sau 25/12).
- 21/11/2026 - **`v5.0.0`** (MAJOR): bản sắc riêng từng sản phẩm. Token nền v3.0.0 (đen tuyền, gỡ `warm`, thêm
  `accent`/`glow`/`icon-*`/`radius-control`); `tokens/products/*.json` + `products.css` cho 11 sản phẩm (màu đo từ
  logo, bố cục, bo góc, hoạ tiết, font); `gen-product-palette.mjs`, `check-products.mjs`, `color-lib.mjs`.
  `DESIGN_SYSTEM.md` v4.0.0, `BRAND_ASSETS.md` v4.0.0 (đóng TS-8), `ECOSYSTEM_IDENTITY.md` v4.0.0. Phiếu STD50 sang 11
  repo.

- 21/11/2026 - **`v4.5.0`**: ví dụ tên repo theo tên mới (`tsuswico`, `tsucwico`, `tsucontact`, `tsufiles`) - đóng
  issue #54; `AGENTS.md` mục 4 cấm dùng lại tên đã đổi trong `tsudev-org`; gỡ khối mục 3 cũ sót ở
  `ECOSYSTEM_IDENTITY.md` (mâu thuẫn `TsuDEV`). Đóng dòng trạng thái lỗi thời của phiếu `20261110-05`.
  AKB: SES-20261121-1700-e09e.

- 21/11/2026 - **`v4.4.0`**: `PACKAGING.md` v1.2.0 khớp kho gói đang chạy (dựng tập trung ở `linux-packages`,
  `catalog.json` ba kênh, vân tay ghi cứng trong `install.sh`, `verify-install` x64 + ARM64, lệnh sinh lúc build mục
  8.1) - phiếu `20261113-01`; `ECOSYSTEM_IDENTITY.md` v3.2.0 mục 4.3 menu tài khoản disclosure + cột "Tài khoản" ở chân
  trang - đề xuất PR #52 (đóng, nội dung đã vào docs). Ghi sổ đóng phiếu `20261119-PRO1`, phần repo này của
  `20261117-V1` và hàng tsudev-standards của `20261114-01`. Dependabot: merge #37 (setup-node 7.1.0); #44/#45 thay bằng #68 (codeql-action init + analyze 4.39.3
  cùng lúc, nhóm `codeql-action` trong `dependabot.yml`). AKB: SES-20261121-0246-7ca7, LES-20261121-0304-b86f.

- 21/11/2026 - **`v4.3.0`**: Apple là lối vào có điều kiện (`AUTH_AND_ACCOUNT.md` v3.2.0 mục 3.2, phiếu `20261119-01`);
  tên gói thương hiệu + quy trình đổi tên gói (`PACKAGING.md` v1.1.0 mục 2.1-2.2, phiếu `20261112-02`). Đóng phiếu
  `20261120-02` (bị v4.0.0 bao trùm). Phiếu sang `tsudev`, `qulythuchi`, `tsuswico`, `linux-packages`.

- 25/08/2026 - **TS-16 + TS-17 xong: `v3.1.0` và `v3.1.1`.** Hai lỗ hổng của
  chính cơ chế đồng bộ, không phải của nội dung quy ước.
  - `v3.1.0` (PR #25 tới #28): `scripts/check-standards.sh` và
    `scripts/sync-standards.sh` vào gói đồng bộ, được `MANIFEST.sha256` băm; lần
    đồng bộ ghi đè luôn cổng kiểm ở gốc repo con. `--check` không kèm `--ref` nay
    đọc `ref=` trong `.standards-version` thay vì mặc định `main`, nên repo ghim
    bản cũ không còn đỏ oan. Kiểm chứng bằng **4 ca dựng repo con giả**, không
    chạy suông.
  - `v3.1.1` (PR #29): **bản vá `v3.1.0` không tự triển khai được chính nó.** Phát
    hiện lúc đồng bộ thật: repo con nâng cấp bằng `sync-standards.sh` cũ thì script
    cũ chép gói cũ, `.standards-version` lên `3.1.1` mà `.standards/scripts/` vẫn
    trống. Hướng dẫn nâng cấp nay có bước `curl` bắt buộc làm trước, kèm phép thử
    `ls .standards/scripts/` phải ra 2 file.
  - Hai nhãn, hai Release. Đồng bộ xuống 4 repo con theo đúng quy trình mới:
    `tsudev` #74, `swico` #9, `tsudev-cwico` #13, `tsudev-contact` #7 - **CI xanh
    cả 4, chưa merge** (xem TS-18).
  Chi tiết: `logs/handover/20260825-09_va-co-che-dong-bo.md`.

- 25/08/2026 - **TS-14: phát hành `v3.0.0` và đồng bộ xuống cả 4 repo con.**
  - Repo này: PR #25 (9 commit, merge kiểu `rebase` theo `GIT_WORKFLOW.md` mục
    4.5 vì chuỗi commit có nghĩa riêng), nhãn `v3.0.0`, lượt rà soát bảo mật theo
    mục 4.4 ghi thành comment trên PR.
  - Repo con: `tsudev` #71, `swico` #8, `tsudev-cwico` #12, `tsudev-contact` #6.
    Mỗi PR ba commit: dọn gạch ngang, đồng bộ `.standards/`, mở việc `QU-STD-*`.
    CI xanh cả 4.
  - Dọn 8 chỗ gạch ngang ở 3 repo con, trong đó 2 chỗ là chuỗi người dùng nhìn
    thấy (tiêu đề cửa sổ và mô tả gói MSIX của `tsudev-cwico`). Hai chỗ được
    miễn trừ đúng luật: migration Prisma của `tsudev`, và dòng trích ký tự có ghi
    mã điểm.
  - `AGENTS.md` của cả 4 repo con thiếu 4 lối vào trong bảng bản đồ quy ước
    (`BRAND_ASSETS.md` thiếu từ `v2.4.0`), đã bổ sung.
  - Hai lỗi của chính bộ quy ước lộ ra khi đồng bộ: TS-15 và TS-16 trong hàng đợi.
  - Đã merge hết, Release đã tạo, xác minh bằng clone mới: cả 4 repo con
    `ref=v3.0.0 version=3.0.0`, cổng kiểm và `sync --check` đạt, CI `main` xanh.
  Chi tiết: `logs/handover/20260825-08_phat-hanh-v3-va-dong-bo.md`.

- 25/08/2026 - **Đóng gói bản phát hành `v3.0.0` thành 8 commit theo nhóm chủ đề**
  trên nhánh `feat/quy-uoc-v3-tai-khoan-bang-nhan-dien` (`3cc6cdf` tới `eeee963`),
  bốn commit mang `BREAKING CHANGE:` riêng cho từng nghĩa vụ. `AGENTS.md` tách theo
  hunk để giữ luật một commit một việc. Cổng kiểm xanh 0 lưu ý sau khi commit.
  **Chưa đẩy được lên GitHub** - xem TS-14 trong hàng đợi.

- 24/08/2026 - **`v3.0.0` (MAJOR): bộ quy ước lần đầu bắt buộc về chức năng sản
  phẩm, không chỉ về cách viết mã.** TS-9 tới TS-13 xong hết.
  - Ba tài liệu mới: `docs/AUTH_AND_ACCOUNT.md` (kiến trúc tài khoản, ba lối vào
    Google/GitHub/tsudev, cơ chế Xác minh tài khoản 7 ngày, ma trận quyền),
    `docs/DATA_TABLE.md` (bộ chọn số bản ghi `10/20/50/100/200`, mặc định `10`,
    góc dưới bên trái), `docs/ECOSYSTEM_IDENTITY.md` (tsudev.com, ảnh đại diện,
    trang hồ sơ).
  - `BRAND_ASSETS.md` thêm mục 12 (bộ tài sản bắt buộc theo loại sản phẩm, có
    cổng kiểm CI mẫu) và mục 13 (kho lưu và kho dùng).
  - `AGENTS.md` mục 7.1: quy ước gạch ngang tách riêng, siết phạm vi.
    `check-standards.sh` mục 4 mở từ 10 lên 47 đuôi file, thêm cảnh báo en-dash.
  - `SEARCH_AND_FILTER.md` mục 7: trần `page_size` nâng 100 lên 200 kèm hai ràng
    buộc bù bắt buộc.
  - Cổng kiểm xanh 0 lưu ý. **Chưa phát hành nhãn, chưa đồng bộ xuống repo con** -
    xem `logs/handover/20260824-06_quy-uoc-v3.md` mục 2.

- 24/08/2026 - **`v2.8.0` đã đồng bộ xuống cả 4 repo con** (`tsudev` #67,
  `swico` #7, `tsudev-cwico` #11, `tsudev-contact` #5). Chi tiết phiên:
  `logs/handover/20260824-05_logo-ban-dark.md`.
- 24/08/2026 - **Bản logo cho nền tối** (`tsudev` #66, quy ước `v2.8.0`).
  `logo-full-dark.png` và `logo-wordmark-dark.png` sinh từ chính dây chuyền
  `packages/brand/build-assets.js`: mực navy đổi sang trắng (1.38:1 lên 17.28:1),
  chữ cam giữ nguyên vì đã đạt 6.66:1. Món nợ ghi ở `v2.7.0` mục 10 đã trả.
- 24/08/2026 - **TS-7 xong, hàng đợi cạn.** `tsudev-cwico` #9: xuất lại dấu hiệu
  thu gọn từ bản gốc `2048x2048` bằng đúng thuật toán của `build-assets.js`, sinh
  lại 26 icon. Nguồn `222x280` lên `824x1083`, IoU so với bản cũ **0.9553** - không
  đổi nhận diện, chỉ đổi độ phân giải. `v2.7.0` đã đồng bộ xuống cả 4 repo con
  (`tsudev` #65, `swico` #6, `tsudev-cwico` #10, `tsudev-contact` #4).
  Chi tiết: `logs/handover/20260824-04_nhan-dien-thuc-te.md`.
- 24/08/2026 - **`v2.7.0`: sửa lỗi nội dung của `v2.4.0` và `v2.6.0` về bộ nhận
  diện.** `tsudev-cwico` chưa bao giờ lệch chuẩn - con cú của nó và `logo-mark.png`
  trên tsudev.com là cùng một tác phẩm (IoU 0.957). Bản gốc thật là
  `tsudev/packages/brand/source/logo.jpeg` `2048x2048`, có dây chuyền sinh từ
  02/08/2026. **TS-5 không còn cần làm** (dấu hiệu thu gọn đã tồn tại) và **TS-6
  đã huỷ** (đổi cam sang xanh sẽ làm app lệch khỏi website). Thay bằng TS-7.
- 24/08/2026 - **`v2.6.0` đã đồng bộ xuống cả 4 repo con.** `tsudev` #64,
  `swico` #5, `tsudev-cwico` #8, `tsudev-contact` #3 - đều `version=2.6.0`, đã xác
  minh bằng clone mới, CI `main` xanh. Chi tiết phiên:
  `logs/handover/20260824-03_ban-goc-dau-hieu.md`.
- 24/08/2026 - **`v2.6.0`: đưa bản gốc dấu hiệu vào repo và sửa lại nội dung sai
  của `v2.4.0`.** `assets/brand/tsudev-logo.png` nay là bản gốc chính thức, nằm
  ngoài bộ đồng bộ nên repo con không tải thêm byte nào. Phát hiện quan trọng:
  huy hiệu chính thức và con cú ở `tsudev-cwico` là **hai thiết kế khác hẳn nhau**,
  không phải hai độ phân giải của cùng một logo như `v2.4.0` đã giả định.
  TS-5 cũ dựa trên giả định sai đó nên đã bị viết lại; thêm TS-6.
- 24/08/2026 - **Phát hành `v2.4.0` + `v2.5.0` và đồng bộ xuống cả 4 repo con.**
  Chi tiết: `logs/handover/20260824-02_phat-hanh-v24-v25-va-dong-bo.md`. Tóm tắt:
  hàng đợi TS-1 đến TS-4 cạn hết; 2 nhãn, 2 Release, PR #14 và #16 ở repo này;
  `tsudev` #63, `swico` #4, `tsudev-cwico` #7, `tsudev-contact` #2 - cả 4 đã ở
  `.standards-version` `2.5.0`, đã xác minh bằng clone mới, CI `main` xanh.
- 24/08/2026 - **TS-2 + TS-3 + TS-4** (`v2.5.0`, nhánh `docs/duyet-pr-va-gitignore-go-java`).
  - TS-2: `docs/GIT_WORKFLOW.md` mục 2 và 4.4 - số người duyệt PR theo quy mô đội.
    Cấu hình thật của repo này (`0` duyệt) nay khớp tài liệu.
  - TS-3: `templates/gitignore/go.gitignore` và `java.gitignore`, đăng ký ở
    `docs/GITIGNORE_POLICY.md` mục 2.
  - TS-4: đã quyết, xem mục "Quyết định quan trọng".
- 24/08/2026 - **TS-1: bổ sung `docs/BRAND_ASSETS.md`** (`v2.4.0`, nhánh
  `docs/brand-assets`, chưa push - chờ chủ project mở PR). Chuẩn rút từ bộ tài sản
  đang chạy thật của `tsudev-cwico`. Đăng ký lối vào ở `AGENTS.md`, `docs/00-INDEX.md`,
  `docs/DESIGN_SYSTEM.md`; `docs/PROJECT_STRUCTURE.md` ghi rõ `assets/brand/`.
  Hai món nợ phát hiện được ghi ở mục 11 của tài liệu và thành việc TS-5.
- 24/08/2026 - **Tái cấu trúc toàn diện bộ quy ước và đồng bộ xuống 4 repo con.**
  Chi tiết đầy đủ: `logs/handover/20260824-01_tai-cau-truc-quy-uoc-v2.md`. Tóm tắt:
  - Phát hành 9 nhãn từ `v2.0.0` đến `v2.3.2`, 12 PR đã merge.
  - Repo chuyển Private sang Public; bật Secret Scanning, Push Protection,
    Dependabot, CodeQL, Private Vulnerability Reporting, branch protection cho `main`.
  - Bổ sung chuẩn bảo mật đầy đủ, cơ chế đồng bộ có xác minh SHA-256, và 6 cổng
    canh tự động.
  - Chuẩn hóa 3 tài liệu rời vào repo; gộp 2 tài liệu trùng nhau ~60% thành một.
  - Đồng bộ xuống `tsudev`, `swico`, `tsudev-cwico`, `tsudev-contact`; cả 4 xanh
    cổng kiểm trên `main`.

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
