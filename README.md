# tsumind-standards

[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/17429/badge)](https://www.bestpractices.dev/projects/17429)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/tsumind-org/tsumind-standards/badge)](https://scorecard.dev/viewer/?uri=github.com/tsumind-org/tsumind-standards)

**Nguồn chân lý** của hệ sinh thái [TsuMIND](https://tsumind.com): quy ước, tài
liệu chuẩn, design token và script đồng bộ dùng chung cho mọi project, tool, và
phần mềm.

Một sản phẩm của [TsuMIND](https://tsumind.com).

Mọi repo con (`tsumind`, `tsuswico`, ...) mang một **bản sao chỉ-đọc** tại
`.standards/` và đồng bộ xuống từ đây. Không sửa ngược.

> **Bắt đầu ở đâu:** đọc [`AGENTS.md`](AGENTS.md) trước. Đó là điểm vào bắt buộc
> của mọi phiên làm việc, cho cả lập trình viên và agent AI.
> Bản đồ đầy đủ: [`docs/00-INDEX.md`](docs/00-INDEX.md).

## English summary

`tsumind-standards` is the single source of truth for the TsuMIND ecosystem: engineering conventions (Git workflow,
versioning, security baseline, threat model, testing, packaging, store submission), design tokens, the agent protocol
and the scripts that sync these files into every product repository (`scripts/sync-standards.sh`, verified against
`MANIFEST.sha256`) and enforce them in CI (`scripts/check-standards.sh`). Documents are in Vietnamese.
Contributing: [`CONTRIBUTING.md`](CONTRIBUTING.md#english) · Security: [`SECURITY.md`](SECURITY.md#english-summary) ·
License: AGPL-3.0-only.

## Đưa bộ quy ước vào một repo

Repo này là **Public**, nên đồng bộ **không cần token, không cần đăng nhập**:

```bash
mkdir -p scripts
curl -fsSL https://raw.githubusercontent.com/tsumind-org/tsumind-standards/main/scripts/sync-standards.sh \
  -o scripts/sync-standards.sh
chmod +x scripts/sync-standards.sh
./scripts/sync-standards.sh
```

Các bước còn lại (ghép `.gitignore`, dựng `logs/`, bật cổng kiểm CI):
[`docs/SYNC.md`](docs/SYNC.md) mục 3.

## Nội dung

| Đường dẫn | Vai trò |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Điểm vào bắt buộc, nạp đầu mỗi phiên. Bất khả xâm phạm ở repo con |
| [`SECURITY.md`](SECURITY.md) | Chính sách bảo mật và kênh báo lỗ hổng |
| [`VERSION`](VERSION) | Phiên bản hiện tại của bộ quy ước |
| [`MANIFEST.sha256`](MANIFEST.sha256) | SHA-256 của từng file quy ước, để repo con xác minh toàn vẹn |
| [`docs/`](docs/) | 16 tài liệu chuyên đề - xem [`docs/00-INDEX.md`](docs/00-INDEX.md) |
| [`tokens/design-tokens.json`](tokens/design-tokens.json) | Lớp nền chung của giao diện (nền, chữ, trạng thái) |
| [`tokens/products/`](tokens/products/) | Lớp bản sắc: mỗi sản phẩm một tệp (màu nhấn, bố cục, bo góc, hoạ tiết, font) |
| [`tokens/tokens.css`](tokens/tokens.css), [`tokens/products.css`](tokens/products.css) | Bản CSS **sinh tự động** từ JSON, không sửa tay |
| [`templates/`](templates/) | `.gitignore` chuẩn theo nền tảng, mẫu `logs/`, mẫu `AGENTS.md` cho repo con |
| [`scripts/`](scripts/) | Đồng bộ, cổng kiểm, sinh token, canh tương phản |
| [`proposals/`](proposals/) | Đề xuất đẩy ngược từ repo con |
| [`exceptions/`](exceptions/) | Ngoại lệ đã được duyệt, làm tiền lệ tham chiếu |

## Cổng kiểm

Bộ quy ước tự canh chính mình. Các script chạy được cục bộ và trên CI:

```bash
./scripts/check-standards.sh        # cổng kiểm tổng: gitignore, file nhạy cảm, gạch ngang, token, manifest
node scripts/build-tokens.mjs       # sinh lại tokens.css + products.css từ JSON
node scripts/check-contrast.mjs     # kiểm mọi cặp màu lớp nền đạt ngưỡng WCAG
node scripts/gen-product-palette.mjs <id>  # sinh màu nhấn của một sản phẩm từ hue/chroma
node scripts/check-products.mjs     # lớp bản sắc: WCAG, đúng danh mục, khớp tài liệu
./scripts/make-manifest.sh          # sinh lại MANIFEST.sha256, chỉ ở PR phát hành
```

Quy tắc không có cổng canh chỉ là lời khuyên. Bảng token v1.0.0 từng vi phạm
chính quy tắc tương phản của mình ở cả ba chế độ mà không ai phát hiện - đó là
lý do `check-contrast.mjs` tồn tại.

## Đổi quy ước

1. Tách nhánh, sửa file tương ứng.
2. Ghi một mẩu thay đổi: `python3 scripts/thay-doi.py moi --muc patch|minor|major "..."`. Thay đổi phá vỡ thì phải có mục
   **Hướng dẫn nâng cấp**. Số phiên bản và CHANGELOG do PR phát hành ghi ([`docs/VERSIONING.md`](docs/VERSIONING.md) mục 1.1).
3. Chạy `./scripts/check-standards.sh`.
4. Mở PR. Chi tiết: [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Vì sao Public

Đổi từ Private sang Public ngày 24/08/2026, vì Private đang phản tác dụng với
chính mục tiêu bảo mật và 0 đồng:

- Private buộc **mỗi repo con phải giữ một token** để đồng bộ. Đó là đẻ thêm
  secret phải quản lý, không phải bảo vệ.
- GitHub Actions **không giới hạn phút** với repo Public; Private free chỉ có
  2.000 phút/tháng.
- **CodeQL, Secret Scanning, Push Protection miễn phí với repo Public**; với
  Private phải mua GitHub Advanced Security.
- Nội dung repo là quy ước, mã màu, cấu trúc thư mục - **không chứa bí mật nào**.
  Che nó đi không bảo vệ được gì.

## Giấy phép

[AGPL-3.0-only](LICENSE), bản quyền thuộc TsuMIND ([`NOTICE`](NOTICE)). Bản `13.125.0` trở về trước theo giấy phép MIT.
