#!/usr/bin/env python3
"""tsu-kv - cổng DUY NHẤT để agent dùng kho bí mật Bitwarden Secrets Manager (ADR-0007). KHÔNG BAO GIỜ in giá trị bí mật.

  tsu-kv [--tai-khoan may-agent-doc|may-agent-ghi|may-ubnd|may-khoi-phuc] <lệnh>
    kiem                         đăng nhập thử: in tên + id project đọc được
    liet-ke [--bo <bo>]          tên bí mật, bó, biến, project, ghi chú, độ dài - không giá trị
    xac-minh [<bo>...]           gọi API chỉ đọc của nền tảng xem token còn sống, so hạn thật với ghi chú và sổ hạn; mã 3 khi có bó
                                 bị từ chối, lệch, thiếu biến, hoặc bó gọi đích danh mà không kiểm được (ADR-0058), mã 1 khi không kiểm được kho - không giá trị
    chay <bo> [<bo>...] -- <lệnh>   tiêm biến của bó vào môi trường lệnh con (không ghi đĩa) - cách ưu tiên
    chay <bo> --tep <BIEN> -- <lệnh>   cho công cụ chỉ đọc được tệp: ghi tệp KEY=VALUE (nháy kiểu shell) 600 trên tmpfs, đường dẫn nằm ở
                                 biến <BIEN>, tự xoá khi lệnh xong
    nap <bo> [--luu <tệp>] [--ghi-de]   ghi tệp KEY=VALUE 600 nguyên tử (mặc định ~/.config/tsumind/<bo>.env), giữ biến khác trong tệp
    so-sanh <bo> <tệp>           khớp/khác/thiếu từng biến giữa kho và tệp - không giá trị
    ghi <bo> <BIEN> [--tu-tep <tệp>] --ghi-chu "<quyền>; han=YYYY-MM-DD|khong" [--ghi-de]
                                 tạo hoặc cập nhật MỘT bí mật ở project tsumind-ghi (chỉ may-agent-ghi, ADR-0007 mục 3 điểm 10). Giá trị
                                 từ stdin hoặc từ biến cùng tên trong tệp; ghi xong đọc lại đối chiếu. Không có lệnh xoá
    khoi-phuc-khoa --fd N --viec <việc> --ly-do "..."   CHỈ tsu-kho gọi (ADR-0073): đưa khoá khôi phục qua ống N, ghi nhật ký trước khi lấy.
                                 Tài khoản may-khoi-phuc chỉ dùng được lệnh này, `kiem` và `dat-khoa`
    dat-khoa <tai-khoan>         (CHỦ DỰ ÁN, terminal riêng) nhập access token ẩn ⇒ ~/.config/tsumind/bws-<tai-khoan>.env 600
    tao-tep-nhap --ra <tệp.json> <bo>=<project> [...] [--ghi-de]
                                 tạo tệp JSON cho Secrets Manager › Settings › Import data từ tệp `.env` máy (600, không mạng,
                                 không in giá trị); project: tsumind-doc | tsumind-ghi | ubnd-ha-tang
    xoa-tep-nhap <tệp.json>      ghi đè bằng số 0 + xoá tệp nhập - chạy NGAY khi chủ dự án báo đã nhập xong

Bó = tệp ADR-0003 không đuôi (`cloudflare-tsumind-chi-doc`); bí mật trong kho tên `<BO>__<BIEN>` (BO viết hoa, `-` thành `_`).
Biến môi trường: TSU_KV_TAI_KHOAN (mặc định may-agent-doc), TSU_KV_BWS (đường dẫn bws), TSU_KV_HOME (thư mục gốc thay ~ - chỉ cho test).
"""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import fcntl
import getpass
import hmac
import http.client
import json
import os
import re
import shutil
import signal
import stat
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HOME = os.environ.get("TSU_KV_HOME") or os.path.expanduser("~")
CFG_DIR = os.path.join(HOME, ".config", "tsumind")
BWS_CFG = os.path.join(CFG_DIR, "bws", "config")
LOG = os.path.join(HOME, ".local", "state", "tsumind", "kv-nhat-ky.tsv")
TRANG_THAI = os.path.join(HOME, ".local", "state", "tsumind", "kv-trang-thai.json")  # hook đầu phiên đọc tệp này, không gọi mạng (LM-134)
TAI_KHOAN = ("may-agent-doc", "may-agent-ghi", "may-ubnd", "may-khoi-phuc")
# ADR-0073: ngăn riêng chỉ chứa khoá khôi phục của kho tsu-kho. Tài khoản này không dùng được với lệnh nào đưa giá trị ra ngoài ống.
TK_KHOI_PHUC, PJ_KHOI_PHUC, BM_KHOI_PHUC = "may-khoi-phuc", "tsumind-khoi-phuc", "KHOI_PHUC__AGE_SECRET_KEY"
SERVER = "https://vault.bitwarden.com"  # ADR-0007 mục 3.1: vùng US
BIEN_RE = re.compile(r"^[A-Z_][A-Z0-9_]*$")
BO_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DUMP = {"printenv", "env", "set", "export", "declare", "compgen", "typeset"}
# Tài khoản máy của tổ chức Bitwarden KHÁCH (ADR-0007 mục 3 điểm 9, phiếu XD-0012): tài khoản -> repo GitHub được dùng. Cô lập thật nằm
# ở tổ chức riêng (token TsuMIND không đọc được kho khách và ngược lại); luật repo ở đây chặn dùng nhầm/chéo dự án + để lại nhật ký.
KHACH = {  # khách -> tài khoản máy, project trong tổ chức riêng, tiền tố bó, repo GitHub được dùng (một nguồn sự thật)
    "ubnd": {"tai_khoan": "may-ubnd", "project": "ubnd-ha-tang", "tien_to": "ubnd-", "repos": ("xanuicam/ubnd",)},
}
TK_KHACH = {k["tai_khoan"]: k["repos"] for k in KHACH.values()}
PJ_KHACH = {k["project"]: k["tien_to"] for k in KHACH.values()}
TK_GHI, PJ_GHI = "may-agent-ghi", "tsumind-ghi"  # ADR-0007 mục 3 điểm 10: một tài khoản, một project được ghi
# Chỉ nhận tên biến dạng token: chặn luôn biến điều khiển tiến trình (BASH_ENV, PATH...) và biến đổi đích gọi (*_BASE_URL, *_PROXY).
BIEN_GHI = re.compile(r"[A-Z][A-Z0-9_]*_(API_KEY|TOKEN|SECRET|ACCOUNT_ID|PROJECT_ID|DATABASE_URL)")
# Khoá ký, khoá sao lưu, khách: mục 3 điểm 5. Khớp theo từng đoạn tên để AGE không chặn nhầm STORAGE.
CAM_GHI = re.compile(r"(^|_)(SIGN|SIGNING|SIGNER|CODESIGN|KEYSTORE|PASSPHRASE|MINISIGN|RESTIC|AGE|UPDATER|GPG|PGP|PFX|P12|JKS|UBND|WEDDING_SUMY)(_|$)|PRIVATE_KEY")
KHOA_RIENG = re.compile(r"PRIVATE KEY|AGE-SECRET-KEY-|LS0tLS1CRUdJTi|dW50cnVzdGVkIGNvbW1lbnQ", re.I)  # hai đoạn cuối: base64 của "-----BEGIN" và minisign
# Lớp phụ khi tiêm vào lệnh con (rào chính là BIEN_GHI lúc ghi): các biến này làm lệnh chạy mã khác hoặc gọi sang đích khác cạnh token.
BIEN_CAM = re.compile(r"(HOME|IFS|ENV|BASH_ENV|SHELL|SHELLOPTS|BASHOPTS|PS4|PROMPT_COMMAND|EDITOR|VISUAL|PAGER|LESSOPEN|LESSCLOSE|PERL5LIB|PERL5OPT|RUBYOPT|RUBYLIB|BROWSER|ZDOTDIR|SSH_ASKPASS|RUSTC|[A-Z]*FLAGS"
                      r"|(LD|DYLD|GIT|SSL|CURL|XDG|NPM_CONFIG|TSU_KV)_[A-Z0-9_]*|PYTHON[A-Z0-9_]*|NODE_(EXTRA_CA_CERTS|TLS_REJECT_UNAUTHORIZED)|[A-Z]+_CA_BUNDLE|OPENSSL_(CONF|MODULES)|CARGO_HOME|GH_(CONFIG_DIR|EDITOR|PAGER)|(GH|DOCKER)_HOST"
                      r"|([A-Z0-9_]*_)?(OPTIONS|WRAPPER|PROXY|BASE_URL|ENDPOINT_URL)|[A-Z0-9_]*PATH)")  # KHÔNG chặn GITHUB_*, NPM_TOKEN, LDAP_*
PROJECT = ("tsumind-doc", "tsumind-ghi") + tuple(PJ_KHACH)  # ADR-0007 mục 3 điểm 2 + 9


class Loi(Exception):
    pass


class ChuaNoi(Loi):
    """Máy chưa có access token của tài khoản này."""


def bao(msg):
    print(f"[tsu-kv] {msg}", file=sys.stderr)


def ghi_nhat_ky(tk, lenh, bo, ket_qua, bat_buoc=False):
    try:
        os.makedirs(os.path.dirname(LOG), mode=0o700, exist_ok=True)
        fd = os.open(LOG, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
        dong = "\t".join([time.strftime("%Y-%m-%dT%H:%M:%S%z"), tk, lenh, ",".join(bo), os.getcwd(), ket_qua])
        os.write(fd, (dong.replace("\n", " ") + "\n").encode())
        if bat_buoc:
            os.fsync(fd)
        os.close(fd)
    except OSError:
        if bat_buoc:
            raise Loi(f"không ghi được nhật ký {LOG} - không lấy khoá khôi phục (ADR-0073)") from None


def ghi_trang_thai(muc, gia_tri):
    """Ghi kết quả `kiem`/`xac-minh` gần nhất: chỉ mốc giờ, kết luận, số đếm. Không tên bó, không giá trị. Lỗi ghi không làm hỏng lệnh chính."""
    try:
        os.makedirs(os.path.dirname(TRANG_THAI), mode=0o700, exist_ok=True)
        khoa = os.open(TRANG_THAI + ".khoa", os.O_WRONLY | os.O_CREAT, 0o600)
        try:
            for lan in range(20):  # chờ khoá tối đa khoảng 2 giây, không treo lệnh chính
                try:
                    fcntl.flock(khoa, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if lan == 19:
                        raise
                    time.sleep(0.1)
            try:
                with open(TRANG_THAI, encoding="utf-8") as f:
                    cu = json.load(f)
            except (OSError, ValueError, RecursionError):
                cu = {}
            cu = cu if isinstance(cu, dict) else {}
            tt = {k: cu[k] for k in (*TAI_KHOAN, "xac-minh") if isinstance(cu.get(k), dict)}  # tệp hỏng thì chỉ giữ mục đúng khuôn
            tt[muc] = dict(gia_tri, luc=int(time.time()))
            ghi_nguyen_tu(TRANG_THAI, json.dumps(tt, sort_keys=True) + "\n")
        finally:
            os.close(khoa)
    except Exception:
        bao("không ghi được tệp trạng thái - nhắc đầu phiên có thể cũ")


def tren_o_windows(p):
    return os.path.realpath(p).startswith("/mnt/")


def doc_env(path):
    """Đọc tệp KEY=VALUE -> dict. Không in gì. Bỏ dòng trống/chú thích; bỏ `export `; gỡ một lớp nháy."""
    out, thu_tu = {}, []
    with open(path, encoding="utf-8") as f:
        for dong in f:
            s = dong.strip()
            if not s or s.startswith("#"):
                continue
            if s.startswith("export "):
                s = s[7:].lstrip()
            if "=" not in s:
                raise Loi(f"{path}: có dòng không theo KEY=VALUE (HARD STOP 4a - báo chủ dự án, không đọc tiếp)")
            k, v = s.split("=", 1)
            k = k.strip()
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
                v = v[1:-1].replace("'\\''", "'") if v[0] == "'" else v[1:-1]
            out[k] = v
            thu_tu.append(k)
    return out, thu_tu


def kiem_quyen(path, loai="tệp"):
    st = os.stat(path)
    if st.st_mode & 0o077:
        raise Loi(f"{loai} {path} quyền {oct(stat.S_IMODE(st.st_mode))} - phải 600/700 (SECURITY_BASELINE 12.2). Không dùng.")
    if st.st_uid != os.getuid():
        raise Loi(f"{loai} {path} không thuộc người dùng hiện tại.")


def access_token(tk):
    if tk not in TAI_KHOAN:
        raise Loi(f"tài khoản lạ `{tk}` - chỉ {', '.join(TAI_KHOAN)} (ADR-0007 mục 3.2)")
    if tk in TK_KHACH:
        repo = repo_hien_tai()
        if repo not in TK_KHACH[tk]:
            raise Loi(f"`{tk}` là tài khoản kho của khách - chỉ dùng được trong repo {', '.join(TK_KHACH[tk])}"
                      f" (thư mục hiện tại: {repo or 'không xác định'}; ADR-0007 mục 3 điểm 9, XD-0012)")
    p = os.path.join(CFG_DIR, f"bws-{tk}.env")
    if not os.path.isfile(p):
        raise ChuaNoi(f"chưa có {p} - máy này CHƯA NỐI KHO bằng `{tk}`. Dừng việc cần token và báo chủ dự án, không tìm token ở nơi khác (ADR-0058). "
                      f"Chủ dự án tạo access token tên {tk}-<máy>-YYYYMMDD (mỗi máy một token, ADR-0052) rồi chạy `tsu-kv dat-khoa {tk}` "
                      "trong terminal thật (scripts/kv/README.md mục 1.3)")
    if tren_o_windows(p):
        raise Loi(f"{p} nằm trên ổ Windows - NTFS bỏ qua chmod (12.2). Chuyển về ổ Linux.")
    kiem_quyen(CFG_DIR, "thư mục")
    kiem_quyen(p)
    v, _ = doc_env(p)
    t = v.get("BWS_ACCESS_TOKEN", "")
    if not t:
        raise Loi(f"{p} thiếu biến BWS_ACCESS_TOKEN")
    return t


def bws_path():
    p = os.environ.get("TSU_KV_BWS") or os.path.join(HOME, ".local", "bin", "bws")
    if not os.access(p, os.X_OK):
        raise Loi(f"không thấy bws tại {p} - cài bằng scripts/kv/cai-bws.sh (ghim sha256)")
    return p


def dam_bao_cfg(bws):
    if os.path.isfile(BWS_CFG):
        return
    os.makedirs(os.path.dirname(BWS_CFG), mode=0o700, exist_ok=True)
    for ten, gt in (("server-base", SERVER), ("state-opt-out", "true")):
        subprocess.run([bws, "config", "-f", BWS_CFG, "-o", "none", ten, gt], capture_output=True, check=True)
    os.chmod(BWS_CFG, 0o600)


def an_chuoi_dai(s):
    return re.sub(r"[A-Za-z0-9+/=._:-]{24,}", "<đã che>", s)


def goi_bws(tk, *args):
    bws = bws_path()
    dam_bao_cfg(bws)
    env = {k: v for k, v in os.environ.items() if not k.startswith("BWS_")}
    env["BWS_ACCESS_TOKEN"] = access_token(tk)  # qua môi trường tiến trình con, KHÔNG qua argv
    r = subprocess.run([bws, "-f", BWS_CFG, "-c", "no", "-o", "json", *args], env=env, capture_output=True, text=True)
    if r.returncode != 0 or r.stdout.strip() == "":
        loi = an_chuoi_dai((r.stderr or "").strip().replace("\n", " "))[:300]
        raise Loi(f"bws {' '.join(args[:2])} lỗi (mã {r.returncode}): {loi or 'không có output'}")
    try:
        return json.loads(r.stdout)
    except ValueError:
        raise Loi("bws trả về không phải JSON") from None


def chuan_bo(bo):
    b = bo.strip().lower().replace("_", "-")
    if b.endswith(".env"):
        b = b[:-4]
    if not BO_RE.match(b):
        raise Loi(f"tên bó `{bo}` không hợp lệ (vd. cloudflare-tsumind-chi-doc)")
    return b, b.upper().replace("-", "_")


def repo_hien_tai():
    """`owner/ten` (chữ thường) của remote origin ở thư mục hiện tại; rỗng nếu không xác định được."""
    try:
        r = subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    m = re.match(r"^(?:https://(?:[^@/\s]+@)?|ssh://git@|git@)github\.com[:/]([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?:\.git)?/?$",
                 r.stdout.strip()) if r.returncode == 0 else None
    return m.group(1).lower() if m else ""


def lay_bo(tk, bos):
    """-> {bo: {BIEN: giá trị}}; lỗi nếu bó trống hoặc tên trùng."""
    ds = goi_bws(tk, "secret", "list")
    can = {chuan_bo(b)[1]: chuan_bo(b)[0] for b in bos}
    out = {chuan_bo(b)[0]: {} for b in bos}
    noi = {}
    for s in ds:
        key = s.get("key", "")
        if "__" not in key:
            continue
        up, bien = key.split("__", 1)
        if up in can:
            if not BIEN_RE.match(bien):
                raise Loi(f"bí mật `{key}`: tên biến `{bien}` không hợp lệ")
            if BIEN_CAM.fullmatch(bien):
                raise Loi(f"bí mật `{key}`: `{bien}` điều khiển cách lệnh chạy - từ chối, báo chủ dự án kiểm kho")
            if bien in out[can[up]]:
                raise Loi(f"bí mật `{key}` trùng tên ở nhiều project - sửa trong kho")
            if noi.setdefault(up, s.get("projectId")) != s.get("projectId"):
                raise Loi(f"bó `{can[up]}` nằm ở nhiều project - từ chối, chủ dự án kiểm kho (biến lạ có thể do tài khoản khác thêm)")
            out[can[up]][bien] = s.get("value", "")
    for b, v in out.items():
        if not v:
            raise Loi(f"bó `{b}` không có bí mật nào mà `{tk}` đọc được (tên trong kho phải là {chuan_bo(b)[1]}__<BIEN>)")
    return out


def dong_env(k, v):
    if re.fullmatch(r"[A-Za-z0-9_.:/+=@,-]*", v):
        return f"{k}={v}\n"
    return f"{k}='" + v.replace("'", "'\\''") + "'\n"


def ghi_nguyen_tu(path, noi_dung):
    d = os.path.dirname(path) or "."
    fd, tmp = tempfile.mkstemp(prefix=".tsu-kv-", dir=d)
    try:
        os.fchmod(fd, 0o600)
        os.write(fd, noi_dung.encode())
        os.fsync(fd)
        os.close(fd)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def lenh_kiem(tk, _a):
    try:
        ds = goi_bws(tk, "project", "list")
        if not ds:
            raise Loi(f"`{tk}` đăng nhập được nhưng không đọc được project nào: machine account mất quyền")
        dong = [f"  - {p.get('name')} ({p.get('id')})" for p in ds]
        if (tk == TK_KHOI_PHUC) != (PJ_KHOI_PHUC in [p.get("name") for p in ds]) or (tk == TK_KHOI_PHUC and len(ds) != 1):
            raise Loi(f"sai quyền: chỉ `{TK_KHOI_PHUC}` được đọc project `{PJ_KHOI_PHUC}`, và chỉ đọc project đó (ADR-0073) - báo chủ dự án sửa quyền trong kho")
    except Exception as e:  # mọi lỗi, kể cả bws hỏng hay JSON sai khuôn: không để lại kết luận `dat` cũ
        if tk in TAI_KHOAN and tk not in TK_KHACH:
            ghi_trang_thai(tk, {"kq": "chua-noi" if isinstance(e, ChuaNoi) else "loi"})
        raise
    if tk not in TK_KHACH:
        ghi_trang_thai(tk, {"kq": "dat"})
    print(f"{tk}: đăng nhập được, đọc {len(ds)} project")
    print("\n".join(dong))
    return 0


def lenh_liet_ke(tk, a):
    loc = chuan_bo(a[a.index("--bo") + 1])[1] if "--bo" in a else None
    ten_pj = {p.get("id"): p.get("name") for p in goi_bws(tk, "project", "list")}
    ds = goi_bws(tk, "secret", "list")
    print("bo\tbien\tproject\tdai\tghi-chu")
    for s in sorted(ds, key=lambda x: x.get("key", "")):
        key = s.get("key", "")
        up, _, bien = key.partition("__")
        if loc and up != loc:
            continue
        bo = up.lower().replace("_", "-") if bien else "(sai quy ước tên)"
        note = an_chuoi_dai((s.get("note") or "").replace("\n", " ").replace("\t", " "))[:80]
        print(f"{bo}\t{bien or key}\t{ten_pj.get(s.get('projectId'), s.get('projectId'))}\t{len(s.get('value') or '')}\t{note}")
    return 0


def lenh_chay(tk, a):
    if "--" not in a:
        raise Loi("thiếu `--` trước lệnh: tsu-kv chay <bo>... -- <lệnh>")
    i = a.index("--")
    bos, cmd = a[:i], a[i + 1:]
    bien_tep = None
    if "--tep" in bos:
        j = bos.index("--tep")
        bien_tep = bos[j + 1] if j + 1 < len(bos) else ""
        if not BIEN_RE.match(bien_tep):
            raise Loi("--tep cần tên biến nhận đường dẫn tệp, vd. --tep ENV_FILE")
        bos = bos[:j] + bos[j + 2:]
    if not bos or not cmd:
        raise Loi("cần ít nhất một bó và một lệnh")
    if os.path.basename(cmd[0]) in DUMP or (os.path.basename(cmd[0]) in ("sh", "bash", "zsh") and len(cmd) == 1):
        raise Loi(f"`{cmd[0]}` sẽ in/lộ toàn bộ môi trường - từ chối (12.1)")
    du_lieu = lay_bo(tk, bos)
    if bien_tep:
        return chay_voi_tep(tk, du_lieu, bien_tep, cmd)
    env = dict(os.environ)
    for v in du_lieu.values():
        env.update(v)
    bien = sorted(k for v in du_lieu.values() for k in v)
    bao(f"tiêm {len(bien)} biến ({', '.join(bien)}) vào `{cmd[0]}`")
    ghi_nhat_ky(tk, "chay", list(du_lieu), f"exec {os.path.basename(cmd[0])}")
    sys.stdout.flush()
    os.execvpe(cmd[0], cmd, env)


def thu_muc_tam():
    """Thư mục tmpfs: tệp không ghi lên hệ tệp trên đĩa (vẫn có thể bị đẩy ra swap). Không có thì từ chối, không lùi về /tmp."""
    for d in (os.environ.get("TSU_KV_TAM"), os.environ.get("XDG_RUNTIME_DIR"), "/dev/shm"):
        if d and os.path.isdir(d) and os.access(d, os.W_OK):
            loai = subprocess.run(["stat", "-f", "-c", "%T", d], capture_output=True, text=True).stdout.strip()
            if loai in ("tmpfs", "ramfs"):
                return d
    raise Loi("không có thư mục tmpfs (XDG_RUNTIME_DIR, /dev/shm) cho tệp tạm - dùng `chay` không --tep")


def don_tam_cu(goc):
    """Xoá thư mục tạm của lượt trước bị SIGKILL: tên mang pid, tiến trình đó không còn, đúng chủ."""
    for ten in os.listdir(goc):
        m = re.fullmatch(r"tsu-kv-(\d+)-\w+", ten)
        p = os.path.join(goc, ten)
        try:
            if m and not os.path.exists(f"/proc/{m.group(1)}") and not os.path.islink(p) and os.lstat(p).st_uid == os.getuid():
                shutil.rmtree(p, ignore_errors=True)
        except OSError:  # lượt khác vừa dọn xong
            continue


def chay_voi_tep(tk, du_lieu, bien_tep, cmd):
    gop = {}
    for v in du_lieu.values():
        gop.update(v)
    goc = thu_muc_tam()
    don_tam_cu(goc)
    con, cho = None, []

    def nhan(so, _khung):
        # Ctrl+C, Ctrl+\: terminal đã gửi cho cả nhóm tiến trình, gửi thêm là lần thứ hai (nhiều công cụ hiểu là buộc dừng).
        if con is None:
            cho.append(so)
        elif so in (signal.SIGTERM, signal.SIGHUP) and con.poll() is None:
            con.send_signal(so)

    cu = {so: signal.signal(so, nhan) for so in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT, signal.SIGQUIT)
          if signal.getsignal(so) != signal.SIG_IGN}  # nohup: giữ nguyên tín hiệu đang bị bỏ qua
    d = tempfile.mkdtemp(prefix=f"tsu-kv-{os.getpid()}-", dir=goc)  # 700
    tep = os.path.join(d, "bo.env")
    try:
        ghi_nguyen_tu(tep, "".join(dong_env(k, x) for k, x in gop.items()))
        bao(f"ghi {len(gop)} biến ({', '.join(sorted(gop))}) vào tệp tạm trên tmpfs, đường dẫn ở ${bien_tep}")
        ghi_nhat_ky(tk, "chay", list(du_lieu), f"tep {os.path.basename(cmd[0])}")
        sys.stdout.flush()
        if cho:
            return 128 + cho[0]
        con = subprocess.Popen(cmd, env=dict(os.environ, **{bien_tep: tep}))
        for so in cho:  # tới đúng lúc đang tạo lệnh con
            con.send_signal(so)
        ma = con.wait()
        return 128 - ma if ma < 0 else ma
    finally:
        try:
            os.unlink(tep)
        except OSError:
            pass
        shutil.rmtree(d, ignore_errors=True)
        if os.path.exists(tep):
            bao(f"KHÔNG xoá được tệp tạm {tep} - xoá tay ngay")
        for so, xu_ly in cu.items():
            signal.signal(so, xu_ly)


# --- xac-minh (ADR-0058): mỗi nền tảng một lời gọi CHỈ ĐỌC tới đúng máy chủ của nó. Giá trị chỉ nằm trong header, không vào URL/argv/lỗi.
API = {"cloudflare": "https://api.cloudflare.com/client/v4", "resend": "https://api.resend.com", "vercel": "https://api.vercel.com",
       "virustotal": "https://www.virustotal.com/api/v3", "neon": "https://console.neon.tech/api/v2", "render": "https://api.render.com/v1"}
MA_BAM_THU = "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"  # SHA-256 công khai của tệp thử EICAR
SO_HAN = os.path.join(HOME, ".local", "share", "tsumind", "so-han.tsv")
SONG, TU_CHOI, KHONG_RO, KHONG_KIEM = "sống", "BỊ TỪ CHỐI", "không rõ", "không có API kiểm"
ACC_RE = re.compile(r"[0-9a-f]{32}")


class _KhongChuyenHuong(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *_a, **_k):  # theo chuyển hướng là gửi header token sang máy chủ khác
        return None


def goi_api(url, header):
    """-> (mã HTTP, JSON hoặc {}); mã 0 khi lỗi mạng."""
    goc = os.environ.get("TSU_KV_API_THU")  # chỉ cho test (kèm TSU_KV_HOME): máy chủ giả ở 127.0.0.1
    if goc and os.environ.get("TSU_KV_HOME"):
        if not re.fullmatch(r"http://127\.0\.0\.1:\d+", goc):
            raise Loi("TSU_KV_API_THU chỉ nhận http://127.0.0.1:<cổng>")
        url = goc + "/" + url.split("://", 1)[1]
    try:
        rq = urllib.request.Request(url, headers={"User-Agent": "tsu-kv", **header})
        with urllib.request.build_opener(_KhongChuyenHuong).open(rq, timeout=15) as r:
            ma, than = r.status, r.read()
    except urllib.error.HTTPError as e:
        ma = e.code
        try:
            than = e.read(65536)
        except (OSError, http.client.HTTPException):
            than = b""
    except (OSError, ValueError, http.client.HTTPException):
        return 0, {}
    try:
        d = json.loads(than)
        return ma, d if isinstance(d, dict) else {}
    except ValueError:
        return ma, {}


def ma_loi_cloudflare(d):
    ds = d.get("errors")
    return {e.get("code") for e in ds if isinstance(e, dict)} if isinstance(ds, list) else set()


def kiem_cloudflare(token, acc, muon):
    """Chỉ nói BỊ TỪ CHỐI khi nền tảng nói token sai (mã 1000) hoặc đã tắt. 403 có thể do lọc IP (ADR-0053) nên là không rõ."""
    h = {"Authorization": "Bearer " + token}
    ds = ([f"{API['cloudflare']}/accounts/{acc}/tokens/verify"] if acc else []) + [f"{API['cloudflare']}/user/tokens/verify"]
    sai = []
    for url in ds:  # token của tài khoản và token cá nhân kiểm ở hai địa chỉ khác nhau
        ma, d = goi_api(url, h)
        kq = d.get("result")
        if ma == 200 and isinstance(kq, dict) and kq.get("status"):
            return (SONG if kq["status"] == "active" else TU_CHOI), str(kq.get("expires_on") or "")[:10] or "khong"
        sai.append(ma == 401 and 1000 in ma_loi_cloudflare(d))
    return (TU_CHOI if acc and not muon and all(sai) else KHONG_RO), ""


def kiem_resend(token):
    ma, d = goi_api(API["resend"] + "/domains", {"Authorization": "Bearer " + token})
    if ma == 200 or d.get("name") == "restricted_api_key":  # khoá chỉ gửi thư: 401 nhưng còn sống
        return SONG
    return TU_CHOI if ma in (400, 401, 403) and "invalid" in str(d.get("message", "")).lower() else KHONG_RO


def kiem_vercel(token):  # v2/user trả 403 với token giới hạn theo dự án (SECURITY_BASELINE 12.3 điểm 5)
    ma, d = goi_api(API["vercel"] + "/v9/projects?limit=1", {"Authorization": "Bearer " + token})
    e = d.get("error")
    return SONG if ma == 200 else TU_CHOI if isinstance(e, dict) and e.get("invalidToken") is True else KHONG_RO


def kiem_virustotal(token):
    ma, d = goi_api(f"{API['virustotal']}/files/{MA_BAM_THU}", {"x-apikey": token})
    e = d.get("error")
    return SONG if ma == 200 else TU_CHOI if isinstance(e, dict) and e.get("code") == "WrongCredentialsError" else KHONG_RO


def kiem_401(url):
    """Nền tảng trả 401 đúng khi khoá sai; mã khác (hạn mức, lỗi máy chủ) thì chưa kết luận."""
    def kiem(token):
        ma, _ = goi_api(url, {"Authorization": "Bearer " + token, "Accept": "application/json"})
        return SONG if ma == 200 else TU_CHOI if ma == 401 else KHONG_RO
    return kiem


KIEM = {"NEON_API_KEY": kiem_401(API["neon"] + "/auth"), "RENDER_API_KEY": kiem_401(API["render"] + "/owners?limit=1"),
        "RESEND_API_KEY": kiem_resend, "VERCEL_TOKEN": kiem_vercel, "VT_API_KEY": kiem_virustotal}


def kiem_mot_bo(v, acc, muon):
    """-> (kết luận xấu nhất trong các token của bó, hạn thật 'YYYY-MM-DD' | 'khong' | '' khi nền tảng không trả)."""
    kq, han = [], ""
    if "CLOUDFLARE_API_TOKEN" in v:
        tt, han = kiem_cloudflare(v["CLOUDFLARE_API_TOKEN"], acc, muon)
        kq.append(tt)
    kq += [ham(v[bien]) for bien, ham in KIEM.items() if bien in v]
    return next((x for x in (TU_CHOI, KHONG_RO, SONG) if x in kq), KHONG_KIEM), han


def han_so():
    """Sổ hạn của máy -> {bó: hạn} cho các dòng `kho:<bo>`."""
    out = {}
    try:
        with open(SO_HAN, encoding="utf-8") as f:
            cot = f.readline().rstrip("\n").split("\t")
            i, j = cot.index("tep"), cot.index("ngay_het_han")
            for dong in f:
                o = dong.rstrip("\n").split("\t")
                if len(o) > max(i, j) and o[i].startswith("kho:"):
                    out[o[i][4:].strip()] = o[j].strip()
    except (OSError, ValueError):
        pass
    return out


CAN_SUA = 3  # mã thoát riêng: kiểm xong, có bó cần sửa. Mã 1 là hỏng; lich-xac-minh.sh dựa vào khác biệt này


def lenh_xac_minh(tk, a):
    chon = {chuan_bo(b)[0] for b in a}
    luot_tuan = not chon and tk == TK_GHI  # chỉ lượt kiểm mọi bó bằng tài khoản thấy đủ kho mới tính là lượt tuần
    try:
        loi = xac_minh(tk, chon)
    except Exception:  # lượt tuần hỏng vì bất cứ lý do gì thì phải nhắc ngay, không chờ quá hạn
        if luot_tuan:
            ghi_trang_thai("xac-minh", {"kq": "loi"})
        raise
    if luot_tuan:
        ghi_trang_thai("xac-minh", {"kq": "dat", "can_sua": loi})
    return CAN_SUA if loi else 0


def xac_minh(tk, chon):
    """In bảng kết quả -> số bó cần sửa."""
    bo, ghi_chu = {}, {}
    for s in goi_bws(tk, "secret", "list"):
        up, _, bien = s.get("key", "").partition("__")
        if not bien:
            continue
        ten = up.lower().replace("_", "-")
        bo.setdefault(ten, {})[bien] = s.get("value") or ""
        m = re.search(r"\bhan=(\d{4}-\d{2}-\d{2}|khong)\b", s.get("note") or "")
        ghi_chu.setdefault(ten, {})[bien] = m.group(1) if m else ""
    if not bo:
        raise Loi(f"`{tk}` không đọc được bó nào: machine account mất quyền")
    thieu = chon - set(bo)
    if thieu:
        raise Loi(f"`{tk}` không đọc được bó: {', '.join(sorted(thieu))}")
    acc_chung = {}  # cloudflare-<tài khoản>-*: mượn mã tài khoản của bó cùng tài khoản để vẫn kiểm được bó thiếu biến
    for ten, v in bo.items():
        if ACC_RE.fullmatch(v.get("CLOUDFLARE_ACCOUNT_ID", "")):
            acc_chung.setdefault("-".join(ten.split("-")[:2]), set()).add(v["CLOUDFLARE_ACCOUNT_ID"])
    ds = sorted(chon or bo)

    def mot(ten):
        acc = bo[ten].get("CLOUDFLARE_ACCOUNT_ID", "")
        if ACC_RE.fullmatch(acc):
            return kiem_mot_bo(bo[ten], acc, False)
        chung = acc_chung.get("-".join(ten.split("-")[:2]), set())  # sai khuôn thì không đưa vào URL: có thể là token dán nhầm ô
        return kiem_mot_bo(bo[ten], next(iter(chung)) if len(chung) == 1 else "", True)

    with ThreadPoolExecutor(max_workers=6) as ex:
        kq = dict(zip(ds, ex.map(mot, ds)))
    so, loi, chua = han_so(), 0, 0
    print("bo\tket-qua\than-that\tcan-sua")
    for ten in ds:
        tt, han = kq[ten]
        sua, luu_y = [], []
        if tt == TU_CHOI:
            sua.append("nền tảng nói token sai hoặc đã tắt: đối chiếu mã tài khoản, rồi xoay hoặc cập nhật kho")
        if tt == KHONG_RO:
            sua.append("chưa kết luận được (mạng, lọc IP, thiếu quyền hoặc thiếu mã tài khoản): KHÔNG xoay khi chưa rõ")
        if tt == KHONG_KIEM:
            chua += 1
            (sua if chon else luu_y).append("chưa kiểm: thử bằng lệnh chỉ đọc của nền tảng")
        if "CLOUDFLARE_API_TOKEN" in bo[ten]:
            acc = bo[ten].get("CLOUDFLARE_ACCOUNT_ID", "")
            if not acc:
                sua.append("thiếu biến CLOUDFLARE_ACCOUNT_ID")
            elif not ACC_RE.fullmatch(acc):
                sua.append("CLOUDFLARE_ACCOUNT_ID sai khuôn (32 ký tự hex)")
        note = {x for k, x in ghi_chu[ten].items() if k != "CLOUDFLARE_ACCOUNT_ID"}
        if "" in note:
            sua.append("ghi chú thiếu han=")
        if han:
            sua += [f"ghi chú ghi hạn {x}" for x in sorted(note - {han, ""})]
            if ten not in so:
                luu_y.append("sổ hạn máy này chưa có dòng")
            elif so[ten] != han:
                sua.append(f"sổ hạn ghi {so[ten] or 'trống'}")
        loi += bool(sua)
        print(f"{ten}\t{tt}\t{han or '-'}\t{'; '.join(sua + [f'(lưu ý) {x}' for x in luu_y]) or '-'}")
    print(f"{len(ds)} bó: {sum(kq[t][0] == SONG for t in ds)} báo sống, {chua} chưa kiểm được bằng API, {loi} cần sửa")
    ghi_nhat_ky(tk, "xac-minh", sorted(chon), f"{loi} bo can sua")
    return loi


def lenh_nap(tk, a):
    if not a or a[0].startswith("-"):
        raise Loi("thiếu tên bó: tsu-kv nap <bo> [--luu <tệp>] [--ghi-de]")
    bo, _ = chuan_bo(a[0])
    path = os.path.abspath(os.path.expanduser(a[a.index("--luu") + 1])) if "--luu" in a else os.path.join(CFG_DIR, bo + ".env")
    if tren_o_windows(path) or tren_o_windows(os.path.dirname(path)):
        raise Loi(f"{path} trên ổ Windows - NTFS bỏ qua chmod (12.2). Từ chối.")
    if os.path.islink(path):
        raise Loi(f"{path} là symlink - từ chối")
    d = os.path.dirname(path)
    if not os.path.isdir(d):
        os.makedirs(d, mode=0o700)
    moi = lay_bo(tk, [bo])[bo]
    cu, thu_tu = ({}, [])
    if os.path.isfile(path):
        cu, thu_tu = doc_env(path)
    khac = [k for k in moi if k in cu and not hmac.compare_digest(cu[k], moi[k])]
    if khac and "--ghi-de" not in a:
        raise Loi(f"{path}: {', '.join(khac)} khác giá trị trong kho - thêm --ghi-de nếu kho là bản mới (token đã xoay)")
    them = [k for k in moi if k not in cu]
    if not khac and not them:
        print(f"đã khớp: {path} ({len(moi)} biến) - không đổi")
        ghi_nhat_ky(tk, "nap", [bo], "khop")
        return 0
    gop = dict(cu)
    gop.update(moi)
    keys = thu_tu + [k for k in moi if k not in thu_tu]
    ghi_nguyen_tu(path, "".join(dong_env(k, gop[k]) for k in keys))
    print(f"đã nạp {bo} ⇒ {path} (600): " + ", ".join(f"{k} dài {len(moi[k])}" for k in moi)
          + (f"; giữ {len(cu) - len([k for k in moi if k in cu])} biến khác" if cu else ""))
    ghi_nhat_ky(tk, "nap", [bo], f"ghi {len(them)} moi, {len(khac)} doi")
    return 0


def lenh_so_sanh(tk, a):
    if len(a) < 2:
        raise Loi("tsu-kv so-sanh <bo> <tệp>")
    bo, _ = chuan_bo(a[0])
    moi = lay_bo(tk, [bo])[bo]
    cu, _ = doc_env(os.path.expanduser(a[1]))
    ok = True
    for k in sorted(set(moi) | set(cu)):
        if k in moi and k in cu:
            kq = "khớp" if hmac.compare_digest(moi[k], cu[k]) else "KHÁC"
        elif k in moi:
            kq = "thiếu trong tệp"
        else:
            kq = "chỉ có trong tệp"
        ok = ok and kq in ("khớp", "chỉ có trong tệp")
        print(f"{k}\t{kq}")
    ghi_nhat_ky(tk, "so-sanh", [bo], "khop" if ok else "khac")
    return 0 if ok else 1


def lenh_ghi(tk, a):
    a = list(a)
    if tk != TK_GHI:
        raise Loi(f"chỉ `{TK_GHI}` được ghi, vào project `{PJ_GHI}` (ADR-0007 mục 3 điểm 10)")
    ghi_de = "--ghi-de" in a
    if ghi_de:
        a.remove("--ghi-de")
    chon = {}
    for t in ("--tu-tep", "--ghi-chu"):
        if t in a:
            i = a.index(t)
            chon[t] = a[i + 1]
            del a[i:i + 2]
    if len(a) != 2 or a[0].startswith("-"):
        raise Loi('tsu-kv ghi <bo> <BIEN> [--tu-tep <tệp>] --ghi-chu "<quyền>; han=YYYY-MM-DD|khong" [--ghi-de] - giá trị KHÔNG đặt trên dòng lệnh')
    (bo, up), bien, note = chuan_bo(a[0]), a[1], chon.get("--ghi-chu", "").strip()
    if CAM_GHI.search(up) or CAM_GHI.search(bien) or any(bo.startswith(t) for t in PJ_KHACH.values()):
        raise Loi("khoá ký, khoá sao lưu và bí mật của khách không vào kho này (ADR-0007 mục 3 điểm 5)")
    if not BIEN_GHI.fullmatch(bien) or BIEN_CAM.fullmatch(bien):
        raise Loi("tên biến phải là dạng token: <NỀN TẢNG>_API_KEY, _TOKEN, _SECRET, _ACCOUNT_ID, _PROJECT_ID, _DATABASE_URL")
    han = re.search(r"(?:^|[;\s])han=(\d{4}-\d\d-\d\d|khong)$", note)
    if not han:
        raise Loi('--ghi-chu phải kết thúc bằng han=YYYY-MM-DD hoặc han=khong (ADR-0058 mục 2 điểm 3)')
    if han[1] != "khong":
        try:
            time.strptime(han[1], "%Y-%m-%d")
        except ValueError:
            raise Loi("han= không phải ngày có thật") from None
        if han[1] < time.strftime("%Y-%m-%d"):
            raise Loi("han= đã qua")
    if "--tu-tep" in chon:
        p = os.path.abspath(os.path.expanduser(chon["--tu-tep"]))
        kiem_duong_ra(p)
        if not os.path.isfile(p):
            raise Loi(f"không thấy tệp {p}")
        kiem_quyen(p)
        gt = doc_env(p)[0].get(bien, "")
    elif sys.stdin.isatty():
        raise Loi("giá trị phải đi qua stdin (ống) hoặc --tu-tep")
    else:
        gt = sys.stdin.read().strip()
    if not gt or len(gt) > 8192 or re.search(r"[\x00-\x1f\x7f]", gt) or KHOA_RIENG.search(gt):
        raise Loi("giá trị rỗng, quá dài, nhiều dòng hoặc là khoá riêng - không ghi")
    key = f"{up}__{bien}"
    pj = [p.get("id") for p in goi_bws(tk, "project", "list") if p.get("name") == PJ_GHI]
    if len(pj) != 1:
        raise Loi(f"không thấy đúng một project `{PJ_GHI}`")

    def tim():
        ds = goi_bws(tk, "secret", "list")
        return [s for s in ds if s.get("key") == key], [s for s in ds if s.get("key", "").startswith(up + "__")]
    cu, ca_bo = tim()
    if any(s.get("projectId") != pj[0] for s in ca_bo):
        raise Loi(f"bó `{bo}` đã có ở project khác - không thêm vào")
    if len(cu) > 1 or (cu and cu[0].get("projectId") != pj[0]):
        raise Loi(f"`{key}` trùng tên hoặc nằm ở project khác - chủ dự án sửa trong kho")
    doi_gt = not cu or not hmac.compare_digest(cu[0].get("value", "").encode(), gt.encode())
    if cu and not doi_gt and cu[0].get("note") == note:
        print(f"đã khớp: {key} - không đổi")
        ghi_nhat_ky(tk, "ghi", [key], "khop")
        return 0
    if ca_bo and bo.endswith("-tao-token"):
        raise Loi(f"`{bo}` là token gốc đã có: chỉ chủ dự án sửa giá trị, ghi chú hoặc thêm biến (ADR-0031)")
    if cu and not ghi_de:
        raise Loi(f"`{key}` đã có và khác - thêm --ghi-de nếu đúng là bản mới (giá trị cũ mất hẳn)")
    try:  # bws chỉ nhận giá trị qua đối số: lộ trong /proc của máy này khoảng một giây (ADR-0007 mục 3 điểm 10)
        if cu:
            goi_bws(tk, "secret", "edit", f"--note={note}", *([f"--value={gt}"] if doi_gt else []), "--", cu[0]["id"])
        else:
            goi_bws(tk, "secret", "create", f"--note={note}", "--", key, gt, pj[0])
    except Loi:  # không chuyển tiếp thông báo của bws: có thể nhắc lại đối số
        bao(f"bws báo lỗi khi ghi `{key}` - đọc lại kho để biết kết quả (quyền cần: Can read, write ở `{PJ_GHI}`)")
    try:
        moi = tim()[0]
    except Loi:
        ghi_nhat_ky(tk, "ghi", [key], "KHONG RO")
        raise Loi(f"KHÔNG RÕ `{key}` đã ghi hay chưa: không đọc lại được kho - chạy lại đúng lệnh này") from None
    if [(s.get("id"), s.get("value"), s.get("note")) for s in moi] == [(s.get("id"), s.get("value"), s.get("note")) for s in cu]:
        raise Loi(f"CHƯA ghi `{key}`: kho không đổi")
    if len(moi) != 1 or moi[0].get("note") != note or not hmac.compare_digest(moi[0].get("value", "").encode(), gt.encode()):
        ghi_nhat_ky(tk, "ghi", [key], "LECH")
        raise Loi(f"đã ghi `{key}` nhưng đọc lại KHÔNG khớp - kiểm ngay trong kho")
    viec = "tạo" if not cu else "đổi giá trị" if doi_gt else "sửa ghi chú"
    print(f"{viec}: {key} (dài {len(gt)}) ở {PJ_GHI}, đọc lại khớp")
    ghi_nhat_ky(tk, "ghi", [key], viec)
    return 0


def lenh_dat_khoa(_tk, a):
    if not a or a[0] not in TAI_KHOAN:
        raise Loi(f"tsu-kv dat-khoa <{'|'.join(TAI_KHOAN)}>")
    if not sys.stdin.isatty():
        raise Loi("cần terminal tương tác (nhập ẩn) - chủ dự án chạy trong cửa sổ WSL riêng, không qua agent")
    tk = a[0]
    t = getpass.getpass(f"Dán access token của machine account {tk} (không hiện): ").strip()
    if not re.fullmatch(r"0\.[0-9a-fA-F-]{36}\.[A-Za-z0-9]+:[A-Za-z0-9+/=]+", t):
        raise Loi("không đúng dạng access token Bitwarden Secrets Manager (0.<uuid>.<...>:<...>) - không lưu")
    os.makedirs(CFG_DIR, mode=0o700, exist_ok=True)
    os.chmod(CFG_DIR, 0o700)
    p = os.path.join(CFG_DIR, f"bws-{tk}.env")
    ghi_nguyen_tu(p, f"BWS_ACCESS_TOKEN={t}\n")
    del t
    print(f"đã lưu {p} (600). Kiểm thử:")
    ghi_nhat_ky(tk, "dat-khoa", [], "luu")
    if tk in TK_KHACH and repo_hien_tai() not in TK_KHACH[tk]:
        print(f"token ĐÃ LƯU; bỏ qua tự kiểm vì `{tk}` chỉ dùng trong repo {', '.join(TK_KHACH[tk])} - vào repo đó rồi `tsu-kv --tai-khoan {tk} kiem`")
        return 0
    return lenh_kiem(tk, [])


def lenh_khoi_phuc_khoa(tk, a):
    """Đưa khoá khôi phục vào ống do tsu-kho mở (ADR-0073). Không in, không ghi tệp, không đưa vào môi trường."""
    if tk != TK_KHOI_PHUC:
        raise Loi(f"lệnh này chỉ chạy bằng --tai-khoan {TK_KHOI_PHUC}")
    if len(a) != 6 or a[0::2] != ["--fd", "--viec", "--ly-do"] or not re.fullmatch(r"[0-9]{1,4}", a[1]) or not a[3].strip() or not a[5].strip():
        raise Loi("thiếu --fd, --viec hoặc --ly-do; dùng qua `tsu-kho dien-tap` hoặc `tsu-kho khoi-phuc`")
    fd = int(a[1])
    try:
        ong = fd > 2 and stat.S_ISFIFO(os.fstat(fd).st_mode)
    except OSError:
        ong = False
    if not ong:
        raise Loi("đích phải là ống do tsu-kho mở, không phải tệp hay màn hình")
    viec = " ".join(f"{a[3]}: {a[5]}".split())[:200]
    ghi_nhat_ky(tk, "khoi-phuc-khoa", ["khoi-phuc"], f"xin - {viec}", bat_buoc=True)
    pj = goi_bws(tk, "project", "list")
    ds = goi_bws(tk, "secret", "list")
    if [p.get("name") for p in pj] != [PJ_KHOI_PHUC] or [s.get("key") for s in ds] != [BM_KHOI_PHUC]:
        raise Loi(f"ngăn khôi phục phải chỉ có project `{PJ_KHOI_PHUC}` và đúng một mục `{BM_KHOI_PHUC}` (ADR-0073) - báo chủ dự án kiểm kho")
    khoa = (ds[0].get("value") or "").strip()
    if not re.fullmatch(r"AGE-SECRET-KEY-1[0-9A-Z]{58}", khoa):
        raise Loi(f"`{BM_KHOI_PHUC}` không đúng dạng khoá riêng của age - báo chủ dự án dán lại trong kho")
    os.write(fd, khoa.encode() + b"\n")
    ghi_nhat_ky(tk, "khoi-phuc-khoa", ["khoi-phuc"], f"đã đưa - {viec}")
    return 0


def kiem_duong_ra(path):
    if tren_o_windows(path) or tren_o_windows(os.path.dirname(path)):
        raise Loi(f"{path} trên ổ Windows - NTFS bỏ qua chmod (12.2). Từ chối.")
    if os.path.islink(path):
        raise Loi(f"{path} là symlink - từ chối")


def lenh_tao_tep_nhap(_tk, a):
    """Tệp nhập theo khuôn xuất/nhập của Secrets Manager: {"projects": [{id, name}], "secrets": [{id, key, value, note, projectIds}]}."""
    import uuid
    if "--ra" not in a:
        raise Loi("thiếu --ra <tệp.json>: tsu-kv tao-tep-nhap --ra <tệp.json> <bo>=<project> [...]")
    i = a.index("--ra")
    ra = os.path.abspath(os.path.expanduser(a[i + 1]))
    cap = [x for j, x in enumerate(a) if j not in (i, i + 1) and x != "--ghi-de"]
    if not cap:
        raise Loi("cần ít nhất một cặp <bo>=<project>")
    kiem_duong_ra(ra)
    if os.path.exists(ra) and "--ghi-de" not in a:
        raise Loi(f"{ra} đã có - xoá bằng `tsu-kv xoa-tep-nhap` hoặc thêm --ghi-de")
    if not os.path.isdir(os.path.dirname(ra)):
        raise Loi(f"thư mục {os.path.dirname(ra)} chưa có")
    kiem_quyen(os.path.dirname(ra), "thư mục")
    pj, secrets, da_co, tom_tat = {}, [], set(), []
    for c in cap:
        if "=" not in c:
            raise Loi(f"`{c}` không theo dạng <bo>=<project>")
        bo_raw, ten_pj = c.split("=", 1)
        if ten_pj not in PROJECT:
            raise Loi(f"project lạ `{ten_pj}` - chỉ {', '.join(PROJECT)} (ADR-0007 mục 3.2)")
        bo, up = chuan_bo(os.path.basename(bo_raw))
        tien_to = PJ_KHACH.get(ten_pj)
        if tien_to and not bo.startswith(tien_to):
            raise Loi(f"`{ten_pj}` là project kho khách - chỉ nhận bó `{tien_to}*`, không nhận `{bo}` (ADR-0007 mục 3 điểm 5, 9)")
        if not tien_to and any(bo.startswith(t) for t in PJ_KHACH.values()):
            raise Loi(f"bó `{bo}` của khách không được vào project TsuMIND `{ten_pj}` (ADR-0007 mục 3 điểm 5)")
        nguon = os.path.abspath(os.path.expanduser(bo_raw)) if os.sep in bo_raw else os.path.join(CFG_DIR, bo + ".env")
        if not os.path.isfile(nguon):
            raise Loi(f"không thấy tệp {nguon}")
        kiem_quyen(nguon)
        v, thu_tu = doc_env(nguon)
        if not v:
            raise Loi(f"{nguon} không có biến nào")
        pid = pj.setdefault(ten_pj, str(uuid.uuid4()))
        if len({PJ_KHACH.get(x, "") for x in pj}) > 1 or len([x for x in pj if x in PJ_KHACH]) > 1:
            raise Loi("tệp nhập trộn kho khách với kho TsuMIND (hoặc nhiều khách) - mỗi tổ chức một tệp riêng (ADR-0007 mục 3 điểm 9)")
        for k in thu_tu:
            if not BIEN_RE.match(k):
                raise Loi(f"{nguon}: tên biến `{k}` không hợp lệ")
            if not v[k]:
                raise Loi(f"{nguon}: biến `{k}` rỗng - không đưa vào kho")
            key = f"{up}__{k}"
            if key in da_co:
                raise Loi(f"bí mật `{key}` lặp - mỗi bó chỉ khai một lần")
            da_co.add(key)
            secrets.append({"id": str(uuid.uuid4()), "key": key, "value": v[k],
                            "note": f"bo={bo}; nguon={os.path.basename(nguon)}; tao={time.strftime('%Y-%m-%d')}; han=<điền>",
                            "projectIds": [pid]})
            tom_tat.append(f"{key} -> {ten_pj} (dài {len(v[k])})")
    du_lieu = {"projects": [{"id": i_, "name": n} for n, i_ in pj.items()], "secrets": secrets}
    ghi_nguyen_tu(ra, json.dumps(du_lieu, ensure_ascii=False, indent=2) + "\n")
    print(f"đã tạo {ra} (600): {len(pj)} project, {len(secrets)} bí mật")
    for t in tom_tat:
        print(f"  - {t}")
    print("Bước tiếp (chủ dự án): Secrets Manager › Settings › Import data › chọn tệp; xong báo agent chạy "
          f"`tsu-kv xoa-tep-nhap {ra}`. Kho đã có project cùng tên ⇒ đọc scripts/kv/README.md mục 1.2 bước 3.")
    ghi_nhat_ky("-", "tao-tep-nhap", sorted({chuan_bo(os.path.basename(c.split('=', 1)[0]))[0] for c in cap}), f"tao {len(secrets)}")
    return 0


def lenh_xoa_tep_nhap(_tk, a):
    if len(a) != 1:
        raise Loi("tsu-kv xoa-tep-nhap <tệp.json>")
    p = os.path.abspath(os.path.expanduser(a[0]))
    if os.path.islink(p) or not os.path.isfile(p):
        raise Loi(f"{p} không phải tệp thường - từ chối")
    try:
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        if not (isinstance(d, dict) and set(d) == {"projects", "secrets"}):
            raise ValueError
    except ValueError:
        raise Loi(f"{p} không phải tệp nhập do tao-tep-nhap tạo - từ chối xoá") from None
    n = os.path.getsize(p)
    fd = os.open(p, os.O_WRONLY)
    try:
        os.write(fd, b"\0" * n)
        os.fsync(fd)
    finally:
        os.close(fd)
    os.unlink(p)
    print(f"đã ghi đè {n} byte bằng số 0 và xoá {p}")
    ghi_nhat_ky("-", "xoa-tep-nhap", [], "xoa")
    return 0


LENH = {"kiem": lenh_kiem, "liet-ke": lenh_liet_ke, "xac-minh": lenh_xac_minh, "chay": lenh_chay, "nap": lenh_nap, "so-sanh": lenh_so_sanh, "ghi": lenh_ghi,
        "dat-khoa": lenh_dat_khoa, "khoi-phuc-khoa": lenh_khoi_phuc_khoa, "tao-tep-nhap": lenh_tao_tep_nhap, "xoa-tep-nhap": lenh_xoa_tep_nhap}


def bo_trong_lenh(argv):
    """Tên bó để ghi nhật ký cả khi lệnh lỗi (chỉ tên, không giá trị)."""
    a = argv[1:]
    if argv[0] == "chay":
        a = a[:a.index("--")] if "--" in a else a
        a = [x for j, x in enumerate(a) if "--tep" not in (x, a[j - 1] if j else "")]
    elif argv[0] in ("nap", "so-sanh", "ghi"):
        a = a[:1]
    elif argv[0] == "xac-minh":
        pass
    else:
        return []
    out = []
    for b in a:
        try:
            out.append(chuan_bo(b)[0])
        except Loi:
            out.append("(sai-ten)")
    return [b for b in out if not b.startswith("-")]


def main(argv):
    tk = os.environ.get("TSU_KV_TAI_KHOAN", "may-agent-doc")
    if argv[:1] == ["--tai-khoan"] and len(argv) > 1:
        tk, argv = argv[1], argv[2:]
    if not argv or argv[0] in ("-h", "--help") or argv[0] not in LENH:
        print(__doc__.strip())
        return 0 if argv[:1] in (["-h"], ["--help"]) else 2
    try:
        if tk == TK_KHOI_PHUC and argv[0] not in ("kiem", "dat-khoa", "khoi-phuc-khoa"):
            raise Loi(f"`{tk}` chỉ dùng qua `tsu-kho dien-tap` hoặc `tsu-kho khoi-phuc` (ADR-0073)")
        return LENH[argv[0]](tk, argv[1:])
    except Loi as e:
        bao(str(e))
        ghi_nhat_ky(tk, argv[0], bo_trong_lenh(argv), "loi")
        return 1
    except IndexError:
        bao("thiếu giá trị sau tham số (--bo/--luu) - xem `tsu-kv --help`")
        return 2
    except (subprocess.CalledProcessError, OSError) as e:
        bao(f"lỗi hệ thống: {type(e).__name__}")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
