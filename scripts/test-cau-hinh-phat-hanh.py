#!/usr/bin/env python3
"""Test cau-hinh-phat-hanh.py và tao-khoa-cap-nhat.sh bằng `gh` giả trong bộ nhớ (không mạng, khoá sinh ra bị bỏ ngay)."""
import base64, contextlib, copy, importlib.util, io, json, os, pty, shutil, subprocess, sys, tempfile

DAY = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("c", os.path.join(DAY, "cau-hinh-phat-hanh.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
R = "tsumind-org/thu"; loi = 0; TAM = tempfile.mkdtemp(); c.SAO_LUU = os.path.join(TAM, "sl")


def ktra(ten, dk):
    global loi
    loi += not dk
    print(("ĐÚNG  " if dk else "SAI   ") + ten)


class Gia:
    """Mô phỏng phần REST mà công cụ dùng; ghi lại mọi lệnh ghi."""
    def __init__(s, rs=(), env=None, cs=(), secret=("K",), secret_mt=(), wf="    environment: release\n x: ${{ secrets.K }}\n", hong=None):
        s.rs = {i + 1: dict(copy.deepcopy(r), id=i + 1) for i, r in enumerate(rs)}
        s.secret_mt = secret_mt; s.khac = []; s.env, s.cs, s.secret, s.wf, s.hong, s.ghi = env, list(cs), secret, wf, hong, []

    def __call__(s, d, pt="GET", than=None):
        d = d.split("?")[0].replace(f"repos/{R}/", "")
        if s.hong and s.hong in pt + " " + d:
            raise c.LoiGitHub(d, "HTTP 500")
        if pt != "GET":
            s.ghi.append((pt, d, than))
        if d == "rulesets":
            if pt == "POST":
                s.rs[len(s.rs) + 1] = dict(than, id=len(s.rs) + 1); return None
            return [{k: r[k] for k in ("id", "name", "target")} for r in s.rs.values()]
        if d.startswith("rulesets/"):
            i = int(d.split("/")[1])
            if pt == "PUT":
                s.rs[i] = dict(than, id=i)
            return copy.deepcopy(s.rs[i])
        if d == "environments/release":
            if pt == "PUT":
                s.env = {"can_admins_bypass": than["can_admins_bypass"], "deployment_branch_policy": than["deployment_branch_policy"],
                         "protection_rules": [{"type": "required_reviewers", "reviewers": [{"reviewer": {"login": c.NGUOI_DUYET}}]}]}; return None
            if s.env is None:
                raise c.LoiGitHub(d, "Not Found (HTTP 404)")
            return s.env
        if d.startswith("environments/") and (k := [e for e in s.khac if d == "environments/" + e["name"]]):
            return k[0]
        if d.endswith("deployment-branch-policies"):
            if pt == "POST":
                s.cs.append(than)
            return {"branch_policies": s.cs}
        if d == "environments":
            return {"environments": ([dict(s.env, name="release")] if s.env else []) + s.khac}
        if d == "actions/secrets":
            return {"secrets": [{"name": n} for n in s.secret]}
        if d == "environments/release/secrets":
            return {"secrets": [{"name": n} for n in s.secret_mt]}
        if d == "environments/kho/secrets":
            return {"secrets": [{"name": "KHO_GPG_KEY"}]}
        if d.endswith("secrets"):
            return {"secrets": []}
        if d == "contents/.github/workflows":
            return [{"name": "r.yml", "path": "r.yml"}]
        if d == "contents/r.yml":
            return {"content": base64.b64encode(s.wf.encode()).decode()}
        if d.startswith("users/"):
            return {"id": 7}
        raise AssertionError(d)


def chay(gia, *a):
    c.gh = gia; cu = sys.argv; sys.argv = ["x", *a]; o = io.StringIO()
    try:
        with contextlib.redirect_stdout(o), contextlib.redirect_stderr(o):
            ma = c.main()
    except SystemExit as e:
        ma = e.code
    finally:
        sys.argv = cu
    return ma, o.getvalue()


DU = [c.khuon_moi(t) for t in c.KHUON]
ENV = {"can_admins_bypass": False, "deployment_branch_policy": {"custom_branch_policies": True},
       "protection_rules": [{"type": "required_reviewers", "reviewers": [{"reviewer": {"login": c.NGUOI_DUYET}}]}]}
THE = {"name": "v*", "type": "tag"}
g = Gia(DU, ENV, [THE]); ma, _ = chay(g, "--kiem", R); ktra("đủ cấu hình: kiểm đạt, không ghi", ma == 0 and not g.ghi)
g = Gia(DU, ENV, [THE]); ma, _ = chay(g, "--ghi", R); ktra("đủ cấu hình: ghi không đổi gì", ma == 0 and not g.ghi)
g = Gia(); ma, o = chay(g, "--kiem", R); ktra("repo trống: kiểm trượt, không ghi", ma == 1 and not g.ghi and "chưa có Environment" in o)
g = Gia(); ma, _ = chay(g, "--ghi", R)
ktra("repo trống: ghi tạo đủ và đạt", ma == 0 and sorted(x[1] for x in g.ghi) ==
     ["environments/release", "environments/release/deployment-branch-policies", "rulesets", "rulesets"])
g = Gia(); ma, o = chay(g, "--ghi", "--chi-the", R)
ktra("--chi-the: chỉ tạo hai ruleset thẻ, không đụng Environment", ma == 0 and [x[1] for x in g.ghi] == ["rulesets", "rulesets"] and g.env is None and "Environment" not in o)
g = Gia([DU[0]]); ma, o = chay(g, "--kiem", "--chi-the", R); ktra("--chi-the: thiếu một ruleset thì trượt, không ghi", ma == 1 and not g.ghi)
rong = dict(copy.deepcopy(DU[0]), rules=[])
g = Gia([rong, DU[1]]); ma, o = chay(g, "--kiem", "--chi-the", R); ktra("--chi-the: đúng tên mà thiếu luật thì trượt", ma == 1 and "thêm luật deletion" in o)
ktra("có nhật ký kiểm toán", len(open(os.path.join(c.SAO_LUU, "kiem-toan.tsv")).readlines()) == 6)

long = copy.deepcopy(DU[0]); long.update(enforcement="disabled", bypass_actors=[{"actor_type": "Team", "actor_id": 9}])
long["rules"] = [{"type": "deletion"}, {"type": "required_signatures"}]; long["conditions"]["ref_name"] = {"include": ["refs/tags/v*", "refs/tags/x*"], "exclude": ["refs/tags/v0*"]}
g = Gia([long, DU[1]], ENV, [THE]); ma, _ = chay(g, "--ghi", R); m = g.rs[1]
ktra("ruleset lỏng: siết đủ", ma == 0 and m["enforcement"] == "active" and m["bypass_actors"] == [] and not m["conditions"]["ref_name"]["exclude"])
ktra("siết giữ luật và phạm vi có thêm", {r["type"] for r in m["rules"]} == {"deletion", "required_signatures", "update", "non_fast_forward"}
     and "refs/tags/x*" in m["conditions"]["ref_name"]["include"])
ktra("có bản sao ruleset cũ", any(f.endswith(".json") for f in os.listdir(c.SAO_LUU)))
chat = copy.deepcopy(DU[1]); chat["bypass_actors"] = []
g = Gia([DU[0], chat], ENV, [THE]); ma, ra = chay(g, "--ghi", R); ktra("mất người vượt: báo TRƯỢT, không tự nới", ma == 1 and not g.ghi and "thiếu người vượt" in ra)
g = Gia([DU[0], chat], ENV, [THE]); ma, ra = chay(g, "--kiem", R); ktra("--kiem thấy mất người vượt", ma == 1 and ra.count("thiếu người vượt") == 1)
nhanh = dict(copy.deepcopy(DU[0]), target="branch")
g = Gia([nhanh, *DU], ENV, [THE]); ma, _ = chay(g, "--ghi", R); ktra("ruleset nhánh trùng tên: không đụng", ma == 0 and not g.ghi)
g = Gia([DU[0], DU[0], DU[1]], ENV, [THE]); ma, _ = chay(g, "--ghi", R); ktra("hai ruleset cùng tên: dừng, không ghi", ma == 1 and not g.ghi)

for ten, env, cs in [("quản trị vượt được", dict(ENV, can_admins_bypass=True), [THE]), ("không có người duyệt", dict(ENV, protection_rules=[]), [THE]),
                     ("nhận nhánh lạ", ENV, [THE, {"name": "dev", "type": "branch"}]), ("không giới hạn nhánh", dict(ENV, deployment_branch_policy=None), [])]:
    g = Gia(DU, env, cs); ma, _ = chay(g, "--ghi", R); ktra(f"Environment {ten}: báo trượt, không sửa", ma == 1 and not g.ghi)
g = Gia(DU, ENV, [THE], secret=()); ma, o = chay(g, "--kiem", R); ktra("thiếu secret: nêu tên", ma == 1 and "thiếu K" in o)
g = Gia(DU, ENV, [THE], wf="on: push\n"); ma, _ = chay(g, "--kiem", R); ktra("không workflow nào dùng Environment: trượt", ma == 1)
KY = "    environment: release\n x: ${{ secrets['A_UPDATER_KEY'] }}\n"
g = Gia(DU, ENV, [THE], secret=("A_UPDATER_KEY",), wf=KY); ma, o = chay(g, "--kiem", R); ktra("secret ký ở cấp repo: trượt", ma == 1 and "cấp repo" in o)
g = Gia(DU, ENV, [THE], secret=(), secret_mt=("A_UPDATER_KEY",), wf=KY); ma, o = chay(g, "--kiem", R); ktra("secret ký ở đúng Environment: đạt", ma == 0)
la = copy.deepcopy(ENV); la["protection_rules"][0]["reviewers"] = [{"reviewer": {"login": "nguoi-la"}}]
g = Gia(DU, la, [THE]); ma, o = chay(g, "--kiem", R); ktra("người duyệt lạ: trượt, nêu tên", ma == 1 and "nguoi-la" in o)
la["protection_rules"][0]["reviewers"].append({"reviewer": {"login": c.NGUOI_DUYET}})
g = Gia(DU, la, [THE]); ma, o = chay(g, "--kiem", R); ktra("người lạ đứng cùng chủ dự án: vẫn trượt", ma == 1 and "nguoi-la" in o)
ktra("nhận đúng tên secret ký", all(c.SECRET_KY.search(t) for t in ("A_APK_STORE", "A_PLAY_UPLOAD_STORE", "A_STORE_PASSWORD", "WINDOWS_CERTIFICATE", "MAC_SIGNING", "CODESIGN_TOKEN", "WINDOWS_CODESIGN_PASSWORD"))
     and not any(c.SECRET_KY.search(t) for t in ("DESIGN_TOKEN", "VT_API_KEY", "TSU_VERSIONS_TOKEN")))
def khac(ten, nguoi, **them):
    g = Gia(DU, ENV, [THE]); g.khac = [{**ENV, **them, "name": ten, "protection_rules": [{"type": "required_reviewers", "reviewers": [{"reviewer": {"login": n}} for n in nguoi]}] if nguoi else []}]
    return chay(g, "--kiem", R)[0]
ktra("nơi khác: agent là người duyệt thì trượt", khac("production", ["tsumind-dev"]) == 1 and khac("production", [c.NGUOI_DUYET, "tsumind-dev"]) == 1)
ktra("nơi khác: nơi ký không ai duyệt thì trượt", khac("ky-android", []) == 1 and khac("kho", []) == 1)
ktra("nơi khác: design-* không phải nơi ký, *-signing thì phải", khac("design-preview", []) == 0 and khac("win-signing", []) == 1 and khac("design-signing", []) == 1
     and khac("windows-codesign", []) == 1 and khac("codesign", []) == 1 and khac("web_design", []) == 0)
ktra("nơi khác: deploy không cần người duyệt", khac("production", []) == 0 and khac("versions", []) == 0 and khac("ky-android", [c.NGUOI_DUYET]) == 0)
ktra("nơi ký khác: quản trị vượt được hoặc không giới hạn nhánh thì trượt", khac("ky-android", [c.NGUOI_DUYET], can_admins_bypass=True) == 1
     and khac("kho", [c.NGUOI_DUYET], deployment_branch_policy=None) == 1 and khac("production", [c.NGUOI_DUYET], can_admins_bypass=True) == 0)
tu = copy.deepcopy(ENV); tu["protection_rules"][0]["prevent_self_review"] = True
ktra("bật prevent_self_review là chặt hơn: vẫn đạt", chay(Gia(DU, tu, [THE]), "--kiem", R)[0] == 0)
an = copy.deepcopy(DU[0]); del an["bypass_actors"]
g = Gia([an, DU[1]], ENV, [THE]); ma, _ = chay(g, "--kiem", R); ktra("không đọc được người vượt: mã 2", ma == 2)
mien = copy.deepcopy(DU[1]); mien["bypass_actors"][0]["bypass_mode"] = "exempt"
g = Gia([DU[0], mien], ENV, [THE]); ma, _ = chay(g, "--ghi", R); ktra("quản trị kiểu exempt: đổi về always", ma == 0 and g.rs[2]["bypass_actors"] == [c.QUAN_TRI])
g = Gia(DU, hong="POST environments"); ma, _ = chay(g, "--ghi", R); g.hong = None; dau = ma; ma, _ = chay(g, "--ghi", R)
ktra("tạo Environment dở dang: chạy lại thì xong", dau == 1 and ma == 0 and g.cs == [THE])
giu = c.SAO_LUU; c.SAO_LUU = os.path.join(TAM, "tep", "x"); open(os.path.join(TAM, "tep"), "w").close()
g = Gia([long, DU[1]], ENV, [THE]); ma, _ = chay(g, "--ghi", R); ktra("không ghi được nhật ký: không đổi gì", ma == 1 and not g.ghi); c.SAO_LUU = giu
g = Gia(DU, None, hong="environments/release"); ma, _ = chay(g, "--ghi", R); ktra("lỗi 500 không bị coi là chưa có", ma == 1 and not g.ghi)
g = Gia(hong="rulesets"); ma, _ = chay(g, "--kiem", R); ktra("không đọc được GitHub: mã 2", ma == 2)
for a in (["--ghi", "nguoi-la/x"], ["--ghi", "--moi-truong", "production", R], ["--ghi", "a b"], [R], ["--ghi", "--kiem", R]):
    g = Gia(); ma, _ = chay(g, *a); ktra("từ chối " + " ".join(a), ma == 2 and not g.ghi)

# --- script tạo khoá: gh và age giả, chạy trong terminal giả
B = os.path.join(TAM, "bin"); os.mkdir(B); G = os.path.join(TAM, "g"); os.mkdir(G)
open(B + "/gh", "w").write(f'''#!/usr/bin/env bash
case "$1 $2" in
"auth token") echo gia ;;
"secret list") cat {G}/co 2>/dev/null; exit 0 ;;
"api repos/"*organization*) exit 0 ;;
"api repos/"*) cat {G}/repo 2>/dev/null; exit 0 ;;
"secret set") [ ! -e {G}/hong ] || exit 1; cat > {G}/nhan; echo "$*" > {G}/lenh ;;
*) exit 1 ;;
esac''')
open(B + "/age", "w").write('#!/usr/bin/env bash\nwhile [ $# -gt 0 ]; do [ "$1" = -o ] && o=$2; shift; done; cat > "$o"\n')
for f in ("gh", "age"):
    os.chmod(f"{B}/{f}", 0o700)
S = os.path.join(TAM, "s"); os.mkdir(S); shutil.copy(os.path.join(DAY, "tao-khoa-cap-nhat.sh"), S)
SL = tempfile.mkdtemp(dir=DAY)  # ngoài tmpfs; có .git của repo nên dùng để thử ca bị từ chối
NN = os.path.join(TAM, "nn"); open(NN, "w").write("age1" + "q" * 58 + "\n")


def khoa(dat=True, tty=True, env=None, sl=None, **kw):
    open(S + "/cau-hinh-phat-hanh.py", "w").write("print('''" + "\n".join(
        f"  {'ĐẠT  ' if dat else 'TRƯỢT'} {m}" for m in ("ruleset release-tags", "ruleset release-tags-admin-only", "Environment release")) + "''')")
    a = {"--repo": R, "--secret": "THU_UPDATER_KEY", "--kid": "thu-updater-2026", "--jwks": TAM + "/jwks.json", "--sao-luu": sl or KHO, "--nguoi-nhan": NN}
    a.update(kw); lenh = ["bash", S + "/tao-khoa-cap-nhat.sh"] + [x for k, v in a.items() for x in (k, v)]
    e = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}; e["PATH"] = B + ":" + e["PATH"]; e.update(env or {})
    if not tty:
        r = subprocess.run(lenh, env=e, capture_output=True, text=True, stdin=subprocess.DEVNULL); return r.returncode, r.stdout + r.stderr
    m, s = pty.openpty(); p = subprocess.Popen(lenh, env=e, stdin=s, stdout=s, stderr=s); os.close(s); ra = b""
    with contextlib.suppress(OSError):
        while b := os.read(m, 4096):
            ra += b
    os.close(m); return p.wait(), ra.decode()


KHO = os.path.join(TAM, "kho"); os.mkdir(KHO)
ram = subprocess.run(["stat", "-f", "-c", "%T", KHO], capture_output=True, text=True).stdout.strip() == "tmpfs"
if ram:  # /tmp là ổ RAM trên máy này: dùng thư mục nhà
    KHO = tempfile.mkdtemp(dir=os.path.expanduser("~"))
try:
    sach = lambda: not os.path.exists(G + "/nhan") and not os.path.exists(TAM + "/jwks.json") and not os.listdir(KHO)
    for ten, kw in [("agent chạy", dict(env={"CLAUDECODE": "1"})), ("không phải terminal", dict(tty=False)), ("Environment chưa đạt", dict(dat=False)),
                    ("sao lưu trong repo", dict(sl=SL)), ("kid sai khuôn", {"--kid": "../x"}), ("người nhận sai", {"--nguoi-nhan": B + "/gh"})]:
        ma, _ = khoa(**kw); ktra(f"tạo khoá từ chối: {ten}", ma != 0 and sach())
    open(G + "/co", "w").write("THU_UPDATER_KEY\n"); ma, _ = khoa(); ktra("tạo khoá từ chối: secret đã có", ma != 0 and sach()); os.remove(G + "/co")
    open(G + "/repo", "w").write("THU_UPDATER_KEY\n"); ma, _ = khoa(); ktra("tạo khoá từ chối: secret đã có ở cấp repo", ma != 0 and sach()); os.remove(G + "/repo")
    RO = os.path.join(TAM, "ro"); os.mkdir(RO, 0o500); ma, _ = khoa(**{"--jwks": RO + "/j.json"}); ktra("tạo khoá từ chối: không ghi được jwks", ma != 0 and sach())
    open(G + "/hong", "w").close(); ma, o = khoa(); os.remove(G + "/hong")
    ktra("GitHub không nhận secret: hướng dẫn cách chạy lại", ma != 0 and "xoá" in o and not os.path.exists(TAM + "/jwks.json"))
    for f in os.listdir(KHO):
        os.remove(os.path.join(KHO, f))
    ma, o = khoa(); rieng = open(G + "/nhan").read() if os.path.exists(G + "/nhan") else ""
    than = "".join(rieng.split("\n")[1:-2])
    ktra("tạo khoá: xong không hỏi gì", ma == 0 and "PRIVATE KEY" in rieng)
    ktra("tạo khoá: không in khoá riêng, không nằm trong tham số", len(than) > 40 and than not in o and "PRIVATE" not in o and than not in open(G + "/lenh").read())
    pub = subprocess.run(["openssl", "pkey", "-pubout", "-outform", "DER"], input=rieng.encode(), capture_output=True).stdout[-32:]
    ktra("tạo khoá: khoá công khai khớp", json.load(open(TAM + "/jwks.json"))["keys"][0]["x"] == base64.urlsafe_b64encode(pub).decode().rstrip("="))
    ktra("tạo khoá: bản sao lưu quyền 600", os.stat(KHO + "/thu-updater-2026.age").st_mode & 0o777 == 0o600)
    truoc = rieng; ma, _ = khoa(); ktra("tạo khoá lần hai bị từ chối", ma != 0 and open(G + "/nhan").read() == truoc)
finally:
    shutil.rmtree(SL); shutil.rmtree(KHO, ignore_errors=True); shutil.rmtree(TAM)
print("ĐẠT mọi ca" if not loi else f"{loi} ca SAI"); sys.exit(bool(loi))
