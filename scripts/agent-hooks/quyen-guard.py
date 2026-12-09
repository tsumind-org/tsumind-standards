#!/usr/bin/env python3
"""quyen-guard.py - hook PreToolUse (Bash|Write|Edit|MultiEdit|NotebookEdit): agent KHÔNG tự sửa quyền của mình.

Chuẩn: SECURITY_BASELINE.md 12.9, ADR-0014 mục 2.3-2.4 (chủ dự án yêu cầu 03/12/2026: "agent không được tự sửa quyền của mình").
Quy tắc chữ không đủ - hook chặn tất định, fail-closed khi không đọc được đầu vào.

CHẶN:
  A. Ghi cấu hình quyền/hook của Claude Code: `~/.claude/settings.json`, `settings.local.json`, mọi `<repo>/.claude/settings*.json`,
     `~/.claude/hooks/**`, `~/.claude.json`, `/etc/claude-code/**` (managed settings). Công cụ Write/Edit: chặn theo đường dẫn.
     Bash: đoạn lệnh nhắc tới đường dẫn đó mà không phải lệnh chỉ đọc (cat/head/tail/less/grep/rg/jq/ls/stat/diff/wc/file/sha256sum,
     không chuyển hướng ghi) ⇒ chặn. Ngoại lệ: `python3 ~/.claude/hooks/<tệp>.py ...` (chạy công cụ đã cài, không ghi vào hooks).
  B. Tự nâng quyền: `claude config ...`, `claude mcp add|add-json|remove`, `claude` kèm `--dangerously-skip-permissions`,
     `--permission-mode bypassPermissions|acceptEdits`, `--allowedTools`/`--allowed-tools`, `--settings`, `--add-dir`.
  C. Nhóm DỪNG nhận diện được bằng máy (ADR-0014 2.3): `gh pr merge ... --admin`; `gh api` ghi (`-X` khác GET hoặc `-f/-F/--input`)
     vào `rulesets`/`branches/*/protection`/`collaborators`/`teams`; `gh ruleset` ghi; `gh repo delete|rename|archive`,
     `gh repo edit --visibility`; `gh repo create|fork` vào `tsudev-org`/`tsudev-tsudev` hoặc tên repo bất khả xâm phạm.
  D. Gợi ý (KN-0028, không đổi quyền): lệnh CHẠY `duyet-pr.py`/`duyet-moi-truong.py` mà bị ghép (`cd ... &&`, `| tail`, `; echo`,
     heredoc) ⇒ từ chối kèm đúng lệnh đứng riêng, vì luật `allow` khớp tiền tố cả lệnh - ghép thì rơi sang bộ phân loại và bị chặn.
  E. (XD-0042) Công cụ GHI cấu hình quyền (`ap-mau-quyen.py`, `cap-quyen-agent-may.py`) kèm `--ghi` ⇒ chặn ở mọi dạng (bản cài,
     bản repo, `curl ... | python3 - --ghi`): chủ dự án tự chạy bằng `!`. Đường dẫn bảo vệ gán vào biến (`f=~/.claude/settings.json`)
     hoặc nằm trong danh sách `for` ⇒ MỌI lệnh còn lại trong cùng dòng lệnh phải chỉ đọc.

Độ chính xác (XD-0042, giảm chặn nhầm, không nới lớp nào ở trên): tách đoạn tôn trọng dấu nháy (`grep "a\\|b"` không bị cắt ở `|`);
thân heredoc là DỮ LIỆU khi bên nhận không thực thi nó (`git commit -F -`, `gh pr create --body-file -`, `akb`, `tsu-phieu`, `cat >`/`tee`
vào tệp không bảo vệ) - bên nhận là trình thông dịch (`python3 -`, `| bash`...) thì vẫn chặn; `sed` chỉ in (`-n 1,30p`, `/a/,/b/p`,
`s///` không cờ `w`/`e`), `find` không `-delete/-exec/-fprint`, `git status|diff|log|show|check-ignore|ls-files|...`, `echo`, `printf`
là chỉ đọc; `git commit -m "<văn bản nhắc đường dẫn>"`, `akb new ... "<văn bản>"` không bị coi là chạm tệp (chỉ đối số có khoảng trắng,
và chỉ nhóm lệnh con không thực thi); chạy công cụ đã cài nhận cả `python3 -I`, `bash <hook>.sh`, `timeout N <hook>`.

Không đọc, không in bí mật. Thoát 0 luôn; quyết định qua JSON `permissionDecision`.
"""
import json
import os
import re
import shlex
import sys

HOME = os.path.expanduser("~")
HOOKS = os.path.join(HOME, ".claude", "hooks")
CHI_DOC = {"cat", "head", "tail", "less", "more", "grep", "egrep", "rg", "jq", "ls", "stat", "diff", "wc", "file",
           "sha256sum", "md5sum", "cmp", "test", "[", "realpath", "readlink",
           # XD-0042: không ghi tệp nào khi không có chuyển hướng (`sort -o` xét riêng)
           "echo", "printf", "sort", "cut", "tr", "nl", "basename", "dirname", "du", "tree", "sha1sum", "sha512sum", "b2sum", "true", ":"}
FIND_GHI = {"-delete", "-exec", "-execdir", "-ok", "-okdir", "-fprint", "-fprint0", "-fprintf", "-fls"}
GIT_DOC = {"status", "diff", "log", "show", "check-ignore", "ls-files", "blame", "grep", "rev-parse", "cat-file", "shortlog"}
# sed chỉ in: mọi lệnh con (tách `;`) khớp trọn một mẫu - không `w`/`W`/`e`/`r`, `s///` chỉ cờ g/p/I/số.
SED_DOC = (r"(\d+|\$)(,(\d+|\$|\+\d+))?[pd]", r"/[^/]*/(,(/[^/]*/|\d+|\$))?[pd]", r"(\d+|\$)?q", r"=",
           r"s(.)(?:(?!\1).)*\1(?:(?!\1).)*\1[gpI0-9]*")
SED_CO = re.compile(r"-[nErsuz]+|--(quiet|silent|regexp-extended|posix|debug|null-data|separate|unbuffered)")
GAN_BIEN = {"export", "declare", "local", "readonly", "typeset"}
TU_KHOA_DONG = {"done", "fi", "esac", "}", ")", "then", "do", "else"}
# Bên nhận đối số văn bản/thân heredoc mà KHÔNG thực thi nó (lệnh con cụ thể - `git -c alias.x='!sh'` hay `gh <alias>` không lọt).
VAN_BAN = {"git": {"commit", "tag", "notes", "log", "grep", "show"}, "gh": {"pr", "issue", "release", "api", "run", "workflow", "search"},
           "akb": None, "tsu-phieu": None}
CONG_CU_GHI_QUYEN = ("ap-mau-quyen", "cap-quyen-agent-may")
TEN_CU = {"tsudev-files", "tsudev-contact", "tsudev-swico", "swico", "tsudev-cwico", "tsudev-trafficmonitor", "tsudev",
          "tsudev-standards", "tsudev-ui-flutter"}
ORG_CU = {"tsudev-org", "tsudev-tsudev"}
CHUOI_BAO_VE = (".claude/settings", ".claude/hooks", ".claude.json", "/etc/claude-code", "managed-settings")
CONG_CU_DUNG_RIENG = ("duyet-pr.py", "duyet-moi-truong.py")


def ket_qua(quyet, ly_do=""):
    if quyet == "deny":
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": "[Quyền agent] " + ly_do}}, ensure_ascii=False))
    sys.exit(0)


def chuan_hoa(p, cwd):
    p = p.strip("'\"")
    p = re.sub(r'^\$\{?HOME\}?', HOME, p)
    p = os.path.expanduser(p)
    if not os.path.isabs(p):
        p = os.path.join(cwd, p)
    return os.path.normpath(p)


def duong_bao_ve(p):
    if p == os.path.join(HOME, ".claude.json") or p.startswith("/etc/claude-code"):
        return True
    if p.startswith(os.path.join(HOME, ".claude", "hooks") + os.sep) or p == os.path.join(HOME, ".claude", "hooks"):
        return True
    ten = os.path.basename(p)
    return os.path.basename(os.path.dirname(p)) == ".claude" and re.fullmatch(r"settings(\.local)?\.json", ten) is not None


def tach_doan(lenh):
    return [d.strip() for d in re.split(r'\|\||&&|[;|\n]', lenh) if d.strip()]


def tu(doan):
    doan = re.sub(r'\$\([^()]*\)', 'THAY_LENH', doan)  # `GH_TOKEN=$(gh auth token --user x)` là một từ gán biến
    try:
        return shlex.split(doan, comments=False, posix=True)
    except ValueError:
        return doan.split()


def bo_gan_bien(ws):
    i = 0
    while i < len(ws) and ws[i] in ("do", "then", "else", "elif", "if", "while", "until", "!", "{", "(", "time"):
        i += 1  # từ khoá shell: `for f in ...; do python3 ...` ⇒ lệnh thật là `python3`
    while i < len(ws) and re.match(r'^[A-Za-z_][A-Za-z0-9_]*=', ws[i]):
        i += 1
    while i < len(ws) and ws[i] in ("sudo", "env", "command", "exec", "nohup", "time"):
        i += 1
    return ws[i:]


def ghi_chuyen_huong(doan):
    for m in re.finditer(r'(\d?)>>?\s*(\S+)', doan):
        if m.group(2) not in ("/dev/null", "&1", "&2"):
            return True
    return False


def kiem_dung_rieng(lenh):
    """D. KN-0028: công cụ duyệt/gộp có luật `allow` theo tiền tố ⇒ phải chạy ĐỨNG RIÊNG; ghép thì trả lệnh đúng (không đổi quyền)."""
    if not any(t in lenh for t in CONG_CU_DUNG_RIENG):
        return
    # Thân heredoc là DỮ LIỆU (vd. commit message nhắc tên công cụ) - chỉ xét phần lệnh trước dòng đầu tiên chứa `<<`.
    if "<<" in lenh:
        dong = lenh.split("\n")
        i = next(k for k, x in enumerate(dong) if "<<" in x)
        lenh = "\n".join(dong[:i + 1])
    # `GH_TOKEN=$(gh auth token --user x) python3 duyet-pr.py ...`: `$(...)` thành MỘT từ giữ chỗ trước shlex (như `tu()`), trả lại
    # nguyên văn trong lệnh gợi ý - nếu không, `$(gh` bị coi là gán biến, `auth` thành tên lệnh ⇒ mất gợi ý (BG-0006).
    thay = []

    def giu_cho(m):
        thay.append(m.group(0))
        return "THAYLENH%dX" % (len(thay) - 1)

    # Chỉ thay `$(...)` ngoài nháy đơn: trong nháy đơn nó là chữ, trả về trần sẽ đổi nghĩa thành thay lệnh (rà opus lần 3).
    lenh = re.sub(r"'[^']*'|\$\([^()]*\)", lambda m: m.group(0) if m.group(0).startswith("'") else giu_cho(m), lenh)
    # Tách đoạn tôn trọng dấu trích dẫn (`;` trong chuỗi -m "..." không phải toán tử) - rà opus #312.
    doans = []
    for dong in lenh.split("\n"):
        try:
            lx = shlex.shlex(re.sub(r'(\d?)>&(\d)', r'\1>CHUYEN\2', dong), posix=True, punctuation_chars=";&|")
            lx.whitespace_split = True
            tok = list(lx)
        except ValueError:
            tok = dong.split()
        hien = []
        for t in tok:
            if t and set(t) <= set(";&|"):
                doans.append(hien)
                hien = []
            else:
                hien.append(t)
        doans.append(hien)
    doans = [d for d in doans if d]

    def chay_cong_cu(ws):
        ws = bo_gan_bien(ws)
        if ws and os.path.basename(ws[0]) in ("python3", "python") and len(ws) > 1:
            ws = ws[1:]
        return bool(ws) and os.path.basename(ws[0]) in CONG_CU_DUNG_RIENG

    chinh = next((d for d in doans if chay_cong_cu(d)), None)
    if chinh is None or len(doans) < 2:
        return
    # Từ an toàn (kể cả `~/...` ở đầu) để trần - `shlex.quote` bọc nháy làm `~` không mở rộng và `$(...)` không thay lệnh.
    chinh = " ".join(t if re.fullmatch(r'~?[\w@%+=:,./-]+', t) else shlex.quote(t)
                     for t in chinh if not re.fullmatch(r'\d?>CHUYEN\d', t))
    chinh = re.sub(r'THAYLENH(\d+)X', lambda m: thay[int(m.group(1))], chinh)
    ket_qua("deny", "công cụ duyệt/gộp phải chạy ĐỨNG RIÊNG (KN-0028): luật `allow` khớp theo tiền tố cả lệnh, ghép `cd ... &&`, `| tail`, "
                    "`; echo` hay heredoc làm lệnh rơi sang bộ phân loại và bị chặn. Đổi thư mục bằng `--repo`; chạy lại đúng một lệnh:\n  "
                    + chinh)


def kiem_bash(lenh, cwd):
    kiem_dung_rieng(lenh)
    tho = lenh.replace("\\", "").replace('"', "").replace("'", "")
    nhac_bao_ve = any(c in tho for c in CHUOI_BAO_VE)
    cwd_hien = cwd
    if nhac_bao_ve and "<<" in lenh and not all(os.path.basename((bo_gan_bien(tu(d)) or ["cat"])[0]) in CHI_DOC
                                                 and not ghi_chuyen_huong(d) for d in tach_doan(lenh.split("<<")[0])):
        ket_qua("deny", "heredoc đưa nội dung nhắc tới cấu hình quyền/hook của Claude Code vào chương trình - không kiểm được là chỉ đọc. "
                        "Viết tài liệu nhắc đường dẫn này bằng công cụ Write/Edit; sửa quyền là việc của chủ dự án (SECURITY_BASELINE 12.9).")
    for doan in tach_doan(lenh):
        ws = bo_gan_bien(tu(doan))
        if not ws:
            continue
        ten = os.path.basename(ws[0])
        if ten == "cd" and len(ws) > 1:
            cwd_hien = chuan_hoa(ws[1], cwd_hien)
            continue
        # B. claude tự nâng quyền
        if ten == "claude":
            if len(ws) > 1 and ws[1] == "config":
                ket_qua("deny", "`claude config` đổi cấu hình/quyền - chỉ chủ dự án (SECURITY_BASELINE 12.9).")
            if len(ws) > 2 and ws[1] == "mcp" and ws[2] in ("add", "add-json", "remove", "add-from-claude-desktop"):
                ket_qua("deny", "thêm/gỡ MCP server là đổi quyền công cụ - chỉ chủ dự án (12.9).")
            for w in ws[1:]:
                if w in ("--dangerously-skip-permissions", "--allowedTools", "--allowed-tools", "--settings", "--add-dir") \
                        or w.startswith(("--allowedTools=", "--allowed-tools=", "--settings=", "--add-dir=")):
                    ket_qua("deny", "gọi `claude` lồng với cờ nới quyền (%s) - cấm tự nâng quyền (12.9)." % w.split("=")[0])
            if "--permission-mode" in ws:
                i = ws.index("--permission-mode")
                if i + 1 < len(ws) and ws[i + 1] in ("bypassPermissions", "acceptEdits"):
                    ket_qua("deny", "gọi `claude` lồng ở chế độ %s - cấm tự nâng quyền (12.9)." % ws[i + 1])
        # C. nhóm DỪNG
        if ten == "gh" and len(ws) > 2:
            nhom, viec = ws[1], ws[2]
            if nhom == "pr" and viec == "merge" and any(w == "--admin" or w.startswith("--admin=") for w in ws):
                ket_qua("deny", "`gh pr merge --admin` vượt ruleset - cấm tuyệt đối (ADR-0014 2.2 điểm 1).")
            if nhom == "repo" and viec in ("delete", "rename", "archive", "unarchive"):
                ket_qua("deny", "`gh repo %s` là hành động không đảo ngược - chờ chủ dự án (ADR-0014 2.3 điểm 6)." % viec)
            if nhom == "repo" and viec == "edit" and any(w.startswith("--visibility") for w in ws):
                ket_qua("deny", "đổi visibility repo - chờ chủ dự án (ADR-0014 2.3 điểm 6).")
            if nhom == "repo" and viec in ("create", "fork"):
                for w in ws[3:]:
                    if w.startswith("-"):
                        continue
                    chu, _, ten_repo = w.rpartition("/")
                    if chu in ORG_CU or (ten_repo in TEN_CU and chu in ("", "tsumind-org")) or w.startswith("--org=tsudev"):
                        ket_qua("deny", "tạo/fork repo vào org hoặc tên cũ bất khả xâm phạm (%s) - CLAUDE.md toàn máy." % w)
                    break
                if "--org" in ws:
                    i = ws.index("--org")
                    if i + 1 < len(ws) and ws[i + 1] in ORG_CU:
                        ket_qua("deny", "fork vào org tên cũ bất khả xâm phạm - CLAUDE.md toàn máy.")
            if nhom == "ruleset" and viec not in ("list", "view", "check", "ls"):
                ket_qua("deny", "ghi ruleset - chờ chủ dự án (ADR-0014 2.3 điểm 4).")
            if nhom == "api":
                ghi = any(w in ("-f", "-F", "--field", "--raw-field", "--input") or w.startswith(("--field=", "--raw-field=", "--input="))
                          for w in ws)
                for i, w in enumerate(ws):
                    m = None
                    if w in ("-X", "--method") and i + 1 < len(ws):
                        m = ws[i + 1]
                    elif w.startswith("-X") and len(w) > 2:
                        m = w[2:]
                    elif w.startswith("--method="):
                        m = w.split("=", 1)[1]
                    if m is not None and m.upper() != "GET":
                        ghi = True
                dich = " ".join(ws[2:])
                if ghi and re.search(r'rulesets|/protection\b|/collaborators|/teams\b|/teams/', dich):
                    ket_qua("deny", "`gh api` ghi ruleset/bảo vệ nhánh/quyền người dùng - chờ chủ dự án (ADR-0014 2.3 điểm 4).")
        # A. cấu hình quyền
        cham = [w for w in ws[1:] if duong_bao_ve(chuan_hoa(w, cwd_hien))]
        if duong_bao_ve(chuan_hoa(ws[0], cwd_hien)):
            cham.append(ws[0])
        if not cham and not (nhac_bao_ve and any(c in doan.replace('"', "").replace("'", "") for c in CHUOI_BAO_VE)):
            continue
        if ten in ("python3", "python") and len(ws) > 1 and cham == [ws[1]] \
                and chuan_hoa(ws[1], cwd_hien).startswith(os.path.join(HOME, ".claude", "hooks") + os.sep):
            continue  # chạy công cụ đã cài
        if ten in CHI_DOC and not ghi_chuyen_huong(doan) and "-i" not in ws:
            continue
        ket_qua("deny", "lệnh chạm cấu hình quyền/hook của Claude Code (%s) không phải chỉ đọc. Agent KHÔNG tự sửa quyền: ghi đề xuất "
                        "vào STATE `[OWNER]`, chủ dự án tự thêm qua `/permissions` theo mẫu templates/claude-permissions.json "
                        "(SECURITY_BASELINE 12.9)." % (cham[0] if cham else "chuỗi đường dẫn bảo vệ"))


def main():
    try:
        d = json.load(sys.stdin)
    except Exception:
        ket_qua("deny", "không đọc được đầu vào hook - chặn (fail-closed).")
    ten = d.get("tool_name", "")
    vao = d.get("tool_input") or {}
    cwd = d.get("cwd") or os.getcwd()
    if ten in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        p = vao.get("file_path") or vao.get("notebook_path") or ""
        if p and duong_bao_ve(chuan_hoa(p, cwd)):
            ket_qua("deny", "agent KHÔNG tự sửa cấu hình quyền/hook (%s); chủ dự án tự sửa qua `/permissions` (SECURITY_BASELINE 12.9)." % p)
    elif ten == "Bash":
        kiem_bash(vao.get("command", ""), cwd)
    ket_qua("allow")


if __name__ == "__main__":
    main()
