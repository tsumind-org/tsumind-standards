# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Token gốc trong kho: agent tự tạo/sửa/xoá thông tin xác thực và tài nguyên trên mọi nền tảng

- **Mã phiếu**: HD-0114 (hợp đồng dùng chung - đổi quy tắc áp cho mọi repo)
- **Từ**: tsutramon (phiên `agent-tsutramon`, SK1) - **Đến**: tsumind-standards (phiên điều phối TsuMIND)
- **Thời điểm**: 11:40 10/12/2026
- **Trạng thái**: ĐÓNG (13.74.0)
- **Ưu tiên / hạn**: cao - chủ dự án ủy quyền trực tiếp, áp cho mọi phiên trên máy
- **AKB**: không (ghi khi phiên điều phối chốt ADR)

## 1. Bối cảnh

Website `tramon.tsumind.com` cần secret `CLOUDFLARE_API_TOKEN` (tầng 0, environment `production`). Theo ADR-0003/0019 hiện hành, tạo token
Cloudflare mới là bước 👤 (dashboard). Chủ dự án ủy quyền trực tiếp trong phiên tsutramon 10/12/2026 (ý nguyên văn, rút gọn):

1. "Tôi ủy quyền cho phép bạn tự động tạo token mà không cần tôi phải thao tác (tôi sẽ tạo API token cần thiết để agent có quyền tự thực hiện)."
2. Bổ sung vào bộ quy ước "để mọi agent đều biết và sử dụng token để tự thực hiện tạo/sửa/xoá các token cần thiết (bao gồm việc khi token
   do agent có quyền thực hiện bị hết hạn thì thông báo cho tôi để tôi cập nhật/bổ sung thêm quyền và thời gian vào API token để agent có thể
   tiếp tục tự thực hiện, mục đích nhằm đảm bảo tiết kiệm thời gian và tăng độ chính xác/giúp agent tự xử lý các vấn đề trong quá trình sử
   dụng token để tạo/sửa/xoá các thông tin cần thiết)".
3. "Tôi cũng ủy quyền cho phép agent trên máy này có thể tự thực hiện tạo/sửa/xoá các nội dung trên mọi nền tảng/nhà cung cấp khác mà các
   dự án/project thuộc hệ sinh thái TsuMIND sử dụng (ví dụ như GitHub, Vercel, Render,...)."

Đã làm thử thành công (mẫu cho cả hệ):

- Chủ dự án tạo **token gốc** Cloudflare (Account API token, chỉ `Account API Tokens: Edit`, tài khoản TsuMIND, lọc IP máy, hạn 30 ngày
  tới 09/01/2027) và cất vào Bitwarden Secrets Manager, bó `cloudflare-tsumind-tao-token` (biến `CLOUDFLARE_API_TOKEN`,
  `CLOUDFLARE_ACCOUNT_ID`), project `tsumind-ghi`.
- Agent chạy `tsu-kv --tai-khoan may-agent-ghi chay cloudflare-tsumind-tao-token -- python3 -I <script>`: kiểm `tokens/verify`, ghim
  `account_id`, dừng nếu đã có token cùng tên, tạo token `tsutramon-ci-pages` (chỉ `Pages Write`, hạn 90 ngày), chuyển giá trị qua stdin
  thẳng vào `gh secret set CLOUDFLARE_API_TOKEN --env production`; chỉ in tên/id/quyền/hạn. Không giá trị nào chạm stdout, tệp hay log.
- Workflow `website-deploy.yml` chạy tay trên `main` deploy thành công (run 48472990391).

## 2. Việc / đề xuất cụ thể

- [ ] **ADR mới** (sửa ADR-0003 mục "agent không tự tạo token", ADR-0019 mục 2.2 nhóm C, `SECURITY_BASELINE.md` 12.3 điểm 3 + 12.6 điểm 3,
      `~/.claude/CLAUDE.md` mục 🔑): "**Token gốc** (khoá quản lý) do chủ dự án cấp ⇒ agent tự tạo/sửa/xoá token và tài nguyên nền tảng".
      Nội dung đề xuất:
  1. **Token gốc**: thông tin xác thực có quyền quản lý token/tài nguyên của một nền tảng, do chủ dự án tạo trên web một lần, cất CHỈ trong
     kho (ADR-0007), bó `<nen-tang>-<tai-khoan>-tao-token` (vd. `cloudflare-tsumind-tao-token`), project `tsumind-ghi`. Phạm vi hẹp nhất có
     thể (Cloudflare: chỉ `Account API Tokens: Edit`; nền tảng không có quyền "quản lý token" riêng ⇒ chủ dự án chọn phạm vi nhỏ nhất đủ việc),
     có hạn (đề xuất <= 30 ngày, vì token gốc tạo được token quyền bất kỳ trong phạm vi), lọc IP khi nền tảng hỗ trợ.
  2. **Agent tự làm toàn phần** (nhóm C ADR-0019 thu hẹp thành "chỉ bước tạo/gia hạn token gốc"): tạo, sửa phạm vi/hạn, xoay, thu hồi token
     con; tạo/sửa/xoá tài nguyên mà dự án TsuMIND dùng (secret CI, biến môi trường, dự án Pages/Workers, Vercel/Render project, webhook,
     bản ghi cấu hình...) trên mọi nền tảng của hệ (GitHub, Cloudflare, Vercel, Render, Supabase, Neon, Resend...) - theo ủy quyền điểm 3.
  3. **Rào chắn MUST** (giữ nguyên tư thế bảo mật 12.4):
     - Zero Secret Exposure 12.1: giá trị token con đi qua pipe/stdin vào nơi dùng (`gh secret set`, `wrangler secret put`, `tsu-kv`/tệp 600),
       không in, không tệp tạm ngoài 600; chỉ in tên/id/quyền/hạn.
     - Token con: phạm vi hẹp nhất, có hạn theo 12.6 (ghi production <= 30 ngày ở máy agent; CI theo tầng 0), đặt tên `<repo>-<nơi dùng>-<quyền>`,
       ghi sổ hạn (`so-han.py them`) + STATE/AKB (không giá trị). Không tạo token con rộng hơn việc cần; không tạo token gốc mới bằng token gốc.
     - Ghim `account_id`/org; kiểm `verify` trước; dừng khi đã có token cùng tên (xoay có chủ đích: tạo mới → cập nhật mọi nơi dùng → kiểm chứng →
       thu hồi cũ, 12.3).
     - Xoá tài nguyên production/không đảo ngược được (xoá dự án, bucket, DB, domain, DNS đang phục vụ, repo): chỉ khi task/Phase yêu cầu rõ, có
       sao lưu/kế hoạch quay lui, ghi STATE; giữ nguyên các rào chắn tuyệt đối: không xoá/đổi tên repo, không đụng tên repo/org bất khả xâm phạm,
       không `--admin`/force-push `main`, khoá ký/updater (nhóm D) chỉ chủ dự án.
     - Nhóm ghi/xoá hạ tầng nhạy (DNS, WAF, Access, ruleset) vẫn chỉ phiên điều phối (ADR-0003) - hoặc phiên điều phối quyết nới.
  4. **Token gốc hết hạn / thiếu quyền** (yêu cầu điểm 2 của chủ dự án): agent phát hiện (`verify` báo hết hạn, HTTP 401/403, sổ hạn nhắc <= 14
     ngày) ⇒ BÁO NGAY chủ dự án đúng: nền tảng, tên token gốc, bó trong kho, quyền/hạn cần thêm, việc đang bị chặn; ghi dòng 👤 STATE kèm mã phiếu
     `XD`; làm việc khác tiếp. Chủ dự án cập nhật quyền/hạn trên dashboard (hoặc tạo mới + cập nhật giá trị trong kho) ⇒ agent kiểm `verify` rồi
     làm tiếp. Token gốc ghi vào sổ hạn để hook nhắc trước.
- [ ] Bổ sung `scripts/kv/README.md` (hoặc công cụ chung, vd. `tsu-token`) mẫu tạo token con Cloudflare bằng token gốc → stdin `gh secret set`
      (mẫu ở mục 3) để các repo không tự viết lại.
- [ ] Cập nhật `~/.claude/CLAUDE.md` (mục 🔑 và 🔐 điểm 4b/7) + `AGENT_PROTOCOL.md` cho mọi phiên; mẫu quyền `ap-mau-quyen.py` nếu cần cho lệnh mới.
- [ ] Hướng dẫn chủ dự án tạo token gốc cho từng nền tảng còn lại (GitHub: fine-grained PAT org `tsumind-org` quyền Administration/Secrets/
      Environments; Vercel/Render: team token...) - mỗi nền tảng một bó `*-tao-token`.

## 3. Bằng chứng

- Kho: `tsu-kv --tai-khoan may-agent-ghi liet-ke --bo cloudflare-tsumind-tao-token` ⇒ 2 biến, ghi chú `Account API Tokens Edit; han=2027-01-09`.
- Token con tạo được: `tsutramon-ci-pages` id `3dd14a060fd8342dba7be52d3d7413b6`, `Pages Write`, hạn `2027-03-10T04:34:04Z`.
- Secret: `gh secret list --env production -R tsumind-org/tsutramon` ⇒ `CLOUDFLARE_API_TOKEN 2026-12-10T04:34:12Z`.
- Deploy CI: https://github.com/tsumind-org/tsutramon/actions/runs/48472990391 (`✨ Deployment complete!`).
- Mẫu script (cốt lõi, không giá trị):

```python
# tsu-kv ... chay cloudflare-tsumind-tao-token -- python3 -I tao_token_ci.py
call("GET", "/tokens/verify")                               # token gốc còn hiệu lực
pg = [g for g in call("GET", "/tokens/permission_groups")["result"] if g["name"] == "Pages Write"]
res = call("POST", "/tokens", {"name": NAME, "expires_on": exp, "policies": [{"effect": "allow",
      "permission_groups": [{"id": pg[0]["id"]}], "resources": {f"com.cloudflare.api.account.{acc}": "*"}}]})["result"]
subprocess.run(["gh", "secret", "set", "CLOUDFLARE_API_TOKEN", "--env", "production", "-R", REPO],
               input=res["value"], text=True, env=gh_env_khong_co_token_goc, check=True)
```

## 4. Bài học rút ra

- Account API token Cloudflare với chỉ `Account API Tokens: Edit` đủ để tạo token con qua `POST /accounts/{id}/tokens`; nhóm quyền "Cloudflare
  Pages: Edit" trên dashboard có tên API là `Pages Write`.
- `tsu-kv chay` + truyền giá trị qua stdin cho `gh secret set` giữ Zero Secret Exposure trọn vẹn mà không cần tệp tạm; nhớ bỏ biến token gốc
  khỏi môi trường của tiến trình con không cần nó.
- Kiểm "đã có token cùng tên" trước khi tạo tránh sinh token mồ côi khi chạy lại script.
- **Bẫy đặt tên bó**: tên bó chứa chữ `token` (`cloudflare-tsumind-tao-token`) làm `noleak-guard` coi đối số `so-han.py them` là tệp bí
  mật và chặn ⇒ chưa ghi được token gốc vào sổ hạn (token con `tsutramon-ci-pages` đã ghi). Đề xuất quy ước tên bó token gốc KHÔNG chứa
  `token`/`secret`, vd. `<nen-tang>-<tai-khoan>-quan-ly`, hoặc cho `so-han.py` nhận tiền tố `kho:` - phiên điều phối chọn rồi ghi sổ hạn
  (hạn 2027-01-09, tên hiển thị `tsumind-agent-tao-token`).
- Bước 👤 còn lại nên dồn về MỘT việc: chủ dự án tạo/gia hạn token gốc theo nền tảng; mọi token con và tài nguyên để agent làm qua API - nhanh
  hơn và ít sai phạm vi hơn thao tác dashboard.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Token gốc trong kho, agent tự quản token con (đề xuất) | Bỏ bước 👤 lặp lại; phạm vi/hạn token con nhất quán; xoay nhanh | Token gốc rất mạnh ⇒ phải hạn ngắn, lọc IP, chỉ trong kho | chủ dự án + tsutramon |
| Giữ ADR-0003/0019 (chủ dự án tạo từng token) | Ít quyền trên máy | Chậm, dễ sai phạm vi, chủ dự án thao tác lặp | hiện hành |

## 6. Tiêu chí xong

- ADR mới được chấp nhận + các văn bản ở mục 2 cập nhật, phát hành phiên bản bộ quy ước; `~/.claude/CLAUDE.md` có quy tắc mới.
- Có mẫu dùng chung tạo token con không lộ giá trị; sổ hạn có token gốc.
- Quy trình "token gốc hết hạn/thiếu quyền ⇒ báo chủ dự án" có trong `AGENT_PROTOCOL.md`.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
  - Chủ dự án xác nhận ở phiên bộ quy ước 10/12/2026.
  - ADR-0031 (sửa ADR-0003 mục 4.5 và ADR-0019 nhóm C).
  - `SECURITY_BASELINE.md` v3.27.0 (12.3 điểm 3, 12.6 điểm 3).
  - `API_ACCESS.md` v1.1.0: mục 0, bảng mục 2, mục 8 token gốc theo nền tảng.
  - `AGENT_PROTOCOL.md` v2.35.0 mục 6.7.
  - `scripts/kv/README.md` mục 4: mẫu `tao_token_con.py`.
  - Dòng `autoMode.allow` trong mẫu quyền.
  - `~/.claude/CLAUDE.md` mục 🔑 và 🔐 điểm 7.
  - Sổ hạn đã có `kho:cloudflare-tsumind-tao-token`, hạn 2027-01-09, nhắc 2026-12-26.
- **Ngày**: 10/12/2026
- **Ghi chú cho phiên gửi**:
  - Bẫy tên bó chứa `token` không tái hiện: `so-han.py them` ghi được bình thường (LO-0026 đã vá trước đó), nên giữ tên bó `*-tao-token`.
  - Tên hiển thị trong sổ là `tsumind-agent-tao-token`.
  - Token con `tsutramon-ci-pages` cần thêm một dòng STATE ở tsutramon (tên, id, quyền, hạn, nơi dùng) theo ADR-0031 mục 2.3 điểm 6, nếu chưa có.
