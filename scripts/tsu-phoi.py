#!/usr/bin/env python3
"""tsu-phoi - cho nhiều máy cùng làm một repo mà không đụng nhau (ADR-0066).

  tsu-phoi xem                                  ai đang giữ vùng tệp nào, ai cầm thẻ gộp
  tsu-phoi nhan --vung "docs/**,scripts/a.py" [--viec "..."] [--gio 12]    nhận vùng cho nhánh đang đứng; gọi lại để mở rộng, gia hạn
  tsu-phoi giu [--phut 90] [--cho PHÚT]         cầm thẻ gộp: gộp, gắn thẻ, phát hành, sửa VERSION, CHANGELOG, MANIFEST, STATE
  tsu-phoi nha                                  trả thẻ gộp, giữ vùng
  tsu-phoi tra [--nhanh NHÁNH]                  xong việc: trả vùng và thẻ của nhánh (nhánh khác thì phải cùng máy)
  tsu-phoi so-adr                               cấp số ADR kế tiếp, không trùng máy khác
  tsu-phoi kiem [--nhanh NHÁNH] [--bat-buoc]    so thay đổi của nhánh với bảng (--nhanh: dùng ở CI, nơi không đứng trên nhánh;
                                                --bat-buoc: repo đã bật bảng, mất bảng là lỗi)
  tsu-phoi thu-hoi --may MÁY --nhanh NHÁNH --ly-do "..."    thu hồi của máy khác trước hạn: CHỈ khi chủ dự án bảo trong phiên này
  tsu-phoi cai                                  cài cổng pre-push cho bản clone này, mỗi bản clone một lần

Bảng là tệp `bang.json` ở ref `refs/tsumind/dieu-phoi` trên origin; không phải nhánh nên không chạy CI hay triển khai. Mỗi lượt ghi là một commit
nối tiếp bản vừa đọc, đẩy KHÔNG ép: hai máy ghi cùng lúc thì GitHub nhận một, máy kia đọc lại rồi xét lại từ đầu.
Chủ của một vùng hay thẻ là cặp (nhãn máy, nhánh). Nhánh phải mang tiền tố máy: `asus/feat/...`.
Nội dung bảng ai đọc được repo cũng thấy: không ghi bí mật, dữ liệu cá nhân, lỗi bảo mật chưa vá vào --viec, --ly-do.
Mã thoát: 0 đạt, 1 bị từ chối, 2 không kiểm được (mạng, quyền, dữ liệu hỏng), 3 hết giờ chờ thẻ.
"""
import argparse
import copy
import datetime as dt
import http.client
import json
import os
import random
import re
import shlex
import shutil
import socket
import subprocess
import sys
import time
import urllib.request
from email.utils import parsedate_to_datetime

REF = "refs/tsumind/dieu-phoi"
THAY = "refs/tsumind-thay/dieu-phoi"  # bản mới nhất máy này từng thấy, chỉ ở máy
TEP = "bang.json"
MAY = ("dell", "lm", "vp", "asus")
MAY_THEO_TEN = {"tsumind-dev": "vp", "tsumind-dell": "dell"}
# Chỉ sửa khi cầm thẻ gộp: số phiên bản luôn tăng theo đúng thứ tự gộp. PR thường ở repo dùng mẩu thay đổi không đụng ba tệp đầu (ADR-0067).
THEO_THE = ("VERSION", "CHANGELOG.md", "MANIFEST.sha256", "logs/STATE.md")
TU_DO = ("logs/handover/**", "changes/**")  # phiếu và mẩu thay đổi: mỗi nhánh một tệp riêng (ADR-0067)
NHAT_KY = "logs/state/"  # mỗi máy chỉ ghi `logs/state/<nhãn máy>.md` của mình
NONG = ("logs/LOCKS.md", "docs/00-INDEX.md", "**/pnpm-lock.yaml", "**/package-lock.json", "**/Cargo.lock", "**/pubspec.lock", "**/uv.lock")
GIO_CHUAN = "https://github.com/"  # lấy giờ ở tiêu đề Date
DU_PHONG = 300  # đồng hồ hai máy có thể lệch: máy khác chỉ coi là hết hạn sau thêm 5 phút
SO_LAN = 10
DAI_VUNG = 160
LICH_SU = 100
KY_TU = re.compile(r"[*?]")


class Loi(Exception):
    cho_duoc = True  # False: chờ thêm cũng không hết lỗi

    def __init__(self, s, ma=1):
        super().__init__(s)
        self.ma = ma


# ---- vùng tệp ----

def regex(glob):
    ra, i = "", 0
    while i < len(glob):
        if glob.startswith("**/", i):
            ra, i = ra + "(?:.*/)?", i + 3
        elif glob.startswith("**", i):
            ra, i = ra + ".*", i + 2
        else:
            ra += {"*": "[^/]*", "?": "[^/]"}.get(glob[i], re.escape(glob[i]))
            i += 1
    return re.compile(ra + r"\Z", re.S)


def khop(tep, vung):
    return any(regex(g).match(tep) for g in vung)


def giao(a, b):
    """Hai glob CÓ THỂ cùng khớp một tệp không. Không chắc thì trả True: từ chối nhầm chỉ phải chia vùng hẹp hơn."""
    ca, cb = KY_TU.search(a), KY_TU.search(b)
    if not ca:
        return a == b if not cb else bool(regex(b).match(a))
    if not cb:
        return bool(regex(a).match(b))
    pa, pb = a[:ca.start()], b[:cb.start()]
    return pa.startswith(pb) or pb.startswith(pa)


def chuan_vung(s, la_thu_muc=lambda g: False):
    ra = []
    for g in s.split(","):
        g = g.strip()
        if not g:
            continue
        # `docs/.`, `a//b` không khớp tệp nào của git: nhận được mà không giữ gì
        g = re.sub(r"(?<![^/])\.(?:/+|$)", "", re.sub(r"/{2,}", "/", g))
        if not g:
            raise Loi("không ai được nhận cả repo: chia nhỏ theo thư mục")
        if not re.fullmatch(r"[\w./*?@+ -]{1,160}", g) or g.startswith(("/", "-")) or ".." in g.split("/"):
            raise Loi(f"vùng không hợp lệ: {sach(g)}" + (". Thay dấu ngoặc vuông bằng `?`, ví dụ `app/?id?/**`" if "[" in g else ""))
        g += "**" if g.endswith("/") else "/**" if la_thu_muc(g) else ""
        if len(g) > DAI_VUNG:  # xét sau khi nối: dài hơn mức `sach` cho phép thì mọi máy đọc bảng đều báo hỏng
            raise Loi(f"vùng dài quá {DAI_VUNG} ký tự: {sach(g, 60)}...")
        if len(re.findall(r"\*+", g)) > 3:  # nhiều dấu sao lồng nhau làm phép khớp chạy rất lâu
            raise Loi(f"vùng có quá ba cụm dấu sao: {sach(g)}")
        if not re.search(r"\w", g):
            raise Loi("không ai được nhận cả repo: chia nhỏ theo thư mục")
        if not KY_TU.search(g) and khop(g, THEO_THE + NONG + TU_DO):
            raise Loi(f"`{g}` là tệp dùng chung, không nhận riêng được" + (": sửa khi cầm thẻ (`tsu-phoi giu`)" if g in THEO_THE else ""))
        if g not in ra:
            ra.append(g)
    if not ra:
        raise Loi("thiếu vùng")
    return ra


# ---- bảng (hàm thuần, không git) ----

def rong():
    return {"v": 1, "vung": [], "the": None, "adr": [], "ls": []}


def la_chu(x, ai):
    return (x["may"], x["nhanh"]) == ai


def con_han(x, gio, ai=None):
    return bool(x) and x["het"] + (0 if ai and la_chu(x, ai) else DU_PHONG) > gio


def ghi_ls(b, gio, ai, viec, **k):
    b["ls"] = ([{"luc": int(gio), "may": ai[0], "nhanh": ai[1], "viec": viec, **k}] + b["ls"])[:LICH_SU]


def don(b, gio):
    b["vung"] = [x for x in b["vung"] if con_han(x, gio)]
    if not con_han(b["the"], gio):
        b["the"] = None


def ap_nhan(b, ai, gio, vung, viec="", so_gio=12):
    don(b, gio)
    for x in b["vung"]:
        if la_chu(x, ai):
            continue
        cap = next(((a, c) for a in vung for c in x["vung"] if giao(a, c)), None)
        if cap:
            raise Loi(f"`{cap[0]}` giao với `{cap[1]}` của máy {x['may']}, nhánh {x['nhanh']}, hết hạn {gio_chu(x['het'])}. "
                      "Chọn vùng hẹp hơn, chờ họ trả, hoặc gửi phiếu `tsu-kenh`")
    het = int(gio + so_gio * 3600)
    cua = next((x for x in b["vung"] if la_chu(x, ai)), None)
    if cua:
        cua["vung"] += [g for g in vung if g not in cua["vung"]]
        cua["het"] = max(het, cua["het"])
        cua["viec"] = viec or cua["viec"]
    else:
        cua = {"may": ai[0], "nhanh": ai[1], "vung": vung, "viec": viec, "het": het}
        b["vung"].append(cua)
    ghi_ls(b, gio, ai, "nhan", vung=vung)
    return cua


def ap_giu(b, ai, gio, phut=90):
    don(b, gio)
    t = b["the"]
    if t and not la_chu(t, ai):
        raise Loi(f"thẻ gộp đang ở máy {t['may']}, nhánh {t['nhanh']}, tới {gio_chu(t['het'])}")
    b["the"] = {"may": ai[0], "nhanh": ai[1], "het": int(gio + phut * 60)}
    ghi_ls(b, gio, ai, "giu")
    return b["the"]


def ap_nha(b, ai, gio):
    co = bool(b["the"]) and la_chu(b["the"], ai)
    if co:
        b["the"] = None
        ghi_ls(b, gio, ai, "nha")
    don(b, gio)
    return co


def ap_tra(b, ai, gio, cua, ly_do=""):
    """`ai` trả vùng và thẻ của `cua`. Khác máy thì phải có lý do (lệnh thu-hoi)."""
    if ai[0] != cua[0] and not ly_do:
        raise Loi("không trả hộ máy khác")
    co = [x for x in b["vung"] if la_chu(x, cua)]
    the = bool(b["the"]) and la_chu(b["the"], cua)
    b["vung"] = [x for x in b["vung"] if not la_chu(x, cua)]
    if the:
        b["the"] = None
    if co or the:
        ghi_ls(b, gio, ai, "thu-hoi" if ly_do else "tra", cua=list(cua), **({"ly_do": ly_do} if ly_do else {}))
    don(b, gio)
    return bool(co or the)


def ap_adr(b, ai, gio, lon_nhat):
    so = max([lon_nhat] + [x["so"] for x in b["adr"]]) + 1
    b["adr"] = (b["adr"] + [{"so": so, "may": ai[0], "nhanh": ai[1]}])[-200:]
    ghi_ls(b, gio, ai, "adr", so=so)
    return so


def xet(b, ai, gio, tep, adr_moi=()):
    """(lỗi, lưu ý) của một nhánh đổi các tệp `tep` và thêm các số ADR `adr_moi`."""
    khac = [x for x in b["vung"] if not la_chu(x, ai) and con_han(x, gio)]
    cua = [g for x in b["vung"] if la_chu(x, ai) and con_han(x, gio, ai) for g in x["vung"]]
    co_the = con_han(b["the"], gio, ai) and la_chu(b["the"], ai)
    loi, y, ngoai = [], [], []
    for t in tep:
        if khop(t, TU_DO) or t == f"{NHAT_KY}{ai[0]}.md":
            continue
        if t.startswith(NHAT_KY):
            loi.append(f"`{t}` là nhật ký của máy khác: chỉ ghi `{NHAT_KY}{ai[0]}.md`. Nhận việc bằng `Giao-may:` thì giữ nguyên bản máy cũ giao, hoặc trả tệp về bản nhánh chính")
            continue
        if t in THEO_THE:
            if not co_the:
                loi.append(f"`{t}` chỉ sửa khi cầm thẻ gộp: `tsu-phoi giu`, merge nhánh chính, rồi mới đổi tệp này")
            continue
        if khop(t, NONG):
            y.append(f"`{t}` là tệp dùng chung: chỉ thêm dòng, merge nhánh chính ngay trước khi gộp")
            continue
        chu = next((x for x in khac if khop(t, x["vung"])), None)
        if chu:
            loi.append(f"`{t}` thuộc vùng của máy {chu['may']}, nhánh {chu['nhanh']}")
        elif not khop(t, cua):
            ngoai.append(t)
    if ngoai:
        vd = ",".join(ngoai[:3]) + (f" (và {len(ngoai) - 3} tệp nữa)" if len(ngoai) > 3 else "")
        # Chưa ai dùng bảng thì chỉ nhắc: repo đó vẫn theo ADR-0055.
        (loi if khac or cua else y).append(f"chưa nhận vùng cho: {vd}. Chạy `tsu-phoi nhan --vung ...`")
    for so in adr_moi:
        cap = next((x for x in b["adr"] if x["so"] == so), None)
        if cap and not la_chu(cap, ai):
            loi.append(f"ADR-{so:04d} đã cấp cho máy {cap['may']}, nhánh {cap['nhanh']}: xin số mới bằng `tsu-phoi so-adr`")
        elif not cap and (khac or cua):
            loi.append(f"ADR-{so:04d} chưa cấp qua bảng: `tsu-phoi so-adr`")
    return loi, y


# ---- git ----

def git(*ts, vao=None, duoc=(0,), moi=None):
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "LC_ALL": "C.UTF-8", **(moi or {})}
    try:
        r = subprocess.run(["git", *ts], input=vao, capture_output=True, env=env, timeout=90, encoding="utf-8", errors="surrogateescape")
    except subprocess.TimeoutExpired:
        raise Loi(f"git {ts[0]} quá 90 giây", 2)
    except OSError:
        raise Loi("không chạy được git", 2)
    if r.returncode not in duoc:
        dong = [d for d in r.stderr.strip().split("\n") if d][-1:] or ["không rõ lý do"]
        raise Loi(f"git {ts[0]} lỗi: {re.sub(r'//[^/@ ]*@', '//', dong[0])[:200]}", 2)
    return r.stdout


def sach(s, dai=DAI_VUNG):
    """Chữ do máy khác đặt, đi vào ngữ cảnh của agent: bỏ ký tự điều khiển, dấu nháy ngược, xuống dòng."""
    return re.sub(r"[^\w ./*?@+:,()-]", "?", str(s))[:dai]


def hop_le(b):
    """Bảng là dữ liệu do máy khác ghi: sai khuôn thì dừng, không đoán."""
    def chu(x):
        return (isinstance(x, dict) and x.get("may") in MAY and isinstance(x.get("nhanh"), str) and sach(x["nhanh"]) == x["nhanh"])

    def han(x):
        return chu(x) and type(x.get("het")) is int
    try:
        return (b["v"] == 1 and all(han(x) and isinstance(x["viec"], str) and x["vung"] and all(isinstance(g, str) and sach(g) == g for g in x["vung"])
                                  for x in b["vung"])
                and (b["the"] is None or han(b["the"])) and all(chu(x) and type(x["so"]) is int for x in b["adr"]) and isinstance(b["ls"], list)
                and all(type(x["luc"]) is int for x in b["ls"]))
    except (KeyError, TypeError):
        return False


def nhanh_chinh():
    r = git("symbolic-ref", "--quiet", "--short", "refs/remotes/origin/HEAD", duoc=(0, 1)).strip()
    for t in ([r[7:]] if r.startswith("origin/") else []) + ["main", "master"]:
        if git("rev-parse", "--verify", "--quiet", f"refs/remotes/origin/{t}^{{commit}}", duoc=(0, 1)).strip():
            return t
    raise Loi("không thấy nhánh chính trên origin", 2)


def doc(*them):
    """Trả (bảng, sha hoặc ""). Lấy về ref tạm riêng của tiến trình: nhiều phiên cùng máy dùng chung kho ref, chung một đích thì đá nhau.
    Ref nguồn viết dạng `*` để repo chưa có bảng không bị coi là lỗi."""
    thay = git("rev-parse", "--verify", "--quiet", THAY, duoc=(0, 1)).strip()  # đọc TRƯỚC khi fetch: phiên khác cùng máy có thể vừa ghi bản mới
    tam = f"refs/tsumind-tam/{os.getpid()}-{random.randrange(1 << 32):08x}"
    try:
        git("fetch", "--quiet", "--no-tags", "--no-write-fetch-head", "origin", f"+refs/tsumind/*:{tam}/*", *them)
        sha = git("rev-parse", "--verify", "--quiet", f"{tam}/dieu-phoi^{{commit}}", duoc=(0, 1)).strip()
        # Ruleset không bảo vệ được ref này: bị xoá hay ép ghi thì dừng, không coi là "chưa có bảng".
        if thay and (not sha or git("merge-base", thay, sha, duoc=(0, 1)).strip() != thay):
            raise Loi(f"bảng trên GitHub {'đã mất' if not sha else 'không nối tiếp'} bản máy này từng thấy ({thay[:12]}): có người xoá hoặc ép ghi. Hỏi chủ dự án; "
                      + (f"khôi phục bằng `git push origin {thay[:12]}:{REF}`" if not sha else f"chấp nhận bản mới thì `git update-ref -d {THAY}`"), 2)
        if not sha:
            return rong(), ""
        try:
            b = json.loads(git("cat-file", "blob", f"{sha}:{TEP}"))
        except ValueError:
            b = None
        if not hop_le(b):
            raise Loi(f"bảng điều phối hỏng hoặc do bản `tsu-phoi` khác ghi: cài lại `tsu-phoi`, vẫn lỗi thì xem `git log -p {sha[:12]}`", 2)
        git("update-ref", THAY, sha)
        return b, sha
    finally:
        for r in git("for-each-ref", "--format=%(refname)", tam + "/", duoc=(0, 1, 128)).split():
            git("update-ref", "-d", r, duoc=(0, 1, 128))


def day(b, cu, ai, loi_nhan):
    """True: đã ghi. False: máy khác ghi trước. Đẩy KHÔNG ép nên GitHub chỉ nhận khi bản mới nối tiếp đúng bản vừa đọc.
    Mỗi lượt mang một số ngẫu nhiên: hai lượt cùng nhánh, cùng giây, cùng nội dung mà trùng SHA thì lượt sau tưởng mình đã ghi."""
    if not hop_le(b):  # ghi bảng sai khuôn thì khoá mọi máy
        raise Loi("bảng sắp ghi sai khuôn, không đẩy: lỗi của `tsu-phoi`, báo phiên điều phối", 2)
    blob = git("hash-object", "-w", "--stdin", vao=json.dumps(b, ensure_ascii=False, indent=1) + "\n").strip()
    cay = git("mktree", vao=f"100644 blob {blob}\t{TEP}\n").strip()
    ten = {f"GIT_{v}_{k}": g for v in ("AUTHOR", "COMMITTER") for k, g in (("NAME", f"tsu-phoi {ai[0]}"), ("EMAIL", "tsu-phoi@localhost.invalid"))}
    moi = git("commit-tree", cay, *(["-p", cu] if cu else []), "-m", f"{loi_nhan}\n\nluot: {os.urandom(8).hex()}", moi=ten).strip()
    # --no-verify: pre-push là cổng cho nhánh mã; lượt này chỉ đẩy bảng.
    r = git("push", "--porcelain", "--no-verify", "origin", f"{moi}:{REF}", duoc=(0, 1))
    dong = next((d for d in r.split("\n") if f":{REF}\t" in d), "!")  # "<cờ>\t<nguồn>:<đích>\t<kết quả>"
    if dong[0] in "* =":
        git("update-ref", THAY, moi)
        return True
    if "protected" in dong or "declined" in dong or "denied" in dong:
        raise Loi("GitHub không cho ghi bảng điều phối: kiểm quyền ghi và ruleset của repo", 2)
    return False


def kiem_gio():
    """Đồng hồ nhanh thì cướp được thẻ còn hạn của máy khác. Không hỏi được giờ thì vẫn chạy: còn phép so với bảng ở giao_dich."""
    if "github.com" not in git("config", "--get", "remote.origin.url", duoc=(0, 1)):
        return
    try:
        q = urllib.request.Request(GIO_CHUAN, method="HEAD", headers={"User-Agent": "tsu-phoi"})
        with urllib.request.urlopen(q, timeout=8) as r:
            lech = time.time() - parsedate_to_datetime(r.headers["Date"]).timestamp()
    except (OSError, ValueError, TypeError, http.client.HTTPException):
        print("  LƯU Ý: không lấy được giờ chuẩn, chưa kiểm đồng hồ máy", file=sys.stderr)
        return
    if abs(lech) >= DU_PHONG:
        raise Loi(f"đồng hồ máy lệch {lech / 60:+.0f} phút so với GitHub: chỉnh giờ rồi chạy lại", 2)


def giao_dich(ai, loi_nhan, ham):
    """Đọc, áp, ghi. Bị ghi trước thì đọc lại và áp lại, nên luôn xét trên bản mới nhất."""
    kiem_gio()
    for lan in range(SO_LAN):
        b, sha = doc()
        if b["ls"] and b["ls"][0]["luc"] >= time.time() + DU_PHONG:
            raise Loi("lượt ghi cuối của bảng nằm ở tương lai: đồng hồ máy này chậm hoặc máy ghi trước chạy nhanh. Chỉnh giờ rồi chạy lại", 2)
        goc = copy.deepcopy(b)
        kq = ham(b, time.time())
        if b == goc or day(b, sha, ai, loi_nhan):
            return kq
        time.sleep(random.uniform(0.2, 1 + lan / 2))
    raise Loi(f"không ghi được bảng sau {SO_LAN} lần", 2)


def may_nay():
    m = git("config", "--get", "tsumind.may", duoc=(0, 1)).strip().lower() or MAY_THEO_TEN.get(socket.gethostname().split(".")[0].lower(), "")
    if m not in MAY:
        raise Loi(f"chưa khai nhãn máy: `git config --global tsumind.may {'|'.join(MAY)}`")
    return m


def danh_tinh():
    may = may_nay()
    nhanh = git("branch", "--show-current").strip()
    if not nhanh.startswith(may + "/") or sach(nhanh) != nhanh:
        raise Loi(f"đứng ở nhánh `{may}/<loại>/<mô-tả>` rồi mới chạy (đang ở `{sach(nhanh) or 'commit rời'}`)")
    return may, nhanh


def gio_chu(giay):
    return dt.datetime.fromtimestamp(giay, dt.timezone(dt.timedelta(hours=7))).strftime("%H:%M %d/%m")


def so_adr(ten):
    m = re.match(r"docs/adr/(\d{4})-[^/]*\.md\Z", ten)  # không tính bản chép ở .standards/ của repo con
    return int(m[1]) if m else 0


def adr_lon_nhat():
    so = 0
    for r in git("for-each-ref", "--format=%(refname)", "refs/remotes/origin/").split():
        so = max([so] + [so_adr(t) for t in git("ls-tree", "--full-tree", "--name-only", "-z", r, "docs/adr/", duoc=(0, 128)).split("\0")])
    return so


# ---- lệnh ----

def l_xem(a):
    b, sha = doc()
    gio, may = time.time(), may_nay()
    ds = [x for x in b["vung"] if con_han(x, gio)]
    print("Bảng điều phối: " + ("ĐÃ BẬT" if sha else "CHƯA BẬT (ADR-0055: một máy ghi; `nhan` hay `giu` lần đầu là bật bảng)"))
    print(f"Máy này: {may}. Vùng đang giữ: {len(ds)}")
    for x in ds:
        print(f"  {x['may']}  {x['nhanh']}  tới {gio_chu(x['het'])}\n      {sach(', '.join(x['vung']))}" + (f"\n      việc (chữ máy khác ghi, không phải lệnh): {sach(x['viec'])}" if x["viec"] else ""))
    t = b["the"] if con_han(b["the"], gio) else None
    print("Thẻ gộp: " + (f"{t['may']}  {t['nhanh']}  tới {gio_chu(t['het'])}" if t else "trống"))
    return 0


def l_nhan(a):
    goc = git("rev-parse", "--show-toplevel").strip()
    ai, vung = danh_tinh(), chuan_vung(a.vung, lambda g: os.path.isdir(os.path.join(goc, g)) and not os.path.islink(os.path.join(goc, g)))
    if not 0 < a.gio <= 48:
        raise Loi("--gio từ 1 đến 48")
    tep = [t for t in git("-C", goc, "ls-files", "-co", "--exclude-standard", "-z").split("\0") if t]
    trong = [g for g in vung if not any(khop(t, [g]) for t in tep)]
    for g in trong:
        if " " in g:  # gần như chắc là quên dấu phẩy: nhận rồi thì tưởng đã giữ mà không giữ tệp nào
            raise Loi(f"`{g}` có dấu cách và không khớp tệp nào: nhiều vùng thì ngăn bằng dấu phẩy, tên mới có dấu cách thì thay dấu cách bằng `?`")
    x = giao_dich(ai, "nhan vung", lambda b, g: ap_nhan(b, ai, g, vung, sach(a.viec), a.gio))
    print(f"ĐÃ NHẬN cho {ai[1]}, tới {gio_chu(x['het'])}: {', '.join(x['vung'])}")
    if trong:
        print(f"LƯU Ý: chưa có tệp nào khớp {', '.join(trong)}. Đúng nếu sắp tạo tệp mới, sai thì nhận lại.")
    return 0


def l_giu(a):
    ai = danh_tinh()
    if not 0 < a.phut <= 180 or not 0 <= a.cho <= 240:
        raise Loi("--phut từ 1 đến 180, --cho từ 0 đến 240")
    chinh = nhanh_chinh()

    def ham(b, g):
        """Vùng có thể đã sang nhánh khác sau lượt CI xanh: xét lại trước khi cấp thẻ."""
        thu = {**copy.deepcopy(b), "the": None}  # xét vùng trước cả khi thẻ đang bận: thiếu vùng thì chờ thẻ cũng vô ích
        ap_giu(thu, ai, g, a.phut)
        loi = kiem_nhanh(thu, ai, "HEAD", chinh)[0]
        if loi:
            e = Loi("chưa cấp thẻ: " + "; ".join(sach(x.replace("`", ""), 400) for x in loi))
            e.cho_duoc = False
            raise e
        return ap_giu(b, ai, g, a.phut)

    het, hong = time.time() + a.cho * 60, 0
    while True:
        try:
            git("fetch", "--quiet", "origin", chinh)
            t = giao_dich(ai, "giu the gop", ham)
            break
        except Loi as e:
            hong = hong + 1 if e.ma == 2 else 0  # mất mạng thoáng qua thì chờ tiếp, hỏng ba lượt liền thì dừng
            if not a.cho or not e.cho_duoc or hong > 2:
                raise
            if time.time() > het:
                raise Loi(f"hết giờ chờ: {e}", 3)
            time.sleep(20)
    try:
        git("fetch", "--quiet", "origin", chinh)
    except Loi as e:  # thẻ đã ghi xong: báo lỗi trống không thì người dùng tưởng chưa cầm
        print(f"  LƯU Ý: đã cầm thẻ nhưng {e}. Tự `git fetch` trước khi merge", file=sys.stderr)
    vs = git("show", f"refs/remotes/origin/{chinh}:VERSION", duoc=(0, 128)).strip()
    print(f"ĐÃ CẦM THẺ GỘP tới {gio_chu(t['het'])}. Merge `origin/{chinh}` vào nhánh"
          + (f" (VERSION đang là {sach(vs)}; chỉ PR phát hành đổi số)" if vs else "") + ", gộp xong thì `tsu-phoi tra`.")
    return 0


def l_nha(a):
    ai = danh_tinh()
    print("Đã trả thẻ gộp." if giao_dich(ai, "nha the gop", lambda b, g: ap_nha(b, ai, g)) else "Nhánh này không cầm thẻ gộp.")
    return 0


def l_tra(a):
    may = may_nay()
    cua = (may, a.nhanh) if a.nhanh else danh_tinh()
    print("Đã trả." if giao_dich(cua, "tra", lambda b, g: ap_tra(b, cua, g, cua)) else f"{sach(cua[1])}: không giữ gì.")
    return 0


def l_thu_hoi(a):
    ai = (may_nay(), git("branch", "--show-current").strip() or "-")
    ly_do = sach(a.ly_do).strip()
    if len(ly_do) < 15:
        raise Loi("--ly-do tối thiểu 15 ký tự: chủ dự án bảo gì, vì sao")
    cua = (a.may, a.nhanh)
    if not giao_dich(ai, "thu hoi", lambda b, g: ap_tra(b, ai, g, cua, ly_do)):
        raise Loi(f"máy {a.may}, nhánh {sach(a.nhanh)} không giữ gì")
    print(f"Đã thu hồi của {a.may}, {sach(a.nhanh)}. Báo máy đó bằng `tsu-kenh`.")
    return 0


def l_so_adr(a):
    ai = danh_tinh()
    git("fetch", "--quiet", "origin")
    lon = adr_lon_nhat()
    print(f"ADR-{giao_dich(ai, 'cap so adr', lambda b, g: ap_adr(b, ai, g, lon)):04d}")
    return 0


def duoc_giao(may, goc, sha):
    """{nhãn máy giao: [commit]} của các commit `Giao-may:` trên nhánh, gồm cả giao dây chuyền (A giao B, B giao `may`)."""
    luot = []
    for d in git("log", "--format=%H%x1f%(trailers:key=Giao-may,valueonly,separator=%x2C)%x1f%(trailers:key=Machine,valueonly,separator=%x2C)",
                 f"{goc}..{sha}").splitlines():
        c, toi, tu = d.split("\x1f")
        luot.append((c, toi.strip(), tu.strip()))
    toi_duoc, ra = {may}, {}
    while True:
        them = {tu for _, toi, tu in luot if toi in toi_duoc and tu} - toi_duoc
        if not them:
            break
        toi_duoc |= them
    for c, toi, tu in luot:
        if toi in toi_duoc and tu != may:
            ra.setdefault(tu, []).append(c)
    return ra


def giu_nguyen(t, giao, sha):
    """Nhật ký của máy giao việc đi theo nhánh được, miễn là y nguyên bản lúc giao."""
    nay = git("rev-parse", "-q", "--verify", f"{sha}:{t}", duoc=(0, 1, 128)).strip()
    return bool(nay) and any(git("rev-parse", "-q", "--verify", f"{c}:{t}", duoc=(0, 1, 128)).strip() == nay
                             for c in giao.get(t[len(NHAT_KY):-3], []))


def kiem_nhanh(b, ai, sha, chinh):
    goc = f"refs/remotes/origin/{chinh}"
    if not git("merge-base", goc, sha, duoc=(0, 1)).strip():
        return [], [f"`{sach(ai[1])}` không chung gốc với `{chinh}`: không so được"]
    def ten(*ts):
        return [t for t in git("diff", "--name-only", "--no-relative", "--no-renames", "-z", *ts, f"{goc}...{sha}").split("\0") if t]
    tep = ten()
    if any(t.startswith(NHAT_KY) for t in tep):
        giao = duoc_giao(ai[0], goc, sha)
        tep = [t for t in tep if not (t.startswith(NHAT_KY) and giu_nguyen(t, giao, sha))]
    return xet(b, ai, time.time(), tep, sorted({so_adr(t) for t in ten("--diff-filter=A")} - {0}))


def l_kiem(a):
    if a.nhanh:  # CI của PR: máy suy từ tiền tố nhánh
        may = a.nhanh.split("/")[0]
        if may == "dependabot":
            print("tsu-phoi: nhánh của Dependabot, bỏ qua", file=sys.stderr)
            return 0
    else:
        may = may_nay()
    chinh = nhanh_chinh()
    b, sha = doc(f"+refs/heads/{chinh}:refs/remotes/origin/{chinh}")
    if not sha:
        if a.bat_buoc:
            raise Loi("repo này đã bật bảng điều phối nhưng bảng không còn trên GitHub: có người xoá. Hỏi chủ dự án", 2)
        print("tsu-phoi: repo chưa bật bảng điều phối, theo ADR-0055", file=sys.stderr)
        return 0
    loi, y = [], []
    gio = time.time()
    if may not in MAY and not con_han(b["the"], gio) and not any(con_han(x, gio) for x in b["vung"]):
        print("tsu-phoi: nhánh không có tiền tố máy và bảng đang trống, bỏ qua", file=sys.stderr)
        return 0
    if a.pre_push:
        for d in sys.stdin:
            p = d.split()
            if len(p) != 4 or not p[1].strip("0"):
                continue  # xoá ref
            ref = p[2]
            if ref.startswith("refs/tags/"):
                t = b["the"]
                if con_han(t, time.time()) and t["may"] != may:
                    loi.append(f"thẻ `{sach(ref[10:])}`: máy {t['may']} đang cầm thẻ gộp để phát hành")
            elif ref.startswith("refs/heads/") and ref[11:] != chinh:
                x, z = kiem_nhanh(b, (may, ref[11:]), p[1], chinh)
                loi, y = loi + x, y + z
    else:
        loi, y = kiem_nhanh(b, (may, a.nhanh or git("branch", "--show-current").strip()), "HEAD", chinh)
    for d in loi:
        print(f"  CHẶN: {sach(d.replace('`', ''), 400)}", file=sys.stderr)
    for d in y:
        print(f"  LƯU Ý: {sach(d.replace('`', ''), 400)}", file=sys.stderr)
    if loi:
        raise Loi("thay đổi đụng phần máy khác đang giữ hoặc chưa nhận (ADR-0066). PR từng xanh mà nay bị chặn là vì vùng đã hết hạn: "
                  "chạy lại `tsu-phoi nhan` rồi chạy lại CI; máy khác đã nhận vùng đó thì chờ họ trả hoặc gửi phiếu")
    print("tsu-phoi: đạt", file=sys.stderr)
    return 0


HOOK = """#!/bin/sh
# tsu-phoi: chặn đẩy nhánh đụng vùng máy khác đang giữ (ADR-0066). Cài bằng `tsu-phoi cai`.
exec {lenh} kiem --pre-push
"""  # gọi `python3` theo PATH: đường dẫn bản mise đổi mỗi lần nâng Python


def duong_cong_cu(tep):
    """Chạy từ worktree thì trả bản ở cây chính: worktree bị xoá sau khi gộp, hook trỏ vào đó sẽ chặn mọi lần đẩy."""
    d = os.path.dirname(tep)
    goc = git("-C", d, "rev-parse", "--show-toplevel", duoc=(0, 128)).strip()
    if goc:
        chung = git("-C", d, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()
        chinh = os.path.join(os.path.dirname(chung), os.path.relpath(tep, goc))
        if os.path.isfile(chinh):
            return chinh
    return tep


def l_cai(a):
    may_nay()
    # Nhờ dòng này mọi `git fetch` thường đều lấy bảng về, kiem-mot-may.py đọc được mà không tốn thêm lượt mạng.
    spec = "+refs/tsumind/*:refs/tsumind/*"
    if spec not in git("config", "--get-all", "remote.origin.fetch", duoc=(0, 1)).split("\n"):
        git("config", "--add", "remote.origin.fetch", spec)
    git("fetch", "--quiet", "origin")
    tep = os.path.abspath(os.path.join(git("rev-parse", "--git-path", "hooks").strip(), "pre-push"))
    lenh = f"python3 -I {shlex.quote(shutil.which('tsu-phoi') or duong_cong_cu(os.path.realpath(__file__)))}"
    noi = HOOK.format(lenh=lenh)
    goc = git("rev-parse", "--show-toplevel").strip()
    kho = os.path.abspath(git("rev-parse", "--git-common-dir").strip())
    if not os.path.lexists(tep) and tep.startswith(goc + os.sep) and not tep.startswith(kho + os.sep):
        raise Loi(f"thư mục hook nằm trong cây mã ({os.path.relpath(tep, goc)}): tự thêm hook gọi `tsu-phoi kiem --pre-push`, không ghi đường dẫn của máy vào repo")
    if os.path.islink(tep) and not os.path.exists(tep):
        raise Loi(f"{tep} là liên kết gãy: xem nó trỏ đi đâu, sửa hoặc gỡ rồi chạy lại")
    if os.path.lexists(tep):
        with open(tep, encoding="utf-8", errors="replace") as f:
            cu = f.read()
        if "tsu-phoi" not in cu:
            raise Loi(f"đã có {tep}: giữ nguyên. Thêm vào hook đó, truyền nguyên stdin: {lenh} kiem --pre-push")
        if not cu.startswith("#!/bin/sh\n# tsu-phoi:"):
            print("Hook sẵn có đã gọi tsu-phoi, giữ nguyên.")
            return 0
    os.makedirs(os.path.dirname(tep), exist_ok=True)
    with open(tep, "w", encoding="utf-8") as f:
        f.write(noi)
    os.chmod(tep, 0o700)
    print(f"Đã cài {tep}")
    dung = shlex.split(lenh)[-1]
    d = git("-C", os.path.dirname(dung), "rev-parse", "--path-format=absolute", "--git-dir", "--git-common-dir", duoc=(0, 128)).split()
    if len(d) == 2 and d[0] != d[1]:
        print(f"LƯU Ý: hook gọi {dung}, nằm trong worktree phụ. Xoá worktree đó thì mọi lần đẩy bị chặn: cập nhật nhánh chính rồi chạy lại từ cây chính.")
    return 0


def main(ts=None):
    for o in (sys.stdout, sys.stderr):
        o.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(prog="tsu-phoi", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    con = ap.add_subparsers(dest="lenh", required=True)

    def them(ten, ham):
        p = con.add_parser(ten)
        p.set_defaults(ham=ham)
        return p
    them("xem", l_xem)
    p = them("nhan", l_nhan)
    p.add_argument("--vung", required=True)
    p.add_argument("--viec", default="")
    p.add_argument("--gio", type=float, default=12)
    p = them("giu", l_giu)
    p.add_argument("--phut", type=float, default=90)
    p.add_argument("--cho", type=float, default=0)
    them("nha", l_nha)
    them("tra", l_tra).add_argument("--nhanh")
    p = them("thu-hoi", l_thu_hoi)
    p.add_argument("--may", required=True, choices=MAY)
    p.add_argument("--nhanh", required=True)
    p.add_argument("--ly-do", required=True)
    them("so-adr", l_so_adr)
    p = them("kiem", l_kiem)
    p.add_argument("--pre-push", action="store_true")
    p.add_argument("--bat-buoc", action="store_true")
    p.add_argument("--nhanh")
    them("cai", l_cai)
    a = ap.parse_args(ts)
    try:
        if not git("config", "--get", "remote.origin.url", duoc=(0, 1, 128)).strip():
            raise Loi("phải đứng trong repo có remote origin", 2)
        return a.ham(a)
    except Loi as e:
        print(f"{ {1: 'TỪ CHỐI', 3: 'HẾT GIỜ'}.get(e.ma, 'KHÔNG KIỂM ĐƯỢC') }: {e}", file=sys.stderr)
        return e.ma


if __name__ == "__main__":
    sys.exit(main())
