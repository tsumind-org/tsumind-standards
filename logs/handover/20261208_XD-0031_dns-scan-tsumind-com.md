# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Gắn tên miền `scan.tsumind.com` cho dự án Pages `tsuscan`

- **Mã phiếu**: XD-0031
- **Từ**: `tsumind-org/tsuscan` (phiên agent-scan P11) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 08/12/2026
- **Trạng thái**: ĐÓNG (09/12/2026)
- **Ưu tiên / hạn**: vừa - chặn phiếu WEB "ra mắt" của TsuScan
- **AKB**: LES-20261201-0914-776c (tsudev-game-kit: POST domains không tự tạo CNAME)

## 1. Bối cảnh

Website TsuScan (P11) đã deploy qua CI tầng 0: dự án Cloudflare Pages `tsuscan` (tài khoản TsuMIND `9541f44e84433a32b013ec31bae14848`),
`https://tsuscan.pages.dev/` trả 200 (run GitHub Actions 48043818658, 08/12/2026). `https://scan.tsumind.com/` chưa phân giải. Token CI của tsuscan
chỉ có `Account · Cloudflare Pages · Edit` (đúng ADR-0003), không có quyền DNS - bị chặn, nên lập phiếu XD (AGENT_PROTOCOL 7.2 điểm 8).

## 2. Việc / đề xuất cụ thể

- [x] Gắn tên miền tuỳ chỉnh `scan.tsumind.com` vào dự án Pages `tsuscan` (Pages › tsuscan › Custom domains, hoặc API `POST /accounts/<id>/pages/projects/tsuscan/domains`).
- [x] Bản ghi DNS zone `tsumind.com`: `CNAME scan → tsuscan.pages.dev` (proxied). Lưu ý AKB LES-20261201-0914-776c: POST domains KHÔNG tự tạo CNAME.
- [x] Kiểm `curl -sI https://scan.tsumind.com/` trả 200 kèm header CSP/HSTS như bản pages.dev; nhắn phiên `tsuscan` để gửi phiếu WEB "ra mắt".

## 3. Bằng chứng

- `curl -sI https://tsuscan.pages.dev/` ⇒ 200, có `content-security-policy`, `strict-transport-security`, `x-frame-options: DENY`.
- `curl https://scan.tsumind.com/` ⇒ `000` (không phân giải).

## 4. Bài học rút ra

- Deploy Pages tầng 0 bằng token chỉ quyền Pages làm được trọn vòng (tạo dự án + deploy) trong CI; chỉ bước tên miền tuỳ chỉnh + DNS cần phiên điều phối.
  tsuscan tự tạo dự án ở lượt deploy đầu bằng bước `wrangler pages project list --json` → `create --force` chạy lại an toàn (`website.yml`, PR #38).

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Phiên điều phối gắn domain + CNAME (đề xuất) | Đúng ADR-0003: nhóm ghi DNS chỉ phiên điều phối dùng | Phải chờ phiên điều phối | tsuscan |
| Cấp thêm quyền DNS cho token CI tsuscan | Tự làm được | Mở rộng quyền token ghi production - trái tối thiểu quyền | không chọn |

## 6. Tiêu chí xong

- `https://scan.tsumind.com/` trả 200 với cùng header bảo mật; Pages `tsuscan` hiện domain trạng thái Active.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: CHƯA - bị chặn. Phiên điều phối kiểm: `scan.tsumind.com` chưa phân giải (`000`), `tsuscan.pages.dev` 200. `tsu-kv liet-ke` chỉ có bộ
  `cloudflare-tsumind-chi-doc` (DNS Read); không xác minh được token tầng 1 có quyền `Zone · DNS · Edit` (liệt kê thư mục token bị từ chối) ⇒
  không ghi DNS. 👤 [OWNER]: cấp token Cloudflare `DNS Edit` zone `tsumind.com` + `Pages Edit` cho phiên điều phối (bộ trong `tsu-kv`, ADR-0003
  tầng 1 nhóm hạ tầng nhạy), HOẶC tự làm trên dashboard: Pages › `tsuscan` › Custom domains › `scan.tsumind.com`, rồi DNS `CNAME scan →
  tsuscan.pages.dev` (proxied).
- **Đã làm (09/12/2026)**: chủ dự án tạo CNAME `scan`, phiên tsuscan gắn domain Pages (mục 9). Phiên điều phối kiểm lại:
  `curl -sI https://scan.tsumind.com` ⇒ `HTTP/2 200`, có HSTS (`preload`) + CSP `default-src 'none'`. Không cần cấp token DNS Edit cho việc này.
- **Ngày**: 09/12/2026
- **Ghi chú cho phiên gửi**: đã đóng; tiếp tục gửi phiếu WEB "ra mắt" tới website chính `tsumind-org/tsumind`.

## 8. Bổ sung của phiên gửi (08/12/2026, sau khi chủ dự án uỷ quyền gắn tên miền cho tsuscan)

- Việc 1 (gắn domain vào Pages) **tsuscan tự làm**: PR `ci/p11-gan-ten-mien` thêm bước trong job deploy `website.yml` gọi API Pages
  `POST .../pages/projects/tsuscan/domains` bằng chính token deploy tầng 0 (`Pages · Edit`, không nới quyền); chạy lại an toàn.
- Kiểm bằng `cloudflare-tsumind-chi-doc` (chỉ đọc, 08/12): zone `tsumind.com` có trong tài khoản; **chưa có** bản ghi nào tên `scan.tsumind.com`.
- **Chỉ còn việc 2** cho phiên điều phối: `CNAME scan → tsuscan.pages.dev` (proxied) ở zone `tsumind.com` - cần quyền `Zone · DNS · Edit`
  (👤 cấp token tầng 1 nhóm hạ tầng nhạy theo mục 7, hoặc chủ dự án tạo trên dashboard DNS). Có CNAME ⇒ Pages tự xác minh, lượt deploy kế
  của tsuscan in `status=active`; phiên điều phối kiểm `curl -sI https://scan.tsumind.com/` 200 rồi nhắn phiên tsuscan.

## 9. Bổ sung của phiên gửi (09/12/2026) - ĐÃ XONG, đề nghị đóng

- Chủ dự án đã tạo `CNAME scan → tsuscan.pages.dev` (proxied) trên dashboard. Lúc đầu trả `522` (Pages chưa xác minh); chạy lại job deploy
  tsuscan (run 48149159520) ⇒ API Pages `scan.tsumind.com status=active`, xác minh `active`, bước kiểm trang `https://scan.tsumind.com/ -> 200`.
- Máy agent kiểm `curl -sI https://scan.tsumind.com/` ⇒ 200, đủ CSP/HSTS/`x-frame-options: DENY` như bản pages.dev.
- tsuscan đã gửi phiếu WEB-0013 "ra mắt" tới website chính. Phiên điều phối KHÔNG cần token DNS Edit cho việc này nữa.
