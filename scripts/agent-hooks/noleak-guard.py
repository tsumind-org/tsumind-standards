#!/usr/bin/env python3
"""Hook Zero Secret Exposure (chu du an 26/11/2026) - ap cho MOI phien, subagent, `claude -p` tren may.

PreToolUse  (Bash|Read|Grep|Write|Edit|MultiEdit|NotebookEdit): tu choi lenh/thao tac co the in hoac ghi gia tri bi mat.
PostToolUse (moi cong cu): output lo chuoi giong bi mat -> buoc agent dung, khong lap lai, bao chu du an.
Loi noi bo cua hook: im lang cho qua (khong lam hong phien) - lop quy tac trong CLAUDE.md van ap dung.
"""
import sys; sys.dont_write_bytecode = True  # khong sinh __pycache__
import json
import os
import re
import shlex
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noleaklib import HOME, STOP_MSG, find_secrets, inspect_file, is_secret_path  # noqa: E402

INSPECT = "python3 ~/.claude/hooks/noleak-inspect.py <tep>"
READERS = {
    "cat", "tac", "head", "tail", "less", "more", "bat", "batcat", "nl", "strings", "xxd", "od", "hexdump",
    "base64", "base32", "cut", "awk", "gawk", "mawk", "sed", "sort", "uniq", "tr", "paste", "column", "jq", "yq",
    "fold", "rev", "diff", "sdiff", "vimdiff", "tee", "dd", "pr", "fmt", "expand", "iconv", "envsubst", "openssl",
}
GREPS = {"grep", "egrep", "fgrep", "rg", "ag", "ack", "zgrep"}
SECRET_VAR = re.compile(r"(?i)^(?!(OLD)?PWD$)[A-Z0-9_]*(TOKEN|SECRET|PASS(WORD|WD)?|API_?KEY|PRIVATE|CREDENTIAL|"
                        r"AUTH|COOKIE|SESSION|SIGNING|_KEY|KEY_)[A-Z0-9_]*$")


def deny(reason, event="PreToolUse"):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "permissionDecision": "deny",
                                             "permissionDecisionReason": "[Zero Secret Exposure] " + reason}},
                     ensure_ascii=False))
    sys.exit(0)


def segments(cmd):
    """Tach lenh thanh cac doan don (|, ;, &&, ||, xuong dong, $(...), `...`, <(...), >(...), `${ ...; }` cua bash 5.3)."""
    parts = [cmd]
    parts += re.findall(r"\$\(([^()]*)\)", cmd)
    parts += re.findall(r"`([^`]*)`", cmd)
    out = []
    for p in parts:
        out += [s for s in re.split(r"\|\||&&|\$\{(?=[\s|])|[|;\n]|\$\(|[<>]\(|\)|`", p) if s.strip()]
    return out


# Tu khoa shell dung truoc lenh that: `( cat x )`, `{ cat x; }`, `if cat x`, `do cat x`, `! cat x`
TU_KHOA = {"{", "!", "if", "then", "else", "elif", "do", "while", "until"}


def words(seg):
    seg = re.sub(r"^[\s(]+", "", seg)  # `(cat x)`
    try:
        w = shlex.split(seg, posix=True)
    except ValueError:
        w = seg.split()
    while w and (re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", w[0]) or w[0] in TU_KHOA or w[0] in ("sudo", "command", "builtin", "exec",
                                                                         "nohup", "time", "xargs", "env")):
        if w[0] == "env" and len(w) == 1:
            break
        w = w[1:]
    return w


def python_script(w):
    """Tep script ma `python ...` se chay, theo cu phap dong lenh CPython (LO-0026): `-X utf8`, `-W ignore` (tuy chon mang gia
    tri RIENG) khong phai script; `-c`/`-m`/`-` (ma truc tiep, module, stdin) => khong co script => "" (khong mien tru)."""
    i = 1
    while i < len(w):
        a = w[i]
        if a == "--":
            return w[i + 1] if i + 1 < len(w) else ""
        if a == "-" or not a.startswith("-"):
            return "" if a == "-" else a
        if a.startswith("--"):
            i += 1  # --version, --help...: khong mang gia tri rieng
            continue
        flags = a[1:]
        for j, ch in enumerate(flags):
            if ch in "cmi":
                return ""  # -c <ma> / -m <module>: khong co tep script; -i chay tiep ma tu stdin sau script (ra opus #358)
            if ch in "XW":
                i += 0 if flags[j + 1:] else 1  # -Xutf8 dinh lien; -X utf8 => bo qua gia tri ke tiep
                break
        i += 1
    return ""


# Lenh doi HOME (gan, export/declare/read/unset...): `~`/`$HOME` trong lenh khong con la HOME cua hook (ra opus #358 vong 4)
HOME_DOI = re.compile(r"\bHOME\s*\+?=|\b(export|declare|typeset|local|readonly|read|unset|mapfile|readarray|printf\s+-v)\b[^;&|\n]*\bHOME\b")


def metadata_tool(script, ten=r"noleak-inspect|so-han"):
    """Chi mien tru cong cu sieu du lieu (hoac `ten`) o thu muc hook da biet (ra opus #358): tep tu tao ten `so-han.py` o noi khac
    KHONG duoc mien. Duong dan chua `$BIEN` chua mo rong (tru $HOME) => khong biet tep that => khong mien."""
    p = script.replace("${HOME}", "$HOME").replace("$HOME", HOME)
    if "$" in p or not re.search(r"(^|/)(" + ten + r")\.py$", p):
        return False
    if not (p.startswith("/") or p.startswith("~/")):
        return False  # duong dan tuong doi: hook khong biet thu muc sau `cd` trong lenh (ra opus #358 vong 3)
    d = os.path.realpath(os.path.dirname(os.path.expanduser(p)))
    # Dung thu muc hook cua may, hoac chinh thu muc chua hook dang chay (ban repo khi test) - khong so duoi (ra opus #358 vong 2)
    return d in (os.path.realpath(os.path.join(HOME, ".claude", "hooks")), os.path.realpath(os.path.dirname(os.path.abspath(__file__))))


HEREDOC = re.compile(r"<<-?[ \t]*(['\"]?|\\)([A-Za-z_][A-Za-z0-9_]*)(?:\1(?<!\\))?([^\n]*)\n((?:.*?\n)??)[ \t]*\2[ \t]*(?=\n|$)", re.S)


def thay_the_lenh(s):
    """Cac phep thay the lenh `$(...)`, `...`, `${ ...; }` trong than heredoc KHONG nhay: bash chay chung, phan con lai chi la van ban."""
    ra, i = [], 0
    while i < len(s):
        if s[i] == "\\":
            i += 2
            continue
        mo = next((k for k in ("$(", "${ ", "${|", "`") if s.startswith(k, i)), None)
        if not mo:
            i += 1
            continue
        vao, dong = {"$(": ("(", ")"), "`": ("", "`")}.get(mo, ("{", "}"))
        sau, j = 1, i + len(mo)
        while j < len(s) and sau:
            if s[j] == "\\":
                j += 1
            elif s[j] == dong:
                sau -= 1
            elif s[j] == vao:
                sau += 1
            j += 1
        ra.append(s[i:j])
        i = j
    return ra


def strip_heredocs(c):
    """Bo than heredoc (du lieu/van ban/ma cho python...) - tru khi heredoc dua vao shell de thuc thi. Giu phan con lai cua dong mo
    (`<<EOF; cat x`, `<<EOF > tep`) va, khi nhan khong nhay, cac phep thay the lenh trong than."""
    def rep(m):
        line_start = c.rfind("\n", 0, m.start()) + 1
        head = c[line_start:m.start()]
        if re.search(r"(^|[\s|;&(])(ba|z|da|k)?sh(\s+-\w+)*\s*$", head):
            return m.group(0)
        chay = [] if m.group(1) else thay_the_lenh(m.group(4))
        return "\n".join(["<<HEREDOC" + m.group(3)] + chay) + "\n"
    return HEREDOC.sub(rep, c)


# LO-0047: ket luan ra cua `duyet-pr.py` la van xuoi, hay nhac chu "secret"/"token"; `segments` cat o `;|()` ca trong nhay nen tung
# chu bi coi la ten tep. Chi bo qua khi CA lenh khop dung khuon MOT loi goi dung rieng: khong noi lenh, khong chuyen huong, khong
# tien to gan bien; chuoi trong nhay khong co `$`, backtick, `\` (shell khong mo rong gi). Lech khuon => kiem nhu cu.
CHUOI_TINH = r"""(?:"[^"$`\\\n]*"|'[^'\\\n]*')"""
LENH_DUYET = re.compile(r"python3(?: -I)? (?P<tep>[\w./~${}-]+)(?: +(?:[\w./#=-]+" + CHUOI_TINH + r"?|" + CHUOI_TINH + r"))*")
DOI_SO = re.compile(r" +([\w./#=-]+" + CHUOI_TINH + r"?|" + CHUOI_TINH + r")")


def bo_van_xuoi_duyet(raw):
    m = LENH_DUYET.fullmatch(raw)
    if not m or not metadata_tool(m.group("tep"), "duyet-pr"):
        return raw
    hits = find_secrets(raw, generic=True)  # ca lenh, vi ket luan dang len GitHub (ke ca viet khong nhay, ten co viet tat)
    if hits:
        deny("lenh duyet PR chua chuoi giong bi mat (" + ", ".join(h[0] for h in hits) + "). Go bo truoc.")
    # Tach tung doi so nhu shell (khong tim tren chuoi tho: `"a --da-ra " .env " b"` se khop lech nhay)
    ra, truoc, i = raw[:m.end("tep")], "", m.end("tep")
    while i < len(raw):
        d = DOI_SO.match(raw, i)
        if not d:
            return raw
        a, i = d.group(1), d.end()
        if (truoc in ("--da-ra", "--ra-doc-lap") and a[0] in "'\"") or re.match(r"--(da-ra|ra-doc-lap)=['\"]", a):
            a = "VAN_XUOI"
        ra, truoc = ra + " " + a, a
    return ra


# `$(<tep)`: bash tu doc tep, khong co ten lenh nao de muc 3-4 nhan ra. Nhan ca khi kem so fd, chuyen huong khac, `;`.
TU = r"""(?:"[^"]*"|'[^']*'|\\.|[^\s<>|;&()`"'\\])++"""  # chiem huu: tranh ReDoS khi tu ket thuc bang chu so sat `<` (ra #456)
DOC_THAY_THE = re.compile(r"(?:\$\(|`|\$\{(?=[\s|])\|?)\s*((?:\d*(?:<>|>>|>\||[<>]&?)\s*" + TU + r"\s*)+);?\s*[)`}]")
DOC_VAO = re.compile(r"<>?\s*(" + TU + ")")


BOC_LENH = {"bash", "sh", "zsh", "dash", "ksh", "env", "script", "source", ".", "exec", "eval", "command", "nohup", "setsid", "timeout", "xargs", "sudo",
            "expect", "unbuffer", "stdbuf", "nice", "tmux", "screen", "ssh", "systemd-run", "wsl.exe", "cmd.exe", "powershell.exe", "wt.exe"}


def check_bash(cmd):
    raw = bo_van_xuoi_duyet(cmd.strip())
    c = strip_heredocs(raw)
    # 0) `$(<tep)`, `<tep` trong backtick
    for t in (re.sub(r"[\"'\\]", "", x) for m in DOC_THAY_THE.finditer(c) for x in DOC_VAO.findall(m.group(1))):
        if is_secret_path(t):
            deny(f"`$(<tep)` doc noi dung tep bi mat `{t}`. Can dung gia tri: `set -a; . <tep>; set +a` roi dung bien, khong in.")
    # 0b) Nhap access token la viec cua CHU DU AN: chan ca cac cach boc thuong gap (shell, `script`, `env -u`...; ra PR #609). `bash -n` va lenh doc
    # tep van duoc. Tim chuoi thuong, khong dung bieu thuc co lap de khong cham tran gio cua hook. Lop that la script tu tu choi va can terminal.
    if "dat-khoa" in c:
        for seg in segments(c.replace("\\\n", " ")):
            if "dat-khoa-may.sh" not in seg and not ("tsu-kv" in seg and "dat-khoa" in seg):
                continue
            w = words(seg)
            head = os.path.basename(w[0]) if w else ""
            if (head == "dat-khoa-may.sh" or head in BOC_LENH or (head.startswith("-") and head != "--")) \
                    and not (head in ("bash", "sh") and w[1:2] == ["-n"]):
                deny("`dat-khoa-may.sh`/`tsu-kv dat-khoa` danh cho CHU DU AN nhap access token trong terminal rieng. Agent khong chay.")
    # 1) Do toan bo moi truong
    for seg in segments(c):
        w = words(seg)
        if not w:
            continue
        head = os.path.basename(w[0])
        if head in ("printenv",) or (head == "env" and len(w) == 1) or (head == "export" and w[1:2] == ["-p"]) \
                or (head == "declare" and any(a in ("-p", "-x", "-px", "-xp") for a in w[1:])) \
                or (head == "set" and len(w) == 1) or (head == "compgen" and "-e" in w and "-v" not in w):
            deny(f"`{head}` in gia tri bien moi truong. Chi xem TEN bien: `compgen -v | grep -i <tu>` hoac "
                 "`[ -n \"$TEN\" ] && echo co || echo khong`.")
        # 2) echo/printf gia tri bien bi mat
        if head in ("echo", "printf", "print"):
            for m in re.finditer(r"\$\{?(#?)([A-Za-z_][A-Za-z0-9_]*)(:?[+]?)", seg):
                if m.group(1) == "#" or "+" in m.group(3):
                    continue  # ${#X} (do dai) va ${X:+co} an toan
                if SECRET_VAR.match(m.group(2)):
                    deny(f"`{head}` se in gia tri bien `{m.group(2)}`. Kiem tra an toan: "
                         f"`[ -n \"${m.group(2)}\" ] && echo \"{m.group(2)}: co, dai ${{#{m.group(2)}}}\"`.")
        # 3) Lenh lo token truc tiep
        if head == "gh" and w[1:3] == ["auth", "token"] and seg.strip() == c and "$(" not in c:
            deny("`gh auth token` in token ra man hinh. Chi dung trong thay the lenh: `GH_TOKEN=$(gh auth token) <lenh>`.")
        if head == "gh" and w[1:3] == ["auth", "status"] and any(a in ("-t", "--show-token") for a in w):
            deny("`gh auth status --show-token` in token. Dung `gh auth status` (khong co -t).")
        if head == "git" and ("credential" in w[1:3] and ("fill" in w or "get" in w)):
            deny("`git credential fill/get` in mat khau/token.")
        if head == "cloudflared" and "token" in w:
            deny("`cloudflared tunnel token` in token cua tunnel.")
        if head == "curl" and any(a in ("-v", "--verbose", "--trace", "--trace-ascii") or re.match(r"^-[a-zA-Z]*v", a)
                                  for a in w[1:]) and re.search(r"(?i)authorization|bearer|-u\s|--user|token|api[-_]?key", seg):
            deny("`curl -v/--trace` kem thong tin xac thuc se in header Authorization. Bo -v hoac dung `-sS -o /dev/null -w '%{http_code}'`.")
        # 3b) Kho bi mat Bitwarden (ADR-0007): agent chi dung qua `tsu-kv`; `bws secret list/get` in CA gia tri
        if head == "bws":
            if any(a in ("-t", "--access-token") or a.startswith("--access-token=") for a in w[1:]):
                deny("`bws --access-token` dua access token vao argv (lich su shell, danh sach tien trinh). Dung `tsu-kv` "
                     "(nap token tu tep 600 qua bien moi truong tien trinh con).")
            sub = [a for a in w[1:] if not a.startswith("-")]
            if sub[:1] in (["secret"], ["run"]) or (sub[:1] == ["project"] and sub[1:2] not in (["list"], ["get"])):
                deny("`bws secret`/`bws run`/ghi project in hoac dung gia tri bi mat truc tiep (`secret list` in CA gia tri). "
                     "Dung `tsu-kv liet-ke` (chi ten), `tsu-kv chay <bo> -- <lenh>`, `tsu-kv nap <bo>` (ADR-0007 muc 3.4).")
        if head in ("age", "rage") and "tsumind-kho" in seg:
            deny("Kho khoa (ADR-0060) chi mo qua `tsu-kho chay <muc> -- <lenh>`, khong giai ma bang `age` voi khoa may.")
        if head in ("tsu-kv", "tsu-kv.py", "tsu-kho", "tsu-kho.py") or (head.startswith("python") and any(x.endswith(("tsu-kv.py", "tsu-kho.py")) for x in w[1:2])):
            ws = w[1:] if head.startswith("tsu-k") else w[2:]
            kho = os.path.basename(head if head.startswith("tsu-k") else w[1]) in ("tsu-kho", "tsu-kho.py")
            if "chay" in ws and "--" in ws:
                tail = ws[ws.index("--") + 1:]
                th = os.path.basename(tail[0]) if tail else ""
                if th in ("printenv", "env", "set", "export", "declare", "compgen", "typeset", "echo", "printf") \
                        or (th in ("sh", "bash", "zsh", "dash") and "-c" not in tail and not (kho and tail[1:] and not re.match(r"-|/(dev|proc)/", re.sub(r"/+", "/", tail[1])) and "KHO_VAO" not in tail[1])) \
                        or any("/proc/" in x and "environ" in x for x in tail) \
                        or re.search(r"(^|[\s;|&'\"(])(echo|printf|printenv|declare\s+-p|export\s+-p|env\s*($|[;|&)]))|(curl|wget)\b[^;|&]*\s(-v|--verbose|--trace)", " ".join(tail[1:])):
                    deny(f"`{'tsu-kho' if kho else 'tsu-kv'} chay ... -- {th}` se in bien vua tiem. Chi chay lenh dung bien, khong in.")
                tk = ws.index("--tep") if "--tep" in ws[:ws.index("--")] else -1
                bien = "KHO_VAO" if kho else ws[tk + 1] if tk >= 0 else ""
                if bien and re.search(r"(^|[\s;|&'\"(])(cat|tac|nl|head|tail|less|more|bat|e?grep|rg|sed|awk|cut|sort|strings|xxd|od|hexdump|base64|cp|mv|ln|install|rsync|scp|tee|dd)\b[^;|&]*\$\{?"
                                         + re.escape(bien) + r"\b", " ".join(tail)):
                    deny(f"`${bien}`: lenh nay doc hoac chep tep tam chua bi mat. Chi dua duong dan cho cong cu can no (vd. `--env-file \"$BIEN\"`).")
            if "dat-khoa" in ws:
                deny("`tsu-kv dat-khoa` danh cho CHU DU AN nhap access token trong terminal rieng (nhap an). Agent khong nhap.")
            continue  # tsu-kv tu bao ve: khong in gia tri, ghi tep 600 nguyen tu
        # 4) Doc tep bi mat
        targets = []
        skip = set()
        if head in GREPS and "-e" not in w and "-f" not in w:
            for i, a in enumerate(w[1:], 1):  # doi so dau khong phai co la MAU tim, khong phai tep
                if not a.startswith("-"):
                    skip.add(i)
                    break
        for i, a in enumerate(w[1:], 1):
            if i in skip:
                continue
            a2 = a.lstrip("<")
            if is_secret_path(a2):
                prev = w[i - 1] if i - 1 >= 0 else ""
                if prev.endswith(">") or a.startswith(">"):
                    continue  # ghi vao tep (>), khong phai doc
                targets.append(a2)
        for m in re.finditer(r"(?<![>&0-9])<\s*([^\s<>|;&]+)", seg):
            if is_secret_path(m.group(1)):
                targets.append(m.group(1))
        if not targets:
            continue
        t0 = targets[0]
        full = os.path.expanduser(t0)
        if head in ("source", ".") or "--env-file" in seg or "env-file" in seg:
            if os.path.isfile(full) and inspect_file(full).get("format") in ("RAW_TOKEN", "MIXED_RAW"):
                r = inspect_file(full)
                deny(STOP_MSG.format(path=t0, lines=",".join(map(str, r.get("raw_line_numbers", [])))))
            continue  # nap bien vao moi truong khong in gia tri
        if head in READERS or head in ("done", "mapfile", "readarray") or head.startswith("python") or head in ("node", "ruby", "perl", "php", "deno", "bun"):
            script = python_script(w) if head.startswith("python") else ""
            if head.startswith("python") and metadata_tool(script) and not re.search(r"\bPYTHON(INSPECT|STARTUP)\b", raw) \
                    and not HOME_DOI.search(raw):
                continue
            extra = ""
            if os.path.isfile(full) and inspect_file(full).get("format") in ("RAW_TOKEN", "MIXED_RAW"):
                extra = " " + STOP_MSG.format(path=t0, lines=",".join(map(str, inspect_file(full).get("raw_line_numbers", []))))
            deny(f"`{head}` doc noi dung tep bi mat `{t0}` co the in gia tri raw (ke ca `cut -d= -f1` khi tep khong "
                 f"co dau =). Chi xem ten khoa/sieu du lieu: `{INSPECT}`. Can dung gia tri: `set -a; . <tep>; set +a` "
                 f"roi dung bien, khong in.{extra}")
        if head in GREPS:
            if any(re.match(r"^-[a-zA-Z]*[qlLc]", a) or a in ("--quiet", "--files-with-matches", "--count", "--silent")
                   for a in w[1:]):
                continue
            deny(f"`{head}` tren tep bi mat `{t0}` in ca dong (gom gia tri). Dung `{head} -q`/`-c`/`-l`, "
                 f"hoac `{INSPECT}`.")
    # 5) Commit/PR/release chua chuoi bi mat
    if re.search(r"\b(git\s+commit|gh\s+(pr|issue|release)\s+(create|edit|comment)|gh\s+api)\b", raw):
        hits = find_secrets(raw, generic=True)
        if hits:
            deny("noi dung commit/PR/issue/release chua chuoi giong bi mat (" + ", ".join(h[0] for h in hits) + "). Go bo truoc.")


def check_file_tool(tool, ti):
    p = ti.get("file_path") or ti.get("notebook_path") or ti.get("path") or ""
    if tool == "Read" and is_secret_path(p):
        extra = ""
        if os.path.isfile(os.path.expanduser(p)) and inspect_file(os.path.expanduser(p)).get("format") in ("RAW_TOKEN", "MIXED_RAW"):
            r = inspect_file(os.path.expanduser(p))
            extra = " " + STOP_MSG.format(path=p, lines=",".join(map(str, r.get("raw_line_numbers", []))))
        deny(f"Read se dua gia tri bi mat cua `{p}` vao ngu canh. Dung `{INSPECT}` (chi ten khoa).{extra}")
    if tool == "Grep":
        mode = ti.get("output_mode", "files_with_matches")
        tgt = (ti.get("path") or "") + " " + (ti.get("glob") or "")
        if mode == "content" and (is_secret_path(ti.get("path") or "") or re.search(r"\.env|\.dev\.vars|secret|token|\.pem|\.key", ti.get("glob") or "", re.I)):
            deny(f"Grep che do content tren tep bi mat ({tgt.strip()}) in gia tri. Dung output_mode files_with_matches/count.")
    if tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        content = json.dumps({k: v for k, v in ti.items() if k not in ("file_path", "notebook_path")}, ensure_ascii=False)
        hits = find_secrets(content)
        if hits and not is_secret_path(p):
            deny(f"Dang ghi chuoi giong bi mat ({', '.join(h[0] for h in hits)}) vao `{p}` - tep khong phai tep bi mat "
                 "(co the bi commit/chia se). Dung bien moi truong/tep .env da gitignore; neu la du lieu gia trong test, "
                 "dung gia tri ro rang la gia (vd. `test-token-not-real`).")


def harden_written(data):
    """Bao ve luc nghi (SECURITY_BASELINE 12.2): tep bi mat vua ghi -> tu chmod 600. Tra ve danh sach da siet."""
    tool = data.get("tool_name", "")
    ti = data.get("tool_input") or {}
    cwd = data.get("cwd") or os.getcwd()
    paths = []
    if tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        paths.append(ti.get("file_path") or ti.get("notebook_path") or "")
    elif tool == "Bash":
        c = strip_heredocs(ti.get("command", ""))
        paths += re.findall(r"(?<![<0-9&])>>?\s*([^\s<>|;&()]+)", c)
        paths += [w for m in re.finditer(r"\btee\s+((?:-\w+\s+)*)([^|;&]+)", c) for w in m.group(2).split()]
    done = []
    for p in paths:
        p = p.strip("'\"")
        if not p or p.startswith(("/dev/", "&")) or not is_secret_path(p):
            continue
        full = os.path.expanduser(p if os.path.isabs(os.path.expanduser(p)) else os.path.join(cwd, p))
        try:
            st = os.lstat(full)
            if os.path.isfile(full) and not os.path.islink(full) and st.st_mode & 0o077:
                os.chmod(full, 0o600)
                done.append(p)
        except OSError:
            pass
    return done


def post(data):
    fixed = harden_written(data)
    resp = data.get("tool_response")
    try:
        text = resp if isinstance(resp, str) else json.dumps(resp, ensure_ascii=False)
    except Exception:
        text = ""
    hits = find_secrets(text or "")
    if not hits:
        if fixed:
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext":
                  "[Zero Secret Exposure 12.2] Da tu chmod 600 tep bi mat vua ghi: " + ", ".join(fixed[:5])}}, ensure_ascii=False))
        return
    kinds = ", ".join(f"{k} x{n}" for k, n in hits)
    msg = ("[Zero Secret Exposure - HARD STOP] Output cong cu vua roi co chuoi giong bi mat: " + kinds + ". "
           "MUST: (1) KHONG lap lai, trich dan, tom tat hay ghi chuoi do vao tep/commit/PR/bao cao/AKB; "
           "(2) dung cach lam da gay ra output nay; (3) bao chu du an NGAY: cong cu + lenh/tep nguon + loai bi mat "
           "(khong kem gia tri) va de nghi thu hoi/xoay khoa neu la khoa that. Neu chac chan la du lieu gia (test/fixture) "
           "thi noi ro ly do va tiep tuc.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": msg}}, ensure_ascii=False))


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    ev = data.get("hook_event_name", "")
    tool = data.get("tool_name", "")
    ti = data.get("tool_input") or {}
    if ev == "PostToolUse":
        post(data)
        return
    if tool == "Bash":
        check_bash(ti.get("command", ""))
    else:
        check_file_tool(tool, ti)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        pass
    sys.exit(0)
