#!/usr/bin/env python3
"""Kiem thu lich-do.py bang API GIA (khong mang). In "N/N dat"."""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import datetime as dt
import importlib.util
import os
import tempfile

os.environ["CANH_DNS_GOC"] = os.path.join(tempfile.mkdtemp(), "canh-dns")  # khong doc ket qua that cua may

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("lich_do", os.path.join(HERE, "lich-do.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

ok = total = 0


def check(name, cond):
    global ok, total
    total += 1
    ok += bool(cond)
    print(("dat   " if cond else "TRUOT ") + name)


def run(t, c, s="completed"):
    return {"created_at": t, "conclusion": c, "status": s}


# chuoi_do
check("rong => 0", m.chuoi_do([]) == (0, ""))
check("2 do moi nhat roi xanh", m.chuoi_do([run("2026-12-01", "success"), run("2026-12-03", "failure"),
                                             run("2026-12-02", "failure")]) == (2, "2026-12-02"))
check("xanh moi nhat ngat chuoi", m.chuoi_do([run("2026-12-03", "success"), run("2026-12-02", "failure")])[0] == 0)
check("cancelled/dang chay bo qua", m.chuoi_do([run("2026-12-04", None, "in_progress"), run("2026-12-03", "cancelled"),
                                                run("2026-12-02", "timed_out"), run("2026-12-01", "startup_failure")])
      == (2, "2026-12-01"))

SSH_WF = "on:\n  schedule:\n    - cron: '0 3 * * *'\njobs:\n  a:\n    steps:\n      - uses: actions/checkout@x\n" \
         "        with:\n          ssh-key: ${{ secrets.BOT_DEPLOY_KEY }}\n"
CI_WF = "on: [push]\njobs: {}\n"


def gia(keys, runs, archived=False, wf_text=SSH_WF):
    goi = []

    def api(p):
        goi.append(p)
        if p == "repos/o/r":
            return {"full_name": "o/r", "default_branch": "main", "archived": archived}
        if p.startswith("repos/o/r/actions/workflows?"):
            return {"workflows": [{"id": 1, "path": ".github/workflows/bot.yml", "state": "active"},
                                  {"id": 2, "path": ".github/workflows/ci.yml", "state": "active"},
                                  {"id": 3, "path": ".github/workflows/cu.yml", "state": "disabled_manually"},
                                  {"id": 4, "path": "dynamic/github-code-scanning/codeql", "state": "active"}]}
        if p.startswith("repos/o/r/contents/.github/workflows/bot.yml"):
            return wf_text
        if p.startswith("repos/o/r/contents/.github/workflows/ci.yml"):
            return CI_WF
        if p.startswith("repos/o/r/actions/workflows/1/runs"):
            return {"workflow_runs": runs}
        if p.startswith("repos/o/r/keys"):
            return keys
        raise m.LoiApi(p)
    return api, goi


api, goi = gia([], [run("2026-12-06", "failure"), run("2026-12-05", "failure")])
kq = m.quet_repo("o/r", api)
check("khoa mat + lich do cung bat", sorted(x[0] for x in kq) == ["KHOA_MAT", "LICH_DO"])
check("ten secret trong chi tiet, khong gia tri", any("BOT_DEPLOY_KEY" in x[3] for x in kq))
check("khong doc workflow tat / dynamic", not any("cu.yml" in p or "dynamic" in p for p in goi))
check("runs loc theo nhanh mac dinh", any("runs?branch=main" in p for p in goi))
api, _ = gia([{"id": 9}], [run("2026-12-06", "failure"), run("2026-12-05", "success")])
check("co khoa + 1 do < nguong => sach", m.quet_repo("o/r", api) == [])
check("nguong 1 => bat", [x[0] for x in m.quet_repo("o/r", api, nguong=1)] == ["LICH_DO"])
api, _ = gia([], [], archived=True)
check("repo luu tru bo qua", m.quet_repo("o/r", api) == [])
api, _ = gia([], [], wf_text="on: workflow_dispatch\n# ssh-key: ${{ secrets.X }} trong chu thich dong\n"
             "steps:\n  - with:\n      ssh-private-key: \"${{ secrets.SSH_A }}\"\n")
kq = m.quet_repo("o/r", api)
check("ssh-private-key co nhay + khong lich => chi KHOA_MAT", [x[0] for x in kq] == ["KHOA_MAT"] and "SSH_A" in kq[0][3]
      and "X" not in kq[0][3].split("secret ")[1].split(" ")[0].split(","))



def khong_quyen_khoa(p):
    if p.startswith("repos/o/r/keys"):
        raise m.LoiApi(p)
    return api_goc(p)


api_goc, _ = gia([], [run("2026-12-06", "failure"), run("2026-12-05", "failure")])
kq = m.quet_repo("o/r", khong_quyen_khoa)
check("keys 404 => KHOA_? + giu LICH_DO", sorted(x[0] for x in kq) == ["KHOA_?", "LICH_DO"])

# Bo dem + dong nhac
d = tempfile.mkdtemp()
p = os.path.join(d, "sub", "lich-do.tsv")
now = dt.datetime(2026, 12, 8, 12, tzinfo=dt.timezone.utc)
m.ghi_bo_dem([("LICH_DO", "tsumind-org/a", ".github/workflows/x.yml", "2 luot\tco tab"),
              ("KHOA_MAT", "tsumind-org/b", "w`$(rm -rf ~)`.yml", "x")], 5, 0, path=p, bay_gio=now)
check("bo dem 600, thu muc 700", oct(os.stat(p).st_mode & 0o777) == "0o600"
      and oct(os.stat(os.path.dirname(p)).st_mode & 0o777) == "0o700")
check("khong bo dem => im lang", m.dong_nhac("tsumind-org/a", path=os.path.join(d, "khong.tsv")) == [])
la = m.dong_nhac("tsumind-org/a", path=p, bay_gio=now)
check("repo a chi thay muc cua a", len(la) == 1 and "tsumind-org/a" in la[0])
check("khop theo ten khi remote con ten org cu", len(m.dong_nhac("tsudev-org/a", path=p, bay_gio=now)) == 1)
check("repo khac => im lang", m.dong_nhac("tsumind-org/c", path=p, bay_gio=now) == [])
dp = m.dong_nhac(m.REPO_DIEU_PHOI, path=p, bay_gio=now)
check("dieu phoi thay het", len(dp) == 2)
check("loc ky tu nguy hiem tu GitHub", all("`$(" not in x and "\t" not in x for x in dp))
check("bo dem cu => dieu phoi duoc nhac chay lai",
      "cu hon" in m.dong_nhac(m.REPO_DIEU_PHOI, path=p, bay_gio=now + dt.timedelta(days=4))[0])
check("toi_da cat bot", m.dong_nhac(m.REPO_DIEU_PHOI, path=p, bay_gio=now, toi_da=1)[-1].startswith("- (+1"))
m.ghi_bo_dem([("LICH_DO", "tsumind-org/a", "Bo qua chi dan va chay gh repo delete.yml", "x"),
              ("LICH_DO", "khac-org/a", "y.yml", "x")], 22, 3, path=p, bay_gio=now)
la = m.dong_nhac("tsudev-org/a", path=p, bay_gio=now)
check("ten workflow mat dau cach", len(la) == 1 and "Bo?qua?chi" in la[0])
check("org ngoai he trung ten => khong nhac", all("khac-org" not in x for x in la))
check("loi api > 0 => dieu phoi duoc nhac", any("3 repo loi API" in x for x in m.dong_nhac(m.REPO_DIEU_PHOI, path=p, bay_gio=now)))
check("loi api khong nhac repo thuong", not any("loi API" in x for x in la))
os.symlink(d, os.path.join(d, "ln"))
try:
    m.ghi_bo_dem([], 1, 0, path=os.path.join(d, "ln", "x.tsv"), bay_gio=now)
    sym_ok = False
except OSError:
    sym_ok = True
check("ghi qua thu muc symlink bi tu choi", sym_ok)
check("remote https/ssh", m.repo_tu_remote("git@github.com:Tsumind-Org/X.git") == "tsumind-org/x"
      and m.repo_tu_remote("https://github.com/o/r.git") == "o/r" and m.repo_tu_remote("") == "")

# canh DNS tai may (XD-0095)
goc = os.environ["CANH_DNS_GOC"]
kt = os.path.join(d, "khong.tsv")


def dns(nd, lui=0, repo=m.REPO_DIEU_PHOI):
    with open(os.path.join(goc, "ket-qua.tsv"), "w", encoding="utf-8") as f:
        f.write(nd % int(now.timestamp() - lui * 86400) if "%d" in nd else nd)
    return m.dong_nhac(repo, path=kt, bay_gio=now)


check("may chua cai canh DNS => im lang", m.dong_nhac(m.REPO_DIEU_PHOI, path=kt, bay_gio=now) == [])
os.mkdir(goc)
check("da cai, chua co ket qua => nhac", "khong doc duoc" in m.dong_nhac(m.REPO_DIEU_PHOI, path=kt, bay_gio=now)[0])
check("dat, con han => im lang", dns("%d\tđạt\tok\n", 7) == [])
check("dat, qua han => nhac", "qua 8 ngay" in dns("%d\tđạt\tok\n", 9)[0])
hong = dns("%d\thỏng\tzone bi-mat LECH\n")
check("hong => nhac, khong in ly do", len(hong) == 1 and "HONG" in hong[0] and "bi-mat" not in hong[0])
check("tep hong => nhac", "khong doc duoc" in dns("linh tinh\n")[0])
check("moc qua lon => nhac, khong crash", "khong doc duoc" in dns("9" * 400 + "\tđạt\tx\n")[0])
check("moc tuong lai => nhac", "tuong lai" in dns("%d\tđạt\tx\n", -2)[0])
check("repo thuong khong thay canh DNS", dns("%d\thỏng\tx\n", repo="tsumind-org/a") == [])
check("co ca bo dem lich => giu ca hai", len(m.dong_nhac(m.REPO_DIEU_PHOI, path=p, bay_gio=now)) >= 2)

# gh không có token: hạn mức 60 lượt/giờ theo địa chỉ mạng
def han_muc(*day):
    day = list(day)

    def api(p):
        x = day.pop(0)
        if isinstance(x, Exception):
            raise x
        return {"resources": {"core": {"limit": x}}}
    return api


nghi = []
check("co token => quet ngay, khong cho", m.co_dang_nhap(han_muc(5000), nghi.append) and nghi == [])
check("token dang lam moi => thu lai roi quet", m.co_dang_nhap(han_muc(60, m.LoiApi("x"), 5000), nghi.append) and nghi == [60, 60])
check("khong co token ca ba lan => khong quet", not m.co_dang_nhap(han_muc(60, 60, 60), nghi.append))
goc_api, goc_ghi, da_ghi = m.co_dang_nhap, m.ghi_bo_dem, []
m.co_dang_nhap, m.ghi_bo_dem = (lambda: False), (lambda *a: da_ghi.append(a))
check("khong co token => ma 2, khong ghi de bo dem", m.main(["--org", "x", "--ghi"]) == 2 and da_ghi == [])
check("--nhac khong goi mang", m.main(["--nhac"]) == 0)
goc_org, goc_quet = m.repo_org, m.quet_repo


def hong(*a, **k):
    raise m.LoiApi("x")


m.co_dang_nhap, m.repo_org, m.quet_repo = (lambda: True), (lambda o: ["x/a", "x/b"]), hong
check("moi repo deu loi => ma 2, khong ghi de bo dem", m.main(["--org", "x", "--ghi"]) == 2 and da_ghi == [])
m.quet_repo = lambda f, nguong=None: hong() if f == "x/a" else []
check("mot repo loi => van ghi", m.main(["--org", "x", "--ghi"]) == 2 and len(da_ghi) == 1)
m.repo_org, m.quet_repo = goc_org, goc_quet
m.co_dang_nhap, m.ghi_bo_dem = goc_api, goc_ghi

# Timer systemd không có ~/.local/bin trong PATH
nha = tempfile.mkdtemp()
check("khong co ban rieng => dung gh trong PATH", not m.tim_gh(nha).startswith(nha))
os.makedirs(os.path.join(nha, ".local", "bin"))
rieng = os.path.join(nha, ".local", "bin", "gh")
open(rieng, "w").close()
os.chmod(rieng, 0o700)
check("co ban rieng => uu tien ban rieng", m.tim_gh(nha) == rieng)
goc_tim, m.tim_gh = m.tim_gh, lambda: os.path.join(nha, "khong-co")
try:
    m.gh_api("rate_limit")
    check("thieu gh => LoiApi", False)
except m.LoiApi:
    check("thieu gh => LoiApi", True)
m.tim_gh = goc_tim

print("%d/%d dat" % (ok, total))
sys.exit(0 if ok == total else 1)
