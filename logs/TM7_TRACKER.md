# TM7_TRACKER.md - Theo dõi Phase TM7 (đổi tên TsuDEV → TsuMIND từng repo)

> Nguồn: phiếu [`20261130-TM7R`](handover/20261130-TM7R_chu-du-an-yeu-cau-doi-ten-tsudev-tsumind-toan-he.md), `docs/PLAN.md` Phase TM7.
> Mẫu phiếu: [`docs/templates/TM7_PHIEU_REPO.md`](../docs/templates/TM7_PHIEU_REPO.md). Phiếu nằm ở
> `logs/handover/20261130-TM7_doi-ten-tsudev-tsumind.md` **của từng repo** (chưa commit ở repo đó - phiên repo đó commit).
> Repo này chỉ cập nhật bảng khi đo lại, không sửa hộ. Đo: `NAMING_LEGACY=full .standards/scripts/check-naming.sh | tail -2`
> trong repo (sau khi repo đồng bộ `v10.6.0`). Cột "Đầu" = số dòng khớp `tsu ?dev` ngoài `.standards/` lúc phát phiếu.

Phát phiếu: bản 1 lúc 02:14, bản 2 lúc 02:28, **bản 3 lúc 02:41 30/11/2026** (26 repo; D-15..D-18: thêm đổi tên miền, định danh app/gói, cầu nối gói, URL GitHub sau khi org đổi tên `tsumind-org`). Repo `tsudev` nhận thêm phiếu `20261130-TM56` (TM5/TM6/TM10 web). Quyết định chủ dự án 30/11/2026: dự án riêng/khách hàng **không đổi**; TsuGameLabs
**đổi** phần TsuDEV trong mã/hiển thị (giữ thương hiệu TsuGameLabs, tên repo để TM8).

## Thứ tự gợi ý

1. `tsudev-ui-flutter` trước `qulythuchi`, `sound-db` (dùng `tsudev_ui`); `tsudev-game-kit` (công cụ `chuan-hoa-tsudev.py`) trước 5 game dùng nó.
2. Còn lại song song, mỗi repo một PR. Phần URL/`id.`/updater/gói/org chờ TM4-TM6, TM8-TM10 (mục 5 mỗi phiếu).

## Bảng theo dõi

| Repo | Nhóm | Đầu | Trạng thái | PR | Còn lại | Ngoại lệ chính |
| --- | --- | ---: | --- | --- | ---: | --- |
| `tsudev` | website gốc + `id.`/`console.` | 4425 | MỞ - đã phát phiếu | - | - | env production chứa secret, Worker/D1 giữ tên |
| `tsulink` | thư viện | 96 | MỞ - đã phát phiếu | - | - | nhận cả hai ID khi cầu nối |
| `tsudev-ui-flutter` | thư viện giao diện Flutter dùng chung | 383 | MỞ - đã phát phiếu | - | - | bản `tsudev_ui` re-export |
| `tsucwico` | sản phẩm | 1070 | MỞ - đã phát phiếu | - | - | khoá updater (giữ) |
| `tsuswico` | sản phẩm | 1443 | MỞ - đã phát phiếu | - | - | khoá updater (giữ) |
| `tsucontact` | sản phẩm | 527 | MỞ - đã phát phiếu | - | - | manifest Scoop cũ (cầu nối) |
| `tsutramon` | sản phẩm | 1189 | MỞ - đã phát phiếu | - | - | khoá ký `version_signed.xml`, upstream |
| `tsudisk` | sản phẩm | 842 | MỞ - đã phát phiếu | - | - | winget cũ (cầu nối) |
| `tsufiles` | sản phẩm | 1108 | MỞ - đã phát phiếu | - | - | `TSUDEV_FILES_UPDATE_KEY`, Velopack, upstream |
| `tsuscan` | sản phẩm | 132 | MỞ - đã phát phiếu | - | - | - (`com.tsumind.tsuscan` đã chốt) |
| `tsuguard` | sản phẩm | 84 | MỞ - đã phát phiếu | - | - | `TSUDEV_STANDARDS_REF` |
| `lotus-share` | sản phẩm | 806 | MỞ - đã phát phiếu | - | - | upstream |
| `sound-db` | sản phẩm | 937 | MỞ - đã phát phiếu | - | - | winget cũ (cầu nối) |
| `qulythuchi` | sản phẩm | 1172 | MỞ - đã phát phiếu | - | - | winget cũ (cầu nối) |
| `app-la-ban` | sản phẩm | 881 | MỞ - đã phát phiếu | - | - | - |
| `linux-packages` | kho gói APT/RPM | 333 | MỞ - đã phát phiếu | - | - | gói chuyển tiếp, khoá GPG (giữ) |
| `scoop-bucket` | kho gói Scoop | 163 | MỞ - đã phát phiếu | - | - | manifest cũ (cầu nối) |
| `homebrew-tap` | kho gói Homebrew | 108 | MỞ - đã phát phiếu | - | - | `*_renames.json` |
| `tsudev-org-dotgithub` | hồ sơ tổ chức GitHub | 42 | MỞ - đã phát phiếu | - | - | tên org |
| `tsugamelabs/tsudev-game-kit` | trò chơi TsuGameLabs | 348 | MỞ - đã phát phiếu | - | - | `TSUDEV_STANDARDS_REF` |
| `tsugamelabs/tsudev-chu-chim-vo-canh` | trò chơi TsuGameLabs | 133 | MỞ - đã phát phiếu | - | - | `TSUDEV_STANDARDS_REF` |
| `tsugamelabs/tsudev-lat-manh-ghep` | trò chơi TsuGameLabs | 134 | MỞ - đã phát phiếu | - | - | `TSUDEV_STANDARDS_REF` |
| `tsugamelabs/tsudev-noi-hinh-giong-nhau` | trò chơi TsuGameLabs | 133 | MỞ - đã phát phiếu | - | - | `TSUDEV_STANDARDS_REF` |
| `tsugamelabs/tsudev-xin-chao-nui-cam` | trò chơi TsuGameLabs | 135 | MỞ - đã phát phiếu | - | - | `TSUDEV_STANDARDS_REF` |
| `tsugamelabs/tsudev-luyen-go-phim` | trò chơi TsuGameLabs | 241 | MỞ - đã phát phiếu | - | - | winget cũ (cầu nối) |
| `tsugamelabs/tsudev-nuicam3d` | trò chơi TsuGameLabs | 433 | MỞ - đã phát phiếu | - | - | `tsudev.cloudflareaccess.com` |

## Không phát phiếu

| Repo / thư mục | Lý do |
| --- | --- |
| `tsudev-standards` (repo này) | nguồn bộ quy ước: chuỗi cũ trong tài liệu sửa dần ở trung tâm; tên repo theo ADR TM8 (D-11), thư mục theo TM-L |
| `tsumind-infra` | 0 khớp, sinh ra với tên mới |
| `tsusync` | đã ngừng từ 25/11/2026, chỉ đọc (README) |
| `ubnd`, `ubnd-app`, `ubnd-app-tong`, `ubnd-ap-an-hoa`, `ubnd-ttpvhcc-qr`, `quansu-xanuicam`, `mieubathuong`, `b4djl1h-cmdb` | dự án riêng/khách hàng - chủ dự án 30/11/2026: **không đổi** |
| `ban-do-3d`, `tsugamelabs/tsudev-ban-do-3d`, `tsudev-lotus` | symlink tới `tsudev-nuicam3d` / `lotus-share` - phiếu nằm ở repo gốc |

> 08/12/2026: `wedding-sumy` rời bảng "không đổi" - thuộc TsuMIND theo ADR-0028 (`sumy.tsumind.com`, phiên wedding-sumy làm Phase T0-T3, phiếu `XD-0024`).

## TMD1 - host `*.tsumind.com` (P1-T40)

Đo bằng `tsumind-infra/scripts/check-hosts.sh --md <nhãn>`: mã mới == mã cũ, chứng chỉ phủ host mới, 4 header bảo mật zone.
Host chưa có dòng = chưa gắn; repo phụ trách + điều kiện chờ ở phiếu chủ `logs/handover/20261201-TMD1_*` mục 3.

| Host mới | Mã mới | Mã cũ | Chứng chỉ | Header | Đo lúc |
| --- | --- | --- | --- | --- | --- |
| `tsumind.com` | 200 | 200 | dat | đủ 4 | 10:07 01/12/2026 |
| `www.tsumind.com` | 308 | 308 | dat | đủ 4 | 10:07 01/12/2026 |
| `tramon.tsumind.com` | 200 | 200 | dat | đủ 4 | 10:07 01/12/2026 |
| `compass.tsumind.com` | 200 | 200 | dat | đủ 4 | 10:07 01/12/2026 |
| `compass-status.tsumind.com` | 200 | 200 | dat | đủ 4 | 10:07 01/12/2026 |
| `compass-cdn.tsumind.com` | 404 | 404 | dat | đủ 4 | 10:07 01/12/2026 |
| `nuicam3d.tsumind.com` | 200 | 200 | dat | đủ 4 | 10:07 01/12/2026 |
| `files.tsumind.com` | 200 | 200 | dat | đủ 4 | 10:07 01/12/2026 |
| `xin-chao-nui-cam.tsumind.com` | 200 | 200 | dat | đủ 4 | 10:07 01/12/2026 |
| `chu-chim-vo-canh.tsumind.com` | 200 | 200 | dat | đủ 4 | 10:07 01/12/2026 |
| `lat-manh-ghep.tsumind.com` | 200 | 200 | dat | đủ 4 | 10:07 01/12/2026 |
| `noi-hinh-giong-nhau.tsumind.com` | 200 | 200 | dat | đủ 4 | 10:07 01/12/2026 |
| `luyen-go-phim.tsumind.com` | 200 | 200 | dat | đủ 4 | 10:07 01/12/2026 |
| `compass-admin.tsumind.com` | 302 → Access | 302 → Access | dat | - | 10:00 01/12/2026 |
| `studio-nuicam3d.tsumind.com` | 302 → Access | 302 → Access | dat | - | 10:00 01/12/2026 |
| `mta-sts.tsumind.com` | 200 `/.well-known/mta-sts.txt` (testing) | - (Worker riêng) | dat | - | 10:05 01/12/2026 |
| `swico.tsumind.com` | 200 | 200 | dat | đủ 4 | 14:20 01/12/2026 (repo tsuswico tự gắn, Worker custom domain) |
| `qulythuchi.tsumind.com` | 200 | 200 | dat | đủ 4 | 15:07 01/12/2026 (repo tự gắn qua Deploy Actions) |

TM10 (301 host cũ, `/.well-known/` + miễn trừ theo host giữ nguyên): `tramon`, `swico`, `qulythuchi` `.tsudev.com` - tsumind-infra #15/#18. Bot Fight Mode + JS Detections tsumind.com TẮT (tsumind-infra ADR-0003, #17).

Chưa gắn (Worker - repo tự khai `routes`): `id.` (TM5), `console.` (Access đã sẵn), `cwico.`, `swico.`, `contact.`, `disk.`, `lotus.`,
`sound.`/`sounddb.`, `qulythuchi.`, `compass-api.`/`compass-api-stg.`, `phong-nuicam3d.`, `pkg.` (R2 + route, phối hợp), `2015.` (tsu2015).
