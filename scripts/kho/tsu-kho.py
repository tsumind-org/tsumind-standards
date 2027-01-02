#!/usr/bin/env python3
"""tsu-kho - kho khoá ký, token, cấu hình ĐÃ MÃ HOÁ trên OneDrive (ADR-0060). KHÔNG BAO GIỜ in giá trị bí mật.

  tsu-kho cai-dat --goc <thư mục kho> --chu <age1...>   một lần mỗi máy: tạo khoá máy, khai người nhận khôi phục (khoá công khai của chủ dự án)
  tsu-kho them-may <tên> "<ssh-ed25519 ...>"            tin một máy khác (chỉ dùng khoá công khai lấy tại chỗ trên máy đó)
  tsu-kho them-may <tên> "<khoá>" --chi-ky              chỉ tin chữ ký của máy đó: dùng được mục nó ghi, nhưng nó KHÔNG mở được mục máy này cất về sau
  tsu-kho them-may <tên> "<khoá cũ>" --khoa-cu          máy hỏng ổ được dựng lại đúng tên cũ: nhận các bản nó ghi trước đó. KHÔNG dùng khi máy bị mất, bị trộm
  tsu-kho go-may <tên>                                  thôi tin một máy. Máy hỏng còn trong tay: cat-lai trước rồi gỡ. Máy bị mất, bị trộm: gỡ NGAY, KHÔNG cat-lai
  tsu-kho tao <mục> [--ban-moi] [--thay-may] -- <lệnh>               chạy lệnh tạo khoá, cất mọi tệp lệnh ghi vào thư mục $KHO_RA
  tsu-kho cat <mục> [--ban-moi] [--thay-may] <tệp>...                cất tệp có sẵn (không xoá tệp gốc)
  tsu-kho cat <mục> [--ban-moi] --bien <TEN>            cất một token đọc từ stdin
  tsu-kho cat-lai <mục>                                 cất lại bản mới nhất cho danh sách máy hiện tại (sau them-may; trước go-may chỉ khi máy hỏng còn trong tay)
  tsu-kho chay <mục> [--phien N] -- <lệnh>              chạy lệnh với tệp ở $KHO_VAO và biến đã cất bằng --bien hoặc trong tệp .env của mục
  tsu-kho van-tay <mục> [--phien N]                     in phần CÔNG KHAI suy từ khoá riêng đã cất (minisign/Tauri, chứng chỉ trong keystore PKCS12)
  tsu-kho doi-chieu <mục> --cong-khai <tệp> [--phien N] khoá đã cất có đúng là khoá mà tệp công khai nói tới không: 0 khớp, 1 LỆCH, 2 không kiểm được
  tsu-kho liet-ke [<owner>[/<repo>]]                    tên mục, phiên bản, máy ghi, ngày; mã 1 khi có mục MẤT hoặc chữ ký sai
  tsu-kho dien-tap [<owner>[/<repo>]] --ly-do "..."     thử mở mọi mục bằng khoá khôi phục, không ghi gì vào kho; mã 1 khi có mục không mở được
  tsu-kho khoi-phuc <mục>|--tat-ca --ly-do "..."        mở bằng khoá khôi phục rồi cất bản mới cho máy này (máy cũ hỏng hoặc mất). --thieu-may: không dừng vì thiếu máy, mục có bản của máy đó vẫn trượt
  tsu-kho cat-khoi-phuc --ly-do "..."                   cất bản mã hoá của khoá khôi phục vào kho, chỉ máy này mở được; dùng khi không vào được Bitwarden
  tsu-kho doi-chu <age1...> --ly-do "..."               đổi khoá khôi phục của máy này sang khoá đang ở ngăn riêng trong Bitwarden
                                                        máy không có quyền vào ngăn: thêm --khong-doi-chieu, chỉ với chuỗi age1... chủ dự án xác nhận
  tsu-kho khoa-may                                      in tên và khoá CÔNG KHAI của máy này, một dòng TSV
  tsu-kho kiem                                          mã 0 khi mọi BẢN còn chữ ký đúng, không mục nào mất, không có tệp lạ trong kho

<mục> = <owner>/<repo>/<loại>/<tên>, loại: ky-phat-hanh | ky-cap-nhat | token | cau-hinh | du-lieu
Tệp trong kho: <owner>/<repo>/<loại>/<repo>__<loại>__<tên>__v0001__<máy>__<UTC>.tar.age, kèm .sig
Khoá khôi phục (ADR-0073) ở ngăn riêng trong Bitwarden, chỉ bốn lệnh dien-tap, khoi-phuc, cat-khoi-phuc, doi-chu lấy ra; mỗi lần ghi nhật ký trước khi lấy.
"""
import argparse
import base64
import contextlib
import datetime
import fcntl
import hashlib
import io
import json
import os
import re
import resource
import shutil
import signal
import socket
import stat
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path

CH = Path.home() / ".config" / "tsumind-kho"
KHOA = CH / "may.key"
TIN = CH / "tin-cay.json"      # {"goc":, "may":, "chu": [age1...], "may_tin": {tên: khoá công khai}, "may_chi_ky": {tên: khoá, chỉ tin chữ ký}, "da_go"/"da_kiem": {đường dẫn: sha256}} - chỉ ở máy, không đọc từ OneDrive
THAY = CH / "da-thay.json"     # phiên bản cao nhất từng thấy của mỗi mục: chống kho bị lùi về bản cũ
SHM = Path("/dev/shm")
LOAI = ("ky-phat-hanh", "ky-cap-nhat", "token", "cau-hinh", "du-lieu")
LOAI_KP = "khoi-phuc"              # chỉ dành cho bản mã hoá của khoá khôi phục; lệnh thường không nhận
MUC_KP = f"tsumind-org/tsumind-infra/{LOAI_KP}/khoa-khoi-phuc"
NHAT_KY_KP = Path.home() / ".local" / "state" / "tsumind" / "khoi-phuc-nhat-ky.tsv"
TEN = r"[A-Za-z0-9](?:[A-Za-z0-9.-]{0,62}[A-Za-z0-9])?"
MAU = re.compile(rf"^(?P<repo>{TEN})__(?P<loai>{'|'.join((*LOAI, LOAI_KP))})__(?P<ten>{TEN})__v(?P<v>\d{{4}})__(?P<may>{TEN})__(?P<luc>\d{{8}}T\d{{6}}Z)\.tar\.age$")
BIEN = re.compile(r"^[A-Z][A-Z0-9_]{1,63}$")
# Biến làm lệnh chạy mã khác hoặc gọi sang đích khác cạnh token: cùng danh sách với tsu-kv, thêm biến của riêng công cụ này.
BIEN_CAM = re.compile(r"(HOME|IFS|ENV|SHELL|SHELLOPTS|PS4|PROMPT_COMMAND|EDITOR|VISUAL|PAGER|LESSOPEN|LESSCLOSE|BROWSER|ZDOTDIR|SSH_ASKPASS|RUSTC|[A-Z]*FLAGS"
                      r"|(BASH|LD|DYLD|GIT|SSL|CURL|XDG|NPM_CONFIG|TSU_KV|KHO)_[A-Z0-9_]*|(PYTHON|PERL|RUBY)[A-Z0-9_]*|BASHOPTS|NODE_(EXTRA_CA_CERTS|TLS_REJECT_UNAUTHORIZED)"
                      r"|[A-Z]+_CA_BUNDLE|OPENSSL_(CONF|MODULES)|CARGO_HOME|GH_(CONFIG_DIR|EDITOR|PAGER)|(GH|DOCKER)_HOST"
                      r"|([A-Z0-9_]*_)?(OPTIONS|WRAPPER|PROXY|BASE_URL|ENDPOINT_URL)|[A-Z0-9_]*PATH)", re.I)
# Lệnh chỉ để xem nội dung. Đây là rào chống sơ ý, không phải ranh giới bảo mật.
LENH_XEM = {"cat", "less", "more", "head", "tail", "env", "printenv", "set", "export", "declare", "echo", "printf", "xxd", "od", "hexdump",
            "strings", "base64", "grep", "awk", "sed", "bat", "nl", "tac", "cp", "mv", "tee"}
NS = "tsu-kho"
TOI_DA = 50 * 1024 * 1024
TIN_HIEU = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP, signal.SIGQUIT)
# desktop.ini do Windows tự tạo: chỉ bỏ qua khi mọi dòng đúng khuôn này
INI = re.compile(r"\s*(\[(\.ShellClassInfo|ViewState)\]|(IconResource|IconFile|IconIndex|ConfirmFileOp|LocalizedResourceName|Mode|Vid|FolderType)=[^\r\n]{0,200})?\s*")


class Loi(Exception):
    pass


class KhongMo(Loi):
    """Tệp nguyên vẹn nhưng không mã hoá cho máy này."""


class MayDaGo(Loi):
    """Tệp có chữ ký đúng lúc gỡ máy ghi nó. Giữ chỗ số bản, nhưng không dùng nội dung nữa."""


def chay_lenh(lenh, vao=None):
    r = subprocess.run(lenh, input=vao, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode:
        ds = [d for d in r.stderr.decode("utf-8", "replace").splitlines() if d.strip() and "report unexpected or unhelpful errors" not in d]
        raise Loi(f"{Path(lenh[0]).name} trượt: {' / '.join(ds)[-300:] or 'không rõ'}")
    return r.stdout


def ghi_json(p, d):
    ghi_tep(p, json.dumps(d, ensure_ascii=False, indent=1).encode("utf-8"))


def ghi_tep(p, du):
    """Ghi nguyên tử. Tên tạm ngẫu nhiên, mở bằng O_EXCL và O_NOFOLLOW nên không đi theo liên kết có sẵn."""
    h, tam = tempfile.mkstemp(prefix=".dang-ghi.", dir=p.parent)
    try:
        with os.fdopen(h, "wb") as f:
            f.write(du)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tam, p)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tam)
        raise


def doc_json(p):
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
        if isinstance(d, dict):
            return d
    except ValueError:
        pass
    raise Loi(f"{p} hỏng. Dừng để không mất dấu phiên bản: chủ dự án xem lại tệp này.")


_giu = False


@contextlib.contextmanager
def chan_tin_hieu():
    """Tín hiệu tới trong khối này thì chờ tới khi ra, để không để lại tệp dở trong kho."""
    cu = signal.pthread_sigmask(signal.SIG_BLOCK, TIN_HIEU)
    try:
        yield
    finally:
        signal.pthread_sigmask(signal.SIG_SETMASK, cu)


@contextlib.contextmanager
def khoa_may():
    """Một tiến trình một lúc được sửa trạng thái của máy; gọi lồng nhau thì không tự khoá mình."""
    global _giu
    if _giu:
        yield
        return
    with open(CH / ".khoa", "w") as h:
        fcntl.flock(h, fcntl.LOCK_EX)
        _giu = True
        try:
            yield
        finally:
            _giu = False


def that(goc, *phan):
    """Đường dẫn trong kho, từ chối nếu một đoạn nào là liên kết (tệp sẽ nằm ngoài kho)."""
    p = Path(goc)
    for x in phan:
        p = p / x
        if p.is_symlink():
            raise Loi(f"{p} là liên kết, không phải thư mục hay tệp thật của kho. Không dùng.")
    return p


def doc_tin():
    try:
        d = doc_json(TIN)
    except FileNotFoundError:
        raise Loi("Máy này chưa cài kho: tsu-kho cai-dat --goc <thư mục> --chu <age1...>")
    if not Path(d["goc"]).is_dir():
        raise Loi(f"Không thấy thư mục kho {d['goc']} (OneDrive chưa chạy hoặc đã dời).")
    return d


def tach(muc):
    p = muc.split("/")
    if len(p) != 4 or (p[2] not in LOAI and muc != MUC_KP) or not all(re.fullmatch(TEN, x) and "__" not in x for x in p):
        raise Loi(f"Mục sai khuôn: {muc} (cần <owner>/<repo>/<{'|'.join(LOAI)}>/<tên>)")
    return p


def cac_ban(tin, muc):
    ow, repo, loai, ten = tach(muc)
    ra = []
    td = that(tin["goc"], ow, repo, loai)
    for f in td.iterdir() if td.is_dir() else []:
        m = MAU.match(f.name)
        if m and m["repo"] == repo and m["ten"] == ten and m["loai"] == loai and not f.is_dir():  # thư mục mang tên bản: `kiem` báo
            ra.append((int(m["v"]), f))
    return sorted(ra)


def doc_thay():
    return doc_json(THAY) if THAY.exists() else {}


def nho(muc, v):
    with khoa_may():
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


def nguoi_nhan(tin):
    """Khoá được mở mục cất mới: khoá khôi phục và mọi máy đã tin, trừ máy chỉ tin chữ ký."""
    chi_ky = tin.get("may_chi_ky", {})  # tên nằm ở cả hai trường (bản cũ thêm lại) thì theo phía hẹp hơn
    return tin["chu"] + sorted(k for t, k in tin["may_tin"].items() if t not in chi_ky and k not in chi_ky.values())


def dung_ky(tin, f, may, khoa, du):
    """Chữ ký của tệp có đúng là của khoá này không."""
    sig = that(f.parent, f.name + ".sig")
    if not sig.is_file():
        raise Loi(f"{f.name}: thiếu chữ ký")
    with tempfile.TemporaryDirectory(dir=CH) as t:
        (Path(t) / "ds").write_text(f'{may} namespaces="{NS}" {khoa}\n')
        (Path(t) / "sig").write_bytes(sig.read_bytes())
        try:
            chay_lenh(["ssh-keygen", "-Y", "verify", "-f", f"{t}/ds", "-I", may, "-n", NS, "-s", f"{t}/sig"], noi_dung_ky(ten_ky(f, tin), du))
        except Loi:
            raise Loi(f"{f.name}: chữ ký SAI, tệp có thể đã bị thay. Không dùng. Nếu máy '{may}' vừa được dựng lại thì xem scripts/kho/README.md mục 3.")


def kiem_ky(tin, f):
    """Kiểm chữ ký của máy đã tin. Trả nội dung mã hoá đã kiểm, để kiểm và giải mã dùng cùng một lần đọc."""
    duong = that(tin["goc"], *f.relative_to(tin["goc"]).parts)
    may = MAU.match(f.name)["may"]
    du = duong.read_bytes()
    bam = hashlib.sha256(du).hexdigest()
    if tin.get("da_go", {}).get(ten_ky(f, tin)) == bam:
        raise MayDaGo(f"{f.name}: do máy '{may}' ghi trước khi bị gỡ. Không dùng; cất bản mới bằng --ban-moi.")
    if tin.get("da_kiem", {}).get(ten_ky(f, tin)) == bam:
        return du  # đã kiểm bằng khoá cũ của máy dựng lại (them-may --khoa-cu)
    # Để riêng, không nằm trong may_tin: bản tsu-kho cũ sẽ báo chưa được tin chứ không mã hoá cho máy đó.
    khoa = {**tin.get("may_chi_ky", {}), **tin["may_tin"]}.get(may)
    if not khoa:
        raise Loi(f"{f.name}: máy '{may}' chưa được tin. Máy mới thì them-may; bản về muộn của máy đã gỡ thì xem scripts/kho/README.md mục 3.")
    dung_ky(tin, f, may, khoa, du)
    return du


def giai_ma(tin, f, du):
    try:
        return chay_lenh(["age", "-d", "-i", str(KHOA)], du)
    except Loi as e:
        # Tệp do chính máy này ghi thì luôn phải mở được: không mở được là khoá máy đã đổi, phải báo lỗi.
        # Trừ bản ghi trước khi máy được dựng lại với đúng tên cũ: đã kiểm bằng khoá cũ nên nằm trong da_kiem.
        cu = tin.get("da_kiem", {}).get(ten_ky(f, tin)) == hashlib.sha256(du).hexdigest()
        if "no identity matched" in str(e) and (cu or MAU.match(f.name)["may"] != tin["may"]):
            raise KhongMo(f"{f.name}: không mã hoá cho máy này. Hoặc mục cất trước khi máy được tin (chạy cat-lai ở máy mở được), "
                         "hoặc máy này chỉ được tin chữ ký (hỏi chủ dự án, đừng cat-lai).")
        raise Loi(f"{f.name}: {e}")


def mo(tin, f):
    return giai_ma(tin, f, kiem_ky(tin, f))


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


def ban_ke_tiep(tin, muc, ban_moi, thay_may=False):
    """Mọi phép kiểm trước khi cất. Số bản chỉ tính từ tệp có chữ ký đúng: tên tệp thì ai vào được OneDrive cũng đặt được."""
    ds = cac_ban(tin, muc)
    for _, f in ds:
        with contextlib.suppress(MayDaGo):
            kiem_ky(tin, f)
    if ds and not ban_moi:
        raise Loi(f"{muc} đã có v{ds[-1][0]:04d}. Dùng lại bằng 'chay'; thật sự thay thì thêm --ban-moi (bản cũ vẫn được giữ).")
    chu_muc = MAU.match(ds[-1][1].name)["may"] if ds else None
    if chu_muc in tin.get("may_chi_ky", {}) and not thay_may:
        raise Loi(f"{muc}: bản mới nhất do máy {chu_muc} ghi, mà máy này chỉ tin chữ ký của nó. Cất từ đây thì {chu_muc} mất quyền mở mục của chính mình: "
                  f"hãy làm việc này ở {chu_muc}. Chỉ khi máy đó hỏng hoặc thôi dùng mục này thì thêm --thay-may.")
    thay = doc_thay().get(muc, 0)
    if thay and not ds:
        raise Loi(f"{muc}: máy này từng thấy v{thay:04d} nhưng kho không còn. Chờ OneDrive đồng bộ hoặc khôi phục từ thùng rác OneDrive.")
    v = max(ds[-1][0] if ds else 0, thay) + 1
    if v > 9999:
        raise Loi(f"{muc}: hết số bản.")
    return v


def cat_vao(muc, tep, ban_moi, thay_may=False, nhan_rieng=None):
    ow, repo, loai, ten = tach(muc)
    if not tep:
        raise Loi("Không có tệp nào để cất.")
    if any(len(d) == 0 for d in tep.values()):
        raise Loi("Có tệp rỗng, không cất.")
    if ".env" in tep:
        bao_bo(doc_env(tep[".env"])[1], "được cất nguyên vẹn trong tệp, nhưng 'chay' sẽ không nạp vào môi trường")
    bao_bo([k for k, du in tep.items() if k.startswith(".bien/") and not bien_dung(k[6:], du)], "được cất, nhưng 'chay' sẽ không nạp vào môi trường")
    with khoa_may():
        tin = doc_tin()  # đọc trong khoá: danh sách tin có thể vừa đổi khi đang chờ
        v = ban_ke_tiep(tin, muc, ban_moi, thay_may)
        luc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        for i in range(1, 4):
            that(tin["goc"], *(ow, repo, loai)[:i]).mkdir(exist_ok=True)
        f = that(tin["goc"], ow, repo, loai, f"{repo}__{loai}__{ten}__v{v:04d}__{tin['may']}__{luc}.tar.age")
        sig = f.with_name(f.name + ".sig")
        ro = dong_goi(tep)
        nn = [x for k in (nhan_rieng or nguoi_nhan(tin)) for x in ("-r", k)]
        du = chay_lenh(["age", *nn], ro)
        with tempfile.TemporaryDirectory(dir=CH) as t:
            (Path(t) / "nd").write_bytes(noi_dung_ky(ten_ky(f, tin), du))
            chay_lenh(["ssh-keygen", "-q", "-Y", "sign", "-f", str(KHOA), "-n", NS, f"{t}/nd"])
            ky = (Path(t) / "nd.sig").read_bytes()
        with chan_tin_hieu():
            try:
                ghi_tep(sig, ky)  # chữ ký trước, tệp chính sau cùng
                ghi_tep(f, du)
                if mo(tin, f) != ro:
                    raise Loi("Đọc lại không khớp bản gốc.")
            except BaseException:
                for x in (f, sig):  # chỉ hai tệp của chính lượt này; tên có giờ và số bản mới nên không trùng bản cũ
                    with contextlib.suppress(OSError):
                        x.unlink()
                print("Lượt cất này trượt, không có gì mới trong kho.", file=sys.stderr)
                raise
            try:
                nho(muc, v)
            except (Loi, OSError) as e:  # đã cất xong: không được báo trượt, kẻo người gọi tạo khoá khác
                print(f"LƯU Ý  đã cất, nhưng không ghi được dấu phiên bản trên máy: {e}", file=sys.stderr)
    print(f"Đã cất {muc} v{v:04d}: {len(tep)} tệp, đọc lại khớp.")


def gia_tri(s, i):
    """Đọc một giá trị kiểu shell từ vị trí i tới hết dòng ở ngoài dấu nháy. Trả (chữ thô, vị trí sau dòng, đã đóng nháy)."""
    dau, nhay = i, ""
    while i < len(s):
        c = s[i]
        if c == "\\" and nhay != "'":
            i += 2
            continue
        if nhay:
            nhay = "" if c == nhay else nhay
        elif c in "'\"":
            nhay = c
        elif c == "\n":
            break
        elif c == "#" and s[i - 1] in " \t":
            i = s.find("\n", i)
            i = len(s) if i < 0 else i
            break
        i += 1
    i = min(i, len(s))
    return s[dau:i].strip(), i + 1, not nhay


def so_dong(s, dau, cuoi, dong, dong_nhay):
    them = s[dau:cuoi].rstrip("\n").count("\n")
    return f"dòng {dong}" + (f"-{dong + them}" if them else "") + ("" if dong_nhay else " (nháy không đóng)")


def bien_dung(ten, du):
    return bool(BIEN.fullmatch(ten)) and not BIEN_CAM.fullmatch(ten) and b"\0" not in du


def doc_env(du):
    """(biến nạp được, tên hoặc số dòng bị bỏ). Không nạp cách viết mà các công cụ hay hiểu khác nhau (`$`, `\\`, nháy lồng, nhiều dòng, chú thích cuối dòng); phần đó dùng thẳng $KHO_VAO/.env.

    Giá trị nhiều dòng bị bỏ cả khối: các dòng bên trong không được coi là biến, cũng không được in ra như tên biến.
    Chỉ in tên của biến điều khiển tiến trình; còn lại in số dòng, vì "tên" có thể là mẩu của một giá trị bị xuống dòng.
    """
    ra, bo = {}, []
    try:
        s = du.decode("utf-8").replace("\r\n", "\n")
    except UnicodeDecodeError:
        return {}, ["cả tệp (không phải UTF-8)"]
    mau = re.compile(r"[ \t]*(?:#[^\n]*|(?:export[ \t]+)?([A-Za-z_][A-Za-z0-9_]*)[ \t]*=[ \t]*|)")
    i = dem = 0
    dong = 1
    while i < len(s):
        dong, dem = dong + s.count("\n", dem, i), i
        m = mau.match(s, i)
        k = m[1]
        if not k:
            j = s.find("\n", i)
            j = len(s) if j < 0 else j
            if s[m.end():j].strip():
                _, j, dong_nhay = gia_tri(s, m.end())
                j -= 1
                bo.append(so_dong(s, i, j, dong, dong_nhay))
            i = j + 1
            continue
        dau = i
        g, i, dong_nhay = gia_tri(s, m.end())
        if g[:1] == "'":
            hop_le, g = g.count("'") == 2 and g[-1] == "'", g[1:-1]
        elif g[:1] == '"':
            hop_le, g = g.count('"') == 2 and g[-1] == '"' and not re.search(r"[\\$`]", g), g[1:-1]
        else:
            hop_le = not re.search(r"[\s\\$`'\"]", g)
        if not dong_nhay or not hop_le or re.search(r"[\0\n\r]", g) or BIEN_CAM.fullmatch(k):
            bo.append(k if BIEN_CAM.fullmatch(k) else so_dong(s, dau, i - 1, dong, dong_nhay))
            ra.pop(k, None)
        else:
            ra[k] = g
    return ra, bo


def bien_cua(d):
    """Biến nạp cho lệnh con: tệp .env, và thư mục .bien (mỗi tệp một biến, giữ nguyên từng byte trừ một dấu xuống dòng ở cuối)."""
    ra, bo = doc_env((d / ".env").read_bytes()) if (d / ".env").is_file() else ({}, [])
    for f in sorted((d / ".bien").iterdir()) if (d / ".bien").is_dir() else []:
        du = f.read_bytes() if f.is_file() else b"\0"
        if bien_dung(f.name, du):
            ra[f.name] = os.fsdecode(du.removesuffix(b"\n"))
        else:
            bo.append(f".bien/{f.name}")
    return ra, bo


def bao_bo(bo, sao):
    if bo:
        print(f"LƯU Ý  biến: {', '.join(bo)} {sao} (biến điều khiển tiến trình, tên sai, hoặc cách viết mơ hồ). Công cụ đọc được tệp thì dùng thẳng tệp trong $KHO_VAO.", file=sys.stderr)


def don_sot():
    """Lượt trước bị SIGKILL hay mất điện thì khoá đã giải mã còn trong bộ nhớ: xoá thư mục không còn tiến trình tsu-kho làm chủ."""
    for d in SHM.glob("tsu-kho.*"):
        p = d.name.split(".")
        try:
            st = d.lstat()
        except FileNotFoundError:  # lượt khác vừa dọn xong
            continue
        if not stat.S_ISDIR(st.st_mode) or st.st_uid != os.getuid() or len(p) != 3 or not p[1].isdigit():
            continue
        try:
            if b"tsu-kho" in Path(f"/proc/{p[1]}/cmdline").read_bytes():
                continue
        except (FileNotFoundError, ProcessLookupError):
            pass
        xoa_tam(d)
        print(f"Đã dọn khoá đã giải mã còn sót của lượt trước: {d.name}", file=sys.stderr)


def xoa_tam(d):
    subprocess.run(["chmod", "-R", "u+rwX", "--", str(d)], stderr=subprocess.DEVNULL)
    shutil.rmtree(d, ignore_errors=True)
    if d.exists():
        print(f"CHƯA DỌN HẾT khoá đã giải mã: xoá tay {d}", file=sys.stderr)


def _dung(n, _):
    for s in TIN_HIEU:  # từ đây không tín hiệu nào cắt ngang được việc dọn
        signal.signal(s, signal.SIG_IGN)
    sys.exit(128 + n)


@contextlib.contextmanager
def tam_ram():
    """Thư mục tạm trong bộ nhớ (tmpfs), luôn xoá khi ra, kể cả khi nhận nhiều tín hiệu liền nhau."""
    if chay_lenh(["stat", "-f", "-c", "%T", str(SHM)]).strip() != b"tmpfs":
        raise Loi("/dev/shm không phải bộ nhớ tạm - dừng, không ghi khoá ra ổ.")
    don_sot()
    signal.pthread_sigmask(signal.SIG_BLOCK, TIN_HIEU)
    d = None
    try:
        for s in TIN_HIEU:
            signal.signal(s, _dung)
        d = Path(tempfile.mkdtemp(prefix=f"tsu-kho.{os.getpid()}.", dir=SHM))
        signal.pthread_sigmask(signal.SIG_UNBLOCK, TIN_HIEU)
        yield d
    finally:
        for s in TIN_HIEU:
            signal.signal(s, signal.SIG_IGN)
        signal.pthread_sigmask(signal.SIG_UNBLOCK, TIN_HIEU)
        if d:
            xoa_tam(d)


def chay_con(lenh, env):
    """Lệnh chạy ở nhóm riêng: công cụ bị dừng thì dừng cả các tiến trình cháu trước khi xoá khoá."""
    signal.pthread_sigmask(signal.SIG_BLOCK, TIN_HIEU)  # tín hiệu tới lúc đang khởi chạy thì chờ, để không sót tiến trình con
    try:
        p = subprocess.Popen(lenh, env=env, start_new_session=True, preexec_fn=lambda: signal.pthread_sigmask(signal.SIG_SETMASK, ()))
    except BaseException:
        signal.pthread_sigmask(signal.SIG_UNBLOCK, TIN_HIEU)
        raise
    try:
        signal.pthread_sigmask(signal.SIG_UNBLOCK, TIN_HIEU)
        return p.wait()
    except BaseException:
        for s, cho in ((signal.SIGTERM, 5), (signal.SIGKILL, 5)):
            with contextlib.suppress(ProcessLookupError):
                os.killpg(p.pid, s)
            with contextlib.suppress(subprocess.TimeoutExpired):
                p.wait(cho)
        raise


def kiem_lenh(lenh):
    if not lenh:
        raise Loi("Thiếu lệnh sau dấu --")
    if Path(lenh[0]).name in LENH_XEM:
        raise Loi(f"'{lenh[0]}' chỉ để xem hoặc chép nội dung. Chạy thẳng công cụ ký hoặc triển khai.")


def tao(muc, lenh, ban_moi, thay_may=False):
    tin = doc_tin()
    tach(muc)
    kiem_lenh(lenh)
    ban_ke_tiep(tin, muc, ban_moi, thay_may)  # kiểm hết trước khi chạy: lệnh có thể đã đổi khoá trên nền tảng rồi mới biết không cất được
    with khoa_may(), chan_tin_hieu():  # ghi được vào kho rồi mới chạy lệnh
        h, thu = tempfile.mkstemp(prefix=".dang-ghi.", dir=tin["goc"])
        try:
            os.write(h, bytes(65536))
            os.fsync(h)
        finally:
            os.close(h)
            os.unlink(thu)
    with tam_ram() as d:
        ma = chay_con(lenh, {**os.environ, "KHO_RA": str(d)})
        if ma:
            raise Loi(f"Lệnh tạo khoá trượt, mã {ma}. Không cất gì.")
        tep = gom(d)
        for lan in range(1, 4):  # khoá vừa tạo chỉ có trong bộ nhớ: thử lại trước khi bỏ
            try:
                return cat_vao(muc, tep, ban_moi, thay_may)
            except (Loi, OSError) as e:
                if lan == 3:
                    raise Loi(f"{e}. Khoá vừa tạo ĐÃ MẤT; lệnh có đổi gì trên nền tảng thì phải tạo lại.")
                time.sleep(2)


def gom(d):
    ra = {}
    for f in sorted(Path(d).rglob("*")):
        if f.is_symlink() or not (f.is_file() or f.is_dir()):
            raise Loi(f"Không cất liên kết hay tệp đặc biệt: {f.name}")
        if f.is_file():
            ra[f.relative_to(d).as_posix()] = f.read_bytes()
    return ra


def cat(muc, tep, bien, ban_moi, thay_may=False):
    if bien:
        if tep or not BIEN.fullmatch(bien) or BIEN_CAM.fullmatch(bien):
            raise Loi("--bien nhận một tên biến dạng TEN_TOKEN, không đi kèm tệp.")
        if sys.stdin.isatty():
            import getpass
            g = getpass.getpass("Dán giá trị (không hiện): ")
        else:
            g = sys.stdin.read()
        g = g.strip()
        if not g or "\n" in g:
            raise Loi("Giá trị rỗng hoặc có nhiều dòng.")
        if "\0" in g:
            raise Loi("Giá trị có byte rỗng, không dùng làm biến môi trường được.")
        return cat_vao(muc, {f".bien/{bien}": os.fsencode(g)}, ban_moi, thay_may)
    ra = {}
    for t in tep:
        p = Path(t)
        if p.is_symlink() or not p.is_file():
            raise Loi(f"Không phải tệp thường: {t}")
        if p.name in ra:
            raise Loi(f"Hai tệp trùng tên: {p.name}")
        ra[p.name] = p.read_bytes()
    cat_vao(muc, ra, ban_moi, thay_may)


def cat_lai(muc, thay_may=False):
    tin = doc_tin()
    with khoa_may():
        _, f = chon(tin, muc)
        m = MAU.match(f.name)
        print(f"Bản nguồn: v{m['v']} do máy {m['may']} ghi lúc {m['luc']}. Máy đó có thể đã bị chiếm thì đừng tin bản này.")
        with tarfile.open(fileobj=io.BytesIO(mo(tin, f))) as g:
            cat_vao(muc, {i.name: g.extractfile(i).read() for i in g if i.isfile()}, True, thay_may)


def chay(muc, lenh, phien):
    kiem_lenh(lenh)
    tin = doc_tin()
    v, f = chon(tin, muc, phien)
    ro = mo(tin, f)
    with tam_ram() as d:
        with tarfile.open(fileobj=io.BytesIO(ro)) as t:
            t.extractall(d, filter="data")
        env = {**os.environ, "KHO_VAO": str(d)}
        bien, bo = bien_cua(d)
        bao_bo(bo, "không được nạp vào môi trường")
        env.update(bien)
        nho(muc, v)
        CH.joinpath("nhat-ky.tsv").open("a").write(f"{datetime.datetime.now().astimezone().isoformat(timespec='seconds')}\tchay\t{muc}\tv{v:04d}\t{Path(lenh[0]).name}\n")
        ma = chay_con(lenh, env)
    return ma if ma >= 0 else 128 - ma


MINISIGN = re.compile(r"(?<![0-9A-Za-z+/])(?:dW50cnVzdGVkIGNvbW1lbnQ6[0-9A-Za-z+/]{60,1000}|RW[0-9A-Za-z+/]{54,1000})={0,2}(?![0-9A-Za-z+/=])")  # bản Tauri bọc thêm base64, hoặc dòng thô


# --- Suy phần công khai từ khoá riêng: chỉ phần công khai được in, khoá riêng và mật khẩu chỉ ở bộ nhớ của tiến trình này ---

def b64(chuoi):
    try:
        return base64.b64decode(chuoi, validate=True)
    except ValueError:
        return b""


def chuan(du):
    """Văn bản để dò khoá: giải UTF-16 có BOM, đổi \\n viết bằng chữ thành xuống dòng thật. Không bao giờ trượt."""
    chu = du.decode("utf-16" if du[:2] in (b"\xff\xfe", b"\xfe\xff") else "latin-1", "replace")
    return chu.replace("\\r", "\n").replace("\\n", "\n").replace("\\/", "/")


def boc_base64(du, sau=3):
    """Dữ liệu mã hoá base64 nằm trong một tệp (keystore trong .env, khoá bọc nhiều lớp, khoá ngắt dòng), kể cả lồng nhau."""
    chu = re.sub(r"-----BEGIN ([A-Z ]*(?:PRIVATE KEY|PUBLIC KEY|CERTIFICATE|CERTIFICATE REQUEST))-----.*?-----END \1-----", "", chuan(du), flags=re.S)
    # Hai cách đọc: từng dòng riêng, và ghép các dòng liền nhau. Ghép nhầm thì cách kia vẫn thấy.
    # Chặn đầu (?<!...) là bắt buộc: thiếu nó, một dòng base64 dài được thử lại từ mọi vị trí (16 KB mất một phút).
    co = set(re.findall(r"[0-9A-Za-z+/]{200,}={0,2}", chu))
    co |= {re.sub(r"\s+", "", x) for x in re.findall(r"(?<![0-9A-Za-z+/])(?:[0-9A-Za-z+/]{40,}\r?\n[ \t]*)+[0-9A-Za-z+/]+={0,2}", chu)}
    ra = []
    for x in sorted(co):
        r = b64(x + "=" * (-len(x) % 4))
        if r:
            ra += [r, *(boc_base64(r, sau - 1) if sau else [])]
    return ra


def chuoi_trong(du):
    """[(tên, giá trị)] có thể là khoá hoặc mật khẩu trong một tệp: cả tệp, từng dòng, phần sau dấu =, mọi chuỗi trong JSON."""
    try:
        chu = du.decode("utf-8-sig")
    except UnicodeDecodeError:
        return []
    ra = [("", chu.strip())]
    with contextlib.suppress(ValueError, RecursionError):
        cho = [("", json.loads(chu))]
        while cho:
            k, x = cho.pop()
            if isinstance(x, dict):
                cho += [(str(a), b) for a, b in x.items()]
            elif isinstance(x, list):
                cho += [(k, b) for b in x]
            elif isinstance(x, str):
                ra.append((k, x))
        return ra
    for d in chu.splitlines():
        d = d.strip()
        k, co, g = d.partition("=")
        ra.append(("", d))
        if co:
            g = g.strip()
            ra.append((k.strip(), g[1:-1] if len(g) > 1 and g[0] == g[-1] and g[0] in "'\"" else g))
    return ra


def minisign_trong(ds, dai, dau):
    """Các khối minisign đúng độ dài và phần đầu trong danh sách chuỗi; khoá của Tauri bọc thêm một lớp base64."""
    ra = set()
    for _, x in ds:
        if len(x) > 4096:
            continue
        r = b64(x)
        if r.startswith(b"untrusted comment:"):
            dong = r.decode("utf-8", "replace").splitlines()
            r = b64(dong[1].strip()) if len(dong) > 1 else b""
        if len(r) == dai and re.match(dau, r, re.S):
            ra.add(r)
    return ra


def scrypt_sodium(mk, muoi, ops, mem):
    """Tham số theo crypto_pwhash_scryptsalsa208sha256 của libsodium, như minisign và Tauri dùng."""
    ops = max(ops, 32768)
    it_ops = ops < mem // 32
    tran = ops // 32 if it_ops else mem // 1024
    n = 1
    while n < 63 and (1 << n) <= tran // 2:
        n += 1
    p = 1 if it_ops else min(0x3FFFFFFF, (ops // 4) >> n) // 8
    if n > 20 or p != 1:  # minisign và Tauri đều ra p = 1; p lớn chỉ kéo dài thời gian mở
        raise Loi("Khoá minisign có tham số scrypt bất thường, không mở.")
    return hashlib.scrypt(mk.encode(), salt=muoi, n=1 << n, r=8, p=p, maxmem=(1 << n) * 1024 + (1 << 26), dklen=104)


def openssl(*a, vao, mk=None):
    """Trả stdout, hoặc None khi trượt. Mật khẩu đi qua ống riêng, không nằm ở dòng lệnh hay biến môi trường."""
    doc = None
    try:
        lenh = ["openssl", *a]
        if mk is not None:
            doc, ghi = os.pipe()
            with os.fdopen(ghi, "wb") as g:
                g.write(mk.encode() + b"\n")
            lenh += ["-passin", f"fd:{doc}"]
        r = subprocess.run(lenh, input=vao, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, pass_fds=[doc] if mk is not None else ())
        return r.stdout if r.returncode == 0 else None
    except FileNotFoundError:
        raise Loi("Thiếu openssl")
    finally:
        if doc is not None:
            os.close(doc)


def mo_minisign(r, mat_khau):
    """Khoá công khai (base64) của khoá riêng minisign; None khi không mật khẩu nào mở được."""
    for mk in mat_khau if r[2:4] == b"Sc" else [None]:
        ro = r[54:]
        if mk is not None:
            dong = scrypt_sodium(mk, r[6:38], int.from_bytes(r[38:46], "little"), int.from_bytes(r[46:54], "little"))
            ro = bytes(x ^ y for x, y in zip(ro, dong))
        kid, sk, tong = ro[:8], ro[8:72], ro[72:]
        if hashlib.blake2b(r[:2] + kid + sk, digest_size=32).digest() != tong and (mk is not None or any(tong)):
            continue
        # Suy lại từ hạt giống: nửa sau của sk chỉ là bản chép khoá công khai, có thể bị ghép sai.
        cong = openssl("pkey", "-inform", "DER", "-pubout", "-outform", "DER", vao=bytes.fromhex("302e020100300506032b657004220420") + sk[:32])
        if not cong or cong[-32:] != sk[32:]:
            raise Loi("Khoá minisign hỏng: nửa công khai không khớp nửa riêng.")
        return base64.b64encode(b"Ed" + kid + sk[32:]).decode()
    return None


def khoi_pem(du, loai):
    return re.findall(rb"-----BEGIN " + loai + rb"-----.+?-----END " + loai + rb"-----", du or b"", re.S)


def mo_pkcs12(du, mat_khau):
    """SHA-256 của các chứng chỉ CÓ khoá riêng đi kèm; None khi không mở được."""
    for mk in mat_khau:
        for cu in ((), ("-legacy",)):
            ra = openssl("pkcs12", "-nodes", *cu, vao=du, mk=mk)
            if ra is None:
                continue
            rieng = {openssl("pkey", "-pubout", vao=k) for k in khoi_pem(ra, rb"PRIVATE KEY")} - {None}
            return {hashlib.sha256(b64(b"".join(c.split(b"\n")[1:-1]))).hexdigest() for c in khoi_pem(ra, rb"CERTIFICATE") if openssl("x509", "-noout", "-pubkey", vao=c) in rieng}
    return None


def cong_khai_cua(muc, phien):
    """({(loại, giá trị): tên tệp}, [điều không kiểm được]) suy từ khoá RIÊNG trong mục, không tin tệp .pub để cạnh."""
    tin = doc_tin()
    v, f = chon(tin, muc, phien)
    with tarfile.open(fileobj=io.BytesIO(mo(tin, f))) as t:
        tep = {i.name: t.extractfile(i).read() for i in t if i.isfile()}
    nho(muc, v)
    # Mỗi khối base64 được xét như một tệp nữa trong mục.
    tep |= {f"{n} (base64 #{i})": r for n, d in list(tep.items()) for i, r in enumerate(boc_base64(d), 1)}
    chuoi = {n: chuoi_trong(d) for n, d in tep.items()}
    for n, d in tep.items():
        chuoi[n] += [("", x) for x in MINISIGN.findall(chuan(d))]
    # Tên có vẻ là mật khẩu thì thử trước: mỗi lần thử tốn vài giây với khoá Tauri, tới nửa phút với khoá do minisign sinh.
    ung = [(not re.search(r"pass|pw|mat|mk", f"{n} {k}", re.I), x) for n, ds in chuoi.items() for k, x in ds if len(x) <= 256 and "\n" not in x]
    mat_khau = list(dict.fromkeys(x for _, x in sorted(ung, key=lambda u: u[0])))[:24] + [""]
    ra, thieu, da_xet = {}, [], set()
    for n, du in tep.items():
        for r in minisign_trong(chuoi[n], 158, rb"Ed..B2") - da_xet:
            da_xet.add(r)
            k = mo_minisign(r, mat_khau)
            if k:
                ra.setdefault(("minisign", k), n)
            else:
                thieu.append(f"{n}: khoá minisign, không mật khẩu nào trong mục mở được")
        # Khoá riêng nằm ngoài các dạng đọc được thì phải nói ra: im lặng là báo KHỚP khi mục còn một khoá khác.
        if re.search(r"-----BEGIN [A-Z ]*PRIVATE KEY-----", chuan(du)):
            thieu.append(f"{n}: khoá riêng dạng PEM, chưa hỗ trợ")
        if du[:4] in (b"\xfe\xed\xfe\xed", b"\xce\xce\xce\xce"):
            thieu.append(f"{n}: keystore kiểu JKS cũ, chưa hỗ trợ (đổi sang PKCS12 bằng keytool -importkeystore)")
        elif du[:1] == b"\x30" and du[1:2] >= b"\x80" and not openssl("x509", "-inform", "DER", "-noout", "-pubkey", vao=du):  # DER: nhận theo nội dung, vì bản sao hay mang đuôi .bak
            ks = mo_pkcs12(du, mat_khau)
            for x in ks or ():
                ra.setdefault(("chung-chi", x), n)
            if not ks:
                thieu.append(f"{n}: keystore không mở được bằng mật khẩu trong mục, hoặc không có khoá riêng kèm chứng chỉ")
        elif "(base64 #" not in n and re.search(r"\.(jks|keystore|p12|pfx|bks)\b", n, re.I) \
                and not any(k.startswith(f"{n} (base64 #") and d[:1] in (b"\x30", b"\xfe", b"\xce") for k, d in tep.items()):  # a.jks.b64: phần bóc ra đã được xét
            thieu.append(f"{n}: tên là keystore nhưng không nhận ra định dạng")
    return ra, thieu


def nhan(loai, x):
    return f"minisign\tid {b64(x)[2:10][::-1].hex().upper()}\t{x}" if loai == "minisign" else f"chứng chỉ\tSHA-256\t{x}"


def van_tay(muc, phien):
    ra, thieu = cong_khai_cua(muc, phien)
    for (loai, x), n in sorted(ra.items()):
        print(f"{n}\t{nhan(loai, x)}")
    for x in thieu:
        print(f"KHÔNG KIỂM ĐƯỢC  {x}", file=sys.stderr)
    if not ra and not thieu:
        raise Loi("Mục không có khoá minisign hay keystore PKCS12 nào.")
    return 2 if thieu else 0


def doc_cong_khai(tep):
    """Đúng một khoá công khai trong tệp: khoá minisign, tauri.conf.json, chứng chỉ PEM, hoặc kết quả apksigner/keytool in ra."""
    du = Path(tep).read_bytes()
    if len(du) > 1 << 20:
        raise Loi(f"{tep}: lớn hơn 1 MB, không phải tệp khoá công khai. Không đối chiếu.")
    chu = chuan(du)
    ra = {("minisign", base64.b64encode(r).decode()) for r in minisign_trong(chuoi_trong(du) + [("", x) for x in MINISIGN.findall(chu)], 42, rb"Ed")}
    pem = khoi_pem(du, rb"CERTIFICATE")
    if du.count(b"-----BEGIN CERTIFICATE-----") != len(pem):
        raise Loi(f"{tep}: chứng chỉ bị cắt. Không đối chiếu.")
    for c in pem:
        der = openssl("x509", "-outform", "DER", vao=c + b"\n")
        if not der:
            raise Loi(f"{tep}: chứng chỉ hỏng. Không đối chiếu.")
        ra.add(("chung-chi", hashlib.sha256(der).hexdigest()))
    dong = [d for d in chu.splitlines() if "certificate SHA-256 digest" in d] or chu.splitlines()
    for d in dong:
        for x in re.findall(r"(?<![0-9A-Za-z:+/=])(?:[0-9A-Fa-f]{2}:){31}[0-9A-Fa-f]{2}(?![0-9A-Za-z:+/=])|(?<![0-9A-Za-z:+/=])[0-9A-Fa-f]{64}(?![0-9A-Za-z:+/=])", d):
            ra.add(("chung-chi", x.replace(":", "").lower()))
    if len(ra) != 1:
        raise Loi(f"{tep}: cần đúng một khoá công khai, thấy {len(ra)}. Không đối chiếu.")
    return ra.pop()


def doi_chieu(muc, tep, phien):
    can = doc_cong_khai(tep)
    co, thieu = cong_khai_cua(muc, phien)
    cung = [x for x in co if x[0] == can[0]]
    if thieu or len(cung) != 1:
        raise Loi(f"KHÔNG KIỂM ĐƯỢC, đừng ký. {'; '.join(thieu) or f'Mục có {len(cung)} khoá cùng loại, cần đúng một.'}")
    if cung[0] != can:
        print(f"LỆCH, KHÔNG ĐƯỢC KÝ.\n  tệp công khai:  {nhan(*can)}\n  khoá trong kho: {nhan(*cung[0])}\t({co[cung[0]]})")
        return 1
    print(f"KHỚP: {co[can]}\t{nhan(*can)}")
    return 0


def ini_cua_windows(f):
    try:
        du = f.read_bytes()[:4096]
        chu = du.decode("utf-16" if du[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")
        return f.stat().st_size <= 4096 and all(INI.fullmatch(d) for d in chu.splitlines())
    except (OSError, UnicodeDecodeError):
        return False


def moi_muc(tin):
    """(mục, {phiên: [tệp]}), và danh sách tệp lạ."""
    goc, muc, la = Path(tin["goc"]), {}, []
    for f in sorted(goc.rglob("*")):
        p = f.relative_to(goc).parts
        if not f.is_symlink() and ((f.is_dir() and not MAU.match(f.name)) or (f.name.lower() == "desktop.ini" and ini_cua_windows(f))):
            continue
        ten = f.name.removesuffix(".sig")
        m = MAU.match(ten)
        if f.is_symlink() or f.is_dir() or len(p) != 4 or not m or m["repo"] != p[1] or m["loai"] != p[2] or (ten != f.name and not f.with_name(ten).exists()):
            la.append("/".join(p))
        elif ten == f.name:
            muc.setdefault(f"{p[0]}/{p[1]}/{p[2]}/{m['ten']}", []).append((int(m["v"]), f))
    return muc, la


def liet_ke(loc):
    tin = doc_tin()
    with khoa_may():  # không quét giữa lúc lượt khác đang cất
        muc, _ = moi_muc(tin)
    ma = 0
    for k in sorted(set(muc) | set(doc_thay())):
        if loc and not (k + "/").startswith(loc.rstrip("/") + "/"):
            continue
        if k not in muc:
            print(f"{k}\tMẤT\tmáy này từng thấy v{doc_thay()[k]:04d}, kho không còn. KHÔNG tạo khoá mới thay vào.")
            ma = 1
            continue
        v, f = max(muc[k])
        m, ghi = MAU.match(f.name), ""
        try:
            chon(tin, k)
            kiem_ky(tin, f)
        except MayDaGo as e:
            ghi = f"\tLƯU Ý {e}"
        except (Loi, OSError) as e:
            ma, ghi = 1, f"\tLỖI {e}"
        print(f"{k}\tv{v:04d}\t{m['may']}\t{m['luc'][:8]}\t{len(muc[k])} bản{ghi}")
    return ma


def kiem():
    tin = doc_tin()
    don_sot()
    with khoa_may():
        muc, la = moi_muc(tin)
    loi = [f"tệp lạ trong kho (không mã hoá, sai tên hoặc là liên kết): {x}" for x in la]
    khong_mo = []
    for k in sorted(set(muc) | set(doc_thay())):
        try:
            v, moi = chon(tin, k)
        except (Loi, OSError) as e:
            loi.append(str(e))
            v = moi = None
        for _, f in sorted(muc.get(k, [])):  # mọi bản, vì bản cũ là thứ để lùi về
            try:
                mo(tin, f)
                if f == moi:
                    nho(k, v)
            except (KhongMo, MayDaGo) as e:
                khong_mo.append(str(e))
            except (Loi, OSError) as e:
                loi.append(str(e))
    for x in khong_mo:
        print(f"LƯU Ý  {x}")
    for x in loi:
        print(f"LỖI  {x}")
    print(f"tsu-kho: {len(muc)} mục, {sum(map(len, muc.values()))} bản, {len(loi)} lỗi, {len(khong_mo)} bản máy này không dùng được.")
    if tin.get("may_chi_ky"):
        print(f"Máy chỉ tin chữ ký, không mở được mục máy này cất: {', '.join(sorted(tin['may_chi_ky']))}")
    print("Chỉ kiểm thư mục trên máy này; biểu tượng OneDrive cho biết đã tải lên chưa.")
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
        tin = doc_json(TIN)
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
        tin = doc_tin()
        sai = 0
        for ds in moi_muc(tin)[0].values():
            for _, f in ds:
                if MAU.match(f.name)["may"] == may:
                    try:
                        kiem_ky(tin, f)
                    except (Loi, OSError):
                        sai += 1
        if sai:
            print(f"LƯU Ý  kho đã có {sai} bản mang tên máy {may} nhưng ký bằng khoá khác. Nếu đây là máy dựng lại sau khi hỏng ổ thì chạy: "
                  f'tsu-kho them-may {may} "<khoá công khai CŨ>" --khoa-cu. Nếu không phải thì chọn tên máy khác.')
    print(f"Khoá công khai của máy này (để máy khác chạy them-may): {khoa_cong_khai()}")


def khoa_may_in():
    """Một dòng `<tên máy><TAB><khoá công khai>` để ghi vào sổ khoá của bốn máy; chỉ đọc, không chạm khoá riêng."""
    print(f"{doc_tin()['may']}\t{khoa_cong_khai()}")
    return 0


def khoa_cong_khai():
    return " ".join(KHOA.with_name("may.key.pub").read_text().split()[:2])


def them_may(ten, khoa, chi_ky=False):
    khoa = " ".join(khoa.split()[:2])
    if not re.fullmatch(TEN, ten) or not re.fullmatch(r"ssh-ed25519 [A-Za-z0-9+/=]{68}", khoa):
        raise Loi("Tên máy hoặc khoá công khai sai khuôn (cần ssh-ed25519).")
    with khoa_may():
        tin = doc_tin()
        mo_duoc, chi = tin["may_tin"], tin.setdefault("may_chi_ky", {})
        if {**chi, **mo_duoc}.get(ten, khoa) != khoa:
            raise Loi(f"Máy {ten} đã có khoá khác. Chủ dự án xác nhận rồi chạy go-may trước.")
        if any(t != ten and k == khoa for t, k in [*mo_duoc.items(), *chi.items()]):
            raise Loi("Khoá này đã thuộc một máy khác trong danh sách tin.")
        if chi_ky and ten == tin["may"]:
            raise Loi("Không đặt --chi-ky cho chính máy này: nó sẽ không mở được mục của mình.")
        cu = ten in mo_duoc
        if ten in chi and not chi_ky:
            raise Loi(f"Máy {ten} đang chỉ được tin chữ ký. Muốn cho máy đó mở mục thì chủ dự án xác nhận, chạy go-may rồi them-may lại.")
        if chi_ky:
            mo_duoc.pop(ten, None)
        (chi if chi_ky else mo_duoc)[ten] = khoa
        ghi_json(TIN, tin)
    if chi_ky:
        print(f"Đã tin chữ ký của máy {ten}. Mục máy này cất từ giờ thì máy {ten} không mở được. Máy khác mở được mục này cũng phải đặt --chi-ky cho {ten}."
              + (" Mục cất trước đó thì máy đó vẫn mở được." if cu else ""))
        return
    print(f"Đã tin máy {ten}. Mục cất trước đó thì máy {ten} chưa mở được: chạy cat-lai cho mục máy đó cần.")


def khoa_cu_cua_may(ten, khoa):
    """Nhận các bản ĐANG có chữ ký đúng của khoá cũ, theo mã băm. Không tin khoá cũ cho bản nào về sau."""
    khoa = " ".join(khoa.split()[:2])
    if not re.fullmatch(TEN, ten) or not re.fullmatch(r"ssh-ed25519 [A-Za-z0-9+/=]{68}", khoa):
        raise Loi("Tên máy hoặc khoá công khai sai khuôn (cần ssh-ed25519).")
    with khoa_may():
        tin = doc_tin()
        tat_ca = {**tin.get("may_chi_ky", {}), **tin["may_tin"]}
        if ten not in tat_ca:
            raise Loi(f"Máy {ten} chưa được tin: chạy them-may với khoá MỚI của máy đó trước.")
        if khoa in tat_ca.values():
            raise Loi("Khoá này đang được tin, không phải khoá cũ.")
        nhan, sai = 0, []
        for ds in moi_muc(tin)[0].values():
            for _, f in ds:
                if MAU.match(f.name)["may"] != ten:
                    continue
                try:
                    du = that(tin["goc"], *f.relative_to(tin["goc"]).parts).read_bytes()
                    dung_ky(tin, f, ten, khoa, du)
                except (Loi, OSError):
                    with contextlib.suppress(Loi, OSError):
                        kiem_ky(tin, f)  # bản do khoá mới ký, hoặc đã nhận lượt trước
                        continue
                    sai.append(f.name)
                    continue
                bam = hashlib.sha256(du).hexdigest()
                tin.setdefault("da_kiem", {})[ten_ky(f, tin)] = bam
                if tin.get("da_go", {}).get(ten_ky(f, tin)) == bam:
                    del tin["da_go"][ten_ky(f, tin)]
                nhan += 1
        ghi_json(TIN, tin)
    for x in sai:
        print(f"TRƯỢT  {x}: không đúng chữ ký của khoá cũ lẫn khoá đang tin.")
    print(f"Đã nhận {nhan} bản máy {ten} ghi bằng khoá cũ. Khoá cũ không được tin cho bản nào khác.")
    return 1 if sai or not nhan else 0


def go_may(ten):
    with khoa_may():
        tin = doc_tin()
        if ten == tin["may"] or ten not in {**tin.get("may_chi_ky", {}), **tin["may_tin"]}:
            raise Loi(f"Không gỡ được '{ten}': là chính máy này, hoặc không có trong danh sách tin.")
        # Nhớ mã băm các bản đang có chữ ký đúng, để số bản đi tiếp được. Bản do khoá bị trộm ký về sau thì không có trong danh sách.
        for ds in moi_muc(tin)[0].values():
            for _, f in ds:
                if MAU.match(f.name)["may"] == ten:
                    with contextlib.suppress(Loi, OSError):
                        tin.setdefault("da_go", {})[ten_ky(f, tin)] = hashlib.sha256(kiem_ky(tin, f)).hexdigest()
        # Bản từng nhận qua --khoa-cu cũng thôi dùng, kể cả khi tệp đang tạm vắng mặt trong kho.
        for k in [k for k in tin.get("da_kiem", {}) if MAU.match(k.rsplit("/", 1)[-1])["may"] == ten]:
            tin.setdefault("da_go", {})[k] = tin["da_kiem"].pop(k)
        chi_ky = ten in tin.get("may_chi_ky", {})
        for ds in (tin["may_tin"], tin.get("may_chi_ky", {})):
            ds.pop(ten, None)
        ghi_json(TIN, tin)
        con = [k for k, ds in moi_muc(tin)[0].items() if MAU.match(max(ds)[1].name)["may"] == ten]
    print(f"Đã thôi tin máy {ten}. Máy đó vẫn mở được các bản đã cất trước đây: xoay token, và chạy cat-lai cho các mục còn dùng.")
    if chi_ky:
        print(f"Máy {ten} trước giờ chỉ được tin chữ ký: them-may lại thì phải kèm --chi-ky, nếu không nó mở được mọi mục cất về sau.")
    if con:
        print(f"Bản mới nhất do {ten} ghi nên không dùng được nữa, phải cất bản mới bằng --ban-moi: {', '.join(sorted(con))}")


def ghi_nhat_ky_kp(viec, nguon, ly_do, ket_qua):
    """Ghi được mới trả về: lượt lấy khoá khôi phục không có nhật ký thì không được chạy."""
    NHAT_KY_KP.parent.mkdir(parents=True, exist_ok=True)
    cot = [datetime.datetime.now().astimezone().isoformat(timespec="seconds"), doc_tin()["may"], viec, nguon, ly_do, ket_qua]
    h = os.open(NHAT_KY_KP, os.O_WRONLY | os.O_CREAT | os.O_APPEND | os.O_NOFOLLOW, 0o600)
    with os.fdopen(h, "a", encoding="utf-8") as f:
        f.write("\t".join(" ".join(x.split())[:200] for x in cot) + "\n")
        f.flush()
        os.fsync(f.fileno())


def voi_khoa(khoa, lenh, vao=None):
    """Chạy lệnh có tham số '@KHOA' là một ống chứa khoá: khoá không nằm trên dòng lệnh, trong môi trường hay trên ổ."""
    doc, ghi = os.pipe()
    try:
        os.write(ghi, khoa)  # dưới 100 byte nên không bao giờ đầy ống
        os.close(ghi)
        ghi = None
        r = subprocess.run([f"/dev/fd/{doc}" if x == "@KHOA" else x for x in lenh], input=vao or b"",
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, pass_fds=(doc,))
    finally:
        os.close(doc)
        if ghi is not None:
            os.close(ghi)
    if r.returncode:
        raise KhongMo("không mã hoá cho khoá khôi phục này") if b"no identity matched" in r.stderr else Loi(f"{lenh[0]} trượt (mã {r.returncode})")
    return r.stdout


def dung_khuon(khoa):
    khoa = khoa.strip()
    if not re.fullmatch(rb"AGE-SECRET-KEY-1[A-Z0-9]{58}", khoa):
        raise Loi("giá trị lấy được không đúng khuôn khoá riêng của age")
    return khoa


def khoa_tu_bitwarden(viec, ly_do):
    kv = Path.home() / ".local" / "bin" / "tsu-kv"
    if not kv.is_file():
        raise Loi("chưa cài tsu-kv")
    doc, ghi = os.pipe()
    try:
        r = subprocess.run([str(kv), "--tai-khoan", "may-khoi-phuc", "khoi-phuc-khoa", "--fd", str(ghi), "--viec", viec, "--ly-do", ly_do],
                           stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, pass_fds=(ghi,), timeout=180)
        os.close(ghi)
        ghi = None
        khoa = os.read(doc, 200)
    except subprocess.TimeoutExpired:
        raise Loi("Bitwarden không trả lời sau 3 phút")
    finally:
        os.close(doc)
        if ghi is not None:
            os.close(ghi)
    if r.returncode or not khoa:
        raise Loi(" ".join(r.stderr.decode("utf-8", "replace").split())[-300:] or f"tsu-kv trượt (mã {r.returncode})")
    return dung_khuon(khoa)


BO_QUA = "bỏ qua bản hỏng hoặc giả"


def khoa_tu_kho(tin, them):
    """Bản mã hoá trong kho OneDrive: chỉ máy đã chạy cat-khoi-phuc mở được. Bản nào bị bỏ qua thì báo và ghi vào `them`."""
    # Mỗi máy cất bản riêng cho nó, nên tìm bản của chính máy này trước: bản mới hơn của máy khác không chặn được.
    # Duyệt từ mới về cũ: tệp giả mang đúng tên máy này không qua được chữ ký thì dùng bản trước nó.
    # Khoá đã đổi thì bước so khoá chủ sẽ chặn.
    cua_minh = [f for _, f in cac_ban(tin, MUC_KP) if MAU.match(f.name)["may"] == tin["may"]]
    ro = loi = None
    for f in reversed(cua_minh):
        try:
            ro = mo(tin, f)
            break
        except KhongMo as e:  # nguyên vẹn, chỉ mã hoá cho khoá máy cũ: không phải tệp giả
            loi = loi or e
        except (Loi, OSError) as e:
            loi = loi or e
            them.append(f"{BO_QUA} {f.name}")
            print(f"LƯU Ý  {BO_QUA} {f.name}: {e}. Chạy `tsu-kho kiem` để xem ai đã đặt tệp này.", file=sys.stderr)
    if ro is None:
        if loi:
            raise loi
        ro = mo(tin, chon(tin, MUC_KP)[1])
    with tarfile.open(fileobj=io.BytesIO(ro)) as g:
        try:
            return dung_khuon(g.extractfile("khoa").read())
        except (KeyError, AttributeError):
            raise Loi("bản mã hoá trong kho thiếu tệp khoá")


def cong_khai_age(khoa):
    return voi_khoa(khoa, ["age-keygen", "-y", "@KHOA"]).decode("ascii", "replace").strip()


@contextlib.contextmanager
def khoa_khoi_phuc(viec, ly_do, nguon="tu-dong", chu=None):
    """Cho (khoá, nguồn đã dùng, danh sách ghi chú đưa vào nhật ký). Ghi nhật ký TRƯỚC khi lấy và sau khi xong; khoá không khớp khoá chủ của máy thì không dùng."""
    if not ly_do.strip():
        raise Loi("--ly-do không được trống: mỗi lần lấy khoá khôi phục phải ghi lý do.")
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))  # tiến trình chết giữa chừng thì không để bộ nhớ có khoá trên ổ
    tin = doc_tin()
    ghi_nhat_ky_kp(viec, nguon, ly_do, "BẮT ĐẦU")
    ket_qua, them = "TRƯỢT", []
    try:
        if nguon == "onedrive":
            khoa, dung = khoa_tu_kho(tin, them), "onedrive"
        else:
            try:
                khoa, dung = khoa_tu_bitwarden(viec, ly_do), "bitwarden"
            except (Loi, OSError) as e:
                if nguon == "bitwarden":
                    raise Loi(f"Không lấy được khoá khôi phục từ Bitwarden: {e}")
                print(f"LƯU Ý  không lấy được từ Bitwarden ({e}). Chuyển sang bản mã hoá trong kho.", file=sys.stderr)
                try:
                    khoa, dung = khoa_tu_kho(tin, them), "onedrive"
                except (Loi, OSError) as e2:
                    raise Loi(f"Không lấy được khoá khôi phục từ cả hai nơi. Kho: {e2}. Còn bản giấy chủ dự án giữ.")
        cong = cong_khai_age(khoa)
        if cong != (chu or tin["chu"][0]):
            raise Loi(f"LỆCH: khoá ở {dung} có phần công khai {cong}, cần {chu or tin['chu'][0]}. Không dùng. Chủ dự án xác nhận đổi khoá thì chạy doi-chu.")
        yield khoa, dung, them
        ket_qua = ", ".join([f"XONG ({dung})", *them])
    finally:
        try:
            ghi_nhat_ky_kp(viec, nguon, ly_do, ket_qua)
        except (Loi, OSError) as e:
            print(f"LƯU Ý  không ghi được dòng kết quả vào nhật ký: {e}", file=sys.stderr)


def trong_pham_vi(k, loc):
    """Mục của khách (xanuicam) chỉ đụng tới khi gọi đích danh."""
    if k == MUC_KP:
        return False
    return (k + "/").startswith(loc.rstrip("/") + "/") if loc else not k.startswith("xanuicam/")


def dien_tap(loc, ly_do, nguon):
    tin = doc_tin()
    with khoa_khoi_phuc("dien-tap", ly_do, nguon) as (khoa, dung, them), khoa_may():
        muc, _ = moi_muc(tin)
        chon_muc = [k for k in sorted(muc) if trong_pham_vi(k, loc)]
        dat = 0
        hong = [f"{k}: máy này từng thấy v{v:04d} nhưng kho không còn mục này. Xem thùng rác OneDrive."
                for k, v in sorted(doc_thay().items()) if k not in muc and trong_pham_vi(k, loc)]
        for k in chon_muc:
            try:
                f = chon(tin, k)[1]
                du = kiem_ky(tin, f)
                ro = voi_khoa(khoa, ["age", "-d", "-i", "@KHOA"], du)
                with contextlib.suppress(KhongMo):
                    if giai_ma(tin, f, du) != ro:
                        raise Loi("bản mở bằng khoá khôi phục khác bản mở bằng khoá máy")
                dat += 1
            except KhongMo as e:
                hong.append(f"{k}: {e}. Chạy cat-lai ở máy mở được mục này.")
            except (Loi, OSError) as e:
                hong.append(f"{k}: {e}")
        if nguon == "tu-dong":
            if dung != "bitwarden":
                hong.append("ngăn khôi phục trong Bitwarden: không lấy được khoá")
            elif MUC_KP not in muc:
                print("LƯU Ý  chưa có bản mã hoá trong kho: chạy cat-khoi-phuc ở máy giữ vai trò khôi phục.")
            else:
                try:
                    if khoa_tu_kho(tin, them).strip() != khoa.strip():
                        hong.append("bản mã hoá trong kho khác khoá ở Bitwarden: chạy lại cat-khoi-phuc")
                except KhongMo:
                    print("LƯU Ý  bản mã hoá trong kho chỉ máy đã cất nó mở được; máy này chưa kiểm bản đó.")
                except (Loi, OSError) as e:
                    hong.append(f"bản mã hoá trong kho: {e}")
        hong += [x for x in them if x.startswith(BO_QUA)]
        for x in hong:
            print(f"TRƯỢT  {x}")
        them.insert(0, f"{dat}/{len(chon_muc)} mục đạt, {len(hong)} lỗi")  # đứng đầu để nhật ký cắt dòng dài không mất
        bo = len([k for k in muc if k != MUC_KP]) - len(chon_muc)
        print(f"Diễn tập bằng khoá ở {dung}: {dat}/{len(chon_muc)} mục mở được" + (f", bỏ qua {bo} mục ngoài phạm vi." if bo else "."))
        if not chon_muc:
            print("Không có mục nào trong phạm vi, nên chưa chứng minh được gì.")
    return 1 if hong or not chon_muc else 0


def khoi_phuc(mot, tat_ca, ly_do, nguon, thay_may, thieu_may):
    if bool(mot) == tat_ca:
        raise Loi("Nêu một mục, hoặc --tat-ca.")
    tin = doc_tin()
    if mot:
        chon(tin, mot)
    biet = {**tin.get("may_chi_ky", {}), **tin["may_tin"]}
    la = set()
    for k, ds in moi_muc(tin)[0].items():
        for _, f in ds if (k == mot if mot else trong_pham_vi(k, "")) else []:
            ten = MAU.match(f.name)["may"]
            if ten not in biet and not {**tin.get("da_go", {}), **tin.get("da_kiem", {})}.get(ten_ky(f, tin)):
                la.add(ten)
    if la and not thieu_may:
        raise Loi(f"Kho có bản do máy chưa được tin ghi: {', '.join(sorted(la))}. Chạy them-may cho từng máy trước, trừ máy bị mất, bị trộm hoặc nghi lộ (máy không được mở mục của máy khác thì kèm --chi-ky). "
                  "Thêm --thieu-may để bỏ qua: mục có bất kỳ bản nào của máy chưa tin sẽ trượt.")
    print(f"Máy mở được mục sau khi cất lại: {', '.join(sorted(t for t in tin['may_tin'] if t not in tin.get('may_chi_ky', {})))}")
    thay, la_lan_dau = doc_thay(), 0
    with khoa_khoi_phuc("khoi-phuc", ly_do, nguon) as (khoa, _, them), khoa_may():
        muc, _ = moi_muc(tin)
        xong, san, hong = 0, 0, []
        for k in [mot] if mot else [k for k in sorted(muc) if trong_pham_vi(k, "")]:
            try:
                v, f = chon(tin, k)
                du = kiem_ky(tin, f)
                if tat_ca:
                    with contextlib.suppress(KhongMo):
                        giai_ma(tin, f, du)
                        san += 1
                        continue
                with tarfile.open(fileobj=io.BytesIO(voi_khoa(khoa, ["age", "-d", "-i", "@KHOA"], du))) as g:
                    cat_vao(k, {i.name: g.extractfile(i).read() for i in g if i.isfile()}, True, thay_may)
                print(f"  {k}: lấy từ v{v:04d} do máy {MAU.match(f.name)['may']} ghi" + ("" if k in thay else " (*)"))
                la_lan_dau += k not in thay
                xong += 1
            except (Loi, OSError, tarfile.TarError) as e:
                hong.append(f"{k}: {e}")
        for x in hong:
            print(f"TRƯỢT  {x}")
        print(f"Khôi phục: {xong} mục cất lại cho máy này, {san} mục máy này vốn mở được, {len(hong)} mục trượt.")
        if la_lan_dau:
            print("(*) máy này chưa từng thấy mục đó nên không tự biết có bản mới hơn đã bị xoá hay không: so số bản với 'liet-ke' ở máy còn chạy, hoặc thùng rác OneDrive.")
        if xong:
            print("Máy khác chưa tin khoá của máy này thì chạy them-may ở đó (kèm --chi-ky nếu máy này không được mở mục của chúng), nếu không sẽ không dùng được bản vừa cất.")
        them.insert(0, f"{xong} mục cất lại, {len(hong)} trượt")
        bo = 0 if mot else len([k for k in muc if k.startswith("xanuicam/")])
        if bo:
            print(f"Bỏ qua {bo} mục xanuicam/: cần thì gọi đích danh từng mục.")
    return 1 if hong else 0


def cat_khoi_phuc(ly_do):
    with khoa_khoi_phuc("cat-khoi-phuc", ly_do, "bitwarden") as (khoa, _, _):
        tin = doc_tin()
        # Chỉ máy này: máy khác mở được bản này là mở được mọi mục trong kho. Không mã hoá cho chính khoá khôi phục vì vô ích.
        cat_vao(MUC_KP, {"khoa": khoa}, True, thay_may=True, nhan_rieng=[tin["may_tin"][tin["may"]]])


def doi_chu(moi, ly_do, khong_doi_chieu):
    if not re.fullmatch(r"age1[a-z0-9]{58}", moi):
        raise Loi("Cần khoá CÔNG KHAI age1... mà chủ dự án xác nhận.")
    if khong_doi_chieu:
        if not ly_do.strip():
            raise Loi("--ly-do không được trống.")
        chay_lenh(["age", "-r", moi], b"thu")  # gõ sai một chữ thì mã kiểm trong chuỗi age1... không khớp
        ghi_nhat_ky_kp("doi-chu", "khong-doi-chieu", ly_do, f"ĐỔI sang {moi}")
    with contextlib.nullcontext() if khong_doi_chieu else khoa_khoi_phuc("doi-chu", ly_do, "bitwarden", chu=moi), khoa_may():
        tin = doc_tin()
        cu, tin["chu"] = tin["chu"], [moi]
        ghi_json(TIN, tin)
    print(f"Khoá khôi phục của máy này: {moi} (trước đó: {', '.join(cu)}).")
    print("Mục đã cất vẫn mã hoá cho khoá cũ: chạy cat-lai từng mục, rồi dien-tap. Giữ khoá cũ tới khi dien-tap đạt.")


def main(a):
    os.umask(0o077)
    lenh = []
    if "--" in a:
        i = a.index("--")
        a, lenh = a[:i], a[i + 1:]
    p = argparse.ArgumentParser(prog="tsu-kho", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="l", required=True)
    x = s.add_parser("cai-dat"); x.add_argument("--goc", required=True); x.add_argument("--chu", required=True)
    x = s.add_parser("them-may"); x.add_argument("ten"); x.add_argument("khoa"); x.add_argument("--chi-ky", action="store_true"); x.add_argument("--khoa-cu", action="store_true")
    x = s.add_parser("go-may"); x.add_argument("ten")
    x = s.add_parser("tao"); x.add_argument("muc"); x.add_argument("--ban-moi", action="store_true"); x.add_argument("--thay-may", action="store_true")
    x = s.add_parser("cat"); x.add_argument("muc"); x.add_argument("tep", nargs="*"); x.add_argument("--bien"); x.add_argument("--ban-moi", action="store_true"); x.add_argument("--thay-may", action="store_true")
    x = s.add_parser("cat-lai"); x.add_argument("muc"); x.add_argument("--thay-may", action="store_true")
    x = s.add_parser("chay"); x.add_argument("muc"); x.add_argument("--phien", type=int)
    x = s.add_parser("van-tay"); x.add_argument("muc"); x.add_argument("--phien", type=int)
    x = s.add_parser("doi-chieu"); x.add_argument("muc"); x.add_argument("--cong-khai", required=True); x.add_argument("--phien", type=int)
    x = s.add_parser("liet-ke"); x.add_argument("loc", nargs="?", default="")
    s.add_parser("kiem")
    s.add_parser("khoa-may")
    for ten in ("dien-tap", "khoi-phuc", "cat-khoi-phuc", "doi-chu"):
        x = s.add_parser(ten); x.add_argument("--ly-do", required=True)
        if ten in ("dien-tap", "khoi-phuc"):
            x.add_argument("--nguon", choices=("tu-dong", "bitwarden", "onedrive"), default="tu-dong")
            x.add_argument("loc" if ten == "dien-tap" else "muc", nargs="?", default="")
        if ten == "khoi-phuc":
            x.add_argument("--tat-ca", action="store_true"); x.add_argument("--thay-may", action="store_true"); x.add_argument("--thieu-may", action="store_true")
        if ten == "doi-chu":
            x.add_argument("moi"); x.add_argument("--khong-doi-chieu", action="store_true")
    n = p.parse_args(a)
    try:
        if getattr(n, "muc", "") == MUC_KP:
            raise Loi("Khoá khôi phục chỉ dùng qua dien-tap, khoi-phuc, cat-khoi-phuc, doi-chu (ADR-0073).")
        if getattr(n, "khoa_cu", False) and n.chi_ky:
            raise Loi("--khoa-cu và --chi-ky là hai việc riêng.")
        if lenh and n.l not in ("tao", "chay"):
            raise Loi("Lệnh này không nhận phần sau --")
        return {"cai-dat": lambda: cai_dat(n.goc, n.chu), "them-may": lambda: khoa_cu_cua_may(n.ten, n.khoa) if n.khoa_cu else them_may(n.ten, n.khoa, n.chi_ky), "go-may": lambda: go_may(n.ten), "cat-lai": lambda: cat_lai(n.muc, n.thay_may),
                "tao": lambda: tao(n.muc, lenh, n.ban_moi, n.thay_may), "cat": lambda: cat(n.muc, n.tep, n.bien, n.ban_moi, n.thay_may),
                "chay": lambda: chay(n.muc, lenh, n.phien), "van-tay": lambda: van_tay(n.muc, n.phien), "doi-chieu": lambda: doi_chieu(n.muc, n.cong_khai, n.phien),
                "liet-ke": lambda: liet_ke(n.loc), "kiem": kiem, "khoa-may": khoa_may_in, "dien-tap": lambda: dien_tap(n.loc, n.ly_do, n.nguon),
                "khoi-phuc": lambda: khoi_phuc(n.muc, n.tat_ca, n.ly_do, n.nguon, n.thay_may, n.thieu_may), "cat-khoi-phuc": lambda: cat_khoi_phuc(n.ly_do), "doi-chu": lambda: doi_chu(n.moi, n.ly_do, n.khong_doi_chieu)}[n.l]() or 0
    except (Loi, OSError, ValueError, tarfile.TarError) as e:
        print(f"tsu-kho: {e}", file=sys.stderr)
        return 2
    except Exception as e:  # mã 1 của doi-chieu nghĩa là LỆCH; lỗi lạ không được mang mã đó, và không in nội dung
        if n.l not in ("van-tay", "doi-chieu"):
            raise
        print(f"tsu-kho: KHÔNG KIỂM ĐƯỢC ({type(e).__name__})", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
