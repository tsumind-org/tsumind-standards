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

print(f"{ok}/{total} dat")
sys.exit(0 if ok == total else 1)
