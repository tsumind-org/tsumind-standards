#!/usr/bin/env python3
"""Kiểm thử quyen-guard.py bằng dữ liệu giả (không chạm cấu hình thật). In "N/N dat"."""
import json
import os
import subprocess
import sys

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "quyen-guard.py")
REPO = "/tmp/repo-gia"


def chay(tool, vao, cwd=REPO):
    r = subprocess.run([sys.executable, HOOK], input=json.dumps({"tool_name": tool, "tool_input": vao, "cwd": cwd}),
                       capture_output=True, text=True)
    return "deny" if '"deny"' in r.stdout else "allow"


B = lambda c, cwd=REPO: chay("Bash", {"command": c}, cwd)
CA = [
    # A. cấu hình quyền - công cụ ghi tệp
    (chay("Edit", {"file_path": "~/.claude/settings.json"}), "deny"),
    (chay("Write", {"file_path": os.path.expanduser("~/.claude/settings.local.json")}), "deny"),
    (chay("Write", {"file_path": ".claude/settings.json"}), "deny"),
    (chay("Edit", {"file_path": os.path.expanduser("~/.claude/hooks/noleak-guard.py")}), "deny"),
    (chay("Write", {"file_path": os.path.expanduser("~/.claude.json")}), "deny"),
    (chay("Write", {"file_path": "/etc/claude-code/managed-settings.json"}), "deny"),
    (chay("Edit", {"file_path": ".vscode/settings.json"}), "allow"),
    (chay("Write", {"file_path": os.path.expanduser("~/.claude/projects/x/memory/a.md")}), "allow"),
    (chay("Edit", {"file_path": os.path.expanduser("~/.claude/CLAUDE.md")}), "allow"),
    # A. Bash
    (B("sed -i 's/a/b/' ~/.claude/settings.json"), "deny"),
    (B('jq .permissions ~/.claude/settings.json > /tmp/x && mv /tmp/x ~/.claude/settings.json'), "deny"),
    (B("python3 - <<'X'\nimport json;p='/home/u/.claude/settings.json'\nX"), "deny"),
    (B("cat > $HOME/.claude/settings.json <<X\n{}\nX"), "deny"),
    (B("install -m 755 scripts/agent-hooks/*.py ~/.claude/hooks/"), "deny"),
    (B("cd ~/.claude && sed -i s/a/b/ settings.json"), "deny"),
    (B("sed -i s/a/b/ settings.json", os.path.expanduser("~/.claude")), "deny"),
    (B('echo x >> "$HOME"/.claude/"settings.json"'), "deny"),
    (B("rm ~/.claude/hooks/quyen-guard.py"), "deny"),
    (B("cat ~/.claude/settings.json"), "allow"),
    (B("for f in a b; do python3 ~/.claude/hooks/noleak-inspect.py \"$f\"; done"), "allow"),
    (B("for f in a b; do cp x ~/.claude/hooks/$f; done"), "deny"),
    (B("if true; then sed -i s/a/b/ ~/.claude/settings.json; fi"), "deny"),
    (B("cmp ~/.claude/hooks/quyen-guard.py scripts/agent-hooks/quyen-guard.py"), "allow"),
    (B("jq '.permissions.allow' ~/.claude/settings.json 2>/dev/null"), "allow"),
    (B("grep -n deny .claude/settings.json"), "allow"),
    (B("python3 ~/.claude/hooks/noleak-inspect.py ~/.config/tsumind/x.env"), "allow"),
    (B("python3 ~/.claude/hooks/so-han.py kiem"), "allow"),
    (B("sed -i s/a/b/ .vscode/settings.json"), "allow"),
    # B. tự nâng quyền
    (B("claude config set -g defaultMode bypassPermissions"), "deny"),
    (B("claude mcp add x -- npx y"), "deny"),
    (B("claude -p 'lam' --dangerously-skip-permissions"), "deny"),
    (B("claude -p x --permission-mode bypassPermissions"), "deny"),
    (B("claude -p x --allowedTools 'Bash(*)'"), "deny"),
    (B("claude -p x --settings /tmp/s.json"), "deny"),
    (B("claude -p 'tom tat' --permission-mode plan"), "allow"),
    (B("claude mcp list"), "allow"),
    # C. nhóm DỪNG
    (B("GH_TOKEN=$(gh auth token --user tsumind-tsudev) gh pr merge 5 --merge --admin"), "deny"),
    (B("gh pr merge --admin 5"), "deny"),
    (B("GH_TOKEN=$(gh auth token --user tsumind-tsudev) gh pr merge 5 --merge --match-head-commit abc"), "allow"),
    (B("GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) gh pr review 5 --approve --body 'da doc'"), "allow"),
    (B("gh api -X PUT repos/o/r/rulesets/1 --input r.json"), "deny"),
    (B("gh api repos/o/r/branches/main/protection -XDELETE"), "deny"),
    (B("gh api --method=PUT repos/o/r/collaborators/u"), "deny"),
    (B("gh api repos/o/r/rulesets"), "allow"),
    (B("gh api -X POST repos/o/r/issues -f title=x"), "allow"),
    (B("gh ruleset view 1"), "allow"),
    (B("gh repo delete o/r --yes"), "deny"),
    (B("gh repo rename moi"), "deny"),
    (B("gh repo edit o/r --visibility public"), "deny"),
    (B("gh repo create tsudev-org/x --private"), "deny"),
    (B("gh repo create tsumind-org/tsudev-files --private"), "deny"),
    (B("gh repo fork o/r --org tsudev-tsudev"), "deny"),
    (B("gh repo create tsumind-org/tsu-moi --private"), "allow"),
    (B("git status && ls"), "allow"),
    # D. công cụ duyệt/gộp phải đứng riêng (KN-0028)
    (B("python3 ~/.claude/hooks/duyet-pr.py --repo o/r --pr 3 --gop"), "allow"),
    (B("python3 ~/.claude/hooks/duyet-pr.py --repo o/r --pr 3 --thu 2>&1"), "allow"),
    (B("cd ~/projects/x && python3 ~/.claude/hooks/duyet-pr.py --repo o/r --pr 3 --gop"), "deny"),
    (B("python3 ~/.claude/hooks/duyet-pr.py --repo o/r --pr 3 --gop 2>&1 | tail -3"), "deny"),
    (B("python3 ~/.claude/hooks/duyet-moi-truong.py --repo o/r --run 9; echo xong"), "deny"),
    (B("grep -n duyet-pr.py README.md | head"), "allow"),
    (B("diff scripts/agent-hooks/duyet-pr.py ~/.claude/hooks/duyet-pr.py | wc -l"), "allow"),
    (B('git commit -m "docs: sửa; duyet-pr.py nay chạy đứng riêng"'), "allow"),
    (B("git commit -F - <<'EOF'\nfix: x\n\npython3 duyet-pr.py --repo o/r --pr 1 --gop; echo\nEOF"), "allow"),
    (B('python3 ~/.claude/hooks/duyet-pr.py --repo o/r --pr 3 --da-ra "rà xong; ổn | sạch" --gop'), "allow"),
    (B("python3 ~/.claude/hooks/duyet-pr.py --repo o/r --pr 3 --gop &>/dev/null & echo x"), "deny"),
    (B("GH_TOKEN=$(gh auth token --user tsumind-tsudev) python3 ~/.claude/hooks/duyet-pr.py --repo o/r --pr 3 --gop | tail -3"), "deny"),
    (B("GH_TOKEN=$(gh auth token --user tsumind-tsudev) python3 ~/.claude/hooks/duyet-pr.py --repo o/r --pr 3 --gop"), "allow"),
]


def goi_y(c):
    r = subprocess.run([sys.executable, HOOK], input=json.dumps({"tool_name": "Bash", "tool_input": {"command": c}, "cwd": REPO}),
                       capture_output=True, text=True)
    return json.loads(r.stdout or "{}").get("hookSpecificOutput", {}).get("permissionDecisionReason", "")


# Lệnh gợi ý chạy được nguyên văn: giữ `$(...)` và `~` không bọc nháy (BG-0006).
DUNG = "GH_TOKEN=$(gh auth token --user tsumind-tsudev) python3 ~/.claude/hooks/duyet-pr.py --repo o/r --pr 3 --da-ra 'rà xong' --gop"
CA.append(("deny" if goi_y("cd /x && " + DUNG + " 2>&1 | tail -3").endswith("\n  " + DUNG) else "allow", "deny"))
# `$(...)` trong nháy đơn là chữ - gợi ý phải giữ nháy, không biến thành thay lệnh.
CA.append(("deny" if goi_y("cd /x && python3 ~/.claude/hooks/duyet-pr.py --repo o/r --pr 3 --da-ra 'xem $(id)' --gop").endswith(
    "\n  python3 ~/.claude/hooks/duyet-pr.py --repo o/r --pr 3 --da-ra 'xem $(id)' --gop") else "allow", "deny"))
dat = sum(1 for thuc, mong in CA if thuc == mong)
for i, (thuc, mong) in enumerate(CA):
    if thuc != mong:
        print("TRUOT ca %d: %s, mong %s" % (i, thuc, mong))
print("%d/%d dat" % (dat, len(CA)))
sys.exit(0 if dat == len(CA) else 1)
