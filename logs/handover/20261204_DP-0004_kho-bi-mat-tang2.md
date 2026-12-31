# PHIẾU ĐIỀU PHỐI - Kho bí mật có CLI: cách nạp mới cho token tầng 2 (Phase KV1)

- **Mã phiếu**: DP-0004
- **Từ**: tsumind-standards (phiên điều phối, Phase KV1, hàng đợi Q8) - **Đến**: 4 repo có token nền tảng tầng 2 (phiếu con `DP-0004.<repo>`)
- **Thời điểm**: 04/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: thấp - CHỈ thông báo, KHÔNG bắt chuyển ngay (phiếu KV1 B5.6); chuyển khi xoay token kế tiếp hoặc khi tiện
- **AKB**: không

## 1. Bối cảnh

ADR-0007 + `SECURITY_BASELINE.md` 12.7: token nền tảng lấy từ Bitwarden Secrets Manager CHỈ qua `tsu-kv` (`liet-ke`, `chay`, `nap`,
`so-sanh`). Bộ quy ước `13.23.0` thêm `tsu-kv tao-tep-nhap` / `xoa-tep-nhap`: đưa tệp `.env` máy vào kho bằng Import data mà giá trị
không qua chat/terminal/clipboard (`scripts/kv/README.md` mục 1.2 bước 3).

Đo 04/12/2026 (chỉ tên tệp trong `~/.config/tsumind/`, không mở): token nền tảng tầng 2 theo khuôn `<repo>-<nền tảng>.env`:

| Repo | Tệp tầng 2 | DP-0004 |
| --- | --- | --- |
| `qulythuchi` | `qulythuchi-cloudflare.env` | MỞ |
| `tsu2015` | `tsu2015-cloudflare.env` | MỞ |
| `tsuswico` | `tsuswico-cloudflare.env` | MỞ |
| `tsutramon` | `tsutramon-cloudflare.env` | MỞ |

Không phát: `ubnd-render.env` (tài khoản khách - ADR-0003 không gộp vào kho TsuMIND); tệp khoá ký/updater/keystore (`*-android*.env`,
`tsucwico-updater.env`, `tsufiles-khoa-*.env`, `sound-db-upload.env`, `khoa-ky/`) - ADR-0007 B6: KHÔNG đưa khoá ký phát hành lên kho đám mây.

## 2. Việc cần làm (phiên điều phối)

- [x] Cấp mã + phát 4 phiếu con, nhắn phiên đang chạy
- [ ] Theo dõi "Kết quả" ở hàng đợi Q4 (không hạn cứng)

## 3. Bằng chứng

- Phiếu `20261202-KV1` mục B5.6; ADR-0007 mục 3.2-3.4; `scripts/kv/README.md`.

## 4. Bài học rút ra

- `tsu-phieu moi --con` phải đi cùng lần cấp phiếu cha; cấp cha riêng rồi mới thêm con thì công cụ không có lệnh bổ sung (đã ghi sổ con
  bằng chính lớp `So` của công cụ - có khoá `flock`).

## Kết quả

(theo dõi ở Q4)

31/12/2026, đo tệp phiếu trên máy `dell`: còn MỞ ở `qulythuchi`, `tsuswico`.
