#!/usr/bin/env python3
"""duyet-pr.py - agent tự Approve + gộp PR của máy qua rào chắn TẤT ĐỊNH (ADR-0015, ADR-0020, ADR-0024; chủ dự án ủy quyền 03 + 04 + 05/12/2026).

Chủ dự án ủy quyền agent tự Approve (không thao tác tay) để duyệt + gộp nhanh và chính xác. Lệnh Approve trần
(`GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) gh pr review ...`) bị bộ phân loại Claude Code chặn và không có rào chắn máy
⇒ thay bằng công cụ này: chủ dự án CÀI vào `~/.claude/hooks/` (agent không ghi được - hook `quyen-guard.py` + deny `Edit`) và cho
phép đúng một quy tắc `Bash(python3 ~/.claude/hooks/duyet-pr.py *)`. Agent không sửa được rào chắn ⇒ không tự nới được.

Rào chắn (thiếu một ⇒ KHÔNG Approve):
  1. `kiem-tai-khoan-may.sh` (cạnh tệp này) OK - tài khoản active là `agent`.
  2. `kiem-tai-khoan-may.sh --pr <n> --repo <o/r>` thoát 0 - PR của máy (tác giả `agent`, mọi commit của tài khoản trên máy);
     hoặc thoát 3 - PR Dependabot (ADR-0024 mục 2.3): mọi commit của `dependabot[bot]` (committer bot/`web-flow`), cần `--da-ra`
     (đã rà ghi chú phát hành + diff); bản MAJOR (kể cả `0.x` đổi minor, hoặc tiêu đề không đọc được phiên bản) thêm `--ra-doc-lap`.
  3. PR mở, không nháp, không xung đột (`mergeable_state` khác `dirty`); tác giả khác người duyệt.
  4. Mọi check trên head SHA xong và đạt (`success`/`neutral`/`skipped`), có ít nhất một check. Ngoại lệ DUY NHẤT: check có tên
     trong `.github/check-ghim-duyet.txt` đọc từ NHÁNH MẶC ĐỊNH (không phải từ PR) - check đòi lượt duyệt đúng head SHA (ADR-0014 2.4.1).
  4b. Nhánh đích có luật ruleset `required_signatures` ⇒ mọi commit của PR phải Verified; không thì trượt TRƯỚC Approve, in sha + lý do
     GitHub (`unknown_key`, `unsigned`...) - XD-0049, ADR-0032 mục 2.4. Gộp bị `blocked` cũng in lý do chữ ký nếu có.
  5. Làn C (ADR-0020, thay nhóm DỪNG của ADR-0014 2.3): ruleset, CODEOWNERS, khoá/chứng thư, cấu hình ký/updater/deploy/phát hành
     (trừ tài liệu `.md`/`.txt`), quyền/hook Claude Code, bản gốc hook agent (gồm chính tệp này), giấy phép/bản quyền/cổng bản quyền/
     kênh ủng hộ (ADR-0024: phần của chủ dự án nay đi làn C thay vì thoát 3); workflow THÊM dòng `permissions:`,
     `secrets.`, `environment:`, `pull_request_target`, `workflow_run`, hoặc `uses:` action chưa có trong phần bị thay của diff
     ⇒ bắt buộc CẢ `--da-ra` lẫn `--ra-doc-lap "<kết luận của subagent model opus rà độc lập>"` (mỗi cái >= 40 ký tự).
  6. PR chạm tệp nhạy cảm còn lại (làn B) ⇒ bắt buộc `--da-ra "<kết luận rà sâu>"` (>= 40 ký tự), ghi vào nội dung Approve.
  7. PR không phải của máy (tác giả hoặc commit của tài khoản ngoài máy) ⇒ thoát 4: KHÔNG Approve, BÁO NGAY chủ dự án.
  7b. Làn bản quyền (ADR-0023, nới bởi ADR-0024 - BG-0004, chủ dự án 05/12/2026): check `Bảo vệ bản quyền` ĐỎ ⇒ bắt buộc CẢ `--da-ra`
     lẫn `--ra-doc-lap` như làn C. Phần của chủ dự án (`LICENSE*`/`NOTICE*`/`COPYING*`/`TRADEMARKS*`/`AUTHORS*`, chính cổng, kênh ủng
     hộ, dòng thêm/bỏ chứa dấu hiệu bản quyền theo `dau_hieu_bao_ve` ở nhánh đích + nhánh mặc định, tệp không có patch) KHÔNG còn thoát
     3: được liệt kê vào lý do làn C và nội dung Approve để hậu kiểm. Approve xong công cụ tự chạy lại cổng (`pull_request_target` không
     tự chạy lại) và, khi `--gop`, chờ cổng xanh rồi mới gộp. Tên `Bảo vệ bản quyền` trong `check-ghim-duyet.txt` KHÔNG miễn được rào này.
  8. --gop chỉ khi nhánh đích là nhánh mặc định (KN-0024: PR xếp chồng gộp nhầm vào nhánh gốc); gộp xong kiểm commit gộp là tổ tiên
     của nhánh mặc định.
--gop: Approve xong thì gộp luôn bằng tài khoản `agent`, ghim đúng head SHA đã kiểm (`sha`), cách gộp theo cài đặt repo (squash, rồi
merge), rồi xoá nhánh nguồn cùng repo. Gộp qua công cụ để lệnh khớp đúng một quy tắc `allow`; không bao giờ `--admin`/bypass.
Approve gắn đúng head SHA đã kiểm (`commit_id`) ⇒ có commit mới chen vào thì GitHub không tính lượt duyệt này cho commit đó.
Nhật ký kiểm toán: `~/.local/share/tsumind/duyet-pr.log` (TSV, không bí mật). Token người duyệt chỉ nằm trong biến môi trường của
tiến trình con, không in.

Chạy:  python3 ~/.claude/hooks/duyet-pr.py --repo <o/r> --pr <n> [--da-ra "<kết luận>"] [--ra-doc-lap "<kết luận>"] [--gop] [--thu]
       --thu: chỉ kiểm rào chắn, không Approve, không gộp.
Mã thoát: 0 đã Approve (và đã gộp nếu --gop; hoặc --thu đạt), 1 trượt rào chắn / GitHub từ chối gộp, 2 lỗi dùng/mạng,
          4 PR của tài khoản ngoài máy - báo ngay chủ dự án. (Mã 3 "chờ chủ dự án" của ADR-0023 đã bỏ từ ADR-0024.)
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse

NGUOI_DUYET = "nguyentrangtinhsu"
DS_TAI_KHOAN = os.environ.get("TAI_KHOAN_MAY") or os.path.expanduser("~/.local/share/tsumind/tai-khoan-may.tsv")
ID_AGENT = 291851597  # ID GitHub của tài khoản agent: không đổi khi đổi tên, người khác không chiếm được (HD-0249)
LOGIN_AGENT = TAI_KHOAN_AGENT = ""  # login GitHub trả về; nhãn cho `gh auth token --user`. Rỗng tới khi nap_agent() kiểm xong
HERE = os.path.dirname(os.path.abspath(__file__))
KIEM = os.path.join(HERE, "kiem-tai-khoan-may.sh")
NHAT_KY = os.path.expanduser("~/.local/share/tsumind/duyet-pr.log")
REPO_CO_BANG = "repo-co-bang-dieu-phoi.txt"  # cạnh nhật ký: repo đã từng thấy bảng của `tsu-phoi`
GIOI_HAN_DIFF_TEP = 300  # API diff GitHub từ chối PR nhiều hơn số tệp này (HTTP 406, KN-0036)
CHECK_DAT = {"success", "neutral", "skipped"}
LOAI_DUNG = ("ruleset", "CODEOWNERS", "khoá/chứng thư", "deploy/updater/ký", "phát hành/ký/updater", "quyền/hook Claude Code",
             "hook bảo mật agent", "bản quyền", "kênh ủng hộ")  # "bản quyền" khớp cả "cổng bản quyền" (ADR-0024)
LOAI_DUNG_TRU_TAI_LIEU = ("deploy/updater/ký", "phát hành/ký/updater")
WF_DUNG = re.compile(r"^\s*(permissions\s*:|environment\s*:)|secrets\.|pull_request_target|workflow_run")
CHECK_BAN_QUYEN = "Bảo vệ bản quyền"
WF_PHAT_HANH = re.compile(r"release|publish|deploy|sign|updater|phat-hanh|trien-khai", re.I)
GOP_DUOC = {"clean", "has_hooks"}
# Dấu hiệu bản quyền mặc định (bằng `templates/ban-quyen/ban-quyen.example.json`); hợp với cấu hình nhánh mặc định của repo.
DAU_HIEU_MAC_DINH = ("Copyright", "©", "SPDX-License-Identifier", "Licensed under", "All rights reserved", "trademark")
# Phần của chủ dự án (ADR-0023 mục 2.2) - từ ADR-0024 đi làn C (liệt kê để hậu kiểm), không còn thoát 3.
TEP_CHU_DU_AN = re.compile(r"(^|/)(LICENSE|NOTICE|COPYING|TRADEMARKS|AUTHORS)[^/]*$|(^|/)scripts/bao-ve-ban-quyen[^/]*$"
                           r"|(^|/)config/ban-quyen\.json$|(^|/)\.github/workflows/bao-ve-ban-quyen[^/]*$", re.I)
LOAI_CHU_DU_AN = ("bản quyền", "kênh ủng hộ")
CHO_CONG_GIAY = 300
BOT_DEPENDABOT = {"dependabot[bot]"}
PHIEN_BAN = re.compile(r"\bfrom v?(\d+)\.(\d+)\S* to v?(\d+)\.(\d+)", re.I)
USES = re.compile(r"^\s*-?\s*uses\s*:\s*['\"]?([^@'\"\s]+)@")


class TruotRaoChan(Exception):
    """Trượt rào chắn (mã 1), lỗi (2), PR ngoài máy (4)."""

    def __init__(self, ly_do: str, ma: int = 1):
        super().__init__(ly_do)
        self.ma = ma


def chay(cmd: list[str], token_user: str | None = None, nhap: str | None = None) -> tuple[int, str]:
    """Chạy lệnh, trả (mã thoát, stdout). token_user: đặt GH_TOKEN của nhãn đó cho tiến trình con (không in)."""
    env = dict(os.environ)
    if token_user:
        r = subprocess.run(["gh", "auth", "token", "--user", token_user], capture_output=True, text=True)
        if r.returncode != 0 or not r.stdout.strip():
            raise TruotRaoChan(f"không lấy được token nhãn {token_user} (gh auth)", 2)
        env["GH_TOKEN"] = r.stdout.strip()
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, input=nhap)
    return r.returncode, r.stdout


_GIONG_BI_MAT = re.compile(r"(gh[pousr]_|github_pat_)[A-Za-z0-9_]+|[A-Za-z0-9+/_=-]{32,}")


def loi_github(out: str) -> str:
    """Lý do GitHub trả về khi gọi API thất bại (LO-0062): status, message, errors; che chuỗi giống bí mật, cắt 300 ký tự."""
    try:
        j = json.loads(out or "")
    except ValueError:
        j = None
    if not isinstance(j, dict):
        tho = (out or "").strip()
        return " - GitHub: " + (_GIONG_BI_MAT.sub("<che>", tho)[:300] if tho else "không trả nội dung")
    phan = [str(j[k]) for k in ("status", "message") if j.get(k)]
    loi = j.get("errors")
    for e in (loi if isinstance(loi, list) else [loi] if loi else []):
        phan.append(str(e.get("message") or e.get("code") or e) if isinstance(e, dict) else str(e))
    return " - GitHub: " + (_GIONG_BI_MAT.sub("<che>", "; ".join(phan))[:300] if phan else "không có lý do")


def nap_agent() -> None:
    """Đọc dòng vai trò `agent` DUY NHẤT của danh sách máy, rồi đòi token của nhãn đó đúng là tài khoản ID_AGENT mang đúng login.
    Sai bất kỳ điều gì ⇒ dừng, không lùi về tên cũ: tên cũ có thể đã thuộc người khác sau khi đổi tên."""
    global LOGIN_AGENT, TAI_KHOAN_AGENT
    try:
        with open(DS_TAI_KHOAN, encoding="utf-8") as f:
            cot = [d.rstrip("\r\n").split("\t") for d in f if not d.startswith("#")]
    except (OSError, UnicodeDecodeError) as e:
        raise TruotRaoChan(f"không đọc được danh sách tài khoản máy ({type(e).__name__})", 2) from None
    agent = [c for c in cot if len(c) >= 3 and c[2].strip() == "agent"]
    if len(agent) != 1 or not agent[0][0].strip() or not agent[0][1].strip():
        raise TruotRaoChan(f"danh sách tài khoản máy phải có đúng một dòng `agent` đủ login và nhãn (đang có {len(agent)})", 2)
    login, nhan = agent[0][0].strip(), agent[0][1].strip()
    ma, out = chay(["gh", "api", "user"], token_user=nhan)
    try:
        u = json.loads(out) if ma == 0 else None
    except ValueError:
        u = None
    if not isinstance(u, dict):
        raise TruotRaoChan(f"không đọc được tài khoản của nhãn `{nhan}`", 2)
    if u.get("id") != ID_AGENT or str(u.get("login")).lower() != login.lower():
        raise TruotRaoChan(f"nhãn `{nhan}` là tài khoản `{u.get('login')}` (ID {u.get('id')}), không phải tài khoản agent `{login}` (ID {ID_AGENT})")
    LOGIN_AGENT, TAI_KHOAN_AGENT = login, nhan


def gh_json(path: str, user: str | None = None):
    ma, out = chay(["gh", "api", "-H", "Accept: application/vnd.github+json", path], token_user=user or TAI_KHOAN_AGENT)
    if ma != 0:
        raise TruotRaoChan(f"gh api {path} lỗi (mã {ma})", 2)
    return json.loads(out or "null")


def phan_loai_tep(tep: list[str]) -> dict[str, str]:
    """Tệp nhạy cảm -> lý do, theo `kiem-tai-khoan-may.sh --tep-nhay-cam` (một nguồn sự thật)."""
    _, out = chay(["bash", KIEM, "--tep-nhay-cam"], nhap="\n".join(tep) + "\n")
    kq = {}
    for dong in out.splitlines():
        m = re.match(r"^NHẠY CẢM \((.+)\): (.+)$", dong.strip())
        if m:
            kq[m.group(2)] = m.group(1)
    return kq


def tach_diff(diff: str) -> dict[str, tuple[list[str], list[str]]]:
    """Tệp -> (dòng thêm, dòng bỏ)."""
    kq: dict[str, tuple[list[str], list[str]]] = {}
    hien = None
    for dong in diff.splitlines():
        if dong.startswith("diff --git "):
            m = re.match(r"diff --git a/(.+) b/(.+)$", dong)
            hien = m.group(2) if m else None
            if hien:
                kq.setdefault(hien, ([], []))
        elif hien and dong.startswith("+") and not dong.startswith("+++"):
            kq[hien][0].append(dong[1:])
        elif hien and dong.startswith("-") and not dong.startswith("---"):
            kq[hien][1].append(dong[1:])
    return kq


def la_workflow(p: str) -> bool:
    return bool(re.search(r"(^|/)\.github/(workflows|actions)/", p))


def kiem_dung(nhay: dict[str, str], dien: dict[str, tuple[list[str], list[str]]]) -> list[str]:
    """Danh sách lý do thuộc nhóm DỪNG ADR-0014 2.3."""
    ly_do = []
    for p, loai in sorted(nhay.items()):
        if any(k in loai for k in LOAI_DUNG):
            if any(k in loai for k in LOAI_DUNG_TRU_TAI_LIEU) and p.lower().endswith((".md", ".txt")):
                continue
            ly_do.append(f"{p}: {loai}")
    for p in sorted(nhay):
        # Workflow phát hành/ký/deploy (giữ secret ký): làn C kể cả khi chỉ nâng SHA action (rà độc lập 05/12/2026).
        if la_workflow(p) and WF_PHAT_HANH.search(p.rsplit("/", 1)[-1]):
            ly_do.append(f"{p}: workflow phát hành/ký/deploy")
    for p, (them, bo) in sorted(dien.items()):
        if not la_workflow(p):
            continue
        action_cu = {m.group(1) for d in bo if (m := USES.match(d))}
        for d in them:
            if WF_DUNG.search(d):
                ly_do.append(f"{p}: workflow thêm `{d.strip()[:80]}` (quyền/bí mật/environment/trigger nguy hiểm)")
            m = USES.match(d)
            if m and not m.group(1).startswith("./") and m.group(1) not in action_cu:
                ly_do.append(f"{p}: action mới `{m.group(1)}`")
    return ly_do


def doc_cau_hinh_ban_quyen(repo: str, nhanh: str) -> dict:
    """`config/ban-quyen.json` ở nhánh `nhanh`. 404 ⇒ {} (repo không có cổng/cấu hình); lỗi khác ⇒ trượt (không đoán)."""
    ma, out = chay(["gh", "api", "-H", "Accept: application/vnd.github+json",
                    f"repos/{repo}/contents/config/ban-quyen.json?ref={urllib.parse.quote(nhanh)}"], token_user=TAI_KHOAN_AGENT)
    if ma != 0:
        if '"Not Found"' in (out or "") or '"status":"404"' in (out or "").replace(" ", ""):
            return {}
        raise TruotRaoChan(f"không đọc được config/ban-quyen.json ở `{nhanh}` (mã {ma}) - làn bản quyền không đoán, chạy lại sau", 2)
    try:
        d = json.loads(out or "null")
        cfg = json.loads(base64.b64decode(d["content"]).decode("utf-8"))
        return cfg if isinstance(cfg, dict) else {}
    except (ValueError, KeyError, TypeError) as e:
        raise TruotRaoChan(f"config/ban-quyen.json ở `{nhanh}` không đọc được ({type(e).__name__}) - sửa cấu hình rồi chạy lại")


def dau_hieu_ban_quyen(repo: str, nhanh: list[str]) -> tuple[str, ...]:
    """Bộ mặc định hợp `dau_hieu_bao_ve` ở nhánh đích của PR và nhánh mặc định (cổng đọc ở nhánh đích; PR không sửa được)."""
    them: list[str] = []
    for n in dict.fromkeys(nhanh):
        them += [x for x in (doc_cau_hinh_ban_quyen(repo, n).get("dau_hieu_bao_ve") or []) if isinstance(x, str) and x.strip()]
    return tuple(dict.fromkeys(list(DAU_HIEU_MAC_DINH) + them))


def tep_cua_pr(repo: str, pr: int) -> list[dict]:
    """`pulls/{n}/files` có phân trang - đúng nguồn cổng dùng (`filename`, `previous_filename`, `status`, `patch`)."""
    tep: list[dict] = []
    for trang in range(1, 31):
        d = gh_json(f"repos/{repo}/pulls/{pr}/files?per_page=100&page={trang}")
        if not isinstance(d, list):
            raise TruotRaoChan("pulls/files trả dữ liệu lạ", 2)
        tep += d
        if len(d) < 100:
            return tep
    raise TruotRaoChan("PR quá 3000 tệp - API không trả hết, tách PR nhỏ hơn")


def dong_patch(patch: str) -> tuple[list[str], list[str]]:
    """(thêm, bỏ) từ `patch` của API (bắt đầu bằng `@@`, không có tiêu đề `---`/`+++` ⇒ dòng `-- Copyright` không bị bỏ sót)."""
    them, bo = [], []
    for d in patch.split("\n"):
        if d.startswith("@@"):
            continue
        if d.startswith("+"):
            them.append(d[1:])
        elif d.startswith("-"):
            bo.append(d[1:])
    return them, bo


def kiem_chu_du_an(tep: list[dict], dau_hieu: tuple[str, ...]) -> list[str]:
    """Lý do PR chạm phần của chủ dự án (ADR-0024: làn C, liệt kê để hậu kiểm). Xét cả tên cũ khi đổi tên/chép."""
    ten = sorted({t for f in tep for t in (f.get("filename"), f.get("previous_filename")) if t})
    nhay = phan_loai_tep(ten)
    thap = [h.lower() for h in dau_hieu]
    ly_do = []
    for f in tep:
        cac_ten = [t for t in (f.get("filename"), f.get("previous_filename")) if t]
        cham = [f"{t}: {nhay.get(t) or 'tệp của chủ dự án'}" for t in cac_ten
                if TEP_CHU_DU_AN.search(t) or any(k in nhay.get(t, "") for k in LOAI_CHU_DU_AN)]
        if cham:
            ly_do += cham
            continue
        patch = f.get("patch")
        if not isinstance(patch, str):
            ly_do.append(f"{f.get('filename')}: không có patch (nhị phân/quá lớn, trạng thái {f.get('status')}) - không kiểm được dấu hiệu")
            continue
        them, bo = dong_patch(patch)
        for dau, ds in (("+", them), ("-", bo)):
            hit = next((d for d in ds if any(h in d.lower() for h in thap)), None)
            if hit is not None:
                ly_do.append(f"{f.get('filename')}: dòng {dau} chứa dấu hiệu bản quyền `{hit.strip()[:60]}`")
                break
    return ly_do


def check_ghim_duyet(repo: str, nhanh_mac_dinh: str) -> set[str]:
    try:
        d = gh_json(f"repos/{repo}/contents/.github/check-ghim-duyet.txt?ref={nhanh_mac_dinh}")
    except TruotRaoChan:
        return set()
    if not isinstance(d, dict) or "content" not in d:
        return set()
    txt = base64.b64decode(d["content"]).decode("utf-8", "replace")
    return {s.strip() for s in txt.splitlines() if s.strip() and not s.lstrip().startswith("#")}


def kiem_check(repo: str, sha: str, mien: set[str]) -> bool:
    """Trượt nếu check chưa xanh. Trả True khi DUY NHẤT `Bảo vệ bản quyền` đỏ (đã xong) - làn bản quyền xét tiếp.
    Hơn một check tên `Bảo vệ bản quyền` (workflow khác trùng tên) ⇒ trượt: không biết lượt nào là cổng thật."""
    mien = set(mien) - {CHECK_BAN_QUYEN}
    ban_quyen_do = False
    d = gh_json(f"repos/{repo}/commits/{sha}/check-runs?per_page=100")
    runs = d.get("check_runs", [])
    if sum(1 for r in runs if r.get("name") == CHECK_BAN_QUYEN) > 1:
        raise TruotRaoChan(f"có hơn một check tên `{CHECK_BAN_QUYEN}` trên head SHA (trùng tên) - chủ dự án duyệt tay")
    if d.get("total_count", len(runs)) > len(runs):
        raise TruotRaoChan(f"hơn {len(runs)} check - công cụ không đọc hết, chủ dự án duyệt tay")
    stt = gh_json(f"repos/{repo}/commits/{sha}/status").get("statuses", [])
    if not runs and not stt:
        raise TruotRaoChan("head SHA chưa có check nào - chờ CI")
    xau = []
    for r in runs:
        ten = r.get("name", "")
        if r.get("status") != "completed":
            if ten not in mien:
                xau.append(f"{ten}: đang chạy")
        elif r.get("conclusion") not in CHECK_DAT and ten == CHECK_BAN_QUYEN and r.get("conclusion") == "failure":
            ban_quyen_do = True
        elif r.get("conclusion") not in CHECK_DAT and ten not in mien:
            xau.append(f"{ten}: {r.get('conclusion')}")
    for s in stt:
        if s.get("state") != "success" and s.get("context") not in mien:
            xau.append(f"{s.get('context')}: {s.get('state')}")
    if xau:
        raise TruotRaoChan("check chưa xanh: " + "; ".join(xau[:8]))
    return ban_quyen_do


LOAI_CAP_NHAT = re.compile(r"update-type:\s*version-update:semver-(\w+)")
PHIEN_BAN_PHU_THUOC = re.compile(r"dependency-version:\s*v?(\S+)")


# PR của bot mà update-branch thì có commit của tài khoản máy ⇒ kiem_dependabot trả 4 (AGENT_PROTOCOL.md mục cập nhật nhánh PR).
CACH_CAP_NHAT = "gh pr update-branch rồi chạy lại (PR Dependabot: bình luận `@dependabot recreate`, không update-branch)"


def la_major(tieu_de: str, thong_diep: list[str]) -> bool:
    """MAJOR khi TIÊU ĐỀ hoặc METADATA commit của bot báo MAJOR (rà độc lập 05/12: tiêu đề sửa được nên không đủ một mình).
    Tiêu đề: mọi cặp `from a.b to c.d`, không có cặp nào ⇒ MAJOR. Metadata (`updated-dependencies:` do Dependabot ghi trong commit):
    `semver-major`, `semver-minor` với phiên bản `0.x`, hoặc commit thiếu `update-type` ⇒ MAJOR."""
    cap = PHIEN_BAN.findall(tieu_de or "")
    if not cap or any(int(a) != int(c) or (int(a) == 0 and int(b) != int(d)) for a, b, c, d in cap):
        return True
    for msg in thong_diep:
        loai = LOAI_CAP_NHAT.findall(msg or "")
        if not loai or any(x not in ("patch", "minor") for x in loai):
            return True
        if "minor" in loai and any(v.startswith("0.") for v in PHIEN_BAN_PHU_THUOC.findall(msg)):
            return True
    return False


def kiem_dependabot(repo: str, pr: int) -> list[dict]:
    """PR Dependabot chỉ được có commit THẬT của bot: tác giả `dependabot[bot]`, committer `web-flow`, chữ ký GitHub hợp lệ
    (`verification.verified` + `reason == valid` - login suy từ email nên giả được, chữ ký thì không). Sai ⇒ coi như ngoài máy (4)."""
    cs = gh_json(f"repos/{repo}/pulls/{pr}/commits?per_page=100")
    if not isinstance(cs, list) or not cs:
        raise TruotRaoChan("PR Dependabot không đọc được commit", 2)
    if len(cs) >= 100:
        raise TruotRaoChan("PR Dependabot >= 100 commit - không xét hết")
    for c in cs:
        ta = (c.get("author") or {}).get("login")
        cm = (c.get("committer") or {}).get("login")
        ver = ((c.get("commit") or {}).get("verification") or {})
        if ta not in BOT_DEPENDABOT or cm != "web-flow" or ver.get("verified") is not True or ver.get("reason") != "valid":
            raise TruotRaoChan(f"PR Dependabot có commit {str(c.get('sha'))[:12]} không phải commit đã ký của bot ('{ta}'/'{cm}', "
                               f"ký: {ver.get('reason')}) - KHÔNG Approve. Do máy này chạy update-branch ⇒ bình luận `@dependabot recreate` rồi "
                               "chờ CI; không rõ nguồn commit ⇒ BÁO NGAY chủ dự án", 4)
    return cs


def kiem_chu_ky(repo: str, pr: int, nhanh: str, sha: str = "") -> list[str] | None:
    """XD-0049: nhánh đích có luật `required_signatures` (ruleset) ⇒ liệt kê commit của PR chưa Verified kèm lý do GitHub
    (`unknown_key`, `unsigned`, `bad_email`...). [] = không bắt buộc ký hoặc mọi commit Verified; None = không xác định (đọc luật/commit
    lỗi, head đổi) - gop() vẫn chặn ở `blocked`, rào này chỉ chẩn đoán sớm. Chỉ đọc ruleset, không đọc bảo vệ nhánh kiểu cũ."""
    import urllib.parse
    ma, out = chay(["gh", "api", "-H", "Accept: application/vnd.github+json",
                    f"repos/{repo}/rules/branches/{urllib.parse.quote(nhanh, safe='/')}?per_page=100"], token_user=TAI_KHOAN_AGENT)
    try:
        luat = json.loads(out or "[]") if ma == 0 else None
    except ValueError:
        luat = None
    if not isinstance(luat, list):
        return None
    if not any(isinstance(x, dict) and x.get("type") == "required_signatures" for x in luat):
        return []
    sai, cuoi = [], ""
    for trang in (1, 2, 3):  # API trả tối đa 250 commit/PR
        ma, out = chay(["gh", "api", "-H", "Accept: application/vnd.github+json",
                        f"repos/{repo}/pulls/{pr}/commits?per_page=100&page={trang}"], token_user=TAI_KHOAN_AGENT)
        try:
            cs = json.loads(out or "[]") if ma == 0 else None
        except ValueError:
            cs = None
        if not isinstance(cs, list):
            return None
        for c in cs:
            v = (c.get("commit") or {}).get("verification") or {}
            if not v.get("verified"):
                sai.append(f"{(c.get('sha') or '?')[:7]} {v.get('reason') or 'unsigned'}")
        if cs:
            cuoi = cs[-1].get("sha") or ""
        if len(cs) < 100:
            break
    if sha and cuoi and cuoi != sha:
        return None  # head đổi giữa chừng: không kết luận (TOCTOU), bước kiểm head SHA sau sẽ trượt
    return sai


def loi_chu_ky(sai: list[str]) -> str:
    return (f"nhánh đích bắt buộc ký commit (ruleset `required_signatures`) mà {len(sai)} commit chưa Verified: " + ", ".join(sai[:6])
            + ("..." if len(sai) > 6 else "") + ". `unknown_key` ⇒ khoá ký chưa đăng ký Signing key trên tài khoản của email COMMITTER "
            "(trên máy = `user.email`); `bad_email` ⇒ email committer chưa xác minh trên tài khoản đó; `unsigned` ⇒ commit không ký. Sửa "
            "theo ADR-0032 mục 2.4 rồi ký lại nhánh (rebase --exec 'git commit --amend --no-edit -S') + force-with-lease nhánh tính năng")


def ngu(giay: float) -> None:
    time.sleep(giay)


def lay_cong(repo: str, sha: str) -> list[dict]:
    p = f"repos/{repo}/commits/{sha}/check-runs?check_name={urllib.parse.quote(CHECK_BAN_QUYEN)}&filter=latest&per_page=10"
    return gh_json(p).get("check_runs", [])


def chay_lai_cong(repo: str, sha: str, cho: bool) -> None:
    """Chạy lại cổng bản quyền (pull_request_target không tự chạy lại sau Approve); cho=True ⇒ chờ LƯỢT MỚI xanh."""
    runs = lay_cong(repo, sha)
    if len(runs) != 1:
        raise TruotRaoChan(f"đã Approve nhưng thấy {len(runs)} lượt cổng `{CHECK_BAN_QUYEN}` (cần đúng 1) - kiểm tay rồi gộp", 1)
    id_cu = runs[0].get("id")
    m = re.search(r"/actions/runs/(\d+)", runs[0].get("details_url") or "")
    if not m:
        raise TruotRaoChan("đã Approve nhưng không tìm thấy lượt chạy cổng bản quyền để chạy lại - `gh run rerun` tay rồi gộp", 1)
    ma, _ = chay(["gh", "api", "-X", "POST", f"repos/{repo}/actions/runs/{m.group(1)}/rerun"], token_user=TAI_KHOAN_AGENT)
    if ma != 0:
        raise TruotRaoChan(f"đã Approve nhưng chạy lại cổng bản quyền (run {m.group(1)}) lỗi - `gh run rerun {m.group(1)}` rồi gộp", 1)
    if not cho:
        return
    het = time.monotonic() + CHO_CONG_GIAY
    while True:
        ngu(10)
        runs = lay_cong(repo, sha)
        moi = [r for r in runs if r.get("id") != id_cu]
        if len(runs) == 1 and moi and moi[0].get("status") == "completed":
            if moi[0].get("conclusion") == "success":
                return
            raise TruotRaoChan(f"cổng bản quyền vẫn {moi[0].get('conclusion')} sau khi Approve + chạy lại - KHÔNG gộp, đọc log cổng", 1)
        if time.monotonic() > het:
            raise TruotRaoChan(f"cổng bản quyền chưa có lượt mới xanh sau {CHO_CONG_GIAY}s - chạy lại công cụ với --gop khi cổng xanh", 1)


def ghi_nhat_ky(repo: str, pr: int, sha: str, kq: str, ly_do: str) -> None:
    try:
        os.makedirs(os.path.dirname(NHAT_KY), mode=0o700, exist_ok=True)
        with open(NHAT_KY, "a", encoding="utf-8") as f:
            f.write("\t".join([time.strftime("%Y-%m-%dT%H:%M:%S%z"), repo, str(pr), sha[:12], kq, ly_do.replace("\t", " ")[:300]]) + "\n")
    except OSError:
        pass


def duyet(repo: str, pr: int, da_ra: str, thu: bool, ra_doc_lap: str = "", gop: bool = False) -> tuple[str, str, bool]:
    """Kiểm mọi rào chắn rồi Approve. Trả (sha, nội dung, làn bản quyền). Trượt ⇒ TruotRaoChan."""
    if not os.path.isfile(KIEM):
        raise TruotRaoChan(f"thiếu {KIEM} cạnh duyet-pr.py - chạy bản đã cài (theo scripts/agent-hooks/README.md), không chạy từ repo", 2)
    ma, _ = chay(["bash", KIEM])
    if ma != 0:
        raise TruotRaoChan("kiem-tai-khoan-may.sh không OK (tài khoản active sai / danh sách lệch)")
    nap_agent()
    ma, out_pr = chay(["bash", KIEM, "--pr", str(pr), "--repo", repo])
    dependabot = ma == 3
    if ma == 2:
        raise TruotRaoChan("kiem-tai-khoan-may.sh --pr không đọc được PR (fail-closed) - chạy lại sau", 2)
    if ma not in (0, 3):
        # LO-0020: chuyển tiếp lý do chi tiết (sha, tác giả, email không gắn tài khoản) - không thay bằng một câu chung.
        chi_tiet = [d.strip() for d in (out_pr or "").splitlines() if d.startswith(("NGOÀI MÁY:", "GỢI Ý:"))]
        raise TruotRaoChan("PR của tài khoản ngoài máy (kiem-tai-khoan-may.sh --pr thoát khác 0) - KHÔNG Approve, BÁO NGAY chủ dự án "
                           "(AGENT_PROTOCOL 6.3.1 điểm 5)" + "".join(f"\n  - {d}" for d in chi_tiet), 4)
    cs_bot = kiem_dependabot(repo, pr) if dependabot else []
    p = gh_json(f"repos/{repo}/pulls/{pr}")
    if dependabot:
        # Phòng thủ nhiều lớp, không chỉ tin mã thoát 3; commit đã kiểm phải đúng head đang duyệt (chống chen commit - TOCTOU).
        if (p.get("user") or {}).get("login") not in BOT_DEPENDABOT or ((p.get("head") or {}).get("repo") or {}).get("full_name") != repo:
            raise TruotRaoChan("PR gắn cờ Dependabot nhưng tác giả/nhánh nguồn không phải Dependabot cùng repo - BÁO NGAY chủ dự án", 4)
        if cs_bot[-1].get("sha") != (p.get("head") or {}).get("sha"):
            raise TruotRaoChan("head SHA khác commit cuối đã kiểm (có commit mới chen vào) - chạy lại công cụ")
    if p.get("state") != "open" or p.get("draft"):
        raise TruotRaoChan("PR không mở hoặc còn nháp")
    if (p.get("user") or {}).get("login") == NGUOI_DUYET:
        raise TruotRaoChan("tác giả PR trùng người duyệt")
    if p.get("mergeable_state") == "dirty":
        raise TruotRaoChan("PR xung đột với nhánh đích - cập nhật nhánh trước")
    sha = p["head"]["sha"]
    mac_dinh = (p.get("base", {}).get("repo") or {}).get("default_branch") or "main"
    dich = (p.get("base") or {}).get("ref") or mac_dinh
    if gop and dich != mac_dinh:
        raise TruotRaoChan(f"--gop từ chối: nhánh đích `{dich}` khác nhánh mặc định `{mac_dinh}` (PR xếp chồng - KN-0024). Gộp PR gốc, "
                           "chờ PR này đổi đích sang nhánh mặc định + CI chạy lại rồi mới gộp")
    ban_quyen = kiem_check(repo, sha, check_ghim_duyet(repo, mac_dinh))
    sai_ky = kiem_chu_ky(repo, pr, dich, sha)
    if sai_ky:  # trước Approve: duyệt rồi cũng không gộp được, ký lại (force-push) còn làm mất lượt duyệt
        raise TruotRaoChan(loi_chu_ky(sai_ky))
    ma, diff = chay(["gh", "pr", "diff", str(pr), "--repo", repo], token_user=TAI_KHOAN_AGENT)
    if ma != 0:
        so_tep = p.get("changed_files")
        if isinstance(so_tep, int) and so_tep > GIOI_HAN_DIFF_TEP:
            # API diff GitHub trả HTTP 406 khi PR quá 300 tệp (KN-0036) - không rà được toàn diff thì không duyệt.
            raise TruotRaoChan(f"không đọc được diff PR: PR có {so_tep} tệp > {GIOI_HAN_DIFF_TEP} (API diff GitHub từ chối, HTTP 406). "
                               "Tách PR: PR riêng chỉ `.standards/` + `.standards-version` (bản sao nguyên văn, đối chiếu MANIFEST.sha256) "
                               "hoặc PR thay hàng loạt riêng, gộp xong rồi rebase PR còn lại (SYNC.md mục 3.2)", 2)
        raise TruotRaoChan("không đọc được diff PR", 2)
    dien = tach_diff(diff)
    tep_api = tep_cua_pr(repo, pr)
    # Mọi làn phân loại CẢ tên cũ lẫn tên mới từ API (đổi tên `.github/workflows/ci.yml` ⇒ `docs/ci.yml` không dòng +/- vẫn là nhạy cảm;
    # đường dẫn git đặt trong ngoặc kép mà tach_diff bỏ sót) - rà độc lập lần 2, 05/12/2026.
    nhay = phan_loai_tep(sorted(set(dien) | {t for f in tep_api for t in (f.get("filename"), f.get("previous_filename")) if t}))
    dung = kiem_dung(nhay, dien)
    # Phần của chủ dự án soi MỌI PR (không chỉ khi cổng đỏ): repo không có cổng thì dòng `©`/Copyright cũng đi làn C (ADR-0024 2.2).
    cam = kiem_chu_du_an(tep_api, dau_hieu_ban_quyen(repo, [dich, mac_dinh]))
    if ban_quyen:
        dung = dung + [f"`{CHECK_BAN_QUYEN}` đỏ - làn bản quyền ADR-0023/0024"]
    if not ban_quyen:  # tệp nhị phân chỉ đáng ngờ khi cổng bản quyền đỏ; không thì ảnh/tài nguyên thường không cần làn C
        cam = [x for x in cam if "không có patch" not in x]
    dung = dung + [f"phần của chủ dự án (ADR-0024): {x}" for x in cam]
    if dependabot:
        if len(da_ra.strip()) < 40:
            raise TruotRaoChan("PR Dependabot (ADR-0024) - cần --da-ra \"<đã rà ghi chú phát hành + diff, >= 40 ký tự>\"")
        if la_major(p.get("title") or "", [(c.get("commit") or {}).get("message") or "" for c in cs_bot]):
            dung = dung + [f"Dependabot MAJOR `{(p.get('title') or '')[:80]}`"]
    if dung and (len(da_ra.strip()) < 40 or len(ra_doc_lap.strip()) < 40):
        raise TruotRaoChan(("làn bản quyền ADR-0023 + " if ban_quyen else "") + "làn C ADR-0020 - cần --da-ra VÀ --ra-doc-lap (kết luận subagent opus rà độc lập), mỗi cái >= 40 ký tự: "
                           + "; ".join(dung[:8]))
    if nhay and len(da_ra.strip()) < 40:
        raise TruotRaoChan(f"PR chạm {len(nhay)} tệp nhạy cảm (làn B) - cần --da-ra \"<kết luận rà sâu, >= 40 ký tự>\"")
    noi_dung = (f"Approve qua duyet-pr.py (ADR-0015, ADR-0020, ADR-0024{', làn bản quyền' if ban_quyen else ''}) tại {sha[:12]}: "
                + ("PR Dependabot (mọi commit của bot)" if dependabot else "PR của máy") + ", check xanh"
                + (f"; làn C ({'; '.join(dung[:4])}) - rà độc lập: {ra_doc_lap.strip()}" if dung else "")
                + (f"; làn B {len(nhay)} tệp nhạy cảm - đã rà: {da_ra.strip()}" if nhay else "; không tệp nhạy cảm")
                + (f". {da_ra.strip()}" if da_ra.strip() and not nhay else ""))
    if thu:
        return sha, noi_dung, ban_quyen
    if (gh_json(f"repos/{repo}/pulls/{pr}").get("head") or {}).get("sha") != sha:
        raise TruotRaoChan("head SHA đổi trong lúc kiểm (có commit/force-push mới) - chạy lại công cụ")
    ma, out = chay(["gh", "api", "-X", "POST", f"repos/{repo}/pulls/{pr}/reviews", "-f", "event=APPROVE", "-f", f"commit_id={sha}",
                    "-f", f"body={noi_dung}"], token_user=NGUOI_DUYET)
    if ma != 0:
        raise TruotRaoChan("GitHub từ chối lượt Approve" + loi_github(out), 2)
    return sha, noi_dung, ban_quyen


def kiem_the_gop(repo: str, nhanh: str, cua_bot: bool) -> None:
    """Thẻ gộp của `tsu-phoi` (ADR-0066) phải còn hạn và thuộc đúng nhánh của PR. Repo chưa từng có bảng thì cho qua;
    PR do Dependabot mở không cầm thẻ được nên chỉ cần thẻ đang trống.
    Bảng từng có mà nay mất thì không gộp: nếu không, xoá ref là tắt được cổng.
    Máy khác chỉ coi thẻ hết hạn sau thêm 5 phút, khớp DU_PHONG ở tsu-phoi.py."""
    ma, out = chay(["gh", "api", f"repos/{repo}/contents/bang.json?ref=refs/tsumind/dieu-phoi"], token_user=TAI_KHOAN_AGENT)
    so = os.path.join(os.path.dirname(NHAT_KY), REPO_CO_BANG)
    try:
        with open(so, encoding="utf-8") as f:
            tung_co = repo.lower() in f.read().split()
    except FileNotFoundError:
        tung_co = False
    except (OSError, ValueError):
        tung_co = True
    try:
        j = json.loads(out or "")
        if ma != 0:
            if str(j.get("status")) == "404" and not tung_co:
                return
            raise ValueError
        if not tung_co:
            os.makedirs(os.path.dirname(so), mode=0o700, exist_ok=True)
            with open(so, "a", encoding="utf-8") as f:
                f.write(repo.lower() + "\n")
        the = json.loads(base64.b64decode(j["content"]))["the"]
        gio = time.time()
        if the is not None and the["nhanh"] == nhanh and the["het"] > gio:
            return
        trong = the is None or the["nhanh"] == nhanh or the["het"] + 300 <= gio
        if trong and cua_bot:
            return
        giu = "" if trong else re.sub(r"[^\w ./+-]", "?", f"máy {the['may']} nhánh {the['nhanh']}")[:160]
    except (ValueError, KeyError, TypeError, AttributeError, OSError):
        raise TruotRaoChan("đã Approve nhưng không đọc được thẻ gộp ở `refs/tsumind/dieu-phoi` (hoặc bảng đã bị xoá) - không gộp, chạy `tsu-phoi xem`", 2) from None
    if not giu:
        raise TruotRaoChan("đã Approve nhưng nhánh PR chưa cầm thẻ gộp (hoặc đã hết hạn) - chạy `tsu-phoi giu`, merge nhánh chính, chờ CI rồi chạy lại với --gop (ADR-0066)")
    raise TruotRaoChan(f"đã Approve nhưng thẻ gộp đang ở {giu} - chờ họ `tsu-phoi tra` rồi chạy lại với --gop (ADR-0066)")


def gop(repo: str, pr: int, sha: str) -> str:
    """Gộp PR đã Approve bằng tài khoản agent, ghim head SHA. Trả cách gộp. GitHub từ chối ⇒ TruotRaoChan(1)."""
    r = gh_json(f"repos/{repo}")
    cach = next((c for c, k in (("squash", "allow_squash_merge"), ("merge", "allow_merge_commit"), ("rebase", "allow_rebase_merge"))
                 if r.get(k, c != "rebase")), "merge")
    # Chỉ gộp khi GitHub báo `clean`: tài khoản agent là admin org, nếu repo còn bypass/`enforce_admins=false` thì PUT merge qua được
    # cả ở `blocked`/`behind` = vượt ruleset ngầm (rà độc lập 05/12/2026). Trạng thái tính chậm sau Approve ⇒ thử lại vài lần.
    for lan in range(6):
        p = gh_json(f"repos/{repo}/pulls/{pr}")
        tt = p.get("mergeable_state")
        if tt in GOP_DUOC:
            break
        if lan == 5 or tt not in ("unknown", "blocked", None):
            them = ""
            if tt == "blocked":
                dich = ((gh_json(f"repos/{repo}/pulls/{pr}").get("base") or {}).get("ref")) or r.get("default_branch") or "main"
                sai_ky = kiem_chu_ky(repo, pr, dich, sha)
                them = (f"; lý do: {loi_chu_ky(sai_ky)}" if sai_ky else
                        "; không xác định được nguyên nhân (đọc luật/commit lỗi) - xem trang PR" if sai_ky is None else
                        "; không do chữ ký (ruleset) - xem check bắt buộc/lượt duyệt/bảo vệ nhánh")
            raise TruotRaoChan(f"đã Approve nhưng PR ở trạng thái `{tt}` (cần clean) - không gộp; `behind` ⇒ {CACH_CAP_NHAT}"
                               + them)
        ngu(5)
    kiem_the_gop(repo, (p.get("head") or {}).get("ref") or "", (p.get("user") or {}).get("login") in BOT_DEPENDABOT)
    ma, out = chay(["gh", "api", "-X", "PUT", f"repos/{repo}/pulls/{pr}/merge", "-f", f"sha={sha}", "-f", f"merge_method={cach}"],
                   token_user=TAI_KHOAN_AGENT)
    if ma != 0:
        raise TruotRaoChan("đã Approve nhưng GitHub từ chối gộp" + loi_github(out) + f" - nhánh cũ so với main ⇒ {CACH_CAP_NHAT}; KHÔNG --admin")
    try:
        sha_gop = (json.loads(out or "{}") or {}).get("sha") or ""
    except ValueError:
        sha_gop = ""
    mac_dinh = r.get("default_branch") or "main"
    if sha_gop:
        ss = gh_json(f"repos/{repo}/compare/{sha_gop}...{mac_dinh}").get("status")
        if ss not in ("identical", "ahead"):
            raise TruotRaoChan(f"đã gộp nhưng commit gộp {sha_gop[:12]} KHÔNG nằm trong `{mac_dinh}` (so sánh: {ss}) - kiểm ngay "
                               "(KN-0024), đưa lại mã lên nhánh mặc định")
    p = gh_json(f"repos/{repo}/pulls/{pr}")
    head = p.get("head") or {}
    if (head.get("repo") or {}).get("full_name") == repo and head.get("ref"):
        chay(["gh", "api", "-X", "DELETE", f"repos/{repo}/git/refs/heads/{head['ref']}"], token_user=TAI_KHOAN_AGENT)
    return cach


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Agent tự Approve PR của máy qua rào chắn tất định (ADR-0015).")
    ap.add_argument("--repo", required=True)
    ap.add_argument("--pr", required=True, type=int)
    ap.add_argument("--da-ra", default="", help="kết luận rà sâu (bắt buộc khi PR chạm tệp nhạy cảm)")
    ap.add_argument("--ra-doc-lap", default="", help="kết luận rà độc lập của subagent opus (bắt buộc ở làn C)")
    ap.add_argument("--gop", action="store_true", help="Approve xong thì gộp luôn (ghim head SHA, xoá nhánh)")
    ap.add_argument("--thu", action="store_true", help="chỉ kiểm rào chắn, không Approve, không gộp")
    a = ap.parse_args(argv)
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", a.repo):
        print("LỖI: --repo phải dạng owner/repo", file=sys.stderr)
        return 2
    try:
        sha, noi_dung, ban_quyen = duyet(a.repo, a.pr, a.da_ra, a.thu, a.ra_doc_lap, a.gop)
    except TruotRaoChan as e:
        nhan = {1: "TRƯỢT", 2: "LỖI", 3: "CHỦ-DỰ-ÁN", 4: "NGOÀI-MÁY"}.get(e.ma, "TRƯỢT")
        print(f"{nhan}: {e}", file=sys.stderr)
        ghi_nhat_ky(a.repo, a.pr, "-", nhan, str(e).replace("\n", " | "))
        return e.ma
    ghi_nhat_ky(a.repo, a.pr, sha, "THU-DAT" if a.thu else "APPROVE", noi_dung)
    print(("ĐẠT (thử, chưa Approve): " if a.thu else "ĐÃ APPROVE: ") + f"{a.repo}#{a.pr} @ {sha[:12]}")
    if ban_quyen and not a.thu:
        try:
            chay_lai_cong(a.repo, sha, a.gop)
        except TruotRaoChan as e:
            print(f"TRƯỢT CỔNG: {e}", file=sys.stderr)
            ghi_nhat_ky(a.repo, a.pr, sha, "CONG-TRUOT", str(e))
            return e.ma
        ghi_nhat_ky(a.repo, a.pr, sha, "CONG-CHAY-LAI", CHECK_BAN_QUYEN)
        print(f"ĐÃ CHẠY LẠI cổng `{CHECK_BAN_QUYEN}`" + (" - đã xanh" if a.gop else " - gộp sau khi cổng xanh"))
    if a.gop and not a.thu:
        try:
            cach = gop(a.repo, a.pr, sha)
        except TruotRaoChan as e:
            print(f"TRƯỢT GỘP: {e}", file=sys.stderr)
            ghi_nhat_ky(a.repo, a.pr, sha, "GOP-TRUOT", str(e))
            return e.ma
        ghi_nhat_ky(a.repo, a.pr, sha, "GOP", cach)
        print(f"ĐÃ GỘP ({cach}): {a.repo}#{a.pr} @ {sha[:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
