# PHIẾU - TM7XR-CK2: đổi `context` check bắt buộc trong ruleset `main` của `qulythuchi`

- **Mã phiếu**: 20261201-TM7XR-CK2 - **Từ**: phiên repo `qulythuchi` (01/12/2026) - **Đến**: phiên điều phối (admin org)
- **Trạng thái**: ĐÓNG (01/12/2026, ghi nhận 23/12/2026) - **Gốc**: phiếu `20261201-TM7XR` mục 1.3; `TSUMIND_MIGRATION.md` 0.6.3 bước 2

## 1. Việc cần làm

Repo: `tsumind-org/qulythuchi`. PR đổi tên job: **#108** (`chore/tm7xr-standards-v10-10-0`, kèm đồng bộ v10.10.0).

| Cũ | Mới |
| --- | --- |
| `Quy ước tsudev` | `Quy ước` |

```bash
GH_TOKEN=$(gh auth token --user tsudev-tsudev) scripts/b11/ruleset-check-rename.sh tsumind-org/qulythuchi "Quy ước tsudev" "Quy ước"
GH_TOKEN=$(gh auth token --user tsudev-tsudev) scripts/b11/ruleset-check-rename.sh --ap tsumind-org/qulythuchi "Quy ước tsudev" "Quy ước"
```

PR khác đang mở ở repo: không (đo 01/12/2026) ⇒ đổi ruleset không làm treo PR khác.

## 2. Sau khi đổi

Ghi dòng kết quả dưới đây (hoặc nhắn phiên `qulythuchi`): phiên repo merge #108 ngay.

## 3. Kết quả (phiên điều phối điền)

- 01/12/2026 - phiên điều phối (chủ dự án cho phép chạy `--ap` trong phiên): `scripts/b11/ruleset-check-rename.sh --ap
  tsumind-org/qulythuchi "Quy ước tsudev" "Quy ước"` ⇒ ruleset `main-bao-ve` (#27432039) đã ghi, đọc lại khớp. `--kiem` sau khi
  đổi: `Quy ước`, `Quét lộ bí mật (gitleaks)`, `Lõi Dart (packages/core)`, `App Flutter (apps/app)`, `Máy chủ (services/sync-api)`.
- Phiên qulythuchi merge PR #108 khi check xanh. Phiếu ĐÓNG.
