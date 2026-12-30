# PHIẾU BÀN GIAO MTA1 - Chuyển MTA-STS sang `enforce` (09/12/2026) + rà soát DMARC Management hằng tháng

- **Mã phiếu**: 20261125-MTA1
- **Thời điểm**: 25/11/2026
- **Người gửi**: phiên điều phối `~/projects` (Claude Code), theo yêu cầu chủ dự án 25/11/2026
- **Người nhận**: agent của repo `~/projects/tsudev-standards/tsudev-standards` (chủ sở hữu `docs/EMAIL.md` và
  `templates/email/mta-sts-worker/`)
- **Liên quan**: `docs/EMAIL.md` v1.1.0 mục 5, 5.2, 8; phiếu điều phối `~/projects/logs/handover/20261125-EM2_chuan-email-toan-he.md`;
  AKB `dieu-phoi` `ISS-20261124-2356-37a3`, `LES-20261125-0014-cc38` (mẹo 3, 6, 8)
- **Trạng thái**: ĐANG XỬ LÝ - Phần A XONG 31/12/2026 (`enforce` ở hai tên miền); Phần B lặp lại **ngày làm việc đầu tiên mỗi tháng**, bắt đầu
  **01/12/2026**

## 00. CẬP NHẬT 02/12/2026 - quy trình phần A ngày 09/12 (THAY mục 1 và A2.3, A2.5, A2.8; chủ dự án ủy quyền agent tự làm hết)

Mục 1 cũ đã lỗi thời: OAuth `wrangler login` bị cấm (ADR-0003), `~/.config/tsudev/cloudflare-dns.env` + `resend.env` cũ đã xoá 01/12.
Dùng (không in giá trị, nạp bằng `set -a; . <tệp>; set +a` trong subshell):

| Việc | Token / công cụ | Đã kiểm 02/12 |
| --- | --- | --- |
| Đếm báo cáo TLS-RPT, nhật ký Email Routing, DMARC Management (A1.1, A1.4, phần B) | `~/.config/tsumind/cloudflare-tsumind-chi-doc.env` (tầng 3, chỉ đọc, chủ dự án tạo 02/12) | chờ tạo |
| Deploy Worker `tsudev-mta-sts` (A2.3) | `~/.config/tsumind/cloudflare.env` (điều phối, active tới 01/03/2027) hoặc `cloudflare-tsumind-workers.env`; `npx wrangler deploy` với `CLOUDFLARE_API_TOKEN` từ tệp | Workers scripts/domains đọc 200 |
| DNS `_mta-sts.tsudev.com` (A2.5) | repo `tsumind-infra`: sửa `dns/tsudev.com.zone` dòng `_mta-sts` ⇒ `scripts/apply-zone.sh tsudev` (xem trước) ⇒ `--apply` (token `cloudflare.env`) - DNS là mã ở đó, KHÔNG PATCH tay | DNS đọc 200 |
| Thư thử (A2.8) | `~/.config/tsumind/resend.env` | - |
| Kiểm công khai | `tsumind-infra/scripts/verify-public.sh tsudev.com`, DoH, `curl` chính sách | không cần token |

**Điều kiện A1.1 - nội dung báo cáo TLS-RPT**: agent không đọc được Gmail. Quy tắc 02/12: agent đếm số báo cáo `delivered` 14 ngày
(GraphQL `emailRoutingAdaptive`, token chỉ đọc). >= 2 nguồn báo cáo (Google, Microsoft) và không có `deliveryFailed` ⇒ agent hỏi chủ dự án
MỘT câu "các báo cáo TLS trong Gmail có `total-failure-session-count` > 0 với `policy-type: sts` không?" (mở 2-3 tệp gần nhất). Chủ dự án
trả lời "sạch" ⇒ chuyển. Không có báo cáo / chủ dự án chưa trả lời ⇒ KHÔNG chuyển, lùi 7 ngày (16/12), ghi mục 5.

**Phiên bản bộ quy ước**: tài liệu A2.9 ghi `5.x.0` (cũ) ⇒ dùng MINOR kế tiếp của `VERSION` lúc làm (hiện 11.6.x ⇒ 11.7.0 hoặc số kế).
**`tsumind.com`**: Worker `tsumind-mta-sts` có lịch enforce riêng >= 15/12/2026 (tsumind-infra CHANGELOG-INFRA 01/12) - KHÔNG gộp vào 09/12.

## 0. Hiện trạng lúc bàn giao (đo 25/11/2026)

| Hạng mục        | Giá trị                                                                                                   |
| --------------- | --------------------------------------------------------------------------------------------------------- |
| MX              | `route1/2/3.mx.cloudflare.net`; STARTTLS chứng chỉ `CN=*.mx.cloudflare.net` (DigiCert), `Verify return code: 0` |
| `_mta-sts`      | `v=STSv1; id=20261125T01`                                                                                 |
| Chính sách      | Worker `tsudev-mta-sts` (custom domain `mta-sts.tsudev.com`), `mode: testing`, `mx: *.mx.cloudflare.net`, `max_age: 604800` |
| `_smtp._tls`    | `v=TLSRPTv1; rua=mailto:tls-rpt@tsudev.com` ⇒ luật Email Routing chuyển tiếp ⇒ Gmail nhãn `TsuDEV/Báo cáo TLS` (bỏ qua Hộp thư đến) |
| `_dmarc`        | `v=DMARC1; p=reject; sp=reject; adkim=r; aspf=r; rua=mailto:<mã>@dmarc-reports.cloudflare.net` (chỉ địa chỉ Cloudflare) |
| DMARC Mgmt      | Bật 25/11/2026. GraphQL `dmarcReportsSourcesAdaptiveGroups` trả lời được (chưa có số liệu lúc bàn giao)   |

## 1. Quyền và công cụ (không ghi giá trị bí mật vào repo/log/AKB)

| Việc                                       | Dùng                                                                                     |
| ------------------------------------------ | ---------------------------------------------------------------------------------------- |
| Deploy Worker, đọc Email Routing, GraphQL  | OAuth wrangler (`~/.config/.wrangler/config/default.toml`), hết hạn mỗi giờ ⇒ `npx wrangler whoami` để làm mới; hết hẳn ⇒ 👤 `wrangler login` |
| Sửa DNS `tsudev.com`                       | `~/.config/tsudev/cloudflare-dns.env` (`CLOUDFLARE_DNS_TOKEN`, quyền Edit zone DNS)      |
| Gửi thư thử                                | `~/.config/tsudev/resend.env` (Resend team giữ tsudev.com)                               |
| wrangler                                   | `~/projects/app-la-ban/node_modules/.bin/wrangler` (repo này không có `node_modules`); xoá `.wrangler/` sinh ra sau deploy |
| Đọc Gmail (báo cáo TLS-RPT)                | Không có quyền. Hỏi 👤, hoặc khi 👤 ủy quyền rõ trong phiên: Edge + CDP theo AKB `LES-20261125-0014` mẹo 8 |

## 2. PHẦN A - Chuyển MTA-STS sang `enforce` (đến hạn 09/12/2026)

### A1. Điều kiện bắt buộc (thiếu một điều ⇒ KHÔNG chuyển, lùi 7 ngày, ghi lý do vào mục 5)

1. **Báo cáo TLS-RPT ≥ 14 ngày, không có lỗi chính sách STS.** Đếm số báo cáo đã tới:
   GraphQL `emailRoutingAdaptive` lọc `to: "tls-rpt@tsudev.com"`, `status: delivered` (EMAIL.md mục 8.2). Nội dung
   từng báo cáo (JSON nén gzip, RFC 8460) ở Gmail nhãn `TsuDEV/Báo cáo TLS`: mọi mục `policy-type: sts` phải có
   `total-failure-session-count: 0`. Không đọc được nội dung ⇒ nhờ 👤 mở 2-3 báo cáo gần nhất (Google, Microsoft) xác nhận.
   Không có báo cáo nào ⇒ chưa đủ dữ liệu ⇒ KHÔNG chuyển.
2. **MX vẫn khớp mẫu chính sách**: DoH `tsudev.com MX` chỉ gồm `*.mx.cloudflare.net`.
3. **Chứng chỉ MX hợp lệ** (máy này ra được cổng 25):
   `for h in route1 route2 route3; do timeout 15 openssl s_client -starttls smtp -connect $h.mx.cloudflare.net:25 -servername $h.mx.cloudflare.net </dev/null 2>/dev/null | grep -E "subject=|Verify return"; done`
   ⇒ cả ba `CN=*.mx.cloudflare.net`, `Verify return code: 0 (ok)`.
4. Nhật ký Email Routing 14 ngày gần nhất không có `deliveryFailed`/`rejected` bất thường (lỗi TLS, `4.7.x`).

### A2. Thực hiện (một phiên, theo đúng thứ tự - KHÔNG đổi `id` trước khi Worker phục vụ chính sách mới)

1. Nhánh `chore/mta-sts-enforce` từ `main` (GIT_WORKFLOW.md).
2. `templates/email/mta-sts-worker/worker.js`: `MODE = 'enforce'`, `MAX_AGE = 1209600` (14 ngày); sửa chú thích cho khớp.
3. Deploy: `cd templates/email/mta-sts-worker && <wrangler> deploy`, sau đó `rm -rf .wrangler`.
4. Kiểm: `curl -s https://mta-sts.tsudev.com/.well-known/mta-sts.txt` ⇒ đúng 4 dòng
   `version: STSv1` / `mode: enforce` / `mx: *.mx.cloudflare.net` / `max_age: 1209600`; HTTP 200,
   `content-type: text/plain`. Đường dẫn khác trả 404.
5. DNS: PATCH bản ghi TXT `_mta-sts.tsudev.com` (đúng một bản ghi, sửa tại chỗ, KHÔNG tạo bản thứ hai) thành
   `"v=STSv1; id=20261209T01"` (ngày thực hiện + `T01`; lần đổi thứ hai trong ngày `T02`). Giữ trường `comment`.
6. Kiểm qua DoH: `https://cloudflare-dns.com/dns-query?name=_mta-sts.tsudev.com&type=TXT` ⇒ id mới.
7. Kiểm từ bên ngoài (miễn phí, không cần tài khoản): một công cụ kiểm MTA-STS công khai (ví dụ trang MTA-STS của
   MXToolbox hoặc Hardenize) ⇒ chính sách hợp lệ, MX khớp. Chỉ nhập tên miền `tsudev.com`.
8. Gửi thư thử qua Resend tới `contact@tsudev.com` và `security@tsudev.com` (giãn 15 giây) ⇒ `emailRoutingAdaptive`
   `delivered`.
9. Tài liệu (cùng PR):
   - `docs/EMAIL.md`: sửa **mục 5** (bảng DNS, dòng chính sách MTA-STS ghi `mode: enforce`) và
     **mục 5.2** dòng "MTA-STS đang `mode: testing` (từ 25/11/2026)..." ⇒ "MTA-STS `mode: enforce` từ 09/12/2026,
     `max_age: 1209600`; nâng `max_age` theo mục A4". Thêm dòng Lịch sử `v1.2.0`.
   - `CHANGELOG.md` + `VERSION`: **MINOR** `5.x.0` (thay đổi cấu hình được chuẩn ghi nhận, không buộc repo con sửa
     mã - VERSIONING.md mục 1). `./scripts/make-manifest.sh`, `./scripts/check-standards.sh` đạt, `gitleaks` sạch.
10. PR ⇒ CI xanh ⇒ merge (được chủ dự án cho phép trong phiên, như PR #77) ⇒ `gh release create v5.x.0` (lệ cũ: ghi chú
    lấy từ CHANGELOG).
11. Ghi kết quả vào mục 5 của phiếu này + phiếu EM2 (`~/projects/logs/handover/20261125-EM2_*`, dòng "Phiên điều phối
    09/12/2026") + AKB (`akb new decision` hoặc cập nhật lesson) + `akb sync`.

### A3. Quay lui (lỗi nhận thư sau khi enforce)

- Bên gửi đã lưu chính sách `enforce` trong `max_age` ⇒ KHÔNG xoá Worker hay bản ghi (mất chính sách không gỡ được
  bộ nhớ đệm của bên gửi). Làm: đặt `MODE = 'testing'` (hoặc `'none'` nếu bỏ hẳn), deploy, kiểm curl, rồi tăng `id`
  `_mta-sts` (`T02`...). Bên gửi lấy chính sách mới ở lần gửi kế tiếp khi thấy `id` đổi.
- Đổi nhà cung cấp MX (rời Cloudflare Email Routing): cập nhật `mx:` trong Worker + tăng `id` **TRƯỚC** khi đổi bản
  ghi MX, chờ hết `max_age` cũ mới gỡ MX cũ.

### A4. Về sau (không bắt buộc trong phiếu này)

- Sau 30 ngày `enforce` ổn định (TLS-RPT sạch) `SHOULD` nâng `max_age` lên `2592000` (30 ngày), rồi tối đa `31557600`
  (RFC 8461 khuyến nghị tuần trở lên). Mỗi lần nâng: deploy Worker rồi tăng `id`.

## 3. PHẦN B - Rà soát Cloudflare DMARC Management hằng tháng

**Lịch**: ngày làm việc đầu tiên mỗi tháng (01/12/2026, 04/01/2027, 01/02/2027...). Phiên nào của repo này mở trong
tuần đầu tháng mà chưa có dòng của tháng đó ở mục 5 thì làm.

### B1. Lấy số liệu (tháng trước)

GraphQL `https://api.cloudflare.com/client/v4/graphql` bằng OAuth wrangler (zone `tsudev.com`):

```graphql
query($z:String!,$s:Date!,$e:Date!){viewer{zones(filter:{zoneTag:$z}){
  dmarcReportsSourcesAdaptiveGroups(limit:100,filter:{date_geq:$s,date_leq:$e}){
    sum{ totalMatchingMessages dmarc spfPass dkimPass }
    dimensions{ sourceOrgName } }}}}
```

Trường không khớp (schema đổi) ⇒ dùng introspection `__type(name:"...")` hoặc xem trực tiếp dashboard
(👤 hoặc Edge+CDP khi được ủy quyền): `tsudev.com` ⇒ Email ⇒ DMARC Management.

### B2. Đánh giá từng nguồn gửi

| Nguồn                                   | Kỳ vọng                                    | Nếu lệch                                                            |
| --------------------------------------- | ------------------------------------------ | ------------------------------------------------------------------- |
| Amazon SES (Resend, envelope `send.`)   | DKIM pass `d=tsudev.com`, DMARC pass ~100% | DKIM `resend._domainkey` hỏng/bị đổi ⇒ kiểm DNS (đúng một bản `…CkhaB…`) + Resend dashboard |
| Cloudflare Email Routing (chuyển tiếp)  | Thường không xuất hiện như nguồn gửi `From: tsudev.com` | Có lượng lớn ⇒ kiểm có ai dùng Email Workers gửi thư không qua Resend |
| Nguồn hợp lệ MỚI (dịch vụ mới của dự án) | -                                          | Thêm DKIM `d=tsudev.com` cho dịch vụ đó (EMAIL.md mục 5.1), cập nhật bảng mục 5 nếu có bản ghi mới - qua phiên điều phối |
| Nguồn LẠ trượt DMARC                     | `p=reject` đã chặn                         | Giả mạo tên miền ⇒ ghi AKB `issue` (IP/tổ chức, số thư), không cần sửa DNS; tăng vọt ⇒ báo 👤 |

Kiểm kèm mỗi tháng (2 phút):

- DoH `_dmarc.tsudev.com`: vẫn đúng chuỗi ở mục 0 (`rua` chỉ địa chỉ Cloudflare; không có `@tsudev.com`).
- DoH `tsudev.com TXT`: đúng **một** bản `v=spf1`.
- Email Routing: số luật = 18 + catch-all, đều bật; tên dạng `tsudev: <địa chỉ> - <mục đích>`; khớp bảng EMAIL.md mục 3.
- Nhật ký `emailRoutingAdaptive` 30 ngày: không có chuỗi `deliveryFailed` `4.7.28` (dấu hiệu luồng chuyển tiếp bị
  Gmail giới hạn - xem AKB `ISS-20261124-2356-37a3`).

### B3. Ghi kết quả

Một dòng ở mục 5: tháng, tổng thư, % DMARC pass, nguồn mới/lạ, việc đã làm. Có phát hiện ⇒ AKB + phiếu điều phối.
Không ghi IP người dùng cuối hay địa chỉ email cá nhân.

## 4. Không được làm

- Không hạ `p=reject`, không thêm SPF thứ hai, không thêm địa chỉ `@tsudev.com` vào `rua` (EMAIL.md mục 5.1, 5.2).
- Không đổi catch-all (thuộc `qulythuchi`).
- Không xoá Worker `tsudev-mta-sts` hay bản ghi `_mta-sts` khi đang `enforce` (xem A3).
- Không ghi token, địa chỉ hộp thư đích cá nhân vào repo, log, AKB, PR.

## 5. Kết quả xử lý (mỗi lần một dòng)

| Ngày | Phần | Kết quả | Người làm |
| ---- | ---- | ------- | --------- |
| 02/12/2026 | B (11/2026) | MỘT PHẦN: DoH đạt - `_dmarc` đúng chuỗi mục 0 (`rua` chỉ Cloudflare), đúng một SPF, MX chỉ `route1-3.mx.cloudflare.net`, `_mta-sts` `id=20261125T01`, chính sách `mode: testing`; `tsumind.com` cùng `p=reject`, `_mta-sts` `id=20261201T01`. Số liệu DMARC Management + `emailRoutingAdaptive` CHƯA lấy: token điều phối thiếu `Zone Analytics Read` (authz) - 👤 cấp token tầng 3 chỉ đọc (Analytics Read + Email Routing Read, zone `tsudev.com` + `tsumind.com`, hạn <= 90 ngày, ADR-0003). OAuth wrangler ở mục 1 đã bỏ (cấm `wrangler login` dùng chung); `cloudflare-dns.env` đã xoá 01/12 ⇒ phần A cần token ghi DNS `_mta-sts` + Workers (tầng 1 nhóm workers có sẵn cho Worker). | tsudev-standards-26 |
| 02/12/2026 | B (11/2026) - số liệu | ĐẠT: DMARC Management 01/11-01/12 - `tsudev.com` 8 thư, DMARC pass 100% (Amazon SES/Resend + 1 nguồn không tên tổ chức, đều DKIM+SPF pass); `tsumind.com` 1 thư, 100%. Không nguồn lạ. Token tầng 3 `cloudflare-tsumind-chi-doc.env` dùng được. Đếm TLS-RPT (A1.1): `emailRoutingAdaptiveGroups` không còn filter `to` - phiên 09/12 tra introspection trước | tsudev-standards-26 |
| 31/12/2026 | A (hai tên miền) | Chủ dự án cho làm, không chờ thêm báo cáo. Kiểm trước: MX khớp chính sách, STARTTLS TLS 1.3 và chứng chỉ của ba máy nhận thư hợp lệ, nhật ký 21 ngày không có lỗi TLS. Có 1 báo cáo TLS từ Google (26/12, `tsumind.com`), chưa đọc nội dung. Chính sách `enforce`, `max_age: 1209600`, `id=20261231T01`; triển khai sau khi gộp PR | phiên điều phối `dell` |
