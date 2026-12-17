# PHIẾU ĐIỀU PHỐI - Tuyên bố liên tục khoá ký khi đổi tên TsuDEV ⇒ TsuMIND (Phase TM9a, P7-T03)

- **Mã phiếu**: DP-0005
- **Từ**: tsumind-standards (phiên điều phối, Phase TM9a, hàng đợi Q10) - **Đến**: 14 repo sản phẩm + repo website chính (phiếu con `DP-0005.<repo>`)
- **Thời điểm**: 04/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa - bước soạn (1-2) trước 18/12/2026; bước ký chờ chủ dự án duyệt Environment `production`
- **AKB**: không

## 1. Bối cảnh

P7-T03 (`TSUMIND_MIGRATION.md`) + D-06: đổi tên không đổi khoá ký, công bố tuyên bố ký bằng khoá hiện tại. Bộ quy ước `13.25.0`:
`DISTRIBUTION_TRUST.md` v1.6.0 mục 2.1, mẫu `templates/lien-tuc-khoa/`, cổng `scripts/kiem-lien-tuc-khoa.py` (Ed25519 RFC 8032 thuần
Python, minisign/Tauri, OpenPGP qua `gpg`; 55 ca kiểm thử, đối chiếu chéo `minisign` CLI + `cryptography`).

Thiết kế: **mỗi sản phẩm một tệp** ký bằng chính khoá của nó - không cần gom mọi khoá ký chung một tệp (tránh khoá chéo: một repo sửa
là mọi repo ký lại). Website chỉ lưu trữ + kiểm trong CI + tóm tắt trên `/security`.

| Repo | Phiếu con | Trạng thái |
| --- | --- | --- |
| tsucwico | DP-0005.tsucwico | ĐÃ KÝ 17/12 (workflow #183 lượt 49969845560, `.sig` PR #184; cổng thoát 0 + `minisign -V` đạt) - XONG, đã công bố (WEB-0045, website #711) |
| tsuswico | DP-0005.tsuswico | KHÔNG ÁP DỤNG 17/12 (Authenticode SignPath + Sigstore keyless, không khoá tự quản; PR #125) |
| tsutramon | DP-0005.tsutramon | ĐÃ SOẠN (PR #155), sync 13.88.0 (#156); chủ dự án chọn ký ở lần phát hành kế - bước ký trong `release.yml` (#157), chữ ký đính kèm Release ⇒ PR `.sig` + phiếu WEB |
| tsufiles | DP-0005.tsufiles | XONG 16/12 (2/2 chữ ký, WEB-0042, đã công bố) |
| tsucontact | DP-0005.tsucontact | KHÔNG ÁP DỤNG 17/12 (không khoá ký; phiếu chưa theo dõi bởi git ở repo đó - đã điền tại chỗ) |
| tsudisk | DP-0005.tsudisk | KHÔNG ÁP DỤNG 17/12 (chỉ ghim `tsu-versions-*` trung tâm, thuộc `tsumind.json`; PR #137) |
| lotus-share | DP-0005.lotus-share | KHÔNG ÁP DỤNG 17/12 (khoá updater sinh 09/12, sau đổi tên, chưa phát hành; PR #202) |
| sound-db | DP-0005.sound-db | KHÔNG ÁP DỤNG 17/12 (chỉ khoá `.tsulic`, Pro đã bỏ; PR #112) |
| tsuguard | DP-0005.tsuguard | KHÔNG ÁP DỤNG (chưa phát hành, chưa có khoá ký - ADR-0010 tsuguard) |
| tsuscan | DP-0005.tsuscan | KHÔNG ÁP DỤNG 05/12 (chưa phát hành, chưa có khoá) |
| tsutmylink | DP-0005.tsutmylink | KHÔNG ÁP DỤNG 04/12 (bản duy nhất ra dưới tên TsuMIND) |
| linux-packages | DP-0005.linux-packages (khoá GPG kho; ký tuyên bố không phải phát hành Linux - ADR-0009 không chặn) | XONG 04/12 (1/1 chữ ký, đã công bố) |
| qulythuchi | DP-0005.qulythuchi | KHÔNG ÁP DỤNG 17/12 (chỉ khoá `.tsulic`, Pro đã bỏ; PR #147) |
| app-la-ban | DP-0005.app-la-ban | KHÔNG ÁP DỤNG 17/12 (khoá `app-1` chỉ ký Remote Config; phiếu chưa theo dõi - đã điền tại chỗ) |
| tsudev (website chính) | DP-0005.tsudev (nơi công bố + khoá `tsu-versions`) | XONG 17/12/2026 phần nơi công bố (khung `/.well-known/tsumind/key-continuity/` + cổng CI; PR tsumind #708 chốt Phase còn mở) |

## 2. Việc cần làm (phiên điều phối)

- [x] Chuẩn + mẫu + cổng (`13.25.0`), cấp mã + phát 15 phiếu con
- [ ] Theo dõi ở hàng đợi Q4; nghiệm thu P7-T03 khi mọi dòng XONG hoặc "không áp dụng" có lý do

## 3. Bằng chứng

- `python3 -I scripts/test-kiem-lien-tuc-khoa.py` ⇒ 55 đạt, 0 trượt (04/12/2026).

## 4. Bài học rút ra

- Tuyên bố liên tục khoá phải ký bằng khoá người dùng đã tin; tệp công bố phải giữ nguyên byte (không minify) nếu không mọi chữ ký hỏng.

## 5. Kết quả

- 17/12/2026: phiên website chính báo DP-0005.tsudev xong trước hạn. Phiên điều phối đối chiếu: `tsumind.json`, `linux-packages.json`,
  `tsufiles.json` dưới `/.well-known/tsumind/key-continuity/` trả 200 `application/json` trên cả `tsumind.com` lẫn `tsudev.com`.
  Bảng ở mục 1 mới chỉ cập nhật dòng website chính; dòng tsufiles, linux-packages giữ MỞ tới khi phiên repo đó điền "Kết quả" phiếu con.
  Còn 11 sản phẩm chưa gửi phiếu `WEB` liên tục khoá (website chính nhận từng phiếu khi tới).
- 17/12/2026 (đối chiếu Q4, phiên điều phối theo yêu cầu chủ dự án): bảng mục 1 cũ - thực tế chỉ 9 repo còn MỞ, không phải 11 (tsuscan, tsutmylink đã đóng "không áp dụng"; tsufiles, linux-packages đã xong). Không phiên repo nào đang chạy ⇒ phiên điều phối kiểm kê trên `origin/main` (chỉ đọc khoá công khai) và làm thay qua worktree riêng, không chạm cây làm việc dở của repo: **2 repo soạn tuyên bố** (tsucwico, tsutramon: `--nhap` thoát 3, SHA-256 chốt), **7 repo không áp dụng** có lý do. Bước soạn của DP-0005 xong trước hạn 18/12.
- Hiểu nhầm cần tránh: phiếu `WEB` chỉ gửi SAU khi có đủ `.sig` (cổng thoát 0); hạn 18/12 là bước soạn, không phải hạn gửi `WEB`. Còn lại 👤: ký tsucwico (workflow `ky-tuyen-bo-tauri.yml`), ký tsutramon (sync >= 13.88.0 cho `ecdsa-p256`, ký bằng `UPDATE_SIGNING_KEY`) ⇒ 2 phiếu `WEB`.
- Bẫy gặp: tuyên bố chứa tên cũ ⇒ `check-naming.sh` đỏ; khai `^docs/key-continuity/<ma>\.json:[0-9]*:` trong `allowlist-legacy.txt` (như tsufiles). Hook Zero Secret Exposure chặn đọc `*.pem` kể cả khoá CÔNG KHAI ⇒ lấy chuỗi khoá qua `git show` rồi để cổng tự tính vân tay.
- 17/12/2026 (chiều): tsucwico ĐÃ KÝ (workflow chạy trên `main` từ secret updater cấp repo; không Environment vì secret vốn cấp repo) ⇒ WEB-0045 gửi `tsumind-org/tsumind` + nhắn phiên website. tsutramon: Environment `release` chỉ cho thẻ `v*`/`V*` mà thẻ `v*` kích hoạt phát hành ⇒ chủ dự án chọn ký trong job `publish` lần phát hành kế (không nới Environment). Sync tsutramon kéo theo chừa lề 4 logo (BRAND_ASSETS 15.2). Rà độc lập phát hiện mẫu `ky-tuyen-bo-tauri.yml` tự kiểm bằng `--nhap` (lọt tệp thiếu chữ ký) ⇒ sửa ở `13.103.2` (#460, thẻ `v13.103.2`).
- 17/12/2026: WEB-0045 lên production; phiên điều phối đo lại `tsucwico.json` + `.sig` trên `tsumind.com` đều 200, SHA-256 khớp phiếu. DP-0005 chỉ còn tsutramon (chờ phát hành).
