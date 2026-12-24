#!/usr/bin/env bash
# Kiểm thử nap-cloudflare-website.sh với gh và curl giả trong terminal giả (không mạng, token giả).
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 1
exec python3 -I - "$PWD/scripts/nap-cloudflare-website.sh" <<'PY'
import datetime, json, os, pathlib, pty, sys, tempfile

SCRIPT = sys.argv[1]
TK, TOKEN = "a" * 32, "test-token-not-real-" + "x" * 20
GH = r'''#!/usr/bin/env python3
import os, sys
a = " ".join(sys.argv[1:]); t = os.environ["THU"]
if a.startswith("auth token"): print("nhan"); sys.exit()
if "deployment-branch-policies" in a: print(os.environ["NHANH"]); sys.exit()
if "deploy-website.yml" in a and a.startswith("api"): print("env:\n  GHIM_ACCOUNT_ID: " + "a" * 32); sys.exit()
v = sys.stdin.read() if a.startswith("secret set") else ""
open(t + "/ghi", "a").write(a + "|" + v + "\n")
'''
CURL = r'''#!/usr/bin/env python3
import os, sys
t = os.environ["THU"]; open(t + "/argv", "a").write(" ".join(sys.argv) + "\n"); sys.stdin.read()
print(open(t + ("/verify" if sys.argv[-1].endswith("verify") else "/scripts")).read())
'''
hong = 0

def chay(ten, ma, chu, ghi, *, han=20, nhanh="branch:main", scripts=True, token=TOKEN, agent=False, repo=("o/a", "o/b")):
    global hong
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t); (p / "bin").mkdir()
        for n, nd in (("gh", GH), ("curl", CURL)):
            (p / "bin" / n).write_text(nd); (p / "bin" / n).chmod(0o755)
        h = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=han or 0)
        r = {"status": "active"} | ({"expires_on": h.strftime("%Y-%m-%dT%H:%M:%SZ")} if han else {})
        (p / "verify").write_text(json.dumps({"success": True, "result": r}))
        (p / "scripts").write_text(json.dumps({"success": scripts}))
        env = {"PATH": f"{t}/bin:{os.environ['PATH']}", "HOME": t, "THU": t, "NHANH": nhanh} | ({"CLAUDECODE": "1"} if agent else {})
        pid, fd = pty.fork()
        if pid == 0:
            os.execve(SCRIPT, [SCRIPT, *repo], env)
        ra, gui = b"", False
        while True:
            try: x = os.read(fd, 4096)
            except OSError: break
            if not x: break
            ra += x
            if not gui and "không hiện gì".encode() in ra:
                os.write(fd, token.encode() + b"\n"); gui = True
        kq = os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1]); ra = ra.decode()
        nd = (p / "ghi").read_text() if (p / "ghi").exists() else ""
        argv = (p / "argv").read_text() if (p / "argv").exists() else ""
        ok = kq == ma and chu in ra and (nd.count("\n") == ghi) and TOKEN not in ra + argv
        if ghi:
            ok = ok and nd.count("|" + TOKEN + "\n") == 2 and nd.count("|" + TK + "\n") == 2 and "variable set WEBSITE_DEPLOY" in nd
        print(("ĐẠT   " if ok else "TRƯỢT ") + ten + ("" if ok else f" (mã {kq})\n{ra}\n{nd}"))
        hong += not ok

chay("đủ điều kiện: nạp hai repo, token không lộ ra màn hình hay dòng lệnh", 0, "Nhắn agent", 8)
chay("agent chạy thì từ chối", 1, "chỉ chủ dự án chạy", 0, agent=True)
chay("Environment không giới hạn nhánh main", 1, "phải chỉ cho nhánh main", 0, nhanh="")
chay("token không có hạn", 1, "không có hạn", 0, han=None)
chay("token hạn quá dài", 1, "tối đa 30 ngày", 0, han=90)
chay("token của tài khoản khác", 1, "tài khoản ghim", 0, scripts=False)
chay("token chép thiếu", 1, "sai khuôn", 0, token="ngan")
chay("tên repo sai", 1, "sai khuôn", 0, repo=("o/a;x",))
sys.exit(1 if hong else 0)
PY
