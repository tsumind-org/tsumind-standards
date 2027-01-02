#!/usr/bin/env python3
"""Kiểm thử tsu-kv bằng bws GIẢ + dữ liệu GIẢ (không mạng, không bí mật thật). Chạy: python3 scripts/kv/test-tsu-kv.py"""
import base64, sys; sys.dont_write_bytecode = True  # noqa: E702
import atexit, fcntl, json, os, shutil, signal, stat, subprocess, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__)); KV = os.path.join(HERE, "tsu-kv.py")
H = tempfile.mkdtemp(); atexit.register(shutil.rmtree, H, True); CFG = H + "/.config/tsumind"; os.makedirs(CFG + "/bws", mode=0o700); os.chmod(CFG, 0o700)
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
TT = H + "/.local/state/tsumind/kv-trang-thai.json"
def tt(): return json.load(open(TT)) if os.path.isfile(TT) else {}
chk("trạng thái: kiem đạt được ghi, 600, chỉ mốc giờ và kết luận", stat.S_IMODE(os.stat(TT).st_mode) == 0o600 and set(tt()) == {"may-agent-doc"}
    and set(tt()["may-agent-doc"]) == {"kq", "luc"} and tt()["may-agent-doc"]["kq"] == "dat")
c, o = run("--tai-khoan", "may-agent-ghi", "kiem")
chk("chưa nối kho: câu lỗi chỉ đúng quy trình mỗi máy một token", c == 1 and "CHƯA NỐI KHO" in o and "may-agent-ghi-<máy>-YYYYMMDD" in o and "ADR-0058" in o and "KV1" not in o)
chk("trạng thái: chưa nối được ghi riêng, giữ mục cũ", tt()["may-agent-ghi"]["kq"] == "chua-noi" and tt()["may-agent-doc"]["kq"] == "dat")
c, o = run("--tai-khoan", "../la", "kiem"); chk("trạng thái: tài khoản lạ không được ghi", c == 1 and set(tt()) == {"may-agent-doc", "may-agent-ghi"})
open(TT, "w").write("hong{"); c, o = run("kiem"); chk("trạng thái: tệp hỏng thì ghi lại, lệnh vẫn đạt", c == 0 and set(tt()) == {"may-agent-doc"})
c, o = run("--tai-khoan", "may-agent-ghi", "xac-minh"); chk("trạng thái: xac-minh không vào được kho ghi loi", c == 1 and tt()["xac-minh"]["kq"] == "loi")
def dat_cu(): json.dump({"may-agent-doc": {"kq": "dat", "luc": 1}, "xac-minh": {"kq": "dat", "can_sua": 0, "luc": 1}}, open(TT, "w"))
def voi_bws(nd, *a):  # chạy với bws giả khác, tài khoản điều phối mượn khoá thử
    f = H + "/bws-khac"; open(f, "w").write(nd); os.chmod(f, 0o700); k = CFG + "/bws-may-agent-ghi.env"
    shutil.copy(CFG + "/bws-may-agent-doc.env", k); os.chmod(k, 0o600); ENV["TSU_KV_BWS"] = f
    try:
        return run(*a)
    finally:
        ENV["TSU_KV_BWS"] = FAKE; os.unlink(k)
for ten, nd in (("kho rỗng", "#!/bin/sh\necho '[]'\n"), ("JSON sai khuôn", "#!/bin/sh\necho '[1]'\n"), ("bws hỏng", "\x7fELFhong")):
    dat_cu(); c, o = voi_bws(nd, "kiem"); chk(f"trạng thái: {ten} thì kiem không để lại dat", c == 1 and tt()["may-agent-doc"]["kq"] == "loi")
    dat_cu(); c, o = voi_bws(nd, "--tai-khoan", "may-agent-ghi", "xac-minh"); chk(f"trạng thái: {ten} thì lượt tuần ghi loi", c == 1 and tt()["xac-minh"]["kq"] == "loi")
for ten, nd in (("ký tự lạ", '{"x":"\\ud800"}'), ("lồng quá sâu", "[" * 200000)):
    open(TT, "w").write(nd); c, o = run("kiem"); chk(f"trạng thái: tệp {ten} không làm hỏng lệnh", c == 0 and set(tt()) == {"may-agent-doc"})
with open(TT + ".khoa", "w") as kh:
    fcntl.flock(kh, fcntl.LOCK_EX); t0 = time.time(); c, o = run("kiem")
    chk("trạng thái: khoá bị giữ thì bỏ qua, không treo", c == 0 and time.time() - t0 < 5 and "không ghi được" in o)
json.dump({"xac-minh": {"kq": "loi", "luc": 1}}, open(TT, "w"))
c, o = run("xac-minh", "khong-co"); chk("trạng thái: xac-minh gọi đích danh không tính là lượt tuần", c == 1 and tt()["xac-minh"]["kq"] == "loi")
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
# chay --tep: tệp tạm trong bộ nhớ, tự xoá kể cả khi lệnh lỗi hoặc bị ngắt (ADR-0058)
T = tempfile.mkdtemp(dir="/dev/shm"); ENV["TSU_KV_TAM"] = T
MA = ("import os,stat,sys; p=os.environ['F']; print(p); d=open(p).read(); "
      f"sys.exit(7 if stat.S_IMODE(os.stat(p).st_mode)==0o600 and 'CLOUDFLARE_API_TOKEN={V1}' in d and 'CLOUDFLARE_API_TOKEN' not in os.environ else 1)")
c, o = run("chay", "cloudflare-tsumind-chi-doc", "--tep", "F", "--", "python3", "-c", MA)
chk("chay --tep: đúng nội dung, 600, trả mã của lệnh", c == 7 and T in o and sach(o)); chk("chay --tep: xoá tệp khi xong", os.listdir(T) == [])
c, o = run("chay", "la", "--tep", "F", "--", "lenh-khong-co"); chk("chay --tep: lệnh không có vẫn xoá tệp", c == 1 and os.listdir(T) == [])
c, o = run("chay", "la", "--tep", "--", "true"); chk("chay --tep thiếu tên biến bị từ chối", c == 1 and os.listdir(T) == [])
pr = subprocess.Popen(["python3", KV, "chay", "la", "--tep", "F", "--", "sh", "-c", "echo san; exec sleep 30"], env=ENV, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
pr.stdout.readline(); co = len(os.listdir(T)); pr.terminate(); ma = pr.wait(10)
chk("chay --tep: bị ngắt vẫn xoá tệp", co == 1 and ma == 143 and os.listdir(T) == [])
ENV["TSU_KV_TAM"] = H; ENV["XDG_RUNTIME_DIR"] = H
loai = subprocess.run(["stat", "-f", "-c", "%T", H], capture_output=True, text=True).stdout.strip()
MA2 = "import os,sys; sys.exit(0 if os.environ['F'].startswith('/dev/shm/') else 1)"
c, o = run("chay", "la", "--tep", "F", "--", "python3", "-c", MA2); chk("chay --tep: bỏ qua thư mục trên đĩa", c == 0 or loai == "tmpfs")
ENV["TSU_KV_TAM"] = T
c, o = run("chay", "la", "--tep", "F", "--", "sh", "-c", 'mkdir "$(dirname "$F")/con"; exit 3'); chk("chay --tep: lệnh con tạo thư mục cạnh tệp", c == 3 and os.listdir(T) == [])
c, o = run("chay", "la", "--tep", "F", "--", "sh", "-c", 'rm -r "$(dirname "$F")"'); chk("chay --tep: lệnh con tự xoá thư mục", c == 0 and os.listdir(T) == [])
DEM = "import signal,sys,time; n=[]; signal.signal(signal.SIGINT, lambda *a: n.append(1)); print('san', flush=True); t=time.time()\nwhile time.time()-t<1.5: time.sleep(.1)\nsys.exit(len(n))"
for so, mong in ((signal.SIGINT, 1), (signal.SIGQUIT, 131)):
    pr = subprocess.Popen(["python3", KV, "chay", "la", "--tep", "F", "--", "python3", "-c", DEM], env=ENV, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, start_new_session=True)
    pr.stdout.readline(); os.killpg(pr.pid, so); ma = pr.wait(10)
    chk(f"chay --tep: {so.name} từ terminal tới lệnh con đúng một lần, xoá tệp", ma == mong and os.listdir(T) == [])
os.mkdir(T + "/tsu-kv-99999999-abc"); open(T + "/tsu-kv-99999999-abc/bo.env", "w").close(); os.mkdir(T + f"/tsu-kv-{os.getpid()}-abc")
run("chay", "la", "--tep", "F", "--", "true"); chk("chay --tep: dọn thư mục của tiến trình đã chết, giữ của tiến trình đang chạy", os.listdir(T) == [f"tsu-kv-{os.getpid()}-abc"])
os.rmdir(T + f"/tsu-kv-{os.getpid()}-abc"); os.rmdir(T)
# xac-minh: máy chủ giả ở 127.0.0.1 (không mạng)
import http.server, threading
NHAN = []; A, B = "a" * 32, "b" * 32
class GIA(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        t = self.headers.get("Authorization", "").replace("Bearer ", "") or self.headers.get("x-apikey", "")
        NHAN.append(self.path)
        ma, d = 401, {}
        if t.startswith("chet") and "cloudflare" in self.path: d = {"errors": [{"code": 1000, "message": "Invalid API Token"}]}
        if t == "ip-not-real": ma, d = 403, {"errors": [{"code": 9109, "message": "Cannot use the access token from location"}]}
        elif t == "la-not-real": ma, d = 200, {"result": ["la"]}
        elif f"/accounts/{A}/tokens/verify" in self.path and t in ("song-not-real", "tat-not-real"):
            ma, d = 200, {"result": {"status": "active" if t[0] == "s" else "disabled", "expires_on": "2027-03-02T00:00:00Z"}}
        elif t == "loi-may-chu": ma = 503
        elif "resend" in self.path: d = {"name": "restricted_api_key" if t == "gui-not-real" else "validation_error", "message": "API key is invalid"}
        elif "vercel" in self.path and t == "chuyen-not-real": ma = 302
        elif "virustotal" in self.path and t == "vt-not-real": ma = 200
        self.send_response(ma)
        if ma == 302: self.send_header("Location", f"http://127.0.0.1:{CONG}/bi-chuyen")
        self.end_headers(); self.wfile.write(json.dumps(d).encode())
MC = http.server.ThreadingHTTPServer(("127.0.0.1", 0), GIA); CONG = MC.server_address[1]
threading.Thread(target=MC.serve_forever, daemon=True).start()
def bi_mat(bo, note="han=2027-03-02", **v):
    return [{"id": bo + k, "projectId": "p1", "key": f"{bo.upper().replace('-', '_')}__{k}", "value": x, "note": note} for k, x in v.items()]
json.dump({"projects": [], "secrets":
    bi_mat("cloudflare-a-tot", CLOUDFLARE_API_TOKEN="song-not-real", CLOUDFLARE_ACCOUNT_ID=A)
    + bi_mat("cloudflare-a-thieu", CLOUDFLARE_API_TOKEN="song-not-real")
    + bi_mat("cloudflare-a-lech", "quyen doc; han=2026-01-01", CLOUDFLARE_API_TOKEN="song-not-real", CLOUDFLARE_ACCOUNT_ID=A)
    + bi_mat("cloudflare-a-tat", CLOUDFLARE_API_TOKEN="tat-not-real", CLOUDFLARE_ACCOUNT_ID=A)
    + bi_mat("cloudflare-a-chet", CLOUDFLARE_API_TOKEN="chet-not-real", CLOUDFLARE_ACCOUNT_ID=A)
    + bi_mat("cloudflare-b-le", CLOUDFLARE_API_TOKEN="chet-not-real")
    + bi_mat("cloudflare-a-ip", CLOUDFLARE_API_TOKEN="ip-not-real", CLOUDFLARE_ACCOUNT_ID=A)
    + bi_mat("cloudflare-a-muon", CLOUDFLARE_API_TOKEN="chet-not-real")
    + bi_mat("cloudflare-a-dannham", CLOUDFLARE_API_TOKEN="song-not-real", CLOUDFLARE_ACCOUNT_ID="dan nham-not-real ")
    + bi_mat("cloudflare-a-la", CLOUDFLARE_API_TOKEN="la-not-real", CLOUDFLARE_ACCOUNT_ID=A)
    + bi_mat("cloudflare-c-mot", CLOUDFLARE_API_TOKEN="chet-not-real", CLOUDFLARE_ACCOUNT_ID=A) + bi_mat("cloudflare-c-hai", CLOUDFLARE_API_TOKEN="chet-not-real", CLOUDFLARE_ACCOUNT_ID=B)
    + bi_mat("cloudflare-c-ba", CLOUDFLARE_API_TOKEN="song-not-real")
    + bi_mat("hai-khoa", CLOUDFLARE_API_TOKEN="song-not-real", CLOUDFLARE_ACCOUNT_ID=A, RESEND_API_KEY="chet-not-real")
    + bi_mat("resend-gui", RESEND_API_KEY="gui-not-real") + bi_mat("resend-chet", RESEND_API_KEY="chet-not-real")
    + bi_mat("vercel-chuyen", VERCEL_TOKEN="chuyen-not-real") + bi_mat("vercel-loi", VERCEL_TOKEN="loi-may-chu")
    + bi_mat("virustotal-x", VT_API_KEY="vt-not-real") + bi_mat("khac-khong-han", "", MAT_KHAU="mk-not-real")}, open(FX, "w"))
SH = H + "/.local/share/tsumind"; os.makedirs(SH)
open(SH + "/so-han.tsv", "w").write("tep\tbien\tngay_het_han\nkho:cloudflare-a-tot\t\t2027-03-02\nkho:cloudflare-a-thieu\t\t2027-02-02\n")
ENV["TSU_KV_API_THU"] = f"http://127.0.0.1:{CONG}"
c, o = run("xac-minh"); D = {x.split("\t")[0]: x.split("\t")[1:] for x in o.splitlines() if x.count("\t") == 3}
def dong(b, tt, *chu): return D.get(b, [""])[0] == tt and all(x in D[b][2] for x in chu)
chk("xac-minh: có bó hỏng ⇒ mã 3, không lộ giá trị", c == 3 and "not-real" not in o and A not in o)
chk("xac-minh: bó tốt không cần sửa", D["cloudflare-a-tot"] == ["sống", "2027-03-02", "-"])
chk("xac-minh: thiếu mã tài khoản vẫn kiểm được, báo thiếu + lệch sổ", dong("cloudflare-a-thieu", "sống", "thiếu biến", "sổ hạn ghi 2027-02-02"))
chk("xac-minh: hạn ở ghi chú lệch", dong("cloudflare-a-lech", "sống", "ghi chú ghi hạn 2026-01-01"))
chk("xac-minh: token bị tắt hoặc sai là BỊ TỪ CHỐI", dong("cloudflare-a-tat", "BỊ TỪ CHỐI") and dong("cloudflare-a-chet", "BỊ TỪ CHỐI"))
chk("xac-minh: thiếu mã tài khoản, không mượn được ⇒ không rõ", dong("cloudflare-b-le", "không rõ"))
chk("xac-minh: Resend khoá chỉ gửi vẫn sống, khoá sai là BỊ TỪ CHỐI", dong("resend-gui", "sống") and dong("resend-chet", "BỊ TỪ CHỐI"))
chk("xac-minh: lỗi máy chủ không kết luận BỊ TỪ CHỐI", dong("vercel-loi", "không rõ"))
chk("xac-minh: không theo chuyển hướng", dong("vercel-chuyen", "không rõ") and not any("bi-chuyen" in x for x in NHAN))
chk("xac-minh: VirusTotal", dong("virustotal-x", "sống")); chk("xac-minh: bó không có API + thiếu hạn", dong("khac-khong-han", "không có API kiểm", "thiếu han="))
chk("xac-minh: không giá trị nào trong URL", not any("not-real" in x for x in NHAN))
chk("xac-minh: bị lọc IP không phải BỊ TỪ CHỐI", dong("cloudflare-a-ip", "không rõ", "KHÔNG xoay"))
chk("xac-minh: mã tài khoản mượn không đủ để kết luận", dong("cloudflare-a-muon", "không rõ"))
chk("xac-minh: tiền tố có hai tài khoản thì không mượn", dong("cloudflare-c-ba", "không rõ") and not any("/accounts/dan" in x for x in NHAN))
chk("xac-minh: mã tài khoản sai khuôn không vào URL, không bị in", dong("cloudflare-a-dannham", "sống", "sai khuôn"))
chk("xac-minh: phản hồi lạ không làm sập", dong("cloudflare-a-la", "không rõ"))
chk("xac-minh: bó hai token lấy kết quả xấu nhất", dong("hai-khoa", "BỊ TỪ CHỐI"))
c, o = run("xac-minh", "khac-khong-han"); chk("xac-minh: gọi đích danh bó không kiểm được ⇒ mã 3", c == 3 and "chưa kiểm" in o)
c, o = run("xac-minh", "cloudflare-a-tot"); chk("xac-minh một bó đạt ⇒ mã 0", c == 0 and "1 báo sống" in o)
c, o = run("xac-minh", "khong-co"); chk("xac-minh bó lạ ⇒ lỗi", c == 1 and "không đọc được" in o)
ENV["TSU_KV_API_THU"] = "http://evil.example"; c, o = run("xac-minh", "cloudflare-a-tot"); chk("xac-minh: từ chối máy chủ thử ngoài 127.0.0.1", c == 1 and "127.0.0.1" in o)
MC.shutdown(); ENV.pop("TSU_KV_API_THU", None)
# ghi (ADR-0007 mục 3 điểm 10): bws giả sửa thẳng FX_GHI.
FG = H + "/ghi.json"; G = "gia-tri-moi-not-real-001"; NOTE = "Render; han=2027-03-23"
json.dump({"projects": [{"id": "p1", "name": "tsumind-doc"}, {"id": "p2", "name": "tsumind-ghi"}], "secrets": [
    {"id": "g1", "projectId": "p2", "key": "A_TAO_TOKEN__X_TOKEN", "value": V1, "note": "han=khong"},
    {"id": "g2", "projectId": "p1", "key": "B__X_TOKEN", "value": V1, "note": "han=khong"}]}, open(FG, "w"))
FAKE_G = H + "/bws-ghi"
open(FAKE_G, "w").write(f"""#!/usr/bin/env python3
import json, os, sys
a = sys.argv[sys.argv.index("json") + 1:]
fx = json.load(open({FG!r}))
if a == ["project", "list"]: print(json.dumps(fx["projects"])); sys.exit()
if a == ["secret", "list"]: print(json.dumps(fx["secrets"])); sys.exit()
if os.path.exists({H + "/hong"!r}): print("loi", *a, file=sys.stderr); sys.exit(1)
i = a.index("--"); o = dict(x[2:].split("=", 1) for x in a[2:i]); p = a[i + 1:]
if a[1] == "create": s = dict(id="n%d" % len(fx["secrets"]), key=p[0], value=p[1], projectId=p[2]); fx["secrets"].append(s)
else: s = next(x for x in fx["secrets"] if x["id"] == p[0])
s.update(o)
if os.path.exists({H + "/lech"!r}): s["value"] = "khac"
json.dump(fx, open({FG!r}, "w")); print(json.dumps(s))
""")
os.chmod(FAKE_G, 0o700); ENV["TSU_KV_BWS"] = FAKE_G
fd = os.open(CFG + "/bws-may-agent-ghi.env", os.O_CREAT | os.O_WRONLY | os.O_TRUNC, 0o600); os.write(fd, f"BWS_ACCESS_TOKEN={TOK}\n".encode()); os.close(fd)
def ghi(*a, vao=G, tk="may-agent-ghi"):
    r = subprocess.run(["python3", KV, "--tai-khoan", tk, "ghi", *a], env=ENV, capture_output=True, text=True, input=vao)
    o = r.stdout + r.stderr
    return r.returncode, o, G not in o and "-dau-gach" not in o and sach(o)
def kho(k): return next((s for s in json.load(open(FG))["secrets"] if s["key"] == k), None)
NC = ("--ghi-chu", NOTE)
c, o, s = ghi("render-x", "RENDER_API_KEY", *NC); x = kho("RENDER_X__RENDER_API_KEY")
chk("ghi: tạo mới, đúng project + ghi chú, không lộ", c == 0 and s and "tạo" in o and (x["value"], x["projectId"], x["note"]) == (G, "p2", NOTE))
c, o, s = ghi("render-x", "RENDER_API_KEY", *NC); chk("ghi: lần hai khớp", c == 0 and "đã khớp" in o and s)
c, o, s = ghi("render-x", "RENDER_API_KEY", *NC, vao="-dau-gach"); chk("ghi: khác giá trị cần --ghi-de", c == 1 and s and kho("RENDER_X__RENDER_API_KEY")["value"] == G)
c, o, s = ghi("render-x", "RENDER_API_KEY", *NC, "--ghi-de", vao="-dau-gach"); chk("ghi: --ghi-de, giá trị bắt đầu bằng gạch", c == 0 and s and kho("RENDER_X__RENDER_API_KEY")["value"] == "-dau-gach")
c, o, s = ghi("a-tao-token", "X_TOKEN", *NC, "--ghi-de"); chk("ghi: không thay giá trị token gốc", c == 1 and "token gốc" in o and kho("A_TAO_TOKEN__X_TOKEN")["value"] == V1)
c, o, s = ghi("a-tao-token", "X_TOKEN", *NC, "--ghi-de", vao=V1); chk("ghi: không sửa ghi chú token gốc", c == 1 and kho("A_TAO_TOKEN__X_TOKEN")["note"] == "han=khong")
c, o, s = ghi("a-tao-token", "Y_TOKEN", *NC); chk("ghi: không thêm biến vào bó token gốc", c == 1 and not kho("A_TAO_TOKEN__Y_TOKEN"))
c, o, s = ghi("b", "Y_TOKEN", *NC); chk("ghi: không thêm biến vào bó ở project khác", c == 1 and not kho("B__Y_TOKEN"))
for bien in ("BASH_ENV", "PATH", "NODE_OPTIONS", "HTTPS_PROXY", "CLOUDFLARE_API_BASE_URL", "LD_PRELOAD", "GIT_TOKEN", "JAVA_TOOL_OPTIONS", "XDG_CONFIG_HOME", "AGE_SECRET_KEY", "UPDATER_TOKEN", "GPG_TOKEN"):
    c, o, s = ghi("c", bien, *NC); chk(f"ghi: từ chối biến {bien}", c == 1 and not kho(f"C__{bien}"))
for bien in ("GITHUB_TOKEN", "NPM_TOKEN", "LDAP_SECRET"):
    c, o, s = ghi("cho-phep", bien, *NC); c2, o2 = run("--tai-khoan", "may-agent-ghi", "chay", "cho-phep", "--", "true"); chk(f"ghi + chay: nhận {bien}", c == 0 and c2 == 0 and bien in o2)
for bo in ("backup-age", "ubnd", "wedding-sumy", "vercel-wedding-sumy"):
    c, o, s = ghi(bo, "X_TOKEN", *NC); chk(f"ghi: từ chối bó {bo}", c == 1 and "không vào kho" in o)
for vao in ("AGE-SECRET-KEY-1NOTREAL", base64.b64encode(b"-----BEGIN X").decode(), base64.b64encode(b"untrusted comment: x").decode()):
    c, o, s = ghi("c", "X_TOKEN", *NC, vao=vao); chk(f"ghi: từ chối nội dung {vao[:8]}", c == 1 and vao not in o and not kho("C__X_TOKEN"))
for h_ in ("2027-99-99", "2020-01-01"):
    c, o, s = ghi("c", "X_TOKEN", "--ghi-chu", f"x; han={h_}"); chk(f"ghi: từ chối han={h_}", c == 1 and not kho("C__X_TOKEN"))
c, o, s = ghi("storage-x", "X_TOKEN", *NC, vao=f"  {G} \n"); chk("ghi: STORAGE không bị chặn nhầm, cắt khoảng trắng", c == 0 and kho("STORAGE_X__X_TOKEN")["value"] == G)
c, o, s = ghi("b", "X_TOKEN", *NC, "--ghi-de"); chk("ghi: từ chối bí mật ở project khác", c == 1 and kho("B__X_TOKEN")["value"] == V1)
for tk in ("may-agent-doc", "may-khoi-phuc"):
    c, o, s = ghi("c", "X_TOKEN", *NC, tk=tk); chk(f"ghi: {tk} bị từ chối", c == 1 and not kho("C__X_TOKEN"))
for ten, bo, bien, vao in (("khoá ký", "c", "RELEASE_SIGNING_SECRET", G), ("bó khách", "ubnd-x", "X_TOKEN", G), ("khoá riêng", "c", "X_TOKEN", "-----BEGIN PRIVATE KEY-----"),
                           ("nhiều dòng", "c", "X_TOKEN", "a\nb"), ("rỗng", "c", "X_TOKEN", "")):
    c, o, s = ghi(bo, bien, *NC, vao=vao); chk(f"ghi: từ chối {ten}", c == 1 and s and not kho(f"{bo.upper()}__{bien}"))
c, o, s = ghi("c", "X_TOKEN", "--ghi-chu", "khong co han"); chk("ghi: bắt buộc han=", c == 1 and "han=" in o)
c, o, s = ghi("c", "X_TOKEN", G, *NC); chk("ghi: giá trị trên dòng lệnh bị từ chối", c == 1 and s and not kho("C__X_TOKEN"))
open(H + "/g.env", "w").write(f"KHAC=1\nX_TOKEN='{V3.replace(chr(39), '')}'\n"); os.chmod(H + "/g.env", 0o600)
c, o, s = ghi("c", "X_TOKEN", *NC, "--tu-tep", H + "/g.env"); chk("ghi: --tu-tep lấy đúng biến", c == 0 and s and kho("C__X_TOKEN")["value"] == V3.replace("'", ""))
um = os.umask(0o022); open(H + "/g2.env", "w").write(f"X_TOKEN={V1}\n"); os.umask(um)  # tệp tạo thường: người khác đọc được
c, o, s = ghi("c2", "X_TOKEN", *NC, "--tu-tep", H + "/g2.env"); chk("ghi: từ chối tệp quyền mặc định", c == 1 and "quyền" in o and s and not kho("C2__X_TOKEN"))
open(H + "/lech", "w").close(); c, o, s = ghi("d", "X_TOKEN", *NC); chk("ghi: đọc lại lệch ⇒ báo lỗi", c == 1 and "KHÔNG khớp" in o and s); os.unlink(H + "/lech")
open(H + "/hong", "w").close(); c, o, s = ghi("e", "X_TOKEN", *NC); chk("ghi: bws lỗi không lộ giá trị", c == 1 and s and not kho("E__X_TOKEN")); os.unlink(H + "/hong")
fx = json.load(open(FG))
fx["secrets"] += [{"id": f"z{n}", "projectId": p, "key": k, "value": v, "note": ""} for n, (p, k, v) in enumerate((
    ("p1", "HAI__X_TOKEN", V1), ("p2", "HAI__Y_TOKEN", V1), ("p2", "DOC__X_TOKEN", V1), ("p2", "DOC__BASH_ENV", "/x")))]
json.dump(fx, open(FG, "w"))
c, o = run("--tai-khoan", "may-agent-ghi", "chay", "hai", "--", "true"); chk("chay: từ chối bó ở nhiều project", c == 1 and "nhiều project" in o)
c, o = run("--tai-khoan", "may-agent-ghi", "chay", "doc", "--", "true"); chk("chay: từ chối biến điều khiển", c == 1 and "BASH_ENV" in o)
for bien in ("GH_HOST", "NODE_TLS_REJECT_UNAUTHORIZED", "REQUESTS_CA_BUNDLE", "OPENSSL_CONF", "GOFLAGS"):
    fx["secrets"][-1]["key"] = f"DOC__{bien}"; json.dump(fx, open(FG, "w"))
    c, o = run("--tai-khoan", "may-agent-ghi", "chay", "doc", "--", "true"); chk(f"chay: từ chối {bien}", c == 1 and bien in o)
# --- Ngăn khôi phục (ADR-0073) ---
KP = "AGE-SECRET-KEY-1" + "0" * 58; FK, GOI = H + "/fk.json", H + "/goi"; NK = H + "/.local/state/tsumind/kv-nhat-ky.tsv"
open(H + "/bws-kp", "w").write(open(FAKE).read().replace(repr(FX), repr(FK)).replace("a = sys.argv[1:]", f"a = sys.argv[1:]; open({GOI!r}, 'a').write('x')", 1)); os.chmod(H + "/bws-kp", 0o700)
shutil.copy(CFG + "/bws-may-agent-doc.env", CFG + "/bws-may-khoi-phuc.env"); os.chmod(CFG + "/bws-may-khoi-phuc.env", 0o600)
def ngan(pj=("tsumind-khoi-phuc",), muc=(("KHOI_PHUC__AGE_SECRET_KEY", KP),)):
    json.dump({"projects": [{"id": f"k{n}", "name": x} for n, x in enumerate(pj)], "secrets": [{"id": f"m{n}", "projectId": "k0", "key": k, "value": v, "note": ""} for n, (k, v) in enumerate(muc)]}, open(FK, "w"))
def lay(*a, tk="may-khoi-phuc", dich="ong", them=("--viec", "dien-tap", "--ly-do", "thu\tcot\nmoi")):
    """-> (mã, chữ in ra, dữ liệu trong ống, số lần gọi bws)"""
    if os.path.exists(GOI): os.unlink(GOI)
    r_, w_ = os.pipe(); tep = os.open(H + "/dich", os.O_CREAT | os.O_RDWR, 0o600); so_fd = {"ong": w_, "tep": tep, "dong": 999}[dich]
    r = subprocess.run(["python3", KV, "--tai-khoan", tk, *(a or ("khoi-phuc-khoa", "--fd", str(so_fd), *them))], env=dict(ENV, TSU_KV_BWS=H + "/bws-kp"), capture_output=True, text=True, pass_fds=(w_, tep))
    os.close(w_); os.close(tep); du = b""
    with os.fdopen(r_, "rb") as f: du = f.read()
    return r.returncode, r.stdout + r.stderr, du, len(open(GOI).read()) if os.path.exists(GOI) else 0
ngan(); c, o, du, n = lay(); nk = open(NK).read(); dong = [x for x in nk.splitlines() if "khoi-phuc-khoa" in x]
chk("khôi phục: khoá chỉ vào ống, không in", c == 0 and du == KP.encode() + b"\n" and KP not in o)
chk("khôi phục: nhật ký hai dòng (xin, đã đưa), không có khoá, lý do không làm vỡ cột", len(dong) == 2 and "xin - " in dong[0] and "đã đưa" in dong[1] and "thu cot moi" in dong[0] and KP not in nk)
c, o, du, n = lay(tk="may-agent-doc"); chk("khôi phục: tài khoản khác bị từ chối", c == 1 and not du and n == 0)
for d in ("tep", "dong"):
    c, o, du, n = lay(dich=d); chk(f"khôi phục: đích {d} bị từ chối trước khi gọi kho", c == 1 and n == 0 and os.path.getsize(H + "/dich") == 0)
c, o, du, n = lay("khoi-phuc-khoa", "--fd", "1", "--viec", "x", "--ly-do", "y"); chk("khôi phục: không ghi ra stdout", c == 1 and n == 0 and KP not in o)
c, o, du, n = lay(them=("--viec", "x", "--ly-do", "  ")); chk("khôi phục: thiếu lý do bị từ chối", c == 1 and n == 0 and not du)
for ten, kw in (("project thừa", {"pj": ("tsumind-khoi-phuc", "tsumind-doc")}), ("mục thừa", {"muc": (("KHOI_PHUC__AGE_SECRET_KEY", KP), ("A__B", "c"))}), ("ngăn trống", {"muc": ()}),
                ("khoá sai dạng", {"muc": (("KHOI_PHUC__AGE_SECRET_KEY", "khong-phai-khoa-NR"),)})):
    ngan(**kw); c, o, du, n = lay(); chk(f"khôi phục: {ten} thì không đưa khoá", c == 1 and not du and KP not in o and "khong-phai-khoa-NR" not in o)
ngan()
for l in (("liet-ke",), ("chay", "khoi-phuc", "--", "true"), ("nap", "khoi-phuc"), ("xac-minh",)):
    c, o, du, n = lay(*l); chk(f"khôi phục: lệnh {l[0]} bị từ chối, không gọi kho", c == 1 and n == 0 and KP not in o)
c, o, du, n = lay("kiem"); chk("khôi phục: kiem đạt khi đúng một project", c == 0 and "tsumind-khoi-phuc" in o)
ngan(pj=("tsumind-khoi-phuc", "tsumind-doc")); c, o, du, n = lay("kiem"); chk("khôi phục: kiem báo thừa project", c == 1 and "sai quyền" in o)
c, o, du, n = lay("kiem", tk="may-agent-doc"); chk("khôi phục: tài khoản thường đọc được ngăn thì kiem báo sai quyền", c == 1 and "sai quyền" in o)
ngan(); os.rename(NK, NK + ".cu"); os.mkdir(NK); c, o, du, n = lay(); os.rmdir(NK); os.rename(NK + ".cu", NK)
chk("khôi phục: nhật ký không ghi được thì không gọi kho", c == 1 and n == 0 and not du and "Traceback" not in o)
sai = [t for t, d in ok if not d]
print(f"{len(ok) - len(sai)}/{len(ok)} dat"); print("SAI:", sai)
sys.exit(1 if sai else 0)
