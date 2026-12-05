#!/usr/bin/env python3
"""Kiểm thử ap-mau-quyen.py (HD-0002) trên tệp cấu hình GIẢ trong thư mục tạm (biến CLAUDE_SETTINGS) - không chạm cấu hình máy."""
import json
import os
import shutil
import subprocess
import sys
import tempfile

TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ap-mau-quyen.py")
GOC_REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAU = os.path.join(GOC_REPO, "templates", "claude-permissions.json")
fail = 0


def ca(ten, dk):
    global fail
    print(("ĐẠT " if dk else "TRƯỢT ") + ten)
    if not dk:
        fail += 1


def chay(p, *a):
    env = dict(os.environ, CLAUDE_SETTINGS=p, HOME=os.path.dirname(p))
    return subprocess.run([sys.executable, "-I", TOOL, *a], capture_output=True, text=True, env=env)


mau_day = json.load(open(MAU, encoding="utf-8"))
mau = mau_day["permissions"]
with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "settings.json")
    goc = {"env": {"X": "1"}, "permissions": {
        "allow": ["Bash(ls)", "Bash(ls)", "GH_TOKEN=$(gh auth token) gh pr view", "Bash(*)", "Bash(gh pr merge:*)"],
        "deny": ["Bash(rm *)"]}}
    json.dump(goc, open(p, "w"))
    r = chay(p, "--kiem")
    ca("--kiem lệch mẫu ⇒ thoát 1, in đúng một dòng !", r.returncode == 1 and r.stdout.count("! python3") == 1)
    ca("--kiem không ghi", json.load(open(p)) == goc)
    r = chay(p)
    ca("xem trước thoát 0, không ghi", r.returncode == 0 and json.load(open(p)) == goc)
    ca("xem trước báo SAI-KHUON, TRUNG, QUA-RONG", all(m in r.stdout for m in ("SAI-KHUON", "TRUNG", "QUA-RONG")))
    r = chay(p, "--ghi", "--kiem")
    ca("--ghi cùng --kiem ⇒ thoát 4", r.returncode == 4)
    r = chay(p, "--ghi")
    sau = json.load(open(p))
    al = sau["permissions"]["allow"]
    ca("--ghi thoát 0", r.returncode == 0)
    ca("--ghi giữ khoá khác (env)", sau.get("env") == {"X": "1"})
    ca("--ghi gỡ sai khuôn + QUA-RONG + allow rộng đã thay", not any(x in al for x in
       ("GH_TOKEN=$(gh auth token) gh pr view", "Bash(*)", "Bash(gh pr merge:*)")))
    ca("--ghi không để trùng", len(al) == len(set(al)) and al.count("Bash(ls)") == 1)
    ca("--ghi thêm đủ allow/deny của mẫu", set(mau["allow"]) <= set(al) and set(mau["deny"]) <= set(sau["permissions"]["deny"]))
    ca("--ghi tạo sao lưu", any(f.startswith("settings.json.bak-") for f in os.listdir(d)))
    ca("--ghi quyền 600", os.stat(p).st_mode & 0o777 == 0o600)
    hk = os.path.join(d, ".claude", "hooks")
    qg = os.path.join(hk, "quyen-guard.py")
    ca("--ghi cài tệp hook (KN-0028): có quyen-guard + kiem-tai-khoan-may.sh, quyền 755, không chép test",
       os.path.isfile(qg) and os.path.isfile(os.path.join(hk, "kiem-tai-khoan-may.sh"))
       and os.stat(qg).st_mode & 0o777 == 0o755 and not any(f.startswith("test-") for f in os.listdir(hk)))
    ca("--ghi cài tệp TRƯỚC rồi mới đăng ký quyen-guard.py", any("quyen-guard.py" in h.get("command", "")
       for e in sau.get("hooks", {}).get("PreToolUse", []) for h in e.get("hooks", [])))
    r = chay(p, "--kiem")
    ca("sau --ghi, --kiem thoát 0", r.returncode == 0)
    with open(qg, "a") as f:
        f.write("# ban cai cu\n")
    r = chay(p, "--kiem")
    ca("bản cài khác repo ⇒ --kiem thoát 1, báo tệp-hook", r.returncode == 1 and "tệp-hook quyen-guard.py" in r.stdout
       and "sha256" in r.stdout and "dòng diff" in r.stdout)
    chay(p, "--ghi")
    ban_main = subprocess.run(["git", "-C", GOC_REPO, "show", "origin/main:scripts/agent-hooks/quyen-guard.py"], capture_output=True).stdout
    ca("--ghi cài lại đúng nội dung origin/main (không phải cây làm việc - rà opus #312)", open(qg, "rb").read() == ban_main)
    sau = json.load(open(p))
    r = chay(p, "--ghi")
    ca("chạy lại --ghi không đổi gì (idempotent)", json.load(open(p)) == sau)
    ca("--ghi thêm đủ autoMode.allow của mẫu (XD-0006)",
       set(mau_day["autoMode"]["allow"]) <= set(sau.get("autoMode", {}).get("allow", [])))
    ca("--ghi đặt attribution theo mẫu (HD-0017)", sau.get("attribution") == mau_day["attribution"])

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "settings.json")
    tay = "Dòng thêm tay cho duyet-pr.py (XD-0006)"
    json.dump({"autoMode": {"allow": [tay]}, "attribution": {"commit": "x"}}, open(p, "w"))
    r = chay(p, "--ghi")
    sau = json.load(open(p))
    ca("dòng autoMode.allow thêm tay được giữ + báo", tay in sau["autoMode"]["allow"] and "ngoài mẫu" in r.stdout)
    ca("attribution khác mẫu được sửa", sau["attribution"] == mau_day["attribution"])
    cu = ("Owner standing authorization 04/12/2026 (ADR-0022): dismissing Dependabot, code-scanning and secret-scanning alerts with "
          "`gh api -X PATCH` and a real reason recorded in the repo's THREAT_MODEL.md or PR; secret-scanning alerts only after the leaked "
          "credential has been revoked (SECURITY_BASELINE 9.2).")
    json.dump({"autoMode": {"allow": [cu]}}, open(p, "w"))
    chay(p, "--ghi")
    ca("dòng autoMode mẫu cũ (BO_AUTOMODE) được gỡ", cu not in json.load(open(p))["autoMode"]["allow"])
    xau = ["gh pr merge (optionally prefixed GH_TOKEN=$(gh auth token --user tsudev-tsudev), including x",
           "Creating new public repos inside the tsudev-org GitHub org only (never under tsudev-tsudev)"]
    giu = "Dòng hợp lệ thêm tay"
    json.dump({"autoMode": {"allow": ["$defaults", giu, giu] + xau}}, open(p, "w"))
    r = chay(p, "--ghi")
    al = json.load(open(p))["autoMode"]["allow"]
    ca("gỡ dòng trái quy tắc theo tiền tố (13.41.1)", not any(x in al for x in xau))
    ca("gỡ dòng trùng, giữ $defaults không báo", al.count(giu) == 1 and "$defaults" in al and "$defaults" not in r.stdout)
    json.dump({"autoMode": {"allow": ["Viec khac tren tsudev-org/abc"]}}, open(p, "w"))
    r = chay(p)
    ca("dòng còn chứa chuỗi lỗi thời ⇒ cảnh báo mức cao (LO-0017)", "!! autoMode.allow LỖI THỜI" in r.stdout)
    sai = {"autoMode": {"allow": "mot chuoi"}}
    json.dump(sai, open(p, "w"))
    r = chay(p, "--ghi")
    ca("autoMode.allow sai kiểu ⇒ thoát 2, không ghi", r.returncode == 2 and json.load(open(p)) == sai)

with tempfile.TemporaryDirectory() as d:  # LO-0016: chạy bản sao ở ~/.claude/hooks/
    hooks = os.path.join(d, ".claude", "hooks")
    os.makedirs(hooks)
    ban_sao = os.path.join(hooks, "ap-mau-quyen.py")
    shutil.copy(TOOL, ban_sao)
    p = os.path.join(d, "settings.json")
    json.dump({}, open(p, "w"))
    env = dict(os.environ, CLAUDE_SETTINGS=p, HOME=d)
    r = subprocess.run([sys.executable, "-I", ban_sao], capture_output=True, text=True, env=env)
    ca("bản sao không thấy repo ⇒ thoát 2, không traceback, có lệnh đúng",
       r.returncode == 2 and "Traceback" not in r.stderr and "scripts/agent-hooks/ap-mau-quyen.py --ghi" in r.stdout)
    os.makedirs(os.path.join(d, "projects", "tsudev-standards"))
    os.symlink(GOC_REPO, os.path.join(d, "projects", "tsudev-standards", "tsudev-standards"))
    r = subprocess.run([sys.executable, "-I", ban_sao], capture_output=True, text=True, env=env)
    ca("bản sao dò được repo ở ~/projects ⇒ xem trước thoát 0", r.returncode == 0 and "+ allow" in r.stdout)

print(("ĐẠT" if fail == 0 else "TRƯỢT") + ": %d ca trượt" % fail)
sys.exit(1 if fail else 0)
