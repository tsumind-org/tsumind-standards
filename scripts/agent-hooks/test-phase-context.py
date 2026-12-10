#!/usr/bin/env python3
"""Kiem thu phase-context.ra_quet_dinh_ky (HD-0061) bang repo GIA trong thu muc tam (khong mang). In "N/N dat"."""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import datetime as dt
import importlib.util
import os
import subprocess
import tempfile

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

print(f"{ok}/{total} dat")
sys.exit(0 if ok == total else 1)
