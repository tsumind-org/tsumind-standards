#!/usr/bin/env python3
"""ap-mau-quyen.py - CHỦ DỰ ÁN chạy để gộp mẫu quyền hẹp nhất vào cấu hình Claude Code của máy (SECURITY_BASELINE.md 12.9).

Agent KHÔNG chạy công cụ này (hook `quyen-guard.py` chặn mọi lệnh chạm tệp cấu hình quyền). Chủ dự án gõ trong phiên:
    ! python3 ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py           # xem trước, không ghi
    ! python3 ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py --ghi     # sao lưu rồi ghi
    python3 .../ap-mau-quyen.py --kiem    # CHỈ ĐỌC (agent/cổng chạy được): thoát 0 khi máy đã khớp mẫu và không quy tắc lỗi
Uỷ quyền bằng lời KHÔNG mở được lớp quyền máy (HD-0002): agent đưa đúng một dòng `!` trên cho chủ dự án, không tự đề xuất từng dòng.

Làm gì:
  1. Thêm mọi quy tắc `allow`/`ask`/`deny` của `templates/claude-permissions.json` còn thiếu (không trùng lặp).
  2. Gỡ quy tắc `allow` RỘNG đã được mẫu thay thế (danh sách BO bên dưới).
  3. Gỡ khỏi `allow` mọi quy tắc trùng y hệt một quy tắc `deny`/`ask` của mẫu (tránh mâu thuẫn).
  0. (KN-0028) Cài/cập nhật tệp hook: `scripts/agent-hooks/*.py` (trừ test) + `scripts/kiem-tai-khoan-may.sh` lấy từ `origin/main`
     (`git show`, KHÔNG từ cây làm việc - agent sửa được cây làm việc) -> ~/.claude/hooks/ khi thiếu hoặc khác byte; in sha256 + số
     dòng diff từng tệp; mkstemp rồi thay nguyên tử, 755. Chạy `git fetch` trước để lấy bản gộp mới nhất. `--kiem` báo bản cài cũ.
  4. Đăng ký hook `quyen-guard.py` CHỈ KHI tệp đã cài ở ~/.claude/hooks/ (đăng ký trước khi cài ⇒ mọi lệnh lỗi - bẫy 03/12/2026).
  4b. Gộp `autoMode.allow` (bộ phân loại auto mode chỉ đọc khối này - XD-0006) và `attribution` của mẫu (HD-0017); dòng
      `autoMode.allow` thêm tay ngoài mẫu được GIỮ và chỉ báo (chủ dự án tự xoá nếu trùng ý với dòng của mẫu).
  5. Kiểm khuôn bằng `scripts/kiem-quyen-claude.py` (HD-0002): mẫu có quy tắc lỗi ⇒ TỪ CHỐI (thoát 2, không ghi); cấu hình máy sau gộp
     được dọn SAI-KHUON/TRUNG/CHET/QUA-RONG (allow trọn công cụ như `Bash(*)`); MO-HO (cùng quy tắc ở allow + ask) chỉ báo.
Gốc bộ quy ước (LO-0016): thư mục chứa tệp này nếu là `<repo>/scripts/agent-hooks/`; nếu không (bản sao ở `~/.claude/hooks/`) thì các
đường dẫn repo đã biết dưới `~/projects`; không thấy ⇒ báo một dòng có lệnh đúng, thoát 2. Không đọc biến môi trường để chọn mẫu.
Sao lưu: <tệp>.bak-<YYYYMMDD-HHMMSS> cạnh tệp gốc, quyền 600. Không đọc/in bí mật (tệp cấu hình quyền không chứa token).
"""
import difflib
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

LENH_DUNG = "python3 ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py"
GOC_DA_BIET = [  # đường đang dùng trước; đường sau đổi tên repo (TSUMIND_MIGRATION 0.6) xếp sau
    "~/projects/tsudev-standards/tsudev-standards",
    "~/projects/tsumind-standards/tsumind-standards",
]


def tin_duoc(p):
    """Tệp/thư mục thuộc người chạy và không ai khác ghi được (chống mẫu giả do tiến trình khác đặt sẵn)."""
    try:
        st = os.stat(p)
    except OSError:
        return False
    return st.st_uid == os.getuid() and not st.st_mode & 0o022


def la_goc(g):
    tep = [os.path.join(g, "templates", "claude-permissions.json"), os.path.join(g, "scripts", "kiem-quyen-claude.py")]
    return all(os.path.isfile(t) and tin_duoc(t) for t in tep) and all(
        tin_duoc(x) for x in (g, os.path.join(g, "templates"), os.path.join(g, "scripts")))


def tim_goc():
    """LO-0016: bản sao ở ~/.claude/hooks/ không suy được gốc từ __file__ ⇒ dò các đường dẫn repo đã biết."""
    ung_vien = []
    thu_muc = os.path.dirname(os.path.abspath(__file__))
    if os.path.basename(thu_muc) == "agent-hooks" and os.path.basename(os.path.dirname(thu_muc)) == "scripts":
        ung_vien.append(os.path.dirname(os.path.dirname(thu_muc)))
    ung_vien += [os.path.expanduser(g) for g in GOC_DA_BIET]
    return next((g for g in ung_vien if la_goc(g)), None)


GOC = tim_goc() or ""
MAU = os.path.join(GOC, "templates", "claude-permissions.json")
# Dòng autoMode.allow mẫu cũ đã thay câu chữ - gỡ khi áp (như BO cho allow).
BO_AUTOMODE = [
    "Owner standing authorization 04/12/2026 (ADR-0022): dismissing Dependabot, code-scanning and secret-scanning alerts with `gh api -X "
    "PATCH` and a real reason recorded in the repo's THREAT_MODEL.md or PR; secret-scanning alerts only after the leaked credential has "
    "been revoked (SECURITY_BASELINE 9.2).",
    # ADR-0024 (BG-0004) thay dòng ADR-0023 (thoát 3 cho phần của chủ dự án đã bỏ).
    "Owner decision 05/12/2026 (tsumind-standards ADR-0023, XD-0009 option B): `python3 ~/.claude/hooks/duyet-pr.py --gop` may approve "
    "and merge a machine-account PR whose only red check is the copyright gate `Bảo vệ bản quyền` (copyright-gate lane: --da-ra plus "
    "--ra-doc-lap from an independent opus review), then rerun that gate and merge only once it is green. The tool itself refuses (exit 3, "
    "left to the owner) any PR touching LICENSE/NOTICE/COPYING/TRADEMARKS/AUTHORS, copyright-marker lines, the gate or its config "
    "(`nguoi_duyet`), or donation channels; never --admin, never bypassing rulesets.",
]
# Dòng autoMode.allow thêm tay trước đây (đo 05/12/2026) trái quy tắc hiện hành - gỡ theo TIỀN TỐ (13.41.1):
BO_AUTOMODE_TIEN_TO = [
    "Bash(./agents.sh:*) in /home/devtsuitstmy/",           # đường dẫn máy cũ, không tồn tại
    "Bash(npm run type-check:*) in /home/devtsuitstmy/",
    "Bash(npm run lint:*) in /home/devtsuitstmy/",
    "Bash(fuser -k 3001/tcp) and similar dev-port-kill commands in /home/devtsuitstmy/",
    "Production deploys of tsudev-org/*",                   # org/tên miền cũ - thay bằng dòng ADR-0022 của mẫu
    "gh release create/upload/edit and gh pr merge on tsudev-org/*",
    "Creating new public repos inside the tsudev-org",      # tên tsudev-org phải để TRỐNG (TSUMIND_MIGRATION 0.6)
    "gh pr merge (optionally prefixed GH_TOKEN=$(gh auth token --user tsudev-tsudev)",  # tài khoản giữ tên, cấm ghi (D-19)
    "Approving a PR with the reviewer account per tsumind-standards ADR-0005",           # Approve trần - ADR-0015 thay bằng duyet-pr.py
    "Dependabot patch/minor PR auto-merge on ",             # ADR-0011: gom vào PR của máy, không gộp thẳng PR bot
]
GIU_YEN = {"$defaults"}  # nạp bộ quy tắc mặc định của Claude Code - giữ, không báo (mẫu cũng chứa, LO-0017)
# Dòng thêm tay còn lại mà chứa chuỗi này ⇒ cảnh báo mức cao (LO-0017): tên/đường dẫn đã bỏ, chủ dự án xem rồi xoá tay.
LOI_THOI = ["tsudev-org", "tsudev.com", "--user tsudev-tsudev", "/home/devtsuitstmy"]


def bo_automode(r):
    return r in BO_AUTOMODE or any(r.startswith(t) for t in BO_AUTOMODE_TIEN_TO)
CAU_HINH = os.path.expanduser(os.environ.get("CLAUDE_SETTINGS", "~/.claude/settings.json"))
THU_MUC_HOOK = os.path.expanduser("~/.claude/hooks")
HOOK = os.path.join(THU_MUC_HOOK, "quyen-guard.py")


NHANH_HOOK = "origin/main"  # chỉ cài mã ĐÃ GỘP (đã qua PR + rà), không bao giờ cây làm việc/nhánh agent (rà opus PR #312)


REMOTE_HOP_LE = ("https://github.com/tsumind-org/tsumind-standards", "https://github.com/tsumind-org/tsudev-standards")


def git_goc(*a):
    r = subprocess.run(["git", "-C", GOC, *a], capture_output=True, timeout=60)
    return r.stdout if r.returncode == 0 else None


def kiem_origin_that():
    """Ref cục bộ `origin/main` và URL remote agent sửa được ⇒ trước khi CÀI, đối chiếu SHA với `git ls-remote` trên đúng repo chính
    thức. Trả None nếu khớp, chuỗi lý do nếu không."""
    url = (git_goc("remote", "get-url", "origin") or b"").decode().strip().removesuffix(".git").rstrip("/")
    if url not in REMOTE_HOP_LE:
        return "remote `origin` là `%s`, không phải repo bộ quy ước chính thức" % (url or "?")
    cuc_bo = (git_goc("rev-parse", NHANH_HOOK) or b"").decode().strip()
    xa = (git_goc("ls-remote", url, "refs/heads/main") or b"").decode().split()
    if not cuc_bo or not xa or xa[0] != cuc_bo:
        return "`%s` cục bộ (%s) khác `main` trên GitHub (%s) - chạy `git -C %s fetch origin` rồi chạy lại" % (
            NHANH_HOOK, cuc_bo[:12] or "?", (xa[0][:12] if xa else "không đọc được"), GOC)
    return None


def tep_hook():
    """KN-0028: [(tên, nội dung ở `origin/main`, bản cài)] của `scripts/agent-hooks/*.py` (trừ test) + `scripts/kiem-tai-khoan-may.sh`.
    Đọc bằng `git show origin/main:<đường>` - agent sửa được cây làm việc nhưng không tự đưa được mã vào `main` (ruleset + CI + rà)."""
    ds = git_goc("ls-tree", "--name-only", NHANH_HOOK, "scripts/agent-hooks/")
    if ds is None:
        return None
    ten = [p for p in ds.decode().splitlines() if p.endswith(".py") and not os.path.basename(p).startswith("test-")]
    ten.append("scripts/kiem-tai-khoan-may.sh")
    kq = []
    for p in ten:
        nd = git_goc("show", "%s:%s" % (NHANH_HOOK, p))
        if nd is not None:
            kq.append((os.path.basename(p), nd, os.path.join(THU_MUC_HOOK, os.path.basename(p))))
    return kq


def hook_lech():
    """Bản cài thiếu hoặc khác byte so với `origin/main` (13.46.0: bản cài cũ 159 dòng mà không ai biết). None = không đọc được git."""
    ds = tep_hook()
    if ds is None:
        return None
    lech = []
    for ten, nd, d in ds:
        try:
            khac = nd != open(d, "rb").read()
        except OSError:
            khac = True
        if khac:
            lech.append((ten, nd, d))
    return lech


def mo_ta_hook(ten, nd, d):
    cu = open(d, "rb").read() if os.path.isfile(d) else b""
    so_dong = len(list(difflib.unified_diff(cu.decode("utf-8", "replace").splitlines(), nd.decode("utf-8", "replace").splitlines(),
                                            lineterm="", n=0)))
    return "+ tệp-hook %s (%s, %s sha256 %s, ~%d dòng diff)" % (
        ten, "cũ hơn" if cu else "chưa cài", NHANH_HOOK, hashlib.sha256(nd).hexdigest()[:12], so_dong)


def cai_hook(lech):
    """Cài TRƯỚC khi đăng ký hook (README). Thư mục đích phải tin được; tệp tạm mkstemp (O_EXCL, không theo symlink) rồi thay
    nguyên tử, quyền 755; lỗi giữa chừng thì xoá tệp tạm."""
    os.makedirs(THU_MUC_HOOK, mode=0o700, exist_ok=True)
    if os.path.islink(THU_MUC_HOOK) or not tin_duoc(THU_MUC_HOOK):
        raise OSError("%s là symlink hoặc người khác ghi được - không cài" % THU_MUC_HOOK)
    for ten, nd, d in lech:
        fd, tam = tempfile.mkstemp(dir=THU_MUC_HOOK, prefix=".%s." % ten)
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(nd)
            os.chmod(tam, 0o755)
            os.replace(tam, d)
        except BaseException:
            if os.path.exists(tam):
                os.unlink(tam)
            raise
BO = [
    "Bash(gh pr merge:*)",
    "Bash(GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) gh pr review:*)",
    "Bash(gh repo create tsudev-org/:*)",
    # ADR-0015: Approve trần bằng token người duyệt thay bằng duyet-pr.py (rào chắn tất định) - gỡ allow cũ.
    "Bash(GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) gh pr review * --approve)",
    "Bash(GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) gh pr review * --approve --body *)",
]


def nap_kiem():
    """Nạp scripts/kiem-quyen-claude.py (tên có gạch ngang) làm module."""
    p = os.path.join(GOC, "scripts", "kiem-quyen-claude.py")
    spec = importlib.util.spec_from_file_location("kiem_quyen_claude", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    args = sys.argv[1:]
    ghi, kiem = "--ghi" in args, "--kiem" in args
    if ghi and kiem:
        print("--ghi và --kiem loại trừ nhau")
        return 4
    if not GOC:
        print("LỖI: không tìm thấy bộ quy ước (templates/claude-permissions.json). Chạy bản trong repo, không chạy bản sao ở "
              "~/.claude/hooks/:\n  ! %s --ghi" % LENH_DUNG)
        return 2
    kq = nap_kiem()
    mau_day = json.load(open(MAU, encoding="utf-8"))
    mau = mau_day["permissions"]
    loi_mau = kq.kiem_perm(mau)
    if loi_mau:
        print("TỪ CHỐI: mẫu %s có quy tắc lỗi - sửa mẫu trước:" % MAU)
        for ma, k, r in loi_mau:
            print("  %-9s [%s] %s" % (ma, k, r))
        return 2
    d = json.load(open(CAU_HINH, encoding="utf-8")) if os.path.exists(CAU_HINH) else {}
    perm = d.setdefault("permissions", {})
    doi = []
    lech_hook = hook_lech()
    if lech_hook is None:
        doi.append("! tệp-hook: không đọc được %s trong %s (cần git + `git fetch`) - bỏ qua bước cài hook" % (NHANH_HOOK, GOC))
    else:
        doi += [mo_ta_hook(*x) for x in lech_hook]
    allow = perm.get("allow", [])
    cam = set(mau.get("deny", [])) | set(mau.get("ask", []))
    moi_allow = [r for r in allow if r not in BO and r not in cam]
    doi += ["- allow  " + r for r in allow if r not in moi_allow]
    for r in mau.get("allow", []):
        if r not in moi_allow:
            moi_allow.append(r)
            doi.append("+ allow  " + r)
    perm["allow"] = moi_allow
    for k in ("ask", "deny"):
        ds = perm.get(k, [])
        for r in mau.get(k, []):
            if r not in ds:
                ds.append(r)
                doi.append("+ %-6s %s" % (k, r))
        perm[k] = ds
    sai_kieu = [k for k, kieu in (("autoMode", dict), ("attribution", dict)) if k in d and not isinstance(d[k], kieu)]
    sai_kieu += ["autoMode." + k for k in (mau_day.get("autoMode") or {})
                 if isinstance(d.get("autoMode"), dict) and k in d["autoMode"] and not isinstance(d["autoMode"][k], list)]
    if sai_kieu:
        print("TỪ CHỐI: %s trong %s sai kiểu - sửa tay (autoMode/attribution là object, autoMode.<khoá> là mảng) rồi chạy lại"
              % (", ".join(sai_kieu), CAU_HINH))
        return 2
    if ghi and lech_hook:
        ly_do = kiem_origin_that()
        if ly_do:
            print("TỪ CHỐI cài tệp hook: %s" % ly_do)
            return 2
        cai_hook(lech_hook)  # sau mọi bước có thể TỪ CHỐI, trước bước đăng ký quyen-guard.py bên dưới
    for k, ds_mau in (mau_day.get("autoMode") or {}).items():
        am = d.setdefault("autoMode", {})
        ds = []
        for r in am.get(k, []):
            if bo_automode(r):
                doi.append("- autoMode.%s  %s" % (k, r[:107] + "..."))
            elif r in ds:
                doi.append("- autoMode.%s  (trùng) %s" % (k, r[:98] + "..."))
            else:
                ds.append(r)
        for r in ds_mau:
            if r not in ds:
                ds.append(r)
                doi.append("+ autoMode.%s  %s" % (k, r if len(r) <= 110 else r[:107] + "..."))
        am[k] = ds
        for r in ds:
            if r not in ds_mau and r not in GIU_YEN and any(t in r for t in LOI_THOI):
                doi.append("!! autoMode.%s LỖI THỜI (nhắc tên/đường dẫn đã bỏ - nên xoá tay): %s" % (k, r[:90]))
            elif r not in ds_mau and r not in GIU_YEN:
                doi.append("! autoMode.%s ngoài mẫu (giữ; xoá tay nếu trùng ý dòng mẫu): %s" % (k, r[:90]))
    for k, v in (mau_day.get("attribution") or {}).items():
        at = d.setdefault("attribution", {})
        if at.get(k) != v:
            at[k] = v
            doi.append("+ attribution.%s = %s" % (k, json.dumps(v)))
    pre = d.setdefault("hooks", {}).setdefault("PreToolUse", [])
    da_dk = any("quyen-guard.py" in h.get("command", "") for e in pre for h in e.get("hooks", []))
    if not da_dk:
        if os.path.exists(HOOK):
            pre.append({"matcher": "Bash|Write|Edit|MultiEdit|NotebookEdit",
                        "hooks": [{"type": "command", "command": "python3 ~/.claude/hooks/quyen-guard.py", "timeout": 10}]})
            doi.append("+ hook   quyen-guard.py (PreToolUse)")
        else:
            doi.append("! hook   quyen-guard.py CHƯA cài ở ~/.claude/hooks/ - cài tệp trước (README), rồi chạy lại")
    loi = kq.kiem_perm(perm)
    for ma, k, r in loi:
        if ma == "MO-HO":
            doi.append("! MO-HO  %s (ở cả allow và ask - chủ dự án tự quyết giữ bên nào)" % r)
        else:
            doi.append("- %-6s %s  [%s]" % (k, r, ma))
    if [x for x in loi if x[0] != "MO-HO"]:
        kq.sua_perm(perm)
    if perm.get("defaultMode") == "bypassPermissions":
        doi.append("! defaultMode=bypassPermissions - trái 12.9 điểm 4, đổi tay về 'auto' hoặc 'default'")
    print("Tệp: %s" % CAU_HINH)
    print("\n".join(doi) if doi else "Không có gì cần đổi - đã khớp mẫu.")
    can_doi = [x for x in doi if x[0] in "+-"]
    if kiem:
        if can_doi:
            print("\nLỆCH MẪU: %d thay đổi chờ áp. Chủ dự án chạy (một dòng):" % len(can_doi))
            print("  ! python3 %s --ghi" % os.path.join(GOC, "scripts", "agent-hooks", "ap-mau-quyen.py"))
            return 1
        return 0
    if not ghi:
        print("\n(xem trước - chưa ghi; thêm --ghi để sao lưu rồi ghi)")
        return 0
    if not can_doi:
        return 0
    if os.path.exists(CAU_HINH):
        bak = "%s.bak-%s" % (CAU_HINH, time.strftime("%Y%m%d-%H%M%S"))
        shutil.copy2(CAU_HINH, bak)
        os.chmod(bak, 0o600)
        print("Sao lưu: %s" % bak)
    tam = CAU_HINH + ".tam"
    with open(tam, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")
    json.load(open(tam, encoding="utf-8"))  # kiểm JSON hợp lệ trước khi thay
    os.replace(tam, CAU_HINH)
    os.chmod(CAU_HINH, 0o600)
    print("Đã ghi. allow %d, ask %d, deny %d." % (len(perm["allow"]), len(perm["ask"]), len(perm["deny"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
