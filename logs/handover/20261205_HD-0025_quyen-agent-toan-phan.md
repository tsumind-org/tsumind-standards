# PHIẾU ĐIỀU PHỐI HD-0025 - Quyền agent toàn phần có rào chắn: tự duyệt Environment, rerun cổng `pull_request_target` (ADR-0022)

- **Mã phiếu**: HD-0025
- **Từ**: tsumind-standards (phiên điều phối) - **Đến**: mọi repo TsuMIND có Environment trong workflow (phiếu con `HD-0025.<repo>`)
- **Thời điểm**: 05/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - chủ dự án muốn mọi task/Phase không dừng chờ bấm duyệt
- **AKB**: không

## 1. Bối cảnh

Chủ dự án quyết 04/12/2026 (phiếu `XD-0003`, bộ quy ước `13.38.0`, ADR-0022): agent tự duyệt `pending_deployments` của MỌI Environment
(deploy và khoá ký) **chỉ qua** `scripts/agent-hooks/duyet-moi-truong.py`; cổng `pull_request_target` chạy trước lượt Approve thì agent tự
`gh run rerun`; `duyet-pr.py --gop` từ chối PR xếp chồng (base khác nhánh mặc định, `KN-0024`).

## 2. Phiếu con (quét `environment:` trong `.github/workflows` ngày 05/12/2026)

| Repo | Environment | Phiếu con |
| --- | --- | --- |
| linux-packages | `packages` (ký) | `HD-0025.linux-packages` |
| tsudisk | `packages` (ký), `versions` | `HD-0025.tsudisk` |
| qulythuchi | `release`, `production` | `HD-0025.qulythuchi` |
| sound-db | `release`, `production` | `HD-0025.sound-db` |
| tsutmylink | `production`, `release` | `HD-0025.tsutmylink` |
| tsutramon | `release` | `HD-0025.tsutramon` |
| quansu-xanuicam | `production` | `HD-0025.quansu-xanuicam` |
| homebrew-tap | `bot` | `HD-0025.homebrew-tap` |
| scoop-bucket | `bot` | `HD-0025.scoop-bucket` |

Không gửi: `ubnd*` (tài khoản khách, ADR-0003 tầng 2 - giữ người duyệt là chủ dự án/khách); repo không có Environment chỉ cần đồng bộ
`13.38.0` theo lịch thường.

## 3. Bài học rút ra

- "Toàn quyền tự động" chỉ có hiệu lực khi đủ ba lớp: ADR, công cụ tất định có `allow` + `autoMode.allow`, bản sao công cụ/mẫu quyền do chủ
  dự án cài. Thiếu một lớp thì phiên vẫn dừng hoặc bị bộ phân loại chặn (`XD-0003` mục 4, `XD-0006`).

## 4. Kết quả

- Bộ quy ước: nhánh `feat/adr-0022-quyen-agent-toan-phan`, `13.38.0`. Phiếu con: chờ từng repo điền.

- 31/12/2026, đo tệp phiếu trên máy `dell`: còn MỞ ở `quansu-xanuicam`, `homebrew-tap`; chưa tìm thấy phiếu con ở `sound-db`.
