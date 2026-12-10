# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Gộp mọi tài khoản GitHub về `nguyentrangtinhsu`

- **Mã phiếu**: XD-0048
- **Từ**: `xanuicam/ubnd` (phiên UBND, KG6-d) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 10/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - CHẶN mọi việc xoá tài khoản cho tới khi phiếu đóng
- **AKB**: không

## 1. Bối cảnh

Chủ dự án (10/12/2026) muốn chỉ giữ MỘT tài khoản GitHub `nguyentrangtinhsu` để huy hiệu/đóng góp dồn về đó, và định XOÁ
`dieuhanhcongviecxanuicam`, `tsumind-tsudev`, `b4djl1h` (và có thể cả `tsudev-tsudev`). Phiên UBND đo trạng thái thật (chỉ đọc,
10/12/2026) và thấy xoá ngay sẽ làm hỏng production và mở đường chiếm tên. Quy tắc tài khoản là của toàn hệ (ADR-0004, ADR-0005,
`TSUMIND_MIGRATION.md` 0.6), nên phiên điều phối quyết.

## 2. Đo được (10/12/2026)

| Tài khoản | Đang giữ | Xoá ngay thì |
|---|---|---|
| `dieuhanhcongviecxanuicam` | repo `ubnd-ttpvhcc-qr` (public, **GitHub Pages ĐANG PHỤC VỤ `ttpvhcc.xanuicam.vn`**, 92 mã QR đã in niêm yết), `quansu-xanuicam` (private, push 09/12), `ubnd-ap-an-hoa` (private, `anhoa.xanuicam.vn`); thành viên org `xanuicam`; được nhắc trong `xanuicam/ubnd` ở `.github/CODEOWNERS`, `dependabot.yml`, `FUNDING.yml` | mất 3 repo; trang QR chết; CNAME `ttpvhcc` trỏ `<tên>.github.io` bỏ ngỏ ⇒ **chiếm tên miền con** nếu ai đăng ký lại tên đó |
| `tsumind-tsudev` | tài khoản agent (ADR-0004), quản trị `tsumind-org` + `TsuGameLabs`, thành viên `xanuicam`, `mieubathuong`, `TsuTmyLINK`; fork `winget-pkgs` (nguồn PR winget), `app-la-ban`, `sumy-wedding`; **email tác giả commit của repo UBND là noreply của tài khoản này** | mọi lệnh ghi của agent dừng; fork winget mất; commit cũ thành "ghost" |
| `tsudev-tsudev` | tài khoản GIỮ TÊN (vai trò `cam`), quản trị `tsumind-org` | GitHub bỏ chuyển hướng tên repo cũ ⇒ updater các bản app đã cài gãy im lặng, tên bị chiếm lại được (luật BẤT KHẢ XÂM PHẠM ở CLAUDE.md máy) |
| `b4djl1h` | `GET /users/b4djl1h` = 404 - không phải tài khoản GitHub (đã xoá, gõ khác, hoặc tài khoản nền tảng khác) | - |
| `nguyentrangtinhsu` | đã là quản trị duy nhất của org `xanuicam`, quản trị `tsumind-org` + `TsuGameLabs`; vai trò người duyệt (ADR-0005) | - |

Điểm then chốt: **đóng góp (contribution) tính theo EMAIL TÁC GIẢ commit, không theo tài khoản đẩy**. Hiện commit UBND ghi
`<id>+tsumind-tsudev@users.noreply.github.com` ⇒ đóng góp đang dồn cho `tsumind-tsudev`, không cho `nguyentrangtinhsu`.

## 3. Việc / đề xuất

- [ ] Chốt chính sách tài khoản mới (mục 5), sửa ADR-0004/0005 + `tai-khoan-may.tsv`.
- [ ] Đổi `user.email` mặc định của máy sang noreply của `nguyentrangtinhsu` (`75172546+nguyentrangtinhsu@users.noreply.github.com`)
      - hiệu lực ngay cho đóng góp, không cần xoá tài khoản nào.
- [ ] `dieuhanhcongviecxanuicam`: chuyển (transfer) 3 repo sang org `xanuicam` → đổi CNAME `ttpvhcc` sang `xanuicam.github.io` +
      xác minh tên miền ở org (chống chiếm tên miền con) → nối lại tích hợp deploy của `quansu-xanuicam`/`ubnd-ap-an-hoa` → sửa
      CODEOWNERS/dependabot/FUNDING của `xanuicam/ubnd` → 👤 đổi đăng nhập Render/Cloudflare/Supabase/Upstash/Sentry/Resend nếu đang
      "Sign in with GitHub" bằng tài khoản này → chờ ≥ 14 ngày đo không còn gì gọi tới → mới xoá.
- [ ] `tsudev-tsudev`: KHÔNG xoá (giữ tên, 0 hoạt động, không làm loãng uy tín). Xét chỉ khi mọi bản app đã cài hết URL cũ (0.6 bước 5).
- [ ] `tsumind-tsudev`: không xoá cho tới khi có chỗ thay (mục 5).

## 4. Bài học rút ra

- Trước khi xoá một tài khoản GitHub: liệt kê repo sở hữu, Pages + CNAME, thành viên org, tham chiếu trong CODEOWNERS/dependabot/
  FUNDING, đăng nhập OAuth nền tảng, fork làm nguồn PR. Tên miền con trỏ `*.github.io` của tài khoản bị xoá là lỗ chiếm tên miền.
- Uy tín cá nhân đến từ email tác giả commit và PR/review của chính tài khoản - không cần gộp repo hay xoá tài khoản để có.

## 5. Phương án và lý do (XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| **A. Giữ `tsumind-tsudev` làm tài khoản máy (bot), mọi commit ghi tác giả `nguyentrangtinhsu`; `nguyentrangtinhsu` tự mở PR quan trọng nếu muốn huy hiệu PR** | đóng góp dồn về cá nhân ngay; giữ tách quyền máy/người (ADR-0004/0005); không gãy gì | còn một tài khoản bot (không hiện trên hồ sơ cá nhân) | phiên UBND (khuyến nghị) |
| B. Chỉ còn `nguyentrangtinhsu`, máy dùng token của nó | đúng một tài khoản | token toàn quyền của người chủ nằm trên máy agent; mất người duyệt độc lập (GitHub không cho tự duyệt PR mình mở); phải chuyển fork winget, quyền org | chủ dự án |

## 6. Tiêu chí xong

- Chính sách chốt + ADR cập nhật; email tác giả máy đổi; danh sách việc trước khi xoá từng tài khoản đã đủ dấu `[x]`.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
