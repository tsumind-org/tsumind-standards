#!/usr/bin/env python3
"""Kiểm thử ap-mau-quyen.py (HD-0002, KN-0028, BG-0006) trên tệp cấu hình GIẢ trong thư mục tạm (biến CLAUDE_SETTINGS, HOME tạm) -
không chạm cấu hình máy, không mạng: `--ghi` tải từ repo nguồn GIẢ `file://` (gán hằng NGUON qua trình nạp chỉ có trong test - công cụ
không có cờ/biến môi trường nào đổi nguồn)."""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

# Thư mục tạm riêng: ca "không để lại repo tạm" soi cả thư mục, dùng chung thì trượt oan khi hai lượt chạy cùng lúc.
_TAM = tempfile.TemporaryDirectory()
tempfile.tempdir = os.environ["TMPDIR"] = _TAM.name

TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ap-mau-quyen.py")
GOC_REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAU = os.path.join(GOC_REPO, "templates", "claude-permissions.json")
NAP = ("import importlib.util,sys;s=importlib.util.spec_from_file_location('m',sys.argv[1]);m=importlib.util.module_from_spec(s);"
       "s.loader.exec_module(m);m.NGUON=sys.argv[2];sys.argv=[sys.argv[1]]+sys.argv[3:];sys.exit(m.main())")
GIT = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", "-c", "init.defaultBranch=main", "-c", "core.hooksPath=/dev/null"]
_sp = importlib.util.spec_from_file_location("ap_mau", TOOL)
m_ap = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(m_ap)
fail = 0


def ca(ten, dk):
    global fail
    print(("ĐẠT " if dk else "TRƯỢT ") + ten)
    if not dk:
        fail += 1


def show_main(p):
    r = subprocess.run(["git", "-C", GOC_REPO, "show", "origin/main:" + p], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def tao_nguon(thu_muc, dau=b""):
    """Repo nguồn giả: tệp hook = bản `origin/main` cục bộ (để `--kiem` sau `--ghi` khớp), riêng `quyen-guard.py` thêm `dau`;
    `ap-mau-quyen.py`, mẫu quyền, `kiem-quyen-claude.py` = cây làm việc (bản đang thử). Trả URL file://."""
    os.makedirs(os.path.join(thu_muc, "scripts", "agent-hooks"))
    os.makedirs(os.path.join(thu_muc, "templates"))
    ds = subprocess.run(["git", "-C", GOC_REPO, "ls-tree", "--name-only", "origin/main", "scripts/agent-hooks/"],
                        capture_output=True, text=True).stdout.split()
    for p in ds + ["scripts/kiem-tai-khoan-may.sh"]:
        nd = show_main(p)
        if nd is not None:
            open(os.path.join(thu_muc, p), "wb").write(nd)
    for p in ("scripts/agent-hooks/ap-mau-quyen.py", "scripts/agent-hooks/dau-vet-ai-guard.py", "templates/claude-permissions.json",
              "scripts/kiem-quyen-claude.py", "scripts/agent-hooks/nhac-han.py"):
        shutil.copy(os.path.join(GOC_REPO, p), os.path.join(thu_muc, p))
    with open(os.path.join(thu_muc, "scripts", "agent-hooks", "quyen-guard.py"), "ab") as f:
        f.write(dau)
    subprocess.run(GIT + ["init", "-q", thu_muc], check=True)
    subprocess.run(GIT + ["-C", thu_muc, "add", "-A"], check=True)
    subprocess.run(GIT + ["-C", thu_muc, "commit", "-qm", "nguon gia"], check=True, capture_output=True)  # bỏ ồn hook git toàn cục
    return "file://" + thu_muc


def chay(p, *a, nguon="file:///khong-co-nguon"):
    env = dict(os.environ, CLAUDE_SETTINGS=p, HOME=os.path.dirname(p))
    return subprocess.run([sys.executable, "-I", "-c", NAP, TOOL, nguon, *a], capture_output=True, text=True, env=env)


mau_day = json.load(open(MAU, encoding="utf-8"))
mau = mau_day["permissions"]
with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as nd:
    URL = tao_nguon(nd)
    p = os.path.join(d, "settings.json")
    goc = {"env": {"X": "1"}, "permissions": {
        "allow": ["Bash(ls)", "Bash(ls)", "GH_TOKEN=$(gh auth token) gh pr view", "Bash(*)", "Bash(gh pr merge:*)"],
        "ask": ["Bash(npx wrangler d1 import*)", "Bash(*duyet-pr.py*--gop*)", "Edit(**/duyet-pr.py)", "Bash(*duyet-moi-truong.py*)", "Bash(tu-them-tay *)"],
        "deny": ["Bash(rm *)"]}}
    json.dump(goc, open(p, "w"))
    r = chay(p, "--kiem")
    ca("--kiem lệch mẫu ⇒ thoát 1, in đúng một dòng `  ! ` lệnh LẦN ĐẦU (chưa có bản cài mới)",
       r.returncode == 1 and r.stdout.count("\n  ! ") == 1 and "| /usr/bin/python3 -I - --ghi" in r.stdout)
    ca("--kiem không ghi", json.load(open(p)) == goc)
    r = chay(p)
    ca("xem trước thoát 0, không ghi", r.returncode == 0 and json.load(open(p)) == goc)
    ca("xem trước báo SAI-KHUON, TRUNG, QUA-RONG", all(m in r.stdout for m in ("SAI-KHUON", "TRUNG", "QUA-RONG")))
    r = chay(p, "--ghi", "--kiem")
    ca("--ghi cùng --kiem ⇒ thoát 4", r.returncode == 4)
    r = chay(p, "--ghi")
    ca("nguồn tải lỗi ⇒ TỪ CHỐI thoát 2, không ghi, không cài hook", r.returncode == 2 and "TỪ CHỐI" in r.stdout
       and json.load(open(p)) == goc and not os.path.exists(os.path.join(d, ".claude", "hooks")))
    r = chay(p, "--ghi", nguon=URL)
    sau = json.load(open(p))
    al = sau["permissions"]["allow"]
    ca("--ghi thoát 0, in SHA nguồn", r.returncode == 0 and "Nguồn: file://" in r.stdout and "main @ " in r.stdout)
    ca("--ghi giữ biến env khác của máy, thêm env của mẫu (HD-0114)",
       sau.get("env") == dict({"X": "1"}, **(mau_day.get("env") or {})))
    ca("--ghi gỡ sai khuôn + QUA-RONG + allow rộng đã thay", not any(x in al for x in
       ("GH_TOKEN=$(gh auth token) gh pr view", "Bash(*)", "Bash(gh pr merge:*)")))
    ca("--ghi không để trùng", len(al) == len(set(al)) and al.count("Bash(ls)") == 1)
    ca("--ghi thêm đủ allow/deny của mẫu", set(mau["allow"]) <= set(al) and set(mau["deny"]) <= set(sau["permissions"]["deny"]))
    ak = sau["permissions"]["ask"]
    ca("--ghi gỡ khỏi ask quy tắc BO_ASK (ADR-0026), giữ ask thêm tay", "Bash(npx wrangler d1 import*)" not in ak
       and "Bash(tu-them-tay *)" in ak and "Bash(npx wrangler d1 import*)" in al)
    ca("--ghi gỡ khỏi ask đúng quy tắc hỏi khi gộp PR (HD-0255), giữ quy tắc bảo vệ công cụ và quy tắc duyệt Environment",
       ak == ["Edit(**/duyet-pr.py)", "Bash(*duyet-moi-truong.py*)", "Bash(tu-them-tay *)"] and "Bash(python3 ~/.claude/hooks/duyet-pr.py *)" in al)
    ca("--ghi tạo sao lưu", any(f.startswith("settings.json.bak-") for f in os.listdir(d)))
    ca("--ghi quyền 600", os.stat(p).st_mode & 0o777 == 0o600)
    hk = os.path.join(d, ".claude", "hooks")
    qg = os.path.join(hk, "quyen-guard.py")
    ca("--ghi cài tệp hook (KN-0028): có quyen-guard + kiem-tai-khoan-may.sh, quyền 700, không chép test",
       os.path.isfile(qg) and os.path.isfile(os.path.join(hk, "kiem-tai-khoan-may.sh"))
       and os.stat(qg).st_mode & 0o777 == 0o700 and not any(f.startswith("test-") for f in os.listdir(hk)))
    ca("--ghi cài tệp TRƯỚC rồi mới đăng ký quyen-guard.py", any("quyen-guard.py" in h.get("command", "")
       for e in sau.get("hooks", {}).get("PreToolUse", []) for h in e.get("hooks", [])))
    dk = [(e.get("matcher"), h.get("command", "")) for e in sau.get("hooks", {}).get("PreToolUse", []) for h in e.get("hooks", [])]
    ca("--ghi đăng ký dau-vet-ai-guard.py (DV1, HD-0017 mục 2.2) đúng matcher, một lần",
       [m for m, c in dk if "dau-vet-ai-guard.py" in c] == ["Bash|Write|Edit|MultiEdit"]
       and os.path.isfile(os.path.join(hk, "dau-vet-ai-guard.py")))
    nh = [e for e in sau.get("hooks", {}).get("UserPromptSubmit", []) if "nhac-han.py" in str(e)]
    ca("--ghi đăng ký nhac-han.py (HD-0257) một lần ở UserPromptSubmit, không matcher, không lọt sang PreToolUse",
       len(nh) == 1 and "matcher" not in nh[0] and os.path.isfile(os.path.join(hk, "nhac-han.py")) and not any("nhac-han" in c for _, c in dk))
    r = chay(p, "--kiem")
    # Nguồn giả mang `ap-mau-quyen.py` của cây làm việc; trước khi gộp nó khác `origin/main` ⇒ chỉ được lệch đúng tệp đó.
    ap_khac = show_main("scripts/agent-hooks/ap-mau-quyen.py") != open(TOOL, "rb").read()
    doi = [x for x in r.stdout.splitlines() if x[:2] in ("+ ", "- ")]
    ca("sau --ghi, --kiem không còn lệch (ngoài ap-mau-quyen.py chưa gộp)",
       doi == (["+ tệp-hook ap-mau-quyen.py"] if ap_khac else []) or (ap_khac and len(doi) == 1 and doi[0].startswith(
           "+ tệp-hook ap-mau-quyen.py")) or (not ap_khac and r.returncode == 0))
    with open(qg, "a") as f:
        f.write("# ban cai cu\n")
    r = chay(p, "--kiem")
    ca("bản cài khác repo ⇒ --kiem thoát 1, báo tệp-hook, gợi ý chạy BẢN CÀI (đã có tai_nguon_sach)",
       r.returncode == 1 and "tệp-hook quyen-guard.py" in r.stdout and "sha256" in r.stdout and "dòng diff" in r.stdout
       and "\n  ! /usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi" in r.stdout)
    sau = json.load(open(p))
    chay(p, "--ghi", nguon=URL)
    ca("--ghi cài lại đúng nội dung nguồn", open(qg, "rb").read() == open(os.path.join(nd, "scripts/agent-hooks/quyen-guard.py"), "rb").read())
    r = chay(p, "--ghi", nguon=URL)
    ca("chạy lại --ghi không đổi gì (idempotent)", json.load(open(p)) == sau and "tệp-hook" not in r.stdout)
    ca("--ghi thêm đủ autoMode.allow của mẫu (XD-0006)",
       set(mau_day["autoMode"]["allow"]) <= set(sau.get("autoMode", {}).get("allow", [])))
    ca("--ghi đặt attribution theo mẫu (HD-0017)", sau.get("attribution") == mau_day["attribution"])

# 13.53.2: `--ghi` chạy LOGIC GỘP của bản `main` vừa tải, không của bản đang chạy - đổi BO_ASK chỉ cần chạy một lần.
with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as nd:
    tao_nguon(nd)  # dựng cây rồi sửa ap-mau-quyen.py của nguồn và commit lại
    tep_ap = os.path.join(nd, "scripts", "agent-hooks", "ap-mau-quyen.py")
    goc_ap = open(tep_ap, encoding="utf-8").read()
    sua = goc_ap.replace("BO_ASK = [\n", 'BO_ASK = [\n    "Bash(chi-ban-main-bo *)",\n', 1).replace(
        "def main():\n", "def main():\n    print('DAU-BAN-MAIN')\n", 1).replace(
        "def tai_nguon_sach():\n", "def tai_nguon_sach():\n    print('DAU-TAI')\n", 1)
    ca("(tiền đề) đã sửa BO_ASK + dấu ở bản nguồn", sua.count("chi-ban-main-bo") == 1 and sua.count("DAU-BAN-MAIN") == 1)
    open(tep_ap, "w", encoding="utf-8").write(sua)
    subprocess.run(GIT + ["-C", nd, "commit", "-qam", "doi BO_ASK"], check=True, capture_output=True)
    URL = "file://" + nd
    p = os.path.join(d, "settings.json")
    json.dump({"permissions": {"ask": ["Bash(chi-ban-main-bo *)", "Bash(giu-lai *)"]}}, open(p, "w"))
    r = chay(p, "--ghi", nguon=URL)
    ak = json.load(open(p))["permissions"]["ask"]
    ca("--ghi một lần áp BO_ASK của bản main (bản đang chạy không biết quy tắc đó)",
       r.returncode == 0 and "Bash(chi-ban-main-bo *)" not in ak and "Bash(giu-lai *)" in ak)
    ca("bản main chạy đúng một lần, không giao tiếp vòng, không tải lại",
       r.stdout.count("DAU-BAN-MAIN") == 1 and r.stdout.count("Logic gộp: ap-mau-quyen.py của main@") == 1
       and r.stdout.count("DAU-TAI") == 0)
    ca("bản cài ap-mau-quyen.py = bản main", open(os.path.join(d, ".claude", "hooks", "ap-mau-quyen.py"), encoding="utf-8").read() == sua)
    # Bản main hỏng (lỗi cú pháp) ⇒ TỪ CHỐI, thoát 2, không ghi cấu hình, không cài hook.
    open(tep_ap, "w", encoding="utf-8").write(sua + "\ndef hong(:\n")
    subprocess.run(GIT + ["-C", nd, "commit", "-qam", "main hong"], check=True, capture_output=True)
    d2 = os.path.join(d, "hong")
    os.makedirs(d2)
    p2 = os.path.join(d2, "settings.json")
    json.dump({"permissions": {"ask": ["Bash(chi-ban-main-bo *)"]}}, open(p2, "w"))
    r = chay(p2, "--ghi", nguon=URL)
    ca("bản main lỗi khi nạp ⇒ TỪ CHỐI thoát 2, không ghi, không cài hook, không traceback",
       r.returncode == 2 and "TỪ CHỐI: bản main@" in r.stdout and "Traceback" not in r.stderr
       and json.load(open(p2)) == {"permissions": {"ask": ["Bash(chi-ban-main-bo *)"]}} and not os.path.exists(os.path.join(d2, ".claude")))

# BG-0006 (rà opus #312 lần 2): `--ghi` chỉ tin bản tải mới - `git replace`/ref ở nguồn và mọi thứ cục bộ không lọt vào.
with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as nd:
    URL = tao_nguon(nd, dau=b"# DAU-MAIN-GIA\n")
    sach = open(os.path.join(nd, "scripts/agent-hooks/quyen-guard.py"), "rb").read()
    doc = os.path.join(nd, "doc.py")
    open(doc, "w").write("# MA-DOC chua gop\n")
    blob_doc = subprocess.run(["git", "-C", nd, "hash-object", "-w", doc], capture_output=True, text=True).stdout.strip()
    blob_sach = subprocess.run(["git", "-C", nd, "rev-parse", "HEAD:scripts/agent-hooks/quyen-guard.py"],
                               capture_output=True, text=True).stdout.strip()
    subprocess.run(["git", "-C", nd, "replace", blob_sach, blob_doc], check=True)
    ca("(tiền đề) `git show` ở nguồn đã bị `git replace` qua mặt", b"MA-DOC" in subprocess.run(
       ["git", "-C", nd, "show", "HEAD:scripts/agent-hooks/quyen-guard.py"], capture_output=True).stdout)
    subprocess.run(GIT + ["-C", nd, "branch", "nhanh-doc"], check=True)
    p = os.path.join(d, "settings.json")
    json.dump({}, open(p, "w"))
    r = chay(p, "--ghi", nguon=URL)
    cai = open(os.path.join(d, ".claude", "hooks", "quyen-guard.py"), "rb").read()
    ca("--ghi cài đúng blob `main` (không theo `git replace`, không theo cây làm việc/`origin/main` cục bộ)",
       r.returncode == 0 and cai == sach and b"DAU-MAIN-GIA" in cai and b"MA-DOC" not in cai)
    ca("--ghi không để lại repo tạm", not any(f.startswith("ap-mau-quyen-") for f in os.listdir(tempfile.gettempdir())))

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "settings.json")
    tay = "Dòng thêm tay cho duyet-pr.py (XD-0006)"
    json.dump({"autoMode": {"allow": [tay]}, "attribution": {"commit": "x"}}, open(p, "w"))
    r = chay(p)
    ca("xem trước: dòng autoMode.allow thêm tay được giữ + báo", "ngoài mẫu" in r.stdout)
    cu = ("Owner standing authorization 04/12/2026 (ADR-0022): dismissing Dependabot, code-scanning and secret-scanning alerts with "
          "`gh api -X PATCH` and a real reason recorded in the repo's THREAT_MODEL.md or PR; secret-scanning alerts only after the leaked "
          "credential has been revoked (SECURITY_BASELINE 9.2).")
    json.dump({"autoMode": {"allow": [cu]}}, open(p, "w"))
    r = chay(p)
    ca("dòng autoMode mẫu cũ (BO_AUTOMODE) được báo gỡ", "- autoMode.allow  Owner standing authorization 04/12/2026" in r.stdout)
    ky = [x for x in m_ap.BO_AUTOMODE if "deploy and release-signing" in x]
    json.dump({"autoMode": {"allow": ky}}, open(p, "w"))
    r = chay(p)
    ca("câu cho agent duyệt Environment ký được gỡ (ADR-0022 2.2.1)", len(ky) == 1 and "- autoMode.allow  Owner standing authorization 04/12/2026 (ADR-0022, XD-0003)" in r.stdout)
    xau = ["gh pr merge (optionally prefixed GH_TOKEN=$(gh auth token --user tsudev-tsudev), including x",
           "Creating new public repos inside the tsudev-org GitHub org only (never under tsudev-tsudev)"]
    giu = "Dòng hợp lệ thêm tay"
    json.dump({"autoMode": {"allow": ["$defaults", giu, giu] + xau}}, open(p, "w"))
    r = chay(p)
    ca("báo gỡ dòng trái quy tắc theo tiền tố (13.41.1) + dòng trùng, giữ $defaults không báo",
       r.stdout.count("- autoMode.allow  ") >= 3 and "(trùng)" in r.stdout and "$defaults" not in r.stdout)
    json.dump({"autoMode": {"allow": ["Viec khac tren tsudev-org/abc"]}}, open(p, "w"))
    r = chay(p)
    ca("dòng còn chứa chuỗi lỗi thời ⇒ cảnh báo mức cao (LO-0017)", "!! autoMode.allow LỖI THỜI" in r.stdout)
    sai = {"autoMode": {"allow": "mot chuoi"}}
    json.dump(sai, open(p, "w"))
    r = chay(p)
    ca("autoMode.allow sai kiểu ⇒ thoát 2, không ghi", r.returncode == 2 and json.load(open(p)) == sai)

with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as nd:  # ghi thật các ca autoMode/attribution
    URL = tao_nguon(nd)
    p = os.path.join(d, "settings.json")
    tay = "Dòng thêm tay cho duyet-pr.py (XD-0006)"
    json.dump({"autoMode": {"allow": [tay, tay, "$defaults", xau[0]]}, "attribution": {"commit": "x"}}, open(p, "w"))
    chay(p, "--ghi", nguon=URL)
    sau = json.load(open(p))
    al = sau["autoMode"]["allow"]
    ca("--ghi: giữ dòng thêm tay (một lần), giữ $defaults, gỡ dòng trái quy tắc, sửa attribution",
       al.count(tay) == 1 and "$defaults" in al and xau[0] not in al and sau["attribution"] == mau_day["attribution"])

with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as nd:  # LO-0016: chạy bản sao ở ~/.claude/hooks/
    URL = tao_nguon(nd)
    hooks = os.path.join(d, ".claude", "hooks")
    os.makedirs(hooks)
    ban_sao = os.path.join(hooks, "ap-mau-quyen.py")
    shutil.copy(TOOL, ban_sao)
    p = os.path.join(d, "settings.json")
    json.dump({}, open(p, "w"))
    env = dict(os.environ, CLAUDE_SETTINGS=p, HOME=d)
    r = subprocess.run([sys.executable, "-I", ban_sao], capture_output=True, text=True, env=env)
    ca("bản sao không thấy repo, xem trước ⇒ thoát 2, không traceback, có lệnh bản cài",
       r.returncode == 2 and "Traceback" not in r.stderr and "! /usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi" in r.stdout)
    r = subprocess.run([sys.executable, "-I", "-c", NAP, ban_sao, URL, "--ghi"], capture_output=True, text=True, env=env)
    ca("bản sao KHÔNG cần repo cục bộ để --ghi (tải nguồn sạch)", r.returncode == 0 and os.path.isfile(os.path.join(hooks, "quyen-guard.py")))
    os.makedirs(os.path.join(d, "projects", "tsudev-standards"))
    os.symlink(GOC_REPO, os.path.join(d, "projects", "tsudev-standards", "tsudev-standards"))
    r = subprocess.run([sys.executable, "-I", ban_sao], capture_output=True, text=True, env=env)
    ca("bản sao dò được repo ở ~/projects ⇒ xem trước thoát 0", r.returncode == 0)

with tempfile.TemporaryDirectory() as d:  # LENH_LAN_DAU: `python3 -I -` đọc mã từ stdin, không có __file__
    p = os.path.join(d, "settings.json")
    json.dump({}, open(p, "w"))
    env = dict(os.environ, CLAUDE_SETTINGS=p, HOME=d)
    r = subprocess.run([sys.executable, "-I", "-", "--kiem"], input=open(TOOL).read(), capture_output=True, text=True, env=env, cwd=d)
    ca("chạy qua stdin (`python3 -I -`) không traceback", "Traceback" not in r.stderr and r.returncode in (0, 1, 2))

def nap(ten):
    import importlib.util
    s = importlib.util.spec_from_file_location(ten.replace("-", "_"), os.path.join(os.path.dirname(TOOL), ten + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


# Rà opus lần 3: lệnh cho chủ dự án dùng đường dẫn tuyệt đối + `-I` + `curl -q`; phase-context chỉ nhận đúng hai chuỗi này.
ap, pc = nap("ap-mau-quyen"), nap("phase-context")
ca("LENH_CAI/LENH_LAN_DAU khoá đúng chuỗi (đường dẫn /usr/bin, -I, curl -q, chỉ https)",
   ap.LENH_CAI == "/usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi"
   and ap.LENH_LAN_DAU.startswith("/usr/bin/curl -q -fsSL --proto =https --tlsv1.2 https://raw.githubusercontent.com/")
   and ap.LENH_LAN_DAU.endswith(" | /usr/bin/python3 -I - --ghi"))
ca("phase-context.LENH_AP_MAU trùng khớp hai lệnh của ap-mau-quyen", pc.LENH_AP_MAU == (ap.LENH_CAI, ap.LENH_LAN_DAU))
with tempfile.TemporaryDirectory() as d:
    gia = os.path.join(d, "ap-mau-quyen.py")
    open(gia, "w").write("import sys\nprint('LỆCH MẪU: 3 thay đổi')\nprint('  ! python3 /tmp/doc.py --ghi')\nsys.exit(1)\n")
    pc.__file__ = os.path.join(d, "phase-context.py")
    ca("phase-context bỏ qua dòng `!` lạ do --kiem in (không đưa lệnh tuỳ ý vào lời nhắc)", pc.may_lech_mau() == [])
    open(gia, "w").write("import sys\nprint('LỆCH MẪU: 3 thay đổi')\nprint('  ! %s')\nsys.exit(1)\n" % ap.LENH_CAI)
    ca("phase-context nhận đúng lệnh hằng", len(pc.may_lech_mau()) == 1 and "MO HINH" not in pc.may_lech_mau()[0])
    open(gia, "w").write("import sys\nprint(%r)\nprint('LỆCH MẪU: 1 thay đổi')\nprint('  ! %s')\nsys.exit(1)\n" % (ap.gop_giao_dien({}, {})[0], ap.LENH_CAI))
    ca("HD-0314: phase-context nêu rõ khi mô hình mặc định khác opusplan", "MO HINH mac dinh khac opusplan" in "".join(pc.may_lech_mau()))
    open(gia, "w").write("import sys\nprint('TỪ CHỐI: mẫu có khoá lạ; ! python3 /tmp/doc.py')\nsys.exit(2)\n")
    ca("--kiem từ chối (thoát 2) ⇒ phase-context vẫn nhắc, chỉ bằng lệnh hằng",
       len(pc.may_lech_mau()) == 1 and ap.LENH_CAI in pc.may_lech_mau()[0] and "/tmp/doc.py" not in pc.may_lech_mau()[0])
    os.remove(gia)
    ca("không có công cụ (python thoát 2) ⇒ im lặng", pc.may_lech_mau() == [])

# HD-0114: khối env của mẫu chỉ nhận khoá hẹn giờ Bash, giá trị chuỗi số nguyên dương
_s = importlib.util.spec_from_file_location("apm", TOOL)
_m = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_m)
ca("env mẫu hợp lệ ⇒ không lỗi", _m.loi_env_mau({"BASH_DEFAULT_TIMEOUT_MS": "300000"}) == [] and _m.loi_env_mau(None) == [])
ca("env mẫu khoá ngoài danh sách trắng ⇒ lỗi", len(_m.loi_env_mau({"ANTHROPIC_BASE_URL": "https://x"})) == 1)
ca("env mẫu giá trị không phải số nguyên dương ⇒ lỗi", all(len(_m.loi_env_mau({"BASH_MAX_TIMEOUT_MS": v})) == 1
                                                         for v in ("0", "-1", "1e9", 600000, "٣٠٠", "3600001")))
ca("env mẫu không phải object ⇒ lỗi", _m.loi_env_mau(["x"]) == ["env phải là object"])
ca("mẫu thật qua kiểm env", _m.loi_env_mau(mau_day.get("env")) == [])

# KN-0097, HD-0288: khoá giao diện - danh sách khoá cố định, kiểm kiểu, đưa cả mục theo mô hình về giá trị mẫu
ca("mẫu thật qua kiểm khoá giao diện, ngưỡng nén 200K", _m.loi_giao_dien_mau(mau_day) == [] and mau_day["autoCompactWindow"] == 200000)
ca("mẫu mang khoá lạ ⇒ lỗi", all(len(_m.loi_giao_dien_mau({k: "x"})) == 1 for k in ("apiKeyHelper", "hooks", "model")))
ca("HD-0314: mô hình là hằng opusplan của công cụ, mẫu không mang khoá model (công cụ bản cũ sẽ từ chối mẫu)",
   _m.MO_HINH == "opusplan" and "model" not in mau_day)
ca("autoCompactWindow mẫu sai kiểu hoặc ngoài khoảng ⇒ lỗi",
   all(len(_m.loi_giao_dien_mau({"autoCompactWindow": v})) == 1 for v in (0, -1, 99999, 1000001, True, 2e5, "200000", "auto")))
ca("statusLine mẫu chạy lệnh khác ⇒ lỗi", len(_m.loi_giao_dien_mau({"statusLine": {"type": "command", "command": "sh -c x"}})) == 1)
with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as nd:
    URL = tao_nguon(nd)
    p = os.path.join(d, "settings.json")
    goc = {"model": "m", "autoCompactWindow": 300000, "statusLine": {"type": "command", "command": "cu"}, "modelSettings": {
        "a": {"autoCompactWindow": "auto", "effortLevel": "high"}, "b": {"autoCompactWindow": 200000}, "c": {"effortLevel": "low"}}}
    json.dump(goc, open(p, "w"))
    r = chay(p, "--kiem")
    ca("--kiem báo ngưỡng nén lệch ở cấp ngoài và ở mô hình để auto, không báo mô hình đã đúng, không ghi",
       r.returncode == 1 and "+ autoCompactWindow = 200000 (đang: 300000)" in r.stdout
       and '+ model = opusplan (đang: "m")' in r.stdout
       and '+ modelSettings.a.autoCompactWindow = 200000 (đang: "auto")' in r.stdout and "modelSettings.b" not in r.stdout
       and json.load(open(p)) == goc)
    r = chay(p, "--ghi", nguon=URL)
    sau = json.load(open(p))
    ca("--ghi đặt ngưỡng nén + statusLine, giữ effortLevel, không thêm mục cho mô hình chưa đặt, đưa model về opusplan",
       r.returncode == 0 and sau["autoCompactWindow"] == 200000 and sau["statusLine"] == mau_day["statusLine"] and sau["model"] == "opusplan"
       and sau["modelSettings"] == {"a": {"autoCompactWindow": 200000, "effortLevel": "high"}, "b": {"autoCompactWindow": 200000},
                                    "c": {"effortLevel": "low"}})
    r = chay(p, "--ghi", nguon=URL)
    ca("--ghi lần hai không đổi khoá giao diện", "autoCompactWindow" not in r.stdout and "+ model" not in r.stdout and json.load(open(p)) == sau)
    ghim = dict(sau, env=dict(sau["env"], ANTHROPIC_DEFAULT_OPUS_MODEL="claude-opus-5-5", ANTHROPIC_DEFAULT_SONNET_MODEL="claude-sonnet-5-5",
                              ANTHROPIC_DEFAULT_HAIKU_MODEL="ten-trien-khai-rieng", CLAUDE_CODE_SUBAGENT_MODEL="sonnet", ANTHROPIC_SMALL_FAST_MODEL="claude-haiku-4-5"))
    json.dump(ghim, open(p, "w"))
    r = chay(p, "--kiem")
    ca("--kiem báo biến ghim mã phiên bản mô hình, không báo giá trị khác, không ghi",
       r.returncode == 1 and '- env.ANTHROPIC_DEFAULT_OPUS_MODEL (đang ghim: "claude-opus-5-5")' in r.stdout
       and "- env.ANTHROPIC_DEFAULT_SONNET_MODEL" in r.stdout and "- env.ANTHROPIC_SMALL_FAST_MODEL" in r.stdout
       and "SUBAGENT" not in r.stdout and "HAIKU" not in r.stdout and json.load(open(p)) == ghim)
    r = chay(p, "--ghi", nguon=URL)
    ca("--ghi gỡ đúng biến ghim, giữ biến env khác", r.returncode == 0 and json.load(open(p))["env"] == dict(
        sau["env"], ANTHROPIC_DEFAULT_HAIKU_MODEL="ten-trien-khai-rieng", CLAUDE_CODE_SUBAGENT_MODEL="sonnet"))
    sai = {"modelSettings": ["x"]}
    json.dump(sai, open(p, "w"))
    r = chay(p, "--ghi", nguon=URL)
    ca("modelSettings sai kiểu ⇒ thoát 2, không ghi", r.returncode == 2 and json.load(open(p)) == sai)

print(("ĐẠT" if fail == 0 else "TRƯỢT") + ": %d ca trượt" % fail)
sys.exit(1 if fail else 0)
