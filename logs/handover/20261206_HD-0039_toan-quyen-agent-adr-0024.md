# PHIẾU HD (gốc) - Toàn quyền agent, giữ 4 rào chắn (ADR-0024) cho mọi repo

- **Mã phiếu**: HD-0039
- **Loại**: HD - đổi hợp đồng dùng chung
- **Từ**: tsumind-standards (phiên điều phối) - **Đến**: các repo TsuMIND trong bảng mục 2 (phiếu con mỗi repo một mã)
- **Thời điểm**: 06/12/2026
- **Trạng thái**: ĐÓNG (25/12/2026)
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

BG-0004 + XD-0013 (tsuscan), chủ dự án chọn "Giữ cả 4 rào chắn" 05/12/2026 ⇒ ADR-0024, bộ quy ước `v13.46.0` (#308), `v13.46.1` (#309,
LO-0018), `v13.47.0` (`ruleset-mau.py --doi-check`).

## 2. Phiếu con (quét 06/12/2026: repo có ghi chú "chờ chủ dự án", cổng bản quyền, job/check hoặc dòng bản quyền còn chữ `tsudev`)

| Repo | Phiếu | Tệp |
| --- | --- | --- |
| linux-packages | `HD-0040` | `logs/handover/20261206_HD-0040_toan-quyen-agent-adr-0024.md` |
| lotus-share | `HD-0041` | `logs/handover/20261206_HD-0041_toan-quyen-agent-adr-0024.md` |
| qulythuchi | `HD-0042` | `logs/handover/20261206_HD-0042_toan-quyen-agent-adr-0024.md` |
| tsudev-ui-flutter | `HD-0043` | `logs/handover/20261206_HD-0043_toan-quyen-agent-adr-0024.md` |
| tsudev | `HD-0044` | `logs/handover/20261206_HD-0044_toan-quyen-agent-adr-0024.md` |
| tsudisk | `HD-0045` | `logs/handover/20261206_HD-0045_toan-quyen-agent-adr-0024.md` |
| tsufiles | `HD-0046` | `logs/handover/20261206_HD-0046_toan-quyen-agent-adr-0024.md` |
| tsuguard | `HD-0047` | `logs/handover/20261206_HD-0047_toan-quyen-agent-adr-0024.md` |
| tsuscan | `HD-0048` | `logs/handover/20261206_HD-0048_toan-quyen-agent-adr-0024.md` |
| tsutmylink | `HD-0049` | `logs/handover/20261206_HD-0049_toan-quyen-agent-adr-0024.md` |
| sound-db | `HD-0050` | `logs/handover/20261206_HD-0050_toan-quyen-agent-adr-0024.md` |
| tsusync | `HD-0051` | `logs/handover/20261206_HD-0051_toan-quyen-agent-adr-0024.md` |
| app-la-ban | `HD-0052` | `logs/handover/20261206_HD-0052_toan-quyen-agent-adr-0024.md` |
| ban-do-3d | `HD-0053` | `logs/handover/20261206_HD-0053_toan-quyen-agent-adr-0024.md` |
| homebrew-tap | `HD-0054` | `logs/handover/20261206_HD-0054_toan-quyen-agent-adr-0024.md` |
| scoop-bucket | `HD-0055` | `logs/handover/20261206_HD-0055_toan-quyen-agent-adr-0024.md` |
| tsucontact | `HD-0056` | `logs/handover/20261206_HD-0056_toan-quyen-agent-adr-0024.md` |
| tsucwico | `HD-0057` | `logs/handover/20261206_HD-0057_toan-quyen-agent-adr-0024.md` |
| tsulink | `HD-0058` | `logs/handover/20261206_HD-0058_toan-quyen-agent-adr-0024.md` |
| tsutramon | `HD-0059` | `logs/handover/20261206_HD-0059_toan-quyen-agent-adr-0024.md` |

Việc chung: đồng bộ `v13.47.0`; đổi dòng bản quyền của chủ dự án `tsudev` -> `TsuMIND` (chủ dự án quyết 05/12/2026 qua qulythuchi,
NAMING 21.3; giữ bản quyền upstream và hồ sơ lịch sử); gỡ ghi chú "chờ chủ dự án" có gốc ở ADR-0014/0015/0020/0023; gộp PR đang treo qua `duyet-pr.py` làn C.
Riêng: repo có cổng (homebrew-tap, scoop-bucket, linux-packages, tsumind) thay B.1b + nâng mẫu cổng 13.46.1; tsuscan, sound-db, tsusync đổi
check bắt buộc `Quy ước tsudev` cùng ruleset (`ruleset-mau.py --ghi --repo <r> --doi-check ...`, chủ dự án chạy); app-la-ban, ban-do-3d đổi
tên job thẳng (không có check bắt buộc).

Không gửi: `ubnd*`, `wedding-sumy` (tài khoản khách, ADR-0003 tầng 2); repo còn lại (tsu2015, tsuswico, tsumind-infra, tsudev-org-dotgithub, ...) chỉ
cần đồng bộ theo lịch thường - không có phần "chờ chủ dự án", check tên cũ hay dòng bản quyền `tsudev`.

## 3. Bài học rút ra

- Phát phiếu hàng loạt: quét trước bằng dấu hiệu cụ thể (chuỗi trong AGENTS/STATE, tệp cổng, tên check trong ruleset qua API) để phiếu con
  chỉ chứa việc thật của repo đó, thay vì một phiếu chung chung cho mọi repo.
- Tên check trong workflow chưa chắc là check bắt buộc: đọc ruleset qua API mới biết repo nào phải đổi cùng ruleset (đo: 3/5).

## 4. Kết quả

- 25/12/2026: phiếu con cuối (`HD-0052`, app-la-ban) xong ở app-la-ban #154. Mọi phiếu con đã đóng.
