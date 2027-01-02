#!/usr/bin/env python3
"""SessionStart hook (startup|clear|compact|resume): nap lai vi tri Phase dang lam.

Doc stdin JSON cua Claude Code, tim git root tu cwd, quet docs/PLAN*.md tim Phase
dau tien con muc `- [ ]`, in ra vai dong ngu canh ngan (stdout = additionalContext).
Khong bao gio lam hong phien: moi loi deu im lang, exit 0.
"""
import glob
import json
import os
import re
import subprocess
import sys


def git(cwd, *args):
    try:
        return subprocess.run(["git", "-C", cwd, *args], capture_output=True,
                              text=True, timeout=3).stdout.strip()
    except Exception:
        return ""


def first_open_phase(path):
    heading, open_count, first_item = None, 0, None
    current, found = None, None
    try:
        with open(path, encoding="utf-8") as f:
            lines = f.readlines()
    except Exception:
        return None
    for line in lines:
        if re.match(r"^#{2,3}\s", line):
            current = line.strip("# \n")
            if found is None and re.search(r"🔄|⬜", line):  # kieu emoji (tsuswico)
                found, first_item = current, "(xem muc ⬜/🔄 duoi tieu de)"
        m = re.match(r"^\s*[-*]\s+(?:\[ \]|⬜|🔄)\s+(.*)", line)
        if m:
            if found is None:
                found = current or "(khong co tieu de)"
                first_item = m.group(1).strip()
            if current == found:
                open_count += 1
    if found is None:
        return None
    return found, open_count, first_item


def security_audit(root):
    """SECURITY_BASELINE 12.2: tu siet quyen tep bi mat (600), canh bao token tho / tep bi mat bi git theo doi,
    nhac phieu xoay khoa (logs/handover/*-XK*) con MO. Khong bao gio in gia tri."""
    lines = []
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        sys.dont_write_bytecode = True
        from noleaklib import inspect_file, is_secret_path
    except Exception:
        return lines
    # khuon cu `YYYYMMDD-XK<n>_*` va khuon moi `YYYYMMDD_XK-<NNNN>_*` (ADR-0017)
    ho = os.path.join(root, "logs", "handover")
    for t in sorted(set(glob.glob(os.path.join(ho, "*-XK*.md")) + glob.glob(os.path.join(ho, "*_XK-*.md")))):
        try:
            head = open(t, encoding="utf-8").read(1500)
        except Exception:
            continue
        if re.search(r"Trạng thái\**:\**\s*(MỞ|ĐANG)", head):
            lines.append(f"- ⚠ PHIEU XOAY KHOA DANG MO: `{os.path.relpath(t, root)}` - MUST nhac chu du an ngay dau phien "
                         "(xoay/thu hoi bi mat da lo) truoc khi lam task; KHONG doc/in gia tri.")
    if not os.path.isdir(os.path.join(root, ".git")) and not os.path.isfile(os.path.join(root, ".git")):
        return lines
    fixed, raw, tracked = [], [], []
    for f in git(root, "ls-files", "--others", "--ignored", "--exclude-standard", "--directory").splitlines()[:5000]:
        if not f or f.endswith("/"):
            continue
        p = os.path.join(root, f)
        if not is_secret_path(p) or not os.path.isfile(p) or os.path.islink(p):
            continue
        try:
            if os.stat(p).st_mode & 0o077:
                os.chmod(p, 0o600)
                fixed.append(f)
            if not p.endswith((".pem", ".p12", ".pfx", ".keystore", ".jks", ".gpg", ".key", ".b64", ".json", ".sql", ".sh")) \
                    and inspect_file(p).get("format") in ("RAW_TOKEN", "MIXED_RAW"):
                raw.append(f)
        except OSError:
            pass
    for f in git(root, "ls-files").splitlines():
        if f and is_secret_path(os.path.join(root, f)) and not f.endswith((".crt", ".cer")) \
                and not re.search(r"(^|/)\.env\.(production|development|staging|test)$", f) and "corpus" not in f:
            p = os.path.join(root, f)
            if f.endswith((".pem", ".key")) and inspect_file(p).get("format") != "pem-private-key":
                continue  # chung chi / khoa CONG KHAI
            if f.endswith(".gpg") and "keyring" in f:
                continue  # keyring cong khai (APT)
            tracked.append(f)
    if fixed:
        lines.append(f"- [12.2] Da tu chmod 600 {len(fixed)} tep bi mat bi mo quyen: {', '.join(fixed[:4])}")
    if raw:
        lines.append(f"- [12.1 HARD STOP] Tep bi mat KHONG theo KEY=VALUE: {', '.join(raw[:4])} - bao chu du an, khong doc.")
    if tracked:
        lines.append(f"- [12.2] Tep ten bi mat DANG bi git theo doi (kiem tra co phai bi mat that): {', '.join(tracked[:4])}"
                     + (f" (+{len(tracked) - 4})" if len(tracked) > 4 else ""))
    return lines


def lich_do(root):
    """KN-0032 (SECURITY_BASELINE 12.10): workflow theo lich do lien tiep / deploy key mat - doc BO DEM do timer ghi
    (`lich-do.py --ghi`), KHONG goi mang. Loi bat ky => im lang."""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "lich_do", os.path.join(os.path.dirname(os.path.abspath(__file__)), "lich-do.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m.dong_nhac(m.repo_tu_remote(git(root, "remote", "get-url", "origin")))
    except Exception:
        return []


KHO_HE = re.compile(r"(^|[@/.])github\.com[/:](tsumind-org|TsuGameLabs|TsuTmyLINK)/", re.I)
KHO_HAN_NGAY = 8  # ADR-0058 muc 2 diem 6: xac-minh moi tuan


def kho_bi_mat(root, nha=None, bay_gio=None):
    """LM-134 (ADR-0058): MOT dong nhac dung kho, kem trang thai noi kho cua may; phien dieu phoi them mot dong khi luot `xac-minh` tuan
    con bo can sua hoac qua han. Chi `stat` tep khoa va doc tep trang thai do `tsu-kv` ghi: KHONG goi mang, KHONG mo tep bi mat. Loi => im lang."""
    try:
        import time
        nha = nha or os.path.expanduser("~")
        remote = git(root, "remote", "get-url", "origin")
        if not (os.path.abspath(root) in (nha, os.path.join(nha, "projects")) or KHO_HE.search(remote)):
            return []
        if not os.path.isfile(os.path.join(nha, ".local", "bin", "tsu-kv")) \
                or not os.path.isfile(os.path.join(nha, ".config", "tsumind", "bws-may-agent-doc.env")):
            return ["- [ADR-0058] May nay CHUA NOI KHO bi mat: viec can token thi DUNG va bao chu du an (scripts/kv/README.md muc 1.3), "
                    "KHONG tim token o noi khac"]
        bay_gio = time.time() if bay_gio is None else bay_gio
        try:
            with open(os.path.join(nha, ".local", "state", "tsumind", "kv-trang-thai.json"), encoding="utf-8") as f:
                tt = json.load(f)
        except (OSError, ValueError, RecursionError):
            tt = {}

        def muc(ten):  # -> (ket qua, so ngay, so bo can sua); tep hong, moc gio tuong lai hay qua 400 ngay deu coi la chua kiem
            x = tt.get(ten) if isinstance(tt, dict) else None
            if not isinstance(x, dict) or type(x.get("luc")) is not int or not bay_gio - 400 * 86400 < x["luc"] <= bay_gio + 3600:
                return "", 0, 0
            can = x.get("can_sua")
            return x.get("kq"), max(int((bay_gio - x["luc"]) // 86400), 0), can if type(can) is int and 0 <= can < 10000 else 0
        kq, ngay, _ = muc("may-agent-doc")
        tinh = (f"noi duoc, kiem {ngay} ngay truoc" + (", da cu: kiem lai" if ngay > KHO_HAN_NGAY else "")) if kq == "dat" else "lan kiem gan nhat LOI" if kq in ("loi", "chua-noi") else "chua kiem lan nao"
        out = [f"- [ADR-0058] Token chi lay tu kho ({tinh}): `tsu-kv kiem` truoc, roi `tsu-kv chay <bo> -- <lenh>`; ma khac 0 thi dung va bao, "
               "KHONG doc tep token"]
        # Chi may da cai lich tuan (scripts/kv/lich-xac-minh.sh) moi bi nhac ve lich do.
        if re.search(r"[/:]tsumind-org/tsumind-standards(\.git)?/?$", remote, re.I) \
                and os.path.isfile(os.path.join(nha, ".config", "systemd", "user", "tsumind-kv-xac-minh.timer")):
            kq, ngay, can = muc("xac-minh")
            loi = "luot gan nhat KHONG vao duoc kho" if kq == "loi" else "chua co luot nao" if kq != "dat" else f"qua {KHO_HAN_NGAY} ngay chua co luot moi" if ngay >= KHO_HAN_NGAY else \
                f"{can} bo can sua" if can > 0 else ""
            if loi:
                out.append(f"- [ADR-0058] Kiem token hang tuan: {loi} - chay `tsu-kv --tai-khoan may-agent-ghi xac-minh` roi sua trong ngay")
        return out
    except Exception:
        return []


def luu_y(tep, ten):
    """Phase UB2: chen bang "Luu y dang hieu luc" (toi da 6 dong x 300 ky tu) thay cho viec doc ca STATE. Khuon phai khop scripts/luu-y.py."""
    dau, cuoi = "<!-- LUU-Y:DAU -->", "<!-- LUU-Y:CUOI -->"
    try:
        with open(tep, encoding="utf-8", errors="replace") as f:
            nd = f.read()
    except OSError:
        return [f"- Trang thai: `{ten}`"]
    if dau not in nd and cuoi not in nd:
        return [f"- Trang thai: `{ten}`"]
    than = [d.strip() for d in nd.partition(dau)[2].partition(cuoi)[0].splitlines() if d.strip()]
    if nd.count(dau) != 1 or nd.count(cuoi) != 1 or nd.index(dau) > nd.index(cuoi) or len(than) > 6 \
            or any(not d.startswith("- ") or len(d) > 300 for d in than):
        return [f"- Trang thai: `{ten}` (bang luu y sai khuon: chay `luu-y.py --kiem`)"]
    return [f"- Luu y dang hieu luc (tu `{ten}`; KHONG doc ca tep, can chi tiet thi `luu-y.py --tim <chu>` trong scripts/ hoac .standards/scripts/):"] \
        + ["  " + d for d in than]


NGAY_RQ = 3  # HD-0061 (SECURITY_BASELINE 4.5.1): rà sâu repo mỗi 3 ngày
DONG_RQ = re.compile(r"^\| (\d{2}):(\d{2}) (\d{2})/(\d{2})/(\d{4}) \| (\d+) \|", re.M)


def ra_quet_dinh_ky(root, bay_gio=None):
    """HD-0061: repo theo bo quy uoc (co gh-ra-quet.sh) + remote GitHub, dong moi nhat cua logs/RA_QUET.md qua NGAY_RQ ngay
    (hoac chua co) => nhac chay ra sau TRUOC khi mo Phase moi. Chi doc tep cuc bo, KHONG goi mang. Loi => im lang."""
    import datetime
    try:
        sc = next((c for c in (".standards/scripts/gh-ra-quet.sh", "scripts/gh-ra-quet.sh")
                   if os.path.isfile(os.path.join(root, c))), None)
        if not sc or "github.com" not in git(root, "remote", "get-url", "origin"):
            return []
        lenh = f"`{sc} --sau --cong --ghi-nhat-ky`"
        now = bay_gio or datetime.datetime.now()
        moi = None
        nk = os.path.join(root, "logs", "RA_QUET.md")
        if os.path.isfile(nk):
            with open(nk, encoding="utf-8", errors="replace") as f:
                for m in DONG_RQ.finditer(f.read()):
                    try:
                        hh, mi, dd, mo, yy, vp = (int(x) for x in m.groups())
                        t = datetime.datetime(yy, mo, dd, hh, mi)
                    except ValueError:
                        continue
                    if moi is None or t > moi[0]:
                        moi = (t, vp)
        if moi is None:
            return [f"- [RQ-dinh-ky] Repo chua co lan ra sau nao (logs/RA_QUET.md): chay {lenh} TRUOC khi mo Phase moi "
                    "(SECURITY_BASELINE 4.5.1, HD-0061)"]
        ngay = (now - moi[0]).days
        if (now - moi[0]).total_seconds() > NGAY_RQ * 86400:
            return [f"- [RQ-dinh-ky] Repo chua ra sau {ngay} ngay (nguong {NGAY_RQ}): chay {lenh} TRUOC khi mo Phase moi, "
                    "xu ly moi phat hien (SECURITY_BASELINE 4.5.1, HD-0061)"]
        if moi[1] > 0:
            return [f"- [RQ-dinh-ky] Lan ra sau {moi[0].strftime('%H:%M %d/%m/%Y')} con {moi[1]} vi pham: xu ly (PR rieng hoac ly do "
                    "trong docs/THREAT_MODEL.md) truoc khi mo Phase moi (SECURITY_BASELINE 4.5.1)"]
    except Exception:
        return []
    return []


NOREPLY = re.compile(r"^(?:\d+\+)?([A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?)@users\.noreply\.github\.com$", re.I)


def danh_tinh_git(root, tsv=None):
    """XD-0035 (AGENT_PROTOCOL 6.3.1 diem 2a): repo co remote GitHub + may co tai-khoan-may.tsv, `git config user.email` hieu luc
    khong phai dia chi noreply cua mot login vai tro `agent`/`nguoi-duyet` (ADR-0032) => nhac sua TRUOC khi commit (commit tac gia `cam`/email la bi
    `duyet-pr.py` coi la NGOAI MAY, PR khong tu gop duoc). Chi doc tep cuc bo, KHONG goi mang, KHONG in email. Loi => im lang."""
    try:
        if not re.search(r"(^|[@/.])github\.com[/:]", git(root, "remote", "get-url", "origin")):
            return []
        tsv = tsv or os.environ.get("TAI_KHOAN_MAY") or os.path.expanduser("~/.local/share/tsumind/tai-khoan-may.tsv")
        if not os.path.isfile(tsv):
            return []
        vai_tro = {}
        with open(tsv, encoding="utf-8", errors="replace") as f:
            for dong in f:
                c = dong.rstrip("\n").split("\t")
                if len(c) >= 3 and not dong.startswith("#") and c[0] != "login":
                    vai_tro[c[0].strip().lower()] = c[2].strip()
        if "agent" not in vai_tro.values():
            return []
        email = git(root, "config", "user.email")
        m = NOREPLY.match(email)
        if m and vai_tro.get(m.group(1).lower()) in ("agent", "nguoi-duyet"):  # ADR-0032: tac gia commit = noreply `nguoi-duyet`
            return []
        if not email:
            ly_do = "chua dat"
        elif m:
            ly_do = f"noreply cua login vai tro `{vai_tro.get(m.group(1).lower(), 'ngoai danh sach')}`"
        else:
            ly_do = "khong phai dia chi noreply GitHub"
        return [f"- [6.3.1] git user.email cua repo lech danh tinh commit cua may ({ly_do}): commit se bi duyet-pr.py coi la NGOAI MAY. "
                "Dat danh tinh commit theo AGENT_PROTOCOL 6.3.1 diem 2a (`git config user.name` + `user.email` noreply cua "
                "tai khoan `nguoi-duyet`, ADR-0032) TRUOC khi commit (XD-0035, XD-0048)"]
    except Exception:
        return []


def _lay_khoa_ky(login, timeout=2):
    """Khoa Signing key CONG KHAI cua login (API cong khai, khong token). Chay trong luong daemon, tong <= 2.5 giay (DNS khong bi
    `timeout` cua urlopen gioi han - ra doc lap XD-0049 TB-1, hook SessionStart chi co 10 giay). Loi/qua gio => None."""
    import threading
    import urllib.request
    kq = {}

    def chay():
        try:
            req = urllib.request.Request(f"https://api.github.com/users/{login}/ssh_signing_keys",
                                         headers={"Accept": "application/vnd.github+json", "User-Agent": "tsumind-phase-context"})
            with urllib.request.urlopen(req, timeout=timeout) as r:  # nosec - URL hang, chi doc du lieu cong khai
                kq["ds"] = [k.get("key", "") for k in json.load(r) if isinstance(k, dict)]
        except Exception:
            pass
    t = threading.Thread(target=chay, daemon=True)
    t.start()
    t.join(2.5)
    return kq.get("ds")


def _ghi_an_toan(tep, noi_dung):
    """Ghi tep dem: khong theo symlink, quyen 600, thay nguyen tu (ra doc lap XD-0049 Thap-4)."""
    os.makedirs(os.path.dirname(tep), mode=0o700, exist_ok=True)
    tam = f"{tep}.{os.getpid()}.tam"
    fd = os.open(tam, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(noi_dung)
    os.replace(tam, tep)


def _doc_dem(tep, bay_gio, tuoi):
    if os.path.islink(tep) or not os.path.isfile(tep) or bay_gio - os.path.getmtime(tep) >= tuoi:
        return None
    with open(tep, encoding="utf-8") as f:
        return json.load(f)


def khoa_ky_commit(root, lay=None, cache_dir=None, bay_gio=None):
    """XD-0049 (ADR-0032 muc 2.4): repo bat `commit.gpgsign` dang SSH ma khoa `user.signingkey` CHUA dang ky Signing key tren tai khoan
    so huu `user.email` (email committer = tac gia tren may) => commit Unverified (`unknown_key`), ruleset `required_signatures` chan gop.
    Chi doc KHOA CONG KHAI (`.pub`), du lieu GitHub cong khai; dem 24 gio khi da dang ky, 30 phut khi chua (khong goi mang moi phien);
    loi/khong xac dinh duoc => im lang. KHONG in email/khoa."""
    try:
        import time
        if git(root, "config", "--bool", "commit.gpgsign") != "true" or git(root, "config", "gpg.format") != "ssh":
            return []
        m = NOREPLY.match(git(root, "config", "user.email"))
        if not m:
            return []  # email khong noreply: danh_tinh_git da nhac
        login = m.group(1).lower()
        sk = git(root, "config", "user.signingkey")
        if not sk:
            return [f"- [ADR-0032 2.4] repo bat ky commit (`commit.gpgsign`) nhung chua dat `user.signingkey` - dat khoa ky rieng (XD-0049)"]
        if sk.startswith("key::"):
            sk = sk[5:]
        if not re.match(r"^(ssh-|sk-|ecdsa-)", sk):
            duong = os.path.expanduser(sk)
            duong = duong if duong.endswith(".pub") else duong + ".pub"
            if not os.path.isfile(duong):
                return [f"- [ADR-0032 2.4] khong kiem duoc khoa ky commit: thieu tep `.pub` cua `user.signingkey` (`{sk}`) - dat khoa .pub "
                        "canh khoa rieng, duong dan that (XD-0049)"]
            with open(duong, encoding="utf-8", errors="replace") as f:
                sk = f.read()
        phan = sk.split()
        if len(phan) < 2:
            return []
        khoa = f"{phan[0]} {phan[1]}"
        cache_dir = cache_dir or os.path.expanduser("~/.cache/tsumind")
        tep = os.path.join(cache_dir, f"khoa-ky-{login}.json")
        tep_am = os.path.join(cache_dir, f"khoa-ky-{login}.chua.json")
        bay_gio = time.time() if bay_gio is None else bay_gio
        co = lambda ds: any(" ".join(str(k).split()[:2]) == khoa for k in ds or [])  # noqa: E731
        nhac = [f"- [ADR-0032 2.4] repo ky commit nhung khoa `user.signingkey` CHUA dang ky Signing key tren `{login}` (tai khoan cua "
                "user.email) => commit Unverified, ruleset required_signatures chan gop. 👤 chu du an dang ky khoa .pub (Settings > SSH and "
                "GPG keys > New SSH key > Key type: Signing Key) TRUOC khi day nhanh (XD-0049)"]
        if co(_doc_dem(tep, bay_gio, 86400)):
            return []
        am = _doc_dem(tep_am, bay_gio, 1800)
        if am is not None and khoa in am:
            return nhac
        ds = (lay or _lay_khoa_ky)(login)
        if ds is None:
            return []
        if co(ds):
            _ghi_an_toan(tep, json.dumps(ds))
            return []
        _ghi_an_toan(tep_am, json.dumps([khoa]))
        return nhac
    except Exception:
        return []


def may_lech_mau():
    """KN-0028: may lech mau quyen hoac ban cai hook cu hon repo => nhac chu du an MOT dong `!` (agent khong tu ap - 12.9).
    Goi `ap-mau-quyen.py --kiem` (chi doc); loi/het gio => im lang."""
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ap-mau-quyen.py")
    try:
        r = subprocess.run([sys.executable, "-I", tool, "--kiem"], capture_output=True, text=True, timeout=5)  # < timeout 10s của hook SessionStart
    except Exception:
        return []
    if r.returncode == 2 and r.stdout.startswith("TỪ CHỐI: "):  # vd công cụ cũ gặp mẫu mới; lệnh hằng tự tải bản mới nên một lệnh là đủ
        return [f"- [12.9] Cong cu ap quyen tren may khong doc duoc mau (co the da cu): nhac chu du an chay MOT dong `! {LENH_AP_MAU[0]}`"]
    if r.returncode != 1:
        return []
    m = re.search(r"LỆCH MẪU: (\d+)", r.stdout)
    # Chỉ nhận ĐÚNG một trong hai lệnh hằng (rà opus #312 lần 3): `--kiem` đọc mẫu/công cụ kiểm từ cây làm việc agent sửa được, nên
    # không được để nó đưa lệnh tuỳ ý vào lời nhắc chủ dự án tin. Giữ khớp với LENH_CAI / LENH_LAN_DAU của ap-mau-quyen.py (test khoá).
    lenh = next((x.strip()[2:] for x in r.stdout.splitlines() if x.strip()[2:] in LENH_AP_MAU and x.startswith("  ! ")), "")
    if not m or not lenh:
        return []
    mh = ", MO HINH mac dinh khac opusplan" if re.search(r"^\+ model = opusplan ", r.stdout, re.M) else ""
    return [f"- [12.9] May lech mau quyen/hook ({m.group(1)} thay doi, gom ca tep hook cu{mh}): nhac chu du an chay MOT dong `! {lenh}`"]


LENH_AP_MAU = (
    "/usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi",
    "/usr/bin/curl -q -fsSL --proto =https --tlsv1.2 "
    "https://raw.githubusercontent.com/tsumind-org/tsumind-standards/main/scripts/agent-hooks/ap-mau-quyen.py | /usr/bin/python3 -I - --ghi",
)


def bat_kiem_mot_may(root):
    """ADR-0055 (HD-0263): chay `kiem-mot-may.py --mot-dong` SONG SONG voi phan con lai cua hook (co `git fetch`, tran 5 giay)."""
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kiem-mot-may.py")
    try:
        if not os.path.isfile(tool) or not re.search(r"(^|[@/.])github\.com[/:]", git(root, "remote", "get-url", "origin")):
            return None
        return subprocess.Popen([sys.executable, "-I", tool, "--repo", root, "--mot-dong", "--han", "5"], stdout=subprocess.PIPE,
                                stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
    except Exception:
        return None


def ket_qua_mot_may(p, con_lai):
    """Mot dong ket qua; loi hoac qua han thi nhac chay tay, khong im lang (im lang se bi hieu la da kiem dat)."""
    if p is None:
        return []
    try:
        ra, _ = p.communicate(timeout=max(0.2, con_lai))
        dong = ra.decode("utf-8", "replace").strip().splitlines()
        if not dong and p.returncode == 0:
            return []
        if dong and dong[0].startswith("[ADR-0055] "):
            return ["- " + dong[0][:900]]
    except Exception:
        p.kill()
    return ["- [ADR-0055] CHUA KIEM duoc ban cu va may khac: chay `python3 ~/.claude/hooks/kiem-mot-may.py` TRUOC khi sua tep dau tien"]


def bat_dem_phieu(root):
    """ADR-0059: hoi so phieu kenh chua doc, chay song song. Chi o repo cua he TsuMIND, `~` hay `~/projects`, chi khi may da cai `tsu-kenh`."""
    tool = os.path.expanduser("~/.local/bin/tsu-kenh")
    try:
        nha = os.path.expanduser("~")
        if not os.path.isfile(tool) or not (os.path.abspath(root) in (nha, os.path.join(nha, "projects")) or re.search(
                r"github\.com[/:](tsumind-org|TsuGameLabs|TsuTmyLINK)/", git(root, "remote", "get-url", "origin"))):
            return None
        return subprocess.Popen([sys.executable, "-I", tool, "dem"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
    except Exception:
        return None


def ket_qua_phieu(p, con_lai):
    """Chi nhan DUNG khuon dong dem (so phieu, nhan may): tieu de phieu do may khac viet khong duoc vao dau phien."""
    if p is None:
        return []
    try:
        dong = p.communicate(timeout=max(0.2, con_lai))[0].decode("utf-8", "replace").strip()
    except Exception:
        p.kill()
        dong = None
    if dong is None or p.returncode:
        return ["- [Kênh phiếu] CHƯA KIỂM được phiếu từ máy khác: chạy `tsu-kenh xem`"]
    if re.fullmatch(r"\[Kênh phiếu\] \d+ phiếu chưa đọc cho máy (dell|lm|vp|asus): #\d+(, #\d+)*\. Đọc: `tsu-kenh doc <số>`\.", dong):
        return ["- " + dong]
    return []


def main():
    import time
    bat_dau = time.monotonic()
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    cwd = data.get("cwd") or os.getcwd()
    source = data.get("source", "")
    root = git(cwd, "rev-parse", "--show-toplevel") or cwd
    mot_may = bat_kiem_mot_may(root)
    phieu = bat_dem_phieu(root)
    out = []

    plans = sorted(glob.glob(os.path.join(root, "docs", "PLAN*.md")))
    hit = False
    for p in plans:
        r = first_open_phase(p)
        if r:
            phase, n, item = r
            rel = os.path.relpath(p, root)
            out.append(f"- Ke hoach: `{rel}` - Phase dang mo: \"{phase}\" ({n} muc chua xong), muc ke: {item[:120]}")
            hit = True
            break
    if not hit and plans:
        rels = ", ".join(f"`{os.path.relpath(p, root)}`" for p in plans[:3])
        out.append(f"- Ke hoach: {rels} (khong co checklist `[ ]` - xem Phase dang lam trong STATE)")

    for s in ("logs/STATE.md", "STATE.md"):
        if os.path.isfile(os.path.join(root, s)):
            out += luu_y(os.path.join(root, s), s)
            break
    nhat_ky = sorted(glob.glob(os.path.join(root, "logs", "state", "*.md")), key=os.path.getmtime, reverse=True)
    if nhat_ky:
        out.append("- Nhat ky tung may (doc muc dau tep cua may minh): "
                   + ", ".join(f"`{os.path.relpath(p, root)}`" for p in nhat_ky[:6]))
    ho = sorted(glob.glob(os.path.join(root, "logs", "handover", "*.md")))
    if ho:
        out.append(f"- Phieu ban giao moi nhat: `{os.path.relpath(ho[-1], root)}`")

    out += security_audit(root)
    out += lich_do(root)
    out += kho_bi_mat(root)
    out += ra_quet_dinh_ky(root)
    out += danh_tinh_git(root)
    out += khoa_ky_commit(root)
    out += may_lech_mau()
    out += ket_qua_mot_may(mot_may, bat_dau + 7 - time.monotonic())  # hook co tran 10 giay
    out += ket_qua_phieu(phieu, bat_dau + 7.5 - time.monotonic())

    if not out and source == "startup":
        return  # repo khong theo quy trinh Phase: khong chen gi khi mo phien

    branch = git(root, "branch", "--show-current")
    dirty = git(root, "status", "--porcelain")
    head = [f"[Quy trinh Phase - nguon: {source or 'session'}] Repo `{os.path.basename(root)}`"
            + (f", nhanh `{branch}`" if branch else "")
            + (f", {len(dirty.splitlines())} tep chua commit" if dirty else "")]
    if source in ("clear", "compact"):
        head.append("- Ngu canh vua duoc lam sach/nen: KHONG dua vao lich su chat; doc lai cac tep duoi day (chi phan lien quan) roi lam tiep dung Phase dang mo.")
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # locale ASCII: chu co dau khong duoc lam mat ca khoi nhac
    except Exception:
        pass
    print("\n".join(head + out))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
