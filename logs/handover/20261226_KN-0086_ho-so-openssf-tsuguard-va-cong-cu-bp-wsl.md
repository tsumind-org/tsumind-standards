# PHIẾU KN-0086 - Ghi sổ hồ sơ OpenSSF của Tsu Guard và sửa đường dẫn cũ trong bp-wsl.cjs

- **Mã phiếu**: KN-0086
- **Từ**: `tsumind-org/tsuguard` - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 26/12/2026
- **Trạng thái**: ĐANG XỬ LÝ (27/12/2026) - sổ đã ghi; `bp-wsl.cjs` chỉ có ở máy `dell`, máy đó tự sửa hai dòng
- **Ưu tiên / hạn**: thấp
- **AKB**: không

## 1. Bối cảnh

Hồ sơ OpenSSF Best Practices của `tsuguard` đã nộp ngày 26/12/2026 và đạt passing 100%, id **18734**. Công cụ dùng chung
`~/projects/logs/tools/bestpractices/bp-wsl.cjs` không chạy được trên máy `dell` vì trỏ tới hai đường dẫn cũ, nên phiên này dùng một bản sao đã
sửa. Bản gốc chưa sửa vì nằm ngoài repo của phiên gửi.

## 2. Việc / đề xuất cụ thể

- [x] Thêm dòng `tsuguard` | 18734 | passing (26/12/2026) vào `docs/CERTIFICATION.md` mục 6.
- [ ] Sửa `bp-wsl.cjs` dòng 13: `playwright-core` đang trỏ `~/projects/tsudev/node_modules/`, thư mục này không còn sau khi dời bố cục.
- [ ] Sửa `bp-wsl.cjs` dòng 40: `chromium-1254` đang ghi cứng, máy hiện có `chromium-1260`. Nên tìm bản mới nhất trong `~/.cache/ms-playwright/`.

## 3. Bằng chứng

- <https://www.bestpractices.dev/projects/18734.json>: `badge_level` = `passing`.
- PR tsuguard #107 gắn huy hiệu vào README.
- Bản sao chỉ đổi hai đường dẫn trên; đã chạy đủ `new`, `fill` chạy thử và `fill --submit`.

## 4. Bài học rút ra

- `test_most` và `build_floss_tools` khai `Unmet` vẫn đạt passing. App Windows liên kết bằng MSVC nên khai `Unmet` ở `build_floss_tools`.
- Phiên đăng nhập trong `bp-profile` có thể hết hạn: soạn và rà xong hồ sơ trước, rồi mới nhờ chủ dự án đăng nhập một lần bằng `new ... --headed`.

## 5. Tiêu chí xong

- Sổ mục 6 có `tsuguard`; `bp-wsl.cjs inspect 18734` chạy được trên máy `dell`.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
