#!/usr/bin/env python3
"""Kiem thu noleak-guard.py bang du lieu GIA (khong co bi mat that). Chay: python3 scripts/agent-hooks/test-noleak-guard.py"""
import sys; sys.dont_write_bytecode = True  # khong sinh __pycache__
import json,subprocess,sys,os,tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); G=os.path.join(HERE,'noleak-guard.py')
S=tempfile.mkdtemp(); os.makedirs(S+'/proj')
open(S+'/proj/cf-token','w').write('fakeRAWvalue0123456789abcdefNOTREAL\n')
open(S+'/proj/.env','w').write('# c\nAPI_URL=https://x\nCF_API_TOKEN=notreal_notreal_notreal\nEMPTY=\n')
open(S+'/proj/.dev.vars','w').write('A=1\nrawlineNOTREAL123\n')
def run(tool,ti,ev="PreToolUse",resp=None):
    d={"hook_event_name":ev,"tool_name":tool,"tool_input":ti}
    if resp is not None: d["tool_response"]=resp
    o=subprocess.run(["python3",G],input=json.dumps(d),capture_output=True,text=True).stdout
    return "DENY" if '"deny"' in o else ("WARN" if "additionalContext" in o else "ok")
B=lambda c:run("Bash",{"command":c})
D=f"python3 {HERE}/duyet-pr.py --repo o/r --pr 3"
cases=[
 # LO-0047: van xuoi trong --da-ra/--ra-doc-lap cua duyet-pr.py khong phai ten tep; moi lech khuon van bi chan
 ("ok",B(f"{D} --da-ra \"them secret deploy rieng; token rieng (khong dung chung)\" --ra-doc-lap \"ra opus: a | secret | token; .env khong doi\" --gop")),
 ("ok",B(f"python3 -I {HERE}/duyet-pr.py --repo o/r --pr 3 --da-ra='doi; secret ; token' --gop")),
 ("DENY",B(f"{D} --da-ra \"x\" {S}/proj/.env")),("DENY",B(f"{D} --da-ra 'a' --la '{S}/proj/.env'")),
 ("DENY",B(f"{D} --da-ra \"x; secret\"; cat {S}/proj/.env")),("DENY",B(f"{D} --da-ra 'a'\ncat {S}/proj/.env")),
 ("DENY",B(f"{D} --da-ra \"$(cat {S}/proj/.env)\" --gop")),("DENY",B(f"{D} --da-ra \"`cat {S}/proj/.env`\" --gop")),
 ("DENY",B(f"{D} --da-ra 'a' < {S}/proj/.env")),("DENY",B(f"{D} --da-ra 'a' | cat {S}/proj/.env")),
 ("DENY",B(f"python3 {S}/duyet-pr.py --da-ra '{S}/proj/.env'")),("DENY",B(f"python3 x.py --da-ra '{S}/proj/.env'")),
 ("DENY",B(f"{D} --da-ra 'log co CF_API_"+"TOKEN=notreal9notreal8notreal7notreal6'")),
 ("DENY",B(f"{D} --da-r 'log co CF_API_"+"TOKEN=notreal9notreal8notreal7notreal6'")),
 ("DENY",B(f"{D} \"a --da-ra \" {S}/proj/.env \" b\"")),("DENY",B(f"{D} --da-ra \"$(<{S}/proj/.env)\"")),
 # `$(<tep)` o lenh bat ky
 ("DENY",B(f"echo \"$(<{S}/proj/.env)\"")),("DENY",B(f"X=$( < '{S}/proj/.env' ); true")),("DENY",B(f"echo `<{S}/proj/.env`")),
 ("DENY",B(f"echo \"$(<{S}/proj/.env 2>/dev/null)\"")),("DENY",B(f"echo \"$(0<{S}/proj/.env)\"")),("DENY",B(f"X=$(<{S}/'proj'/.env;)")),
 ("DENY",B(f"echo \"$(2>/dev/null <{S}/proj/.env)\"")),("ok",B("X=$(<VERSION 2>/dev/null); echo \"$(sort <a.txt >b.txt)\"")),
 # P-1 (ra #455): phep thay the lenh trong heredoc khong nhay duoc bash chay; phan con lai cua dong mo heredoc van la lenh
 ("DENY",B(f"cat <<EOF\na $(cat {S}/proj/.env)\nEOF")),("DENY",B(f"cat <<EOF\n`cat {S}/proj/.env`\nEOF")),("DENY",B(f"cat <<EOF\n$(<{S}/proj/.env)\nEOF")),
 ("DENY",B(f"cat <<EOF\n$(echo $(cat {S}/proj/.env))\nEOF")),("DENY",B("cat <<EOF\n$(printenv)\nEOF")),("DENY",B(f"cat <<EOF\n${{ cat {S}/proj/.env; }}\nEOF")),
 ("DENY",B(f"cat <<EOF; cat {S}/proj/.env\nx\nEOF")),("DENY",B(f"cat <<EOF\nEOF\ncat {S}/proj/.env\ncat <<EOF\nEOF")),
 ("ok",B(f"cat > a.md <<'EOF'\n$(cat {S}/proj/.env) `printenv`\nEOF")),("ok",B(f"cat > a.md <<EOF\n\\$(cat {S}/proj/.env) \\`printenv\\` cat .env\nEOF")),
 ("ok",B("cat <<EOF > .env\nA=$(date +%s)\nEOF")),("ok",B("cat > a.md <<EOF\n$(git log -1 --format=%s) ${X:-y} $((1+2))\nEOF\necho xong")),
 # P-1: lenh dung sau tu khoa/nhom cua shell
 ("DENY",B(f"( cat {S}/proj/.env )")),("DENY",B(f"(cat {S}/proj/.env)")),("DENY",B(f"{{ cat {S}/proj/.env; }}")),("DENY",B(f"! cat {S}/proj/.env")),
 ("DENY",B(f"if cat {S}/proj/.env; then :; fi")),("DENY",B(f"for i in 1; do cat {S}/proj/.env; done")),("DENY",B("if true; then printenv; fi")),
 ("DENY",B(f"while read -r l; do echo \"$l\"; done < {S}/proj/.env")),("DENY",B(f"while read -r l; do echo \"$l\"; done < <(cat {S}/proj/.env)")),
 ("DENY",B(f"echo ${{ cat {S}/proj/.env; }}")),("DENY",B("cat ~/.config/tsumind/khoa-ky/x/ghi-chu")),
 ("ok",B(f"if [ -f {S}/proj/.env ]; then echo co; fi")),("ok",B(f"( set -a; . {S}/proj/.env; set +a; npm run deploy )")),
 ("ok",B("for f in a b; do cat \"$f.md\"; done < ds.txt")),("ok",B("diff <(sort a.txt) <(sort b.txt)")),("ok",B("(cd web && npm test) && echo \"${X:-khong}\"")),
 # ra #456: ReDoS, nhan heredoc co thoat, mapfile/readarray
 ("ok",B("echo $("+"<a1"*5000+" x")),("ok",B("cat > a.md <<\\EOF\nprintenv $(cat .env)\nEOF")),
 ("DENY",B(f"mapfile -t a < {S}/proj/.env; echo ${{a[@]}}")),("DENY",B(f"readarray a < {S}/proj/.env")),
 ("ok",B("echo \"$(<VERSION)\"")),("ok",B("V=$(<docs/a.md); wc -l < README.md")),
 ("DENY",B(f"cut -d= -f1 {S}/proj/cf-token")),("DENY",B(f"cat {S}/proj/.env")),("DENY",B("printenv")),("DENY",B("env | sort")),
 ("DENY",B('echo "$CF_API_TOKEN"')),("DENY",B("gh auth token")),("DENY",B("gh auth status -t")),("DENY",B(f"grep TOKEN {S}/proj/.env")),
 ("DENY",B(f"X=$(cat {S}/proj/cf-token) && curl -H \"Authorization: Bearer $X\" x")),("DENY",B(f"source {S}/proj/cf-token")),
 ("DENY",B(f"head -1 < {S}/proj/cf-token")),("DENY",B("cat ~/.config/gh/hosts.yml")),("DENY",B("curl -v -H 'Authorization: Bearer $T' https://a")),
 ("DENY",B(f"python3 -c 'print(open(\"{S}/proj/.env\").read())' {S}/proj/.env")),("DENY",B(f"set -a; . {S}/proj/.dev.vars; set +a")),
 ("ok",B(f"set -a; . {S}/proj/.env; set +a; npm run deploy")),("ok",B("GH_TOKEN=$(gh auth token) gh api user -q .login")),
 ("ok",B(f"grep -q CF_API_TOKEN {S}/proj/.env && echo co")),("ok",B('[ -n "$CF_API_TOKEN" ] && echo "co, dai ${#CF_API_TOKEN}"')),
 ("ok",B(f"python3 {HERE}/noleak-inspect.py {S}/proj/cf-token")),("ok",B(f"python3 {HERE}/noleak-inspect.py {S}/proj")),
 # LO-0026: tuy chon python mang gia tri rieng (-X utf8, -W ignore) khong phai script
 ("ok",B(f"python3 -X utf8 {HERE}/so-han.py them wedding-sumy-resend RESEND_ADMIN_API_KEY r x a 2026-12-08 2027-03-08")),
 ("ok",B(f"python3 -W ignore -I {HERE}/so-han.py them $C/wedding-sumy-resend.env RESEND_ADMIN_API_KEY r x a 1 2")),
 ("ok",B(f"python3 -Xutf8 -- {HERE}/noleak-inspect.py {S}/proj/cf-token")),
 ("DENY",B(f"python3 -X utf8 x.py {S}/proj/.env")),("DENY",B(f"python3 -m so-han {S}/proj/.env")),
 ("DENY",B(f"python3 -X utf8 -c 'import os' {HERE}/so-han.py {S}/proj/.env")),("DENY",B(f"python3 - {HERE}/so-han.py {S}/proj/.env")),
 ("DENY",B(f"python3 -Ic 'import sys' {HERE}/so-han.py {S}/proj/.env")),
 # ra opus #358: chi mien cong cu o thu muc hook da biet; -i / PYTHONINSPECT chay them ma tu stdin
 ("DENY",B(f"python3 {S}/so-han.py them {S}/proj/.env")),("DENY",B(f"python3 ./so-han.py them {S}/proj/.env")),
 ("DENY",B(f"python3 -i {HERE}/so-han.py them {S}/proj/.env")),("DENY",B(f"PYTHONINSPECT=1 python3 {HERE}/so-han.py them {S}/proj/.env")),
 ("DENY",B(f"python3 $H/so-han.py them {S}/proj/.env")),
 ("DENY",B(f"python3 {S}/x/.claude/hooks/so-han.py them {S}/proj/.env")),("DENY",B(f"python3 {S}/y/scripts/agent-hooks/so-han.py them {S}/proj/.env")),
 ("DENY",B(f"export PYTHONINSPECT=1; python3 {HERE}/so-han.py them {S}/proj/.env")),
 ("DENY",B(f"cd /tmp/a/b && python3 {os.path.relpath(HERE)}/so-han.py them {S}/proj/.env")),
 ("DENY",B(f"cd {HERE} && python3 so-han.py them {S}/proj/.env")),
 ("DENY",B(f"export HOME={S}/x; python3 ~/.claude/hooks/so-han.py them {S}/proj/.env")),
 ("DENY",B(f"HOME={S}/x python3 $HOME/.claude/hooks/so-han.py them {S}/proj/.env")),
 ("DENY",B(f"read HOME <<< {S}/x; python3 ~/.claude/hooks/so-han.py them {S}/proj/.env")),
 ("ok",B("python3 $HOME/.claude/hooks/so-han.py them x-resend RESEND_ADMIN_API_KEY r x a 2026-12-08 2027-03-08")),
 ("ok",B('python3 "${HOME}/.claude/hooks/so-han.py" them $C/x-resend.env RESEND_ADMIN_API_KEY r x a 1 2')),("ok",B("cat > .env <<EOF\nA=1\nEOF")),("ok",B("cat package.json tokens/base.json")),
 ("ok",B("echo $HOME $PWD")),("ok",B("env NODE_ENV=production npm run build")),("ok",B("ls -la ~/.ssh && cat ~/.ssh/id_ed25519.pub")),
 ("ok",B("gh auth status")),("ok",B("cat .env.example")),("ok",B("compgen -v | grep -i token")),
 ("DENY",run("Read",{"file_path":f"{S}/proj/.env"})),("ok",run("Read",{"file_path":"/home/x/src/auth/token-service.ts"})),
 ("DENY",run("Grep",{"pattern":"TOKEN","glob":"**/.env*","output_mode":"content"})),("ok",run("Grep",{"pattern":"TOKEN","glob":"**/.env*"})),
 ("DENY",run("Write",{"file_path":"/r/README.md","content":"key ghp_"+"a"*36})),("ok",run("Write",{"file_path":"/r/.env","content":"GH=ghp_"+"a"*36})),
 ("ok",run("Write",{"file_path":"/r/a.ts","content":"const token = process.env.CF_API_TOKEN"})),
 ("DENY",B("git commit -m 'fix: key sk-ant-"+"x"*30+"'")),
 ("WARN",run("Bash",{"command":"x"},"PostToolUse",{"stdout":"value=ghp_"+"b"*36})),("ok",run("Bash",{"command":"x"},"PostToolUse",{"stdout":"all good"})),
 ("ok",B("python3 - <<'EOF'\nrule='cam printenv, env, set'\nEOF")),("DENY",B("bash <<EOF\nprintenv\nEOF")),
 ("DENY",B("git commit -F - <<'EOF'\nfix key sk-ant-"+"x"*30+"\nEOF")),("ok",B("cat > notes.md <<'EOF'\nkhong dung printenv\nEOF")),
 # KV1 / ADR-0007: bws chi qua tsu-kv
 ("DENY",B("bws secret list")),("DENY",B("bws secret get 1234 -o json | python3 x.py")),("DENY",B("bws run -- npm run deploy")),
 ("DENY",B("bws -t 0.abc project list")),("DENY",B("bws --access-token=x project list")),("DENY",B("bws project create p")),
 ("ok",B("bws project list")),("ok",B("bws --version")),("ok",B("~/.local/bin/bws config -f c state-opt-out true")),
 ("ok",B("tsu-kv liet-ke")),("ok",B("tsu-kv nap cloudflare-tsumind-chi-doc --luu ~/.config/tsumind/cloudflare-tsumind-chi-doc.env")),
 ("ok",B("tsu-kv so-sanh cloudflare-tsumind-chi-doc ~/.config/tsumind/cloudflare-tsumind-chi-doc.env")),
 ("ok",B("tsu-kho chay a/b/ky-phat-hanh/c -- bash tools/ky-apk.sh")),("ok",B("tsu-kho liet-ke a/b")),
 ("ok",B("tsu-kho chay a/b/ky-phat-hanh/c -- sh -c 'jarsigner -keystore \"$KHO_VAO/a.jks\" app.aab k'")),
 ("DENY",B("tsu-kho chay a/b/token/c -- bash")),("DENY",B("tsu-kho chay a/b/token/c -- bash -s x")),("DENY",B("tsu-kho chay a/b/token/c -- bash /dev/stdin")),("DENY",B("tsu-kho chay a/b/token/c -- bash //dev/stdin")),("ok",B("tsu-kho chay a/b/token/c -- bash tools/ky.sh \"$KHO_VAO\"")),
 ("DENY",B("tsu-kho chay a/b/token/c -- bash -v \"$KHO_VAO/.env\"")),("DENY",B("python3 /w/vp-tsu-kho/scripts/kv/tsu-kv.py chay cf --tep B -- sh -c 'cat $B'")),
 ("DENY",B("python3 /w/vp-tsu-kho/scripts/kv/tsu-kv.py chay cf -- bash a.sh")),("DENY",B("tsu-kho chay a/b/token/c -- bash /proc/self/environ")),("DENY",B("tsu-kho chay a/b/token/c -- sh -c env")),("DENY",B("tsu-kho chay a/b/token/c -- sh -c 'echo $T'")),
 ("DENY",B("tsu-kho chay a/b/ky-phat-hanh/c -- sh -c 'cat \"$KHO_VAO/pw\"'")),("DENY",B("tsu-kho chay a/b/ky-phat-hanh/c -- sh -c 'cp $KHO_VAO/a.jks /tmp/'")),
 ("DENY",B("python3 scripts/kho/tsu-kho.py chay a/b/token/c -- printenv")),("DENY",B("age -d -i ~/.config/tsumind-kho/may.key x.age")),
 ("DENY",B("cat ~/.config/tsumind-kho/may.key")),
 ("ok",B("tsu-kv chay cf -- npx wrangler deploy")),("ok",B("tsu-kv chay cf -- bash -c 'curl -sS -H \"Authorization: Bearer $CLOUDFLARE_API_TOKEN\" https://a'")),
 ("ok",B("python3 scripts/kv/tsu-kv.py nap cf --luu ~/.config/tsumind/cf.env")),
 ("DENY",B("tsu-kv chay cf -- printenv")),("DENY",B("tsu-kv chay cf -- env")),("DENY",B("tsu-kv chay cf -- bash")),
 ("DENY",B("tsu-kv chay cf -- bash -c 'echo $CLOUDFLARE_API_TOKEN'")),("DENY",B("tsu-kv chay cf -- cat /proc/self/environ")),
 ("DENY",B("tsu-kv chay cf -- bash -c 'curl -v -H \"Authorization: Bearer $T\" https://a'")),
 ("ok",B("tsu-kv chay cf --tep F -- bash -c 'cong-cu --env-file \"$F\"'")),("DENY",B("tsu-kv chay cf --tep F -- bash -c 'cat \"$F\"'")),
 ("DENY",B("tsu-kv chay cf --tep F -- bash -c 'cp ${F} ./x'")),("DENY",B("tsu-kv chay cf --tep F -- sh -c 'grep KEY $F'")),
 ("DENY",B("bash scripts/kv/dat-khoa-may.sh vp")),("DENY",B("./scripts/kv/dat-khoa-may.sh vp")),
 ("DENY",B("env -u CLAUDECODE -u CLAUDE_CODE_SESSION_ID script -qc 'bash scripts/kv/dat-khoa-may.sh vp' /dev/null")),
 ("DENY",B("script -qc 'tsu-kv dat-khoa may-agent-doc' /dev/null")),("DENY",B("bash -c 'tsu-kv dat-khoa may-agent-doc'")),
 ("ok",B("bash -n scripts/kv/dat-khoa-may.sh")),("ok",B("cat scripts/kv/dat-khoa-may.sh")),("ok",B("git log -- scripts/kv/dat-khoa-may.sh")),
 ("ok",B("git log --oneline \\\n -- scripts/kv/dat-khoa-may.sh")),("DENY",B("script -qc \\\n 'bash scripts/kv/dat-khoa-may.sh vp' /dev/null")),
 ("DENY",B("tsu-kv dat-khoa may-agent-doc")),("DENY",B("python3 scripts/kv/tsu-kv.py chay cf -- printenv")),
 ("ok",B("python3 ~/.claude/hooks/so-han.py them '~/.config/tsumind/cf.env' CLOUDFLARE_API_TOKEN cloudflare chung Read 2026-12-02 2027-03-02")),
 ("DENY",B("python3 -c 'print(open(\"/home/x/.config/tsumind/cf.env\").read())' so-han.py ~/.config/tsumind/cf.env")),
 ("WARN",run("Bash",{"command":"x"},"PostToolUse",{"stdout":"0.12345678-1234-1234-1234-123456789abc."+"A"*30+":"+"B"*24+"=="})),
]
bad=[(i,e,g) for i,(e,g) in enumerate(cases) if e!=g]; print(f"{len(cases)-len(bad)}/{len(cases)} dat"); print("SAI:",bad)
# noleak-inspect: --to-env (doi tep token tho -> KEY=VALUE, khong mat du lieu) + JSON + .b64
import hashlib
I=os.path.join(HERE,'noleak-inspect.py')
raw="fa'ke $HOME \"x\" `y` ;notreal"
open(S+'/pw','w').write(raw+'\n')
r1=subprocess.run(["python3",I,"--to-env","FAKE_PW",S+'/pw'],capture_output=True,text=True)
chk=subprocess.run(["bash","-c",'set -a; . "$1"; set +a; printf %s "$FAKE_PW" | sha256sum',"_",S+'/pw'],capture_output=True,text=True).stdout.split()[0]
open(S+'/j.json','w').write('{"access_token":"x","ab":"y"}')
r2=subprocess.run(["python3",I,S+'/j.json'],capture_output=True,text=True)
sys.path.insert(0,HERE); from noleaklib import is_secret_path
extra=[("ok" if r1.returncode==0 else "FAIL","ok"),(chk==hashlib.sha256(raw.encode()).hexdigest(),True),
       ("raw" in r1.stdout or raw in r1.stdout,False),(r2.returncode==0 and "- ab" in r2.stdout,True),
       (is_secret_path("ptsam.keystore.b64"),True),(is_secret_path("data.b64"),False)]
# Su co MH1 01/12/2026: dong base64 tho co `=`/`:` khong duoc in nhu ten khoa (gia tri gia, ro la gia)
fake_b64="RkFLRWZha2VOT1RSRUFMdGVzdDEyMzRub3RyZWFsWFlaYWJj="
fake_colon="FAKEnotREAL1234567890abcXYZ:"
for nm,body in (("b64",fake_b64+"\n"),("colon",fake_colon+" FAKEx9Y8z7\n"),("pad2","RkFLRXRlc3Rub3RyZWFsMTIzNA==\n")):
    open(f"{S}/{nm}.key","w").write(body)
    rr=subprocess.run(["python3",I,f"{S}/{nm}.key"],capture_output=True,text=True)
    extra.append((rr.returncode==3 and fake_b64[:20] not in rr.stdout and fake_colon[:20] not in rr.stdout and "RkFLRXRlc3Rub3Jl" not in rr.stdout,True))
open(S+'/j2.json','w').write('{"'+fake_b64[:-1]+'":"x","api_key":"y"}')
rj=subprocess.run(["python3",I,S+'/j2.json'],capture_output=True,text=True)
extra.append((fake_b64[:20] not in rj.stdout and "- api_key" in rj.stdout,True))
open(S+'/ok.env','w').write('CLOUDFLARE_API_TOKEN=test-token-not-real\nexport GH_PAT=x\napp.secret.key=y\nSOME_LONG_NAME_WITH_DIGITS_2026=z\n')
ro=subprocess.run(["python3",I,S+'/ok.env'],capture_output=True,text=True)
extra.append((ro.returncode==0 and all(k in ro.stdout for k in ("CLOUDFLARE_API_TOKEN","GH_PAT","app.secret.key","SOME_LONG_NAME_WITH_DIGITS_2026")),True))
for i,(g,e) in enumerate(extra):
    if g!=e: bad.append(("inspect",i,e,g))
print(f"inspect: {sum(1 for g,e in extra if g==e)}/{len(extra)} dat")

# 12.2: tu chmod 600 khi ghi tep bi mat + SessionStart siet quyen / nhac phieu XK
R=tempfile.mkdtemp(); os.makedirs(R+'/logs/handover')
subprocess.run(['git','init','-q',R]); open(R+'/.gitignore','w').write('.env*\n')
open(R+'/.env','w').write('A=1\n'); os.chmod(R+'/.env',0o644)
open(R+'/logs/handover/20261126-XK1_t.md','w').write('# P\n- **Trạng thái**: MỞ\n')
pc=subprocess.run(['python3',os.path.join(HERE,'phase-context.py')],input=json.dumps({"cwd":R,"source":"startup"}),capture_output=True,text=True).stdout
open(R+'/.env.local','w').write('B=2\n'); os.chmod(R+'/.env.local',0o644)
subprocess.run(['python3',G],input=json.dumps({"hook_event_name":"PostToolUse","tool_name":"Bash","cwd":R,"tool_input":{"command":"printf B=2 > .env.local"},"tool_response":{"stdout":""}}),capture_output=True,text=True)
open(R+'/notes.md','w').write('x'); os.chmod(R+'/notes.md',0o644)
subprocess.run(['python3',G],input=json.dumps({"hook_event_name":"PostToolUse","tool_name":"Write","cwd":R,"tool_input":{"file_path":R+'/notes.md'},"tool_response":{}}),capture_output=True,text=True)
m=lambda f: oct(os.stat(R+'/'+f).st_mode&0o777)
x=[("XOAY KHOA" in pc,True),(m('.env'),'0o600'),(m('.env.local'),'0o600'),(m('notes.md'),'0o644')]
for i,(g,e) in enumerate(x):
    if g!=e: bad.append(("12.2",i,e,g))
print(f"12.2: {sum(1 for g,e in x if g==e)}/{len(x)} dat")

# --ma-hoa-pem (MH1): khoa gia sinh tai cho, passphrase gia; khong in khoa, cung khoa cong khai, ban ro bi thay
import subprocess as _sp
_ok=[]
for _alg in (["-algorithm","ED25519"],["-algorithm","RSA","-pkeyopt","rsa_keygen_bits:2048"]):
    _k=S+"/k.pem"
    _sp.run(["openssl","genpkey",*_alg,"-out",_k],check=True,capture_output=True); os.chmod(_k,0o600)
    _p0=_sp.run(["openssl","pkey","-in",_k,"-pubout"],capture_output=True).stdout
    _body=open(_k).read().splitlines()[1]
    _env={**os.environ,"FAKE_KHOA_PASS":"test-token-not-real-0123456789"}
    _r=_sp.run(["python3",I,"--ma-hoa-pem","FAKE_KHOA_PASS",_k],capture_output=True,text=True,env=_env)
    _p1=_sp.run(["openssl","pkey","-in",_k,"-passin","env:FAKE_KHOA_PASS","-pubout"],capture_output=True,env=_env).stdout
    _ok+=[_r.returncode==0, "ENCRYPTED PRIVATE KEY" in open(_k).read(), _p0==_p1 and bool(_p0), _body not in _r.stdout+_r.stderr,
          oct(os.stat(_k).st_mode&0o777)=="0o600",
          _sp.run(["python3",I,"--ma-hoa-pem","FAKE_KHOA_PASS",_k],capture_output=True,text=True,env=_env).returncode==0]
_r=_sp.run(["python3",I,"--ma-hoa-pem","FAKE_KHONG_CO",S+"/k.pem"],capture_output=True,text=True,env={k:v for k,v in os.environ.items() if k!="FAKE_KHONG_CO"})
_ok.append(_r.returncode==2)
print(f"ma-hoa-pem: {sum(_ok)}/{len(_ok)} dat")
sys.exit(1 if bad or not all(_ok) else 0)

