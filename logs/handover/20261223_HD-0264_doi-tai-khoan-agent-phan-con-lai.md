# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Đổi tài khoản agent `tsumind-tsudev` thành `tsumind-dev` trên toàn hệ

> **Mã mới (ADR-0017)**: HD-0264 - thay mã trùng `HD-0251` (trên GitHub là phiếu gỡ GitHub ủng hộ). `STATE.md` của tsufiles nhắc HD-0251 về đổi tài khoản là nói phiếu này.
>
> **Cùng việc với HD-0249**: phiếu nằm trên máy DELL, chưa commit tới 25/12/2026. Nhiều mục đã xong ở `v13.126.1` tới `v13.127.0`; nội dung dưới giữ nguyên lúc viết (23/12/2026).
> Chỉ dùng phiếu này để đối chiếu phần HD-0249 chưa nêu: `sumy-wedding`, `tsucwico` (trang chính sách ký mã), các repo có ít tệp ở cuối bước 4, và bước 5 (dịch vụ ngoài).
> Đo 25/12/2026: máy DELL vẫn có nhãn `gh` là `tsumind-tsudev`, chưa có nhãn `tsumind-dev`; hook ghi GitHub của máy cũng đòi nhãn cũ.

- **Mã phiếu**: HD-0264
- **Từ**: tsufiles (phiên `Phase URL1 tiếp tục`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 20:00 23/12/2026
- **Trạng thái**: ĐANG XỬ LÝ - bước 1-3 xong ở máy `TSUMIND-DEV`, bước 4 xong (rà 25/12/2026: mã chỉ còn danh sách nhận diện tên cũ, trừ `tsumind` `scripts/bi-mat-nang-ban-ke.sh`). Còn: laptop DELL
  đổi nhãn `gh`, `qlld` (phiên UBND), 👤 siết cài đặt tổ chức giữ tên `tsumind-tsudev`
- **Ưu tiên / hạn**: cao - mọi phiên trên máy đang bị chặn ghi GitHub cho tới khi xong bước 1
- **AKB**: SES-20261223-1859-716c (tsufiles)

## 1. Bối cảnh

Chủ dự án xác nhận trực tiếp ngày 23/12/2026: đã đổi tài khoản GitHub `tsumind-tsudev` thành `tsumind-dev`, cả hai tên đều là của chủ dự án. Chủ dự án yêu cầu phiên điều phối
lập và hoàn thiện kế hoạch cập nhật để không phát sinh lỗi hay xung đột ở các dự án.

Trạng thái đo được sau khi đổi:

| Tên | Hiện là gì | ID |
| --- | --- | --- |
| `tsumind-dev` | tài khoản agent (tài khoản cũ, đổi login khoảng 19:41 ngày 23/12); vẫn là admin `tsumind-org` | 291851597 (không đổi) |
| `tsumind-tsudev` | **tổ chức** mới tạo 19:43 để giữ tên cũ; thành viên duy nhất nhìn thấy là `tsumind-dev`, vai trò admin; chưa có repo công khai | 372738657 |

Vì tên cũ nay là một tổ chức, `@tsumind-tsudev` trong CODEOWNERS, danh sách người duyệt hay lời mời không còn chỉ tới tài khoản agent.

## 2. Việc / đề xuất cụ thể

Thứ tự có chủ đích: mở lại máy trước, sửa công cụ chung, rồi mới tới từng repo. Đây là đề xuất, phiên điều phối chốt.

### Bước 1 - Mở lại máy (làm ngay)

- [ ] `~/.local/share/tsumind/tai-khoan-may.tsv`: cột `login` của dòng agent đổi thành `tsumind-dev`, giữ `nhan_gh` là `tsumind-tsudev` cho tới bước 3. Script chỉ so cột `login`, nên một dòng này đủ để
  `kiem-tai-khoan-may.sh` đạt lại (cần chạy để xác nhận).
- [ ] Thêm dòng ghi chú rằng `tsumind-tsudev` là tổ chức giữ tên, không phải tài khoản.
- [ ] Kiểm `duyet-pr.py`, `duyet-moi-truong.py`: mã nguồn trong bộ quy ước ghi cứng `TAI_KHOAN_AGENT = "tsumind-tsudev"`. PR mới mang tác giả `tsumind-dev` nên nhiều khả năng bị từ chối. Bản cài ở máy mình
  không đọc (hook chặn), phiên điều phối đối chiếu.

### Bước 2 - Bộ quy ước (một PR, làn C)

- [ ] Script và hook ghi cứng tên: `scripts/agent-hooks/duyet-pr.py:57`, `scripts/agent-hooks/duyet-moi-truong.py:46`, `scripts/ci-cho.sh:46`, `scripts/dat-versions-env.sh:39`,
  `scripts/hang-doi-phe-duyet.mjs:43`, `scripts/cap-quyen-agent-may.py`, `scripts/b11/b11-ci.sh`, `scripts/b11/b11-pr.sh`, kèm các test tương ứng.
- [ ] Danh sách nhận diện chủ GitHub của hệ: **thêm** `tsumind-dev`, **giữ** tên cũ: `scripts/check-lien-ket-github.py:62`, `scripts/quet-lien-ket-web.py:29`. Thiếu bước này thì liên kết tới
  `github.com/tsumind-dev/...` lọt cổng (ADR-0046).
- [ ] Mẫu: `templates/claude-permissions.json` (51 dòng), `templates/tai-khoan-may.tsv`, `templates/cloud/README.md`.
- [ ] Tài liệu còn hiệu lực: `AGENTS.md`, `AGENT_PROTOCOL.md` (9 dòng), `SECURITY_BASELINE.md`, `API_ACCESS.md`, `CERTIFICATION.md`, `PRODUCT_POLICY.md`, `MACHINE_REBUILD.md`. CHANGELOG, phiếu cũ và nội dung ADR
  cũ là lịch sử, không sửa; ghi quyết định bằng một ADR mới hoặc mục đính chính ở ADR-0005 và ADR-0032.
- [ ] Đề xuất: mỗi script lấy tên agent từ `tai-khoan-may.tsv` (dòng `vai_tro=agent`) thay vì ghi cứng, và so bằng ID khi được. Lần đổi tên sau chỉ sửa một tệp.
- [ ] Phát hành bản mới để repo con đồng bộ (`.standards/` của hầu hết repo có 16-29 tệp nhắc tên cũ; không sửa tay ở repo con).

### Bước 3 - Máy và quyền (👤 chủ dự án)

- [ ] 👤 Đăng nhập lại `gh` để có nhãn `tsumind-dev`, đặt làm tài khoản active. Giữ nhãn cũ cho tới khi bước 2 và 4 xong, vì nhiều script gọi `gh auth token --user tsumind-tsudev`.
- [ ] 👤 Cập nhật quyền trong cấu hình Claude theo mẫu mới (`ap-mau-quyen.py --ghi`), gồm cả luật cấm tạo repo dưới `tsumind-tsudev/*`.
- [ ] 👤 Tệp `~/.claude/CLAUDE.md`: thay tên ở các dòng về tài khoản admin org và người duyệt.

### Bước 4 - Từng repo (phiếu con, mỗi repo tự sửa)

- [ ] **`xanuicam/qlld` - gấp**: `.github/CODEOWNERS` ghi `* @tsumind-tsudev`, GitHub đã báo `Unknown owner`. Nếu ruleset bắt duyệt code owner thì cần kiểm xem PR còn gộp đúng quy trình không.
  Còn `tools/android/phat-hanh-apk.sh`, `tools/trien-khai/kiem.sh`, `tools/trien-khai/nap-secret.sh`. Repo thuộc UBND, làm theo quy trình của hệ đó.
- [ ] **`sumy-wedding`**: repo nay là `tsumind-dev/sumy-wedding`. Đổi `git remote` ở hai bản `~/projects/sumy-wedding`, `~/projects/wedding-sumy`; kiểm liên kết Git của Vercel còn deploy; sửa `AGENTS.md`, tài liệu.
- [ ] `tsumind`: `packages/ui/src/lib/ecosystem.ts:661`, `scripts/eco-contributors.js:60`, `scripts/bi-mat-nang-ban-ke.sh`, `scripts/cho-ci.sh`, chú thích `ky-tuyen-bo.yml`.
- [ ] `lotus-share`: `website/scripts/ban-quyen-github.mjs:34`, `scripts/tao-khoa-updater.sh:23`, `ban-quyen.yml`, `allowlist-legacy.txt`, `AGENTS.md`.
- [ ] `tsuscan`, `app-lich`: `scripts/tao-khoa-updater.sh`, `scripts/tao-keystore-android.sh` (biến `TAI_KHOAN`), `AGENTS.md`.
- [ ] `tsucwico`: `docs/CODE-SIGNING-POLICY.md:19-21` là trang chính sách ký mã công khai, liên kết hồ sơ nay dẫn tới tổ chức giữ tên.
- [ ] `tsufiles`: `website/scripts/tac-gia.mjs:21` (thiếu tên mới thì chủ dự án bị đếm là người đóng góp ngoài), `website/src/lib/noi-dung.ts:67`, `website/scripts/check-dist.mjs:15`, `docs/GOVERNANCE.md`,
  `AGENTS.md`. Phiên tsufiles tự làm sau bước 1.
- [ ] Rà nốt repo có 1-7 tệp nhắc tên cũ: `sound-db`, `tsuguard`, `tsutramon`, `tsuswico`, `tsutmylink`, `ubnd`, `tsumind-org/.github`. Tài liệu lịch sử giữ nguyên.

### Bước 5 - Dịch vụ ngoài và giữ tên

- [ ] Kiểm từng nơi đăng nhập bằng GitHub: Vercel, Render, Cloudflare, Supabase, Neon, bestpractices.dev, SignPath, Claude GitHub App. Thường gắn theo ID nên vẫn chạy, nhưng chưa kiểm.
- [ ] Environment có người duyệt là tài khoản agent (vd. `production` của `tsumind`): xác nhận người duyệt nay hiện `tsumind-dev`.
- [ ] Đưa `tsumind-tsudev` vào danh sách tên **bất khả xâm phạm**: KHÔNG tạo, fork hay chuyển repo nào vào tổ chức này, nhất là `sumy-wedding`, `winget-pkgs`, `LINK`, `app-la-ban`. Repo trùng tên làm mất chuyển hướng
  của URL cũ. Không xoá tổ chức, vì khi đó người khác có thể lấy tên.
- [ ] 👤 Tổ chức giữ tên: bật yêu cầu 2FA, tắt quyền tạo repo của thành viên, không cài app nào.

## 3. Bằng chứng

Đo 23/12/2026, chỉ đọc:

```text
users/tsumind-dev      id=291851597
users/tsumind-tsudev   type=Organization id=372738657 tạo 2026-12-23T12:43:50Z
kiem-tai-khoan-may: LỖI: 'tsumind-dev' không có trong danh sách tài khoản máy
repos/xanuicam/qlld/codeowners/errors: .github/CODEOWNERS:1 Unknown owner
repos/tsumind-tsudev/sumy-wedding -> tsumind-dev/sumy-wedding (chuyển hướng còn chạy)
microsoft/winget-pkgs#507801: open, tác giả tsumind-dev
```

Lệnh rà lại: `git grep -nF "tsumind-tsudev" origin/HEAD -- ':!logs' ':!.standards'` ở từng repo trong `~/projects`.

Đang bị ảnh hưởng: tsufiles có nhánh `docs/dong-phase-url1` chưa đẩy, AKB của phiên chưa đồng bộ.

## 4. Bài học rút ra

- Đổi login GitHub giữ nguyên ID và quyền, nhưng mọi chỗ so theo tên gãy ngay. Nên so theo ID, hoặc đọc tên từ một tệp duy nhất.
- Đổi tên rồi giữ tên cũ ngay là đúng: tên cũ không rơi vào tay người khác. Nhưng tổ chức giữ tên không thay được tài khoản trong CODEOWNERS.
- Lần sau: thêm tên mới vào danh sách tài khoản máy và bộ công cụ TRƯỚC, đổi tên SAU, để các phiên đang chạy không bị chặn giữa chừng.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Chuyển tiếp: nhận tên mới ngay, giữ nhãn `gh` cũ, sửa dần theo 5 bước | Mở lại máy bằng một dòng; script cũ vẫn chạy | Một thời gian có hai tên | tsufiles (đề xuất) |
| B. Thay hết một lượt | Gọn | Mọi repo dừng tới khi xong; dễ sót | - |
| C. Đổi login về tên cũ | Không phải sửa mã | Phải xoá tổ chức giữ tên; trái ý chủ dự án | - |

## 6. Tiêu chí xong

- `kiem-tai-khoan-may.sh` thoát 0 với `tsumind-dev`; tạo, duyệt và gộp được một PR thử bằng công cụ chuẩn.
- `codeowners/errors` rỗng ở mọi repo; lệnh rà ở mục 3 chỉ còn lịch sử và danh sách nhận diện có chủ đích.
- `tsumind-tsudev` có trong danh sách tên bất khả xâm phạm.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
