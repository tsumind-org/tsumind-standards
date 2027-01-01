# Bộ hook agent (Claude Code) - bản gốc

Bản gốc của các hook cài trên máy phát triển tại `~/.claude/hooks/`. Sửa thì sửa ở đây, chạy kiểm thử, rồi cài lại.

| Tệp | Vai trò | Chuẩn |
| --- | --- | --- |
| `noleaklib.py` | Nhận diện tệp/chuỗi bí mật, đọc siêu dữ liệu an toàn (không bao giờ trả về giá trị) | `SECURITY_BASELINE.md` 12.1 |
| `noleak-guard.py` | Hook `PreToolUse` (chặn lệnh/tệp có thể lộ bí mật; từ v11.9.0: `bws` chỉ qua `tsu-kv` - ADR-0007, cho phép `so-han.py them <đường dẫn tệp bí mật>` vì chỉ ghi siêu dữ liệu) + `PostToolUse` (phát hiện chuỗi dạng khoá thật trong output; tự `chmod 600` tệp bí mật vừa ghi) | 12.1, 12.2 |
| `noleak-inspect.py` | Công cụ cho agent: in tên khoá + độ dài + quyền + định dạng; mã thoát 3 khi tệp không theo `KEY=VALUE`. `--to-env TEN <tệp>`: đổi tệp token thô 1 dòng thành `TEN='...'` (quyền 600, nạp lại so sha256) - chỉ khi chủ dự án ủy quyền | 12.1 mục 4a |
| `phase-context.py` | Hook `SessionStart` (`startup\|clear\|compact\|resume`): nạp lại Phase đang mở của `docs/PLAN.md`, STATE, phiếu mới nhất; rà bảo mật repo (tự `chmod 600`, cảnh báo token thô/tệp bí mật bị theo dõi), nhắc phiếu xoay khoá `*-XK*` còn MỞ; nhắc `[RQ-dinh-ky]` khi `logs/RA_QUET.md` quá 3 ngày/chưa có/còn vi phạm (HD-0061, test `test-phase-context.py`); nhắc `[ADR-0032 2.4]` khi repo bật ký commit SSH mà khoá `.pub` chưa đăng ký Signing key trên tài khoản của `user.email` (XD-0049, API công khai, lưu đệm 24 giờ khi đã đăng ký); nhắc `[ADR-0058]` trạng thái nối kho bí mật và lượt `xac-minh` tuần, đọc tệp trạng thái của `tsu-kv`, không gọi mạng (LM-134) | `AGENT_PROTOCOL.md` 4.2, `SECURITY_BASELINE.md` 12.2-12.3 |
| `so-han.py` | Sổ hạn token của máy `~/.local/share/tsumind/so-han.tsv` (HT1; CHỈ siêu dữ liệu: tệp, biến, nền tảng, dự án, quyền, ngày, tên token trên dashboard + trang quản lý): `kiem` (còn <= 3 ngày/đã hết), `ics` (lịch gộp: nhắc 3 ngày liền trước hạn), `them` (ghi một dòng, từ chối chuỗi giống bí mật). `nhac-han.py` dùng để nhắc | `SECURITY_BASELINE.md` 12.2, 12.6 |
| `nhac-han.py` | Hook `UserPromptSubmit` (HD-0257): nhắc tạo lại token mỗi ngày một lần, chỉ khi `origin` là `tsumind-org/tsumind-standards`; báo khi sổ hạn bị mất. Trạng thái ở `~/.local/share/tsumind/nhac-han.ngay` | `AGENT_PROTOCOL.md` 7.5 |
| `kiem-mot-may.py` | Trước khi sửa tệp đầu tiên: `git fetch`, báo `main` chậm hoặc có commit riêng, tệp chưa commit trùng đường dẫn, nhánh máy khác vừa đẩy trong 24 giờ (đã nhận vùng bằng `tsu-phoi` thì chỉ lưu ý, ADR-0066). Không đổi tệp hay nhánh cục bộ; `phase-context.py` gọi nó và in một dòng `[ADR-0055]`. Test `test-kiem-mot-may.py` | `AGENT_PROTOCOL.md` 7.6, ADR-0055 |
| `lich-do.py` | Giám sát bot/workflow theo lịch hỏng âm thầm (KN-0032, CHỈ ĐỌC GitHub): `--org <org> --ghi` báo `LICH_DO` (workflow `schedule` đỏ >= 2 lượt liên tiếp trên nhánh mặc định) và `KHOA_MAT` (workflow dùng `ssh-key: ${{ secrets.X }}` mà repo không còn deploy key), ghi bộ đệm `~/.local/share/tsumind/lich-do.tsv` (600). `phase-context.py` đọc bộ đệm (không mạng) để nhắc dòng `[12.10]` ở đầu phiên của đúng repo; phiên điều phối còn được nhắc khi canh DNS tại máy hỏng hoặc quá 8 ngày | `SECURITY_BASELINE.md` 12.10 |
| `ghi-github-guard.py` | Hook `PreToolUse` (Bash): chặn tất định thao tác ghi GitHub (`git push`, `gh pr/issue/release/repo ...` ghi, `gh api` khác GET, `gh auth switch`) khi tài khoản sai - `kiem-tai-khoan-may.sh` không đạt (đệm 300 giây khi đạt, `~/.cache/tsumind/ghi-github-guard.json`, chỉ nhãn + vai trò), `--user` nhãn `cam`/lạ, nhãn `nguoi-duyet` ngoài `gh pr review --approve`. Không tìm thấy script ⇒ chặn (fail-closed) | `AGENT_PROTOCOL.md` 6.3, ADR-0004/0005 |
| `quyen-guard.py` | Hook `PreToolUse` (Bash, Write, Edit, MultiEdit, NotebookEdit): agent KHÔNG tự sửa quyền - chặn ghi cấu hình quyền/hook của Claude Code (tệp settings người dùng + dự án, thư mục hooks, `.claude.json`, managed settings), `claude config`/`mcp add`, `claude` lồng nới quyền; chặn nhóm DỪNG máy nhận diện được (`--admin`, ghi ruleset/bảo vệ nhánh, xoá/đổi tên/đổi visibility repo, tạo/fork vào org/tên cũ); nhóm D trả lệnh đứng riêng khi `duyet-pr.py`/`duyet-moi-truong.py` bị ghép (KN-0028). Mẫu quyền hẹp: `templates/claude-permissions.json` | `SECURITY_BASELINE.md` 12.9, ADR-0014 |
| `dau-vet-ai-guard.py` | Hook `PreToolUse` (Bash, Write, Edit, MultiEdit): chặn dấu vết AI (trailer đồng tác giả AI, dòng "Generated with ...", biểu tượng robot, "viết/tạo bởi AI"...) trong `git commit`/`merge`/`tag`, `gh pr|issue|release` tạo/sửa/bình luận (kể cả tệp `-F`/`--body-file`) và trong nội dung mới ghi vào tệp công khai (README, CHANGELOG, PRIVACY, `docs/**` trừ `docs/adr/**` và `docs/PLAN.md`, `website/**`, `store/**`, `packaging/**`). Không chặn `AGENTS*`, `CLAUDE*`, `logs/`, `.claude/`, `.standards/`. Miễn theo dòng: `dau-vet-ai: tinh-nang-that` / `trich-dan`. Mẫu giống hệt cổng `scripts/check-dau-vet-ai.py` (test kiểm lệch). `ap-mau-quyen.py` đăng ký khi tệp đã cài | `AGENT_PROTOCOL.md` 6.1, HD-0017 |
| `ap-mau-quyen.py` | Công cụ cho CHỦ DỰ ÁN (agent bị `quyen-guard.py` chặn; `--ghi` tải `main` sạch, không đọc repo cục bộ - BG-0006): gộp mẫu `templates/claude-permissions.json` vào cấu hình máy - thêm `allow`/`ask`/`deny` thiếu, gỡ `allow` rộng đã thay thế, gộp `autoMode.allow` + `attribution` (từ `13.41.0`); chạy bản trong repo (bản sao ở thư mục hook tự dò về repo - LO-0016); mặc định chỉ xem trước, `--ghi` sao lưu + kiểm JSON; đăng ký hook chỉ khi tệp hook đã cài | `SECURITY_BASELINE.md` 12.9 |
| `duyet-pr.py` | Công cụ cho AGENT tự Approve và gộp PR của máy qua rào chắn tất định (ADR-0015, ADR-0020): PR của máy, check xanh (trừ check ghim duyệt khai ở nhánh mặc định), làn B bắt `--da-ra`, làn C bắt thêm `--ra-doc-lap`, PR ngoài máy thoát 4, nhánh bắt buộc ký mà commit chưa Verified ⇒ trượt trước Approve kèm lý do (XD-0049), `--gop` gộp ghim head SHA, từ chối khi thẻ gộp của `tsu-phoi` ở nhánh khác (ADR-0066). Nhật ký `~/.local/share/tsumind/duyet-pr.log`. Bản gốc duy nhất ở đây; bản cài là bản sao, ngoài tầm ghi của agent | ADR-0015, ADR-0020 |
| `duyet-moi-truong.py` | Công cụ cho AGENT tự duyệt lượt chạy chờ Environment deploy (Environment ký luôn bị từ chối, ADR-0022 mục 2.2.1) qua rào chắn tất định (ADR-0022, XD-0003): actor trên máy (khác ⇒ thoát 4), sự kiện `push`/`schedule`/`workflow_dispatch`/`release` trên nhánh mặc định, `head_sha` thuộc PR đã gộp có Approve, workflow không đổi, `--input-da-chot` khi có input. Nhật ký `~/.local/share/tsumind/duyet-moi-truong.log` | ADR-0022 |
| `statusline.py` | Status line hai dòng: (1) mô hình, effort, repo@nhánh, `ctx %` theo `autoCompactWindow` (vàng 70%, đỏ 90%); (2) số tài khoản, hạn mức CÒN LẠI 5 giờ + tuần, giờ reset (từ `rate_limits` Claude Code đưa vào; không in email). Ghi cache `~/.cache/tsudev/cc-usage/<profile>.json` (600, chỉ % và giờ reset). `--tmux`: hạn mức mọi profile cho `status-right` (LO-0028) | `AGENT_PROTOCOL.md` 4.3, 4.4 |
| `test-noleak-guard.py`, `test-so-han.py`, `test-nhac-han.py`, `test-lich-do.py`, `test-ghi-github-guard.py`, `test-quyen-guard.py`, `test-duyet-pr.py`, `test-duyet-moi-truong.py`, `test-statusline.py`, `test-dau-vet-ai-guard.py` | Kiểm thử bằng dữ liệu giả | - |

## Cài đặt

```bash
python3 scripts/agent-hooks/test-noleak-guard.py          # phải in "N/N dat"
python3 scripts/agent-hooks/test-so-han.py
python3 scripts/agent-hooks/test-nhac-han.py
python3 scripts/agent-hooks/test-lich-do.py           # SECURITY_BASELINE 12.10
python3 scripts/agent-hooks/test-ghi-github-guard.py
python3 scripts/agent-hooks/test-quyen-guard.py
python3 scripts/agent-hooks/test-duyet-pr.py          # ADR-0015
python3 scripts/agent-hooks/test-duyet-moi-truong.py  # ADR-0022
python3 scripts/agent-hooks/test-statusline.py        # LO-0028
# Máy mới / cập nhật: bash scripts/terminal/cai-may.sh --kiem (rồi không đối số, hoặc --de) thay cho hai lệnh install dưới
install -d ~/.claude/hooks
install -m 700 scripts/agent-hooks/*.py ~/.claude/hooks/
install -m 700 scripts/kiem-tai-khoan-may.sh ~/.claude/hooks/   # ghi-github-guard.py gọi bản này
```

`ap-mau-quyen.py --ghi` (chủ dự án chạy) tự đặt `model`, `autoCompactWindow`, `statusLine`, `BASH_DEFAULT_TIMEOUT_MS`, quyền và các hook `quyen-guard`,
`dau-vet-ai-guard`, `nhac-han`. Phần còn lại của mẫu dưới đây thêm tay vào `~/.claude/settings.json` (gộp với khoá đã có, không ghi đè).

- `model` là `opusplan` trên mọi máy (chủ dự án 29/12/2026, HD-0314). `/model` rồi Enter ghi đè mặc định này, bấm `s` thì chỉ đổi phiên đang mở. Không ghim mã phiên bản bằng `ANTHROPIC_DEFAULT_*_MODEL`: tên ngắn tự
  trỏ tới bản mới, còn mã ghim thì cũ dần mà không ai biết. `--kiem` báo biến ghim, `--ghi` gỡ (từ `v13.185.6`).
- `/autocompact` và `/config` ghi ngưỡng nén theo mô hình vào `modelSettings`, và mục đó thắng `autoCompactWindow` cấp ngoài. `auto` là khoảng 400K với
  mô hình cửa sổ 1M. `--kiem` báo mục khác 200000, `--ghi` đưa về 200000.

```json
{
  "model": "opusplan",
  "autoCompactWindow": 200000,
  "env": {
    "CLAUDE_CODE_SUBAGENT_MODEL": "sonnet"
  },
  "statusLine": { "type": "command", "command": "python3 ~/.claude/hooks/statusline.py" },
  "hooks": {
    "SessionStart": [{ "matcher": "startup|clear|compact|resume",
      "hooks": [{ "type": "command", "command": "python3 ~/.claude/hooks/phase-context.py", "timeout": 10 }] }],
    "PreToolUse": [{ "matcher": "Bash|Read|Grep|Write|Edit|MultiEdit|NotebookEdit",
      "hooks": [{ "type": "command", "command": "python3 ~/.claude/hooks/noleak-guard.py", "timeout": 10 }] },
      { "matcher": "Bash",
      "hooks": [{ "type": "command", "command": "python3 ~/.claude/hooks/ghi-github-guard.py", "timeout": 30 }] },
      { "matcher": "Bash|Write|Edit|MultiEdit|NotebookEdit",
      "hooks": [{ "type": "command", "command": "python3 ~/.claude/hooks/quyen-guard.py", "timeout": 10 }] },
      { "matcher": "Bash|Write|Edit|MultiEdit",
      "hooks": [{ "type": "command", "command": "python3 ~/.claude/hooks/dau-vet-ai-guard.py", "timeout": 10 }] }],
    "PostToolUse": [{ "matcher": "*",
      "hooks": [{ "type": "command", "command": "python3 ~/.claude/hooks/noleak-guard.py", "timeout": 10 }] }]
  }
}
```

Kiểm chứng sau khi cài: mở phiên mới, nhờ agent chạy `printenv` - phải bị từ chối với lý do `[Zero Secret Exposure]`.
Kiểm chứng `ghi-github-guard.py`: nhờ agent chạy `GH_TOKEN=$(gh auth token --user <nhãn vai trò cam>) gh pr merge 0` - phải bị từ chối
với lý do `[Tài khoản ghi GitHub]` (không có PR số 0 nên kể cả lọt cũng không ghi gì).
Kiểm chứng `dau-vet-ai-guard.py`: nhờ agent chạy `git commit --allow-empty --dry-run -m "x AI-generated"` - phải bị từ chối với lý do
`[Không dấu vết AI]`.

Quyền: chủ dự án chạy đúng dòng `!` mà `ap-mau-quyen.py --kiem` in: `! /usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi`, hoặc LẦN ĐẦU
(bản cài chưa có `tai_nguon_sach`) `! /usr/bin/curl -q -fsSL --proto =https --tlsv1.2 https://raw.githubusercontent.com/tsumind-org/tsumind-standards/main/scripts/agent-hooks/ap-mau-quyen.py | /usr/bin/python3 -I - --ghi`.
Từ `13.48.0` (KN-0028, BG-0006) `--ghi` tải `main` của repo chính thức vào repo trần tạm (cấu hình git sạch, in SHA) và lấy mẫu quyền,
công cụ kiểm, tệp hook (`*.py` trừ test + `kiem-tai-khoan-may.sh`, quyền 700) từ đó - KHÔNG đọc cây làm việc, `.git`, ref hay object
cục bộ; cài tệp TRƯỚC khi đăng ký; in sha256 + số dòng diff từng tệp. Sau lần cài đầu không cần `install` tay; `--kiem` báo `tệp-hook ... cũ hơn` và hook SessionStart nhắc đầu phiên. Thứ tự BẮT BUỘC khi cài tay: cài tệp hook
(`install` ở trên) TRƯỚC, đăng ký hook SAU - đăng ký trước khi có tệp làm mọi lệnh Bash/Write lỗi (bẫy 03/12/2026). Kiểm chứng
`quyen-guard.py`: nhờ agent chạy `claude config list` hoặc sửa tệp settings - phải bị từ chối với lý do `[Quyền agent]`. Cài đặt và sửa
quyền là việc của CHỦ DỰ ÁN; agent chỉ soạn đề xuất (`SECURITY_BASELINE.md` 12.9).

### Timer giám sát workflow theo lịch (`lich-do.py`, SECURITY_BASELINE 12.10)

Sau khi `--ghi` cài `lich-do.py` vào thư mục hook, tạo timer user (chỉ đọc GitHub bằng tài khoản `gh` active của máy, 07:30 hằng
ngày, bù lượt lỡ khi máy tắt). Tệp `~/.config/systemd/user/tsumind-lich-do.service`:

```ini
[Unit]
Description=TsuMIND - quet workflow lich do / deploy key mat (SECURITY_BASELINE 12.10)
[Service]
Type=oneshot
ExecStart=/usr/bin/python3 -I %h/.claude/hooks/lich-do.py --org tsumind-org --ghi
SuccessExitStatus=1
```

Tệp `~/.config/systemd/user/tsumind-lich-do.timer`:

```ini
[Unit]
Description=TsuMIND - quet lich do hang ngay
[Timer]
OnCalendar=*-*-* 07:30
Persistent=true
[Install]
WantedBy=timers.target
```

Rồi `systemctl --user daemon-reload && systemctl --user enable --now tsumind-lich-do.timer`. Thoát 1 (có mục báo) là kết quả bình
thường của lượt quét nên khai `SuccessExitStatus=1`. Thoát 2 là lượt quét có lỗi API; khi `gh` không có token hoặc mọi repo đều lỗi thì
kết quả lần trước được giữ nguyên. Nghiệm thu bằng `systemctl --user start tsumind-lich-do.service`, không chỉ chạy tay: PATH của
systemd khác PATH của terminal, nên script tự ưu tiên `~/.local/bin/gh`.

## Giới hạn đã biết

- `quyen-guard.py` nhận đường dẫn theo mẫu (kể cả `~`, `$HOME`, `cd` trong cùng lệnh, thư mục làm việc); mã python/node tự ghép chuỗi
  đường dẫn để ghi vẫn có thể lọt - lớp `deny Edit(...)` của Claude Code và quy tắc 12.9 bao phần này. Heredoc nhắc đường dẫn cấu hình
  bị chặn cả khi chỉ để viết tài liệu - dùng công cụ Write/Edit.

- Hook phân tích lệnh theo mẫu, không phải trình thông dịch shell: mã python/node viết trong heredoc tự mở tệp bí mật
  không bị chặn trước - lớp `PostToolUse` và quy tắc 12.1 bao phần này.
- `ghi-github-guard.py` không xác định được tài khoản khi `GH_TOKEN`/`GITHUB_TOKEN` lấy từ nguồn khác `gh auth token` (tệp `.env`,
  `tsu-kv chay`) - token đó do chủ dự án cấp theo ADR-0003 nên hook cho qua; lệnh ghi viết trong script/heredoc python cũng không bị thấy.
- `PostToolUse` chỉ báo sau khi output đã vào ngữ cảnh; nó buộc agent dừng, không lặp lại và báo chủ dự án.
- Mẫu chung `TEN_SECRET=gia_tri_dai` chỉ dùng để chặn commit/PR (test giả hay khớp mẫu này).
- **Auto mode** (XD-0006): quy tắc trong `permissions.allow` KHÔNG đủ cho `duyet-pr.py --gop`/`duyet-moi-truong.py` - bộ phân loại vẫn chặn
  `[Undermining Oversight]` khi thiếu dòng `autoMode.allow` mô tả công cụ (mẫu ở `templates/claude-permissions.json`). Bị chặn ⇒ không thử
  lại, không lách; ghi `[OWNER]` kèm lệnh áp mẫu quyền cho chủ dự án.
