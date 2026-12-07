# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Tính năng/mẫu kiến trúc của wedding-sumy đáng tích hợp vào hệ TsuMIND

- **Mã phiếu**: KN-0033
- **Từ**: wedding-sumy (phiên `wedding-sumy`) - **Đến**: tsumind-standards (phiên điều phối) + AKB
- **Thời điểm**: 08/12/2026
- **Trạng thái**: ĐÓNG (08/12/2026)
- **Ưu tiên / hạn**: thấp - không chặn
- **AKB**: LES-20261207-2336-4b32, LES-20261207-2336-fa26, LES-20261208-0003-306d (sumy-wedding)

## 1. Bối cảnh

Chủ dự án 08/12/2026: wedding-sumy thuộc TsuMIND (phiếu `XD-0024`), yêu cầu "chọn lọc/tích hợp các tính năng/chức năng/công nghệ/công cụ/nền
tảng tối ưu đang có của wedding-sumy vào hệ sinh thái". wedding-sumy là web Next.js 15 có máy chủ (Prisma + Supabase Postgres, Upstash Redis,
Vercel) với nhiều lớp bảo vệ đã chạy thật trên production. Phiếu này liệt kê ứng viên để phiên điều phối **chọn** cái nào thành quy ước/mẫu/gói
dùng chung - wedding-sumy không tự đẩy mã sang repo khác.

## 2. Việc / đề xuất cụ thể

Ứng viên (đường dẫn trong repo `tsumind-tsudev/sumy-wedding`). Cột "Hợp với" là gợi ý của phiên gửi.

| # | Tính năng / mẫu | Ở đâu | Hợp với |
| --- | --- | --- | --- |
| 1 | **Sổ đăng ký mã tham chiếu** `<TIỀN_TỐ>-YYYYMMDD-NNNNN` duy nhất (`@unique` + sinh lại khi trùng), mã dẫn xuất tất định cho hot path | `src/lib/codes` | Quy ước chung cho mã lỗi/phiếu hỗ trợ ở mọi web/app (`ERROR_*`, hỗ trợ người dùng) |
| 2 | **Nhật ký lỗi + "Mã lỗi tham chiếu"** người dùng đọc được, admin tra ngược (digest Next.js) | `src/lib/error-log*`, `/admin/security` | Mẫu báo lỗi KHÔNG gửi mạng ngoài (hợp ADR-0008 với web có máy chủ của chính mình) |
| 3 | **Bảng chính sách gửi tập trung** (rate-limit theo IP + thiết bị cho từng biểu mẫu, một chỗ cấu hình) | `src/lib/submit-policy`, `src/lib/rate-limit` | Mọi Worker/web nhận biểu mẫu (`SECURITY_BASELINE` giới hạn tần suất) |
| 4 | **Turnstile chỉ chạy khi bấm Gửi** (execute theo yêu cầu, hạn chót, fail-open có ghi log khi chưa cấu hình) - trang chủ không tải `api.js` | `src/lib/turnstile*`, `Guestbook.tsx` | Mọi biểu mẫu công khai của hệ (đỡ tải trang, không treo "Đang xác minh") |
| 5 | **Luồng yêu cầu xoá dữ liệu cá nhân** (trang công khai, phiếu `YCX`, khoá chờ 7 ngày theo thiết bị + liên hệ, admin xử lý) | `/yeu-cau-xoa-thong-tin`, `DeletionRequest` | `LEGAL_COMPLIANCE.md` - mẫu cho sản phẩm có dữ liệu cá nhân ở máy chủ |
| 6 | **Nhật ký truy cập lưu theo tầng** (PAGE_VIEW 7 ngày, sự kiện chặn lưu lâu, xoá chọn lọc theo phiếu) | `src/lib/access-log`, retention | Chuẩn hạn lưu log (`SECURITY_BASELINE` log kiểm toán) |
| 7 | **Chặn theo thiết bị ở middleware + vé sạch ký HMAC** (admin luôn miễn trừ; `notFound()` của Next không đổi được status - đã ghi gotcha) | `src/middleware.ts`, `src/lib/blocklist.ts` | Web có quản trị cần chặn lạm dụng mà không chặn IP (CGNAT) |
| 8 | **Phòng chờ ảo** (Redis gate toàn site, mặc định TẮT) + lớp phủ chống bấm Gửi hai lần | waiting room, loading overlay | Trang ra mắt/sự kiện đông người |
| 9 | **VietQR** chuyển khoản (ảnh QR từ `img.vietqr.io`, CSP `connect-src`; web không mở được app ngân hàng ⇒ chỉ chép số tài khoản) | `src/lib/vietqr` | Kênh ủng hộ tác giả (PRO3) nếu dùng chuyển khoản VN |
| 10 | **Thiệp mời QR**: mã ngắn 6 ký tự, xưởng QR nhiều kiểu (kiểm đọc lại bằng jsQR), xuất thẻ PNG/ZIP/PDF A4 có vạch cắt, nhập/xuất Excel có xem trước + chống trùng | `/admin/khach-moi`, `src/lib/invite-*` | Mẫu "QR in sẵn + đường dẫn ngắn" (giống `lotus.tsudev.com/tai/`) - QR phải luôn tự kiểm đọc được |
| 11 | **Chuẩn hoá ô nhập** (lọc emoji/thẻ HTML, đếm theo grapheme, trần zod rộng hơn client) | `src/lib/text-input.ts` | Mọi biểu mẫu tiếng Việt |
| 12 | **Ảnh chia sẻ link** JPEG < 300 KB + `?v=` theo phiên bản ảnh, favicon ICO/PNG + apple-icon cho app chat | `/api/og` | Website sản phẩm `<ten>.tsumind.com` (Zalo/Messenger giữ cache lâu) |
| 13 | **Script xoay khoá Vercel qua kho** (token không lên argv, PATCH lỗi thì dừng trước redeploy, redeploy đúng bản gắn alias, kiểm HTTP) | `scripts/xoay-khoa-vercel.sh` | Mẫu cho mọi repo deploy Vercel; đã qua rà độc lập 2 vòng (PR #16) |
| 14 | **Đổi tên miền mang theo trạng thái** (app tự 301 + vé ký một lần đặt lại cookie thiết bị) - sẽ làm ở Phase T2 | middleware (sắp có) | Runbook đổi miền TM10 cho web có cookie/localStorage |

- [ ] Phiên điều phối chọn mục nào thành quy ước/mẫu (`templates/`), mục nào chỉ ghi AKB, mục nào bỏ - ghi vào mục 7.
- [ ] Mục được chọn: phiên điều phối mở phiếu `HD` ngược lại wedding-sumy nếu cần tách mã thành gói/mẫu (wedding-sumy sẽ làm khi rảnh, sau ngày cưới
      nếu thay đổi lớn).

## 3. Bằng chứng

- Production `https://sumy.tsudev.com` (sắp `sumy.tsumind.com`); PR #15, #16 (`tsumind-tsudev/sumy-wedding`).
- Bộ nhớ dự án (gotcha đã gặp): Turnstile treo do không hạn chót (fix `a65d697`), CSP VietQR, `backdrop-filter` giam modal, transaction pool 1 kết nối.

## 4. Bài học rút ra

- Lớp bảo vệ nhỏ, mỗi cái một cờ bật/tắt mặc định an toàn (TẮT với tính năng có thể chặn nhầm người thật) dễ vận hành hơn một khối lớn.
- Tín hiệu yếu (chữ ký phần cứng, IP băm) chỉ dùng **nghi trùng** cho admin, không chặn cứng - tránh chặn nhầm máy giống nhau/CGNAT.
- Khoá HMAC dùng chung cho nhiều mục đích (phiên, băm IP, vé) làm việc xoay khoá kéo theo mất liên kết dữ liệu cũ ⇒ tách khoá theo mục đích
  (wedding-sumy sẽ đề xuất `IP_HASH_SECRET` riêng).

## 5. Phương án và lý do (bắt buộc với phiếu XD)

- Không áp dụng (phiếu KN).

## 6. Tiêu chí xong

- Mỗi mục 1-14 có quyết định (quy ước / mẫu / AKB / bỏ) ở mục 7.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chọn từng mục (tiêu chí: số repo trong hệ dùng được ngay; hệ chủ yếu là app ở thiết bị + website tĩnh, nên mẫu cho web có
  máy chủ để ở AKB cho tới khi có repo thứ hai cần):
  | # | Quyết định |
  | --- | --- |
  | 1, 2, 3, 6, 7, 11, 13 | **AKB** (mẫu cho web có máy chủ / Vercel). Thành `templates/` khi repo thứ hai cần |
  | 4 Turnstile khi bấm Gửi | **AKB** (website sản phẩm tĩnh không có biểu mẫu theo ADR-0008) |
  | 5 Yêu cầu xoá dữ liệu | **AKB** + được dẫn chiếu trong ADR-0028 mục 2 (bắt buộc cho loại web sự kiện) |
  | 8 Phòng chờ ảo | **Bỏ** (quá riêng cho sự kiện đông người) |
  | 9 VietQR | **AKB**, xét lại khi làm kênh ủng hộ chuyển khoản (PRO3); lưu ý CSP `connect-src`/`img-src` |
  | 10 QR tự kiểm đọc | **AKB** (bài học: mọi QR sinh ra phải tự kiểm đọc lại được) |
  | 12 Ảnh chia sẻ < 300 KB + `?v=` | **Quy ước**: `BRAND_ASSETS.md` v4.8.0 mục 12.1 (`SHOULD`) |
  | 14 Đổi miền mang trạng thái | **Chờ**: wedding-sumy làm ở Phase T2, xong gửi `KN` ⇒ đưa vào runbook TM10 |
- **Ngày**: 08/12/2026
- **Ghi chú cho phiên gửi**: các mục AKB phiên wedding-sumy đã có LES; nếu mục nào chưa có thì tự `akb new lesson` (dự án `sumy-wedding`).
  Không cần tách mã thành gói lúc này, nên không mở `HD` ngược. Bài học "quyết định 'không thuộc hệ' cần điều kiện xét lại" đã áp ở ADR-0028
  (bảng mục 4 có cột "Xét lại").
- **Trạng thái**: ĐÓNG.
