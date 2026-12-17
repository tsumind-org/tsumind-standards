# PHIẾU - XK3: giai đoạn B (xoay bí mật) CHƯA làm - bí mật có từ thời máy nhiễm vẫn còn nguyên trên WSL

- **Mã phiếu**: 20261202-XK3 - **Từ/Đến**: phiên điều phối → chủ dự án + phiên repo sở hữu - **Trạng thái**: ĐÓNG (17/12/2026) - **Mức**: CAO
- **Căn cứ**: `SECURITY_BASELINE.md` 12.3, runbook sự cố tsuguard (`docs/INCIDENT-RUNBOOK.md` giai đoạn B), phiếu tsuguard `TG1`

## 1. Hiện trạng (đo 02/12/2026, CHỈ ngày sửa tệp + sổ hạn - không xem giá trị)

Windows cài lại 29/11, nhưng **ổ WSL giữ nguyên** ⇒ mọi tệp bí mật tạo trước 29/11 (thời `infatica_agent.exe` chạy trên Windows,
đọc được `\\wsl$`) vẫn đang dùng, chưa xoay:

| Nhóm | Tệp (`~/.config/tsudev/...` trừ khi ghi khác) | Ngày | Ai xoay |
| --- | --- | --- | --- |
| **Khoá ký phát hành** | `android/upload.jks` (upload Play), `keys/versions-signing-2026.env`, `keys/tsu-versions-2026.env`, `keys/id.env`, `doc-cccd.jks`, `signpath-applicant.json` | 17-27/11 | 👤 CHỈ chủ dự án (agent cấm xoay khoá ký) - từ thiết bị sạch, kèm phát hành chuyển khoá theo ADR của repo |
| Khoá RP/JWK | `sounddb/rp-private.jwk`, `~/.config/tsumind/qulythuchi-rp.jwk` | 20/11 | 👤 + phiên repo (sound-db, qulythuchi) theo quy trình xoay khoá có kid mới |
| Token nền tảng | `winget.env` (GitHub PAT), `virustotal.env`, `neon.env`, `resend.env`, `resend-wedding.env`, `keys/console*.env`, `keys/edge.env` | 23-26/11 | 👤 tạo mới trên dashboard → ghi đè tệp; thu hồi cũ SAU khi kiểm chứng |
| Tài khoản `gh` | OAuth "GitHub CLI" của 3 tài khoản còn trên máy (cấu hình từ 10/07) | trước 29/11 | 👤 `gh auth refresh` hoặc đăng nhập lại để cấp token mới, thu hồi grant cũ ở Settings → Applications |

Token tạo SAU 29/11 (`~/.config/tsumind/*` ngày 30/11-02/12, `lotus-share-ci`, `tsumind-workers-deploy`) không thuộc diện này.

## 2. Hệ quả

- tsuguard (phiếu TG1): phần cấm còn lại (khoá ký, build phát hành trên máy, repo Public) **GIỮ** tới khi phiếu này đóng.
- Thứ tự đề xuất: khoá ký Android + updater/versions (rủi ro chuỗi cung ứng cao nhất) → PAT winget + OAuth gh → JWK RP → token còn lại.
- Mỗi mục xoay xong: cập nhật sổ hạn (`so-han.py`), ghi ngày vào bảng này; phiên repo tạo phiếu `XK<n>` riêng nếu cần đổi mã.

## 3. Kết quả

### 3.1. Phân nhóm theo ADR-0019 (phiên bộ quy ước, 04/12/2026, chủ dự án ủy quyền xoay XK3)

Kiểm kê lại 04/12 (chỉ ngày tệp + tên khoá qua `noleak-inspect.py`, không xem giá trị):

| Bí mật | Nhóm | Hiện trạng / việc | Ai |
| --- | --- | --- | --- |
| `neon.env`, `resend.env` (`~/.config/tsudev`) | B/C | Tệp cũ đã mất, thay bằng `~/.config/tsumind/neon-tsumind.env` (03/12), `resend.env` (01/12, khoá chỉ gửi thư - đúng tối thiểu quyền, nên không liệt kê/thu hồi được khoá khác qua API) | 👤 xác nhận trên dashboard: Resend đã xoá khoá tạo trước 29/11; Neon đã đặt lại mật khẩu role sau 29/11 |
| `keys/edge.env`, `keys/console.env` | A | ✅ `XK-0001` ĐÓNG 08/12/2026 (tsumind PR #538): nhóm A (05/12), B (`NEON_API_KEY`, nay ở org Neon TsuMIND), C (`GITHUB/GOOGLE_CLIENT_SECRET`) đã xoay + kiểm + xoá bản cũ, `VERSIONS_RAISE_TOKEN` xong; khoá KÝ theo dõi ở PLAN Phase XK1 của tsumind + HD-0029 (nhóm D). `XD-0007` ĐÓNG phía bộ quy ước. Phiếu con `XK-0001` ở `tsudev/logs/handover/` (mã đã hỗ trợ `EDGE_SIGNING_KEY_PREV`); `console-access.env` chỉ là định danh Access, không cần xoay | Phiên `tsudev` |
| `qulythuchi-rp.jwk` | A | ✅ `XK-0002` ĐÓNG 04/12/2026 (qulythuchi PR #117): khoá RP đã GỠ - bỏ máy chủ hoàn toàn theo ADR-0008 (ADR-0025 repo); ĐÓNG hẳn 07/12/2026: `XD-0004` ở `tsudev` ĐÓNG 05/12 (`rpPublicJwk` ở Neon = NULL), tệp khoá đã `shred`, CI không dùng | Phiên `qulythuchi` |
| `sounddb/rp-private.jwk` | A | ✅ `XK-0003` ĐÓNG 04/12/2026 (sound-db PR #89): khoá RP đã GỠ - mã kênh RP gỡ, secret Worker `RP_PRIVATE_JWK` đã xoá, tệp khoá huỷ bằng `shred`; ĐÓNG hẳn 07/12/2026: `XD-0005` ở `tsudev` ĐÓNG 05/12 (`rpPublicJwk` của client `sounddb` ở Neon = NULL) | Phiên `sound-db` |
| `resend-wedding.env` | C | Phiếu con `XK-0004` ở `wedding-sumy` (tài khoản khách) | 👤 tạo khoá + phiên `wedding-sumy` |
| `winget.env` (`WINGET_TOKEN`, PAT cổ điển) | C | ✅ XOAY 05/12/2026: PAT cổ điển `public_repo` của tài khoản RIÊNG `nttslinux` (không thuộc org - PAT fine-grained không mở được PR vào `microsoft/winget-pkgs`), đặt cho nơi thật sự dùng: tsudisk (Environment `packages`) + tsucontact; PAT cũ thu hồi qua `POST /credentials/revoke` (kiểm 401), tệp `shred`, sổ hạn hết 05/03/2027 | xong |
| `virustotal.env` (`VT_API_KEY`) | C | Dùng ở `app-la-ban/tools/build/kiem-virustotal.sh` + secret CI | tài khoản miễn phí KHÔNG có nút đặt lại ⇒ agent đã gửi yêu cầu hỗ trợ VirusTotal 05/12/2026 (email trả lời của tài khoản GitHub đăng nhập VT); chờ trả lời rồi 👤 Copy khoá mới, "bắt đầu VT". Lưu ý điều khoản khoá miễn phí cấm dùng trong quy trình thương mại; agent cập nhật tệp + secret |
| OAuth "GitHub CLI" của 3 tài khoản | C | ✅ XOAY 05/12/2026: cả 4 login (`tsudev-tsudev`, `dieuhanhcongviecxanuicam`, `nguyentrangtinhsu`, `tsumind-tsudev`) - chủ dự án chạy thu hồi từng token qua `POST /credentials/revoke` (HTTP 202; auto mode chặn agent tự gọi), agent `gh auth login --web` + chủ dự án nhập mã thiết bị; gỡ nhãn thừa `b4djl1h` (token cũ của `tsudev-tsudev`); `gh auth switch` về `tsumind-tsudev` sau mỗi lần đăng nhập; `kiem-tai-khoan-may.sh` OK. Bẫy: `gh auth login` tự đổi tài khoản active | xong |
| `android/upload.jks`, `keys/versions-signing-2026.env`, `keys/tsu-versions-2026.env`, `keys/id.env`, `doc-cccd.jks`, `signpath-applicant.json` | D | Giữ nguyên quy tắc: agent KHÔNG xoay | 👤 theo kế hoạch chuyển khoá từng repo (Play: yêu cầu đặt lại upload key) |

Đóng XK3 khi: 4 phiếu con `ĐÓNG`, các dòng 👤 nhóm C xong, nhóm D có kế hoạch được chủ dự án chốt.

### 3.2. Kiểm kê bổ sung (04/12/2026 chiều, chủ dự án ủy quyền làm tiếp)

- **Ngoài bảng 1, đã lộ**: `~/.config/tsudev/wedding-sumy.env.bak-20261123` (11/10) + `wedding-sumy/.env` (23/11), `.env.local` (17/07):
  DB, `ADMIN_PASSWORD`, `SESSION_SECRET`, Upstash, Turnstile, Resend ⇒ đã ghi vào `XK-0004` (mục 1b).
- **Phạm vi XK-0001 rộng hơn**: Worker `tsudev`, `tsudev-console`, `tsudev-id`, `tsudev-newsroom-cron` còn giữ khoá OAuth GitHub/Google,
  `INTERNAL_*`, `NEON_API_KEY`, `TELEGRAM_BOT_TOKEN`... (chỉ tên, qua API) ⇒ đã ghi vào `XK-0001` mục 1b kèm nhóm A/B/C và cách đặt bằng
  API với token tầng 1 (không `wrangler login`). `console-env-sync.sh` của repo đó còn dùng đăng nhập wrangler chung - sửa trong cùng Phase.
- `ubnd-oidc.env` (30/11, sau mốc) không thuộc diện; lưu ý tên `.env` nhưng nội dung là khoá PEM - phiên `ubnd*` nên đổi đuôi `.pem`.
- Chưa xoay được trong phiên này: nhóm A của `XK-0001` là thao tác production nhiều Worker + Render của repo khác ⇒ làm thành Phase riêng ở
  phiên `~/projects/tsudev` với ngữ cảnh mới (AGENT_PROTOCOL 4.2), không làm ở cuối ngữ cảnh phiên bộ quy ước.

### 3.3. Việc còn lại nhóm C - CHECKLIST cho phiên sau (05/12/2026)

> Mọi phiên mở thấy phiếu này (hook nhắc đầu phiên): đọc mục này, **hỏi chủ dự án đúng câu ở cột "Hỏi"**, làm phần agent, đánh `[x]` + ngày,
> cập nhật dòng tương ứng ở bảng 3.1, commit qua PR. Không xem/in giá trị bí mật; nhận khoá chỉ qua `tsu-nhan-bi-mat` (>= `13.39.1`, đọc cả
> lịch sử Win+V) hoặc `tsu-kv`. Lệnh bị auto mode chặn (thu hồi token, `gh auth switch`) ⇒ viết script vào scratchpad, chủ dự án chạy `! bash <script>`.
> Đã xong 05/12: `WINGET_TOKEN` (tài khoản riêng `nttslinux`), OAuth `gh` 4 tài khoản. Bài học: AKB `LES-20261205-1233-301e`.

- [x] **C1. VirusTotal `VT_API_KEY`** (XONG 10/12/2026: chủ dự án báo đã xoá tài khoản cũ + secret org; API xác nhận secret org không còn) - chờ bộ phận hỗ trợ VirusTotal đặt lại khoá (yêu cầu gửi 05/12/2026 qua `virustotal.com/gui/contact-us/support`,
      trả lời về email của tài khoản GitHub đăng nhập VirusTotal; tài khoản miễn phí KHÔNG có nút đặt lại).
  - Hỏi: "VirusTotal đã trả lời/đặt lại khoá chưa?" Chưa sau 7 ngày (12/12/2026) ⇒ đề nghị chủ dự án nhắc lại qua nút chat của VirusTotal,
    hoặc tạo tài khoản VirusTotal mới bằng email khác rồi xoá tài khoản cũ.
  - Rồi: chủ dự án mở trang API key trên Edge, bấm Copy, gõ "bắt đầu VT". Agent KHÔNG mở trang API key bằng Playwright (bản đọc trang chứa khoá).
  - Agent: script đọc stdin một lần (`IFS= read -r T`), ghi `~/.config/tsudev/virustotal.env` (`VT_API_KEY=...`, umask 077, chmod 600 - đường
    dẫn `app-la-ban/tools/build/kiem-virustotal.sh` đang đọc) và `printf '%s' "$T" | gh secret set VT_API_KEY -R tsumind-org/<repo>` cho
    **tsudisk, tsufiles** (secret repo hiện có); chạy bằng
    `tsu-nhan-bi-mat --tu-phut 30 --min 64 --max 64 --mau '^[0-9a-f]{64}$' --stdout | <script>`; kiểm khoá mới bằng
    `GET https://www.virustotal.com/api/v3/users/tsudev` (header `x-apikey` đưa qua `curl -H @-`, không đặt trong tham số dòng lệnh) ⇒ 200.
  - Kiểm thêm: workflow của tsucwico, tsuswico, tsutramon, tsucontact, sound-db, qulythuchi, lotus-share dùng `secrets.VT_API_KEY` nhưng repo
    không có secret ⇒ có thể là secret của org (token `tsumind-tsudev` thiếu `admin:org` nên không liệt kê được) - hỏi chủ dự án; có thì cập nhật cả
    secret org (chủ dự án `! gh auth refresh -h github.com -s admin:org` cho `tsumind-tsudev` rồi `gh secret set VT_API_KEY -o tsumind-org --visibility selected ...`).
  - Ghi sổ hạn (`so-han.py them ... khong-han` - khoá VirusTotal không có hạn, ghi chú "xoay khi nghi lộ").
  - Lưu ý cho chủ dự án: trang khoá miễn phí ghi "Must not be used in business workflows, commercial products or services".
  - Xong khi: API 200 bằng khoá mới, secret tsudisk + tsufiles (+ org nếu có) mới đặt, khoá cũ đã bị VirusTotal vô hiệu.
  - 10/12/2026 (tối): khoá mới (tài khoản mới, kho `virustotal-tsumind`) đã đặt ở tệp máy + secret cấp repo của 9 repo dùng nó: tsudisk, tsufiles,
    lotus-share, tsutramon, tsuswico, tsucwico, tsucontact, qulythuchi, sound-db (quét đủ 22 repo của org). Kiểm thật: qulythuchi run 48515646402, job
    "VirusTotal tên miền" đạt. Secret cấp ORG `VT_API_KEY` còn khoá cũ, nay bị secret repo che ⇒ **còn 👤**: xoá secret org + xoá tài khoản VirusTotal cũ.
  - 10/12/2026: khoá cũ VẪN hiệu lực (API 200). Đường nhanh: 👤 tạo tài khoản VirusTotal mới, nạp khoá vào kho `VIRUSTOTAL_TSUMIND__VT_API_KEY`
    (project `tsumind-ghi`) ⇒ agent đặt `VT_API_KEY` ở tsudisk + tsufiles + tệp máy, kiểm 200; 👤 xoá tài khoản cũ để khoá cũ chết.
  - 05/12/2026 (lần hỏi 2): chủ dự án báo VirusTotal CHƯA đặt lại khoá. Hỏi lại từ 12/12/2026 theo nhánh "chưa sau 7 ngày" ở trên.
- [x] **C2. Resend + Neon XONG 10/12/2026 (xác nhận dashboard)** - tệp cũ đã mất, khoá mới đã dùng từ 01-03/12.
  - Hỏi: "Trên Resend, mọi API key tạo TRƯỚC 29/11/2026 đã xoá chưa? Trên Neon, mật khẩu role đã đặt lại SAU 29/11/2026 chưa?"
  - Chủ dự án xác nhận ⇒ agent ghi ngày vào dòng `neon.env`, `resend.env` bảng 3.1. Chưa ⇒ hướng dẫn: Resend → API Keys → xoá khoá cũ;
    Neon → Roles → Reset password, rồi nạp lại qua `tsu-kv`/`tsu-nhan-bi-mat` và cập nhật nơi dùng (hỏi phiên repo dùng Neon).
  - 05/12/2026 (lần hỏi 2): chủ dự án KHÔNG biết khoá Resend nào tạo trước 29/11. Đổi cách, không cần phân biệt ngày: **xoay toàn bộ** -
    (1) Resend: tạo khoá mới (quyền "Sending access", gắn đúng domain) → nạp qua `tsu-kv` → phiên repo dùng Resend cập nhật nơi dùng + gửi
    thử → **xoá MỌI khoá khác** trong danh sách API Keys; (2) Neon: Reset password mọi role → nạp lại → cập nhật nơi dùng. Agent soạn phiếu
    cho từng repo dùng Resend/Neon khi chủ dự án sẵn sàng tạo khoá (agent không tự tạo token - ADR-0003).
  - 10/12/2026 (chủ dự án ủy quyền agent tự xoay XK3 bằng token đang có): **Neon XONG** - API Neon trả role `neondb_owner` (role duy nhất,
    nhánh duy nhất `production`) `updated_at` 03/12/2026, sau mốc 29/11, khớp sổ hạn. **Resend của hệ CÒN**: khoá trên máy chỉ có quyền gửi
    (`restricted_api_key`), không liệt kê/tạo/xoá khoá được ⇒ 👤 nạp một khoá **Full access** của team Resend đăng nhập bằng GitHub
    `tsudev-tsudev` (tên cũ `b4djl1h`) vào kho: `RESEND_TSUMIND_TAO_TOKEN__RESEND_API_KEY`, project `tsumind-ghi`. Có rồi agent tự: tạo khoá gửi mới
    chỉ `tsumind.com`, gửi thử, đặt lên Render `srv-da0buctbedkc73ae1kmg`, deploy, kiểm thư, xoá MỌI khoá gửi cũ (gồm khoá `wedding-sumy`).
  - 10/12/2026 (tối, khoá Full access trong kho `resend-tsumind-tao-token`): API liệt kê ngày tạo ⇒ khoá của hệ `tsumind-sending` tạo 01/12, SAU mốc
    ⇒ không thuộc diện, KHÔNG xoay. Khoá duy nhất tạo trước 29/11 là `wedding-sumy` (23/11) ⇒ đã xoá (id `8f0fb31c-67ae-47c9-b35e-ced908bb65d7`), thử
    lại bằng khoá cũ: 400.
- [x] **C3. `resend-wedding.env` + `.env` cũ của wedding-sumy** - phiếu con `XK-0004` ở `~/projects/wedding-sumy/logs/handover/20261204_XK-0004_xoay-resend.md`.
  - Phiên bộ quy ước KHÔNG làm hộ: kiểm trạng thái phiếu con; còn MỞ ⇒ nhắc chủ dự án mở phiên ở `~/projects/wedding-sumy` gõ "tiếp XK-0004".
  - Xong khi: `XK-0004` ĐÓNG.
  - 10/12/2026 (chủ dự án ủy quyền, phiên bộ quy ước làm): Resend xác minh `sumy.tsumind.com`, khoá gửi mới `wedding-sumy-gui-20261210` (id
    `8df1f920-9e76-4134-a19d-be4c73a854cc`, chỉ tên miền đó), thư thử `delivered`, đặt `RESEND_API_KEY` + `EMAIL_FROM` lên Vercel, redeploy
    `dpl_DgePcXJSGXhdXbMywrN85dtKPT8o` READY, 3 trang 200. **Còn**: thu hồi khoá cũ (chung khoá Full access ở C2), 👤 đăng nhập admin thử nhận OTP,
    rồi huỷ `resend-wedding.env` + `wedding-sumy.env.bak-20261123`.
  - 10/12/2026 (tối): chủ dự án đăng nhập admin nhận OTP (khoá mới dùng lần cuối 09:19 UTC), khoá cũ đã thu hồi ⇒ `XK-0004` ĐÓNG. 👤 huỷ hai tệp trên
    (máy không cho agent chạy `shred`): mọi bí mật trong đó đã vô hiệu.
- [x] **C4. Phiếu con còn mở** - ✅ 08/12/2026: `XK-0001` ĐÓNG (đã đối chiếu trạng thái tệp phiếu), `XD-0007` ĐÓNG phía bộ quy ước (chờ tsumind ký + công bố khuôn v2, thuộc nhóm D).
      Lịch sử: - `XK-0001` ở `~/projects/tsudev/logs/handover/20261204_XK-0001_xoay-cloudflare-render.md` (nhóm A đã xoay 05/12;
      kiểm nhóm B/C trong phiếu đó) + `XD-0007` (tuyên bố liên tục khoá, hàng đợi bộ quy ước). Kiểm trạng thái, không sửa repo khác.
- [x] **Nhóm D** (khoá ký) - KHÔNG thuộc agent; chỉ hỏi chủ dự án đã có kế hoạch chuyển khoá từng repo chưa và ghi lại.
  - Phương án đề xuất 10/12/2026 (chờ chủ dự án chốt; agent không xoay khoá ký):
    - D1 khoá bản kê `tsu-versions-2026`: đã chọn XOAY (05/12), theo HD-0029. tsutmylink + tsudisk đã ghim khoá mới, chờ phát hành; tsucwico + tsuguard
      chưa làm. Đủ 4 app phát hành thì chuyển ký và gỡ khoá cũ.
    - D2 `android/upload.jks` (sound-db): chưa lên Google Play (hoãn tới 26/12), APK bản mới nhất 3-5 lượt tải mỗi tệp ⇒ đề xuất tạo khoá MỚI trước lần
      nộp Play đầu tiên; người đã cài APK phải gỡ và cài lại một lần. Đi ngược dòng "KHÔNG BAO GIỜ xoay" ở `docs/DEPLOYMENT.md` 4.1 ⇒ cần chủ dự án chốt.
    - D3 `doc-cccd.jks`: thuộc app cccd-reader của dự án `ubnd` ⇒ chủ dự án cho biết app còn dùng không rồi phiên `ubnd` lập kế hoạch.
    - **Chủ dự án chốt 10/12/2026**: D2 ủy quyền agent tạo khoá mới ⇒ đã tạo, ký thử, sao lưu `age`, đặt 4 secret Environment `release`; còn phát hành bản ký
      khoá mới: `XK-0007` ở sound-db (trước 26/12). D3 app đọc CCCD thuộc dự án Kiosk riêng, không thuộc UBND ⇒ `XD-0050` ở ubnd (xác minh Kiosk đã
      tách, rà kiến trúc UBND); app Kiosk mới dùng khoá mới. Hai tệp wedding cũ đã huỷ.
    - D4 `signpath-applicant.json`: hồ sơ người nộp đơn, không phải khoá ⇒ không cần xoay. `keys/id.env`: tệp không còn trên máy.
  - 11/12/2026 (phiên điều phối, chủ dự án ủy quyền): **D2 XONG** - `XK-0007` ĐÓNG: Sound Db `v26.12.1101` ký bằng khoá mới, `apksigner` cả hai APK đúng
    vân tay; trang tải có hướng dẫn cài lại. 👤 huỷ khoá cũ. **D1**: tsutmylink `26.12.0803` + tsudisk `26.12.1101` đã phát hành bản ghim hai khoá;
    tsucwico, tsuguard đã gộp mã ghim, chưa có bản công khai; tsumind HOÃN chuyển ký (PLAN tsumind #587, phiếu HD-0197). **D3** XONG 14/12/2026 (`XD-0050` mục 7 ở ubnd): `doc-cccd.jks` không còn nơi dùng ở ubnd/ubnd-app, chưa ký bản nào đã phát hành (chủ dự án xác nhận APK debug chưa cài máy nào); Kiosk làm lại từ đầu với khoá ký mới (chủ dự án chốt 13/12) ⇒ còn 👤 huỷ tệp khoá `doc-cccd.jks` (agent không đụng khoá ký).
  - 14/12/2026 (chủ dự án ủy quyền huỷ): **D3 ĐÓNG** - `shred -u` tệp duy nhất `~/.config/tsudev/doc-cccd.jks` (4444 byte, 600), không có bản sao trong `/mnt/e/tsudev-sao-luu`. D2: khoá cũ đã huỷ 11/12 (`XK-0007` mục 45). Còn lại DUY NHẤT D1: tsucwico (mới có bản nháp `v26.11.1901`) phát hành bản ghim hai khoá, rồi chuyển ký và gỡ khoá cũ theo HD-0029; tsumind HOÃN (HD-0197).
  - 15/12/2026 (`XD-0063`): **tsuguard KHÔNG còn là điều kiện D1** - chưa từng phát hành (không Release, không bản cài ngoài máy thử), mã chỉ ghim khoá `2026b` từ HD-0200 ⇒ không có bản cài cũ cần chuyển khoá. Nguyên tắc: phiếu xoay khoá chỉ chờ app **đã có bản cài ngoài thực tế**; app chưa phát hành chỉ cần mã ghim khoá mới. tsuguard được gỡ chặn ADR-0010 của repo đó về phần khoá bản kê (khoá ký Windows/updater của chính tsuguard không thuộc XK3).
  - 17/12/2026 (**đính chính D1**, đo trên mã và production): máy chủ ĐÃ chuyển ký sang `2026b` từ 11/12 (HD-0197), khoá riêng cũ đã huỷ. **tsucwico không phải
    điều kiện**: bản đã phát hành không ghim khoá bản kê nào, `main` chỉ ghim `2026b`; bản nháp `v26.11.1901` cũ hơn INT1, không được công bố (`LO-0050`).
    tsutmylink `v26.12.1201` đã gỡ khoá cũ. **Còn DUY NHẤT tsudisk**: `v26.12.1101` và `main` vẫn tin khoá cũ ⇒ bàn giao `BG-0019` ở tsudisk (HD-0201).
- [x] **Đóng XK3** khi HD-0029 (D1), `XK-0007` (D2), `XD-0050` mục 3.3 (D3) xong - C1-C4 xong + 4 phiếu con ĐÓNG + nhóm D có kế hoạch chủ dự án chốt: đổi "Trạng thái" đầu phiếu thành `ĐÓNG`, ghi STATE.
  - 17/12/2026 (**ĐÓNG XK3**): tsudisk `v26.12.1701` đã phát hành (Release Latest, không nháp, 12:13 UTC; PR #138 gỡ khoá, #139 phát hành, #140 đóng phiếu), chỉ ghim `tsu-versions-2026b` ⇒ D1 xong; D2 (11/12) và D3 (14/12) đã xong trước. Không còn nhóm nào mở.
