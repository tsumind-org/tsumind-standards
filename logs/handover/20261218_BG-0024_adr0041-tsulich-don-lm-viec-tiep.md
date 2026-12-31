# PHIẾU BG-0024 - Bàn giao: ADR-0041 xong, TsuLich về máy chính, dọn dự án cũ trên LM, việc tiếp

- **Mã phiếu**: BG-0024
- **Từ**: phiên điều phối bộ quy ước (18/12/2026) - **Đến**: phiên sau của bộ quy ước
- **Thời điểm**: 00:10 19/12/2026
- **Trạng thái**: MỞ - chỉ còn mục 3, chờ 👤 chủ dự án

## 1. Đã xong trong phiên 18/12

- Khung bảo trì 18/12: thu nhỏ VHDX 260,8 ⇒ 130,9 GB, ổ C trống 36,8 ⇒ 168,3 GB (`logs/SO_NEN_VHDX.md`, PR #481). Sao lưu LM ĐẠT lại 21:47.
- Bộ canh phiếu LM: `~/.local/bin/canh-phieu-lm` (`--da-doc` ghi biên nhận `DA_DOC_PC.md` quyền 644) + timer `tsumind-canh-phieu-lm.timer` 5 phút.
- **ADR-0041 `v13.113.0`** (PR #482, rà độc lập opus ĐỒNG Ý): `docs/toolchains.json` (Flutter 3.50.3, Rust 1.100.1, Node 26.15.0, JDK 21),
  cổng `scripts/check-toolchain.py` mục 5p, hạn chót repo **17/01/2027**.
- TsuLich: clone `~/projects/app-lich` (đỉnh `4a55b93`), Flutter 3.50.2 cài `~/.local/opt/flutter`, Node 26.15.0 (nvm); 134 test Rust + 107 test
  Flutter xanh, APK release 19,2/21,6/23,0 MB như trên LM. Môi trường máy chính: `JAVA_HOME=~/tools/jdk-21`, `ANDROID_HOME=~/tools/android-sdk`,
  `PATH=~/.local/opt/flutter/bin:$PATH`. LM dừng làm TsuLich (LM-071). 5 phiếu `WEB` của TsuLich đã thả vào `~/projects/tsudev/logs/handover/`
  (chưa commit, chờ phiên website chính); 4 phiếu gửi bộ quy ước (`HD-TZ3MC`, `XD-TZ9FD`, `XD-U6WQK`, `XD-TR8NK`) gộp trong PR này.
- UBND: phiếu khuyến nghị `KN-0066` ở `~/projects/ubnd/logs/handover/` (Node 18 hết hỗ trợ trong 2 workflow); chiều ngược `KN-0067` (10 cơ chế UBND).
- LM kiểm kê dự án cũ (PC-051 ⇒ LM-073): 30 repo đều 0 commit chưa đẩy; 12 gói lưu trữ 1,3 GB ở `~/luu-tru-du-an-cu/20261218/` trên LM;
  3 nhánh cứu `lm/cuu-20261218` (tsumind, tsumind-nuicam3d, tsumind-standards).

## 2. Việc tiếp (theo thứ tự)

1. Xử lý 4 phiếu TsuLich vừa gộp (`HD-TZ3MC` lớp bản sắc tsulich, `XD-TZ9FD`, `XD-U6WQK`, `XD-TR8NK`); điền "Kết quả".
2. Phiếu `HD` ADR-0041 cho các repo lệch (đo bằng `check-toolchain.py` trên `~/projects/*`): Flutter 3.47.x (tsuscan, tsutmylink, tsulink, app-la-ban,
   lotus-share), Rust 1.97.1/`stable`, Node trôi; nâng theo đợt, thử trước trên 1-2 repo.
3. Nhánh cứu `lm/cuu-20261218`: tsumind-standards đã lấy 4 tệp (xoá nhánh sau khi PR gộp); tsumind và tsumind-nuicam3d ⇒ phiếu cho phiên chủ repo.
4. HD-0238 mục 2.B (script `~/tsumind-lien-may`): `restic unlock` trước lượt, tầng nóng 2 giờ, check đọc toàn bộ hằng tháng, đường hầm SSH bền
   (đứt 20:37 18/12), và lời nhắc diễn tập quý 4 (chủ dự án quyết tiếp/tạm dừng - LM-068 điểm 4).
5. Bản sao trùng trên máy chính: `app-la-ban-a9`, `app-la-ban-mh1`, `tsuscan-thu-1402`, `tsuscan-thu-apk`, `tsutramon-wt-tm9`, `ubnd-app-tong`,
   `.wt-b11` ⇒ phiếu cho phiên chủ repo (không tự xoá).
6. Ứng viên Cao của `KN-0067` (điều phối nhiều máy, `brief`, SBOM+OSV, kiểm deploy theo hành vi) thành Phase trong `docs/PLAN.md`.

## 2b. Ủy quyền mới của chủ dự án (00:20 19/12/2026) - dọn rác trên máy chính VÀ laptop LM

Nguyên văn ý: "loại bỏ/xoá vĩnh viễn các tệp/thư mục rác không cần thiết/lỗi thời như `app-la-ban-a9` và các tệp log lỗi/không còn sử dụng
trên máy tính này và cả laptop LM". Ủy quyền này thay cho việc 5 mục 2 ("phiếu cho phiên chủ repo, không tự xoá") với ĐIỀU KIỆN dưới đây.

Quy trình bắt buộc cho MỖI thư mục/tệp trước khi xoá (xoá là không đảo ngược):
1. Kiểm kê chỉ đọc, ghi bảng vào mục 4 phiếu này: đường dẫn, remote, nhánh, `git worktree list` của repo chính, commit chưa có trên remote
   (`git log --branches --not --remotes`), tệp chưa commit, stash, dung lượng, tệp bí mật (chỉ TÊN).
2. Chỉ xoá khi: là bản sao/worktree trùng của repo có bản chính trên máy, 0 commit chưa đẩy, 0 tệp chưa commit, 0 stash, KHÔNG có phiên agent
   nào đang làm ở đó (`ListAgents`, tiến trình có cwd trong thư mục, mtime < 120 phút ⇒ không xoá).
   Còn việc dở ⇒ đẩy nhánh `cuu/<ngay>` (không `main`, không ép) trước. Worktree ⇒ `git worktree remove` từ repo chính, không `rm -rf`.
3. Ứng viên trên máy chính: `app-la-ban-a9`, `app-la-ban-mh1`, `tsuscan-thu-1402`, `tsuscan-thu-apk`, `tsutramon-wt-tm9`, `ubnd-app-tong`
   (repo UBND: chỉ đọc kiểm kê, xoá khi đủ điều kiện điểm 2 và không phải bản chính `ubnd-app`), `.wt-b11`.
4. Tệp log lỗi/cũ: chỉ nhật ký tự sinh, cũ hơn 30 ngày, không thuộc git, không phải nhật ký kiểm toán đang dùng. GIỮ: `logs/` có trong git,
   `~/tsumind-lien-may/nhat-ky-*.log`, `quyet-dinh.log`, `trang-thai-hang-ngay/`, nhật ký khung bảo trì, AKB, `logs/handover`. Không đụng
   `%TEMP%`, VHDX, `~/.config/tsumind`, kho restic. Bộ nhớ đệm phiên `~/.cache/claude-tmp/` cũ hơn 7 ngày xoá được (giữ thư mục của phiên đang chạy).
5. Laptop LM: KHÔNG tự xoá từ máy chính (quy tắc một chiều). Gửi phiếu PC giao agent LM dọn log/rác theo cùng tiêu chí; bản làm việc dự án
   cũ vẫn theo script `~/luu-tru-du-an-cu/xoa-ban-lam-viec-20261218.sh` (chủ dự án chạy, LM-073). Bí mật trên LM (mục 3) KHÔNG xoá khi chủ dự
   án chưa quyết.
6. Sau khi xoá: `df` trước/sau, ghi STATE dòng `Dọn build: ~X GB`, điền mục 4.

## 3. Chờ chủ dự án (👤)

- Chạy `~/luu-tru-du-an-cu/xoa-ban-lam-viec-20261218.sh` trên LM (giải phóng ~26 GB rác + bản làm việc), quyết loại K (LM-073 mục 3-4).
- **Bí mật trên LM** (LM-073 mục 3, chỉ biết tên): `~/quansu-bi-mat/quansu-phat-hanh.jks` (khoá phát hành) và một tệp mật khẩu kho khoá dạng
  văn bản; gói lưu trữ có `.env`, `.dev.vars` của monorepo cũ, `keystore.properties` của quansu. Chủ dự án xác nhận đã có bản ở kho bí mật/máy
  chính, rồi quyết giữ (mã hoá `age`) hay xoá.
- TsuLich: chọn keystore tự sinh hay Play App Signing (khoá ký phát hành chưa tồn tại).

## 4. Kết quả xử lý

- Việc 1 XONG 19/12/2026 (`13.114.0`): 4 phiếu đổi mã chính thức HD-0239, XD-0081, XD-0082, XD-0083 và ĐÓNG; phiếu đi HD-0240 (app-lich), LO-0063 (website chính).
- Việc 1: PR #485 gộp, thẻ `v13.114.0`. Rà độc lập opus ĐỒNG Ý; 3 điểm nên sửa đã sửa trong PR (tsuguard chỉ miễn khi 404, cổng 5q báo khi script crash,
  quét action composite). CI lần đầu đỏ đúng: thiếu 2 script trong `sync-scripts.list` - đã thêm.
- Mục 2b (máy chính) XONG 19/12/2026 00:20:

| Thư mục | Loại | Chưa đẩy (HEAD) | Chưa commit | Xử lý |
| --- | --- | --- | --- | --- |
| `.wt-b11/tsumind-codeowners` | worktree tsudev, `fix/codeowners-tsumind-org` | 0 | 0 | `git worktree remove`, xoá `.wt-b11` |
| `app-la-ban-mh1` | worktree app-la-ban, `sec/mh1-ma-hoa-khoa-cuc-bo` | 0 | 0 | `git worktree remove` |
| `app-la-ban-a9` | worktree, `phase/a9b-sua` | 0 | 3 (xoá tệp l10n sinh) | nhánh `cuu/20261219-a9b-sua` đã đẩy ⇒ gỡ |
| `tsuscan-thu-1402` | worktree, HEAD rời | 0 | 2 | nhánh `cuu/20261219-thu-1402` đã đẩy ⇒ gỡ |
| `tsuscan-thu-apk` | worktree, HEAD rời | 0 | 10 | nhánh `cuu/20261219-thu-apk` đã đẩy ⇒ gỡ |
| `tsutramon-wt-tm9` | worktree, `chore/tm9-doi-ten-phan-con-lai` | 0 | 43 (đa số `.standards/`) | nhánh `cuu/20261219-tm9` đã đẩy ⇒ gỡ |
| `ubnd-app-tong` | bản clone riêng `xanuicam/ubnd-app` | 0 | 10 phiếu chưa commit | **GIỮ** - repo UBND, không đủ điều kiện điểm 2 |

  Không có tệp bí mật trong các thư mục đã gỡ (chỉ `.env.example`). Log tự sinh > 30 ngày: không có (chỉ nhật ký Playwright 9-16 ngày - giữ).
  `~/.cache/claude-tmp` 1,9 MB, không thư mục > 7 ngày. `df`: 859 335 ⇒ 860 043 MB (~0,7 GB). LM: phiếu `PC-052` đã gửi (agent LM tự dọn).
- Còn mở: việc 2-6 mục 2 (ưu tiên kế: việc 2 phiếu HD ADR-0041 + đính kèm `distributionSha256Sum` thiếu ở 8 repo Android); `ubnd-app-tong` chờ phiên UBND;
  `app-la-ban` vẫn dưới `tsumind-tsudev` và có 8 cảnh báo Dependabot (3 cao) trên nhánh mặc định.
- Phiên 19/12/2026 (01:00-):
  - Việc 2: đo `check-toolchain.py` trên `~/projects/*` (31 repo có LƯU Ý). Phiếu gốc `HD-0241` + 21 phiếu con `HD-0241.<repo>` (chưa commit ở repo nhận);
    10 wrapper Gradle thiếu `distributionSha256Sum` kèm tổng kiểm chính thức. Đợt 1 thí điểm: `tsuscan`, `tsulink`.
  - Việc 3: nhánh `lm/cuu-20261218` của bộ quy ước đã xoá (4 phiếu đã gộp dưới HD-0239, XD-0081..0083). `XD-0084` (tsumind: 5 phiếu WEB đã thả,
    xoá nhánh sau khi commit), `XD-0085` (`TsuGameLabs/tsumind-nuicam3d`: 8 tài liệu `docs/` chờ chủ repo quyết).
  - Việc 5: không còn bản trùng; `~/projects/tsudev-lotus` là liên kết tượng trưng tới `lotus-share` (giữ). `ubnd-cong-*.log` 2 ngày tuổi (giữ).
  - Việc 6: Phase `UB1`-`UB4` trong `docs/PLAN.md`; KN-0067 mục 3 đã ghi.
  - `app-la-ban`: chụp trạng thái trước chuyển (Public, ruleset `bao-ve-main` có bypass vai trò admin, CodeQL default bật, secret scanning + push
    protection bật, 17 Release, không Environment/secret/webhook/Pages). Lệnh chuyển repo bị chặn cứng với agent ⇒ 👤 chủ dự án chạy. Phiếu
    `XD-0086` ở app-la-ban (việc sau chuyển: remote, URL phát hành, bộ quy ước đang ghim `5.0.0`, 8 cảnh báo Dependabot, PR dở, tên miền).
  - Còn mở: việc 4 (script `~/tsumind-lien-may` theo HD-0238 2.B + quyết diễn tập quý 4); sau khi chuyển app-la-ban: bật lại/đối chiếu bảo mật,
    sửa `tokens/products/compass.json`, `scripts/apple/apple-apps.tsv`, `docs/APPLE_CICD.md` sang `tsumind-org/app-la-ban`.
- **31/12/2026, đối chiếu**: việc 1, 3, 5 và mục 2b xong. Việc 2 theo dõi ở `HD-0241`, việc 4 ở `HD-0238`, việc 6 ở Phase `UB1`-`UB4` của `docs/PLAN.md`,
  tài liệu nhánh cứu ở `XD-0085` (`TsuGameLabs/tsumind-nuicam3d`). `app-la-ban` đã nằm trong `tsumind-org`. Cả ba mục ở phần 3 (dọn LM, bí mật trên LM, keystore TsuLich) chưa đo lại
  và không phiếu nào khác giữ, nên phiếu này để mở.
