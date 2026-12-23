#!/usr/bin/env python3
"""Kiem thu ghi-github-guard.py bang script kiem-tai-khoan-may GIA (khong goi gh that). In "N/N dat"."""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import json
import os
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
HOOK = os.path.join(HERE, "ghi-github-guard.py")
d = tempfile.mkdtemp()
SC = os.path.join(d, "kiem.sh")
DEM = os.path.join(d, "dem")

BANG = """nhãn gh                     login thật                 vai trò       active
tsumind-dev               tsumind-dev               agent          %s
tsudev-tsudev                tsudev-tsudev                cam            %s
dieuhanhcongviecxanuicam     dieuhanhcongviecxanuicam     ngoai-pham-vi
nguyentrangtinhsu            nguyentrangtinhsu            nguoi-duyet
"""


def dat_may(active_agent=True, rc=None):
    bang = BANG % (("ACTIVE", "") if active_agent else ("", "ACTIVE"))
    ma = rc if rc is not None else (0 if active_agent else 1)
    with open(SC, "w") as f:
        f.write("#!/usr/bin/env bash\necho x >> '%s'\ncat <<'B'\n%sB\n" % (DEM, bang))
        if ma == 0:
            f.write("echo 'kiem-tai-khoan-may: OK.'\n")
        else:
            f.write("echo '  LỖI: tài khoản active sai' >&2\n")
        f.write("exit %d\n" % ma)
    for p in (os.path.join(d, "cache.json"),):
        if os.path.exists(p):
            os.remove(p)


ok = total = 0


def chay(lenh, tool="Bash"):
    env = dict(os.environ, KIEM_TAI_KHOAN_MAY_SH=SC, GHI_GITHUB_GUARD_CACHE=os.path.join(d, "cache.json"),
               HOME=d)
    r = subprocess.run([sys.executable, "-I", HOOK], input=json.dumps(
        {"tool_name": tool, "tool_input": {"command": lenh}, "cwd": d}), capture_output=True, text=True, env=env)
    return "deny" if '"deny"' in r.stdout else "cho"


def check(ten, lenh, mong, tool="Bash"):
    global ok, total
    total += 1
    kq = chay(lenh, tool)
    ok += kq == mong
    print(("dat   " if kq == mong else "TRUOT ") + "%s (%s, mong %s)" % (ten, kq, mong))


A = "GH_TOKEN=$(gh auth token --user tsumind-dev) "
CAM = "GH_TOKEN=$(gh auth token --user tsudev-tsudev) "
DUYET = "GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) "

dat_may(active_agent=True)
check("lệnh đọc không bị chạm", "gh pr list && git status && gh api repos/o/r", "cho")
check("Read không phải Bash", "git push", "cho", tool="Read")
check("git push, active agent", "git push -u origin nhanh", "cho")
check("nhãn agent gộp PR", A + "gh pr merge 5 --squash", "cho")
check("nhãn cam gộp PR ⇒ chặn (sự cố 03/12)", CAM + "gh pr merge 5 --squash", "deny")
check("nhãn cam tạo PR sau && ⇒ chặn", "cd x && " + CAM + "gh pr create --fill", "deny")
check("nhãn cam qua export ⇒ chặn", "export " + CAM.strip() + "; gh release create v1", "deny")
check("nhãn cam git push ⇒ chặn", CAM + "git push origin main", "deny")
check("nhãn cam chỉ đọc ⇒ cho", CAM + "gh pr list", "cho")
check("nhãn lạ ⇒ chặn", "GH_TOKEN=$(gh auth token --user b4djl1h) gh pr comment 1 -b x", "deny")
check("người duyệt Approve ⇒ cho", DUYET + "gh pr review 7 --approve", "cho")
check("người duyệt gộp ⇒ chặn", DUYET + "gh pr merge 7", "deny")
check("người duyệt comment review ⇒ chặn", DUYET + "gh pr review 7 --comment -b x", "deny")
check("ngoai-pham-vi chỉ định rõ ⇒ cho", "GH_TOKEN=$(gh auth token --user dieuhanhcongviecxanuicam) gh pr create", "cho")
check("gh api PATCH bằng cam ⇒ chặn", CAM + "gh api -X PATCH repos/o/r -f x=1", "deny")
check("gh api -f (POST ngầm) bằng cam ⇒ chặn", CAM + "gh api repos/o/r/issues -f title=x", "deny")
check("gh api GET bằng cam ⇒ cho", CAM + "gh api repos/o/r --jq .name", "cho")
check("gh auth switch sang cam ⇒ chặn", "gh auth switch --user tsudev-tsudev", "deny")
check("gh auth switch sang agent ⇒ cho", "gh auth switch --user tsumind-dev", "cho")
check("token nguồn khác (tsu-kv/.env) ⇒ cho", 'GH_TOKEN="$TOKEN_CI" gh workflow run ci.yml', "cho")
check("git -C dir push active agent ⇒ cho", "git -C /tmp/x push", "cho")

n0 = sum(1 for _ in open(DEM))
chay("git push"); chay("gh pr create")
total += 1
n1 = sum(1 for _ in open(DEM))
ok += n1 == n0
print(("dat   " if n1 == n0 else "TRUOT ") + "đệm 300 giây: không chạy lại script khi đã đạt (%d ⇒ %d)" % (n0, n1))

dat_may(active_agent=False)
check("active = cam: git push ⇒ chặn", "git push", "deny")
check("active = cam: gh pr create không token ⇒ chặn", "gh pr create --fill", "deny")
check("active = cam: GH_TOKEN=$(gh auth token) ⇒ chặn", "GH_TOKEN=$(gh auth token) gh pr merge 1", "deny")
check("active = cam: nhãn agent chỉ định rõ ⇒ cho", A + "gh pr create --fill", "cho")
n0 = sum(1 for _ in open(DEM))
chay("git push"); chay("git push")
total += 1
n1 = sum(1 for _ in open(DEM))
ok += n1 == n0 + 2
print(("dat   " if n1 == n0 + 2 else "TRUOT ") + "không đệm kết quả trượt (%d ⇒ %d)" % (n0, n1))

dat_may(rc=2)
check("script thoát 2 ⇒ chặn mọi lệnh ghi (fail-closed)", A + "gh pr create", "deny")
os.remove(SC)
check("thiếu script ⇒ chặn (fail-closed)", "git push", "deny")

print("%d/%d dat" % (ok, total))
sys.exit(0 if ok == total else 1)
