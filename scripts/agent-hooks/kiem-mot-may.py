#!/usr/bin/env python3
"""kiem-mot-may.py - trước khi sửa tệp đầu tiên: bản trên máy có cũ hơn GitHub không, máy khác có đang làm repo này không (ADR-0055).
Nhánh máy khác đã nhận vùng bằng `tsu-phoi` (ADR-0066) thì chỉ là lưu ý, không DỪNG.

  kiem-mot-may.py [--repo DIR] [--mot-dong] [--khong-fetch] [--han GIÂY]
Chỉ đọc: `git fetch --prune` cập nhật ref theo dõi (và thẻ, FETCH_HEAD), không chạm tệp, nhánh cục bộ hay commit nào. `--mot-dong` dùng cho hook SessionStart.
Nhãn máy (dell, lm, vp, asus): `git config --global tsumind.may <nhãn>`; TSUMIND-DEV tự nhận là vp.
Không thấy được phiên ở máy khác chưa đẩy gì: vì vậy ADR-0055 bắt đẩy nhánh và mở PR nháp ngay sau khi khoá tệp.
Mã thoát: 0 được sửa, 1 DỪNG (in lý do), 2 không kiểm được (không phải repo git, chưa fetch được).
"""
import argparse
import json
import os
import re
import signal
import socket
import subprocess
import sys
import time

MAY = ("dell", "lm", "vp", "asus")
MAY_THEO_TEN = {"tsumind-dev": "vp", "tsumind-dell": "dell"}
GAN_DAY = 24 * 3600
CHI_PHIEU = "logs/handover/"


class Loi(Exception):
    pass


class LoiFetch(Loi):
    pass


def git(root, *ts, han=20, ma_duoc=(0,)):
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_OPTIONAL_LOCKS": "0", "LC_ALL": "C.UTF-8",
           "GIT_SSH_COMMAND": os.environ.get("GIT_SSH_COMMAND", "ssh -o BatchMode=yes -o ConnectTimeout=5")}
    p = subprocess.Popen(["git", "-C", root, *ts], stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, env=env,
                         start_new_session=True)
    try:
        ra, _ = p.communicate(timeout=han)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(p.pid, signal.SIGKILL)  # cả tiến trình ssh con
        except OSError:
            pass
        p.communicate()
        raise Loi(f"git {ts[0]} quá {han} giây")
    if p.returncode not in ma_duoc:
        raise Loi(f"git {ts[0]} lỗi (mã {p.returncode})")
    return ra.decode("utf-8", "surrogateescape")


def co_ref(root, ref):
    return git(root, "rev-parse", "--verify", "--quiet", ref + "^{commit}", ma_duoc=(0, 1)).strip()


def nhan_may(root):
    v = git(root, "config", "--get", "tsumind.may", ma_duoc=(0, 1)).strip().lower()
    if v:
        return v if v in MAY else ""
    return MAY_THEO_TEN.get(socket.gethostname().split(".")[0].lower(), "")


def nhanh_chinh(root):
    r = git(root, "symbolic-ref", "--quiet", "--short", "refs/remotes/origin/HEAD", ma_duoc=(0, 1)).strip()
    for ten in ([r[len("origin/"):]] if r.startswith("origin/") else []) + ["main", "master"]:
        if co_ref(root, f"refs/remotes/origin/{ten}"):
            return ten
    raise Loi("không thấy nhánh chính trên origin")


def lech(root, a, b):
    """(số commit chỉ có ở a, số commit chỉ có ở b)"""
    x, y = git(root, "rev-list", "--left-right", "--count", f"{a}...{b}").split()
    return int(x), int(y)


def tach0(ra):
    return [t for t in ra.split("\0") if t]


def tep_ban(root):
    """Đường dẫn chưa commit (kể cả chưa theo dõi). --no-renames: mỗi mục đúng một đường dẫn."""
    return [m[3:] for m in tach0(git(root, "status", "--porcelain", "-z", "--no-renames", "--untracked-files=all"))]


def sach(x):
    """Tên nhánh, đường dẫn là chữ do nơi khác đặt và đi vào ngữ cảnh đầu phiên của agent: chỉ giữ ký tự tên thường."""
    return re.sub(r"[^A-Za-z0-9._/@+-]", "?", x)[:80]


def trung_duong(ban, moi):
    """Trùng hẳn, hoặc một bên là thư mục của bên kia."""
    moi = set(moi)
    cha = {t[:i] for t in moi for i, c in enumerate(t) if c == "/"}
    return sorted(t for t in ban if t in moi or t in cha or any(t[:i] in moi for i, c in enumerate(t) if c == "/"))


def duoi(root, sha, khoa):
    """Giá trị trailer cuối cùng tên `khoa` của một commit."""
    ra = git(root, "log", "-1", f"--format=%(trailers:key={khoa},valueonly)", sha).split()
    return ra[-1].lower() if ra else ""


def may_cua_nhanh(root, goc, sha, ten):
    """Máy đang làm nhánh này. Nhánh có tiền tố máy là của máy đó, trừ khi có commit `Giao-may:` giao cho máy ghi `Machine:` gần nhất (commit
    của máy khác vào nhánh bằng merge hay cherry-pick không đổi chủ). Nhánh không tiền tố: lấy `Machine:` gần nhất."""
    dau = ten.split("/", 1)[0].lower()
    dau = dau if dau in MAY and "/" in ten else ""
    cuoi, giao = "", set()
    for d in git(root, "log", "-200", "--first-parent", "--format=%(trailers:key=Machine,valueonly,separator=%x2C)|"
                 "%(trailers:key=Giao-may,valueonly,separator=%x2C)", f"{goc}..{sha}").split("\n"):
        m, _, gm = d.lower().partition("|")
        m = m.split(",")[-1].strip()
        cuoi = cuoi or (m if m in MAY else "")
        giao |= {x.strip() for x in gm.split(",")}
    return cuoi if cuoi and (not dau or cuoi in giao) else dau


def nhanh_may_khac(root, chinh, minh, bay_gio, dang=""):
    """[(nhánh, máy hoặc "" nếu không rõ, số giờ, đã giao cho máy này)]: nhánh trên GitHub chưa gộp, commit cuối trong 24 giờ, không phải của
    máy này. Nhánh không rõ máy mà đang đứng ở đó thì bỏ qua."""
    goc = f"refs/remotes/origin/{chinh}"
    cay = git(root, "rev-parse", goc + "^{tree}").strip()
    ra = []
    for dong in git(root, "for-each-ref", "--format=%(objectname) %(committerdate:unix) %(refname)", "refs/remotes/origin").split("\n"):
        if not dong:
            continue
        sha, gio, ref = dong.split(" ", 2)
        ten = ref[len("refs/remotes/origin/"):]
        if ten in ("HEAD", chinh) or ten.startswith("dependabot/") or bay_gio - int(gio) > GAN_DAY:
            continue
        may = may_cua_nhanh(root, goc, sha, ten)
        if (may and may == minh) or (not may and ten == dang):
            continue
        if lech(root, sha, goc)[0] == 0:
            continue  # đã gộp
        moi = (ten, may, max(0, int((bay_gio - int(gio)) // 3600)), bool(minh) and duoi(root, sha, "Giao-may") == minh)
        if not git(root, "merge-base", goc, sha, ma_duoc=(0, 1)).strip():
            ra.append(moi)  # nhánh mồ côi (gh-pages...): không có gốc chung để so
            continue
        # Gộp squash mà nhánh còn sót: gộp thử không đổi gì so với nhánh chính.
        if git(root, "merge-tree", "--write-tree", goc, sha, ma_duoc=(0, 1)).split("\n", 1)[0].strip() == cay:
            continue
        so = ("diff", "--name-only", "--no-renames", "-z")
        tep = tach0(git(root, *so, f"{goc}...{sha}"))
        if tep and all(t.startswith(CHI_PHIEU) for t in tep) and not tach0(git(root, *so, "--diff-filter=a", f"{goc}...{sha}")):
            continue  # nhánh chỉ THÊM phiếu: được phép (ADR-0055 điểm 2); sửa hay xoá phiếu thì không
        ra.append(moi)
    return ra


def dang_nhan(root, bay_gio):
    """{(máy, nhánh)} có vùng còn hạn trong bảng của `tsu-phoi` (ADR-0066). Bảng được `git fetch` lấy về sau khi chạy `tsu-phoi cai`; không có
    hoặc không đọc được thì coi như chưa ai nhận, tức là giữ luật chặt của ADR-0055."""
    try:
        b = json.loads(git(root, "cat-file", "blob", "refs/tsumind/dieu-phoi:bang.json", ma_duoc=(0, 128)) or "{}")
        return {(x["may"], x["nhanh"]) for x in b.get("vung", []) if x["het"] > bay_gio}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()


def kiem(root, fetch=True, han=30, bay_gio=None):
    """Trả (dừng, lưu ý, tóm tắt). Ném Loi khi không kiểm được."""
    bay_gio = bay_gio or time.time()
    dung, y, tom = [], [], []
    if fetch:
        try:
            git(root, "fetch", "--prune", "--quiet", "origin", han=han)
        except Loi as e:
            raise LoiFetch(str(e))
    chinh = nhanh_chinh(root)
    xa = f"refs/remotes/origin/{chinh}"
    ban = tep_ban(root)
    dang = git(root, "branch", "--show-current").strip()
    if co_ref(root, f"refs/heads/{chinh}"):
        rieng, cham = lech(root, f"refs/heads/{chinh}", xa)
        tom.append(f"`{chinh}` chậm {cham}, riêng {rieng}")
        if rieng:
            dung.append(f"`{chinh}` có {rieng} commit riêng: đưa sang nhánh riêng rồi mới làm, không ép đẩy")
        elif cham and dang == chinh:
            trung = trung_duong(ban, tach0(git(root, "diff", "--name-only", "--no-renames", "-z", "HEAD", xa)))
            if trung:
                dung.append(f"{len(trung)} tệp chưa commit trùng đường dẫn với commit mới ({', '.join(map(sach, trung[:3]))}"
                            f"{', ...' if len(trung) > 3 else ''}): đối chiếu từng tệp, không reset, không stash, không xoá")
            else:
                dung.append(f"`{chinh}` chậm {cham} commit: chạy `git merge --ff-only origin/{chinh}` rồi kiểm lại"
                            + (" (tệp chưa commit không trùng, được giữ nguyên)" if ban else ""))
        elif cham:
            y.append(f"`{chinh}` cục bộ chậm {cham} commit: tạo nhánh mới từ `origin/{chinh}`")
    tom.append(f"{len(ban)} tệp chưa commit")
    if not dang:
        cham = lech(root, "HEAD", xa)[1]
        if cham:
            dung.append(f"đang ở commit rời, chậm {cham} commit: tạo nhánh từ `origin/{chinh}` rồi mới sửa")
    elif dang != chinh:
        cham = lech(root, "HEAD", xa)[1]
        da_day = co_ref(root, f"refs/remotes/origin/{dang}")
        if da_day:
            rieng, thieu = lech(root, "HEAD", f"refs/remotes/origin/{dang}")
            if thieu:
                dung.append(f"nhánh `{sach(dang)}` thiếu {thieu} commit đã có trên GitHub"
                            + (f" và có {rieng} commit riêng: đối chiếu, không ép đẩy" if rieng else f": `git merge --ff-only origin/{sach(dang)}`"))
        if cham:
            y.append(f"nhánh `{sach(dang)}` chậm {cham} commit so với `origin/{chinh}`: "
                     + (f"merge `origin/{chinh}` vào (đã đẩy)" if da_day else f"rebase lên `origin/{chinh}` (chưa đẩy)"))
    minh = nhan_may(root)
    if not minh:
        dung.append("chưa khai nhãn máy: `git config --global tsumind.may dell|lm|vp|asus`")
    nhan = dang_nhan(root, bay_gio)
    for ten, may, gio, giao in nhanh_may_khac(root, chinh, minh, bay_gio, dang):
        if giao:
            y.append(f"nhánh `{sach(ten)}` máy `{may}` đã giao cho máy này")
        elif (may, ten) in nhan:
            y.append(f"máy `{may}` đang giữ vùng cho nhánh `{sach(ten)}`: `tsu-phoi xem`, nhận vùng khác bằng `tsu-phoi nhan` rồi mới sửa")
        elif not may:
            y.append(f"nhánh `{sach(ten)}` ({gio} giờ trước) không rõ máy nào làm: xem `git log` trước khi nhận việc cùng chỗ")
        else:
            dung.append(f"máy `{may}` vừa làm nhánh `{sach(ten)}` ({gio} giờ trước): hỏi chủ dự án, không tự đoán phiên kia đã nghỉ")
    tom.append(f"máy này `{minh or '?'}`")
    return dung, y, ", ".join(tom)


def main(ts=None):
    ap = argparse.ArgumentParser(description="Kiểm bản cũ và máy khác đang làm (ADR-0055).")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--mot-dong", action="store_true")
    ap.add_argument("--khong-fetch", action="store_true")
    ap.add_argument("--han", type=int, default=30)
    a = ap.parse_args(ts)
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    chua_moi = ""
    try:
        root = git(a.repo, "rev-parse", "--show-toplevel").rstrip("\n")
        if not git(root, "config", "--get", "remote.origin.url", ma_duoc=(0, 1)).strip():
            if not a.mot_dong:
                print("Repo không có remote origin: không cần kiểm")
            return 0
        try:
            dung, y, tom = kiem(root, not a.khong_fetch, a.han)
        except LoiFetch as e:
            chua_moi = str(e)
            dung, y, tom = kiem(root, False)
    except (Loi, ValueError, OSError) as e:
        print(f"[ADR-0055] KHÔNG KIỂM ĐƯỢC: {e}")
        return 2
    if chua_moi:
        dung.insert(0, f"chưa lấy được bản mới từ GitHub ({chua_moi}), số liệu có thể cũ: chạy lại khi có mạng")
    elif a.khong_fetch:
        y.insert(0, "chưa fetch, số liệu có thể cũ")
    kq = "DỪNG" if dung else "ĐƯỢC SỬA"
    if a.mot_dong:
        print(f"[ADR-0055] {kq}: " + "; ".join([tom] + dung + y))
    else:
        print("\n".join([f"{kq} - {tom}"] + ["  DỪNG: " + d for d in dung] + ["  LƯU Ý: " + d for d in y]))
    return 2 if chua_moi else 1 if dung else 0


if __name__ == "__main__":
    sys.exit(main())
