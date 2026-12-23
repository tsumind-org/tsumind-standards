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
  E. (XD-0042) `ap-mau-quyen.py`/`cap-quyen-agent-may.py --ghi`, `kiem-quyen-claude.py --sua` (bản cài, bản repo, qua ống); đường dẫn bảo vệ đi qua biến,
     `xargs`/`read`, ống vào trình thông dịch, `bash -c`/`eval`.

Bớt chặn nhầm (XD-0042): A chỉ được bỏ qua khi CẢ lệnh nằm trong ngữ pháp nhỏ `ngu_phap_nho` (một dòng, từ không có mở rộng shell, mọi
đoạn là lệnh chỉ đọc với cờ trong danh sách cho phép, văn bản của `git commit`/`akb`/`tsu-phieu`, công cụ đã cài; hoặc đúng một heredoc
nhãn có nháy cho `cat > <tệp khác>`/`git commit -F -`). Ngoài ngữ pháp đó ⇒ nguyên luật A cũ. Muốn mở thêm thì thêm vào ngữ pháp kèm ca
thử, KHÔNG nới luật A. B, C, D không đổi.

Không đọc, không in bí mật. Thoát 0 luôn; quyết định qua JSON `permissionDecision`.
"""
import fnmatch
import glob
import json
import os
import re
import shlex
import signal
import sys

HOME = os.path.expanduser("~")
CHI_DOC = {"cat", "head", "tail", "less", "more", "grep", "egrep", "rg", "jq", "ls", "stat", "diff", "wc", "file",
           "sha256sum", "md5sum", "cmp", "test", "[", "realpath", "readlink"}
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


def bo_nhay(s):
    return s.replace("\\", "").replace('"', "").replace("'", "")


# --- XD-0042: ngữ pháp nhỏ kiểm được trọn vẹn. Ngoài ngữ pháp này ⇒ nguyên luật A cũ (chặt hơn), không vá từng ca. ---
DOC_THUAN = {"cat", "head", "tail", "grep", "egrep", "wc", "ls", "stat", "diff", "cmp", "sha256sum", "md5sum", "realpath", "readlink",
             "jq", "cut", "tr", "nl", "basename", "dirname", "echo"}
# Một từ: chữ trần an toàn, '...' hoặc "..." không `$`, backtick, `\` thoát nháy. Không `$'`, `#`, `{}`, `()`, `\` trần, xuống dòng.
TU_RE = re.compile(r"""(?:[\w@%+=:,./~^*?-]|\$\?|'[^'\n]*'|"(?:[^"$`\\\n]|\\[^"$`\\\n])*")+""")
BO_QUA_RE = re.compile(r"(?:2>&1|[12]?>\s?/dev/null)(?=[\s;|&]|$)")
TOAN_TU_RE = re.compile(r"&&|\|\||;|\|(?!&)")
SED_IN = re.compile(r"(?:(?:\d+|\$)(?:,(?:\d+|\$))?|/[^/\\\[\];{}]*/(?:,(?:/[^/\\\[\];{}]*/|\d+|\$))?)p")
FIND_CO_GIA_TRI = {"-name", "-iname", "-type", "-maxdepth", "-mindepth", "-newer", "-mtime", "-mmin", "-size"}
DAI_TOI_DA = 20000  # hook có hạn 10 giây: lệnh dài hơn mà nhắc vùng bảo vệ ⇒ chặn ngay, không phân tích
HOOKS = os.path.join(HOME, ".claude", "hooks")


def GLOB_TRAN(tho):
    return re.search(r"[*?\[]|\{[^{}]*(,|\.\.)[^{}]*\}", re.sub(r"'[^']*'|\"[^\"]*\"", "", tho)) is not None


def duong_thuong(tho):
    """Đường dẫn chữ trần hiểu giống hệt bash: `~` chỉ ở dạng `~/`, không `..`, không /proc, /dev (`~+`, `~-`, /proc/self/cwd)."""
    return re.fullmatch(r"(~/|/)?[\w.][\w@%+:,./-]*|/", tho) is not None and ".." not in tho.split("/") \
        and not re.match(r"/+(\./+)*(proc|dev)(/|$)", tho)


def phan_tich(dong):
    """Trả danh sách đoạn [(từ thô, từ bỏ nháy), ...] hoặc None nếu có bất kỳ thứ gì ngoài ngữ pháp."""
    doans, hien, i = [], [], 0
    while i < len(dong):
        if dong[i] in " \t":
            i += 1
            continue
        moi_tu = i == 0 or dong[i - 1] in " \t;|&"
        m = BO_QUA_RE.match(dong, i) if moi_tu and hien else None
        if m:
            i = m.end()
            continue
        m = TOAN_TU_RE.match(dong, i)
        if m:
            if not hien:
                return None
            doans.append(hien)
            hien = []
            i = m.end()
            continue
        m = TU_RE.match(dong, i) if moi_tu else None
        if not m:
            return None
        tho = m.group(0)
        hien.append((tho, re.sub(r"'([^']*)'|\"([^\"]*)\"", lambda k: k.group(1) if k.group(1) is not None else k.group(2), tho)))
        i = m.end()
    if hien:
        doans.append(hien)
    return doans or None


def van_ban_ok(tus):
    """Đối số văn bản được nhắc đường dẫn bảo vệ chỉ khi là một câu (có khoảng trắng) và không phải tuỳ chọn."""
    return all(" " in w and not w.startswith("-") for _, w in tus if any(c in bo_nhay(w) for c in CHUOI_BAO_VE))


def doan_ok(doan, cwd):
    tho0, ten = doan[0]
    ds = [w for _, w in doan[1:]]
    if tho0 != ten:
        return False  # tên lệnh phải là chữ trần
    if ten == "timeout" and len(doan) > 2 and re.fullmatch(r"\d+[smh]?", ds[0]):
        return doan[2][1] != "timeout" and doan_ok(doan[2:], cwd)
    if ten in ("grep", "egrep"):  # `grep` của phiên có thể là ugrep: cờ ghi tệp/chạy lệnh
        return not any(re.match(r"--(sav|filt|pag|vi)", w) for w in ds)
    if ten in DOC_THUAN:
        return True
    if ten == "sed":
        k = 1 if ds and ds[0] in ("-n", "-E", "-nE") else 0
        return len(ds) > k and all(SED_IN.fullmatch(p) for p in ds[k].split(";")) and all(re.match(r"[\w~/.]", w) for w in ds[k + 1:])
    if ten == "find":
        k = 0
        while k < len(ds) and re.match(r"[\w~/.]", ds[k]):
            k += 1
        while k < len(ds):
            if ds[k] == "-print":
                k += 1
            elif ds[k] in FIND_CO_GIA_TRI and k + 1 < len(ds) and "'" not in ds[k + 1] and not GLOB_TRAN(doan[k + 2][0]):
                k += 2  # glob phải nằm trong nháy (không để shell mở rộng thành tuỳ chọn)
            else:
                return False
        return True
    if ten in ("sort", "uniq"):
        return all(re.fullmatch(r"-[nrufhVcd]+|-k\d+(,\d+)?n?r?", w) for w in ds)
    if ten == "git":
        if ds[:1] in (["check-ignore"], ["status"], ["ls-files"]):
            return True
        if ds[:1] == ["add"]:
            return all(re.match(r"[\w/.]|-A$|-u$", w) for w in ds[1:])
        if ds[:1] == ["commit"]:
            k = 1
            while k < len(ds):
                if ds[k] in ("-m", "-am", "-qm") and k + 1 < len(ds):
                    k += 2
                elif ds[k] in ("-q", "-a") or (ds[k] == "-F" and ds[k + 1:k + 2] == ["-"]):
                    k += 2 if ds[k] == "-F" else 1
                else:
                    return False
            return van_ban_ok(doan[1:])
        return False
    if ten in ("akb", "tsu-phieu"):
        return van_ban_ok(doan[1:]) and not any(duong_bao_ve(chuan_hoa(w, cwd)) for w in ds)
    # Chạy công cụ đã cài ở ~/.claude/hooks
    k = 0
    if ten in ("python3", "/usr/bin/python3"):
        k = 2 if ds[:1] == ["-I"] else 1
    elif ten == "bash":
        k = 1
    if k >= len(doan):
        return False
    tho, dv = doan[k][0], [w for _, w in doan[k + 1:]]
    # Chữ trần đúng khuôn (không nháy, `..`, `=`): `A=/../x.py sh -c` là phép gán, `'-c...#.py'` là mã Python (rà vòng 2).
    m = re.fullmatch(r"(?:(?:~|%s)/\.claude/hooks/)?([A-Za-z][\w-]*\.%s)" % (re.escape(HOME), "sh" if ten == "bash" else "py" if k else "(?:py|sh)"), tho)
    if not m or ("/" not in tho and (k == 0 or cwd != HOOKS)):
        return False
    tep = os.path.join(HOOKS, m.group(1))
    if os.path.basename(tep) in ("ap-mau-quyen.py", "kiem-quyen-claude.py", "cap-quyen-agent-may.py"):
        return all(w == "--kiem" for w in dv)
    # Từ trần không `.`/`/` là tham số (`kiem`), kể cả khi đứng trong thư mục hook.
    return van_ban_ok(doan[k + 1:]) and not any(duong_bao_ve(chuan_hoa(w, cwd)) and not (re.fullmatch(r"-{0,2}[A-Za-z][\w-]*", w) and not (os.path.realpath(cwd) + os.sep).startswith(os.path.join(HOME, ".claude") + os.sep))
                                             for w in dv)


def ngu_phap_nho(lenh, cwd):
    """True ⇔ CẢ lệnh nằm trong ngữ pháp: một dòng toàn đoạn `doan_ok`, hoặc một dòng + đúng một heredoc nhãn có nháy ở cuối lệnh."""
    lenh = lenh.strip("\n ")
    dong, _, con = lenh.partition("\n")
    if len(dong) > DAI_TOI_DA:
        return False
    dich = None
    if con:
        m = re.fullmatch(r"(.*\S)\s*<<\s*'(\w+)'", dong)
        than = con.split("\n")
        if not m or m.group(2) not in than or than.index(m.group(2)) != len(than) - 1:
            return False
        dong = m.group(1)
        g = re.fullmatch(r"(.*&&\s*)?cat\s*>>?\s*([\w@%+=:,./~-]+)", dong)
        if g:
            dich, dong = g.group(2), (g.group(1) or "") + "cat"
        elif not re.search(r"\bgit commit (?:-q )?-F -$", dong):
            return False
        if re.search(r"[;|]|\|\|", re.sub(r"'[^']*'|\"[^\"]*\"", "", dong)):
            return False
    doans = phan_tich(dong)
    if not doans:
        return False
    so_cd = 0
    for d in doans:
        if d[0] == ("cd", "cd"):
            if len(d) != 2 or not (d[1][0] == "~" or duong_thuong(d[1][0])):
                return False
            cwd = chuan_hoa(d[1][1], cwd)
            so_cd += 1
            if con and (so_cd > 1 or (os.path.realpath(cwd) + os.sep).startswith(os.path.join(HOME, ".claude") + os.sep)):
                return False
        elif not doan_ok(d, cwd):
            return False
    if dich is not None:
        if not duong_thuong(dich) or any(c in dich for c in CHUOI_BAO_VE):
            return False
        p = chuan_hoa(dich, cwd)
        return not duong_bao_ve(p) and not duong_bao_ve(os.path.realpath(p)) and not p.startswith("/etc/claude-code")
    return True


def glob_bao_ve(lenh, cwd):
    """`~/.claude/settings.jso?`, `{s,}ettings`: luật cũ không mở rộng glob/ngoặc nhọn. Từ có `*?[{` ngoài nháy mà mở rộng ra vùng bảo vệ ⇒ đoạn đó phải chỉ đọc cũ."""
    if not re.search(r"[*?\[{]", lenh):
        return
    cwd_hien = cwd
    for d in tach_doan(lenh):
        ws = bo_gan_bien(tu(d))
        if ws and os.path.basename(ws[0]) == "cd" and len(ws) > 1:
            cwd_hien = chuan_hoa(ws[1], cwd_hien)
            if not GLOB_TRAN(ws[1]):
                continue
        for tho_tu in re.findall(r"(?:[^\s'\";|&<>()]|'[^']*'|\"[^\"]*\")+", d):
            if not GLOB_TRAN(tho_tu):
                continue
            mau = re.sub(r"'([^']*)'|\"([^\"]*)\"", lambda m: glob.escape(m.group(1) if m.group(1) is not None else m.group(2)), tho_tu)
            mau = re.sub(r"^\$\{?HOME\}?", HOME, mau.split("=", 1)[-1].lstrip(">"))
            cac = [mau]
            while any(re.search(r"\{[^{}]*,[^{}]*\}", x) for x in cac):
                cac = [x[:m.start()] + p + x[m.end():] for x in cac for m in [re.search(r"\{([^{}]*,[^{}]*)\}", x)] if m
                       for p in m.group(1).split(",")] + [x for x in cac if not re.search(r"\{[^{}]*,[^{}]*\}", x)]
                if len(cac) > 64:
                    ket_qua("deny", "mở rộng ngoặc nhọn quá nhiều tổ hợp trong lệnh nhắc đường dẫn - viết thẳng (SECURITY_BASELINE 12.9).")
            if re.search(r"\{[^{}]*\.\.[^{}]*\}", mau) and nhac_rong(lenh):
                ket_qua("deny", "dãy `{a..b}` trong lệnh nhắc vùng cấu hình quyền - viết thẳng đường dẫn (SECURITY_BASELINE 12.9).")
            for mau in cac:
                glob_mot(mau, cwd_hien, tho_tu, ws, d)


def nhac_rong(lenh):
    return re.search(r"\.?cla|claude", bo_nhay(lenh)) is not None


_UNG_VIEN = {}


def ung_vien_bao_ve(cwd):
    """Đường dẫn bảo vệ (có hay chưa có): so khớp mẫu glob với danh sách này, KHÔNG duyệt ổ đĩa (glob thật trên /mnt của WSL treo
    trong lời gọi hệ thống, hẹn giờ không ngắt được - rà vòng 4)."""
    if cwd in _UNG_VIEN:
        return _UNG_VIEN[cwd]
    ds = {os.path.join(HOME, ".claude.json"), os.path.join(HOME, ".claude"), HOOKS}
    for thu_muc in (HOOKS, "/etc/claude-code"):
        try:
            ds.update(os.path.join(thu_muc, t) for t in os.listdir(thu_muc))
        except OSError:
            pass
    ds.add("/etc/claude-code")
    p = cwd
    while True:
        ds.update(os.path.join(p, ".claude", t) for t in ("settings.json", "settings.local.json"))
        if p in ("/", "") or len(ds) > 400:
            break
        p = os.path.dirname(p)
    ds.update(os.path.join(HOME, ".claude", t) for t in ("settings.json", "settings.local.json"))
    _UNG_VIEN[cwd] = ds
    return ds


def dich_doan_glob(p):
    """Một đoạn đường dẫn (không chứa `/`) sang biểu thức chính quy, cùng nghĩa với `fnmatch`."""
    ra, i = [], 0
    while i < len(p):
        c = p[i]
        i += 1
        if c == "*":
            if ra[-1:] != ["[^/]*"]:
                ra.append("[^/]*")
        elif c == "?":
            ra.append("[^/]")
        elif c == "[":
            j = i + (p[i:i + 1] == "!")
            j = p.find("]", j + 1 if p[j:j + 1] == "]" else j)
            if j < 0:
                ra.append(r"\[")
            else:
                ra.append(re.fullmatch(r"\(\?s:(.*)\)\\[Zz]", fnmatch.translate(p[i - 1:j + 1]), re.S).group(1))
                i = j + 1
        else:
            ra.append(re.escape(c))
    return "".join(ra)


def dich_glob_du_phong(mau):
    """Thay `glob.translate(mau, recursive=True, include_hidden=True)` trên Python < 3.13 (Ubuntu 24.04 có 3.12): thiếu hàm đó thì
    hook ném AttributeError và chặn nhầm mọi lệnh có ký tự glob."""
    phan, ra = mau.split("/"), []
    for k, p in enumerate(phan):
        cuoi = k == len(phan) - 1
        if p == "**":
            if cuoi:
                ra.append(".*")
            elif phan[k + 1] != "**":
                ra.append("(?:.+/)?")
            continue
        ra.append(("[^/]+" if p == "*" else dich_doan_glob(p)) + ("" if cuoi else "/"))
    return r"(?s:%s)\Z" % "".join(ra)


def dich_glob(mau):
    if hasattr(glob, "translate"):
        return glob.translate(mau, recursive=True, include_hidden=True)
    return dich_glob_du_phong(mau)


def glob_mot(mau, cwd_hien, tho_tu, ws, d):
    mau = os.path.normpath(os.path.join(cwd_hien, os.path.expanduser(mau)))
    if "[[:" in mau or "[=" in mau or "[." in mau:
        trung = True  # lớp ký tự POSIX: glob của Python không hiểu như bash ⇒ coi như khớp
    else:
        mau = mau.replace("[^", "[!")  # bash: `[^x]` là phủ định như `[!x]`
        phan = mau.split(os.sep)
        try:
            rx = re.compile(dich_glob(mau))
            # Mọi tiền tố của mẫu (không chỉ thư mục cha trực tiếp) khớp thư mục hook ⇒ trúng (`h*/__pycache__/x.pyc`).
            tien_to = [re.compile(dich_glob(os.sep.join(phan[:k]))) for k in range(2, len(phan))]
        except (re.error, ValueError):
            rx, tien_to = None, []
        trung = rx is None or any(rx.fullmatch(c) for c in ung_vien_bao_ve(cwd_hien)) or any(t.fullmatch(HOOKS) for t in tien_to)
    if trung and not (ws and os.path.basename(ws[0]) in CHI_DOC and not ghi_chuyen_huong(d)):
        ket_qua("deny", "glob `%s` có thể mở rộng tới vùng cấu hình quyền/hook - viết thẳng đường dẫn (SECURITY_BASELINE 12.9)." % tho_tu)


def chan_them(lenh, cwd):
    """Luật chặn MỚI cho lệnh ngoài ngữ pháp nhỏ (chỉ siết thêm so với luật cũ)."""
    tho = bo_nhay(lenh)
    if len(lenh) > DAI_TOI_DA and any(c in tho for c in (".claude", "claude-code", "managed-settings", "ap-mau", "cap-quyen", "kiem-quyen")):
        ket_qua("deny", "lệnh quá dài (%d ký tự) và nhắc vùng cấu hình quyền - không phân tích kịp. Ghi nội dung bằng Write/Edit." % len(lenh))
    if re.search(r"(ap-mau|cap-quyen|kiem-quyen)", tho) and (
            re.search(r"(?<![\w-])--(g|gh|ghi|s|su|sua)(?![\w-])", tho)
            or re.search(r"(?<!test-)(ap-mau|cap-quyen|kiem-quyen)[\w*?.-]*\s[^;|&\n]*\$(?!\?)", tho)):
        ket_qua("deny", "`--ghi`/`--sua` của công cụ áp quyền sửa cấu hình quyền của máy - agent KHÔNG chạy. Đưa chủ dự án đúng một dòng: "
                        "! /usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi (SECURITY_BASELINE 12.9).")
    tho = re.sub(r"\s+", " ", tho)
    nhac = any(c in tho for c in CHUOI_BAO_VE)
    long = re.search(r"\b(ba|da|z)?sh\s+-\w*c|\beval\b", tho) and re.search(r"\.claude\b", tho) and re.search(r"settings(\.local)?\.json|hooks", tho)
    # `cd ~/.claude && echo x >settings.json`: đích chuyển hướng dính liền, luật A cũ không tách được.
    ghi_dinh = re.search(r">[|&]?\s*settings(\.local)?\.json", tho) and (re.search(r"\.claude\b", tho) or os.path.basename(cwd) == ".claude")
    if not nhac and not long and not ghi_dinh:
        return
    # Thay lệnh nhắc đường dẫn bảo vệ: bên trong phải là lệnh chỉ đọc cũ.
    thay = any(any(c in bo_nhay(t) for c in CHUOI_BAO_VE) and not all(
        ws and os.path.basename(ws[0]) in CHI_DOC and not ghi_chuyen_huong(d) for d, ws in ((d, bo_gan_bien(tu(d))) for d in tach_doan(t)))
        for m in re.finditer(r"\$\(([^()]*)\)|`([^`]*)`", lenh) for t in [m.group(1) or m.group(2) or ""])
    gan = any(any(c in m.group(0) for c in CHUOI_BAO_VE) for m in re.finditer(r"(?:^|[\s;|&(])\w+\+?=\S*", tho))
    # Biến mang đường dẫn bảo vệ: mọi đoạn phải là gán biến, cd hoặc lệnh chỉ đọc cũ không chuyển hướng.
    gan = gan and not all(not ws or os.path.basename(ws[0]) == "cd" or (os.path.basename(ws[0]) in CHI_DOC and not ghi_chuyen_huong(d))
                          for d, ws in ((d, bo_gan_bien(tu(d))) for d in tach_doan(lenh)))
    ong = re.search(r"\b(xargs|parallel|read|mapfile|readarray)\b|\$_|\$\{_|\|[\s&({]*(?:[^\s/|]*/)*((ba|da|z)?sh|python3?|perl|node|ruby|source|\.)(\s|$)", tho)
    ham = re.search(r"(^|[\s;&|])[\w-]+\s*\(\s*\)\s*[{(]|\bfunction\s+\w", tho)  # hàm trùng tên lệnh chỉ đọc
    if gan or ong or long or thay or ghi_dinh or ham:
        ket_qua("deny", "đường dẫn cấu hình quyền/hook đi qua biến, ống hoặc lệnh lồng tới bên có thể ghi - không kiểm được. Viết thẳng đường dẫn "
                        "trong lệnh chỉ đọc đứng riêng, tách phần còn lại sang lệnh khác; đọc JSON bằng `jq` (SECURITY_BASELINE 12.9).")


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
    glob_bao_ve(lenh, cwd)  # chạy cả khi lệnh nằm trong ngữ pháp nhỏ (rà vòng 4)
    nho = ngu_phap_nho(lenh, cwd)
    if not nho:
        chan_them(lenh, cwd)
    if not nho and nhac_bao_ve and "<<" in lenh and not all(os.path.basename((bo_gan_bien(tu(d)) or ["cat"])[0]) in CHI_DOC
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
        if nho:
            continue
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


def qua_gio(*_):
    raise TimeoutError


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
        try:
            signal.signal(signal.SIGALRM, qua_gio)
            signal.alarm(5)  # hạn của hook là 10 giây; quá giờ phải thành chặn
            kiem_bash(vao.get("command", ""), cwd)
            signal.alarm(0)
        except Exception as e:  # fail-closed: hook lỗi không được thành cho qua
            ket_qua("deny", "hook không phân tích được lệnh (%s) - chặn; viết lệnh đơn giản hơn." % type(e).__name__)
    ket_qua("allow")


if __name__ == "__main__":
    main()
