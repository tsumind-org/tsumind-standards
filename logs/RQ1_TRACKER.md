# RQ1_TRACKER - rà sâu + dọn sạch cảnh báo bảo mật MỌI repo (Phase RQ1, ADR-0011)

> Nguồn: `scripts/gh-ra-quet.sh --tom-tat` (chỉ đọc, từ xa, tài khoản agent) lúc phát phiếu 03/12/2026 10:44. Cột "sau" điền khi repo báo
> về ("Kết quả" phiếu con `20261203-RQ1-<repo>`). `-` = không đọc được (tắt / không quyền / Private không GHAS); `?` = không đủ quyền đọc
> `bypass_actors`. Cổng tuần: `gh-ra-quet.sh --tom-tat --cong` cho mọi repo (`SECURITY_BASELINE.md` 4.5). Ruleset: cột "áp ADR-0011".

| Thư mục | Repo | WF đỏ | Code scanning | Dependabot | Secret | PR Dependabot (> 7 ngày) | Người duyệt | Bypass | Vi phạm | Báo về / sau | Áp ADR-0011 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tsudev-standards` | `tsumind-org/tsumind-standards` | 0 | 6 | 0 | 0 | 0(0) | 0 | 0 | 1 | XONG (#198); dismiss Fuzzing/CII, chờ Scorecard đóng Code-Review/Branch-Protection | ÁP 03/12 11:05 (1 duyệt, 0 bypass) |
| `app-la-ban` | `tsumind-tsudev/app-la-ban` | 1 | 8 | 1 | - | 5(2) | 0 | ? | 3 | phiếu MỞ | chờ |
| `b4djl1h-cmdb` | `b4djl1h/b4djl1h-cmdb` | 1 | - | 1 | - | 4(2) | - | - | 2 | phiếu MỞ | chờ |
| `homebrew-tap` | `tsumind-org/homebrew-tap` | 0 | 6 | 0 | - | 1(0) | 0 | ? | 1 | phiếu MỞ | chờ |
| `linux-packages` | `tsumind-org/linux-packages` | 1 | 7 | 0 | - | 1(1) | 0 | ? | 3 | phiếu MỞ | chờ |
| `lotus-share` | `tsumind-org/lotus-share` | 0 | 8 | 0 | - | 2(0) | 0 | ? | 1 | phiếu MỞ | chờ |
| `mieubathuong` | (tài khoản khách - không đọc được) | - | - | - | - | - | - | - | - | phiếu MỞ | chủ tài khoản quyết |
| `quansu-xanuicam` | (tài khoản khách - không đọc được) | - | - | - | - | - | - | - | - | phiếu MỞ | chủ tài khoản quyết |
| `qulythuchi` | `tsumind-org/qulythuchi` | 2 | 5 | 0 | - | 4(0) | 0 | ? | 2 | phiếu MỞ | chờ |
| `scoop-bucket` | `tsumind-org/scoop-bucket` | 1 | 6 | 0 | - | 1(0) | 0 | ? | 2 | phiếu MỞ | chờ |
| `sound-db` | `tsumind-org/sound-db` | 0 | 5 | 0 | - | 2(0) | 0 | ? | 1 | phiếu MỞ | chờ |
| `tsu2015` | (không remote) | - | - | - | - | - | - | - | - | phiếu MỞ | chủ tài khoản quyết |
| `tsucontact` | `tsumind-org/tsucontact` | 0 | 4 | 0 | - | 3(0) | 0 | ? | 1 | phiếu MỞ | chờ |
| `tsucwico` | `tsumind-org/tsucwico` | 0 | 6 | 0 | - | 12(0) | 0 | ? | 1 | phiếu MỞ | chờ |
| `tsudev` | `tsumind-org/tsumind` | 1 | 12 | 5 | - | 7(2) | 0 | ? | 3 | ĐÓNG (#467): code scanning 12 → 1 | ÁP 03/12 (chủ dự án chạy dòng `!`; 1 duyệt, 0 bypass, 14 check giữ nguyên) |
| `tsudev-org-dotgithub` | `tsumind-org/.github` | 0 | 7 | 0 | - | 2(1) | 0 | ? | 2 | phiếu MỞ | chờ |
| `tsudev-ui-flutter` | `tsumind-org/tsumind-ui-flutter` | 0 | - | - | - | 1(0) | 0 | ? | 0 | phiếu MỞ | chờ |
| `tsudisk` | `tsumind-org/tsudisk` | 0 | 0 | 0 | - | 0(0) | 0 | ? | 0 | XONG (PR #112) | ÁP 03/12 11:10 (1 duyệt, 0 bypass) |
| `tsufiles` | `tsumind-org/tsufiles` | 0 | 7 | 0 | - | 0(0) | 0 | ? | 1 | XONG (#201): còn Code-Review/Branch-Protection chờ ruleset | ÁP 03/12 (chủ dự án chạy dòng `!`; 1 duyệt, 0 bypass - gỡ bypass vai trò admin; 2 check giữ nguyên) |
| `tsugamelabs/tsudev-chu-chim-vo-canh` | `TsuGameLabs/tsumind-chu-chim-vo-canh` | 0 | - | 0 | - | 0(0) | - | - | 0 | phiếu MỞ | chờ |
| `tsugamelabs/tsudev-game-kit` | `TsuGameLabs/tsumind-game-kit` | 0 | - | 0 | - | 0(0) | - | - | 0 | phiếu MỞ | chờ |
| `tsugamelabs/tsudev-lat-manh-ghep` | `TsuGameLabs/tsumind-lat-manh-ghep` | 0 | - | 0 | - | 0(0) | - | - | 0 | phiếu MỞ | chờ |
| `tsugamelabs/tsudev-luyen-go-phim` | `TsuGameLabs/tsumind-luyen-go-phim` | 0 | - | 1 | - | 7(4) | - | - | 1 | phiếu MỞ | chờ |
| `tsugamelabs/tsudev-noi-hinh-giong-nhau` | `TsuGameLabs/tsumind-noi-hinh-giong-nhau` | 0 | - | 0 | - | 0(0) | - | - | 0 | phiếu MỞ | chờ |
| `tsugamelabs/tsudev-nuicam3d` | `TsuGameLabs/tsumind-nuicam3d` | 0 | - | 28 | - | 9(8) | - | - | 2 | phiếu MỞ | chờ |
| `tsugamelabs/tsudev-xin-chao-nui-cam` | `TsuGameLabs/tsumind-xin-chao-nui-cam` | 0 | - | 0 | - | 0(0) | - | - | 0 | phiếu MỞ | chờ |
| `tsuguard` | `tsumind-org/tsuguard` | 0 | - | - | - | 0(0) | - | - | 0 | HOÀN THÀNH | không áp được: Private gói Free (ruleset trả 403) - chờ Public/ADR-0006 |
| `tsulink` | `tsumind-org/tsulink` | 0 | - | - | - | 0(0) | 0 | ? | 0 | phiếu MỞ | chờ |
| `tsumind-infra` | `tsumind-org/tsumind-infra` | 0 | - | - | - | 0(0) | - | - | 0 | phiếu MỞ | chờ |
| `tsuscan` | `tsumind-org/tsuscan` | 2 | - | - | - | 2(0) | 0 | ? | 1 | phiếu MỞ | chờ |
| `tsuswico` | `tsumind-org/tsuswico` | 0 | 5 | 0 | - | 0(0) | 0 | ? | 1 | phiếu MỞ | chờ |
| `tsusync` | `tsumind-org/tsusync` | 0 | - | - | - | 0(0) | 0 | ? | 0 | phiếu MỞ | chờ |
| `tsutmylink` | `TsuTmyLINK/tsutmylink` | 2 | 0 | 0 | 0 | 0(0) | 0 | 1 | 1 | XONG phần repo | chủ tài khoản `TsuTmyLINK` quyết (repo khách, ADR-0011 2.4) |
| `tsutramon` | `tsumind-org/tsutramon` | 0 | 8 | 0 | - | 0(0) | 0 | ? | 1 | phiếu MỞ | chờ |
| `ubnd` | `xanuicam/ubnd` | 0 | - | 19 | - | 4(0) | - | - | 0 | phiếu MỞ | chờ |
| `ubnd-ap-an-hoa` | (tài khoản khách - không đọc được) | - | - | - | - | - | - | - | - | phiếu MỞ | chủ tài khoản quyết |
| `ubnd-app` | `xanuicam/ubnd-app` | 0 | - | - | - | 1(0) | 0 | ? | 0 | phiếu MỞ | chờ |
| `ubnd-app-tong` | `xanuicam/ubnd-app` | 0 | - | - | - | 1(0) | 0 | ? | 0 | phiếu MỞ | chờ |
| `ubnd-ttpvhcc-qr` | `dieuhanhcongviecxanuicam/ubnd-ttpvhcc-qr` | 2 | - | - | - | 4(2) | 0 | 0 | 2 | phiếu MỞ | chờ |
| `wedding-sumy` | `tsudev-tsudev/sumy-wedding` | 0 | - | 2 | - | 5(5) | - | - | 2 | phiếu MỞ | chờ |

## Ghi chú

- 03/12/2026 19:40: hook `quyen-guard.py` chặn agent `gh api -X PUT .../rulesets/...` (ADR-0014 2.3 điểm 4 - ruleset thuộc nhóm DỪNG) ⇒ từ nay
  chủ dự án áp ruleset bằng dòng `!` phiên điều phối soạn sẵn; ADR-0011 2.5 điểm 2 ("phiên điều phối áp") cần sửa cho khớp.

- `ubnd-app` và `ubnd-app-tong` cùng remote `xanuicam/ubnd-app` (CT0: `-tong` là worktree) - một repo, hai phiếu; tính một dòng khi gộp số.
- `tsudisk` đã dọn trước (phiếu mẹ mục 3) và đã dismiss Code-Review/Branch-Protection - ADR-0011 yêu cầu mở lại hai cảnh báo đó (sửa bằng ruleset).
- Secret scanning `-` ở hầu hết repo org: tài khoản agent không đủ quyền đọc API cảnh báo bí mật; repo tự đo bằng `--sau` (gitleaks + tsuguard).

## Đo lại 03/12/2026 20:46 (`gh-ra-quet.sh --tom-tat`, chỉ đọc)

Không phiếu con nào báo thêm kể từ 19:40 (còn 35 phiếu MỞ; hạn 48 giờ: 05/12 10:44). Cột: WF đỏ · code scanning · Dependabot · secret ·
PR Dependabot (> 7 ngày) · người duyệt · bypass · vi phạm. Nay tài khoản agent đọc được `bypass_actors` của repo org (cột cũ `?`).

| Repo | Đo 20:46 | Thay đổi so với lúc phát phiếu |
| --- | --- | --- |
| `tsumind-org/tsumind` | 0 · 2 · 0 · 0 · 1(1) · 1 · 0 · 2 | code scanning 12 → 2, Dependabot 5 → 0, ruleset áp (1 duyệt) |
| `tsumind-org/tsufiles` | 0 · 1 · 0 · 0 · 0(0) · 1 · 0 · 1 | code scanning 7 → 1, ruleset áp |
| `tsumind-org/tsudisk` | 0 · 2 · 0 · 0 · 0(0) · 1 · 0 · 1 | 0 → 2: Code-Review/Branch-Protection mở lại đúng ADR-0011, chờ Scorecard đóng |
| `tsumind-org/tsumind-standards` | 0 · 1 · 0 · 0 · 0(0) · 1 · 0 · 1 | code scanning 6 → 1 |
| `tsumind-org/tsulink` | 0 · 5 · 0 · 0 · 0(0) · 0 · 1 · 0 | code scanning nay đọc được (trước `-`) |
| `tsumind-org/tsuscan` | 2 · 6 · 0 · 0 · 2(0) · 0 · 1 · 2 | code scanning nay đọc được |
| `tsumind-org/tsumind-ui-flutter` | 0 · 4 · 0 · 0 · 1(0) · 0 · 2 · 1 | code scanning/Dependabot nay đọc được |
| `xanuicam/ubnd-app` | 0 · - · 4 · 0 · 1(0) · 0 · 0 · 0 | Dependabot nay đọc được: 4 |
| `dieuhanhcongviecxanuicam/ubnd-ttpvhcc-qr` | 2 · 0 · 1 · - · 4(2) · 0 · 0 · 2 | code scanning/Dependabot nay đọc được |
| 18 repo còn lại đọc được | như bảng trên | không đổi (bypass: app-la-ban 1, homebrew-tap 2, linux-packages 1, qulythuchi 2, scoop-bucket 2, sound-db 2, tsucontact 1, tsucwico 1, tsuswico 1, tsusync 2; còn lại 0) |

Bước kế (đã xong, xem lần đo 25/12): soạn JSON ruleset 1 duyệt/0 bypass cho repo chưa báo (ADR-0011 2.5) ⇒ chủ dự án áp bằng dòng `!`.

## Đo lại 25/12/2026 19:40 (`gh-ra-quet.sh --tom-tat`, `ruleset-mau.py --kiem`, chỉ đọc)

Ruleset mọi repo đọc được khớp ADR-0011 (0 lệch). Không repo nào có bí mật lộ hay PR Dependabot quá 7 ngày. Cột: WF đỏ · code scanning · Dependabot ·
secret · PR Dependabot (> 7 ngày) · người duyệt · bypass.

| Repo | Đo 25/12 |
| --- | --- |
| `TsuTmyLINK/tsutmylink` | 0 · 1 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/.github` | 0 · 2 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/app-la-ban` | 0 · 5 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/app-lich` | 0 · 5 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/homebrew-tap` | 0 · 3 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/linux-packages` | 1 · 4 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/lotus-share` | 0 · 1 · 1 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/qulythuchi` | 0 · 3 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/scoop-bucket` | 0 · 2 · 0 · 0 · 0(0) · 1 · 2 |
| `tsumind-org/sound-db` | 0 · 0 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/tsu2015` | 0 · 0 · 0 · 0 · 0(0) · 0 · 0 |
| `tsumind-org/tsucontact` | 0 · 3 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/tsucwico` | 0 · 2 · 1 · 0 · 10(0) · 1 · 0 |
| `tsumind-org/tsudisk` | 0 · 1 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/tsufiles` | 0 · 2 · 1 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/tsuguard` | 0 · 0 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/tsulink` | 0 · 2 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/tsumind-standards` | 0 · 2 · 1 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/tsumind-ui-flutter` | 0 · 1 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/tsumind` | 0 · 4 · 0 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/tsuscan` | 0 · 1 · 1 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/tsuswico` | 0 · 6 · 2 · 0 · 0(0) · 1 · 0 |
| `tsumind-org/tsutramon` | 0 · 5 · 0 · 0 · 0(0) · 1 · 0 |

- Dependabot còn mở: Pillow GHSA-rr9w-vmjp-9cg9 ở 6 repo, chưa có bản vá (THREAT_MODEL từng repo). Khi có bản vá thì nâng ngay.
- Code scanning còn mở chủ yếu là điểm tư thế Scorecard (BranchProtection, CodeReview, Maintained, Fuzzing), không phải lỗ hổng trong mã.
- `tsu2015` 0 người duyệt là chủ ý (ADR-0011, XD-0092). `scoop-bucket` giữ 2 bypass của bot (ADR-0011 2.8).
- `linux-packages` đỏ mỗi ngày vì cask macOS đã dừng: homebrew-tap #40 đã gộp, linux-packages #68 sửa công cụ.
- `tsucwico` 10 PR Dependabot: gom chín PR vào #225, nhóm `windows` ở #226.
- Chưa đo được từ máy này: `agent-kb`, `tsumind-infra`, `tsureclip` (repo Private, ruleset không đọc được).
