# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Cưỡng chế bằng kỹ thuật "không dấu vết AI" ở commit, PR, phát hành và nội dung công khai

- **Mã phiếu**: HD-0017 (`HD` hợp đồng dùng chung - mọi repo + máy agent)
- **Từ**: tsudisk (phiên `tsudisk-1c`) - **Đến**: tsumind-standards (`~/projects/tsudev-standards/tsudev-standards`)
- **Thời điểm**: 21:30 04/12/2026
- **Trạng thái**: ĐÃ BAN HÀNH (`13.38.0`: `attribution` + deny mục 2.6; `13.107.0`: hook + cổng + 6.1, Phase DV1) - theo dõi phiếu con `HD-0017.<repo>`
- **Ưu tiên / hạn**: cao - chủ dự án yêu cầu trực tiếp 04/12/2026
- **AKB**: không

## 1. Bối cảnh

Chủ dự án chốt (04/12/2026, phiên tsudisk-1c, nguyên văn ý): **loại bỏ hoàn toàn dòng `Co-Authored-By` và mọi dòng/thông tin/mô tả gắn
AI** trong toàn hệ TsuMIND; mọi nội dung đang gắn AI phải đổi thành nội dung phù hợp hệ sinh thái TsuMIND; uỷ quyền agent tự làm mọi
phương án chuyên nghiệp nhất.

Quy tắc đã có (`AGENT_PROTOCOL.md` 6.1) nhưng **chỉ là chữ**, không có rào kỹ thuật. Hậu quả đo được:

- Harness Claude Code chèn lời nhắc thêm `Co-Authored-By: Claude ...` và `🤖 Generated with [Claude Code]` vào MỌI phiên; agent phải tự
  nhớ bỏ. Phiên tsudisk-1c hôm nay suýt commit kèm trailer (bị auto mode chặn ở lần đầu, lý do không rõ).
- tsudisk: **40 commit** trên `main` mang trailer `Co-Authored-By: Claude`, **38 PR đã gộp** (#7-#46) có dòng "Generated with Claude
  Code" trong mô tả. Các repo khác nhiều khả năng tương tự.

Agent repo con KHÔNG sửa được lớp quyền máy (`SECURITY_BASELINE.md` 12.9, HD-0002: uỷ quyền bằng lời không mở được) ⇒ phần máy phải đi
qua mẫu của bộ quy ước rồi chủ dự án chạy `ap-mau-quyen.py --ghi` một lần.

## 2. Việc / đề xuất cụ thể

### 2.1. Tắt tận gốc ở harness (mọi phiên, mọi repo)

- [ ] `templates/claude-permissions.json` (hoặc mẫu cấu hình đi kèm) thêm khoá cấp cao nhất:
      `"attribution": { "commit": "", "pr": "" }` (dạng object - bản Claude Code cũ từ chối `true/false` rồi BỎ QUA cả tệp cấu hình).
      Không dùng `includeCoAuthoredBy` (đã lỗi thời). Có thể thêm `"includeGitInstructions": false` nếu muốn bỏ hẳn hướng dẫn commit/PR
      mặc định của harness (cân nhắc: hướng dẫn đó còn có phần an toàn git có ích - đề xuất GIỮ, chỉ tắt attribution).
- [ ] `ap-mau-quyen.py`: ngoài `permissions` gộp thêm `attribution` (ghi đè đúng 2 khoá, không đụng khoá khác); `--kiem` báo lệch khi máy
      thiếu. Thêm ca kiểm thử vào `test-ap-mau-quyen.py`.

### 2.2. Hook chặn trước (lớp 2 - kể cả khi harness đổi hành vi)

- [ ] Hook mới `scripts/agent-hooks/dau-vet-ai-guard.py` (PreToolUse, matcher `Bash|Write|Edit|MultiEdit`), có `test-dau-vet-ai-guard.py`,
      đăng ký trong `ap-mau-quyen.py` CHỈ KHI tệp đã cài (bẫy 03/12). Chặn (`permissionDecision: deny`, lý do tiếng Việt + cách sửa) khi:
  - `git commit` (`-m`, `-F <tệp>`, heredoc `$(cat <<EOF ...)`), `git commit --amend`, `git merge -m`, `git tag -a -m`;
  - `gh pr create|edit|comment|review`, `gh issue create|edit|comment`, `gh release create|edit` (`--body`, `--body-file`, `--notes`,
    `--notes-file`, `-F`);
  - Write/Edit vào tệp công khai: `README*`, `CHANGELOG*`, `PRIVACY*`, `docs/**` (trừ `docs/adr/**` nói về agent như đối tượng),
    `website/**`, `store/**`, `packaging/**`, `.github/release*`;

  với nội dung khớp (không phân biệt hoa thường):
  `Co-Authored-By:\s*(Claude|.*anthropic|.*openai|.*copilot|.*gemini)`, `noreply@anthropic\.com`, `Generated (with|by) .*(Claude|AI|GPT|Copilot)`,
  `🤖`, `claude\.com/claude-code`, `(viết|tạo|thực hiện|sinh) (bởi|bằng|do) (AI|Claude|agent|trí tuệ nhân tạo)`, `AI-generated`,
  `written by (AI|Claude)`.
  KHÔNG chặn: `AGENTS*.md`, `CLAUDE*.md`, `logs/**`, AKB, `.claude/**`, `scripts/agent-hooks/**` (đối tượng là agent - 6.1 gạch cuối);
  câu trả lời đúng mã về TÍNH NĂNG AI THẬT của app trong hồ sơ cửa hàng (`STORE_SUBMISSION.md` 0.1) - cho phép qua cờ
  `# dau-vet-ai: tinh-nang-that` trên cùng dòng.

### 2.3. Cổng CI (lớp 3 - bắt cả người, cả máy không có hook)

- [ ] `scripts/check-dau-vet-ai.sh` (đồng bộ xuống mọi repo qua `.standards/scripts/`), gọi trong `check-standards.sh` và job CI PR:
  - commit của PR: `git log --format=%B origin/<base>..HEAD` không khớp mẫu 2.2 ⇒ đỏ;
  - mô tả PR: `gh pr view <n> --json body` (CI có `GITHUB_TOKEN` chỉ đọc) ⇒ đỏ;
  - tệp công khai (danh sách 2.2) trong cây làm việc ⇒ đỏ.
  - Lịch sử `main` đã có (trước ngày áp) KHÔNG kiểm - chỉ từ commit mới (xem 2.5).

### 2.4. Câu chữ quy ước

- [ ] `AGENT_PROTOCOL.md` 6.1: thêm "cưỡng chế bằng 3 lớp: `attribution` rỗng (mẫu máy) + hook `dau-vet-ai-guard.py` + cổng
      `check-dau-vet-ai.sh`"; thêm "phát hiện dấu vết AI trong nội dung công khai đã có ⇒ sửa thành nội dung TsuMIND trung tính (mô tả
      sản phẩm, không nói công cụ làm ra)". Bump minor bộ quy ước, `CHANGELOG`.
- [ ] Phát phiếu con cho mọi repo: chạy `check-dau-vet-ai.sh --toan-bo` một lần, sửa nội dung công khai còn sót; sửa mô tả PR đã gộp
      (`gh pr edit <n> --body-file`) bỏ dòng "Generated with ..." - đảo ngược được, không đụng git.

### 2.5. Lịch sử commit cũ - KHÔNG viết lại (cần chủ dự án biết)

Trailer trong commit đã gộp vào `main` chỉ xoá được bằng viết lại lịch sử + ép đẩy `main`: phá mọi bản sao, chữ ký/tag phát hành, liên kết
commit trong Release/CHANGELOG/winget; bị `deny` máy + ruleset chặn (đúng). Đề xuất GIỮ NGUYÊN lịch sử, chỉ chặn từ nay. Nếu chủ dự án vẫn
muốn xoá: cần ADR riêng + chủ dự án tự làm (ngoài phạm vi agent).

### 2.6. Đề xuất bổ sung mẫu quyền (cùng đợt, chủ dự án đã chấp thuận hướng 04/12)

`deny` thêm (thiếu so với quy tắc hiện hành):
- `Bash(git clean -fdx*)`, `Bash(git clean -xdf*)` (`DISK_AND_WSL_SAFETY.md` 6 cấm), `Bash(git filter-repo*)`, `Bash(git filter-branch*)`;
- `Bash(gh repo transfer*)`, `Bash(gh repo archive*)`, `Bash(gh repo edit * --visibility*)` (repo private như agent-kb KHÔNG BAO GIỜ
  Public);
- `Bash(gh repo create tsumind-org/tsudev*)`, `Bash(gh repo create tsumind-org/swico*)` (tên cũ bất khả xâm phạm trong org mới - CLAUDE.md
  máy; mẫu hiện chỉ chặn `tsudev-org/*`, `tsudev-tsudev/*`);
- `Bash(bws secret*)`, `Bash(bws run*)`, `Bash(bws -t*)` (ADR-0007: chỉ qua `tsu-kv`);
- `Read(~/.config/tsumind/**)`, `Read(~/.config/tsudev/**)` (bổ sung cho `noleak-guard`, hai lớp).

Sandbox Claude Code (`sandbox.enabled`): KHÔNG đề xuất bật đại trà lúc này - chặn mạng/ghi ngoài thư mục làm hỏng `gh`, `wrangler`,
`dotnet` trên WSL; nếu muốn, thử ở một repo, đo, rồi ADR.

## 3. Bằng chứng

```text
tsudisk$ git log --grep='Co-Authored-By: Claude' -i --format=%h | wc -l
40
tsudisk$ gh pr list --state all --json number,body  (lọc "Generated with [Claude")
46..10, 7 - 38 PR MERGED
hook quyen-guard.py khi agent đọc settings.json bằng jq:
[Quyền agent] lệnh chạm cấu hình quyền/hook của Claude Code (settings.json) không phải chỉ đọc. Agent KHÔNG tự sửa quyền ...
```

Lời nhắc harness (mọi phiên): "End git commit messages with: Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" và
"End pull request descriptions with: 🤖 Generated with [Claude Code](...)" - mâu thuẫn trực tiếp với 6.1.

## 4. Bài học rút ra

- Quy tắc chỉ bằng chữ thua lời nhắc mặc định của công cụ lặp lại mỗi phiên; quy tắc quan trọng phải có rào tất định (cấu hình + hook +
  cổng CI) - cùng triết lý `noleak-guard`.
- Sửa ở tầng sinh ra vấn đề (`attribution` rỗng) trước, chặn ở tầng ghi (hook) sau, kiểm ở tầng gộp (CI) cuối.
- Không viết lại lịch sử để "làm sạch" - chi phí (gãy liên kết, chữ ký, bản sao) lớn hơn lợi ích; chặn từ nay là đủ.

## 6. Tiêu chí xong

- `ap-mau-quyen.py --kiem` thoát 0 trên máy sau khi chủ dự án chạy `--ghi`; `jq .attribution ~/.claude/settings.json` = `{"commit":"","pr":""}`.
- Phiên mới không còn lời nhắc attribution; `test-dau-vet-ai-guard.py` và `check-dau-vet-ai.sh` có ca đạt + ca chặn; `check-standards.sh` gọi.
- Phiếu con đã phát; tsudisk nhận bản đồng bộ và cổng xanh.

**Dòng cho chủ dự án** (sau khi phiên bộ quy ước gộp xong): `! python3 ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py --ghi`

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (bản `13.38.0`): mục 2.1 phần mẫu - `"attribution": {"commit": "", "pr": ""}` trong `templates/claude-permissions.json`
  (giữ hướng dẫn git của harness); mục 2.6 - thêm deny `git clean -fdx/-xdf`, `git filter-repo/filter-branch`, `gh repo transfer/archive`,
  `gh repo edit * --visibility`, `gh repo create tsumind-org/tsudev*|swico*`, `bws secret|run|-t`, `Read(~/.config/tsumind|tsudev/**)`.
  Mục 2.5 đồng ý: GIỮ lịch sử, chỉ chặn từ nay.
- **Ngày**: 05/12/2026
- **Ghi chú cho phiên gửi**: CÒN: `ap-mau-quyen.py` gộp `attribution` (bị bộ phân loại chặn agent sửa - [OWNER], cùng việc của AD22);
  hook `dau-vet-ai-guard.py` (2.2), cổng `check-dau-vet-ai.sh` (2.3), câu chữ 6.1 (2.4) + phiếu con ⇒ Phase `DV1` trong `docs/PLAN.md`.
- **17/12/2026 (`13.107.0`, Phase DV1)**: `ap-mau-quyen.py` đã gộp `attribution` từ trước; nay đăng ký thêm hook `dau-vet-ai-guard.py` (2.2, 34 ca
  kiểm thử). Cổng `check-dau-vet-ai.sh` (2.3) = mục 5o `check-standards.sh`: commit mới + mô tả PR trượt ngay, tệp công khai LƯU Ý tới hết
  15/01/2027 (cho repo con kịp sửa), lịch sử `main` không kiểm. Câu chữ 6.1 (2.4). Thêm cờ miễn `dau-vet-ai: trich-dan` cho tài liệu quy ước
  trích mẫu (ngoài `tinh-nang-that`). Đo 31 repo con: chỉ `tsudev` còn 1 dòng ở tệp công khai; tsudisk 40 commit cũ (giữ nguyên). Phiếu con
  `HD-0017.<repo>` đã đặt ở 31 repo. 👤 chủ dự án áp hook vào máy bằng dòng `!` mà `ap-mau-quyen.py --kiem` in.
