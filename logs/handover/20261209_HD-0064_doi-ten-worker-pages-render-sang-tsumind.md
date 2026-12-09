# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Đổi tên Worker / Pages / Render `tsudev*` sang `tsumind*` + rà tên, mô tả mọi dự án theo TsuMIND

- **Mã phiếu**: HD-0064 (`HD` - đổi định danh hạ tầng dùng chung: mọi repo có cấu hình deploy phải sửa theo)
- **Từ**: tsutmylink (phiên `agent-tsutmylink`) - **Đến**: tsumind-standards (phiên điều phối) ⇒ chia phiếu con cho từng repo sở hữu
- **Thời điểm**: 09/12/2026
- **Trạng thái**: ĐÓNG - gộp vào HD-0062 / ADR-0029 (09/12/2026, bộ quy ước v13.68.1)
- **Ưu tiên / hạn**: vừa - làm theo đợt, KHÔNG gộp một lượt (mục 5)
- **AKB**: không
- **Chủ dự án giao**: 09/12/2026 - "đổi tên Worker hoặc Render thành tsumind-* (gồm cập nhật tên, nội dung, mô tả của mọi dự án cho phù hợp
  tên gọi hệ sinh thái TsuMIND)"; ủy quyền agent tự chọn và làm các bước cần thiết.

## 1. Bối cảnh

D-18 (30/11/2026, `TSUMIND_MIGRATION.md`) đổi MỌI tên `tsudev` sang `tsumind`. Org/repo GitHub và tên miền đã chuyển; tài nguyên hạ tầng
Cloudflare/Render còn nhiều tên cũ. Kiểm kê CHỈ ĐỌC 09/12/2026 (GET API, tài khoản Cloudflare TsuMIND + Render; token không in):

### 1.1. Worker (23) - tên còn `tsudev`

| Worker | Sửa lần cuối | Ghi chú |
| --- | --- | --- |
| `tsudev` | 08/12 | repo website chính (cần xác nhận) |
| `tsudev-console` | 03/12 | ĐÃ có `tsumind-console` (09/12) ⇒ bản cũ có thể chỉ còn 301 hoặc thừa |
| `tsudev-id` | 03/12 | ĐÃ có `tsumind-id` (09/12) ⇒ như trên |
| `tsudev-mta-sts` | 24/11 | ĐÃ có `tsumind-mta-sts` (01/12); MTA-STS của zone `tsudev.com` - còn cần nếu zone cũ còn nhận thư |
| `tsudev-newsroom-cron` | 09/12 | cron đang chạy |
| `tsudev-swico` | 12/11 | ĐÃ có `tsuswico` (01/12) ⇒ có thể thừa |
| `pkg-tsudev` | 05/12 | kho gói - URL có thể nằm trong cấu hình máy người dùng ⇒ mục 5 |

Worker tên đúng (không đổi): `tsucontact`, `tsufiles`, `tsuswico`, `tsudisk`, `tsumind-*`, `lotus-share`, `qulythuchi`, `sound-db`,
`tsucwico-website`. Tên tiếng Việt bỏ dấu (`la-ban-api`, `la-ban-api-staging`, `ban-do-3d-api`, `ban-do-3d-phong`) - mục 2 điểm 6.

### 1.2. Pages (16) - tên còn `tsudev`

`tsudev`, `tsudev-trafficmonitor` (sản phẩm nay là Tsu Tramon), `tsudev-luyen-go-phim`, `tsudev-noi-hinh-giong-nhau`, `tsudev-lat-manh-ghep`,
`tsudev-chu-chim-vo-canh`, `tsudev-xin-chao-nui-cam`, `tsudev-nuicam3d`, `tsudev-nuicam3d-studio`, `tsudev-ban-do-3d`, `tsudev-ban-do-3d-studio`.
Hai dự án `tsudev-ban-do-3d*` chưa có tên miền `*.tsumind.com` (chỉ `*.tsudev.com`). Tên đúng: `tsutmylink`, `tsuscan`; tên tiếng Việt:
`la-ban-landing`, `la-ban-status`, `la-ban-admin`.

### 1.3. Render (1)

`tsudev-backend` (web service, `https://tsudev-backend.onrender.com`).

## 2. Việc cụ thể (phiên điều phối)

- [ ] 1. Lập bảng sở hữu: mỗi tài nguyên ⇒ repo + tệp khai tên (`wrangler.*` `name`, `--project-name` trong workflow, `render.yaml`) +
      tham chiếu URL `*.workers.dev`/`*.pages.dev`/`*.onrender.com` (`grep -r` toàn `~/projects`, gồm app đã phát hành, updater, manifest
      winget/Scoop, tài liệu). Tra nhanh 09/12 (cần xác nhận): `tsudev`, `tsudev-console`, `tsudev-id`, `tsudev-newsroom-cron`, `tsudev-backend`
      ⇒ `tsumind-codeowners`/repo website chính; `tsudev-mta-sts` ⇒ bộ quy ước; `tsudev-nuicam3d*` ⇒ repo `tsudev-nuicam3d`.
- [ ] 2. Mỗi repo sở hữu nhận phiếu con (`HD` ở `logs/handover/` của repo đó) - phiên sản phẩm tự sửa cấu hình deploy của mình; phiên
      điều phối chỉ làm phần tài khoản (DNS, route, Custom Domain, Access, WAF - nhóm quyền điều phối theo ADR-0003).
- [ ] 3. **Worker** - không đổi tên tại chỗ: deploy bản `tsumind-<x>` (đổi `name` trong `wrangler.*`), chuyển route/Custom Domain, secret
      (`wrangler secret put` qua stdin), cron, binding D1/KV/R2/Durable Object (DO có dữ liệu: cần migration chuyển lớp - KHÔNG xoá bản cũ
      trước khi dữ liệu sang xong), đo bản mới phục vụ đúng, RỒI mới gỡ route + cron khỏi bản cũ (tránh cron chạy trùng).
- [ ] 4. **Pages** - tên dự án không đổi được: tạo dự án `tsumind-<x>`, deploy, chuyển Custom Domain sang dự án mới, sửa `--project-name`
      trong workflow, đo `200`. Dự án cũ: GIỮ (mục 5), nội dung thay bằng trang chuyển hướng 301 sang tên miền mới.
- [ ] 5. **Render** - đổi tên hiển thị bằng API (`PATCH /v1/services/{id}`, trường `name`) + `render.yaml`; URL `*.onrender.com` gắn với slug
      lúc tạo - **cần xác minh** có đổi theo không. Cần URL mới ⇒ tạo service mới, chuyển biến môi trường + tên miền riêng, giữ service cũ tới
      khi hết tham chiếu.
- [ ] 6. Tên tiếng Việt bỏ dấu (`la-ban-*`, `ban-do-3d-*`) trái `NAMING_CONVENTION.md` mục 20 (tài nguyên đám mây `MUST` tiếng Anh) - mục 20
      chỉ áp định danh mới và đợt đổi có kế hoạch ⇒ phiên điều phối quyết có gộp vào đợt này không (tên tiếng Anh theo chủ sản phẩm, vd.
      `la-ban` ⇒ `compass` đã dùng ở tên miền).
- [ ] 7. **Tên, nội dung, mô tả mọi dự án**: rà mô tả repo GitHub (`gh repo edit --description/--homepage`, topics), README, `package.json`
      `name/description/homepage`, `Cargo.toml`, `pubspec.yaml`, Render, hồ sơ cửa hàng, thẻ `/apps` ⇒ còn "TsuDEV"/`tsudev` thì đổi sang
      "TsuMIND"/`tsumind` (giữ các tên BẤT KHẢ XÂM PHẠM ở `~/.claude/CLAUDE.md` và định danh đã phát hành theo mục 20). Cổng:
      `check-naming.sh` `NAMING_LEGACY=full NAMING_STRICT=1` ở mọi repo.
- [ ] 8. Thư mục cục bộ còn tên cũ (`~/projects/tsudev`, `~/projects/tsudev-standards`, `~/projects/tsudev-nuicam3d`) - đổi theo
      `TSUMIND_MIGRATION.md` (sửa đường dẫn trong hook/AKB/script trước).

## 3. Bằng chứng

```
GET /accounts/<id>/workers/scripts     ⇒ 23 Worker (mục 1.1)
GET /accounts/<id>/pages/projects      ⇒ 16 dự án, total_count 16 (mục 1.2)
GET https://api.render.com/v1/services ⇒ 1 service (mục 1.3)
```

Chạy từ phiên `agent-tsutmylink` 09/12/2026, token tầng 1 nhóm `workers`/`pages` và Render, CHỈ phương thức GET.

## 4. Bài học rút ra

- Đổi tên hạ tầng = "tạo mới + chuyển + giữ cũ", không phải đổi tại chỗ: Pages không đổi tên được; Worker tên mới là script mới (route,
  secret, cron, DO không tự theo).
- **Tên miền con dùng chung toàn cầu cũng có thể bị chiếm như tên repo GitHub**: `*.pages.dev` (và slug `*.onrender.com`) là không gian tên
  chung - xoá dự án cũ có thể trả tên cho người khác; URL cũ trong app đã cài, tài liệu, công cụ sẽ trỏ sang nội dung của họ (chính sách giải
  phóng tên của Cloudflare/Render **cần xác minh**; tới khi rõ thì coi như chiếm được). `*.workers.dev` nằm dưới tên miền con riêng của
  tài khoản nên rủi ro thấp hơn.
- Kiểm kê bằng API chỉ đọc trước rồi đối chiếu `grep` mã nguồn - tài nguyên "mồ côi" (bản cũ còn chạy cạnh bản `tsumind-*`) chỉ lộ ra khi
  so hai danh sách.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Tạo `tsumind-*`, chuyển tên miền, GIỮ bản cũ làm trang 301 vô thời hạn (như tên repo GitHub cũ) | Không gãy URL cũ, không trả tên cho kẻ chiếm | Thêm tài nguyên phải giữ | tsutmylink - **đề xuất** |
| B. Tạo mới rồi xoá bản cũ khi `grep` hết tham chiếu | Gọn | Tham chiếu ngoài kho (app đã cài, máy người dùng) không `grep` được; tên bị chiếm ⇒ lừa đảo dưới URL cũ | - |
| C. Giữ nguyên tên hạ tầng (người dùng chỉ thấy tên miền) | Không rủi ro | Trái D-18 và yêu cầu chủ dự án 09/12 | - |

Thứ tự đợt đề xuất: (1) bản cũ đã có bản `tsumind-*` song song (`tsudev-console`, `-id`, `-mta-sts`, `-swico`) - xác minh rồi chuyển 301;
(2) Pages trò chơi/landing tĩnh; (3) Worker có cron/binding/DO (`tsudev`, `tsudev-newsroom-cron`, `pkg-tsudev`); (4) Render. Mỗi đợt một
phiếu con, deploy qua CI (tầng 0), đo `200` tên miền mới + `301` tên cũ.

## 6. Tiêu chí xong

- Kiểm kê lại bằng GET: không còn tài nguyên ĐANG PHỤC VỤ mang tên `tsudev` (bản cũ chỉ còn trang 301, ghi trong bảng giữ tên).
- Mọi tên miền `*.tsumind.com` trả `200`, tên cũ trả `301`; CI mọi repo xanh; mỗi cron chạy đúng một bản.
- `check-naming.sh` strict đạt mọi repo; mô tả GitHub/README/hồ sơ không còn "TsuDEV" ngoài ngoại lệ đã khai.
- tsutmylink: không có tài nguyên phải đổi (Pages `tsutmylink`, tên miền `tmylink.tsumind.com` đã đúng chuẩn).

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: đối chiếu với ADR-0029 (v13.65.0) - đã có sẵn mọi quy tắc phiếu đề xuất: phương án A (Pages cũ KHÔNG BAO GIỜ xoá, chỉ còn
  `_redirects` 301, tên `tsudev-*.pages.dev` bất khả xâm phạm), Worker theo sổ tay 7 bước (cron gỡ ở cũ trước), Render chỉ đổi tên (URL
  `*.onrender.com` giữ nguyên, không tạo lại). Bổ sung ADR-0029 mục 5.1 + 5.3 (v13.68.1): Worker `tsudev-mta-sts` (phiếu XD-0039,
  tsumind-infra), `tsudev-swico` (XD-0038, tsuswico), Pages `tsudev` vào danh sách giữ tên; tên tiếng Việt bỏ dấu KHÔNG đổi đợt này (lý do ở 5.3);
  mô tả/tên hiển thị thuộc mục 2.1. Tiến độ: phiên tsumind xong 3/5 Worker (PR tsumind#543), theo dõi trong HD-0062.
- **Ngày**: 09/12/2026
- **Ghi chú cho phiên gửi**: tsutmylink không có tài nguyên phải đổi - không cần làm gì thêm.
