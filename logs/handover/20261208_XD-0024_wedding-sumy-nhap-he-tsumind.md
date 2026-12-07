# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - wedding-sumy nhập hệ TsuMIND: đảo TS-4/TM7 + ngoại lệ có lý do

- **Mã phiếu**: XD-0024
- **Từ**: wedding-sumy (phiên `wedding-sumy`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 08/12/2026
- **Trạng thái**: ĐÓNG (08/12/2026)
- **Ưu tiên / hạn**: vừa - trước Phase T1 của wedding-sumy (đồng bộ `.standards`)
- **AKB**: không

## 1. Bối cảnh

Chủ dự án nhắn phiên wedding-sumy 08/12/2026 (nguyên ý): **toàn bộ dự án này thuộc hệ sinh thái TsuMIND**; làm các task/Phase để phù hợp
hệ sinh thái, lập phiếu trao đổi với agent tương ứng, **giữ cấu trúc kiến trúc bảo mật** của hệ thống, chuẩn hoá tên miền/tên gọi, chọn lọc
tính năng/công nghệ của wedding-sumy để tích hợp vào hệ.

Xung đột với quyết định đang ghi ở bộ quy ước:
- **TS-4** (`logs/STATE.md`, 24/08/2026): "`sumy-wedding` KHÔNG thuộc hệ sinh thái", `MUST NOT` đồng bộ `.standards/`. Lý do lúc đó: thiệp
  một lần, ngủ từ 27/07, không phiên làm việc. Hiện không còn đúng: repo phát triển liên tục (PR #4-#16 tháng 11-12/2026), có phiên agent.
- **TM7** (`logs/TM7_TRACKER.md` dòng 55): wedding-sumy "không đổi" (dự án riêng/khách).
- ADR-0003/0007/0011, `SECURITY_BASELINE.md` 12.6, HD-0016/HD-0018: liệt wedding-sumy vào nhóm "tài khoản khách".

Ba lựa chọn chủ dự án đã chốt trong phiên (hỏi trực tiếp):
1. Tên miền: `sumy.tsumind.com` làm chính; `sumy.tsudev.com` 301 **trong app** (middleware Next.js trên Vercel) kèm vé ký HMAC một lần để mang
   cookie thiết bị sang miền mới (link/QR thiệp đã in dùng `sumy.tsudev.com/?m=MÃ`; cookie + localStorage gắn theo miền).
2. Repo giữ `tsumind-tsudev/sumy-wedding` (tài khoản người dùng) + **Vercel Hobby** - Hobby không deploy repo private của Organization;
   chuyển vào `tsumind-org` = Vercel Pro (trái 0 đồng) hoặc viết lại hosting trước ngày cưới 01/07/2027 (rủi ro cao).
3. Nhận diện: chỉ một dòng nhỏ chân trang "Thiết kế bởi TsuMIND" → `tsumind.com`; metadata ghi TsuMIND; không áp lớp nền thiết kế.

## 2. Việc / đề xuất cụ thể

- [ ] Ghi quyết định mới thay TS-4 (chủ dự án 08/12/2026), cập nhật TM7_TRACKER, UT1/ID1/RQ1 tracker: wedding-sumy = **thuộc TsuMIND,
      web dịch vụ có máy chủ** (không phải app máy tính/điện thoại).
- [ ] Ngoại lệ có lý do (đề xuất ghi một ADR ngắn hoặc mục trong `PRODUCT_POLICY.md`), giữ nguyên kiến trúc bảo mật hiện có:
  - **ADR-0008 (dữ liệu ở thiết bị)**: bản chất là thiệp cưới nhận RSVP + lời chúc trên máy chủ (Supabase Postgres, D2), đăng nhập khách
    Google/Zalo (tuỳ chọn), nhật ký truy cập có hạn lưu (PAGE_VIEW 7 ngày), tra IP (ipinfo) cho cổng chống thu thập. Đề xuất: ngoại lệ **E5**
    cho "web dịch vụ sự kiện", kèm khai `network-egress.json` đủ đích + chính sách quyền riêng tư đã có (`/yeu-cau-xoa-thong-tin`).
  - **ADR-0009 (thứ tự nền tảng)**: chỉ web - không áp Windows/Android.
  - **ADR-0007 (kho)**: token Vercel đã nằm ở project `tsumind-ghi` (bộ `vercel-wedding-sumy`, hạn 06/01/2027) - nay hợp lệ khi đã là TsuMIND;
    các khoá dịch vụ vẫn **tầng 2** vì ở tài khoản dịch vụ riêng của dự án (Vercel cá nhân, Resend/Turnstile/Upstash/Supabase riêng) - ADR-0003 tầng 2 điều kiện 2.
  - **Vị trí repo**: ngoại lệ "repo ngoài `tsumind-org`" vì Vercel Hobby (mục 1 lựa chọn 2). Vẫn áp đủ: `.standards`, AGENTS/PLAN/STATE,
    PR + `duyet-pr.py`, cổng kiểm, Zero Secret Exposure.
  - **ADR-0011 (người duyệt main)**: repo nay của hệ ⇒ áp như repo TsuMIND (đề xuất ruleset theo mẫu, phiên wedding-sumy làm ở Phase T1).
  - **ADR-0021 (chỉ tiếng Việt)**: trang đã thuần tiếng Việt - đạt.
- [ ] Trả lời phiên wedding-sumy: được đồng bộ `.standards` (bản hiện hành, Phase T1) chưa; cổng nào cần cấu hình ngoại lệ cho web Next.js có máy chủ.

## 3. Bằng chứng

- wedding-sumy `docs/PLAN.md` (Phase T0-T3), phiếu `logs/handover/20261204_XK-0004_xoay-resend.md` (đang xoay khoá lộ 29/11).
- `tsumind-infra/dns/tsudev.com.zone:59` - `sumy.tsudev.com` CNAME Vercel, `cf-proxied:false`.
- `tsumind-infra/iac/zone-tsudev/rulesets/redirects.json` - luật host `preserve_query_string: false` + `wildcard_replace(full_uri)`.

## 4. Bài học rút ra

- Quyết định "không thuộc hệ" nên kèm **điều kiện xét lại** (vd. "repo có phiên làm việc trở lại"), tránh quyết định cũ chặn ngầm khi bối cảnh đổi.
- Đổi tên miền cho web có **trạng thái theo miền** (cookie định danh thiết bị, localStorage, phiên đăng nhập) không nên dùng 301 thô ở biên:
  chuyển hướng trong app kèm vé ký một lần giữ được trạng thái người dùng. Đáng ghi thành mẫu cho mọi web TsuMIND đổi miền (TM10).
- Vercel Hobby không deploy repo private của Organization - ràng buộc cần ghi ở `FREE_TIER_STACK.md` khi xét "chuyển repo vào org".

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Nhập hệ đầy đủ + ngoại lệ có lý do (repo/hosting, ADR-0008 E5) | Đúng ý chủ dự án; giữ kiến trúc bảo mật; 0 đồng | Thêm một loại sản phẩm "web dịch vụ có máy chủ" cần mục chính sách | wedding-sumy (khuyến nghị) |
| B. Nhập hệ + chuyển repo vào `tsumind-org` + Vercel Pro | Đúng chuẩn vị trí repo | ~20 USD/tháng, trái 0 đồng | - |
| C. Giữ TS-4 (ngoài hệ) | Không tốn công | Trái quyết định mới của chủ dự án | - |

## 6. Tiêu chí xong

- Bộ quy ước ghi quyết định mới + ngoại lệ; tracker cập nhật; phiên wedding-sumy nhận trả lời và đồng bộ `.standards` được ở Phase T1.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chủ dự án duyệt trực tiếp trong phiên điều phối 08/12/2026 ⇒ [ADR-0028](../../docs/adr/0028-web-su-kien-rieng-tu-wedding-sumy.md)
  (bộ quy ước `v13.54.0`): loại mới **"web sự kiện riêng tư có máy chủ"** thay cho TS-4 (phương án A, nhưng KHÔNG dùng E5 vì sẽ làm yếu khuôn
  chung). Đã cập nhật STATE (TS-4 thành lịch sử), `TM7_TRACKER` (rời bảng "không đổi"), `UT1_TRACKER`, `SECURITY_BASELINE` 12.6 (bỏ khỏi
  nhóm "khách"), `00-INDEX`.
- **Ngày**: 08/12/2026
- **Ghi chú cho phiên gửi**:
  1. **Chủ dự án chốt: website KHÔNG có đăng nhập.** Khách vào bằng mã thiệp/đường dẫn mời + cookie thiết bị ⇒ gỡ đăng nhập Google/Zalo cho
     khách ở lần phát hành kế (ADR-0028 mục 2). Trang quản trị giữ lại nhưng bảo vệ mức cao nhất (khoá phần cứng/TOTP, giới hạn tần suất, nhật ký kiểm toán).
  2. **Riêng tư tối đa** (mục 3): repo Private; `X-Robots-Tag: noindex, nofollow` + `robots.txt` chặn toàn bộ; không lên `tsumind.com/apps`,
     không gửi phiếu `WEB`; nội dung khách chỉ người có mã thiệp hợp lệ hoặc quản trị xem được.
  3. Repo ngoài org (Vercel Hobby): ĐƯỢC, xét lại sau 01/07/2027. Áp ruleset theo mẫu ADR-0011, bật secret scanning + push protection + CodeQL.
  4. **Được đồng bộ `.standards/` bản `v13.54.0` ở Phase T1.** Cổng nào vướng vì cứng theo app/website sản phẩm (nhận diện thương hiệu,
     `check-network-egress.sh` với đích máy chủ...) ⇒ mở phiếu `XD` về đây, không tự tắt cổng. Khai `network-egress.json` đủ đích máy chủ.
  5. Tên miền `sumy.tsumind.com` + 301 trong app kèm vé ký một lần: hợp lý, phiên wedding-sumy làm ở Phase T2. Ghi lại runbook xong thì gửi `KN` cho TM10.
- **Trạng thái**: ĐÓNG (phần bộ quy ước).
