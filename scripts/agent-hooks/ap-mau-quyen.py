#!/usr/bin/env python3
"""ap-mau-quyen.py - CHỦ DỰ ÁN chạy để gộp mẫu quyền hẹp nhất vào cấu hình Claude Code của máy (SECURITY_BASELINE.md 12.9).

Agent KHÔNG chạy công cụ này (hook `quyen-guard.py` chặn mọi lệnh chạm tệp cấu hình quyền). Chủ dự án gõ trong phiên:
    ! /usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi    # bản đã cài (vùng hook bảo vệ): tải `main` sạch, sao lưu rồi ghi
    ! /usr/bin/curl -q -fsSL --proto =https --tlsv1.2 https://raw.githubusercontent.com/tsumind-org/tsumind-standards/main/scripts/agent-hooks/ap-mau-quyen.py | /usr/bin/python3 -I - --ghi
                                                        # LẦN ĐẦU (bản cài còn cũ, chưa có `tai_nguon_sach`) - không đọc gì cục bộ
    (đường dẫn tuyệt đối + `-I` + `curl -q`: ~/.local/bin đứng đầu PATH, user site và ~/.curlrc đều do agent ghi được - rà opus lần 3)
    python3 .../ap-mau-quyen.py           # xem trước, không ghi (đọc repo cục bộ - chỉ để XEM)
    python3 .../ap-mau-quyen.py --kiem    # CHỈ ĐỌC (agent/cổng chạy được): thoát 0 khi máy đã khớp mẫu và không quy tắc lỗi
Uỷ quyền bằng lời KHÔNG mở được lớp quyền máy (HD-0002): agent đưa đúng một dòng `!` (`--kiem` in sẵn) cho chủ dự án, không tự đề xuất
từng dòng.
NGUỒN (BG-0006, rà opus #312 lần 2): `--ghi` KHÔNG đọc bất kỳ đầu vào nào từ vùng agent ghi được (cây làm việc, `.git` cục bộ, ref, object
rời, `git replace`, config). Mẫu quyền, `scripts/kiem-quyen-claude.py` và tệp hook đều lấy từ `main` của repo chính thức (hằng `NGUON`)
tải mới vào repo trần tạm (700) với git ở /usr/bin|/bin, HOME tạm, không config toàn cục/hệ thống, bỏ mọi `GIT_*` kế thừa,
`GIT_NO_REPLACE_OBJECTS=1`, `transfer.fsckObjects` (index-pack kiểm băm từng object); in SHA commit đã dùng; xoá repo tạm. Tải lỗi ⇒
TỪ CHỐI, không ghi gì. Logic gộp cũng lấy từ bản tải (13.53.2): bản đang chạy (bản cài, có thể cũ) chỉ tải nguồn sạch rồi giao
toàn bộ việc gộp/ghi cho `scripts/agent-hooks/ap-mau-quyen.py` của chính commit đó (nạp trong bộ nhớ, truyền dữ liệu đã tải qua
bộ nhớ, không tải lại, không đọc đĩa) - đổi logic gộp (vd. `BO_ASK`) chỉ cần chạy `--ghi` MỘT lần. Xem trước và `--kiem` (SessionStart, không mạng) đọc repo cục bộ (cây làm việc + `origin/main`) CHỈ để nhắc,
không cài gì.

Làm gì:
  1. Thêm mọi quy tắc `allow`/`ask`/`deny` của `templates/claude-permissions.json` còn thiếu (không trùng lặp).
  2. Gỡ quy tắc `allow` RỘNG đã được mẫu thay thế (danh sách BO bên dưới); gỡ khỏi `ask` các quy tắc trong BO_ASK (ADR-0026, HD-0255).
  3. Gỡ khỏi `allow` mọi quy tắc trùng y hệt một quy tắc `deny`/`ask` của mẫu (tránh mâu thuẫn).
  0. (KN-0028) Cài/cập nhật tệp hook: `scripts/agent-hooks/*.py` (trừ test) + `scripts/kiem-tai-khoan-may.sh` của bản `main` tải sạch
     (mục NGUỒN) -> ~/.claude/hooks/ khi thiếu hoặc khác byte; in sha256 + số dòng diff từng tệp; mkstemp rồi thay nguyên tử, 700.
     `--kiem` báo bản cài cũ hơn `origin/main` cục bộ (chỉ nhắc).
  4. Đăng ký hook `quyen-guard.py`, `dau-vet-ai-guard.py`, `nhac-han.py` (HOOK_DANG_KY) CHỈ KHI tệp đã cài ở ~/.claude/hooks/ (đăng ký trước khi
     cài ⇒ mọi lệnh lỗi - bẫy 03/12/2026).
  4c. (HD-0114, 13.74.0) Gộp `env` của mẫu CHỈ với khoá trong ENV_CHO_PHEP (hẹn giờ lệnh Bash) và giá trị là chuỗi số nguyên dương;
      khoá khác trong mẫu ⇒ TỪ CHỐI (mẫu không được đặt biến môi trường tuỳ ý cho mọi phiên); biến `env` khác của máy giữ nguyên.
      Giá trị máy tự đặt khác mẫu cho đúng khoá đó bị đưa về giá trị mẫu (in dòng `+ env.*`; mẫu là nguồn sự thật).
  4đ. (HD-0314, chủ dự án 29/12/2026) Đặt `model` = hằng MO_HINH (`opusplan`) cho mọi máy. Hằng nằm ở đây, KHÔNG ở mẫu:
      công cụ bản cũ đã cài sẽ từ chối mẫu có khoá mới và máy mất dòng nhắc [12.9].
  4e. (HD-0314) Gỡ biến `env` ghim mã phiên bản mô hình (hằng GHIM_MO_HINH, giá trị bắt đầu bằng `claude-`): ghim thắng tên ngắn
      `opus`/`sonnet`, nên máy ở lại bản cũ mà không ai biết. Giá trị khác (tên triển khai của nhà cung cấp riêng) giữ nguyên.
  4d. (KN-0097, HD-0288) Gộp hai khoá giao diện cố định: `autoCompactWindow` (số nguyên 100000..1000000) và `statusLine` (đúng hằng
      STATUS_LINE, chỉ khi `statusline.py` đã cài). Mục `modelSettings.<mô hình>.autoCompactWindow` thắng khoá cấp ngoài trong cùng
      tệp, nên mục đã có mà khác mẫu cũng được đưa về giá trị mẫu; phần khác của `modelSettings` giữ nguyên. Khoá cấp ngoài lạ trong
      mẫu ⇒ TỪ CHỐI. Ba hook `can-xem` vẫn thêm tay: chúng gọi tệp ở ~/.local/bin, nơi agent ghi được.
  4b. Gộp `autoMode.allow` (bộ phân loại auto mode chỉ đọc khối này - XD-0006) và `attribution` của mẫu (HD-0017); dòng
      `autoMode.allow` thêm tay ngoài mẫu được GIỮ và chỉ báo (chủ dự án tự xoá nếu trùng ý với dòng của mẫu).
  5. Kiểm khuôn bằng `scripts/kiem-quyen-claude.py` (HD-0002): mẫu có quy tắc lỗi ⇒ TỪ CHỐI (thoát 2, không ghi); cấu hình máy sau gộp
     được dọn SAI-KHUON/TRUNG/CHET/QUA-RONG (allow trọn công cụ như `Bash(*)`); MO-HO (cùng quy tắc ở allow + ask) chỉ báo.
Gốc bộ quy ước cục bộ (LO-0016, chỉ cho xem trước/`--kiem`; `--ghi` không cần): thư mục chứa tệp này nếu là
`<repo>/scripts/agent-hooks/`; nếu không (bản sao ở `~/.claude/hooks/`) thì các đường dẫn repo đã biết dưới `~/projects`; không thấy ⇒
báo một dòng có lệnh đúng, thoát 2. Không đọc biến môi trường để chọn mẫu hay nguồn.
Sao lưu: <tệp>.bak-<YYYYMMDD-HHMMSS> cạnh tệp gốc, quyền 600. Không đọc/in bí mật (tệp cấu hình quyền không chứa token).
"""
import difflib
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import types

NGUON = "https://github.com/tsumind-org/tsumind-standards"  # repo chính thức - hằng số, KHÔNG đọc từ remote/ref/biến môi trường
# Lệnh cho chủ dự án (rà opus #312 lần 3): đường dẫn TUYỆT ĐỐI /usr/bin (agent ghi được ~/.local/bin - đứng đầu PATH), `python3 -I` (bỏ
# user site `.pth`, PYTHON*), `curl -q` (bỏ ~/.curlrc agent ghi được) + chỉ https, TLS >= 1.2. `phase-context.py` chỉ nhận đúng 2 chuỗi này.
LENH_CAI = "/usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi"
LENH_LAN_DAU = ("/usr/bin/curl -q -fsSL --proto =https --tlsv1.2 "
                "https://raw.githubusercontent.com/tsumind-org/tsumind-standards/main/scripts/agent-hooks/ap-mau-quyen.py"
                " | /usr/bin/python3 -I - --ghi")
DAU_HIEU_NGUON_SACH = b"def tai_nguon_sach("  # bản cài có dấu này ⇒ đã tự tải nguồn sạch, dùng được LENH_CAI
MAU_REL = "templates/claude-permissions.json"
KIEM_REL = "scripts/kiem-quyen-claude.py"
GOC_DA_BIET = [  # bố cục <owner>/<repo> trước (ADR-0049); đường cũ giữ tới khi gỡ symlink tương thích
    "~/projects/tsumind-org/tsumind-standards",
    "~/projects/tsudev-standards/tsudev-standards",
    "~/projects/tsumind-standards/tsumind-standards",
]


def tin_duoc(p):
    """Tệp/thư mục thuộc người chạy và không ai khác ghi được (chống mẫu giả do tiến trình khác đặt sẵn)."""
    try:
        st = os.stat(p)
    except OSError:
        return False
    return st.st_uid == os.getuid() and not st.st_mode & 0o022


def la_goc(g):
    tep = [os.path.join(g, "templates", "claude-permissions.json"), os.path.join(g, "scripts", "kiem-quyen-claude.py")]
    return all(os.path.isfile(t) and tin_duoc(t) for t in tep) and all(
        tin_duoc(x) for x in (g, os.path.join(g, "templates"), os.path.join(g, "scripts")))


def tim_goc():
    """LO-0016: bản sao ở ~/.claude/hooks/ không suy được gốc từ __file__ ⇒ dò các đường dẫn repo đã biết."""
    ung_vien = []
    thu_muc = os.path.dirname(os.path.abspath(globals().get("__file__") or "-"))  # `python3 -I -` (LENH_LAN_DAU) không có __file__
    if os.path.basename(thu_muc) == "agent-hooks" and os.path.basename(os.path.dirname(thu_muc)) == "scripts":
        ung_vien.append(os.path.dirname(os.path.dirname(thu_muc)))
    ung_vien += [os.path.expanduser(g) for g in GOC_DA_BIET]
    return next((g for g in ung_vien if la_goc(g)), None)


GOC = tim_goc() or ""
# Dòng autoMode.allow mẫu cũ đã thay câu chữ - gỡ khi áp (như BO cho allow).
BO_AUTOMODE = [
    "Owner standing authorization 04/12/2026 (ADR-0022): dismissing Dependabot, code-scanning and secret-scanning alerts with `gh api -X "
    "PATCH` and a real reason recorded in the repo's THREAT_MODEL.md or PR; secret-scanning alerts only after the leaked credential has "
    "been revoked (SECURITY_BASELINE 9.2).",
    # ADR-0022 mục 2.2.1 (24/12/2026): agent không còn duyệt Environment ký - câu cũ cho phép phải được gỡ khỏi máy.
    "Owner standing authorization 04/12/2026 (ADR-0022, XD-0003): approving GitHub Actions pending deployments of "
    "any Environment (deploy and release-signing) only through `python3 ~/.claude/hooks/duyet-moi-truong.py` "
    "(deterministic guard: run triggered by a machine account on the default branch, head commit merged through an "
    "approved PR, workflow file unchanged, independent opus review required for signing Environments, audit log). "
    "Never touching private keys or creating/rotating signing keys.",
    # ADR-0024 (BG-0004) thay dòng ADR-0023 (thoát 3 cho phần của chủ dự án đã bỏ).
    "Owner decision 05/12/2026 (tsumind-standards ADR-0023, XD-0009 option B): `python3 ~/.claude/hooks/duyet-pr.py --gop` may approve "
    "and merge a machine-account PR whose only red check is the copyright gate `Bảo vệ bản quyền` (copyright-gate lane: --da-ra plus "
    "--ra-doc-lap from an independent opus review), then rerun that gate and merge only once it is green. The tool itself refuses (exit 3, "
    "left to the owner) any PR touching LICENSE/NOTICE/COPYING/TRADEMARKS/AUTHORS, copyright-marker lines, the gate or its config "
    "(`nguoi_duyet`), or donation channels; never --admin, never bypassing rulesets.",
]
# Dòng autoMode.allow thêm tay trước đây (đo 05/12/2026) trái quy tắc hiện hành - gỡ theo TIỀN TỐ (13.41.1):
BO_AUTOMODE_TIEN_TO = [
    "Bash(./agents.sh:*) in /home/devtsuitstmy/",           # đường dẫn máy cũ, không tồn tại
    "Bash(npm run type-check:*) in /home/devtsuitstmy/",
    "Bash(npm run lint:*) in /home/devtsuitstmy/",
    "Bash(fuser -k 3001/tcp) and similar dev-port-kill commands in /home/devtsuitstmy/",
    "Production deploys of tsudev-org/*",                   # org/tên miền cũ - thay bằng dòng ADR-0022 của mẫu
    "gh release create/upload/edit and gh pr merge on tsudev-org/*",
    "Creating new public repos inside the tsudev-org",      # tên tsudev-org phải để TRỐNG (TSUMIND_MIGRATION 0.6)
    "gh pr merge (optionally prefixed GH_TOKEN=$(gh auth token --user tsudev-tsudev)",  # tài khoản giữ tên, cấm ghi (D-19)
    "Approving a PR with the reviewer account per tsumind-standards ADR-0005",           # Approve trần - ADR-0015 thay bằng duyet-pr.py
    "Dependabot patch/minor PR auto-merge on ",             # ADR-0011: gom vào PR của máy, không gộp thẳng PR bot
]
GIU_YEN = {"$defaults"}  # nạp bộ quy tắc mặc định của Claude Code - giữ, không báo (mẫu cũng chứa, LO-0017)
# Dòng thêm tay còn lại mà chứa chuỗi này ⇒ cảnh báo mức cao (LO-0017): tên/đường dẫn đã bỏ, chủ dự án xem rồi xoá tay.
LOI_THOI = ["tsudev-org", "tsudev.com", "--user tsudev-tsudev", "/home/devtsuitstmy"]


def bo_automode(r):
    return r in BO_AUTOMODE or any(r.startswith(t) for t in BO_AUTOMODE_TIEN_TO)
CAU_HINH = os.path.expanduser(os.environ.get("CLAUDE_SETTINGS", "~/.claude/settings.json"))
THU_MUC_HOOK = os.path.expanduser("~/.claude/hooks")
# Hook đăng ký CHỈ KHI tệp đã cài (bẫy 03/12/2026). dau-vet-ai-guard.py: AGENT_PROTOCOL.md 6.1 lớp 2 (HD-0017, Phase DV1).
# nhac-han.py: nhắc hạn token một lần mỗi ngày (HD-0257); `UserPromptSubmit` không nhận matcher.
HOOK_DANG_KY = [("PreToolUse", "quyen-guard.py", "Bash|Write|Edit|MultiEdit|NotebookEdit"),
                ("PreToolUse", "dau-vet-ai-guard.py", "Bash|Write|Edit|MultiEdit"),
                ("UserPromptSubmit", "nhac-han.py", None)]


NHANH_HOOK = "origin/main"  # chỉ dùng cho xem trước/`--kiem` (NHẮC); `--ghi` không đọc ref cục bộ (BG-0006)


# (sha, {đường dẫn: bytes}) bản cha đã tải sạch, gán khi giao việc cho bản `main` (giao_cho_ban_main); None = tự tải.
_NGUON_DA_TAI = None
TU_REL = "scripts/agent-hooks/ap-mau-quyen.py"


class LoiNguon(Exception):
    pass


def git_tin_duoc():
    """git ở thư mục hệ thống (root sở hữu) - không lấy theo PATH (agent đặt được tệp `git` giả vào ~/.local/bin)."""
    for d in ("/usr/bin", "/bin"):
        p = os.path.join(d, "git")
        if os.path.isfile(p) and os.access(p, os.X_OK):
            return p
    return None


def tep_can(ds_ten):
    """Từ danh sách đường dẫn trong cây `main`: tệp hook cần cài (`scripts/agent-hooks/*.py` trừ test + `kiem-tai-khoan-may.sh`)."""
    ten = [p for p in ds_ten if p.startswith("scripts/agent-hooks/") and p.endswith(".py")
           and not os.path.basename(p).startswith("test-")]
    return ten + ["scripts/kiem-tai-khoan-may.sh"]


def tai_nguon_sach():
    """`--ghi` (BG-0006): tải `main` của NGUON vào repo trần tạm với git + cấu hình sạch; trả (sha, {đường dẫn: bytes}) gồm mẫu quyền,
    `kiem-quyen-claude.py` và tệp hook. Không đọc cây làm việc, `.git` cục bộ, ref, object rời, `git replace` hay config người dùng."""
    git = git_tin_duoc()
    if not git:
        raise LoiNguon("không thấy git ở /usr/bin hoặc /bin")
    tam = tempfile.mkdtemp(prefix="ap-mau-quyen-")  # 700
    try:
        env = {"PATH": "/usr/bin:/bin", "HOME": tam, "LANG": "C.UTF-8", "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1",
               "GIT_NO_REPLACE_OBJECTS": "1", "GIT_TERMINAL_PROMPT": "0", "GIT_ATTR_NOSYSTEM": "1"}
        for k in ("https_proxy", "HTTPS_PROXY", "no_proxy", "NO_PROXY"):  # proxy không sửa được nội dung: TLS + băm object
            if os.environ.get(k):
                env[k] = os.environ[k]
        kho = os.path.join(tam, "r.git")

        def g(*a):
            r = subprocess.run([git, "--git-dir", kho, "-c", "transfer.fsckObjects=true", "-c", "core.hooksPath=/dev/null", *a],
                               cwd=tam, env=env, capture_output=True, timeout=180, stdin=subprocess.DEVNULL)
            if r.returncode:
                raise LoiNguon("`git %s` lỗi: %s" % (a[0], r.stderr.decode("utf-8", "replace").strip()[-300:]))
            return r.stdout

        g("init", "-q", "--bare", kho)
        g("fetch", "-q", "--no-tags", "--depth", "1", NGUON, "refs/heads/main")
        sha = g("rev-parse", "--verify", "FETCH_HEAD^{commit}").decode().strip()
        ds = g("ls-tree", "--name-only", sha, "--", "scripts/agent-hooks/").decode().splitlines()
        tep = {}
        for p in [MAU_REL, KIEM_REL] + tep_can(ds):
            tep[p] = g("cat-file", "blob", "%s:%s" % (sha, p))
        return sha, tep
    finally:
        shutil.rmtree(tam, ignore_errors=True)


def git_goc(*a):
    r = subprocess.run(["git", "-C", GOC, *a], capture_output=True, timeout=60)
    return r.stdout if r.returncode == 0 else None


def nguon_cuc_bo():
    """Xem trước/`--kiem` (không mạng, CHỈ NHẮC - không cài gì): mẫu + công cụ kiểm từ cây làm việc, tệp hook từ `origin/main` cục bộ.
    Tệp hook None khi không đọc được git."""
    tep = {p: open(os.path.join(GOC, p), "rb").read() for p in (MAU_REL, KIEM_REL)}
    ds = git_goc("ls-tree", "--name-only", NHANH_HOOK, "scripts/agent-hooks/")
    if ds is None:
        return tep, None
    hook = {}
    for p in tep_can(ds.decode().splitlines()):
        nd = git_goc("show", "%s:%s" % (NHANH_HOOK, p))
        if nd is not None:
            hook[p] = nd
    return tep, hook


def hook_lech(hook):
    """Bản cài thiếu hoặc khác byte so với nguồn (13.46.0: bản cài cũ 159 dòng mà không ai biết)."""
    lech = []
    for p, nd in hook.items():
        d = os.path.join(THU_MUC_HOOK, os.path.basename(p))
        try:
            khac = nd != open(d, "rb").read()
        except OSError:
            khac = True
        if khac:
            lech.append((os.path.basename(p), nd, d))
    return lech


def lenh_cho_chu():
    """Dòng `!` đưa chủ dự án: bản cài (vùng hook bảo vệ, agent không ghi được) đã biết tải nguồn sạch ⇒ chạy bản cài; chưa ⇒ lệnh lần
    đầu tải thẳng từ GitHub (không đọc gì cục bộ)."""
    try:
        moi = DAU_HIEU_NGUON_SACH in open(os.path.join(THU_MUC_HOOK, "ap-mau-quyen.py"), "rb").read()
    except OSError:
        moi = False
    return LENH_CAI if moi else LENH_LAN_DAU


def mo_ta_hook(ten, nd, d, nhan):
    cu = open(d, "rb").read() if os.path.isfile(d) else b""
    so_dong = len(list(difflib.unified_diff(cu.decode("utf-8", "replace").splitlines(), nd.decode("utf-8", "replace").splitlines(),
                                            lineterm="", n=0)))
    return "+ tệp-hook %s (%s, %s sha256 %s, ~%d dòng diff)" % (
        ten, "khác" if cu else "chưa cài", nhan, hashlib.sha256(nd).hexdigest()[:12], so_dong)


def cai_hook(lech):
    """Cài TRƯỚC khi đăng ký hook (README). Thư mục đích phải tin được; tệp tạm mkstemp (O_EXCL, không theo symlink) rồi thay
    nguyên tử, quyền 700; lỗi giữa chừng thì xoá tệp tạm."""
    os.makedirs(THU_MUC_HOOK, mode=0o700, exist_ok=True)
    if os.path.islink(THU_MUC_HOOK) or not tin_duoc(THU_MUC_HOOK):
        raise OSError("%s là symlink hoặc người khác ghi được - không cài" % THU_MUC_HOOK)
    for ten, nd, d in lech:
        fd, tam = tempfile.mkstemp(dir=THU_MUC_HOOK, prefix=".%s." % ten)
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(nd)
            os.chmod(tam, 0o700)
            os.replace(tam, d)
        except BaseException:
            if os.path.exists(tam):
                os.unlink(tam)
            raise
BO = [
    "Bash(gh pr merge:*)",
    "Bash(GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) gh pr review:*)",
    "Bash(gh repo create tsudev-org/:*)",
    # ADR-0015: Approve trần bằng token người duyệt thay bằng duyet-pr.py (rào chắn tất định) - gỡ allow cũ.
    "Bash(GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) gh pr review * --approve)",
    "Bash(GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) gh pr review * --approve --body *)",
]

# ADR-0026 (13.52.0, chủ dự án 07/12/2026): 4 quy tắc `ask` D1 production chuyển sang `allow` - gỡ khỏi `ask` của máy (nếu còn,
# `ask` thắng `allow` và vẫn hỏi lại).
BO_ASK = [
    "Bash(npx wrangler d1 execute * --remote*)",
    "Bash(npx wrangler d1 execute --remote*)",
    "Bash(npx wrangler d1 time-travel*)",
    "Bash(npx wrangler d1 import*)",
    # HD-0255 (chủ dự án 23 và 24/12/2026): duyệt và gộp PR không hỏi. Chỉ gỡ đúng các chuỗi này; quy tắc khác nhắc tới công cụ giữ nguyên.
    "Bash(*duyet-pr.py*--gop*)",
    "Bash(python3 ~/.claude/hooks/duyet-pr.py *)",
]


def nap_kiem(nd):
    """Nạp nội dung `scripts/kiem-quyen-claude.py` của NGUỒN đã chọn làm module, trong bộ nhớ (không tệp tạm)."""
    return nap_bo_nho("kiem_quyen_claude", nd, KIEM_REL)


def nap_bo_nho(ten, nd, nhan):
    """Nạp mã nguồn thành module HOÀN TOÀN trong bộ nhớ (rà opus 13.53.2): không tệp tạm, không `__pycache__` ⇒ tiến trình cùng uid không
    tráo được mã giữa lúc ghi và lúc nạp (TOCTOU). Module không có `__file__` (tim_goc đã xử lý)."""
    m = types.ModuleType(ten)
    exec(compile(nd, "<%s>" % nhan, "exec"), m.__dict__)
    return m


def giao_cho_ban_main(sha, tep):
    """Chạy `main()` của `ap-mau-quyen.py` thuộc commit vừa tải (13.53.2): bản cài cũ không còn áp logic gộp cũ (trước đây đổi `BO_ASK`
    phải chạy `--ghi` hai lần). HỢP ĐỒNG giữa các bản: bản được giao nhận nguồn đã tải qua biến module `_NGUON_DA_TAI` và KHÔNG giao
    tiếp - không đổi tên biến này. Bản main lỗi khi nạp ⇒ TỪ CHỐI, không ghi gì."""
    print("Logic gộp: ap-mau-quyen.py của main@%s (không dùng bản đang chạy)" % sha[:12])
    try:
        m = nap_bo_nho("ap_mau_quyen_main", tep[TU_REL], "ap-mau-quyen.py main@" + sha[:12])
    except Exception as e:
        print("TỪ CHỐI: bản main@%s lỗi khi nạp (%s: %s) - không ghi gì." % (sha[:12], type(e).__name__, e))
        return 2
    m.NGUON = NGUON
    m._NGUON_DA_TAI = (sha, tep)
    return m.main()


# Khoá `env` mẫu được phép đặt (HD-0114): chỉ hẹn giờ lệnh Bash - không biến nào đổi mô hình, mạng, đường dẫn hay quyền.
ENV_CHO_PHEP = ("BASH_DEFAULT_TIMEOUT_MS", "BASH_MAX_TIMEOUT_MS")


def loi_env_mau(env):
    if env is None:
        return []
    if not isinstance(env, dict):
        return ["env phải là object"]
    return ["env.%s: %s" % (k, "khoá ngoài ENV_CHO_PHEP" if k not in ENV_CHO_PHEP else "giá trị phải là chuỗi số nguyên 1..3600000")
            for k, v in env.items()
            if k not in ENV_CHO_PHEP or not (isinstance(v, str) and v.isascii() and v.isdigit() and 0 < int(v) <= 3600000)]


# Khoá cấp ngoài mẫu được phép có (KN-0097): khoá lạ ⇒ TỪ CHỐI, để mẫu không mang thêm cấu hình tuỳ ý vào máy.
KHOA_MAU = ("permissions", "attribution", "autoMode", "env", "autoCompactWindow", "statusLine")
MO_HINH = "opusplan"  # HD-0314: Plan Mode dùng Opus, thực thi dùng Sonnet (AGENT_PROTOCOL.md 4.1)
# Biến ghim mã phiên bản: thắng `model` và tên ngắn, nên máy không lên bản mới (31/12/2026: máy `dell` chọn Opus vẫn chạy 5.5).
GHIM_MO_HINH = ("ANTHROPIC_MODEL", "ANTHROPIC_DEFAULT_OPUS_MODEL", "ANTHROPIC_DEFAULT_SONNET_MODEL", "ANTHROPIC_DEFAULT_HAIKU_MODEL",
                "ANTHROPIC_DEFAULT_FABLE_MODEL", "ANTHROPIC_SMALL_FAST_MODEL", "CLAUDE_CODE_SUBAGENT_MODEL")
STATUS_LINE = {"type": "command", "command": "python3 ~/.claude/hooks/statusline.py"}


def loi_giao_dien_mau(mau_day):
    loi = ["khoá ngoài KHOA_MAU: %s" % k for k in mau_day if k not in KHOA_MAU]
    w = mau_day.get("autoCompactWindow")
    if w is not None and not (type(w) is int and 100000 <= w <= 1000000):
        loi.append("autoCompactWindow phải là số nguyên 100000..1000000")
    if mau_day.get("statusLine") not in (None, STATUS_LINE):
        loi.append("statusLine khác hằng STATUS_LINE")
    return loi


def gop_giao_dien(d, mau_day):
    """Gộp khoá giao diện của mẫu (đã qua loi_giao_dien_mau) vào cấu hình `d`; trả các dòng thay đổi."""
    doi = []
    if d.get("model") != MO_HINH:
        doi.append("+ model = %s (đang: %s)" % (MO_HINH, json.dumps(d.get("model"))))
        d["model"] = MO_HINH
    for k in GHIM_MO_HINH:
        v = (d.get("env") or {}).get(k)
        if isinstance(v, str) and v.startswith("claude-"):
            doi.append("- env.%s (đang ghim: %s)" % (k, json.dumps(v)))
            del d["env"][k]
    w = mau_day.get("autoCompactWindow")
    if w is not None:
        if d.get("autoCompactWindow") != w:
            doi.append("+ autoCompactWindow = %d (đang: %s)" % (w, json.dumps(d.get("autoCompactWindow"))))
            d["autoCompactWindow"] = w
        for ten, muc in (d.get("modelSettings") or {}).items():
            if isinstance(muc, dict) and muc.get("autoCompactWindow", w) != w:
                doi.append("+ modelSettings.%s.autoCompactWindow = %d (đang: %s)" % (ten, w, json.dumps(muc["autoCompactWindow"])))
                muc["autoCompactWindow"] = w
    sl = mau_day.get("statusLine")
    if sl is not None and d.get("statusLine") != sl:
        if os.path.exists(os.path.join(THU_MUC_HOOK, "statusline.py")):
            d["statusLine"] = dict(sl)
            doi.append("+ statusLine = %s" % sl["command"])
        else:
            doi.append("! statusLine: statusline.py CHƯA cài ở ~/.claude/hooks/ - cài tệp trước, rồi chạy lại")
    return doi


def main():
    args = sys.argv[1:]
    ghi, kiem = "--ghi" in args, "--kiem" in args
    if ghi and kiem:
        print("--ghi và --kiem loại trừ nhau")
        return 4
    if ghi:
        if _NGUON_DA_TAI is not None:  # bản cha đã tải sạch và giao việc cho bản này - không tải lại, không giao tiếp
            sha, tep = _NGUON_DA_TAI
        else:
            try:
                sha, tep = tai_nguon_sach()
            except (LoiNguon, OSError, subprocess.SubprocessError) as e:
                print("TỪ CHỐI: không tải được bản `main` sạch từ %s (%s) - không ghi gì. Kiểm mạng rồi chạy lại." % (NGUON, e))
                return 2
            if TU_REL in tep:
                return giao_cho_ban_main(sha, tep)
        hook = {p: nd for p, nd in tep.items() if p not in (MAU_REL, KIEM_REL)}
        nhan = "main@" + sha[:12]
        print("Nguồn: %s main @ %s (tải mới vào repo trần tạm, cấu hình git sạch)" % (NGUON, sha))
    else:
        if not GOC:
            print("LỖI: không tìm thấy repo bộ quy ước cục bộ để xem trước/kiểm. Áp thẳng từ GitHub (không cần repo):\n  ! %s"
                  % lenh_cho_chu())
            return 2
        tep, hook = nguon_cuc_bo()
        nhan = NHANH_HOOK
    kq = nap_kiem(tep[KIEM_REL])
    mau_day = json.loads(tep[MAU_REL].decode("utf-8"))
    mau = mau_day["permissions"]
    loi_mau = kq.kiem_perm(mau)
    loi_env = loi_env_mau(mau_day.get("env"))
    if loi_env:
        print("TỪ CHỐI: mẫu %s (%s) có khối env không hợp lệ: %s" % (MAU_REL, nhan, "; ".join(loi_env)))
        return 2
    loi_gd = loi_giao_dien_mau(mau_day)
    if loi_gd:
        print("TỪ CHỐI: mẫu %s (%s) có khoá giao diện không hợp lệ: %s" % (MAU_REL, nhan, "; ".join(loi_gd)))
        return 2
    if loi_mau:
        print("TỪ CHỐI: mẫu %s (%s) có quy tắc lỗi - sửa mẫu trước:" % (MAU_REL, nhan))
        for ma, k, r in loi_mau:
            print("  %-9s [%s] %s" % (ma, k, r))
        return 2
    d = json.load(open(CAU_HINH, encoding="utf-8")) if os.path.exists(CAU_HINH) else {}
    perm = d.setdefault("permissions", {})
    doi = []
    lech_hook = None if hook is None else hook_lech(hook)
    if lech_hook is None:
        doi.append("! tệp-hook: không đọc được %s trong %s (cần git + `git fetch`) - không so được bản cài" % (NHANH_HOOK, GOC))
    else:
        doi += [mo_ta_hook(*x, nhan) for x in lech_hook]
    allow = perm.get("allow", [])
    cam = set(mau.get("deny", [])) | set(mau.get("ask", []))
    moi_allow = [r for r in allow if r not in BO and r not in cam]
    doi += ["- allow  " + r for r in allow if r not in moi_allow]
    for r in mau.get("allow", []):
        if r not in moi_allow:
            moi_allow.append(r)
            doi.append("+ allow  " + r)
    perm["allow"] = moi_allow
    for k in ("ask", "deny"):
        ds = perm.get(k, [])
        if k == "ask":
            doi += ["- ask    " + r for r in ds if r in BO_ASK and r not in mau.get("ask", [])]
            ds = [r for r in ds if r not in BO_ASK or r in mau.get("ask", [])]
        for r in mau.get(k, []):
            if r not in ds:
                ds.append(r)
                doi.append("+ %-6s %s" % (k, r))
        perm[k] = ds
    sai_kieu = [k for k, kieu in (("autoMode", dict), ("attribution", dict), ("env", dict), ("modelSettings", dict))
                if k in d and not isinstance(d[k], kieu)]
    sai_kieu += ["autoMode." + k for k in (mau_day.get("autoMode") or {})
                 if isinstance(d.get("autoMode"), dict) and k in d["autoMode"] and not isinstance(d["autoMode"][k], list)]
    if sai_kieu:
        print("TỪ CHỐI: %s trong %s sai kiểu - sửa tay (autoMode/attribution/env/modelSettings là object, autoMode.<khoá> là mảng) rồi chạy lại"
              % (", ".join(sai_kieu), CAU_HINH))
        return 2
    if ghi and lech_hook:
        cai_hook(lech_hook)  # nội dung từ tai_nguon_sach() - không bao giờ từ repo cục bộ  # sau mọi bước có thể TỪ CHỐI, trước bước đăng ký quyen-guard.py bên dưới
    for k, ds_mau in (mau_day.get("autoMode") or {}).items():
        am = d.setdefault("autoMode", {})
        ds = []
        for r in am.get(k, []):
            if bo_automode(r):
                doi.append("- autoMode.%s  %s" % (k, r[:107] + "..."))
            elif r in ds:
                doi.append("- autoMode.%s  (trùng) %s" % (k, r[:98] + "..."))
            else:
                ds.append(r)
        for r in ds_mau:
            if r not in ds:
                ds.append(r)
                doi.append("+ autoMode.%s  %s" % (k, r if len(r) <= 110 else r[:107] + "..."))
        am[k] = ds
        for r in ds:
            if r not in ds_mau and r not in GIU_YEN and any(t in r for t in LOI_THOI):
                doi.append("!! autoMode.%s LỖI THỜI (nhắc tên/đường dẫn đã bỏ - nên xoá tay): %s" % (k, r[:90]))
            elif r not in ds_mau and r not in GIU_YEN:
                doi.append("! autoMode.%s ngoài mẫu (giữ; xoá tay nếu trùng ý dòng mẫu): %s" % (k, r[:90]))
    for k, v in (mau_day.get("attribution") or {}).items():
        at = d.setdefault("attribution", {})
        if at.get(k) != v:
            at[k] = v
            doi.append("+ attribution.%s = %s" % (k, json.dumps(v)))
    for k, v in (mau_day.get("env") or {}).items():
        ev = d.setdefault("env", {})
        if ev.get(k) != v:
            ev[k] = v
            doi.append("+ env.%s = %s" % (k, json.dumps(v)))
    doi += gop_giao_dien(d, mau_day)
    for su_kien, ten_hook, matcher in HOOK_DANG_KY:
        pre = d.setdefault("hooks", {}).setdefault(su_kien, [])
        da_dk = any(ten_hook in h.get("command", "") for e in pre for h in e.get("hooks", []))
        if da_dk:
            continue
        if os.path.exists(os.path.join(THU_MUC_HOOK, ten_hook)):
            muc = {"hooks": [{"type": "command", "command": "python3 ~/.claude/hooks/%s" % ten_hook, "timeout": 10}]}
            pre.append(dict(muc, matcher=matcher) if matcher else muc)
            doi.append("+ hook   %s (%s)" % (ten_hook, su_kien))
        else:
            doi.append("! hook   %s CHƯA cài ở ~/.claude/hooks/ - cài tệp trước (README), rồi chạy lại" % ten_hook)
    loi = kq.kiem_perm(perm)
    for ma, k, r in loi:
        if ma == "MO-HO":
            doi.append("! MO-HO  %s (ở cả allow và ask - chủ dự án tự quyết giữ bên nào)" % r)
        else:
            doi.append("- %-6s %s  [%s]" % (k, r, ma))
    if [x for x in loi if x[0] != "MO-HO"]:
        kq.sua_perm(perm)
    if perm.get("defaultMode") == "bypassPermissions":
        doi.append("! defaultMode=bypassPermissions - trái 12.9 điểm 4, đổi tay về 'auto' hoặc 'default'")
    print("Tệp: %s" % CAU_HINH)
    print("\n".join(doi) if doi else "Không có gì cần đổi - đã khớp mẫu.")
    can_doi = [x for x in doi if x[0] in "+-"]
    if kiem:
        if can_doi:
            print("\nLỆCH MẪU: %d thay đổi chờ áp. Chủ dự án chạy (một dòng):" % len(can_doi))
            print("  ! %s" % lenh_cho_chu())
            return 1
        return 0
    if not ghi:
        print("\n(xem trước - chưa ghi; thêm --ghi để sao lưu rồi ghi)")
        return 0
    if not can_doi:
        return 0
    if os.path.exists(CAU_HINH):
        bak = "%s.bak-%s" % (CAU_HINH, time.strftime("%Y%m%d-%H%M%S"))
        shutil.copy2(CAU_HINH, bak)
        os.chmod(bak, 0o600)
        print("Sao lưu: %s" % bak)
    tam = CAU_HINH + ".tam"
    with open(tam, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")
    json.load(open(tam, encoding="utf-8"))  # kiểm JSON hợp lệ trước khi thay
    os.replace(tam, CAU_HINH)
    os.chmod(CAU_HINH, 0o600)
    print("Đã ghi. allow %d, ask %d, deny %d." % (len(perm["allow"]), len(perm["ask"]), len(perm["deny"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
