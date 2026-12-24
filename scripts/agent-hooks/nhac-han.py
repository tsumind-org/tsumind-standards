#!/usr/bin/env python3
"""nhac-han.py - hook `UserPromptSubmit`: nhac tao lai token MOT LAN MOI NGAY, chi o phien dieu phoi (HD-0257, AGENT_PROTOCOL 7.5).

In ra ngu canh khi du ca ba dieu kien:
  1. `origin` cua repo la github.com/tsumind-org/tsumind-standards (nhan theo remote nen dung ca trong worktree);
  2. so han (`so-han.py`) co token con <= 3 ngay hoac da het han, hoac so bi thieu/rong;
  3. hom nay (gio Viet Nam) chua nhac.
Chay theo luot nguoi dung nhan nen mo phien moi, /clear, nen ngu canh hay de phien qua dem deu dung chung mot co.
Loi bat ky => im lang, ma 0: khong bao gio chan nguoi dung nhan tin.

Tep trang thai: ~/.local/share/tsumind/nhac-han.ngay (doi bang TSU_NHAC_HAN). Bien thu nghiem: TSU_SO_HAN, TSU_HOM_NAY (YYYY-MM-DD).
"""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import datetime as dt
import fcntl
import importlib.util
import json
import os
import re
import subprocess

DIEU_PHOI = re.compile(r"^(?:https://(?:[^/@]+@)?github\.com/|(?:ssh://)?git@github\.com[:/])tsumind-org/tsumind-standards(?:\.git)?/?$", re.I)


def hom_nay():
    env = os.environ.get("TSU_HOM_NAY")
    return dt.date.fromisoformat(env) if env else dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).date()


def la_dieu_phoi(cwd):
    r = subprocess.run(["git", "-C", cwd, "remote", "get-url", "origin"], capture_output=True, text=True, timeout=5)
    return r.returncode == 0 and bool(DIEU_PHOI.match(r.stdout.strip()))


def so_han():
    spec = importlib.util.spec_from_file_location("so_han", os.path.join(os.path.dirname(os.path.abspath(__file__)), "so-han.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def noi_dung(ngay):
    m = so_han()
    rows = m.doc()
    if not rows:
        return ["- So han token `%s` bi thieu, rong hoac hong: khong token nao duoc nhac. Doi ten so hong (neu co) roi dung lai bang `so-han.py them`." % m.duong_dan()]
    return m.dong_nhac(m.can_nhac(rows, hom_nay=ngay))


def main():
    try:
        cwd = json.load(sys.stdin).get("cwd") or os.getcwd()
    except (ValueError, AttributeError):
        cwd = os.getcwd()
    tep = os.path.expanduser(os.environ.get("TSU_NHAC_HAN", "~/.local/share/tsumind/nhac-han.ngay"))
    ngay = hom_nay()
    if not la_dieu_phoi(cwd):
        return
    sys.stdout.reconfigure(encoding="utf-8")
    os.makedirs(os.path.dirname(tep), mode=0o700, exist_ok=True)
    with open(os.open(tep, os.O_RDWR | os.O_CREAT, 0o600), "r+", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)  # hai phien nhan cung luc: chi mot phien nhac, phien kia thoat ngay
        if f.read().strip() == ngay.isoformat():
            return
        dong = noi_dung(ngay)
        if not dong:
            return
        print("[HD-0257] Nhac han token, lan duy nhat trong ngay. Bao chu du an trong cau tra loi nay, moi token mot dong; "
              "khong lap lai o luot sau hay phan tong ket, khong doc hay in gia tri.")
        print("\n".join(dong))
        sys.stdout.flush()
        f.seek(0)
        f.truncate()
        f.write(ngay.isoformat() + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
