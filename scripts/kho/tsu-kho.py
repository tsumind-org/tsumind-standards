#!/usr/bin/env python3
"""tsu-kho - kho khoá ký, token, cấu hình ĐÃ MÃ HOÁ trên OneDrive (ADR-0060). KHÔNG BAO GIỜ in giá trị bí mật.

  tsu-kho cai-dat --goc <thư mục kho> --chu <age1...>   một lần mỗi máy: tạo khoá máy, khai người nhận khôi phục (khoá công khai của chủ dự án)
  tsu-kho them-may <tên> "<ssh-ed25519 ...>"            tin một máy khác (chỉ dùng khoá công khai lấy tại chỗ trên máy đó)
  tsu-kho tao <mục> [--ban-moi] -- <lệnh>               chạy lệnh tạo khoá, cất mọi tệp lệnh ghi vào thư mục $KHO_RA
  tsu-kho cat <mục> [--ban-moi] <tệp>...                cất tệp có sẵn (không xoá tệp gốc)
  tsu-kho cat <mục> [--ban-moi] --bien <TEN>            cất một token đọc từ stdin
  tsu-kho chay <mục> [--phien N] -- <lệnh>              chạy lệnh với tệp ở $KHO_VAO và biến trong tệp .env của mục
  tsu-kho liet-ke [<owner>[/<repo>]]                    tên mục, phiên bản, máy ghi, ngày
  tsu-kho kiem                                          mã 0 khi mọi mục còn chữ ký đúng, giải mã được, không có tệp lạ trong kho

<mục> = <owner>/<repo>/<loại>/<tên>, loại: ky-phat-hanh | ky-cap-nhat | token | cau-hinh | du-lieu
Tệp trong kho: <owner>/<repo>/<loại>/<repo>__<loại>__<tên>__v0001__<máy>__<UTC>.tar.age, kèm .sig
"""
import argparse
import datetime
import fcntl
import hashlib
import io
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

CH = Path.home() / ".config" / "tsumind-kho"
KHOA = CH / "may.key"
TIN = CH / "tin-cay.json"      # {"goc":, "may":, "chu": [age1...], "may_tin": {tên: khoá công khai}} - chỉ ở máy, không đọc từ OneDrive
THAY = CH / "da-thay.json"     # phiên bản cao nhất từng thấy của mỗi mục: chống kho bị lùi về bản cũ
SHM = Path("/dev/shm")
LOAI = ("ky-phat-hanh", "ky-cap-nhat", "token", "cau-hinh", "du-lieu")
TEN = r"[A-Za-z0-9](?:[A-Za-z0-9.-]{0,62}[A-Za-z0-9])?"
MAU = re.compile(rf"^(?P<repo>{TEN})__(?P<loai>{'|'.join(LOAI)})__(?P<ten>{TEN})__v(?P<v>\d{{4}})__(?P<may>{TEN})__(?P<luc>\d{{8}}T\d{{6}}Z)\.tar\.age$")
BIEN = re.compile(r"^[A-Z][A-Z0-9_]{1,63}$")
BIEN_CAM = re.compile(r"^(PATH|HOME|SHELL|ENV|IFS|BASH_.*|LD_.*|DYLD_.*|PYTHON.*|NODE_OPTIONS|NODE_PATH|PERL.*|RUBY.*|GIT_.*|JAVA_TOOL_OPTIONS|KHO_.*)$")
# Lệnh chỉ để xem nội dung. Đây là rào chống sơ ý, không phải ranh giới bảo mật.
LENH_XEM = {"cat", "less", "more", "head", "tail", "env", "printenv", "set", "export", "declare", "echo", "printf", "xxd", "od", "hexdump",
            "strings", "base64", "grep", "awk", "sed", "bat", "nl", "tac", "cp", "mv", "tee"}
NS = "tsu-kho"
TOI_DA = 50 * 1024 * 1024


class Loi(Exception):
    pass


def chay_lenh(lenh, vao=None):
    r = subprocess.run(lenh, input=vao, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode:
        dong = r.stderr.decode("utf-8", "replace").strip().splitlines()[-1:] or ["không rõ"]
        raise Loi(f"{Path(lenh[0]).name} trượt: {dong[0][:200]}")
    return r.stdout


def ghi_json(p, d):
    t = p.with_suffix(".tmp")
    t.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    os.chmod(t, 0o600)
    os.replace(t, p)


def doc_tin():
    try:
        d = json.loads(TIN.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise Loi("Máy này chưa cài kho: tsu-kho cai-dat --goc <thư mục> --chu <age1...>")
    if not Path(d["goc"]).is_dir():
        raise Loi(f"Không thấy thư mục kho {d['goc']} (OneDrive chưa chạy hoặc đã dời).")
    return d


def tach(muc):
    p = muc.split("/")
    if len(p) != 4 or p[2] not in LOAI or not all(re.fullmatch(TEN, x) and "__" not in x for x in p):
        raise Loi(f"Mục sai khuôn: {muc} (cần <owner>/<repo>/<{'|'.join(LOAI)}>/<tên>)")
    return p


def cac_ban(tin, muc):
    ow, repo, loai, ten = tach(muc)
    ra = []
    td = Path(tin["goc"]) / ow / repo / loai
    for f in td.iterdir() if td.is_dir() else []:
        m = MAU.match(f.name)
        if m and m["repo"] == repo and m["ten"] == ten and m["loai"] == loai:
            ra.append((int(m["v"]), f))
    return sorted(ra)


def doc_thay():
    return json.loads(THAY.read_text(encoding="utf-8")) if THAY.exists() else {}


def nho(muc, v):
    d = doc_thay()
    if d.get(muc, 0) < v:
        d[muc] = v
        ghi_json(THAY, d)


def chon(tin, muc, phien=None):
    ds = cac_ban(tin, muc)
    if not ds:
        raise Loi(f"Kho không có mục {muc}")
    v = phien or ds[-1][0]
    if not phien and v < doc_thay().get(muc, 0):
        raise Loi(f"{muc}: kho đang ở bản v{v:04d} nhưng máy này từng thấy v{doc_thay()[muc]:04d}. Chờ OneDrive đồng bộ, hoặc có người xoá bản mới.")
    cung = [f for x, f in ds if x == v]
    if len(cung) != 1:
        raise Loi(f"{muc}: có {len(cung)} tệp mang số v{v:04d}. Hai máy ghi cùng lúc, chủ dự án chọn bản giữ lại.")
    return v, cung[0]


def ten_ky(f, tin):
    """Nội dung được ký gồm cả đường dẫn trong kho, nên không đổi chỗ hay đổi tên tệp được."""
    return f.relative_to(tin["goc"]).as_posix()


def noi_dung_ky(duong, du):
    return f"{duong}\n{hashlib.sha256(du).hexdigest()}\n".encode()


def mo(tin, f):
    """Kiểm chữ ký của máy đã tin rồi mới giải mã. Trả tar rõ trong bộ nhớ."""
    may = MAU.match(f.name)["may"]
    khoa = tin["may_tin"].get(may)
    if not khoa:
        raise Loi(f"{f.name}: máy '{may}' chưa được tin (tsu-kho them-may)")
    du = f.read_bytes()
    with tempfile.TemporaryDirectory(dir=CH) as t:
        (Path(t) / "ds").write_text(f'{may} namespaces="{NS}" {khoa}\n')
        sig = f.with_name(f.name + ".sig")
        if not sig.is_file():
            raise Loi(f"{f.name}: thiếu chữ ký")
        shutil.copyfile(sig, Path(t) / "sig")
        try:
            chay_lenh(["ssh-keygen", "-Y", "verify", "-f", f"{t}/ds", "-I", may, "-n", NS, "-s", f"{t}/sig"], noi_dung_ky(ten_ky(f, tin), du))
        except Loi:
            raise Loi(f"{f.name}: chữ ký SAI, tệp có thể đã bị thay. Không dùng.")
    return chay_lenh(["age", "-d", "-i", str(KHOA)], du)


def dong_goi(tep):
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode="w", format=tarfile.PAX_FORMAT) as t:
        for ten, du in sorted(tep.items()):
            i = tarfile.TarInfo(ten)
            i.size, i.mode, i.mtime = len(du), 0o600, 0
            t.addfile(i, io.BytesIO(du))
    if b.tell() > TOI_DA:
        raise Loi("Mục lớn hơn 50 MB: kho này không dành cho dữ liệu lớn.")
    return b.getvalue()


def cat_vao(muc, tep, ban_moi):
    tin = doc_tin()
    ow, repo, loai, ten = tach(muc)
    if not tep:
        raise Loi("Không có tệp nào để cất.")
    if any(len(d) == 0 for d in tep.values()):
        raise Loi("Có tệp rỗng, không cất.")
    if ".env" in tep:
        doc_env(tep[".env"])
    with open(CH / ".khoa", "w") as kh:
        fcntl.flock(kh, fcntl.LOCK_EX)
        ds = cac_ban(tin, muc)
        if ds and not ban_moi:
            raise Loi(f"{muc} đã có v{ds[-1][0]:04d}. Thay khoá thì thêm --ban-moi (bản cũ vẫn được giữ).")
        cu = max(ds[-1][0] if ds else 0, doc_thay().get(muc, 0))
        if cu and not ds:
            raise Loi(f"{muc}: máy này từng thấy v{cu:04d} nhưng kho không còn. Chờ OneDrive đồng bộ hoặc khôi phục từ thùng rác OneDrive.")
        v = cu + 1
        luc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        td = Path(tin["goc"]) / ow / repo / loai
        f = td / f"{repo}__{loai}__{ten}__v{v:04d}__{tin['may']}__{luc}.tar.age"
        ro = dong_goi(tep)
        nn = [x for k in tin["chu"] + sorted(tin["may_tin"].values()) for x in ("-r", k)]
        du = chay_lenh(["age", *nn], ro)
        with tempfile.TemporaryDirectory(dir=CH) as t:
            (Path(t) / "nd").write_bytes(noi_dung_ky(ten_ky(f, tin), du))
            chay_lenh(["ssh-keygen", "-q", "-Y", "sign", "-f", str(KHOA), "-n", NS, f"{t}/nd"])
            sig = (Path(t) / "nd.sig").read_bytes()
        td.mkdir(parents=True, exist_ok=True)
        for p, d in ((f.with_name(f.name + ".sig"), sig), (f, du)):  # chữ ký trước, tệp chính sau cùng
            tam = p.with_name(".dang-ghi.tmp")
            with open(tam, "wb") as h:
                h.write(d)
                h.flush()
                os.fsync(h.fileno())
            os.replace(tam, p)
        if mo(tin, f) != ro:
            raise Loi("Đọc lại không khớp bản gốc: KHÔNG xoá tệp gốc, kiểm lại thư mục kho.")
        nho(muc, v)
    print(f"Đã cất {muc} v{v:04d}: {len(tep)} tệp, đọc lại khớp.")


def doc_env(du):
    ra = {}
    for d in du.decode("utf-8").splitlines():
        d = d.strip()
        if not d or d.startswith("#"):
            continue
        k, dau, g = d.removeprefix("export ").partition("=")
        k = k.strip()
        if not dau or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", k):
            raise Loi("Tệp .env có dòng sai khuôn KEY=VALUE.")
        if BIEN_CAM.match(k):
            raise Loi(f"Tệp .env có biến điều khiển tiến trình: {k}")
        g = g.strip()
        if len(g) > 1 and g[0] == g[-1] and g[0] in "'\"":
            g = g[1:-1]
        ra[k] = g
    return ra


class TamRam:
    """Thư mục tạm trong bộ nhớ (tmpfs), luôn xoá khi ra."""
    def __enter__(self):
        if chay_lenh(["stat", "-f", "-c", "%T", str(SHM)]).strip() != b"tmpfs":
            raise Loi("/dev/shm không phải bộ nhớ tạm - dừng, không ghi khoá ra ổ.")
        for s in (signal.SIGTERM, signal.SIGHUP):
            signal.signal(s, lambda n, _: sys.exit(128 + n))
        self.d = Path(tempfile.mkdtemp(prefix="tsu-kho.", dir=SHM))
        return self.d

    def __exit__(self, *_):
        subprocess.run(["chmod", "-R", "u+rwX", "--", str(self.d)], stderr=subprocess.DEVNULL)
        shutil.rmtree(self.d, ignore_errors=True)
        if self.d.exists():
            print(f"CHƯA DỌN HẾT khoá đã giải mã: xoá tay {self.d}", file=sys.stderr)


def kiem_lenh(lenh):
    if not lenh:
        raise Loi("Thiếu lệnh sau dấu --")
    if Path(lenh[0]).name in LENH_XEM:
        raise Loi(f"'{lenh[0]}' chỉ để xem hoặc chép nội dung. Chạy thẳng công cụ ký hoặc triển khai.")


def tao(muc, lenh, ban_moi):
    tin = doc_tin()
    tach(muc)
    kiem_lenh(lenh)
    if cac_ban(tin, muc) and not ban_moi:
        raise Loi(f"{muc} đã có trong kho. Dùng lại khoá đó bằng 'chay'; thật sự thay khoá thì thêm --ban-moi.")
    with TamRam() as d:
        r = subprocess.run(lenh, env={**os.environ, "KHO_RA": str(d)})
        if r.returncode:
            raise Loi(f"Lệnh tạo khoá trượt, mã {r.returncode}. Không cất gì.")
        cat_vao(muc, gom(d), ban_moi)


def gom(d):
    ra = {}
    for f in sorted(Path(d).rglob("*")):
        if f.is_symlink() or not (f.is_file() or f.is_dir()):
            raise Loi(f"Không cất liên kết hay tệp đặc biệt: {f.name}")
        if f.is_file():
            ra[f.relative_to(d).as_posix()] = f.read_bytes()
    return ra


def cat(muc, tep, bien, ban_moi):
    if bien:
        if tep or not BIEN.match(bien) or BIEN_CAM.match(bien):
            raise Loi("--bien nhận một tên biến dạng TEN_TOKEN, không đi kèm tệp.")
        if sys.stdin.isatty():
            import getpass
            g = getpass.getpass("Dán giá trị (không hiện): ")
        else:
            g = sys.stdin.read()
        g = g.strip()
        if not g or "\n" in g:
            raise Loi("Giá trị rỗng hoặc có nhiều dòng.")
        return cat_vao(muc, {".env": f"{bien}={g}\n".encode()}, ban_moi)
    ra = {}
    for t in tep:
        p = Path(t)
        if p.is_symlink() or not p.is_file():
            raise Loi(f"Không phải tệp thường: {t}")
        if p.name in ra:
            raise Loi(f"Hai tệp trùng tên: {p.name}")
        ra[p.name] = p.read_bytes()
    cat_vao(muc, ra, ban_moi)


def chay(muc, lenh, phien):
    kiem_lenh(lenh)
    tin = doc_tin()
    v, f = chon(tin, muc, phien)
    ro = mo(tin, f)
    with TamRam() as d:
        with tarfile.open(fileobj=io.BytesIO(ro)) as t:
            t.extractall(d, filter="data")
        env = {**os.environ, "KHO_VAO": str(d)}
        if (d / ".env").is_file():
            env.update(doc_env((d / ".env").read_bytes()))
        nho(muc, v)
        CH.joinpath("nhat-ky.tsv").open("a").write(f"{datetime.datetime.now().astimezone().isoformat(timespec='seconds')}\tchay\t{muc}\tv{v:04d}\t{Path(lenh[0]).name}\n")
        r = subprocess.run(lenh, env=env)
    return r.returncode if r.returncode >= 0 else 128 - r.returncode


def moi_muc(tin):
    """(mục, {phiên: [tệp]}), và danh sách tệp lạ."""
    goc, muc, la = Path(tin["goc"]), {}, []
    for f in sorted(goc.rglob("*")):
        if f.is_dir() or f.name.lower() in ("desktop.ini", "doc-truoc.txt"):
            continue
        p = f.relative_to(goc).parts
        ten = f.name.removesuffix(".sig")
        m = MAU.match(ten)
        if len(p) != 4 or not m or m["repo"] != p[1] or m["loai"] != p[2] or (ten != f.name and not f.with_name(ten).exists()):
            la.append("/".join(p))
        elif ten == f.name:
            muc.setdefault(f"{p[0]}/{p[1]}/{p[2]}/{m['ten']}", []).append((int(m["v"]), f))
    return muc, la


def liet_ke(loc):
    tin = doc_tin()
    muc, _ = moi_muc(tin)
    for k, ds in sorted(muc.items()):
        if loc and not (k + "/").startswith(loc.rstrip("/") + "/"):
            continue
        v, f = max(ds)
        m = MAU.match(f.name)
        print(f"{k}\tv{v:04d}\t{m['may']}\t{m['luc'][:8]}\t{len(ds)} bản")


def kiem():
    tin = doc_tin()
    muc, la = moi_muc(tin)
    loi = [f"tệp lạ trong kho (không mã hoá hoặc sai tên): {x}" for x in la]
    for k in sorted(set(muc) | set(doc_thay())):
        try:
            v, f = chon(tin, k)
            mo(tin, f)
            nho(k, v)
        except Loi as e:
            loi.append(str(e))
    for x in loi:
        print(f"LỖI  {x}")
    print(f"tsu-kho: {len(muc)} mục, {len(loi)} lỗi. Chỉ kiểm bản trong thư mục trên máy này; biểu tượng OneDrive cho biết đã tải lên chưa.")
    return 1 if loi else 0


def cai_dat(goc, chu):
    for c in ("age", "ssh-keygen"):
        if not shutil.which(c):
            raise Loi(f"Thiếu {c}")
    if not re.fullmatch(r"age1[a-z0-9]{58}", chu):
        raise Loi("--chu phải là khoá CÔNG KHAI age1... của chủ dự án")
    goc = Path(goc)
    if not goc.is_absolute() or not goc.parent.is_dir():
        raise Loi("--goc phải là đường dẫn đầy đủ, thư mục cha đã có")
    CH.mkdir(parents=True, exist_ok=True)
    os.chmod(CH, 0o700)
    if TIN.exists():
        tin = json.loads(TIN.read_text(encoding="utf-8"))
        if tin["goc"] != str(goc) or tin["chu"] != [chu]:
            raise Loi(f"Máy đã cài với kho hoặc khoá chủ khác; muốn đổi thì chủ dự án sửa {TIN}")
        print("Đã cài, giữ nguyên.")
    else:
        try:
            may = subprocess.run(["git", "config", "--global", "tsumind.may"], stdout=subprocess.PIPE, text=True).stdout.strip()
        except OSError:
            may = ""
        may = re.sub(r"[^A-Za-z0-9]+", "-", may or socket.gethostname()).strip("-")
        if not KHOA.exists():
            chay_lenh(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", f"tsu-kho {may}", "-f", str(KHOA)])
        goc.mkdir(exist_ok=True)
        ghi_json(TIN, {"goc": str(goc), "may": may, "chu": [chu], "may_tin": {may: khoa_cong_khai()}})
        print(f"Đã cài kho cho máy {may}.")
    print(f"Khoá công khai của máy này (để máy khác chạy them-may): {khoa_cong_khai()}")


def khoa_cong_khai():
    return " ".join(KHOA.with_name("may.key.pub").read_text().split()[:2])


def them_may(ten, khoa):
    tin = doc_tin()
    khoa = " ".join(khoa.split()[:2])
    if not re.fullmatch(TEN, ten) or not re.fullmatch(r"ssh-ed25519 [A-Za-z0-9+/=]{68}", khoa):
        raise Loi("Tên máy hoặc khoá công khai sai khuôn (cần ssh-ed25519).")
    if tin["may_tin"].get(ten, khoa) != khoa:
        raise Loi(f"Máy {ten} đã có khoá khác. Thay khoá máy là việc của chủ dự án.")
    tin["may_tin"][ten] = khoa
    ghi_json(TIN, tin)
    print(f"Đã tin máy {ten}. Mục cất trước đó thì máy {ten} chưa mở được: cất lại bằng --ban-moi khi cần.")


def main(a):
    os.umask(0o077)
    lenh = []
    if "--" in a:
        i = a.index("--")
        a, lenh = a[:i], a[i + 1:]
    p = argparse.ArgumentParser(prog="tsu-kho", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="l", required=True)
    x = s.add_parser("cai-dat"); x.add_argument("--goc", required=True); x.add_argument("--chu", required=True)
    x = s.add_parser("them-may"); x.add_argument("ten"); x.add_argument("khoa")
    x = s.add_parser("tao"); x.add_argument("muc"); x.add_argument("--ban-moi", action="store_true")
    x = s.add_parser("cat"); x.add_argument("muc"); x.add_argument("tep", nargs="*"); x.add_argument("--bien"); x.add_argument("--ban-moi", action="store_true")
    x = s.add_parser("chay"); x.add_argument("muc"); x.add_argument("--phien", type=int)
    x = s.add_parser("liet-ke"); x.add_argument("loc", nargs="?", default="")
    s.add_parser("kiem")
    n = p.parse_args(a)
    try:
        if lenh and n.l not in ("tao", "chay"):
            raise Loi("Lệnh này không nhận phần sau --")
        return {"cai-dat": lambda: cai_dat(n.goc, n.chu), "them-may": lambda: them_may(n.ten, n.khoa),
                "tao": lambda: tao(n.muc, lenh, n.ban_moi), "cat": lambda: cat(n.muc, n.tep, n.bien, n.ban_moi),
                "chay": lambda: chay(n.muc, lenh, n.phien), "liet-ke": lambda: liet_ke(n.loc), "kiem": kiem}[n.l]() or 0
    except (Loi, OSError, UnicodeDecodeError, tarfile.TarError) as e:
        print(f"tsu-kho: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
