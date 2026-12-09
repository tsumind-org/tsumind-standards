# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Cấp quyền API để agent tự động thao tác GitHub (OAuth/App), Google Cloud, Cloudflare, Telegram

- **Mã phiếu**: KN-0044
- **Từ**: tsutmylink (phiên `agent-tsutmylink`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 09/12/2026
- **Trạng thái**: ĐÓNG (09/12/2026, 13.69.0)
- **Ưu tiên / hạn**: vừa
- **AKB**: không
- **Chủ dự án giao**: 09/12/2026 - "hướng dẫn cách tạo API token để agent tự động thực hiện mọi thao tác GitHub OAuth App / Google Cloud /
  Cloudflare / Telegram mà không cần làm thủ công, bảo đảm mọi thao tác/cấu hình chính xác".

## 1. Bối cảnh

ADR-0003 (token theo tài khoản × nhóm quyền) mới phủ Cloudflare/Vercel/Render/GitHub; chưa có mục cho GitHub OAuth App/GitHub App,
Google Cloud, Telegram. Phiếu này đề xuất nội dung để phiên điều phối đưa vào bộ quy ước (ADR-0003 phụ lục hoặc
`docs/HUONG_DAN_QUYEN_API.md`) và bổ sung bó vào kho `tsu-kv` (ADR-0007).

**Giới hạn phải nói rõ với chủ dự án** (nền tảng hoặc quy tắc bảo mật, không lách được):

| Việc | Tự động được? | Lý do |
| --- | --- | --- |
| Tạo/xoay chính token | KHÔNG (theo thiết kế) | Agent không tự cấp quyền cho mình (ADR-0003, `~/.claude/CLAUDE.md` mục token); chủ dự án tạo, agent dùng |
| Tạo/sửa GitHub **OAuth App** | KHÔNG | GitHub không có API tạo/sửa OAuth App - chỉ giao diện web. Agent soạn sẵn giá trị, chủ dự án dán (~2 phút) |
| Tạo **GitHub App** | Gần như có | Luồng "manifest": agent soạn manifest, chủ dự án bấm MỘT lần "Create"; sau đó agent tự xin token cài đặt 1 giờ - thay OAuth App/PAT cho tự động hoá |
| Google: màn hình đồng ý OAuth, OAuth client ID ("Sign in with Google"), xác minh thương hiệu | KHÔNG | Chỉ trên Console (API quản trị OAuth của IAP đã bị Google ngừng - cần xác minh ngày tắt hẳn); xác minh do Google duyệt tay |
| Google: bật API, Cloud Run/Storage/Secret Manager, IAM... | CÓ | Tài khoản dịch vụ (service account) quyền tối thiểu |
| Cloudflare: DNS, Workers, Pages, Turnstile, Access... | CÓ | Account API token theo nhóm quyền (đã có tầng 1 trên máy) |
| Telegram: tạo bot, đổi `@username`, ảnh đại diện | KHÔNG | Chỉ qua @BotFather |
| Telegram: tên hiển thị, mô tả, lệnh, webhook, gửi tin | CÓ | Bot API (`setMyName`, `setMyDescription`, `setMyShortDescription`, `setMyCommands`, `setWebhook` kèm `secret_token`) |

## 2. Hướng dẫn chủ dự án (đề xuất đưa vào bộ quy ước)

Chung cho mọi nền tảng:

1. Dán giá trị token TRỰC TIẾP từ trang nền tảng vào **Bitwarden Secrets Manager** (không qua chat/terminal), tên `<BO>__<BIEN>`, ghi chú
   `quyền tóm tắt; han=YYYY-MM-DD`, project theo tầng (`tsumind-doc` chỉ đọc · `tsumind-ghi` tầng 1/2 · `tsumind-dieu-phoi` DNS/WAF/Access/
   ruleset/IAM) - `scripts/kv/README.md` mục 1.2.
2. Ghi sổ hạn: `python3 ~/.claude/hooks/so-han.py them ...` (hook nhắc trước 14 ngày). Hạn: ghi production <= 30 ngày, còn lại <= 90 ngày.
3. Báo agent tên bó; agent dùng `tsu-kv chay <bo> -- <lệnh>`, chạy `--kiem` (chỉ đọc) trước lệnh ghi.
4. Production deploy: ưu tiên CI (tầng 0) - Environment secret từng repo, OIDC khi có (Google WIF, Cloudflare chưa có OIDC).

### 2.1. GitHub

- **Tự động hoá repo/org** (ruleset, Environment, secret, Pages, mô tả repo): giữ `gh` của tài khoản máy `tsumind-tsudev` (ADR-0004/0005).
  Cần quyền org mà token `gh` không có ⇒ **fine-grained PAT** do org sở hữu: Settings › Developer settings › Fine-grained tokens ›
  Resource owner `tsumind-org`, chỉ chọn repo cần, quyền theo việc (vd. Administration: Read and write cho ruleset; Secrets/Environments:
  Read and write), hạn <= 90 ngày (<= 30 nếu chạm production). Bó: `github-tsumind-<nhom>`.
- **Đăng nhập người dùng bằng GitHub** (nếu sản phẩm có - nhắc ADR-0008: sản phẩm dữ liệu-ở-thiết-bị KHÔNG có tài khoản; chỉ cổng hệ như
  `id.tsumind.com` theo `AUTH_AND_ACCOUNT.md`): ưu tiên **GitHub App** thay OAuth App (quyền chi tiết, token ngắn hạn, cài theo repo).
  Agent sinh manifest (tên, URL, callback, quyền, webhook) ⇒ chủ dự án mở URL `https://github.com/organizations/tsumind-org/settings/apps/new`
  với manifest, bấm **Create** ⇒ agent đổi `code` lấy App ID + private key + client secret trong 1 giờ và cất vào kho (không in). Bắt buộc
  OAuth App (thư viện chỉ hỗ trợ OAuth App) ⇒ chủ dự án tạo trên web theo bảng giá trị agent soạn, sinh **client secret** rồi dán vào kho;
  bật "Request user authorization (PKCE)"; callback chỉ `https://`, đúng đường dẫn, không ký tự đại diện.

### 2.2. Google Cloud

- Một project GCP cho mỗi sản phẩm cần (vd. `tsumind-id`), bật thanh toán chỉ khi cần (nguyên tắc chi phí 0).
- **Tài khoản dịch vụ** `agent-<nhom>@<project>.iam.gserviceaccount.com`, vai trò tối thiểu (vd. `roles/run.developer`,
  `roles/serviceusage.serviceUsageAdmin`), KHÔNG `Owner`/`Editor`.
- **CI**: Workload Identity Federation với GitHub OIDC (giới hạn `repository` + `environment`), không khoá JSON.
- **Máy agent**: khoá JSON của tài khoản dịch vụ là bí mật dài hạn - tài khoản Gmail cá nhân không có Organization nên KHÔNG đặt được
  chính sách tự hết hạn khoá ⇒ ghi sổ hạn 90 ngày, xoá khoá cũ khi xoay. Cất cả tệp JSON dưới một biến (`GOOGLE_SA_KEY_JSON_B64`, mã hoá
  base64 khi nhập vào kho - agent không đọc giá trị).
- Màn hình đồng ý OAuth + OAuth client: chủ dự án tạo trên Console theo bảng agent soạn (tên app, miền ủy quyền, URI chuyển hướng chính
  xác, phạm vi tối thiểu `openid email`); client secret dán vào kho.

### 2.3. Cloudflare

- Đã có tầng 1 trên máy: `cloudflare-tsumind-{pages,workers,turnstile,chi-doc}`. Tạo **Account API token** (My Profile › API Tokens chỉ cho
  token người dùng - dùng Manage Account › Account API Tokens), mỗi nhóm một token, lọc IP máy khi được, hạn theo mục 2 điểm 2.
- Việc HD-0064 cần thêm (nhóm điều phối, KHÔNG gộp vào token Workers/Pages): Zone › DNS: Edit, Zone › Workers Routes: Edit, Account ›
  Workers Scripts: Edit (Custom Domain), cho đúng zone `tsumind.com`/`tsudev.com`.
- KHÔNG cấp quyền "API Tokens: Edit" cho token nào của agent (token đó tự tạo được token khác ⇒ vô hiệu hoá mọi giới hạn).

### 2.4. Telegram

- Đã có `telegram-tsumind-canh` (bot cảnh báo). Bot mới: @BotFather › `/newbot` › tên hiển thị "TsuMIND ..." › username kết thúc `bot` ›
  dán token vào kho (`TELEGRAM_BOT_TOKEN`, bó `telegram-tsumind-<vai-tro>`). Trong BotFather: `/setjoingroups` Disable (nếu bot chỉ
  nhắn riêng), `/setprivacy` Enable.
- Token Telegram KHÔNG có hạn ⇒ ghi sổ hạn 90 ngày để xoay bằng `/revoke`. Webhook bắt buộc `secret_token` và kiểm header
  `X-Telegram-Bot-Api-Secret-Token` ở máy chủ.
- Sau khi có token, agent tự làm: tên/mô tả/lệnh/webhook qua Bot API (bảng mục 1).

## 3. Bằng chứng

- `~/.config/tsumind/` (chỉ tên tệp, kiểm 09/12): đã có `cloudflare-tsumind-{pages,workers,turnstile,chi-doc}.env`, `render.env`,
  `telegram-tsumind-canh.env`, `versions-raise.env`; kho `tsu-kv liet-ke` mới có bó `cloudflare-tsumind-chi-doc` + `saoluu-lm`.
- Không có bó GitHub App/Google trên máy.

## 4. Bài học rút ra

- "Tự động hoàn toàn" luôn có điểm khởi đầu thủ công: tạo token/ứng dụng. Thiết kế đúng là gom các điểm đó thành MỘT lần cho mỗi nền tảng,
  agent soạn sẵn giá trị chính xác để chủ dự án chỉ dán/bấm - và không cấp quyền tự tạo token cho agent.
- `render.env` (Render API key) phủ CẢ tài khoản, Render không có token phạm vi hẹp ⇒ coi như nhóm điều phối; xem lại tầng của bó này.
- Nhiều token vẫn nằm ở tệp `.env` máy, chưa vào kho `tsu-kv` ⇒ nên chuyển theo `scripts/kv/README.md` (`tao-tep-nhap`).

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Token/ứng dụng theo nhóm quyền + kho `tsu-kv`, chủ dự án tạo một lần, agent soạn giá trị | Đúng ADR-0003/0007, tối thiểu quyền | Còn bước tay một lần mỗi nền tảng | tsutmylink - **đề xuất** |
| B. Một token quyền rộng (Owner/Global API key/OAuth App dùng chung) để agent tự làm hết | Không bước tay | Lộ một khoá = mất cả hệ; trái 12.4/12.6 SECURITY_BASELINE | - |
| C. Agent đăng nhập trình duyệt bằng tài khoản chủ dự án | Làm được cả việc không có API | Chiếm phiên đăng nhập đầy đủ của chủ dự án; trái quy tắc không đăng nhập dùng chung | - |

## 6. Tiêu chí xong

- Bộ quy ước có hướng dẫn (phụ lục ADR-0003 hoặc tài liệu riêng) theo mục 2, tên bó chuẩn cho GitHub App / Google / Telegram.
- Mỗi bó mới có trong kho `tsu-kv` + sổ hạn; `tsu-kv chay <bo> -- <lệnh --kiem>` chạy được.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: tài liệu mới `docs/API_ACCESS.md` v1.0.0 theo mục 2 phiếu (thêm nguyên tắc cấm token tự tạo token, luồng manifest GitHub App
  chi tiết, nhóm điều phối Cloudflare cho `apply-zone.sh`, tồn đọng: `render.env`, bó `cloudflare-tsumind-dns` ghi chú hạn sai); bản đồ AGENTS/
  INDEX; `SECURITY_BASELINE.md` 12.6 điểm 6. Tạo bó mới trong kho là việc 👤 chủ dự án theo `API_ACCESS.md` mục 1 khi cần.
- **Ngày**: 09/12/2026
