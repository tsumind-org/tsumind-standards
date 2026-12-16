#!/usr/bin/env python3
"""Kiểm thử tsu-kv bằng bws GIẢ + dữ liệu GIẢ (không mạng, không bí mật thật). Chạy: python3 scripts/kv/test-tsu-kv.py"""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import json, os, stat, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); KV = os.path.join(HERE, "tsu-kv.py")
H = tempfile.mkdtemp(); CFG = H + "/.config/tsumind"; os.makedirs(CFG + "/bws", mode=0o700); os.chmod(CFG, 0o700)
TOK = "test-token-not-real-ACCESS"
V1, V2, V3 = "test-token-not-real-cf-001", "acct-not-real-0123", "it's \"q\" $X not-real"
open(CFG + "/bws/config", "w").write("[profiles.default]\n")
fd = os.open(CFG + "/bws-may-agent-doc.env", os.O_CREAT | os.O_WRONLY, 0o600); os.write(fd, f"BWS_ACCESS_TOKEN={TOK}\n".encode()); os.close(fd)
FX = H + "/fx.json"
json.dump({"projects": [{"id": "p1", "name": "tsumind-doc"}], "secrets": [
    {"id": "s1", "projectId": "p1", "key": "CLOUDFLARE_TSUMIND_CHI_DOC__CLOUDFLARE_API_TOKEN", "value": V1, "note": "han=2027-03-02"},
    {"id": "s2", "projectId": "p1", "key": "CLOUDFLARE_TSUMIND_CHI_DOC__CLOUDFLARE_ACCOUNT_ID", "value": V2, "note": ""},
    {"id": "s3", "projectId": "p1", "key": "LA__X", "value": V3, "note": ""},
    {"id": "s4", "projectId": "p1", "key": "khong-quy-uoc", "value": "zzz-not-real", "note": ""},
    {"id": "s5", "projectId": "p1", "key": "UBND_CLOUDFLARE_TEN_MIEN__CLOUDFLARE_API_TOKEN", "value": V1, "note": ""}]}, open(FX, "w"))
FAKE = H + "/bws"
open(FAKE, "w").write(f"""#!/usr/bin/env python3
import json, os, sys
a = sys.argv[1:]
if {TOK!r} in " ".join(a): print("TOKEN TRONG ARGV", file=sys.stderr); sys.exit(9)
if os.environ.get("BWS_ACCESS_TOKEN") != {TOK!r}: print("sai token", file=sys.stderr); sys.exit(4)
fx = json.load(open({FX!r}))
if a[-2:] == ["project", "list"]: print(json.dumps(fx["projects"]))
elif a[-2:] == ["secret", "list"]: print(json.dumps(fx["secrets"]))
else: sys.exit(5)
""")
os.chmod(FAKE, 0o700)
ENV = dict(os.environ, TSU_KV_HOME=H, TSU_KV_BWS=FAKE); ENV.pop("TSU_KV_TAI_KHOAN", None)
def run(*a, cwd=None):
    r = subprocess.run(["python3", KV, *a], env=ENV, capture_output=True, text=True, cwd=cwd)
    return r.returncode, r.stdout + r.stderr
ok = []; 
def chk(ten, dk): ok.append((ten, bool(dk)))
def sach(out): return all(v not in out for v in (V1, V2, V3, TOK, "zzz-not-real"))

c, o = run("kiem"); chk("kiem đạt + in project", c == 0 and "tsumind-doc" in o and sach(o))
c, o = run("liet-ke"); chk("liet-ke không lộ giá trị", c == 0 and "CLOUDFLARE_API_TOKEN" in o and sach(o) and "\t26\t" in o)
c, o = run("liet-ke", "--bo", "cloudflare-tsumind-chi-doc"); chk("liet-ke lọc bó", c == 0 and "\nla\t" not in o and sach(o))
P = CFG + "/cloudflare-tsumind-chi-doc.env"
c, o = run("nap", "cloudflare-tsumind-chi-doc"); chk("nap mặc định", c == 0 and os.path.isfile(P) and sach(o))
chk("nap quyền 600", stat.S_IMODE(os.stat(P).st_mode) == 0o600)
chk("nap đúng nội dung", sorted(open(P).read().splitlines()) == sorted([f"CLOUDFLARE_API_TOKEN={V1}", f"CLOUDFLARE_ACCOUNT_ID={V2}"]))
c, o = run("nap", "cloudflare-tsumind-chi-doc"); chk("nap lần 2 khớp", c == 0 and "đã khớp" in o)
open(P, "w").write(f"CLOUDFLARE_API_TOKEN=old-not-real\nKHAC=giu-nguyen\n"); os.chmod(P, 0o600)
c, o = run("nap", "cloudflare-tsumind-chi-doc"); chk("nap khác giá trị cần --ghi-de", c == 1 and "--ghi-de" in o and sach(o))
c, o = run("nap", "cloudflare-tsumind-chi-doc", "--ghi-de"); d = open(P).read()
chk("nap --ghi-de giữ biến khác", c == 0 and "KHAC=giu-nguyen" in d and f"CLOUDFLARE_API_TOKEN={V1}" in d and sach(o))
c, o = run("so-sanh", "cloudflare-tsumind-chi-doc", P); chk("so-sanh khớp", c == 0 and "khớp" in o and sach(o))
c, o = run("nap", "la", "--luu", H + "/la.env")
chk("nap giá trị ký tự đặc biệt", c == 0 and subprocess.run(["bash", "-c", f"set -a; . {H}/la.env; set +a; [ \"$X\" = {json.dumps(V3).replace('$', chr(92)+'$')} ]"]).returncode == 0)
c, o = run("nap", "khong-co"); chk("bó không có ⇒ lỗi", c == 1 and sach(o))
c, o = run("nap", "la", "--luu", "/mnt/c/x.env"); chk("từ chối ổ Windows", c == 1 and "Windows" in o)
c, o = run("chay", "cloudflare-tsumind-chi-doc", "--", "python3", "-c",
           f"import os,sys; sys.exit(0 if os.environ['CLOUDFLARE_API_TOKEN']=={V1!r} and 'BWS_ACCESS_TOKEN' not in os.environ else 1)")
chk("chay tiêm biến, không lộ access token", c == 0 and sach(o))
c, o = run("chay", "la", "--", "printenv"); chk("chay printenv bị từ chối", c == 1 and sach(o))
c, o = run("chay", "la", "--", "env"); chk("chay env bị từ chối", c == 1)
# Tài khoản kho của khách (XD-0012, ADR-0007 mục 3 điểm 9): `may-ubnd` chỉ dùng được trong repo xanuicam/ubnd.
fd = os.open(CFG + "/bws-may-ubnd.env", os.O_CREAT | os.O_WRONLY, 0o600); os.write(fd, f"BWS_ACCESS_TOKEN={TOK}\n".encode()); os.close(fd)
def repo_gia(ten, url):
    d = os.path.join(H, ten); os.makedirs(d)
    subprocess.run(["git", "init", "-q", d], check=True)
    subprocess.run(["git", "-C", d, "remote", "add", "origin", url], check=True)
    return d
R_UBND = repo_gia("ubnd", "https://github.com/xanuicam/ubnd.git")
R_SSH = repo_gia("ubnd-ssh", "git@github.com:xanuicam/ubnd.git")
R_KHAC = repo_gia("khac", "https://github.com/tsumind-org/tsufiles.git")
R_GIA = repo_gia("gia", "https://github.com/xanuicam/ubnd-app.git")
B_UBND = "ubnd-cloudflare-ten-mien"; TKU = ("--tai-khoan", "may-ubnd")
c, o = run(*TKU, "nap", B_UBND, "--luu", H + "/u1.env", cwd=R_UBND); chk("may-ubnd nạp được trong đúng repo", c == 0 and sach(o))
c, o = run(*TKU, "kiem", cwd=R_SSH); chk("may-ubnd nhận remote SSH", c == 0)
c, o = run(*TKU, "nap", B_UBND, "--luu", H + "/u3.env", cwd=R_KHAC)
chk("may-ubnd bị từ chối ở repo khác", c == 1 and "xanuicam/ubnd" in o and not os.path.exists(H + "/u3.env") and sach(o))
c, o = run(*TKU, "liet-ke", cwd=R_GIA); chk("may-ubnd từ chối repo tên gần giống", c == 1)
c, o = run(*TKU, "chay", B_UBND, "--", "true", cwd=H); chk("may-ubnd bị từ chối ngoài git", c == 1 and "không xác định" in o)
c, o = run("kiem", cwd=R_KHAC); chk("tài khoản TsuMIND không bị luật repo khách ảnh hưởng", c == 0)
os.makedirs(R_UBND + "/scripts/con")
c, o = run(*TKU, "kiem", cwd=R_UBND + "/scripts/con"); chk("may-ubnd đạt trong thư mục con của repo", c == 0)
R_USER = repo_gia("ubnd-user", "https://bot@github.com/XanuiCam/UBND.git")
c, o = run(*TKU, "kiem", cwd=R_USER); chk("may-ubnd nhận URL có user@ + chữ hoa", c == 0)
R_EVIL = repo_gia("evil", "https://evil.example/github.com/xanuicam/ubnd")
c, o = run(*TKU, "kiem", cwd=R_EVIL); chk("may-ubnd từ chối URL giả chèn github.com", c == 1)
ENV_NOGIT = dict(ENV, PATH="/nonexistent")
r = subprocess.run([sys.executable, KV, *TKU, "kiem"], env=ENV_NOGIT, capture_output=True, text=True, cwd=R_UBND)
chk("may-ubnd từ chối khi không có git", r.returncode == 1)
fd = os.open(CFG + "/ubnd-cloudflare-ten-mien.env", os.O_CREAT | os.O_WRONLY, 0o600); os.write(fd, b"CLOUDFLARE_API_TOKEN=test-token-not-real-ubnd\n"); os.close(fd)
O2 = CFG + "/bws/nhap-khach.json"
c, o = run("tao-tep-nhap", "--ra", O2, "ubnd-cloudflare-ten-mien=tsumind-ghi"); chk("tao-tep-nhap: bó khách vào project TsuMIND bị từ chối", c == 1 and not os.path.exists(O2))
c, o = run("tao-tep-nhap", "--ra", O2, "cloudflare-tsumind-chi-doc=ubnd-ha-tang"); chk("tao-tep-nhap: bó TsuMIND vào project khách bị từ chối", c == 1 and not os.path.exists(O2))
c, o = run("tao-tep-nhap", "--ra", O2, "ubnd-cloudflare-ten-mien=ubnd-ha-tang", H + "/la.env=tsumind-ghi")
chk("tao-tep-nhap: trộn kho khách + TsuMIND bị từ chối", c == 1 and "trộn" in o and not os.path.exists(O2))
c, o = run("tao-tep-nhap", "--ra", O2, "ubnd-cloudflare-ten-mien=ubnd-ha-tang"); chk("tao-tep-nhap: bó khách vào đúng project khách", c == 0 and sach(o))
run("xoa-tep-nhap", O2)
os.chmod(CFG + "/bws-may-agent-doc.env", 0o644)
c, o = run("kiem"); chk("token quyền 644 bị từ chối", c == 1 and "600" in o)
os.chmod(CFG + "/bws-may-agent-doc.env", 0o600)
c, o = run("--tai-khoan", "la-hoac", "kiem"); chk("tài khoản lạ bị từ chối", c == 1)
c, o = run("--tai-khoan", "may-agent-ghi", "kiem"); chk("thiếu tệp token ⇒ hướng dẫn dat-khoa", c == 1 and "dat-khoa" in o)
c, o = run("dat-khoa", "may-agent-doc"); chk("dat-khoa từ chối khi không TTY", c == 1 and "terminal" in o)
LOG = H + "/.local/state/tsumind/kv-nhat-ky.tsv"
chk("nhật ký lỗi ghi tên bó", any(l.split("\t")[2:4] == ["nap", "khong-co"] and l.rstrip().endswith("loi") for l in open(LOG)))
# tao-tep-nhap / xoa-tep-nhap: đọc tệp .env máy (P, la.env) ⇒ JSON nhập 600, không in giá trị
OUT = H + "/nhap.json"
c, o = run("tao-tep-nhap", "--ra", OUT, "cloudflare-tsumind-chi-doc=tsumind-doc", H + "/la.env=tsumind-ghi")
d = json.load(open(OUT)) if os.path.isfile(OUT) else {}
chk("tao-tep-nhap đạt, không lộ giá trị", c == 0 and sach(o) and "dài" in o)
chk("tao-tep-nhap quyền 600", os.path.isfile(OUT) and stat.S_IMODE(os.stat(OUT).st_mode) == 0o600)
keys = {s["key"]: s for s in d.get("secrets", [])}; pids = {p["name"]: p["id"] for p in d.get("projects", [])}
chk("tao-tep-nhap đúng khuôn tên + project", set(pids) == {"tsumind-doc", "tsumind-ghi"}
    and keys.get("CLOUDFLARE_TSUMIND_CHI_DOC__CLOUDFLARE_API_TOKEN", {}).get("value") == V1
    and keys.get("CLOUDFLARE_TSUMIND_CHI_DOC__KHAC", {}).get("projectIds") == [pids.get("tsumind-doc")]
    and keys.get("LA__X", {}).get("value") == V3 and keys["LA__X"]["projectIds"] == [pids.get("tsumind-ghi")]
    and all(v not in s["note"] for s in keys.values() for v in (V1, V2, V3)))
c, o = run("tao-tep-nhap", "--ra", OUT, "la=tsumind-ghi"); chk("tao-tep-nhap không ghi đè khi thiếu --ghi-de", c == 1 and sach(o))
c, o = run("tao-tep-nhap", "--ra", H + "/x.json", "la=tsumind-tat-ca"); chk("tao-tep-nhap từ chối project lạ", c == 1)
c, o = run("tao-tep-nhap", "--ra", "/mnt/c/x.json", "la=tsumind-ghi"); chk("tao-tep-nhap từ chối ổ Windows", c == 1 and "Windows" in o)
os.chmod(H + "/la.env", 0o644)
c, o = run("tao-tep-nhap", "--ra", H + "/y.json", H + "/la.env=tsumind-ghi"); chk("tao-tep-nhap từ chối nguồn 644", c == 1 and "600" in o)
os.chmod(H + "/la.env", 0o600)
c, o = run("xoa-tep-nhap", P); chk("xoa-tep-nhap từ chối tệp không phải tệp nhập", c == 1 and os.path.isfile(P))
c, o = run("xoa-tep-nhap", OUT); chk("xoa-tep-nhap ghi đè + xoá", c == 0 and not os.path.exists(OUT) and sach(o))
chk("nhật ký có, 600, không giá trị", os.path.isfile(LOG) and stat.S_IMODE(os.stat(LOG).st_mode) == 0o600 and sach(open(LOG).read()))
sai = [t for t, d in ok if not d]
print(f"{len(ok) - len(sai)}/{len(ok)} dat"); print("SAI:", sai)
sys.exit(1 if sai else 0)
