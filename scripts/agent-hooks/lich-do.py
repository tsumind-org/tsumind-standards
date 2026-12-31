#!/usr/bin/env python3
"""lich-do.py - phát hiện bot/workflow theo lịch hỏng ÂM THẦM (KN-0032, SECURITY_BASELINE mục 12.10). CHỈ ĐỌC GitHub.

Hai loại lỗi không PR, không check bắt buộc nào bắt được:
  LICH_DO   workflow chạy theo lịch (`schedule`) có >= N lượt KẾT THÚC THẤT BẠI liên tiếp (mới nhất trở về trước) trên nhánh
            mặc định (mặc định N = 2). Lượt `cancelled`/`skipped` bỏ qua (không ngắt, không tính).
  KHOA_MAT  workflow dùng `ssh-key:`/`ssh-private-key:` = `${{ secrets.X }}` mà repo KHÔNG còn deploy key nào
            (`repos/<o>/<r>/keys` rỗng) - khoá công khai bị gỡ, secret còn, bot sẽ đỏ ở lượt kế (scoop-bucket 05/12/2026).

Cách dùng (gh phải đăng nhập; đọc deploy key cần quyền admin repo hoặc "Administration: read" - thiếu thì báo dòng
KHOA_? "khong doc duoc deploy key" thay vì bỏ cả repo):
  lich-do.py --org tsumind-org [--nguong 2] [--ghi]   quét mọi repo chưa lưu trữ của org
  lich-do.py --repo <o>/<r> [...]                      quét một repo
  lich-do.py --nhac [--repo-cuc-bo <thư mục>]          (cho hook đầu phiên) in dòng nhắc từ BỘ ĐỆM, KHÔNG gọi mạng
  --ghi: ghi kết quả vào bộ đệm `~/.local/share/tsumind/lich-do.tsv` (đổi bằng biến TSU_LICH_DO; quyền 600, thư mục 700).
  Chạy định kỳ: timer user systemd - xem `scripts/agent-hooks/README.md`.

Thoát: 0 = không có lỗi; 1 = có lỗi LICH_DO/KHOA_MAT; 2 = lỗi dùng/gọi API (repo nào lỗi API vẫn ghi một dòng LOI).
Không đọc, không in giá trị bí mật: chỉ đọc TÊN secret trong tệp workflow và SỐ deploy key.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from urllib.parse import quote

BO_DEM = os.environ.get("TSU_LICH_DO") or os.path.expanduser("~/.local/share/tsumind/lich-do.tsv")
THAT_BAI = {"failure", "timed_out", "startup_failure"}
BO_QUA = {"cancelled", "skipped", "neutral", "action_required", "stale"}
RE_SSH = re.compile(r"(?m)^\s*(?:ssh-key|ssh-private-key)\s*:\s*['\"]?\$\{\{\s*secrets\.([A-Za-z0-9_]+)\s*\}\}")
RE_LICH = re.compile(r"(?m)^\s*-?\s*cron\s*:")
AN_TOAN = re.compile(r"[^A-Za-z0-9_./:@ -]")
AN_TOAN_TEN = re.compile(r"[^A-Za-z0-9_./@-]")  # repo, đường dẫn workflow: không cả dấu cách (không ghép được câu chỉ dẫn)
ORG_HE = ("tsumind-org", "tsudev-org")  # khớp theo tên repo (remote còn tên org cũ) chỉ trong org của hệ
BO_DEM_CU_GIO = 72  # bộ đệm cũ hơn => hook nhắc chạy lại thay vì tin kết quả cũ
REPO_DIEU_PHOI = "tsumind-org/tsumind-standards"
# Canh DNS chạy bằng timer của máy (tsumind-infra `scripts/canh-dns-tai-may.sh`, XD-0095): thư mục kết quả, chỉ có ở máy đã cài.
CANH_DNS = os.environ.get("CANH_DNS_GOC") or os.path.expanduser("~/.local/share/tsumind/canh-dns")
CANH_DNS_HAN_NGAY = 8


class LoiApi(Exception):
    pass


def tim_gh(nha=None):
    """Ưu tiên bản gh trong ~/.local/bin: PATH của systemd user không có thư mục này nên timer gọi nhầm /usr/bin/gh cũ,
    bản đó không đăng nhập được tài khoản của máy (đo 31/12/2026: 2.46.0 chỉ được 60 lượt/giờ, 2.108.0 được 5000)."""
    rieng = os.path.join(nha or os.path.expanduser("~"), ".local", "bin", "gh")
    return rieng if os.access(rieng, os.X_OK) else (shutil.which("gh") or "gh")


def gh_api(path):
    """Gọi `gh api` (GET). Tệp workflow lấy dạng raw (chuỗi), còn lại JSON."""
    raw = "/contents/" in path
    cmd = [tim_gh(), "api", path] + (["-H", "Accept: application/vnd.github.raw"] if raw else [])
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    except OSError as e:
        raise LoiApi("khong chay duoc gh: %s" % e)
    if r.returncode != 0:
        raise LoiApi("%s: %s" % (path.split("?")[0], (r.stderr or r.stdout).strip().splitlines()[-1:] or ["?"]))
    return r.stdout if raw else json.loads(r.stdout or "null")


def sach(s, n=120, mau=AN_TOAN):
    """Dữ liệu từ GitHub đi vào ngữ cảnh agent qua hook: chỉ giữ ký tự an toàn, cắt ngắn."""
    return mau.sub("?", str(s))[:n]


def sach_ten(s, n=80):
    return sach(s, n, AN_TOAN_TEN)


def chuoi_do(runs):
    """Số lượt thất bại liên tiếp tính từ lượt mới nhất (đã kết thúc) + thời điểm lượt cũ nhất của chuỗi."""
    n, tu = 0, ""
    for r in sorted(runs, key=lambda x: x.get("created_at", ""), reverse=True):
        if r.get("status") != "completed":
            continue
        c = r.get("conclusion")
        if c in BO_QUA:
            continue
        if c in THAT_BAI:
            n, tu = n + 1, r.get("created_at", "")
            continue
        break
    return n, tu


def quet_repo(full, api=gh_api, nguong=2):
    """Trả về danh sách (loai, repo, workflow, chi_tiet)."""
    kq = []
    info = api("repos/%s" % full)
    if info.get("archived"):
        return kq
    full = info.get("full_name") or full
    nhanh = quote(info.get("default_branch") or "main", safe="")
    wfs = (api("repos/%s/actions/workflows?per_page=100" % full) or {}).get("workflows", [])
    khoa = None
    for wf in wfs:
        p = wf.get("path", "")
        if wf.get("state") != "active" or not p.startswith(".github/workflows/"):
            continue
        try:
            nd = api("repos/%s/contents/%s?ref=%s" % (full, quote(p), nhanh))
        except LoiApi:
            continue  # tệp không còn trên nhánh mặc định
        if RE_LICH.search(nd):
            runs = (api("repos/%s/actions/workflows/%s/runs?branch=%s&per_page=10"
                        % (full, wf["id"], nhanh)) or {}).get("workflow_runs", [])
            n, tu = chuoi_do(runs)
            if n >= nguong:
                kq.append(("LICH_DO", full, p, "%d luot that bai lien tiep tu %s" % (n, tu[:10])))
        ten = sorted(set(RE_SSH.findall(nd)))
        if ten:
            if khoa is None:
                try:
                    khoa = api("repos/%s/keys?per_page=100" % full) or []
                except LoiApi:
                    khoa = False  # thiếu quyền đọc deploy key: không bỏ kết quả LICH_DO của repo
            if khoa is False:
                kq.append(("KHOA_?", full, p, "dung secret %s nhung khong doc duoc deploy key (thieu quyen admin?)" % ",".join(ten)))
            elif not khoa:
                kq.append(("KHOA_MAT", full, p, "dung secret %s nhung repo khong con deploy key nao" % ",".join(ten)))
    return kq


def co_dang_nhap(api=gh_api, ngu=time.sleep, lan=3):
    """gh không có token vẫn gọi được API, nhưng chỉ thấy repo công khai và chung 60 lượt/giờ của địa chỉ mạng (31/12/2026: 23 repo lỗi cả 23).
    Thử lại cách nhau 60 giây phòng khi máy vừa bật, mạng chưa sẵn sàng. /rate_limit không tính vào hạn mức."""
    for i in range(lan):
        try:
            if api("rate_limit")["resources"]["core"]["limit"] > 60:
                return True
        except (LoiApi, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
            pass
        if i < lan - 1:
            ngu(60)
    return False


def repo_org(org, api=gh_api):
    ds, trang = [], 1
    while True:
        lo = api("orgs/%s/repos?per_page=100&type=all&page=%d" % (org, trang)) or []
        ds += [r["full_name"] for r in lo if not r.get("archived")]
        if len(lo) < 100:
            return ds
        trang += 1


def ghi_bo_dem(dong, so_repo, so_loi, path=BO_DEM, bay_gio=None):
    bay_gio = bay_gio or dt.datetime.now(dt.timezone.utc)
    d = os.path.dirname(path)
    os.makedirs(d, mode=0o700, exist_ok=True)
    if os.path.islink(d) or os.stat(d).st_uid != os.getuid():
        raise OSError("%s la symlink hoac khong thuoc nguoi dung - khong ghi bo dem" % d)
    os.chmod(d, 0o700)
    fd, tam = tempfile.mkstemp(dir=d, prefix=".lich-do.")
    try:
        with os.fdopen(fd, "w") as f:
            f.write("#quet\t%s\t%d repo\t%d loi api\n" % (bay_gio.strftime("%Y-%m-%dT%H:%M:%SZ"), so_repo, so_loi))
            for x in dong:
                f.write("\t".join(sach(v, 200) for v in x) + "\n")
        os.chmod(tam, 0o600)
        os.replace(tam, path)
    except BaseException:
        if os.path.exists(tam):
            os.unlink(tam)
        raise


def doc_bo_dem(path=BO_DEM):
    try:
        with open(path) as f:
            dong = [x.rstrip("\n").split("\t") for x in f if x.strip()]
    except (OSError, UnicodeDecodeError):
        return None, [], 0
    luc, loi = None, 0
    if dong and dong[0][0] == "#quet" and len(dong[0]) > 1:
        try:
            luc = dt.datetime.strptime(dong[0][1], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
        except ValueError:
            pass
        m = re.match(r"(\d+) loi api$", dong[0][3] if len(dong[0]) > 3 else "")
        loi = int(m.group(1)) if m else 0
    return luc, [x for x in dong if len(x) >= 4 and not x[0].startswith("#")], loi


def repo_tu_remote(url):
    m = re.search(r"github\.com[:/]+([^/\s]+)/([^/\s]+?)(?:\.git)?/?$", url or "")
    return ("%s/%s" % (m.group(1), m.group(2))).lower() if m else ""


def nhac_canh_dns(goc=CANH_DNS, bay_gio=None):
    """Lượt canh DNS gần nhất hỏng, quá hạn hay không đọc được ⇒ một dòng nhắc. Không in lý do: chi tiết hạ tầng xem tại máy."""
    if not os.path.isdir(goc):
        return []
    try:
        with open(os.path.join(goc, "ket-qua.tsv"), encoding="utf-8") as f:
            luc, kq = f.readline().rstrip("\n").split("\t")[:2]
        tuoi = (bay_gio or dt.datetime.now(dt.timezone.utc)).timestamp() - int(luc)
        loi = "luot gan nhat HONG" if kq != "đạt" else "moc thoi gian o tuong lai" if tuoi < -3600 else ""
        if not loi and tuoi > CANH_DNS_HAN_NGAY * 86400:
            loi = "qua %d ngay chua co luot nao dat" % CANH_DNS_HAN_NGAY
    except (OSError, ValueError, OverflowError):
        loi = "khong doc duoc ket qua"
    return ["- [12.10] Canh DNS: %s - chay `%s kiem` xem ly do roi bao chu du an" % (loi, os.path.join(goc, "canh-dns-tai-may.sh"))] if loi else []


def dong_nhac(repo, path=BO_DEM, bay_gio=None, toi_da=4):
    """Dòng nhắc cho hook đầu phiên (KHÔNG mạng). repo = `<o>/<r>` của thư mục đang mở (chữ thường) hoặc ""."""
    luc, dong, loi = doc_bo_dem(path)
    bay_gio = bay_gio or dt.datetime.now(dt.timezone.utc)
    dieu_phoi = repo == REPO_DIEU_PHOI
    out = nhac_canh_dns(bay_gio=bay_gio) if dieu_phoi else []
    if luc is None:
        return out
    org, _, ten = repo.rpartition("/")

    def khop(r):
        r = r.lower()
        return dieu_phoi or r == repo or (org in ORG_HE and ten and r.split("/")[0] in ORG_HE and r.split("/")[-1] == ten)
    hop = [x for x in dong if khop(x[1])]
    if (bay_gio - luc).total_seconds() > BO_DEM_CU_GIO * 3600 and dieu_phoi:
        out.append("- [12.10] Bo dem workflow lich/deploy key cu hon %d gio - timer `tsumind-lich-do` co chay? "
                   "(`python3 ~/.claude/hooks/lich-do.py --org tsumind-org --ghi`)" % BO_DEM_CU_GIO)
    if loi and dieu_phoi:
        out.append("- [12.10] Luot quet gan nhat co %d repo loi API - ket qua co the thieu; chay tay "
                   "`python3 ~/.claude/hooks/lich-do.py --org tsumind-org --ghi` xem dong LOI" % loi)
    for loai, r, wf, ct in [x[:4] for x in hop[:toi_da]]:
        out.append("- [12.10] %s %s `%s`: %s - sua ngay hoac lap phieu LO (SECURITY_BASELINE 12.10)"
                   % (sach_ten(loai, 10), sach_ten(r), sach_ten(wf), sach(ct)))
    if len(hop) > toi_da:
        out.append("- (+%d muc khac - `python3 ~/.claude/hooks/lich-do.py --nhac`)" % (len(hop) - toi_da))
    return out


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--org")
    g.add_argument("--repo")
    g.add_argument("--nhac", action="store_true")
    ap.add_argument("--nguong", type=int, default=2)
    ap.add_argument("--ghi", action="store_true")
    ap.add_argument("--repo-cuc-bo", default="")
    a = ap.parse_args(argv)
    if a.nguong < 1:
        ap.error("--nguong >= 1")
    if a.nhac:
        repo = REPO_DIEU_PHOI
        if a.repo_cuc_bo:
            r = subprocess.run(["git", "-C", a.repo_cuc_bo, "remote", "get-url", "origin"], capture_output=True, text=True)
            repo = repo_tu_remote(r.stdout.strip())
        out = dong_nhac(repo, toi_da=1000)
        print("\n".join(out) if out else "Khong co muc nao trong bo dem (hoac chua co bo dem).")
        return 0
    if not co_dang_nhap():
        print("LOI: gh dang chay khong co token (hoac khong goi duoc GitHub) - khong quet, giu ket qua lan truoc. Kiem: %s auth status" % tim_gh(), file=sys.stderr)
        return 2
    try:
        ds = repo_org(a.org) if a.org else [a.repo]
    except (LoiApi, ValueError, subprocess.TimeoutExpired) as e:
        print("LOI: %s" % sach(e, 160), file=sys.stderr)
        return 2
    dong, loi = [], 0
    for full in ds:
        try:
            dong += quet_repo(full, nguong=a.nguong)
        except (LoiApi, ValueError, subprocess.TimeoutExpired) as e:
            loi += 1
            dong.append(("LOI", full, "-", sach(e, 160)))
    for x in dong:
        print("%-9s %s  %s  %s" % x)
    print("Da quet %d repo: %d LICH_DO, %d KHOA_MAT, %d loi API." % (
        len(ds), sum(x[0] == "LICH_DO" for x in dong), sum(x[0] == "KHOA_MAT" for x in dong), loi))
    if ds and loi == len(ds):
        print("LOI: moi repo deu loi - khong ghi, giu ket qua lan truoc.", file=sys.stderr)
        return 2
    if a.ghi:
        ghi_bo_dem([x for x in dong if x[0] != "LOI"], len(ds), loi)
    if any(x[0] in ("LICH_DO", "KHOA_MAT", "KHOA_?") for x in dong):
        return 1
    return 2 if loi else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
