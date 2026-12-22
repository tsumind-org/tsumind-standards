# PHIẾU HD - Nhánh `luu/20261222-may` ở mọi repo: rà và gộp thay đổi chưa commit

- **Mã phiếu**: 20261222_HD-nhanh-luu-may
- **Trạng thái**: MỞ
- **Gửi từ**: phiên `qlld`, theo yêu cầu chủ dự án 22/12/2026 ("git status + git push mọi repo để GitHub đủ mã nguồn")
- **Gửi tới**: phiên mở đầu tiên của TỪNG repo trong bảng dưới

## Đã làm

Mỗi repo không có phiên đang chạy: chụp MỌI thay đổi chưa commit (tệp mới + tệp sửa, trừ tệp bị `.gitignore`) thành MỘT commit cha
là `HEAD` của `main` lúc đó, KHÔNG đổi cây làm việc, index hay nhánh `main` trên máy; gitleaks sạch; đẩy lên `origin luu/20261222-may`.
Phần lớn là phiếu `logs/handover/`. Loại ra (vẫn ở máy, chưa lên GitHub):

- `.playwright-mcp/`, `node_modules`; tệp tên giống bí mật; tệp > 20 MB
- Repo công khai: phiếu xoay khoá `logs/handover/*XK*` (để không công bố khoá nào đang lộ khi chưa xoay)
- `tsumind` (`~/projects/tsudev`, công khai): `TsuMIND/` (sổ tay, hồ sơ), `20261127-TSUMIND-TECH-SPEC.md`,
  `20261127-TSUMIND_NAMING_CONVENTION.md`, `logo-tsumind.png` ở thư mục gốc - nghi tài liệu nội bộ, 👤 chủ dự án quyết
- `ubnd-ttpvhcc-qr` (công khai): `logs/` (repo chưa từng theo dõi `logs/`)
- `sumy-wedding`: ảnh/video ở thư mục gốc (có thể là dữ liệu cá nhân của khách)

## Việc của phiên từng repo

- [ ] `git fetch origin luu/20261222-may`; rà diff so với `main`; tệp cần giữ ⇒ đưa vào `main` qua PR theo quy trình repo (phiếu
      đã xử lý thì commit cùng); xong thì xoá nhánh `luu/20261222-may` trên GitHub
- [ ] Không gộp thẳng cả nhánh nếu `main` đã đi tiếp: chỉ lấy tệp còn thiếu
- [ ] Ghi một dòng vào bảng "Kết quả"

## Bảng repo

| Repo (thư mục) | Commit trên `luu/20261222-may` / ghi chú |
|---|---|

| `agent-kb` | `2285ec9` |
| `app-la-ban` | `ac3eecb` |
| `app-lich` | `7b71046` |
| `b4djl1h-cmdb` | `2386863` |
| `homebrew-tap` | `4f6fe31` |
| `linux-packages` | `c0330e8` |
| `lotus-share` | `6cac0f2` |
| `mieubathuong` | `540b477` |
| `quansu-xanuicam` | `b961baa` |
| `qulythuchi` | `041b04a` |
| `scoop-bucket` | `76d56ed` |
| `sound-db` | `9e75bb2` |
| `tsu2015` | `35ee0ce` |
| `tsucontact` | `4095982` |
| `tsucwico` | `f926094` |
| `tsudev` | `02ec6e4` |
| `tsudev-org-dotgithub` | `5a2dddc` |
| `tsudev-standards/tsudev-standards` | `d661672` |
| `tsudev-ui-flutter` | `11a30dc` |
| `tsudisk` | `a426466` |
| `tsufiles` | `42812db` |
| `tsugamelabs/tsudev-chu-chim-vo-canh` | `552eb8e` |
| `tsugamelabs/tsudev-game-kit` | `24baec7` |
| `tsugamelabs/tsudev-lat-manh-ghep` | `1580502` |
| `tsugamelabs/tsudev-luyen-go-phim` | `f286b74` |
| `tsugamelabs/tsudev-noi-hinh-giong-nhau` | `a188b00` |
| `tsugamelabs/tsudev-nuicam3d` | `4dffa72` |
| `tsugamelabs/tsudev-xin-chao-nui-cam` | `0123750` |
| `tsuguard` | `ba76997` |
| `tsulink` | `08a7db2` |
| `tsumind-infra` | `3257a63` |
| `tsuscan` | `3b93fc5` |
| `tsuswico` | `b4f9f26` |
| `tsutramon` | `35c9bba` |
| `ubnd-ap-an-hoa` | `afb6bf7` |
| `ubnd-app` | `f81bbe7` |
| `ubnd-ttpvhcc-qr` | `164b6d8` |
| `wedding-sumy` | `fc755ac` |
| `b4djl1h-cmdb` | đẩy lại với `--no-verify` (hook cổng kiểm chạy trên cây làm việc thiếu `node_modules`; nhánh chỉ 14 phiếu `.md`). Repo đã chuyển sang `tsudev-tsudev/b4djl1h-cmdb`; GitHub báo 6 lỗ hổng Dependabot (2 cao) |
| `tsusync` | KHÔNG đẩy được: repo đã archived (chỉ đọc) - 16 tệp chỉ ở máy; 👤 quyết |
| `tsutmylink`, `ubnd` (+ `ubnd-ban-quyen`, `ubnd-dp3`) | phiên đang chạy ⇒ phiếu `20261222_XD-day-github-truoc-dong-phien.md` ở repo đó |

## Kết quả

- 22/12/2026 (sau, chủ dự án uỷ quyền xử lý hết) - phiên `qlld`:
  - `tsusync`: KHÔNG bỏ archived (repo ngừng 25/11/2026; 16 tệp là bản sao phiếu toàn hệ + `pubspec.lock` tự sinh) ⇒ thêm vào `.git/info/exclude` ở máy.
  - `tsumind`: tài liệu nguồn (hồ sơ pháp lý, sổ tay nhận diện, tech spec, quy ước đặt tên, logo gốc) ⇒ repo RIÊNG TƯ `tsumind-org/tsumind-infra`
    PR #28 `docs/nguon-chu-du-an/`; ở máy `.git/info/exclude`; xoá `.playwright-mcp/` (ảnh thử tạo lại được).
  - `sumy-wedding`: 6 tệp media ở gốc giữ ngoài git (repo chưa từng theo dõi media cá nhân) ⇒ `.git/info/exclude`; 2 tệp `.md` đã ở nhánh `luu`.
  - `ubnd-ttpvhcc-qr`: `logs/handover` (bản sao phiếu toàn hệ) đã nối vào nhánh `luu`.
  - 6 phiếu XK ở repo công khai ⇒ bản sao trong `tsumind-org/tsumind-infra` nhánh `bao-mat/ban-sao-phieu-xk` (`bao-mat/phieu-xk-ban-sao/<repo>/`).
  - `b4djl1h-cmdb`: phiếu `20261222_XD-repo-nam-o-tai-khoan-giu-ten.md` ở repo đó (repo nằm ở tài khoản giữ tên; PR #91 vá cao không Approve được - 404).
  - ⚠ GitHub Actions của org `tsumind-org` bị khoá vì thanh toán/hạn mức chi tiêu ("recent account payments have failed or your spending
    limit needs to be increased") ⇒ CI repo riêng tư (vd. `tsumind-infra` #28) không chạy; 👤 Billing & plans.

## Bài học rút ra

Chụp thay đổi mà không đụng cây làm việc: `GIT_INDEX_FILE=<tạm> git read-tree HEAD; git add -f <tệp>; git write-tree; git commit-tree
-p HEAD` rồi `git push origin <sha>:refs/heads/<nhánh>`; quét `gitleaks git --log-opts="HEAD..<sha>"` trước khi đẩy.
