#!/usr/bin/env python3
"""projects-move.py - dời repo về bố cục ~/projects/<owner>/<repo> (ADR-0049, PROJECTS_MIGRATION.md).

  projects-move.py                       in kế hoạch cho mọi repo (CHỈ ĐỌC, mặc định)
  projects-move.py --kiem-github         như trên, hỏi GitHub tên hiện hành của từng repo (bắt remote cũ sau đổi tên)
  projects-move.py --doi <đường dẫn>     chạy thử việc dời một repo: in từng bước và lý do bị chặn
  projects-move.py --doi <đường dẫn> --ghi   dời thật MỘT repo (cần chủ dự án đã duyệt kế hoạch, cổng G1)
  ... --da-ra "<lý do>"                  cho dời khi chỉ còn tệp chưa theo dõi hoặc commit chưa đẩy đã rà (ghi vào nhật ký);
                                         tệp ĐANG SỬA và tiến trình đang mở thì luôn chặn
  projects-move.py --hoan-tac <nhật ký>  hoàn tác một lần dời theo tệp nhật ký JSON

Chỉ đổi tên thư mục trên cùng phân vùng: không chép, không xoá dữ liệu, không ghi đè đích có sẵn. Dời kèm worktree phụ
(sang ~/worktrees/<owner>/<repo>/<nhánh>) và thư mục phiên Claude Code; để lại symlink ở đường dẫn cũ.
Lỗi giữa chừng thì tự hoàn tác. Không đọc nội dung tệp của repo.

Mã thoát: 0 đạt | 1 bị chặn hoặc lỗi (đã hoàn tác) | 2 lỗi cách dùng.
Biến: TSU_PROJECTS_ROOT, TSU_WORKTREES_ROOT, TSU_CLAUDE_PROJECTS, TSU_MOVE_LOG.
"""
import argparse, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HOME = Path.home()
ROOT = Path(os.environ.get("TSU_PROJECTS_ROOT", HOME / "projects"))
WT = Path(os.environ.get("TSU_WORKTREES_ROOT", HOME / "worktrees"))
CLAUDE = Path(os.environ.get("TSU_CLAUDE_PROJECTS", HOME / ".claude" / "projects"))
LOG = Path(os.environ.get("TSU_MOVE_LOG", HOME / ".local/state/tsumind/migration"))
RE_REMOTE = re.compile(r"github\.com[:/]([A-Za-z0-9-]+)/([A-Za-z0-9._-]+?)(?:\.git)?/?$")


def git(d, *a, check=False):
    """check=True cho mọi lệnh dùng để QUYẾT ĐỊNH: lệnh git lỗi không được coi là "sạch"."""
    r = subprocess.run(["git", "-C", str(d), *a], capture_output=True, text=True)
    if check and r.returncode:
        raise RuntimeError(f"git {a[0]}: {r.stderr.strip()[:200]}")
    return r.stdout.strip() if r.returncode == 0 else ""


def ten_github(d):
    """owner/repo theo remote origin. Không bao giờ trả URL thô (có thể kèm thông tin đăng nhập)."""
    m = RE_REMOTE.search(git(d, "remote", "get-url", "origin"))
    if not m or m[2] in (".", ".."):
        return None
    return f"{m[1]}/{m[2]}"


def ten_hien_hanh(ten):
    r = subprocess.run(["gh", "api", f"repos/{ten}", "--jq", ".full_name"], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def ma_hoa(p):
    return re.sub(r"[^A-Za-z0-9]", "-", str(p))


def tim_repo():
    """Repo chính (`.git` là thư mục) sâu tối đa 2 cấp dưới ROOT, bỏ symlink."""
    ra = []
    def quet(d, sau):
        for x in sorted(d.iterdir()):
            if x.is_symlink() or not x.is_dir():
                continue
            if (x / ".git").is_dir():
                ra.append(x)
            elif sau < 2 and not (x / ".git").exists():
                quet(x, sau + 1)
    quet(ROOT, 1)
    return ra


def worktree_phu(repo):
    ra, hien = [], {}
    for dong in git(repo, "worktree", "list", "--porcelain", check=True).splitlines() + [""]:
        if not dong:
            if hien:
                ra.append(hien)
            hien = {}
        else:
            k, _, v = dong.partition(" ")
            hien[k] = v
    return [w for w in ra[1:] if Path(w["worktree"]).is_dir()]


def dich_worktree(ten, w):
    nh = w.get("branch", "").removeprefix("refs/heads/") or "detached-" + w.get("HEAD", "")[:8]
    return WT / ten / re.sub(r"[^A-Za-z0-9._-]", "-", nh)


def co_submodule(d):
    """Worktree phụ có submodule đã khởi tạo: tệp .git của submodule trỏ tương đối về repo chính nên gãy khi dời."""
    m = Path(git(d, "rev-parse", "--absolute-git-dir", check=True)) / "modules"
    return m.is_dir() and any(m.iterdir())


def trong(con, cha):
    return con == cha or cha in con.parents


def tien_trinh_dang_dung(cac_dir):
    """PID có thư mục làm việc hoặc tệp đang mở nằm trong các thư mục (bỏ chính tiến trình này)."""
    ra = set()
    for p in Path("/proc").iterdir():
        if not p.name.isdigit() or int(p.name) == os.getpid():
            continue
        try:
            lk = [p / "cwd", *(p / "fd").iterdir()]
        except OSError:
            continue
        for x in lk:
            try:
                t = Path(os.readlink(x))
            except OSError:
                continue
            if any(trong(t, d) for d in cac_dir):
                ra.add(int(p.name))
                break
    return sorted(ra)


def lap(repo, ten):
    """Danh sách bước đổi tên (cũ, mới) và symlink cho một repo."""
    moi = ROOT / ten
    doi = [] if moi == repo else [(repo, moi)]
    wts = []
    for w in worktree_phu(repo):
        cu = Path(w["worktree"])
        if trong(cu, repo):
            wts.append(moi / cu.relative_to(repo))       # nằm trong repo: đi theo repo
        elif trong(cu, ROOT):
            d = dich_worktree(ten, w)
            doi.append((cu, d)); wts.append(d)
        else:
            wts.append(cu)                               # ngoài ~/projects: để yên, chỉ nối lại
    lien = [(cu, m) for cu, m in doi]
    for cu, m in list(doi):
        a, b = CLAUDE / ma_hoa(cu), CLAUDE / ma_hoa(m)
        if a.is_dir():
            doi.append((a, b))
    return moi, doi, lien, wts


def phien_con(repo):
    """Thư mục phiên Claude của thư mục con: công cụ không tự dời, chỉ báo."""
    goc = ma_hoa(repo) + "-"
    if not CLAUDE.is_dir():
        return []
    con = {ma_hoa(x) for x in repo.iterdir() if x.is_dir()}
    return [d.name for d in CLAUDE.iterdir() if d.name.startswith(goc) and any(d.name == c or d.name.startswith(c + "-") for c in con)]


def chan(repo, doi, da_ra=""):
    ly, mem = [], []
    for cu, m in doi:
        if m.exists() or m.is_symlink():
            ly.append(f"đích đã có: {m}")
        g = m.parent
        while not g.exists():
            g = g.parent
        if g.stat().st_dev != cu.stat().st_dev:
            ly.append(f"khác phân vùng: {m}")
    dich = [m for _, m in doi]
    for m in sorted({m for m in dich if dich.count(m) > 1}):
        ly.append(f"nhiều thư mục cùng đích: {m}")
    for a, _ in doi:
        ly += [f"đích {m} nằm trong nguồn {a}" for m in dich if trong(m, a)]
        ly += [f"nguồn {b} nằm trong nguồn {a}" for b, _ in doi if b != a and trong(b, a)]
    dirs = [cu for cu, _ in doi if not trong(cu, CLAUDE)]
    try:
        for w in worktree_phu(repo):
            if not trong(Path(w["worktree"]), repo) and co_submodule(w["worktree"]):
                ly.append(f"worktree phụ có submodule: {w['worktree']} (đẩy hết rồi `git worktree remove`, tạo lại sau khi dời)")
            if "locked" in w:
                print(f"lưu ý    worktree đang khoá, vẫn dời: {w['worktree']}")
        for d in dirs:
            git(d, "rev-parse", "HEAD", check=True)
        trang_thai = {d: git(d, "status", "--porcelain", check=True).splitlines() for d in dirs}
        n = git(repo, "rev-list", "--count", "HEAD", "--branches", "--not", "--remotes", check=True)
    except RuntimeError as e:
        return ly + [f"không đọc được trạng thái git: {e}"]
    so = len(git(repo, "stash", "list").splitlines())
    if so:
        print(f"lưu ý    {so} stash đi theo repo")
    for d, st in trang_thai.items():
        la = sum(1 for x in st if x.startswith("??"))
        if len(st) > la:
            ly.append(f"{len(st) - la} tệp đang sửa ở {d}")
        if la:
            mem.append(f"{la} mục chưa theo dõi ở {d}")
    if n != "0":
        mem.append(f"{n} commit chưa đẩy ở {repo}")
    if any(git(d, "rev-parse", "-q", "--verify", x) for d in dirs for x in ("MERGE_HEAD", "REBASE_HEAD", "CHERRY_PICK_HEAD")):
        ly.append("đang dở merge/rebase/cherry-pick")
    pid = tien_trinh_dang_dung(dirs)
    if pid:
        ly.append("tiến trình đang dùng thư mục: " + ", ".join(map(str, pid[:8])))
    if da_ra:
        for x in mem:
            print(f"đã rà     {x}")
        return ly
    return ly + [x + " (đã rà thì thêm --da-ra \"<lý do>\")" for x in mem]


def dau_vet(d):
    return git(d, "rev-parse", "HEAD", check=True), git(d, "status", "--porcelain", check=True)


def worktree_chay(w):
    try:
        dau_vet(w)
        return True
    except (OSError, RuntimeError):
        return False


def lui(repo_cu, repo_moi, da_doi, da_lien, wts_cu):
    """Lùi từng bước; một bước lỗi vẫn làm tiếp bước sau. Trả danh sách bước không lùi được."""
    loi = []
    for lk, dich in reversed(da_lien):
        try:
            if lk.is_symlink() and Path(os.readlink(lk)) == dich:
                lk.unlink()
        except OSError as e:
            loi.append(f"gỡ symlink {lk}: {e.strerror}")
    for cu, m in reversed(da_doi):
        try:
            if not cu.exists() and m.exists():
                m.rename(cu)
        except OSError as e:
            loi.append(f"đưa {m} về {cu}: {e.strerror}")
    if wts_cu and repo_cu.is_dir():
        try:
            git(repo_cu, "worktree", "repair", *map(str, wts_cu), check=True)
        except (OSError, RuntimeError) as e:
            loi.append(f"sửa worktree: {e}")
    return loi


def doi_that(repo, ten, da_ra=""):
    moi, doi, lien, wts = lap(repo, ten)
    wts_cu = [Path(w["worktree"]) for w in worktree_phu(repo)]
    truoc = dau_vet(repo)
    truoc_wt = [dau_vet(w) for w in wts_cu]
    da_doi, da_lien = [], []
    try:
        for cu, m in doi:
            m.parent.mkdir(parents=True, exist_ok=True)
            cu.rename(m); da_doi.append((cu, m))
        if wts:
            git(moi, "worktree", "repair", *map(str, wts), check=True)
        for cu, m in lien:
            cu.symlink_to(m); da_lien.append((cu, m))
        if dau_vet(moi) != truoc or [dau_vet(w) for w in wts] != truoc_wt:
            raise RuntimeError("HEAD hoặc trạng thái làm việc khác trước khi dời")
        LOG.mkdir(parents=True, exist_ok=True)
        nk = LOG / f"doi-{time.strftime('%Y%m%d-%H%M%S')}-{ten.replace('/', '_')}.json"
        with open(nk, "x", encoding="utf-8") as f:
            json.dump({"ten": ten, "da_ra": da_ra, "repo_cu": str(repo), "repo_moi": str(moi), "worktree_cu": list(map(str, wts_cu)),
                       "doi": [[str(a), str(b)] for a, b in da_doi], "lien": [[str(a), str(b)] for a, b in da_lien]},
                      f, ensure_ascii=False, indent=1)
    except (OSError, RuntimeError) as e:
        con = lui(repo, moi, da_doi, da_lien, wts_cu)
        print(f"LỖI, đã hoàn tác: {e}" if not con else f"LỖI: {e}\nHOÀN TÁC THIẾU, làm tay: " + "; ".join(con), file=sys.stderr)
        return 1
    print(f"ĐÃ DỜI: {repo} -> {moi}\nNhật ký: {nk}")
    return 0


def hoan_tac(tep):
    """Kiểm trọn nhật ký và hiện trạng TRƯỚC khi đổi tên bất cứ gì; sai một điểm thì không làm gì."""
    try:
        j = json.loads(Path(tep).read_text(encoding="utf-8"))
        cap = lambda ds: [(Path(x), Path(y)) for x, y in ds]
        doi, lien = cap(j["doi"]), cap(j["lien"])
        cu_repo, moi_repo, wts = Path(j["repo_cu"]), Path(j["repo_moi"]), [Path(x) for x in j["worktree_cu"]]
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"nhật ký không đúng khuôn: {type(e).__name__}", file=sys.stderr)
        return 1
    ly = [] if doi else ["nhật ký không có bước nào"]
    for p in sorted({x for c in doi + lien for x in c}):
        if str(p) != os.path.abspath(p) or not any(trong(p, g) and p != g for g in (ROOT, WT, CLAUDE)):
            ly.append(f"đường dẫn ngoài phạm vi: {p}")
    if (cu_repo, moi_repo) not in doi or any(x not in doi for x in lien):
        ly.append("repo hoặc symlink không khớp danh sách bước")
    # Lần hoàn tác trước dở dang: bước đã về chỗ cũ thì bỏ qua; mọi bước đều đã về thì coi là chạy lần hai, vẫn chặn.
    da_ve = [c for c in doi if c[0].is_dir() and not c[0].is_symlink() and not os.path.lexists(c[1])]
    con_lai = [c for c in doi if c not in da_ve] or doi
    if not ly and len(da_ve) == len(doi) and any(not worktree_chay(w) for w in wts):
        hong = lui(cu_repo, moi_repo, [], [], wts) + [str(w) for w in wts if not worktree_chay(w)]
        print("HOÀN TÁC THIẾU, worktree còn gãy: " + ", ".join(hong) if hong else f"ĐÃ SỬA WORKTREE: {cu_repo}")
        return 1 if hong else 0
    for cu, m in con_lai:
        if m.is_symlink() or not m.is_dir():
            ly.append(f"không còn ở chỗ mới: {m}")
        if cu.is_symlink():
            if (cu, m) not in lien or Path(os.readlink(cu)) != m:
                ly.append(f"đường cũ là symlink lạ: {cu}")
        elif cu.exists():
            ly.append(f"đường cũ đã có thứ khác: {cu}")
    pid = tien_trinh_dang_dung([m for _, m in con_lai if not trong(m, CLAUDE)])
    if pid:
        ly.append("tiến trình đang dùng thư mục: " + ", ".join(map(str, pid[:8])))
    if ly:
        for x in ly:
            print(f"BỊ CHẶN: {x}", file=sys.stderr)
        return 1
    hong = lui(cu_repo, moi_repo, doi, lien, wts)
    hong += [str(cu) for cu, _ in doi if cu.is_symlink() or not cu.is_dir()]
    for d in [cu_repo, *(w for w in wts if w.is_dir())]:
        try:
            dau_vet(d)
        except RuntimeError as e:
            hong.append(f"{d} ({e})")
    print("HOÀN TÁC THIẾU: " + ", ".join(hong) if hong else f"ĐÃ HOÀN TÁC: {cu_repo}")
    return 1 if hong else 0


def in_ke_hoach(kiem_gh):
    print("trang_thai\tcu\tmoi\tworktree\tphien_claude\tchua_commit\tchua_day")
    dem, dich = {}, {}
    cac = [(r, ten_github(r)) for r in tim_repo()]
    hoi = {}
    if kiem_gh:
        ds = sorted({t for _, t in cac if t})
        with ThreadPoolExecutor(8) as ex:
            hoi = dict(zip(ds, ex.map(ten_hien_hanh, ds)))
    for r, ten in cac:
        if ten and kiem_gh:
            that = hoi[ten]
            if that and that != ten:
                print(f"LƯU Ý remote cũ: {r} trỏ {ten}, tên hiện hành {that}", file=sys.stderr)
                ten = that
            elif not that:
                print(f"LƯU Ý không hỏi được GitHub: {ten}", file=sys.stderr)
        if not ten:
            tt, moi, doi = "THIEU-REMOTE", "-", []
        else:
            try:
                moi, doi, _, _ = lap(r, ten)
                tt = "DUNG" if not doi else "CAN-DOI"
            except RuntimeError:
                tt, moi, doi = "LOI-GIT", ROOT / ten, []
            if moi in dich or (moi != r and moi.exists()):
                tt = "TRUNG-DICH"
            dich[moi] = r
        dem[tt] = dem.get(tt, 0) + 1
        nw = sum(1 for a, _ in doi if a != r and not trong(a, CLAUDE))
        nc = sum(1 for a, _ in doi if trong(a, CLAUDE))
        print(tt, r, moi, nw, nc, len(git(r, "status", "--porcelain").splitlines()),
              git(r, "rev-list", "--count", "--branches", "--not", "--remotes") or "?", sep="\t")
    print("Tổng: " + ", ".join(f"{k} {v}" for k, v in sorted(dem.items())), file=sys.stderr)
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--kiem-github", action="store_true")
    p.add_argument("--doi", metavar="DIR")
    p.add_argument("--ghi", action="store_true")
    p.add_argument("--da-ra", default="", metavar="LYDO")
    p.add_argument("--hoan-tac", metavar="NHATKY")
    a = p.parse_args()
    if a.ghi and not a.doi:
        p.error("--ghi chỉ dùng cùng --doi <đường dẫn>, mỗi lần một repo")
    if a.da_ra and len(a.da_ra.strip()) < 20:
        p.error("--da-ra cần lý do cụ thể (từ 20 ký tự)")
    if a.hoan_tac:
        return hoan_tac(a.hoan_tac)
    if not a.doi:
        return in_ke_hoach(a.kiem_github)
    repo = Path(os.path.abspath(os.path.expanduser(a.doi)))
    if repo.is_symlink() or not (repo / ".git").is_dir() or not trong(repo, ROOT):
        print(f"không phải repo chính dưới {ROOT}: {repo}", file=sys.stderr)
        return 2
    ten = ten_github(repo)
    if not ten:
        print("thiếu remote GitHub: tạo repo Private và đẩy lên trước khi dời", file=sys.stderr)
        return 1
    if a.kiem_github and (that := ten_hien_hanh(ten)) != ten:
        print(f"BỊ CHẶN: remote trỏ {ten}, GitHub trả {that or 'không đọc được'}: sửa remote trước", file=sys.stderr)
        return 1
    moi, doi, lien, _ = lap(repo, ten)
    if not doi:
        print(f"Đã đúng chỗ: {repo}")
        return 0
    for cu, m in doi:
        print(f"dời      {cu}\n      -> {m}")
    for cu, _ in lien:
        print(f"symlink  {cu}")
    for x in phien_con(repo):
        print(f"xem tay  phiên Claude của thư mục con: {x}")
    ly = chan(repo, doi, a.da_ra)
    for x in ly:
        print(f"BỊ CHẶN: {x}", file=sys.stderr)
    if ly:
        return 1
    if not a.ghi:
        print("Chạy thử đạt. Thêm --ghi để dời thật.")
        return 0
    return doi_that(repo, ten, a.da_ra)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except RuntimeError as e:
        print(f"BỊ CHẶN: {e}", file=sys.stderr)
        sys.exit(1)
