# UT1_TRACKER.md - Theo dõi phiếu con UT1 (thứ tự nền tảng, ADR-0009) + NB1R (dữ liệu tuyệt đối ở thiết bị, ADR-0008)

> Phát 02/12/2026 (phiên "tiếp NB1", bộ quy ước `v12.0.0`). Phiếu con ở `logs/handover/` **của từng repo** (chưa commit ở repo đó - phiên
> repo commit): `20261202-UT1_dung-ios-macos-linux-thu-tu-website-windows-android.md` (mọi repo trên máy) và
> `20261202-NB1R_du-lieu-tuyet-doi-o-thiet-bi-kiem-ke-duong-mang.md` (repo hệ TsuMIND, không phát cho dự án khách).
> Cột "CI macOS/iOS" và "đóng gói Linux" đo bằng `grep` workflow; "Egress" = số vị trí cổng `check-network-egress.sh` báo với tệp khai
> tạm (chỉ `tsumind.com`, `github.com`) - là điểm khởi đầu kiểm kê, không phải kết luận.

Không phát: `linux-packages`, `scoop-bucket`, `homebrew-tap` (kho gói - tự đứng yên khi repo nguồn dừng nền tảng), `tsudev-org-dotgithub`,
`tsumind-infra`, `tsusync` (ngừng), worktree (`*-a9`, `*-mh1`, `*-pro3`, `*-fuzz`, `ubnd-wt-*`).

| Repo | Loại | CI macOS/iOS | Đóng gói Linux | Egress (đo 02/12) | UT1 | NB1R |
| --- | --- | --- | --- | --- | --- | --- |
| `app-la-ban` | TsuMIND | - | - | 66 vị trí | MỞ | MỞ |
| `b4djl1h-cmdb` | khách | - | - | - | MỞ | - |
| `ban-do-3d` | TsuMIND | - | - | 64 vị trí | MỞ | MỞ |
| `lotus-share` | Lotus: Linux song song | `apple.yml release-lotus.yml` | `release-lotus.yml` | 32 vị trí | MỞ | MỞ |
| `mieubathuong` | khách | - | - | - | MỞ | - |
| `quansu-xanuicam` | khách | - | - | - | MỞ | - |
| `qulythuchi` | TsuMIND | `apple.yml release.yml` | `ci.yml release.yml` | 9 vị trí | MỞ | MỞ |
| `sound-db` | TsuMIND | `ci.yml release.yml` | `ci.yml release.yml` | 17 vị trí | MỞ | MỞ |
| `tsu2015` | TsuMIND | - | - | 3 vị trí | MỞ | MỞ |
| `tsucontact` | TsuMIND | - | - | 7 vị trí | MỞ | MỞ |
| `tsucwico` | TsuMIND | - | - | 76 vị trí | MỞ | MỞ |
| `tsudev` | TsuMIND | - | - | 94 vị trí | MỞ | MỞ |
| `tsudev-lotus` | Lotus: Linux song song | `apple.yml release-lotus.yml` | `release-lotus.yml` | 32 vị trí | MỞ | MỞ |
| `tsudev-ui-flutter` | TsuMIND | - | - | 0 vị trí | MỞ | MỞ |
| `tsudisk` | TsuMIND | - | - | 36 vị trí | MỞ | MỞ |
| `tsufiles` | TsuMIND | - (macOS tắt từ MAC0) | `portable.yml` (linux-x64/arm64 portable) - chủ dự án chốt 02/12: DỪNG Linux | 34 vị trí | MỞ | MỞ |
| `tsuguard` | TsuMIND | - | - | 24 vị trí | MỞ | MỞ |
| `tsulink` | TsuMIND | - | - | 4 vị trí | MỞ | MỞ |
| `tsuscan` | TsuMIND | `app-platforms.yml` | `ci.yml` | 10 vị trí | MỞ | MỞ |
| `tsuswico` | TsuMIND | - | - | 18 vị trí | MỞ | MỞ |
| `tsutmylink` | TsuMIND | - | - | 38 vị trí | MỞ | MỞ |
| `tsutramon` | TsuMIND | - | - | 38 vị trí | MỞ | MỞ |
| `ubnd` | khách | - | - | - | MỞ | - |
| `ubnd-ap-an-hoa` | khách | - | - | - | MỞ | - |
| `ubnd-app` | khách | - | - | - | MỞ | - |
| `ubnd-app-tong` | khách | - | - | - | MỞ | - |
| `ubnd-ttpvhcc-qr` | khách | - | - | - | MỞ | - |
| `wedding-sumy` | web sự kiện (ADR-0028): chỉ web, thứ tự nền tảng không áp | - | - | - | MỞ | - |
| `tsugamelabs/tsudev-ban-do-3d` | TsuMIND | - | - | 64 vị trí | MỞ | MỞ |
| `tsugamelabs/tsudev-chu-chim-vo-canh` | TsuMIND | - | - | 1 vị trí | MỞ | MỞ |
| `tsugamelabs/tsudev-game-kit` | TsuMIND | - | - | 2 vị trí | MỞ | MỞ |
| `tsugamelabs/tsudev-lat-manh-ghep` | TsuMIND | - | - | 1 vị trí | MỞ | MỞ |
| `tsugamelabs/tsudev-luyen-go-phim` | TsuMIND | - | - | 4 vị trí | MỞ | MỞ |
| `tsugamelabs/tsudev-noi-hinh-giong-nhau` | TsuMIND | - | - | 1 vị trí | MỞ | MỞ |
| `tsugamelabs/tsudev-nuicam3d` | TsuMIND | - | - | 64 vị trí | MỞ | MỞ |
| `tsugamelabs/tsudev-xin-chao-nui-cam` | TsuMIND | - | - | 1 vị trí | MỞ | MỞ |

## Việc NGAY (dừng build macOS/iOS)

Repo có job macOS/iOS đang chạy: `lotus-share` (`apple.yml`, `release-lotus.yml`), `qulythuchi` (`apple.yml`, `release.yml`), `sound-db`
(`ci.yml`, `release.yml`), `tsuscan` (`app-platforms.yml`). Sau khi repo sync `v12.0.0`, cổng 5g TRƯỢT tới khi gỡ job.

## Lịch nền tảng chủ dự án ấn định

Ghi ở `docs/adr/0009-thu-tu-nen-tang-website-windows-android.md` mục 4 (nguồn sự thật). Hiện chỉ có: Lotus Share - Linux song song.
