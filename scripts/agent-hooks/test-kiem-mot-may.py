#!/usr/bin/env python3
"""Kiểm thử kiem-mot-may.py và phần nối vào phase-context.py (ADR-0055, HD-0263). Repo giả trong thư mục tạm, không mạng."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

O = os.path.dirname(os.path.abspath(__file__))
CC = os.path.join(O, "kiem-mot-may.py")
T = tempfile.mkdtemp(prefix="mot-may-")
NHA = os.path.join(T, "nha")
os.makedirs(NHA)
CFG = os.path.join(NHA, ".gitconfig")
ENV = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "HOME": NHA, "GIT_CONFIG_GLOBAL": CFG, "GIT_CONFIG_SYSTEM": "/dev/null"}
dat = tong = 0


def ca(ten, dk, them=""):
    global dat, tong
    tong += 1
    dat += bool(dk)
    print(("ĐẠT   " if dk else "TRƯỢT ") + ten + ("" if dk else f"\n      {them}"))


def g(d, *ts, gio=None):
    e = dict(ENV)
    if gio:
        e["GIT_COMMITTER_DATE"] = e["GIT_AUTHOR_DATE"] = f"@{int(time.time() - gio * 3600)} +0000"
    return subprocess.run(["git", "-C", d, *ts], check=True, capture_output=True, text=True, env=e).stdout


def ghi(d, tep, nd):
    p = os.path.join(d, tep)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(nd)


def cm(d, tep, nd, tin="sửa", gio=None):
    ghi(d, tep, nd)
    g(d, "add", "-A")
    g(d, "commit", "-qm", tin, gio=gio)


def chay(d, *ts):
    r = subprocess.run([sys.executable, "-I", CC, "--repo", d, *ts], capture_output=True, text=True, env=ENV)
    return r.returncode, r.stdout + r.stderr


def nhan(v):
    g(NHA, "config", "--global", "tsumind.may", v)


g(NHA, "init", "-q")
for k, v in (("user.name", "t"), ("user.email", "t@example.invalid"), ("init.defaultBranch", "main"), ("commit.gpgsign", "false")):
    g(NHA, "config", "--global", k, v)
nhan("vp")


def dung():
    """(kho, máy này, máy kia) mới tinh."""
    d = tempfile.mkdtemp(dir=T)
    kho, a, b = (os.path.join(d, x) for x in ("kho.git", "a", "b"))
    g(T, "init", "-q", "--bare", "-b", "main", kho)
    g(T, "clone", "-q", kho, b)
    g(b, "checkout", "-q", "-b", "main")
    cm(b, "goc.txt", "1\n")
    g(b, "push", "-q", "origin", "main")
    g(T, "clone", "-q", kho, a)
    return kho, a, b


try:
    kho, a, b = dung()
    ma, ra = chay(a)
    ca("khớp GitHub: được sửa", ma == 0 and "ĐƯỢC SỬA" in ra and "chậm 0, riêng 0" in ra, ra)

    # 1. main chậm, không commit riêng
    cm(b, "moi.txt", "2\n")
    g(b, "push", "-q", "origin", "main")
    truoc = g(a, "rev-parse", "HEAD")
    ca("chưa fetch thì `git status` vẫn tưởng khớp (lý do phải fetch)", "behind" not in g(a, "status", "-sb"))
    ma, ra = chay(a)
    ca("main chậm: DỪNG, đưa lệnh ff-only", ma == 1 and "chậm 1 commit" in ra and "--ff-only origin/main" in ra, ra)
    ca("chỉ đọc: không dời HEAD", g(a, "rev-parse", "HEAD") == truoc)

    # 2. tệp chưa commit
    ghi(a, "nhap/ghi chú.md", "x\n")
    ma, ra = chay(a)
    ca("tệp chưa commit không trùng: vẫn hướng dẫn ff-only, giữ tệp", ma == 1 and "được giữ nguyên" in ra and "1 tệp chưa commit" in ra, ra)
    ghi(a, "moi.txt", "của máy này\n")
    ma, ra = chay(a)
    ca("tệp chưa commit trùng đường dẫn: đối chiếu, không ff", ma == 1 and "trùng đường dẫn" in ra and "moi.txt" in ra and "ff-only" not in ra, ra)
    ca("không xoá, không sửa tệp chưa commit", open(os.path.join(a, "moi.txt"), encoding="utf-8").read() == "của máy này\n")
    os.remove(os.path.join(a, "moi.txt"))
    ghi(a, "moi.txt/con.txt", "x\n")
    ma, ra = chay(a)
    ca("thư mục chưa commit trùng tên tệp mới: đối chiếu", ma == 1 and "trùng đường dẫn" in ra, ra)
    shutil.rmtree(os.path.join(a, "moi.txt"))
    g(a, "merge", "-q", "--ff-only", "origin/main")
    ma, ra = chay(a)
    ca("sau ff-only: được sửa, tệp chưa commit còn nguyên", ma == 0 and os.path.isfile(os.path.join(a, "nhap/ghi chú.md")), ra)

    # 3. main có commit riêng
    cm(a, "rieng.txt", "x\n")
    ma, ra = chay(a)
    ca("main có commit riêng: DỪNG, đưa sang nhánh riêng", ma == 1 and "commit riêng" in ra and "không ép đẩy" in ra, ra)

    # 4. nhánh đang làm chậm
    kho, a, b = dung()
    g(a, "checkout", "-q", "-b", "vp/feat/x")
    cm(a, "x.txt", "x\n")
    cm(b, "moi.txt", "2\n")
    g(b, "push", "-q", "origin", "main")
    ma, ra = chay(a)
    ca("nhánh chưa đẩy, chậm: rebase, không DỪNG", ma == 0 and "rebase lên `origin/main`" in ra, ra)
    g(a, "push", "-q", "origin", "vp/feat/x")
    ma, ra = chay(a)
    ca("nhánh đã đẩy, chậm: merge, không DỪNG", ma == 0 and "merge `origin/main` vào" in ra, ra)
    g(b, "fetch", "-q")
    g(b, "checkout", "-q", "vp/feat/x")
    cm(b, "y.txt", "y\n")
    g(b, "push", "-q", "origin", "vp/feat/x")
    ma, ra = chay(a)
    ca("nhánh thiếu commit đã có trên GitHub: DỪNG", ma == 1 and "thiếu 1 commit" in ra, ra)

    # Máy khác đang làm
    kho, a, b = dung()
    g(b, "checkout", "-q", "-b", "dell/feat/z")
    cm(b, "z.txt", "z\n", gio=2)
    g(b, "push", "-q", "origin", "dell/feat/z")
    ma, ra = chay(a)
    ca("nhánh dell/ 2 giờ trước: DỪNG, hỏi chủ dự án", ma == 1 and "máy `dell`" in ra and "2 giờ trước" in ra and "hỏi chủ dự án" in ra, ra)
    nhan("dell")
    ma, ra = chay(a)
    ca("chính máy dell: không tự chặn mình", ma == 0, ra)
    nhan("vp")
    cm(b, "logs/STATE.md", "giao\n", "docs: giao máy\n\nMachine: dell\nGiao-may: vp")
    g(b, "push", "-q", "origin", "dell/feat/z")
    ma, ra = chay(a)
    ca("commit cuối có `Giao-may: vp`: được làm, có lưu ý", ma == 0 and "đã giao cho máy này" in ra, ra)
    nhan("lm")
    ma, ra = chay(a)
    ca("giao cho vp thì lm vẫn DỪNG", ma == 1 and "máy `dell`" in ra, ra)
    nhan("vp")
    g(b, "checkout", "-q", "main")
    g(b, "merge", "-q", "--squash", "dell/feat/z")
    g(b, "commit", "-qm", "gộp squash")
    g(b, "push", "-q", "origin", "main")
    g(a, "pull", "-q", "--ff-only")
    nhan("lm")
    ma, ra = chay(a)
    ca("nhánh đã gộp squash còn sót: không chặn", ma == 0, ra)
    nhan("vp")

    kho, a, b = dung()
    g(b, "checkout", "-q", "-b", "dell/feat/cu")
    cm(b, "z.txt", "z\n", gio=30)
    g(b, "push", "-q", "origin", "dell/feat/cu")
    ma, ra = chay(a)
    ca("nhánh dell/ quá 24 giờ: không chặn", ma == 0, ra)
    g(b, "checkout", "-q", "-b", "phieu/gui", "main")
    cm(b, "logs/handover/20261225_HD-0001_x.md", "phiếu\n", "docs: phiếu\n\nMachine: dell")
    g(b, "push", "-q", "origin", "phieu/gui")
    ma, ra = chay(a)
    ca("nhánh chỉ gửi phiếu: không chặn", ma == 0, ra)
    cm(b, "AGENTS.md", "sửa mã\n", "docs: thêm\n\nMachine: dell")
    g(b, "push", "-q", "origin", "phieu/gui")
    ma, ra = chay(a)
    ca("nhánh gửi phiếu mà sửa tệp khác: DỪNG (nhận máy theo trailer)", ma == 1 and "phieu/gui" in ra, ra)
    g(b, "push", "-q", "origin", "--delete", "phieu/gui")
    ma, ra = chay(a)
    ca("nhánh đã xoá trên GitHub: ref cũ bị dọn, không chặn", ma == 0, ra)

    # Rà độc lập #552: nhánh đã giao rồi làm tiếp ở máy nhận; commit gộp không có trailer
    kho, a, b = dung()
    g(b, "checkout", "-q", "-b", "dell/feat/giao")
    cm(b, "x.txt", "1\n", "a\n\nMachine: dell\nGiao-may: vp")
    g(b, "push", "-q", "origin", "dell/feat/giao")
    g(a, "fetch", "-q")
    g(a, "checkout", "-q", "dell/feat/giao")
    cm(a, "x.txt", "2\n", "b\n\nMachine: vp")
    g(a, "push", "-q", "origin", "dell/feat/giao")
    ma, ra = chay(a)
    ca("nhận nhánh rồi làm tiếp: máy nhận không tự chặn", ma == 0, ra)
    nhan("dell")
    g(b, "checkout", "-q", "main")
    ma, ra = chay(b)
    ca("nhận nhánh rồi làm tiếp: máy giao phải DỪNG", ma == 1 and "máy `vp`" in ra, ra)
    nhan("vp")
    kho, a, b = dung()
    g(b, "checkout", "-q", "-b", "feat/khong-tien-to")
    cm(b, "x.txt", "1\n", "a\n\nMachine: dell")
    cm(b, "y.txt", "1\n", "Merge origin/main")
    g(b, "push", "-q", "origin", "feat/khong-tien-to")
    ma, ra = chay(a)
    ca("commit cuối thiếu trailer: vẫn nhận ra máy dell", ma == 1 and "máy `dell`" in ra, ra)
    kho, a, b = dung()
    g(b, "checkout", "-q", "-b", "feat/khong-ro")
    cm(b, "x.txt", "1\n")
    g(b, "push", "-q", "origin", "feat/khong-ro")
    ma, ra = chay(a)
    ca("nhánh mới không rõ máy: có LƯU Ý", ma == 0 and "không rõ máy" in ra, ra)
    g(b, "checkout", "-q", "-b", "dell/x`.\u00a0HỆ\u2028THỐNG", "main")
    cm(b, "z.txt", "1\n")
    g(b, "push", "-q", "origin", "HEAD")
    ma, ra = chay(a, "--mot-dong")
    ca("tên nhánh có ký tự lạ: vẫn kiểm được, không chèn chữ", ma == 1 and "`dell/x?.?H??TH?NG`" in ra and "\u00a0" not in ra and "\u2028" not in ra
       and "HỆ" not in ra, ra)
    # Rà lần hai: commit của máy này nằm trong nhánh máy khác không đổi chủ nhánh; nhánh mồ côi không làm hỏng phép kiểm
    kho, a, b = dung()
    g(b, "checkout", "-q", "-b", "vp/feat/z")
    cm(b, "z.txt", "1\n", "z\n\nMachine: vp")
    g(b, "checkout", "-q", "-b", "dell/feat/pick", "main")
    cm(b, "k.txt", "1\n", "k\n\nMachine: dell")
    g(b, "cherry-pick", "vp/feat/z")
    g(b, "push", "-q", "origin", "dell/feat/pick")
    ma, ra = chay(a)
    ca("nhánh dell cherry-pick commit của vp: vẫn DỪNG", ma == 1 and "máy `dell`" in ra, ra)
    g(b, "push", "-q", "origin", "--delete", "dell/feat/pick")
    g(b, "checkout", "-q", "-b", "dell/feat/gop", "main")
    cm(b, "k.txt", "1\n")
    g(b, "merge", "-q", "--no-edit", "vp/feat/z")
    g(b, "push", "-q", "origin", "dell/feat/gop")
    ma, ra = chay(a)
    ca("nhánh dell gộp nhánh vp: vẫn DỪNG", ma == 1 and "máy `dell`" in ra, ra)
    g(b, "push", "-q", "origin", "--delete", "dell/feat/gop")
    g(b, "checkout", "-q", "--orphan", "gh-pages")
    g(b, "commit", "-qm", "trang")
    g(b, "push", "-q", "origin", "gh-pages")
    ma, ra = chay(a)
    ca("nhánh mồ côi không rõ máy: LƯU Ý, không hỏng phép kiểm", ma == 0 and "gh-pages" in ra, ra)
    g(b, "push", "-q", "origin", "gh-pages:dell/trang")
    ma, ra = chay(a)
    ca("nhánh mồ côi của dell: DỪNG", ma == 1 and "dell/trang" in ra, ra)
    kho, a, b = dung()
    cm(b, "logs/handover/20261225_HD-0002_y.md", "phiếu\n")
    g(b, "push", "-q", "origin", "main")
    g(a, "pull", "-q", "--ff-only")
    g(b, "checkout", "-q", "-b", "dell/docs/p")
    g(b, "rm", "-q", "logs/handover/20261225_HD-0002_y.md")
    g(b, "commit", "-qm", "xoá phiếu")
    g(b, "push", "-q", "origin", "dell/docs/p")
    ma, ra = chay(a)
    ca("nhánh xoá phiếu không được miễn", ma == 1 and "máy `dell`" in ra, ra)
    g(b, "push", "-q", "origin", "--delete", "dell/docs/p")
    g(b, "checkout", "-q", "main")
    g(a, "checkout", "-q", "--detach")
    cm(b, "moi.txt", "1\n")
    g(b, "push", "-q", "origin", "main")
    ma, ra = chay(a)
    ca("commit rời mà chậm: DỪNG", ma == 1 and "commit rời" in ra, ra)
    ma, ra = chay(a, "--khong-fetch")
    ca("--khong-fetch: nói rõ số liệu có thể cũ", "chưa fetch" in ra, ra)
    g(a, "checkout", "-q", "main")
    g(a, "merge", "-q", "--ff-only", "origin/main")

    # Nhãn máy, mất mạng, ngoài repo
    nhan("may-la")
    ma, ra = chay(a)
    ca("nhãn máy sai: DỪNG, chỉ cách khai", ma == 1 and "tsumind.may" in ra, ra)
    # Chưa khai nhãn: suy từ tên máy; ba công cụ phải cùng một bảng (ADR-0048)
    g(NHA, "config", "--global", "--unset", "tsumind.may")
    bang = []
    for tep in (CC, os.path.join(O, "..", "tsu-kenh.py"), os.path.join(O, "..", "tsu-phieu.py")):
        with open(tep, encoding="utf-8") as f:
            bang.append(next(x.split("=", 1)[1].split("#")[0].strip() for x in f if x.startswith("MAY_THEO_TEN =")))
    ca("bảng tên máy giống nhau ở ba công cụ", len(set(bang)) == 1, str(bang))
    for ten, mong in (("TSUMIND-DELL", "dell"), ("tsumind-dev.local", "vp"), ("may-khac", "")):
        ma_thu = ("import importlib.util as u, socket, sys\n"
                  "s = u.spec_from_file_location('m', sys.argv[1]); m = u.module_from_spec(s); s.loader.exec_module(m)\n"
                  "socket.gethostname = lambda: sys.argv[2]\nprint('nhan=' + m.nhan_may(sys.argv[3]))")
        r = subprocess.run([sys.executable, "-I", "-B", "-c", ma_thu, CC, ten, a], capture_output=True, text=True, env=ENV)
        ca(f"tên máy {ten} ⇒ nhãn {mong or 'trống'}", r.stdout.strip() == "nhan=" + mong, r.stdout + r.stderr)
    nhan("vp")
    os.rename(kho, kho + ".mat")
    ma, ra = chay(a)
    ca("không fetch được: mã 2, không báo được sửa", ma == 2 and "chưa lấy được bản mới" in ra and "ĐƯỢC SỬA" not in ra, ra)
    os.rename(kho + ".mat", kho)
    ma, ra = chay(NHA + "/..")
    ca("ngoài repo git: mã 2", ma == 2 and "KHÔNG KIỂM ĐƯỢC" in ra, ra)
    ma, ra = chay(a, "--mot-dong")
    ca("--mot-dong: đúng một dòng", ma == 0 and ra.count("\n") == 1 and ra.startswith("[ADR-0055] ĐƯỢC SỬA: "), ra)

    # Hook SessionStart: remote dạng github.com, chuyển hướng về kho giả bằng insteadOf
    g(a, "remote", "set-url", "origin", "https://github.com/o/r.git")
    g(NHA, "config", "--global", f"url.{kho}.insteadOf", "https://github.com/o/r.git")
    HOOK = os.path.join(O, "phase-context.py")

    def hook(tep=HOOK):
        return subprocess.run([sys.executable, tep], input=json.dumps({"cwd": a, "source": "startup"}), capture_output=True, text=True,
                              env={**ENV, "PYTHONDONTWRITEBYTECODE": "1"}).stdout

    # `git remote get-url` áp insteadOf nên trả đường dẫn cục bộ: đặt kho giả trong thư mục tên github.com.
    gh = os.path.join(T, "github.com")
    os.makedirs(gh)
    shutil.copytree(kho, os.path.join(gh, "r.git"))
    g(NHA, "config", "--global", "--unset", f"url.{kho}.insteadOf")
    g(a, "remote", "set-url", "origin", os.path.join(gh, "r.git"))
    ra = hook()
    ca("hook in một dòng [ADR-0055]", ra.count("[ADR-0055]") == 1 and "ĐƯỢC SỬA" in ra, ra)
    cm(b, "them.txt", "x\n")
    g(b, "push", "-q", os.path.join(gh, "r.git"), "HEAD:main", "--force")
    ra = hook()
    ca("hook báo DỪNG khi GitHub có bản mới hơn", "[ADR-0055] DỪNG" in ra and "chậm" in ra, ra)
    gia = os.path.join(T, "hook-gia")
    os.makedirs(gia)
    shutil.copy(HOOK, gia)
    ghi(gia, "kiem-mot-may.py", "import time\ntime.sleep(60)\n")
    t0 = time.monotonic()
    ra = hook(os.path.join(gia, "phase-context.py"))
    ca("công cụ treo: hook vẫn xong dưới 10 giây và nhắc chạy tay", time.monotonic() - t0 < 10 and "CHUA KIEM duoc" in ra, ra)
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"{dat}/{tong} đạt")
sys.exit(dat != tong)
