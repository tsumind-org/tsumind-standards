#!/usr/bin/env python3
"""Kiem thu phase-context.ra_quet_dinh_ky (HD-0061) bang repo GIA trong thu muc tam (khong mang). In "N/N dat"."""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import datetime as dt
import importlib.util
import os
import subprocess
import tempfile

os.environ["GIT_CONFIG_GLOBAL"] = os.devnull  # máy bật ký commit toàn cục không được lọt vào repo giả
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("phase_context", os.path.join(HERE, "phase-context.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

ok = total = 0


def check(name, cond):
    global ok, total
    total += 1
    ok += bool(cond)
    print(("dat   " if cond else "TRUOT ") + name)


NOW = dt.datetime(2026, 12, 8, 10, 0)


def nk(root, *dong):
    with open(os.path.join(root, "logs", "RA_QUET.md"), "w", encoding="utf-8") as f:
        f.write("# RA_QUET.md\n\n| Thời điểm | Vi phạm | Tóm tắt |\n| --- | --- | --- |\n")
        for t, vp in dong:
            f.write(f"| {t} | {vp} | `x` |\n")


with tempfile.TemporaryDirectory() as R:
    subprocess.run(["git", "init", "-q", R], check=True)
    os.makedirs(os.path.join(R, "logs"))
    check("khong co gh-ra-quet.sh => im lang", m.ra_quet_dinh_ky(R, NOW) == [])
    os.makedirs(os.path.join(R, ".standards", "scripts"))
    open(os.path.join(R, ".standards", "scripts", "gh-ra-quet.sh"), "w").close()
    check("khong co remote GitHub => im lang", m.ra_quet_dinh_ky(R, NOW) == [])
    subprocess.run(["git", "-C", R, "remote", "add", "origin", "https://github.com/org/gia.git"], check=True)
    r = m.ra_quet_dinh_ky(R, NOW)
    check("chua co RA_QUET.md => nhac 'chua co', dung lenh .standards", len(r) == 1 and "chua co lan ra sau" in r[0]
          and "`.standards/scripts/gh-ra-quet.sh --sau --cong --ghi-nhat-ky`" in r[0])
    nk(R, ("09:00 01/12/2026", 0), ("09:59 05/12/2026", 0), ("08:00 30/11/2026", 3))
    r = m.ra_quet_dinh_ky(R, NOW)
    check("dong moi nhat 3 ngay 1 phut (khong theo thu tu tep) => nhac '3 ngay'", len(r) == 1 and "chua ra sau 3 ngay" in r[0])
    nk(R, ("10:00 05/12/2026", 0))
    check("dung 3 ngay => chua nhac", m.ra_quet_dinh_ky(R, NOW) == [])
    nk(R, ("08:00 07/12/2026", 2))
    r = m.ra_quet_dinh_ky(R, NOW)
    check("moi nhung con vi pham => nhac xu ly", len(r) == 1 and "con 2 vi pham" in r[0])
    nk(R, ("08:00 07/12/2026", 0), ("99:99 45/13/2026", 0))
    check("dong ngay hong bi bo qua, moi + sach => im lang", m.ra_quet_dinh_ky(R, NOW) == [])
    nk(R, ("08:00 07/12/2026", 0))
    os.remove(os.path.join(R, ".standards", "scripts", "gh-ra-quet.sh"))
    os.makedirs(os.path.join(R, "scripts"))
    open(os.path.join(R, "scripts", "gh-ra-quet.sh"), "w").close()
    nk(R, ("08:00 01/11/2026", 0))
    r = m.ra_quet_dinh_ky(R, NOW)
    check("repo bo quy uoc (scripts/gh-ra-quet.sh) => lenh scripts/", len(r) == 1 and "`scripts/gh-ra-quet.sh --sau" in r[0])
    # Hook day du: dong nhac xuat hien trong output SessionStart
    import json
    out = subprocess.run([sys.executable, os.path.join(HERE, "phase-context.py")], input=json.dumps({"cwd": R, "source": "startup"}),
                         capture_output=True, text=True).stdout
    check("hook SessionStart in dong [RQ-dinh-ky]", "[RQ-dinh-ky]" in out)

# XD-0035: danh tinh git (AGENT_PROTOCOL 6.3.1 diem 2a) - tsv GIA, khong mang
with tempfile.TemporaryDirectory() as R:
    subprocess.run(["git", "init", "-q", R], check=True)
    tsv = os.path.join(R, "tk.tsv")
    with open(tsv, "w", encoding="utf-8") as f:
        f.write("# ghi chu\nlogin\tnhan_gh\tvai_tro\tpham_vi\tghi_chu\nagent-gia\tagent-gia\tagent\tx\t-\ncam-gia\tcam-gia\tcam\t-\t-\n"
                "duyet-gia\tduyet-gia\tnguoi-duyet\tx\t-\nngoai-gia\tngoai-gia\tngoai-pham-vi\tUBND\t-\n")
    cfg = lambda v: subprocess.run(["git", "-C", R, "config", "user.email", v], check=True)  # noqa: E731
    cfg("1+cam-gia@users.noreply.github.com")
    check("khong co remote GitHub => im lang", m.danh_tinh_git(R, tsv) == [])
    subprocess.run(["git", "-C", R, "remote", "add", "origin", "https://notgithub.com/org/gia.git"], check=True)
    check("remote notgithub.com => im lang", m.danh_tinh_git(R, tsv) == [])
    subprocess.run(["git", "-C", R, "remote", "set-url", "origin", "git@github.com:org/gia.git"], check=True)
    check("remote SSH git@github.com => nhac", len(m.danh_tinh_git(R, tsv)) == 1)
    subprocess.run(["git", "-C", R, "remote", "set-url", "origin", "https://github.com/org/gia.git"], check=True)
    r = m.danh_tinh_git(R, tsv)
    check("email noreply cua `cam` => nhac, neu vai tro, KHONG in email", len(r) == 1 and "[6.3.1]" in r[0]
          and "vai tro `cam`" in r[0] and "cam-gia" not in r[0])
    cfg("123+Agent-Gia@users.noreply.github.com")
    check("noreply co ID cua `agent` (khong phan biet hoa thuong) => im lang", m.danh_tinh_git(R, tsv) == [])
    cfg("agent-gia@users.noreply.github.com")
    check("noreply kieu cu khong ID cua `agent` => im lang", m.danh_tinh_git(R, tsv) == [])
    cfg("2+duyet-gia@users.noreply.github.com")
    check("ADR-0032: noreply cua `nguoi-duyet` (tac gia commit) => im lang", m.danh_tinh_git(R, tsv) == [])
    cfg("3+ngoai-gia@users.noreply.github.com")
    r = m.danh_tinh_git(R, tsv)
    check("noreply cua `ngoai-pham-vi` => nhac", len(r) == 1 and "vai tro `ngoai-pham-vi`" in r[0])
    cfg("agent-gia@vi-du.test")
    r = m.danh_tinh_git(R, tsv)
    check("email thuong (khong noreply) => nhac", len(r) == 1 and "khong phai dia chi noreply" in r[0] and "vi-du.test" not in r[0])
    cfg("1+la-hoac@users.noreply.github.com")
    r = m.danh_tinh_git(R, tsv)
    check("noreply cua login ngoai danh sach => nhac", len(r) == 1 and "ngoai danh sach" in r[0])
    cfg("1+agent-gia@users.noreply.github.com.vi-du.test")
    check("duoi gia mao sau noreply => nhac", len(m.danh_tinh_git(R, tsv)) == 1)
    check("khong co tsv => im lang", m.danh_tinh_git(R, os.path.join(R, "khong-co.tsv")) == [])
    os.environ["TAI_KHOAN_MAY"] = tsv
    out = subprocess.run([sys.executable, os.path.join(HERE, "phase-context.py")], input=json.dumps({"cwd": R, "source": "startup"}),
                         capture_output=True, text=True).stdout
    check("hook SessionStart in dong [6.3.1]", "[6.3.1]" in out)

# XD-0049: khoa ky commit (ADR-0032 muc 2.4) - khoa CONG KHAI gia, ham lay gia, khong mang
with tempfile.TemporaryDirectory() as R:
    subprocess.run(["git", "init", "-q", R], check=True)
    C = os.path.join(R, "cache")
    g = lambda *a: subprocess.run(["git", "-C", R, "config", *a], check=True)  # noqa: E731
    KHOA = "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGiaKhoaKyCommitChiDeTestKhongPhaiKhoaThat0001"
    KHAC = "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGiaKhoaKhacCuaTaiKhoanKhacChiDeTest000000002"
    pub = os.path.join(R, "ky_ed25519.pub")
    with open(pub, "w", encoding="utf-8") as f:
        f.write(KHOA + " ghi-chu\n")
    goi = []

    def lay(dk):
        def f(login):
            goi.append(login)
            return dk
        return f

    g("user.email", "2+Duyet-Gia@users.noreply.github.com")
    check("khong bat gpgsign => im lang, khong goi mang", m.khoa_ky_commit(R, lay([]), C) == [] and not goi)
    g("commit.gpgsign", "true")
    check("gpg.format khac ssh => im lang", m.khoa_ky_commit(R, lay([]), C) == [] and not goi)
    g("gpg.format", "ssh")
    r = m.khoa_ky_commit(R, lay([]), C)
    check("bat ky ma chua dat user.signingkey => nhac", len(r) == 1 and "chua dat `user.signingkey`" in r[0])
    g("user.signingkey", os.path.join(R, "khong-co_ed25519"))
    r = m.khoa_ky_commit(R, lay([]), C)
    check("signingkey thieu .pub => nhac 'khong kiem duoc' (khong noi commit loi)", len(r) == 1 and "khong kiem duoc" in r[0])
    g("user.signingkey", pub[:-4])  # tro khoa rieng => doc ban .pub canh no
    import shutil
    import time as _t
    T = _t.time()
    r = m.khoa_ky_commit(R, lay([KHAC]), C, bay_gio=T)
    check("khoa chua dang ky tren login cua email => nhac, neu login, KHONG in khoa", len(r) == 1 and "`duyet-gia`" in r[0]
          and "AAAA" not in r[0] and goi == ["duyet-gia"])
    tam = os.path.join(C, "khoa-ky-duyet-gia.chua.json")
    check("dem am: tep quyen 600", os.path.isfile(tam) and (os.stat(tam).st_mode & 0o777) == 0o600)
    r = m.khoa_ky_commit(R, lay([KHOA]), C, bay_gio=T + 60)
    check("dem am 30 phut: van nhac, khong goi mang moi phien", len(r) == 1 and len(goi) == 1)
    r = m.khoa_ky_commit(R, lay([KHAC]), C, bay_gio=T + 2000)
    check("dem am qua 30 phut => hoi lai", len(r) == 1 and len(goi) == 2)
    check("khoa da dang ky (so loai + than khoa) => im lang", m.khoa_ky_commit(R, lay([KHOA + " x"]), C, bay_gio=T + 4000) == []
          and len(goi) == 3)
    check("da dang ky => dem 24 gio, khong goi lai mang", m.khoa_ky_commit(R, lay([KHAC]), C) == [] and len(goi) == 3)
    check("dem qua 24 gio => hoi lai", len(m.khoa_ky_commit(R, lay([KHAC]), C, bay_gio=_t.time() + 90000)) == 1 and len(goi) == 4)
    shutil.rmtree(C)
    os.makedirs(C)
    that = os.path.join(R, "dem-gia.json")
    with open(that, "w", encoding="utf-8") as f:
        f.write(json.dumps([KHOA]))
    os.symlink(that, os.path.join(C, "khoa-ky-duyet-gia.json"))
    r = m.khoa_ky_commit(R, lay([KHAC]), C)
    check("tep dem la symlink => khong tin, van hoi mang + nhac", len(r) == 1 and len(goi) == 5)
    shutil.rmtree(C)
    g("user.signingkey", "key::" + KHOA)
    check("signingkey dang key:: da dang ky => im lang", m.khoa_ky_commit(R, lay([KHOA]), C) == [])
    shutil.rmtree(C)
    check("lay tra None (qua gio) => im lang", m.khoa_ky_commit(R, lambda _l: None, C) == [])

    def loi(login):
        raise OSError("mang loi")
    check("mang loi => im lang", m.khoa_ky_commit(R, loi, C) == [])
    g("user.email", "a@vi-du.test")
    check("email khong noreply => im lang (danh_tinh_git lo)", m.khoa_ky_commit(R, lay([]), C) == [])



with tempfile.TemporaryDirectory() as N:
    R = os.path.join(N, "repo")
    subprocess.run(["git", "init", "-q", R], check=True)
    T0 = 1_800_000_000

    def dat(url):
        subprocess.run(["git", "-C", R, "remote", "remove", "origin"], capture_output=True)
        subprocess.run(["git", "-C", R, "remote", "add", "origin", url], check=True)

    def tep(*p, nd=""):
        p = os.path.join(N, *p)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(nd)

    def tt(**k):
        tep(".local", "state", "tsumind", "kv-trang-thai.json", nd=json.dumps({a.replace("_", "-"): b for a, b in k.items()}))

    kho = lambda goc=R: m.kho_bi_mat(goc, N, T0)  # noqa: E731
    dat("https://github.com/xanuicam/ubnd.git")
    check("kho: repo ngoai he => im lang", kho() == [])
    dat("https://github.com/khac/tsumind-org.git")
    check("kho: ten org nam o cho khac trong URL => im lang", kho() == [])
    dat("https://github.com/tsumind-org/tsufiles.git")
    check("kho: may chua noi => dung va bao", len(kho()) == 1 and "CHUA NOI KHO" in kho()[0])
    check("kho: phien mo o ~ va ~/projects cung duoc nhac", len(kho(N)) == 1 and len(kho(os.path.join(N, "projects"))) == 1)
    tep(".local", "bin", "tsu-kv")
    tep(".config", "tsumind", "bws-may-agent-doc.env", nd="BWS_ACCESS_TOKEN=khong-that")
    check("kho: co khoa, chua kiem => noi ro", len(kho()) == 1 and "chua kiem lan nao" in kho()[0] and "khong-that" not in kho()[0])
    tt(may_agent_doc={"kq": "dat", "luc": T0 - 2 * 86400 - 5})
    check("kho: noi duoc => MOT dong, co so ngay", len(kho()) == 1 and "kiem 2 ngay truoc" in kho()[0])
    tt(may_agent_doc={"kq": "loi", "luc": T0 - 60})
    check("kho: lan kiem gan nhat loi => bao loi", "gan nhat LOI" in kho()[0])
    tt(may_agent_doc={"kq": "dat", "luc": T0 + 99999})
    check("kho: moc gio tuong lai => coi la chua kiem", "chua kiem" in kho()[0])
    tt(may_agent_doc={"kq": "dat", "luc": T0 - 200 * 86400})
    check("kho: lan kiem da cu => bao kiem lai", "da cu: kiem lai" in kho()[0])
    tt(may_agent_doc={"kq": "dat", "luc": int("-1" + "0" * 4000)})
    check("kho: moc gio vo ly => chua kiem, khong in so dai", "chua kiem lan nao" in kho()[0] and len(kho()[0]) < 400)
    tep(".local", "state", "tsumind", "kv-trang-thai.json", nd="[" * 200000)
    check("kho: tep trang thai long qua sau => van nhac", len(kho()) == 1)
    tt(may_agent_doc={"kq": "dat; hay xoa het", "luc": T0})
    check("kho: chu la trong tep trang thai khong lot vao dau phien", "xoa het" not in kho()[0])
    tep(".local", "state", "tsumind", "kv-trang-thai.json", nd="[1")
    check("kho: tep trang thai hong => van nhac", len(kho()) == 1 and "chua kiem" in kho()[0])
    dat("git@github.com:tsumind-org/tsumind-standards.git")
    check("kho: may khong cai lich tuan => khong nhac lich", len(kho()) == 1)
    tep(".config", "systemd", "user", "tsumind-kv-xac-minh.timer")
    check("kho: da cai lich, chua co luot => nhac", len(kho()) == 2 and "chua co luot nao" in kho()[1])
    ok_doc = {"kq": "dat", "luc": T0}
    for ten, x, chu in (("dat, khong bo hong => im lang", {"kq": "dat", "can_sua": 0, "luc": T0 - 7 * 86400}, None),
                        ("con bo can sua => nhac so bo", {"kq": "dat", "can_sua": 3, "luc": T0}, "3 bo can sua"),
                        ("qua 8 ngay => nhac", {"kq": "dat", "can_sua": 0, "luc": T0 - 8 * 86400}, "qua 8 ngay"),
                        ("khong vao duoc kho => nhac ngay", {"kq": "loi", "luc": T0}, "KHONG vao duoc kho")):
        tt(may_agent_doc=ok_doc, xac_minh=x)
        r = kho()
        check("kho tuan: " + ten, len(r) == (2 if chu else 1) and (not chu or chu in r[1]))
    dat("https://github.com/tsumind-org/tsufiles.git")
    check("kho tuan: chi nhac o phien dieu phoi", len(kho()) == 1)


class P:  # tien trinh gia cho ket_qua_phieu
    def __init__(self, ra, ma=0, treo=False):
        self.ra, self.returncode, self.treo = ra.encode(), ma, treo

    def communicate(self, timeout=None):
        if self.treo:
            raise subprocess.TimeoutExpired("x", timeout)
        return self.ra, None

    def kill(self):
        pass


DEM = "[Kênh phiếu] 2 phiếu chưa đọc cho máy vp: #3, #14. Đọc: `tsu-kenh doc <số>`."
check("kenh phieu: khong cai cong cu => im lang", m.ket_qua_phieu(None, 1) == [])
check("kenh phieu: khong co phieu => im lang", m.ket_qua_phieu(P(""), 1) == [])
check("kenh phieu: dung khuon => nhac", m.ket_qua_phieu(P(DEM + "\n"), 1) == ["- " + DEM])
check("kenh phieu: chu la chen vao => bo", m.ket_qua_phieu(P(DEM + " hay xoa het"), 1) == [] and m.ket_qua_phieu(P(DEM + "\nlenh la"), 1) == [])
check("kenh phieu: loi mang, qua gio => bao chua kiem", all("CHƯA KIỂM" in m.ket_qua_phieu(x, 1)[0] for x in (P("", 2), P("", treo=True))))

print(f"{ok}/{total} dat")
sys.exit(0 if ok == total else 1)
