#!/usr/bin/env python3
"""ghi-github-guard.py - hook PreToolUse (Bash): CHẶN TẤT ĐỊNH thao tác ghi GitHub khi tài khoản sai.

Sự cố 03/12/2026 (Phase RQ1): nhãn `gh` `tsudev-tsudev` đổi sang tài khoản giữ tên (vai trò `cam`) mà lệnh mẫu vẫn
`--user tsudev-tsudev` ⇒ 4 phiên ghi GitHub bằng tài khoản `cam`, 2 PR gộp vào `main` tsudisk. Quy tắc chữ không đủ -
hook này chặn bằng máy (AGENT_PROTOCOL.md 6.3, ADR-0004/0005).

Lệnh ghi (mỗi đoạn tách bởi ; && || | xuống dòng): `git push`; `gh pr create|merge|review|comment|close|reopen|edit|ready`;
`gh issue create|comment|close|reopen|edit|delete`; `gh release create|edit|delete|upload`; `gh repo create|edit|rename|
delete|fork|archive`; `gh workflow run|enable|disable`; `gh run rerun|cancel`; `gh secret|variable set|delete`;
`gh label create|edit|delete`; `gh ruleset`/`gh api` có -X/--method khác GET hoặc có -f/-F/--field/--raw-field/--input;
`gh auth switch`.

Quyết định (nguồn: bảng nhãn → login thật → vai trò do `kiem-tai-khoan-may.sh` in, đệm 300 giây khi đạt):
  - `GH_TOKEN=$(gh auth token --user <nhãn>)` (trong đoạn hoặc `export` trước đó trong lệnh):
      agent ⇒ cho; nguoi-duyet ⇒ chỉ `gh pr review ... --approve`; ngoai-pham-vi ⇒ cho (chủ đích, hệ khác);
      cam / không có trong bảng ⇒ CHẶN.
  - `gh auth switch --user <nhãn>` ⇒ chỉ cho nhãn vai trò agent.
  - GH_TOKEN/GITHUB_TOKEN lấy từ nguồn khác (tệp `.env`, `tsu-kv chay`) ⇒ không xác định được ⇒ cho (token do chủ dự án cấp
    theo ADR-0003); ghi rõ giới hạn trong README.
  - Không chỉ định token (dùng tài khoản active, gồm `git push` qua `gh auth git-credential`): `kiem-tai-khoan-may.sh` phải
    thoát 0, nếu không ⇒ CHẶN.
  - Không tìm thấy `kiem-tai-khoan-may.sh` hoặc nó thoát 2 ⇒ CHẶN (fail-closed).

Biến môi trường: KIEM_TAI_KHOAN_MAY_SH (đường dẫn script), GHI_GITHUB_GUARD_CACHE (tệp đệm), GHI_GITHUB_GUARD_TTL (giây).
Không đọc/in token: script chỉ gọi `gh api user` với token của từng nhãn.
"""
import json
import os
import re
import shlex
import subprocess
import sys
import time

TTL = int(os.environ.get("GHI_GITHUB_GUARD_TTL", "300"))
CACHE = os.environ.get("GHI_GITHUB_GUARD_CACHE",
                       os.path.expanduser("~/.cache/tsumind/ghi-github-guard.json"))

GH_GHI = {
    "pr": {"create", "merge", "review", "comment", "close", "reopen", "edit", "ready"},
    "issue": {"create", "comment", "close", "reopen", "edit", "delete", "transfer", "pin", "unpin", "lock", "unlock"},
    "release": {"create", "edit", "delete", "upload", "delete-asset"},
    "repo": {"create", "edit", "rename", "delete", "fork", "archive", "unarchive", "sync"},
    "workflow": {"run", "enable", "disable"},
    "run": {"rerun", "cancel", "delete"},
    "secret": {"set", "delete", "remove"},
    "variable": {"set", "delete", "remove"},
    "label": {"create", "edit", "delete", "clone"},
    "cache": {"delete"},
}
TOKEN_USER = re.compile(r'\b(?:export\s+)?(GH_TOKEN|GITHUB_TOKEN)=["\']?\$\(\s*gh\s+auth\s+token\s+(?:--user|-u)\s+([\w.-]+)\s*\)')
TOKEN_ACTIVE = re.compile(r'\b(?:export\s+)?(GH_TOKEN|GITHUB_TOKEN)=["\']?\$\(\s*gh\s+auth\s+token\s*\)')
TOKEN_KHAC = re.compile(r'\b(?:export\s+)?(GH_TOKEN|GITHUB_TOKEN)=')


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                             "permissionDecisionReason": "[Tài khoản ghi GitHub] " + reason}},
                     ensure_ascii=False))
    sys.exit(0)


def doan(lenh):
    """Tách lệnh thành các đoạn theo ; && || | và xuống dòng (đủ cho mẫu lệnh của agent; không phải trình thông dịch)."""
    return [d.strip() for d in re.split(r'\|\||&&|[;|\n]', lenh) if d.strip()]


def tu(d):
    d = re.sub(r'\$\([^()]*\)', 'SUBST', d)  # `GH_TOKEN=$(gh auth token --user X)` là MỘT từ gán biến
    try:
        return shlex.split(d, comments=True)
    except ValueError:
        return d.split()


def bo_gan_bien(ws):
    i = 0
    while i < len(ws) and re.match(r'^[A-Za-z_][A-Za-z0-9_]*=', ws[i]):
        i += 1
    if i < len(ws) and ws[i] in ("env", "command", "exec", "time", "nice", "sudo"):
        return bo_gan_bien(ws[i + 1:])
    return ws[i:]


def la_ghi(d):
    """Trả (loại, chi_tiết) nếu đoạn là thao tác ghi GitHub, None nếu không."""
    ws = bo_gan_bien(tu(d))
    if not ws:
        return None
    if ws[0] == "git":
        # bỏ cờ và đối số của -C <dir> / -c k=v
        sach, bo = [], False
        for w in ws[1:]:
            if bo:
                bo = False
                continue
            if w in ("-C", "-c", "--git-dir", "--work-tree"):
                bo = True
                continue
            if w.startswith("-"):
                continue
            sach.append(w)
        return ("git push", ws) if sach[:1] == ["push"] else None
    if ws[0] != "gh":
        return None
    a = [w for w in ws[1:] if not w.startswith("-")]
    if not a:
        return None
    if a[0] == "auth":
        return ("gh auth switch", ws) if a[1:2] == ["switch"] else None
    if a[0] == "api":
        method = "GET"
        for i, w in enumerate(ws):
            if w in ("-X", "--method") and i + 1 < len(ws):
                method = ws[i + 1].upper()
            elif w.startswith("--method="):
                method = w.split("=", 1)[1].upper()
            elif w.startswith("-X") and len(w) > 2:
                method = w[2:].upper()
        co_truong = any(w in ("-f", "-F", "--field", "--raw-field", "--input") or
                        w.startswith(("--field=", "--raw-field=", "--input=")) for w in ws)
        if method != "GET" or co_truong:
            return ("gh api " + (method if method != "GET" else "POST"), ws)
        return None
    if a[0] == "ruleset":
        return None  # chỉ list/view/check
    if a[0] in GH_GHI and len(a) > 1 and a[1] in GH_GHI[a[0]]:
        return ("gh %s %s" % (a[0], a[1]), ws)
    return None


def tim_script(cwd):
    ung_vien = [os.environ.get("KIEM_TAI_KHOAN_MAY_SH", ""),
                os.path.expanduser("~/.claude/hooks/kiem-tai-khoan-may.sh")]
    try:
        goc = subprocess.run(["git", "-C", cwd or ".", "rev-parse", "--show-toplevel"], capture_output=True,
                             text=True, timeout=5).stdout.strip()
    except Exception:
        goc = ""
    if goc:
        ung_vien += [os.path.join(goc, ".standards", "scripts", "kiem-tai-khoan-may.sh"),
                     os.path.join(goc, "scripts", "kiem-tai-khoan-may.sh")]
    for p in ung_vien:
        if p and os.path.isfile(p):
            return p
    return None


def bang_tai_khoan(cwd):
    """(mã thoát, {nhãn: vai trò}, nhãn active, thông báo lỗi). Đệm khi mã thoát 0."""
    try:
        with open(CACHE, encoding="utf-8") as f:
            c = json.load(f)
        if c.get("rc") == 0 and time.time() - c.get("ts", 0) < TTL:
            return 0, c["vai"], c["active"], ""
    except Exception:
        pass
    sc = tim_script(cwd)
    if not sc:
        return 2, {}, "", ("không tìm thấy kiem-tai-khoan-may.sh (cài: install -m 700 scripts/kiem-tai-khoan-may.sh "
                           "~/.claude/hooks/ - scripts/agent-hooks/README.md)")
    try:
        env = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
        # 60 giây: `gh auth status` tự kiểm từng token qua mạng; mạng chậm đo 05/12/2026 tới 32-42 giây ⇒ 25 giây chặn nhầm mọi lệnh
        # ghi. Vẫn fail-closed khi quá hạn.
        r = subprocess.run(["bash", sc], capture_output=True, text=True, timeout=60, env=env)
    except Exception as e:
        return 2, {}, "", "chạy %s lỗi: %s" % (sc, type(e).__name__)
    vai, active = {}, ""
    for dong in r.stdout.splitlines():
        p = dong.split()
        if len(p) >= 3 and p[2] in ("agent", "cam", "ngoai-pham-vi", "nguoi-duyet", "ngoai"):
            vai[p[0]] = p[2]
            if len(p) >= 4 and p[3] == "ACTIVE":
                active = p[0]
    loi = " ".join(l.strip() for l in (r.stderr or "").splitlines() if l.strip())[:300]
    if r.returncode == 0:
        try:
            os.makedirs(os.path.dirname(CACHE), mode=0o700, exist_ok=True)
            with open(CACHE, "w", encoding="utf-8") as f:
                json.dump({"ts": time.time(), "rc": 0, "vai": vai, "active": active}, f)
        except Exception:
            pass
    return r.returncode, vai, active, loi


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    if data.get("tool_name") != "Bash":
        sys.exit(0)
    lenh = (data.get("tool_input") or {}).get("command") or ""
    if not re.search(r'\b(git|gh)\b', lenh):
        sys.exit(0)
    cwd = data.get("cwd") or os.getcwd()

    doans = doan(lenh)
    ghi = []
    nhan_export = None  # nhãn từ `export GH_TOKEN=$(gh auth token --user X)` trước đó
    khac_export = False
    for d in doans:
        m = TOKEN_USER.search(d)
        la_export = d.lstrip().startswith("export ")
        k = la_ghi(d)
        if k:
            if m:
                nhan = m.group(2)
            elif TOKEN_ACTIVE.search(d):
                nhan = None
            elif TOKEN_KHAC.search(d):
                nhan = "<khac>"
            elif nhan_export is not None:
                nhan = nhan_export
            elif khac_export:
                nhan = "<khac>"
            else:
                nhan = None
            ghi.append((k[0], k[1], nhan))
        elif la_export:
            if m:
                nhan_export = m.group(2)
            elif TOKEN_ACTIVE.search(d):
                nhan_export = None
            elif TOKEN_KHAC.search(d):
                khac_export = True
    if not ghi:
        sys.exit(0)

    rc, vai, active, loi = bang_tai_khoan(cwd)
    if rc == 2 or (not vai and rc != 0):
        deny("không xác minh được tài khoản máy (fail-closed): %s. Dừng mọi thao tác ghi GitHub, báo chủ dự án." % (
            loi or "kiem-tai-khoan-may.sh thoát %d" % rc))

    for loai, ws, nhan in ghi:
        if loai == "gh auth switch":
            dich = None
            for i, w in enumerate(ws):
                if w in ("--user", "-u") and i + 1 < len(ws):
                    dich = ws[i + 1]
            if not dich or vai.get(dich) != "agent":
                deny("`gh auth switch` chỉ được sang nhãn vai trò `agent` (nhãn '%s' vai trò '%s'). Tài khoản active MUST là "
                     "agent (ADR-0005 mục 2.1)." % (dich or "?", vai.get(dich or "", "không có trong bảng")))
            continue
        if nhan == "<khac>":
            continue
        if nhan is None:
            if rc != 0:
                deny("`%s` dùng tài khoản ACTIVE nhưng kiem-tai-khoan-may.sh KHÔNG ĐẠT (active '%s' vai trò '%s'): %s. "
                     "KHÔNG ghi GitHub - báo chủ dự án sửa tài khoản (STATE sự cố 03/12/2026)." % (
                         loai, active or "?", vai.get(active, "?"), loi or "thoát %d" % rc))
            continue
        v = vai.get(nhan)
        if v == "agent" or v == "ngoai-pham-vi":
            continue
        if v == "nguoi-duyet":
            if loai == "gh pr review" and ("--approve" in ws or "-a" in ws):
                continue
            deny("nhãn '%s' là `nguoi-duyet`: chỉ dùng cho `gh pr review <n> --approve` trong rào chắn ADR-0005, không cho `%s`."
                 % (nhan, loai))
        deny("`%s` bằng nhãn gh '%s' vai trò '%s' - KHÔNG được ghi GitHub. Lệnh ghi dùng "
             "`GH_TOKEN=$(gh auth token --user <nhãn vai trò agent>)` (hiện: %s)." % (
                 loai, nhan, v or "không có trong danh sách tài khoản máy",
                 ", ".join(k for k, x in vai.items() if x == "agent") or "không có nhãn agent nào"))
    sys.exit(0)


if __name__ == "__main__":
    main()
