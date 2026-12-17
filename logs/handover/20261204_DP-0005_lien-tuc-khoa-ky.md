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
| tsucwico | DP-0005.tsucwico | MỞ |
| tsuswico | DP-0005.tsuswico | MỞ |
| tsutramon | DP-0005.tsutramon | MỞ |
| tsufiles | DP-0005.tsufiles | MỞ |
| tsucontact | DP-0005.tsucontact | MỞ |
| tsudisk | DP-0005.tsudisk | MỞ |
| lotus-share | DP-0005.lotus-share | MỞ |
| sound-db | DP-0005.sound-db | MỞ |
| tsuguard | DP-0005.tsuguard | KHÔNG ÁP DỤNG (chưa phát hành, chưa có khoá ký - ADR-0010 tsuguard) |
| tsuscan | DP-0005.tsuscan | MỞ |
| tsutmylink | DP-0005.tsutmylink | MỞ |
| linux-packages | DP-0005.linux-packages (khoá GPG kho; ký tuyên bố không phải phát hành Linux - ADR-0009 không chặn) | MỞ |
| qulythuchi | DP-0005.qulythuchi | MỞ |
| app-la-ban | DP-0005.app-la-ban | MỞ |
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
