# PHIẾU BG-0049 - Giao phiên điều phối bộ quy ước cho máy DELL

- **Mã phiếu**: BG-0049
- **Trạng thái**: MỞ
- **Ngày**: 27/12/2026, cập nhật 28/12/2026
- **Gửi từ**: phiên điều phối trên máy `vp`
- **Nhận**: phiên `tsumind-org/tsumind-standards` trên máy `dell`
- **Ưu tiên**: cao

## 0. Quyết định và uỷ quyền của chủ dự án (28/12/2026, phiên trên `vp`)

Nguyên văn phần chính: "agent của phiên tsumind-standards trên máy DELL thực hiện clone và thao tác tất cả task/phase kế tiếp (bao gồm nộp hoàn thiện Google/Bing cho tất cả dự án còn lại như contact, cwico, disk,
files, lotus, qulythuchi, scan, sound, swico, tmylink, tramon)", "theo từng task/phase của từng dự án theo đúng kế hoạch (bao gồm việc tôi ủy quyền cho phép agent tự thực hiện, tự compact/nén/clear nhằm đảm bảo mỗi
phiên sẽ thực hiện task/phase theo thứ tự nhưng đảm bảo ngưỡng ngữ cảnh window context của tài khoản Claude Pro không bị vượt quá giới hạn cảnh báo được cấu hình trong terminal tmux)".

- **`dell` là máy ghi của repo này** từ khi PR cập nhật phiếu được gộp (ADR-0055). `vp` và `lm` chỉ đọc hoặc gửi phiếu.
- Uỷ quyền này không đổi các rào sẵn có: không in bí mật, không thay khoá của sản phẩm đã phát hành, CI xanh và rà độc lập làn C, Environment ký do chủ dự án duyệt tay, việc không hoàn tác được
  thì hỏi trước, agent không sửa cấu hình quyền hay hook.
- Repo do phiên hoặc máy khác giữ (UBND, app-lich, lotus-share, repo trò chơi, và repo nào `kiem-mot-may.py` báo `DỪNG`): gửi phiếu, không tự sửa.

## 1. Mở phiên trên DELL

1. `cd ~/projects/tsumind-org/tsumind-standards`, `git fetch --prune`, `git merge --ff-only origin/main`. Chưa có thì `gh repo clone tsumind-org/tsumind-standards` vào đúng đường dẫn đó. Bản cũ còn thay đổi chưa
   commit thì giữ nguyên, xử lý theo ADR-0055 mục 2.2.
2. `git config --global tsumind.may` phải là `dell`; chạy `kiem-mot-may.py`. Nhánh `lm/docs/claude-md-nhap-agents-md` làm nó báo `DỪNG`: đó là PR #614, chủ dự án đã chọn `dell`, nên xử lý #614 trước tiên.
3. Repo khác chỉ clone khi tới lượt, vào `~/projects/<owner>/<repo>`.
4. `tsu-kenh xem`, rồi `tsu-kv kiem`. Chưa nối kho Bitwarden thì báo chủ dự án, không đọc tệp token.

## 2. Ngữ cảnh: làm lần lượt, không vượt ngưỡng

Quy tắc đầy đủ: `AGENT_PROTOCOL.md` mục 4.2, 4.3, 4.5.

- Mỗi lúc một Phase. Xong thì đánh `[x]`, cập nhật `STATE.md`, commit, đẩy, rồi sang Phase kế.
- Theo `ctx %` ở status line trong tmux: từ 60% không mở bước lớn mới; từ 75% chốt PLAN, STATE, phiếu và đẩy nhánh; từ 85% lưu xong bàn giao rồi để máy tự nén, sau đó đọc lại STATE và phiếu.
- Agent **không tự gõ được** `/compact` hay `/clear`: việc nén dựa vào `autoCompactWindow` = 200000 của máy. Status line ghi `chưa đặt autoCompactWindow` thì đưa chủ dự án lệnh đặt khoá này trước khi làm Phase dài.
- Hết hạn mức gói Claude: chốt tiến độ vào tệp, báo một dòng, chờ. Không tự đổi tài khoản.
- Đọc tệp theo đoạn, lọc output, chờ CI bằng một tiến trình nền.

## 3. Hàng đợi, theo thứ tự

- [ ] **PR của `lm`**: #614, #613 (`KN-0099`), rồi #608 (`KN-0097`). `KN-0099` ghi chủ dự án đã chốt bỏ tầng owner (L1b); phần này cần ADR mới và sửa `PROJECTS_LAYOUT.md`. `KN-0097` cho công cụ đặt và kiểm
      `autoCompactWindow`, giúp chính mục 2 ở trên; phần nới quyền cho agent tự sửa cấu hình thì giữ nguyên chặn như phiếu đề xuất.
- [ ] **Nộp sitemap**: mục 4.
- [ ] `tsuguard` #112: CI đỏ vì RUSTSEC-2026-0724 (`zbus` 5.19.0, theo `lm` bản vá từ 6.9.0). PR nâng thư viện riêng; rà các repo Rust khác có cùng thư viện.
- [ ] PR `CLAUDE.md` còn mở: `tsumind-infra` #49, `tsufiles` #446, `tsutmylink` #240. Gửi phiên đang giữ repo, không gộp hộ.
- [ ] `tsu-kho` trên `dell`, `lm`: phiếu kênh #7. Khoá công khai của máy phải được chủ dự án xác nhận rồi mới `them-may`; sau đó `cat-lai` ở `vp`, vì hiện chỉ `vp` và khoá khôi phục mở được các mục trong kho.
- [ ] `KN-0091` mục 4: đề xuất không làm hook `PreCompact`, ghi lý do. Mục 8: `lm` báo đã xong (nuicam3d #161).
- [ ] Bài học ở phiếu kênh #6: `tsu-phieu chinh-thuc` giữ phần sau dấu `·`; `SYNC` mục 3.1 nhắc loại `.standards/**` khỏi bộ chạy test.
- [ ] `tsu-phieu moi --tao` chạy trong worktree lại tạo tệp ở thư mục repo chính.
- [ ] Phần chưa đánh dấu ở mục 2 của `BG-0041`: đo lại rồi làm tiếp.
- [ ] Đồng bộ bộ quy ước mới nhất xuống các repo con, theo `SYNC.md`; repo do máy khác giữ thì gửi phiếu.
- [ ] `docs/PLAN.md`: đi từ trên xuống các Phase còn mục `[ ]`. Nhiều mục đã cũ: đo lại, xong thì đánh dấu, còn thiếu thì làm. Mục `[OWNER]` hoặc 👤 gom lại hỏi một lần.
- [ ] Từng repo sản phẩm: làm theo `docs/PLAN.md` của repo đó, mỗi lúc một repo, xong Phase mới sang repo khác.
- [ ] Đóng phiếu kênh #1 và #5 khi xong.

## 4. Nộp sitemap ở Google Search Console và Bing Webmaster Tools

Đo 28/12/2026: mọi trang dưới đây trả `sitemap.xml` 200, `robots.txt` khai sitemap, trang chủ không có `noindex`.

| Website (`<tên>.tsumind.com`) | Số trang | Google | Bing |
| --- | --- | --- | --- |
| `tsumind.com` | 50 | xong | xong |
| `guard` | 5 | xong | xong |
| `lich` | 7 | xong | xong |
| `compass` | 7 | xong (29/12) | xong (Bing tự tìm thấy) |
| `contact` | 12 | xong (29/12) | xong (29/12) |
| `cwico` | 9 | xong (29/12) | xong (29/12) |
| `disk` | 9 | xong (29/12) | xong (29/12) |
| `files` | 13 | xong (29/12) | xong (29/12) |
| `lotus` | 10 | xong (29/12) | xong (29/12) |
| `qulythuchi` | 6 | xong (29/12) | xong (29/12) |
| `scan` | 5 | xong (29/12) | xong (29/12) |
| `sound` | 10 | xong (29/12) | xong (29/12) |
| `swico` | 10 | xong (29/12) | xong (29/12) |
| `tmylink` | 11 | xong (29/12) | xong (29/12) |
| `tramon` | 13 | xong (29/12) | xong (29/12) |

1. Mở trình duyệt theo `SECURITY_BASELINE.md` mục 12.14. 👤 Chủ dự án tự đăng nhập; agent không đọc hay chụp mật khẩu, mã xác minh.
2. Google: thuộc tính Domain `tsumind.com`, mục Sơ đồ trang web, nhập địa chỉ đầy đủ `https://<tên>.tsumind.com/sitemap.xml`. Bing: site `tsumind.com/`, mục Sitemaps.
3. Bấm "Gửi" bằng `click()` trong mã thì Google không nhận mà cũng không báo lỗi. Đưa thẻ lên trước, dùng sự kiện chuột thật, đóng khung "OK", rồi đọc lại bảng.
4. Xong khi: Google đủ 15 dòng "Thành công", Bing đủ 15 dòng "Success", số trang khớp bảng trên. Có lỗi thì gửi phiếu cho repo của website đó.
5. Kiểm thêm ở Google: mục Trang và Bảo mật; có lỗi lập chỉ mục thì ghi phiếu. Không đổi quyền người dùng, không xoá thuộc tính.
6. 👤 Đăng xuất, agent đóng trình duyệt và xoá hồ sơ tạm. Ghi kết quả vào mục 7, đánh dấu dòng tương ứng ở Phase TM10.

## 5. Chờ chủ dự án

- Diễn tập mở thử bằng khoá khôi phục cất ngoài máy, lần đầu trên `vp`.
- Dọn thùng rác OneDrive trên web; áp lại bộ hook và mẫu quyền trên từng máy (chủ dự án tự chạy, `SECURITY_BASELINE.md` mục 12.9).
- `KN-0091` mục 3: thứ tự nền tảng và tên miền trò chơi.
- Hạn mức Actions của `tsumind-infra`: PR #46, #47, #48, #49.
- Mục 3 của `BG-0041`: bộ lọc Gmail, sumy-wedding, biến trên Render.

## 6. Trạng thái để lại trên vp

- Mọi nội dung đã lên GitHub, không còn worktree. `v13.174.0` là bản mới nhất.
- Kho `tsu-kho` có 26 mục, `kiem` 0 lỗi; lịch sao lưu và bộ canh khoá ký đang chạy, chỉ khi WSL được mở.
- Khoá, chìa kho Bitwarden và khoá máy của `vp` ở lại `vp`. Mỗi máy có khoá riêng.
- Symlink ở đường dẫn cũ trên `vp` giữ tới khoảng 27/01/2027.

## 7. Kết quả xử lý (agent nhận điền)

-

## Tiến độ hàng đợi mục 3 (phiên `dell`, 28/12/2026, dừng vì hết hạn mức)

- Mục 1: #608, #613, #614, #617 đã gộp. Còn rút gọn `AGENTS.md` gốc và áp cấu hình ở ba máy (KN-0099, KN-0097).
- Mục 2: 12 trang đo đạt (sitemap 200, `robots.txt` đúng). Chờ chủ dự án đăng nhập Google và Bing; công cụ `tsb` ở #619.
- Mục 3: đã gửi phiếu kênh #12 cho `lm`. Mục 4: đã gửi phiếu kênh #13 cho `lm`; CI `tsumind-infra` chờ chủ dự án xem Billing.
- Mục 5: chờ `vp` trả khoá công khai (phiếu kênh #7) và chủ dự án xác nhận.
- Mục 6: đã đọc KN-0091, chưa ghi kết luận về hook `PreCompact` (hướng: không làm).
- Mục 7, 8: xong ở #618, nhãn `v13.175.1`.
- Mục 9: #619 (`v13.176.0`) đang mở, chờ rà độc lập và CI; sau đó gộp, gắn nhãn, cài lại `tsu-phieu`, dọn worktree.
- Mục 10: đã đo bản ghim, chưa đồng bộ repo nào. Đưa HD-0289 và HD-0290 vào bộ quy ước trước để khỏi đồng bộ hai lần.
  Mẫu trang Tải về: `lotus-share` `website/public/theme.js`, `website/scripts/check-thiet-bi.mjs`, `website/src/pages/tai-ve.astro`.
- Mục 11-13: chưa làm.

## Kết quả sitemap và việc kèm (phiên `dell`, 29/12/2026)

- Mục 4 XONG: Google 15/15 "Thành công", Bing 15/15 "Success", `lich` 7 trang. `disk` ở Google báo "Không thể tìm nạp" lần đầu, gửi lại thì đạt. Đã đóng Edge, xoá hồ sơ.
- Google: không có vấn đề bảo mật hay hình phạt. Lỗi lập chỉ mục ghi ở `LO-0082` (repo `tsumind`).
- Actions: job trên máy GitHub của `tsumind-org` bị từ chối (ngân sách 0 đồng, hết phút). Đã cài `canh-dns-tai-may.sh` trên `dell` (lượt đầu đạt, thứ Hai 08:17).
- Bản `sao-luu-khoa-ky.sh` đã cài cũ, thiếu `--dien-tap`: đã cài lại. Diễn tập chờ chủ dự án chạy ở terminal riêng.
- Còn: Change of Address (TM10); `~/.config/tsumind/bp-profile` là hồ sơ trình duyệt của công cụ huy hiệu OpenSSF (`CERTIFICATION.md`), có cookie đăng nhập, đang vào bản sao lưu khoá; đã xoá 29/12 theo uỷ quyền chủ dự án; bản sao lưu cũ còn cookie (mã hoá), chủ dự án thu hồi phiên GitHub là hết.
