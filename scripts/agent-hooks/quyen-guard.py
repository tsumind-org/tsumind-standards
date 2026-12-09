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
  E. (XD-0042) Công cụ GHI cấu hình quyền (`ap-mau-quyen.py`, `cap-quyen-agent-may.py` kèm `--ghi`, `kiem-quyen-claude.py` kèm `--sua`) ⇒ chặn ở mọi dạng (bản cài,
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
           "echo", "printf", "sort", "cut", "tr", "nl", "basename", "dirname", "du", "tree", "sha1sum", "sha512sum", "b2sum"}
FIND_GHI = {"-delete", "-exec", "-execdir", "-ok", "-okdir", "-fprint", "-fprint0", "-fprintf", "-fls"}
GIT_DOC = {"status", "diff", "log", "show", "check-ignore", "ls-files", "blame", "grep", "rev-parse", "cat-file", "shortlog"}
# sed chỉ in: mọi lệnh con (tách `;`) khớp trọn một mẫu - không `w`/`W`/`e`/`r`, `s///` chỉ cờ g/p/I/số.
SED_DOC = (r"(\d+|\$)(,(\d+|\$|\+\d+))?[pd]", r"/[^/]*/(,(/[^/]*/|\d+|\$))?[pd]", r"(\d+|\$)?q", r"=",
           r"s(.)(?:(?!\1).)*\1(?:(?!\1).)*\1[gpI0-9]*")
SED_CO = re.compile(r"-[nErsuz]+|--(quiet|silent|regexp-extended|posix|debug|null-data|separate|unbuffered)")
GAN_BIEN = {"export", "declare", "local", "readonly", "typeset"}
TU_KHOA_DONG = {"done", "fi", "esac", "}", ")", "then", "do", "else"}
# Bên nhận đối số văn bản/thân heredoc mà KHÔNG thực thi nó (lệnh con cụ thể - `git -c alias.x='!sh'` hay `gh <alias>` không lọt).
VAN_BAN = {"git": {"commit", "tag", "notes"}, "gh": {"pr", "issue", "release", "api"},
           "akb": None, "tsu-phieu": None}
CONG_CU_GHI_QUYEN = ("ap-mau-quyen", "cap-quyen-agent-may", "kiem-quyen-claude")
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


def bo_nhay(s):
    return s.replace("\\", "").replace('"', "").replace("'", "")


def nhac(s):
    s = bo_nhay(s)
    return any(c in s for c in CHUOI_BAO_VE)


def quet(lenh):
    """Sinh (vị trí, ký tự, ngoài_nháy); ký tự sau `\\` và trong nháy có ngoài_nháy=False. `$(`/backtick trong nháy kép VẪN thực thi."""
    q, i, n = None, 0, len(lenh)
    while i < n:
        ch = lenh[i]
        if ch == "\\" and q != "'" and i + 1 < n:
            yield i, ch, False
            yield i + 1, lenh[i + 1], False
            i += 2
            continue
        if q:
            yield i, ch, False
            if ch == q:
                q = None
        elif ch in "'\"":
            q = ch
            yield i, ch, False
        else:
            yield i, ch, True
        i += 1


def tach_doan(lenh):
    """Tách theo toán tử shell NGOÀI dấu nháy (`grep "a\\|b"` là một đoạn); `2>&1`, `&>`, `>|` không phải dấu tách."""
    doans, dau = [], 0
    for i, ch, ngoai in quet(lenh):
        if not ngoai or ch not in ";|&\n":
            continue
        if ch == "&" and (lenh[i - 1:i] in ("<", ">") or lenh[i + 1:i + 2] == ">"):
            continue
        if ch == "|" and lenh[i - 1:i] == ">":
            continue
        doans.append(lenh[dau:i])
        dau = i + 1
    doans.append(lenh[dau:])
    return [d.strip() for d in doans if d.strip()]


def tach_heredoc(lenh):
    """Trả (lệnh bỏ thân heredoc, [(dòng mở, thân, có_mở_rộng)]). Chỉ nhận `<<` ngoài nháy; không chắc chắn ⇒ None (coi cả khối là lệnh)."""
    than, con_lai, ra = [], lenh, ""
    while True:
        mo, het_dong = [], None
        for i, ch, ngoai in quet(con_lai):
            if not ngoai:
                continue
            if ch == "#" and (i == 0 or con_lai[i - 1] in " \t\n;|&("):
                return None  # chú thích có thể chứa `<<` giả hoặc nháy lẻ
            if ch == "<" and con_lai.startswith("<<", i) and con_lai[i - 1:i] != "<" and not con_lai.startswith("<<<", i):
                m = re.compile(r"<<(-?)[ \t]*(?:'(\w+)'|\"(\w+)\"|(\w+))(?=[\s;|&<>)]|$)").match(con_lai, i)
                if not m or "((" in con_lai[:i]:
                    return None  # dấu kết thúc lạ, hoặc có thể là phép dịch bit `$((1<<X))`
                mo.append((m.group(1) == "-", m.group(2) or m.group(3) or m.group(4), m.group(4) is not None))
            elif ch == "\n" and mo:
                het_dong = i
                break
        if not mo or het_dong is None:
            return ra + con_lai, than
        dong_mo = con_lai[:het_dong]
        dong = con_lai[het_dong + 1:].split("\n")
        for bo_tab, nhan, mo_rong in mo:
            k = next((k for k, d in enumerate(dong) if (d.lstrip("\t") if bo_tab else d) == nhan), None)
            if k is None:
                return None
            than.append((dong_mo, "\n".join(dong[:k]), mo_rong))
            dong = dong[k + 1:]
        ra += dong_mo + "\n"
        con_lai = "\n".join(dong)


def thay_lenh(s):
    """Có thay lệnh/tiến trình (`$(...)`, backtick, `<(...)`) ngoài nháy đơn - phần bên trong chạy thật."""
    s = re.sub(r"\$\(gh auth token(?: --user [\w-]+)?\)", "", s)
    # Nháy đơn chỉ là nháy khi không nằm trong nháy kép.
    ra, q, i = [], None, 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and q != "'":
            i += 2
            continue
        if q is None and ch in "'\"":
            q = ch
        elif ch == q:
            q = None
        elif q != "'":
            ra.append(ch)
        i += 1
    return re.search(r"\$\(|`|[<>]\(|\$\{\w+:?=", "".join(ra)) is not None


def sed_chi_doc(args):
    kich_ban, co_e, k = [], False, 0
    while k < len(args):
        a = args[k]
        if a in ("-e", "--expression"):
            if k + 1 >= len(args):
                return False
            if not co_e:
                kich_ban = []  # đối số trần trước -e là tệp
            kich_ban.append(args[k + 1])
            co_e = True
            k += 2
            continue
        if a.startswith("-") and a != "-":
            if not SED_CO.fullmatch(a):
                return False
        elif not co_e and not kich_ban:
            kich_ban.append(a)
        k += 1
    return bool(kich_ban) and all(any(re.fullmatch(m, s) for m in SED_DOC) or
                                  all(any(re.fullmatch(m, p.strip()) for m in SED_DOC[:-1]) for p in s.split(";"))
                                  for s in kich_ban)


def chi_doc(ws, doan):
    ten = os.path.basename(ws[0])
    if ghi_chuyen_huong(doan) or thay_lenh(doan):
        return False
    if ten == "sort":
        return not any(re.match(r"-[a-zA-Z]*o|--o|--compress", w) for w in ws[1:])
    if ten == "printf":
        return "-v" not in ws  # `printf -v f <đường dẫn>` là gán biến
    if ten == "tree":
        return not any(re.match(r"-[a-zA-Z]*[oR]|--output", w) for w in ws[1:])
    if ten == "rg":
        return not any(w.startswith("--pre") for w in ws[1:])
    if ten == "sed":
        return sed_chi_doc(ws[1:])
    if ten == "find":
        return not any(w in FIND_GHI for w in ws[1:])
    if ten == "git":
        return len(ws) > 1 and ws[1] in GIT_DOC and not any(w.startswith(("--o", "-O", "--ext")) for w in ws[2:])
    return ten in CHI_DOC


def nhan_van_ban(ws):
    ten = os.path.basename(ws[0])
    return ten in VAN_BAN and (VAN_BAN[ten] is None or (len(ws) > 1 and ws[1] in VAN_BAN[ten]))


def chay_cong_cu_da_cai(ws, cwd, cham):
    """`[python3 [-I]|bash] ~/.claude/hooks/<tệp>`, không đối số nào khác trỏ vào vùng bảo vệ."""
    tep = ws[0]
    if re.fullmatch(r"python3?(\.\d+)?|bash|sh", os.path.basename(ws[0])):
        j = 1
        while j < len(ws) and re.fullmatch(r"-[IBEsSu]+", ws[j]) and not (ws[j] == "-s" and "python" not in ws[0]):
            j += 1
        if j >= len(ws):
            return False
        tep = ws[j]
    return chuan_hoa(tep, cwd).startswith(HOOKS + os.sep) and cham == [tep]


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
    if i < len(ws) and os.path.basename(ws[i]) == "timeout":
        j = i + 1
        while j < len(ws) and ws[j].startswith("-"):
            j += 2 if ws[j] in ("-k", "-s", "--kill-after", "--signal") else 1
        if j + 1 < len(ws) and re.fullmatch(r'\d+(\.\d+)?[smhd]?', ws[j]):
            return bo_gan_bien(ws[j + 1:])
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


def tach_tho(lenh):
    return [d.strip() for d in re.split(r'\|\||&&|[;|\n]', lenh) if d.strip()]


def la_du_lieu(doan):
    """Đoạn không thực thi dữ liệu nó nhận: chỉ đọc, `cat`/`tee` ghi tệp (đích xét ở A), git/gh/akb/tsu-phieu nhận văn bản."""
    ws = bo_gan_bien(tu(doan))
    if thay_lenh(doan):
        return False
    return not ws or os.path.basename(ws[0]) in ("cat", "tee", "cd", "mkdir") or ws[:2] == ["git", "add"] \
        or nhan_van_ban(ws) or chi_doc(ws, doan)


def kiem_cau_hinh(lenh, cwd):
    """A + E: ghi cấu hình quyền/hook."""
    tach = tach_heredoc(lenh) if "<<" in lenh else (lenh, [])
    if tach is not None and tach[1]:
        # Thân là dữ liệu chỉ khi MỌI đoạn của cả lệnh không thực thi dữ liệu (chặn `cat > x.sh <<E ... E; bash x.sh`, `cat <<E | bash`).
        if all(la_du_lieu(d) for d in tach_doan(tach[0])) and not any(mr and re.search(r"\$\(|`", t) for _, t, mr in tach[1]):
            lenh = tach[0]
        else:
            tach = None
    if tach is None and nhac(lenh):
        ds = tach_tho(lenh.split("<<")[0])
        if not all(os.path.basename((bo_gan_bien(tu(d)) or ["cat"])[0]) in CHI_DOC and not ghi_chuyen_huong(d) for d in ds):
            ket_qua("deny", "heredoc đưa nội dung nhắc tới cấu hình quyền/hook của Claude Code vào chương trình - không kiểm được là chỉ "
                            "đọc. Viết tài liệu nhắc đường dẫn này bằng công cụ Write/Edit; sửa quyền là việc của chủ dự án "
                            "(SECURITY_BASELINE 12.9).")
    doans = []
    for d in (tach_doan(lenh) if tach is not None else tach_tho(lenh)):
        doans.append(d)
        ws = bo_gan_bien(tu(d))
        if ws and not chi_doc(ws, d) and (thay_lenh(d) or not nhan_van_ban(ws)):
            tho = tach_tho(d)  # `bash -c "cd ~/.claude; rm settings.json"`: xét cả lệnh bên trong nháy
            if len(tho) > 1:
                doans += tho

    if any(c in lenh for c in CONG_CU_GHI_QUYEN):
        for d in doans:
            ws = bo_gan_bien(tu(d))
            if ws and re.search(r"--(ghi|sua)\b", bo_nhay(d)) and (thay_lenh(d) or not (chi_doc(ws, d) or nhan_van_ban(ws))):
                ket_qua("deny", "`--ghi`/`--sua` của công cụ áp quyền sửa cấu hình quyền của máy - agent KHÔNG chạy. Đưa chủ dự án đúng một dòng: "
                                "! /usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi (SECURITY_BASELINE 12.9).")

    nhac_ca_lenh = nhac(lenh)
    gian_tiep = nhac_ca_lenh and re.search(r"\$_\b|\$\{_\}", lenh) is not None
    lenh_chay = []
    cwd_hien = cwd
    for doan in doans:
        ws = bo_gan_bien(tu(doan))
        ten = os.path.basename(ws[0]) if ws else ""
        if not ws or ten in GAN_BIEN or ten in ("for", "case", "select"):
            gian_tiep = gian_tiep or nhac(doan)
            if not thay_lenh(doan) or not nhac(doan):
                continue
        if ten in ("read", "mapfile", "readarray"):
            gian_tiep = gian_tiep or nhac_ca_lenh
            continue
        if ten in TU_KHOA_DONG:
            continue
        if ten == "cd" and len(ws) > 1:
            cwd_hien = chuan_hoa(ws[1], cwd_hien)
            continue
        lenh_chay.append((ws, doan))
        if ten in ("bash", "sh", "dash", "zsh", "eval"):  # lệnh lồng: xét như lệnh thật, giữ thư mục hiện hành
            k = next((k for k, w in enumerate(ws[1:], 1) if re.fullmatch(r"-[a-z]*c[a-z]*", w)), None)
            long = " ".join(ws[1:]) if ten == "eval" else (ws[k + 1] if k is not None and k + 1 < len(ws) else "")
            if long and len(long) < len(lenh):
                kiem_cau_hinh(long, cwd_hien)
        dich =[m.group(1) for m in re.finditer(r'>[>|&]?\s*([^\s<>;|&]+)', doan)]
        cham = [w for w in ws[1:] if duong_bao_ve(chuan_hoa(w, cwd_hien))]
        if ws and duong_bao_ve(chuan_hoa(ws[0], cwd_hien)):
            cham.append(ws[0])
        ghi_thang = any(duong_bao_ve(chuan_hoa(w, cwd_hien)) for w in dich)
        if not ghi_thang:
            if ten == "xargs" and nhac_ca_lenh:
                con = [w for w in ws[1:] if w not in ("-r", "-0", "-r0", "-0r")]
                if con and chi_doc(con, doan):
                    continue
            elif not cham and not nhac(doan):
                continue
            elif ws and not ghi_chuyen_huong(doan) and not thay_lenh(doan) and chay_cong_cu_da_cai(ws, cwd_hien, cham):
                continue
            elif ws and chi_doc(ws, doan):
                continue
            elif ws and not cham and nhan_van_ban(ws) and not ghi_chuyen_huong(doan) and not thay_lenh(doan) \
                    and all(" " in w and (not w.startswith("-") or re.match(r"--(message|body|title|notes)=", w)) for w in ws if nhac(w)):
                continue
        ket_qua("deny", "lệnh chạm cấu hình quyền/hook của Claude Code (%s) không phải chỉ đọc. Agent KHÔNG tự sửa quyền: ghi đề xuất "
                        "vào STATE `[OWNER]`, chủ dự án tự thêm qua `/permissions` theo mẫu templates/claude-permissions.json "
                        "(SECURITY_BASELINE 12.9)." % (cham[0] if cham else "chuỗi đường dẫn bảo vệ"))
    if gian_tiep and not all(ws and chi_doc(ws, d) for ws, d in lenh_chay):
        ket_qua("deny", "đường dẫn cấu hình quyền/hook đi qua biến hoặc vòng lặp tới lệnh không chỉ đọc - không kiểm được. Viết thẳng đường "
                        "dẫn trong lệnh chỉ đọc, tách riêng phần còn lại (SECURITY_BASELINE 12.9).")


def kiem_bash(lenh, cwd):
    kiem_dung_rieng(lenh)
    kiem_cau_hinh(lenh, cwd)
    # B + C giữ cách tách THÔ (cả trong nháy và thân heredoc): `bash -c "x; gh repo delete y"` vẫn bị bắt.
    for doan in tach_tho(lenh):
        ws = bo_gan_bien(tu(doan))
        if not ws:
            continue
        ten = os.path.basename(ws[0])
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
