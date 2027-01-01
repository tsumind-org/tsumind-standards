#!/usr/bin/env python3
"""ruleset-mau.py - đưa ruleset nhánh mặc định các repo về mẫu ADR-0011 mục 2.1 (ADR-0024 mục 2.5, phiếu XD-0013 mục 2 điểm 2).

Chỉ SIẾT, không bao giờ nới: với mỗi ruleset nhánh có luật `pull_request` - `required_approving_review_count` = max(1, hiện tại),
`dismiss_stale_reviews_on_push` = true, `require_last_push_approval` = true, `bypass_actors` = [] (0 bypass). Ruleset nhánh chỉ có
`required_status_checks` cũng phải 0 bypass (không thì vượt được CI); công cụ không xét `conditions`, nên áp cho mọi ruleset nhánh có một trong hai luật. Repo ở `MOT_NGUOI` (ADR-0011
mục 2.7) giữ nguyên số người duyệt đang có, chỉ gỡ bypass. Repo ở `KHOA_BOT` (mục 2.8) giữ đúng bypass `DeployKey` đang có của bot, gỡ mọi bypass khác. Luật khác (check bắt buộc,
chặn xoá/force-push, tên check) giữ nguyên. Hook `quyen-guard.py` chặn agent ghi ruleset (ADR-0011 2.5 điểm 4) ⇒ agent chạy `--kiem`
(chỉ đọc), chủ dự án chạy `--ghi`. Trước khi ghi công cụ chép ruleset cũ vào `~/.local/share/tsumind/ruleset-sao-luu/` (đảo lại được).

`--doi-check CU=MOI` (lặp được): đổi tên check bắt buộc trong luật `required_status_checks` (giữ `integration_id`, không bớt check
nào - chỉ đổi tên, không nới). Dùng khi repo con đổi tên job (vd. `Quy ước tsudev` -> `Quy ước TsuMIND`, NAMING_CONVENTION mục 21):
repo con mở PR đổi tên job, chủ dự án chạy `--ghi --repo <tên> --doi-check ...`, PR đó chạy check tên mới rồi gộp.

`--bo-check TÊN` (lặp được, ADR-0027, phiếu XD-0023): bỏ check bắt buộc của job DỰNG/ĐÓNG GÓI nền tảng đã dừng theo ADR-0009
(macOS/iOS/iPadOS/Apple; Linux trừ Lotus Share). Chỉ nhận khi đủ: (1) tên có nền tảng dừng + từ khoá dựng/đóng gói, không có từ khoá
bảo mật/kiểm thử/quy ước, không dạng matrix/workflow tái sử dụng; (2) check do GitHub Actions sinh (integration_id 15368 hoặc trống);
(3) `--ref` là nhánh mặc định hoặc nhánh của PR MỞ nhắm vào nó, và ở HEAD của ref đó tên không còn trong workflow lẫn check-run;
(4) mọi ruleset của repo vẫn còn check khác và tên có trong ít nhất một ruleset. Thiếu một ⇒ từ chối cả lần chạy, mã 2 (fail-closed).
Mọi lần `--ghi` thành công ghi một dòng kiểm toán vào `~/.local/share/tsumind/ruleset-sao-luu/kiem-toan.tsv`.

`--them-check TÊN` (lặp được, cần đúng một --repo): bắt buộc thêm check, nhánh phải cập nhật với `main` mới gộp được (`strict`). Repo
chưa có ruleset nhánh nào thì tạo `main-protection` theo mẫu. Chỉ nhận tên đã chạy và ĐẠT ở mọi PR trong 5 PR gộp gần nhất có chạy CI, do
GitHub Actions sinh: check không chạy ở mọi PR (lọc theo đường dẫn) mà thành bắt buộc thì PR treo mãi.

Điều kiện tiên quyết (ADR-0011 2.4): tài khoản người duyệt có quyền `write` trở lên trên repo - thiếu ⇒ bỏ qua repo đó, báo.

Chạy:  python3 scripts/ruleset-mau.py [--org tsumind-org] [--repo <tên> ...] [--doi-check CU=MOI ...]
                                     [--bo-check TÊN ... [--ref <nhánh>]] [--them-check TÊN ...] (--kiem | --ghi)
       GH_TOKEN của tài khoản admin org: đặt sẵn `GH_TOKEN=$(gh auth token --user tsumind-dev)` trước lệnh.
       --tu-kiem: kiểm thử hàm biến đổi (không mạng).
Mã thoát: 0 khớp mẫu / đã ghi xong, 1 còn repo lệch (với --kiem) hoặc ghi lỗi, 2 lỗi dùng/mạng.
"""
from __future__ import annotations

import argparse
import base64
import copy
import fnmatch
import re
import json
import os
import subprocess
import sys
import time
import urllib.parse

NGUOI_DUYET = "nguyentrangtinhsu"
# ADR-0011 mục 2.7: chủ dự án chọn 0 người duyệt, từng repo một. Thêm repo ở đây `MUST` có quyết định của chủ dự án.
MOT_NGUOI = frozenset({"tsumind-org/tsu2015"})
# ADR-0011 mục 2.8: repo -> tiền tố tên deploy key DUY NHẤT được đẩy thẳng nhánh chính. Thêm repo cần chủ dự án quyết định cho đúng repo đó.
KHOA_BOT = {"tsumind-org/scoop-bucket": "tsumind-bot excavator"}
ACTIONS = 15368  # integration_id của GitHub Actions
SAO_LUU = os.path.expanduser("~/.local/share/tsumind/ruleset-sao-luu")
GIU_KHOA = ("name", "target", "enforcement", "conditions", "rules", "bypass_actors")
KIEM_TOAN = os.path.join(SAO_LUU, "kiem-toan.tsv")
# ADR-0027: chỉ check job dựng nền tảng đã dừng theo ADR-0009 mục 2.1 (trừ Linux và iOS của Lotus Share - làm song song).
NEN_TANG_DUNG = re.compile(r"(?i)(?<![a-z])(ios|ipados|macos|mac os|apple|xcode|testflight|linux)(?![a-z])")
TU_CAM = re.compile(r"(?i)(gitleaks|codeql|bí mật|bi mat|secret|quy ước|quy uoc|standards|bản quyền|ban quyen|license|scorecard|"
                    r"audit|semgrep|trivy|osv|sbom|chữ ký|chu ky|sign|egress|bảo mật|bao mat|security|fuzz|deny|depend|vuln|"
                    r"lỗ hổng|lo hong|attest|provenance|slsa|test(?!flight)|kiểm thử|kiem thu|kiểm tra|kiem tra|check|verify|lint|scan|quét|quet)")
# Danh sách CHO PHÉP: chỉ job dựng/đóng gói (không phải kiểm thử, quét). Linux phải là nền tảng sản phẩm, không phải OS runner.
DUNG = re.compile(r"(?i)(build|dựng|dung kiem|đóng gói|dong goi|bundle|package|appimage|flatpak|(?<![a-z])snap(?![a-z])|\.deb|\.rpm|(?<![a-z])dmg(?![a-z])|(?<![a-z])ipa(?![a-z])|xcode|"
                  r"testflight|archive|notar)")
DANG_SINH = re.compile(r"( / |\([^)]*\)\s*$|\$\{\{)")  # tên do matrix / workflow tái sử dụng / biểu thức sinh ra


def hop_le_bo_check(ten: str, repo: str) -> str | None:
    """None nếu `ten` là check job dựng nền tảng đã dừng; ngược lại trả lý do từ chối."""
    m = NEN_TANG_DUNG.search(ten)
    if not m:
        return "tên không thuộc nền tảng đã dừng theo ADR-0009 (macOS/iOS/iPadOS/Apple/Linux)"
    if TU_CAM.search(ten):
        return "tên chứa từ khoá cổng bảo mật/kiểm thử/quy ước - không bao giờ bỏ"
    if not DUNG.search(ten):
        return "tên không phải job dựng/đóng gói (chỉ nhận build/dựng/đóng gói/bundle/dmg/ipa/xcode...)"
    if DANG_SINH.search(ten):
        return "tên dạng matrix `(...)` / workflow tái sử dụng `a / b` / biểu thức - không kiểm được job đã gỡ, sửa tay có duyệt"
    if "lotus" in repo.lower() and re.search(r"(?i)(?<![a-z])(linux|ios|ipados|ipa|xcode|testflight|apple)(?![a-z])", ten):
        return "Lotus Share làm Linux và iOS song song (ADR-0009) - check của hai nền tảng này vẫn bảo vệ"
    return None


def gh(args: list[str], nhap: str | None = None) -> tuple[int, str]:
    r = subprocess.run(["gh", "api", "-H", "Accept: application/vnd.github+json"] + args, capture_output=True, text=True, input=nhap)
    return r.returncode, r.stdout


def gh_json(path: str, trang: bool = False):
    ma, out = gh((["--paginate", "--slurp"] if trang else []) + [path])
    if ma == 0 and trang:
        return [x for p in json.loads(out or "[]") for x in p]
    if ma != 0:
        raise RuntimeError(f"gh api {path} lỗi (mã {ma}): {out[:160]}")
    return json.loads(out or "null")


def khoa_bot_dung(khoa: list[dict], tien_to: str) -> str:
    """"" khi repo có đúng một deploy key ghi được và đó là khoá bot đã duyệt; ngược lại trả lý do. Bypass `DeployKey` của GitHub áp cho
    MỌI deploy key của repo, nên thừa một khoá ghi được là thừa một đường vào nhánh chính."""
    ghi = [k for k in khoa if k.get("read_only") is not True]
    if len(ghi) != 1:
        return f"có {len(ghi)} deploy key ghi được (cần đúng 1)"
    return "" if str(ghi[0].get("title", "")).startswith(tien_to) else f"deploy key ghi được không phải `{tien_to}`"


def bien_doi(rs: dict, doi_check: dict[str, str] | None = None,
             bo_check: set[str] | None = None, mot_nguoi: bool = False,
             giu_khoa_bot: bool = False, repo_bot: bool = False) -> tuple[dict, list[str]]:
    """Trả (ruleset mới chỉ gồm khoá PUT nhận, danh sách thay đổi). Không có luật pull_request lẫn required_status_checks ⇒ rỗng.
    `bo_check` phải đã qua `hop_le_bo_check` + kiểm workflow; ở đây chỉ còn rào: luật phải giữ ít nhất một check."""
    moi = {k: copy.deepcopy(rs[k]) for k in GIU_KHOA if k in rs}
    doi: list[str] = []
    for luat in moi.get("rules", []):
        if luat.get("type") != "required_status_checks" or not bo_check:
            continue
        ds = luat.get("parameters", {}).get("required_status_checks", [])
        giu = [c for c in ds if c.get("context") not in bo_check]
        if len(giu) == len(ds):
            continue
        ngoai = [c["context"] for c in ds if c.get("context") in bo_check and c.get("integration_id") not in (None, 15368)]
        if ngoai:
            doi.append("TỪ CHỐI bỏ check do ứng dụng ngoài GitHub Actions sinh ra: " + ", ".join(ngoai))
            continue
        if not giu:
            doi.append("TỪ CHỐI bỏ check: luật sẽ không còn check nào")
            continue
        for c in ds:
            if c.get("context") in bo_check:
                doi.append(f"bỏ check `{c['context']}` (nền tảng dừng, ADR-0027)")
        luat["parameters"]["required_status_checks"] = giu
    for luat in moi.get("rules", []):
        if luat.get("type") != "required_status_checks" or not doi_check:
            continue
        for c in luat.get("parameters", {}).get("required_status_checks", []):
            if c.get("context") in doi_check:
                doi.append(f"check `{c['context']}` -> `{doi_check[c['context']]}`")
                c["context"] = doi_check[c["context"]]
    co_pr = False
    for luat in moi.get("rules", []):
        if luat.get("type") != "pull_request":
            continue
        co_pr = True
        if mot_nguoi:
            continue
        p = luat.setdefault("parameters", {})
        cu = p.get("required_approving_review_count") or 0
        if cu < 1:
            p["required_approving_review_count"] = 1
            doi.append(f"người duyệt {cu} -> 1")
        for k in ("dismiss_stale_reviews_on_push", "require_last_push_approval"):
            if p.get(k) is not True:
                p[k] = True
                doi.append(f"{k} -> true")
    # Ruleset chỉ có check bắt buộc mà còn bypass thì vượt được CI, dù phần PR ở ruleset khác không vượt được. Repo có khoá bot (2.8): mọi ruleset nhánh.
    co_check = any(k.get("type") == "required_status_checks" for k in moi.get("rules", []))
    if not co_pr and not co_check and not repo_bot:
        return moi, doi
    giu = [b for b in moi.get("bypass_actors") or [] if giu_khoa_bot and b.get("actor_type") == "DeployKey" and b.get("bypass_mode") == "always"]
    bo = [b for b in moi.get("bypass_actors") or [] if b not in giu]
    if bo:
        doi.append("bỏ bypass " + ",".join(sorted({str(b.get("actor_type")) for b in bo})))
        moi["bypass_actors"] = giu
    return moi, doi


def them_bat_buoc(rs: dict, ten: set[str]) -> list[str]:
    """Thêm check bắt buộc vào ruleset (sửa tại chỗ). Không đụng check đang có; bật `strict`."""
    doi: list[str] = []
    luat = next((x for x in rs["rules"] if x.get("type") == "required_status_checks"), None)
    if luat is None:
        luat = {"type": "required_status_checks", "parameters": {"required_status_checks": [], "do_not_enforce_on_create": False}}
        rs["rules"].append(luat)
    p = luat["parameters"]
    co = {c.get("context") for c in p["required_status_checks"]}
    for t in sorted(ten - co):
        p["required_status_checks"].append({"context": t, "integration_id": ACTIONS})
        doi.append(f"thêm check bắt buộc `{t}`")
    if p.get("strict_required_status_checks_policy") is not True:
        p["strict_required_status_checks_policy"] = True
        doi.append("nhánh phải cập nhật với main mới được gộp")
    return doi


def ruleset_moi(ten: set[str], mot_nguoi: bool = False) -> dict:
    """Ruleset `main-protection` theo mẫu ADR-0011 2.1 cho repo chưa có gì."""
    rs = {"name": "main-protection", "target": "branch", "enforcement": "active", "bypass_actors": [],
          "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
          "rules": [{"type": "deletion"}, {"type": "non_fast_forward"},
                    {"type": "pull_request", "parameters": {
                        "required_approving_review_count": 0 if mot_nguoi else 1, "dismiss_stale_reviews_on_push": True,
                        "require_last_push_approval": not mot_nguoi,
                        "require_code_owner_review": False, "required_review_thread_resolution": True,
                        "allowed_merge_methods": ["merge", "squash", "rebase"]}}]}
    them_bat_buoc(rs, ten)
    return rs


def phu_nhanh(rs: dict, nhanh: str) -> bool:
    """Ruleset có áp cho nhánh mặc định `nhanh` không."""
    dk = (rs.get("conditions") or {}).get("ref_name") or {}

    def trung(ds):
        ref = "refs/heads/" + nhanh  # `*` của GitHub không vượt dấu `/`, của Python thì có
        return any(m in ("~ALL", "~DEFAULT_BRANCH") or (fnmatch.fnmatchcase(ref, m) and ("**" in m or m.count("/") == ref.count("/")))
                   for m in ds or [])
    return trung(dk.get("include")) and not trung(dk.get("exclude"))


def ghi_kiem_toan(cot: list[str]) -> bool:
    try:
        os.makedirs(SAO_LUU, mode=0o700, exist_ok=True)
        with open(os.open(KIEM_TOAN, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600), "a", encoding="utf-8") as f:
            f.write("\t".join(sach(x) for x in [time.strftime("%Y-%m-%dT%H:%M:%S%z"), nguoi_ghi(), *cot]) + "\n")
        return True
    except OSError as e:
        print(f"  CẢNH BÁO: đã ghi ruleset nhưng không ghi được kiểm toán {KIEM_TOAN}: {e}")
        return False


def check_on_dinh(repo: str, ten: set[str]) -> str | None:
    """None khi mọi tên đều chạy và đạt ở mọi PR gộp gần đây; ngược lại là lý do từ chối."""
    so = 0
    chinh = urllib.parse.quote(gh_json(f"repos/{repo}")["default_branch"], safe="")
    for pr in gh_json(f"repos/{repo}/pulls?state=closed&base={chinh}&sort=updated&direction=desc&per_page=30"):
        if not pr.get("merged_at") or so == 5:
            continue
        ds = gh_json(f"repos/{repo}/commits/{pr['head']['sha']}/check-runs?per_page=100").get("check_runs", [])
        if not ds:
            continue
        so += 1
        dat = {c["name"] for c in ds if c.get("conclusion") == "success" and (c.get("app") or {}).get("id") == ACTIONS}
        if ten - dat:
            return f"PR #{pr['number']} không có check đạt: " + ", ".join(f"`{t}`" for t in sorted(ten - dat))
    return None if so >= 3 else f"mới có {so} PR gộp có chạy CI (cần ít nhất 3)"


def kiem_ref(repo: str, ref: str | None) -> tuple[str, str] | None:
    """Trả (ref, SHA HEAD) đã xác minh. `ref` khác nhánh mặc định phải là nhánh head của một PR MỞ nhắm vào nhánh mặc định
    (ADR-0027 2.1 b: "nhánh đích"). Fail-closed: lỗi ⇒ None."""
    try:
        mac_dinh = gh_json(f"repos/{repo}")["default_branch"]
        ref = ref or mac_dinh
        if ref != mac_dinh:
            chu = repo.split("/")[0]
            prs = gh_json(f"repos/{repo}/pulls?state=open&base={urllib.parse.quote(mac_dinh, safe='')}"
                          f"&head={urllib.parse.quote(chu + ':' + ref, safe='')}&per_page=10")
            if not prs:
                print(f"LỖI: --ref `{ref}` không phải nhánh của PR mở nhắm vào `{mac_dinh}` - không chấp nhận nhánh tuỳ ý", file=sys.stderr)
                return None
            print(f"LƯU Ý: kiểm job đã gỡ ở nhánh PR #{prs[0]['number']} `{ref}` (chưa gộp vào `{mac_dinh}`) - "
                  f"GỘP PR #{prs[0]['number']} NGAY sau --ghi; PR bỏ dở thì khôi phục ruleset từ bản sao lưu")
            ref = f"{ref} (PR #{prs[0]['number']})"
        sha = gh_json(f"repos/{repo}/commits/{urllib.parse.quote(ref.split(' (PR #')[0], safe='')}")["sha"]
        return ref, sha
    except (RuntimeError, KeyError, TypeError, ValueError) as e:
        print(f"LỖI: không xác minh được ref `{ref}` của {repo} ({str(e)[:120]})", file=sys.stderr)
        return None


def con_song(repo: str, ten: set[str], sha: str) -> list[tuple[str, str]] | None:
    """Tên check nào còn sống ở commit `sha`: còn nguyên văn trong `.github/workflows/*`, HOẶC có check-run cùng tên trên commit đó.
    Fail-closed: lỗi đọc, tệp không mã hoá base64 (> 1 MB) ⇒ None."""
    q = f"?ref={sha}"
    try:
        ds = gh_json(f"repos/{repo}/contents/.github/workflows{q}")
        if not isinstance(ds, list):
            raise ValueError("`.github/workflows` không phải thư mục")
        con = []
        for tep in ds:
            if tep.get("type") != "file" or not tep.get("name", "").endswith((".yml", ".yaml")):
                continue
            nd = gh_json(f"repos/{repo}/contents/{urllib.parse.quote(tep['path'])}{q}")
            if not isinstance(nd, dict) or nd.get("encoding") != "base64":
                raise ValueError(f"{tep['name']}: không đọc được nội dung (encoding `{nd.get('encoding') if isinstance(nd, dict) else '?'}`)")
            van = base64.b64decode(nd.get("content", "")).decode("utf-8", "replace")
            con += [(t, tep["name"]) for t in sorted(ten) if t in van]
            if re.search(r"(?m)^\s*name:.*\$\{\{", van):  # tên job sinh bằng biểu thức: không chứng minh được check đã hết
                con.append(("<tên job dạng ${{ }}>", tep["name"]))
        for t in sorted(ten):
            cr = gh_json(f"repos/{repo}/commits/{sha}/check-runs?check_name={urllib.parse.quote(t, safe='')}&filter=all")
            if not isinstance(cr, dict) or "total_count" not in cr:
                raise ValueError("check-runs trả dữ liệu lạ")
            if cr["total_count"]:
                con.append((t, f"check-run trên {sha[:12]}"))
        return con
    except (RuntimeError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f"LỖI: không kiểm được workflow/check-run của {repo} ở `{sha[:12]}` ({str(e)[:120]})", file=sys.stderr)
        return None


def nguoi_ghi() -> str:
    ma, out = gh(["user", "--jq", ".login"])
    return f"{out.strip() or '?'} (gh) / {os.environ.get('USER', '?')}" if ma == 0 else f"? (gh) / {os.environ.get('USER', '?')}"


def sach(x: str) -> str:
    return re.sub(r"[\t\r\n]+", " ", x)


def tu_kiem() -> int:
    ca = [
        ({"name": "m", "target": "branch", "enforcement": "active", "id": 9, "bypass_actors": [{"actor_type": "DeployKey"}],
          "rules": [{"type": "pull_request", "parameters": {"required_approving_review_count": 0}}, {"type": "deletion"}]}, 4),
        ({"name": "m", "rules": [{"type": "pull_request", "parameters": {"required_approving_review_count": 2,
          "dismiss_stale_reviews_on_push": True, "require_last_push_approval": True}}], "bypass_actors": []}, 0),
        ({"name": "tag", "rules": [{"type": "deletion"}], "bypass_actors": [{"actor_type": "OrganizationAdmin"}]}, 0),
    ]
    hong = 0
    for rs, so in ca:
        moi, doi = bien_doi(rs)
        ok = len(doi) == so and "id" not in moi
        if so:
            p = next(r for r in moi["rules"] if r["type"] == "pull_request")["parameters"]
            ok = ok and p["required_approving_review_count"] >= 1 and moi["bypass_actors"] == []
        if rs["name"] == "m" and so == 0:
            ok = ok and moi["rules"][0]["parameters"]["required_approving_review_count"] == 2  # không bao giờ hạ
        print(("ĐẠT " if ok else "TRƯỢT ") + json.dumps(doi, ensure_ascii=False))
        hong += not ok
    # Ruleset chỉ có check (phần PR ở ruleset khác): quản trị vượt được CI ⇒ phải gỡ bypass, không đụng luật.
    rs = {"name": "c", "rules": [{"type": "required_status_checks", "parameters": {}}], "bypass_actors": [{"actor_type": "OrganizationAdmin"}]}
    moi, doi = bien_doi(rs)
    ok = doi == ["bỏ bypass OrganizationAdmin"] and moi["bypass_actors"] == [] and moi["rules"] == rs["rules"] and bien_doi(moi)[1] == []
    print(("ĐẠT " if ok else "TRƯỢT ") + json.dumps(doi, ensure_ascii=False))
    hong += not ok
    # Repo một người (ADR-0011 2.7): giữ 0 người duyệt, vẫn gỡ bypass.
    moi, doi = bien_doi(ca[0][0], mot_nguoi=True)
    ok = moi["rules"][0]["parameters"]["required_approving_review_count"] == 0 and moi["bypass_actors"] == [] and len(doi) == 1
    print(("ĐẠT " if ok else "TRƯỢT ") + json.dumps(doi, ensure_ascii=False))
    hong += not ok
    # Khoá bot (ADR-0011 2.8): chỉ giữ DeployKey/always, gỡ mọi actor khác, không tự thêm bypass, vẫn siết phần PR.
    dk = {"actor_id": None, "actor_type": "DeployKey", "bypass_mode": "always"}
    chuan = {"type": "pull_request", "parameters": {"required_approving_review_count": 1, "dismiss_stale_reviews_on_push": True,
                                                    "require_last_push_approval": True}}
    bot = "tsumind-bot excavator"
    k1 = {"title": bot + " 1", "read_only": False}
    ok = (bien_doi({"rules": [chuan], "bypass_actors": [dk]}, giu_khoa_bot=True)[1] == []
          and bien_doi({"rules": [chuan], "bypass_actors": [dk]})[0]["bypass_actors"] == []
          and bien_doi({"rules": [chuan], "bypass_actors": [dk, {"actor_type": "OrganizationAdmin", "bypass_mode": "always"}]},
                       giu_khoa_bot=True) == ({"rules": [chuan], "bypass_actors": [dk]}, ["bỏ bypass OrganizationAdmin"])
          and bien_doi({"rules": [chuan], "bypass_actors": [{**dk, "bypass_mode": "exempt"}]}, giu_khoa_bot=True)[0]["bypass_actors"] == []
          and bien_doi({"rules": [chuan], "bypass_actors": []}, giu_khoa_bot=True) == ({"rules": [chuan], "bypass_actors": []}, [])
          and len(bien_doi(ca[0][0], giu_khoa_bot=True)[1]) == 4
          and bien_doi({"rules": [], "bypass_actors": [dk, {"actor_type": "OrganizationAdmin"}]}, repo_bot=True)[0]["bypass_actors"] == []
          and bien_doi({"rules": [], "bypass_actors": [dk]}, giu_khoa_bot=True, repo_bot=True)[1] == []
          and khoa_bot_dung([k1], bot) == "" and khoa_bot_dung([k1, {"title": "đọc", "read_only": True}], bot) == ""
          and khoa_bot_dung([], bot) and khoa_bot_dung([k1, {"title": "lạ", "read_only": False}], bot)
          and khoa_bot_dung([{"title": "lạ", "read_only": False}], bot) and khoa_bot_dung([k1, {"title": "thiếu trường"}], bot)
          and set(KHOA_BOT) == {"tsumind-org/scoop-bucket"})
    print(("ĐẠT " if ok else "TRƯỢT ") + "khoá bot scoop-bucket")
    hong += not ok
    # Đổi tên check: giữ integration_id, không bớt check, không chạm ruleset không có check đó.
    rs = {"name": "c", "rules": [{"type": "required_status_checks", "parameters": {"required_status_checks": [
        {"context": "Quy ước tsudev", "integration_id": 15368}, {"context": "CodeQL"}]}}]}
    moi, doi = bien_doi(rs, {"Quy ước tsudev": "Quy ước TsuMIND"})
    ds = moi["rules"][0]["parameters"]["required_status_checks"]
    ok = (len(doi) == 1 and ds[0] == {"context": "Quy ước TsuMIND", "integration_id": 15368} and ds[1] == {"context": "CodeQL"}
          and rs["rules"][0]["parameters"]["required_status_checks"][0]["context"] == "Quy ước tsudev"
          and bien_doi(rs, {"Khác": "X"})[1] == [])
    print(("ĐẠT " if ok else "TRƯỢT ") + json.dumps(doi, ensure_ascii=False))
    hong += not ok
    # Bỏ check nền tảng dừng (ADR-0027): bỏ đúng check, giữ check khác; không bao giờ làm rỗng luật; lọc tên.
    rs = {"name": "b", "rules": [{"type": "required_status_checks", "parameters": {"required_status_checks": [
        {"context": "Quét lộ bí mật (gitleaks)"}, {"context": "Dựng kiểm iOS + macOS", "integration_id": 15368}]}}]}
    moi, doi = bien_doi(rs, None, {"Dựng kiểm iOS + macOS"})
    rong = {"name": "r", "rules": [{"type": "required_status_checks", "parameters": {"required_status_checks": [
        {"context": "Build macOS"}]}}]}
    moi2, doi2 = bien_doi(rong, None, {"Build macOS"})
    ok = (moi["rules"][0]["parameters"]["required_status_checks"] == [{"context": "Quét lộ bí mật (gitleaks)"}] and len(doi) == 1
          and len(rs["rules"][0]["parameters"]["required_status_checks"]) == 2
          and moi2["rules"][0]["parameters"]["required_status_checks"] == [{"context": "Build macOS"}] and doi2[0].startswith("TỪ CHỐI")
          and hop_le_bo_check("Dựng kiểm iOS + macOS", "sound-db") is None
          and hop_le_bo_check("Linux AppImage", "tsufiles") is None
          and hop_le_bo_check("Linux AppImage", "tsumind-lotus") is not None
          and hop_le_bo_check("Build macOS + Linux", "tsudev-lotus") is not None
          and hop_le_bo_check("Upload TestFlight", "x") is None and hop_le_bo_check("Kiểm tra iPadOS", "x") is not None
          and hop_le_bo_check("macOS Snapshot", "x") is not None and hop_le_bo_check("Đóng gói .ipa iOS", "x") is None
          and all(hop_le_bo_check(t, "x") is not None for t in ("scan (linux)", "cargo-deny (linux)", "Fuzz linux",
                  "Dependency Review linux", "Build (x86_64-unknown-linux-gnu)", "Kiểm thử lõi Linux", "ci / Build Linux",
                  "Build ${{ matrix.os }} macOS", "Lõi Rust trên Linux"))
          and bien_doi({"rules": [{"type": "required_status_checks", "parameters": {"required_status_checks": [
              {"context": "Build macOS", "integration_id": 999}, {"context": "X"}]}}]}, None, {"Build macOS"})[1][0].startswith("TỪ CHỐI")
          and hop_le_bo_check("Quét lộ bí mật (gitleaks)", "x") is not None
          and hop_le_bo_check("CodeQL macOS", "x") is not None
          and hop_le_bo_check("Quy ước TsuMIND", "x") is not None
          and hop_le_bo_check("Lõi Dart + app Flutter", "x") is not None
          and hop_le_bo_check("Windows (vios-test)", "x") is not None)
    print(("ĐẠT " if ok else "TRƯỢT ") + json.dumps(doi + doi2, ensure_ascii=False))
    hong += not ok
    # Thêm check bắt buộc: giữ check cũ kèm integration_id, không lặp, bật strict, chạy lại không đổi gì; ruleset mới tự đạt mẫu.
    rs = {"rules": [{"type": "required_status_checks", "parameters": {"strict_required_status_checks_policy": False,
          "required_status_checks": [{"context": "Cũ", "integration_id": 7}]}}]}
    d1, d2 = them_bat_buoc(rs, {"Cũ", "Mới"}), them_bat_buoc(rs, {"Cũ", "Mới"})
    p = rs["rules"][0]["parameters"]
    tao = ruleset_moi({"Mới"})
    ok = (len(d1) == 2 and d2 == [] and p["strict_required_status_checks_policy"] is True
          and p["required_status_checks"] == [{"context": "Cũ", "integration_id": 7}, {"context": "Mới", "integration_id": ACTIONS}]
          and bien_doi(tao)[1] == [] and tao["bypass_actors"] == [] and {x["type"] for x in tao["rules"]} ==
          {"deletion", "non_fast_forward", "pull_request", "required_status_checks"})
    print(("ĐẠT " if ok else "TRƯỢT ") + json.dumps(d1, ensure_ascii=False))
    hong += not ok
    # Chỉ nhận check chạy và đạt ở mọi PR gộp gần đây, do GitHub Actions sinh.
    global gh_json
    that = gh_json

    def gia(bang):
        def doc(duong):
            if duong == "repos/o/r":
                return {"default_branch": "chinh"}
            if "/pulls?" in duong:
                assert "&base=chinh&" in duong
                return [{"number": i, "merged_at": "x", "head": {"sha": str(i)}} for i in range(len(bang))]
            return {"check_runs": bang[int(duong.split("/commits/")[1].split("/")[0])]}
        return doc

    def run(ten, kq="success", app=ACTIONS):
        return {"name": ten, "conclusion": kq, "app": {"id": app}}

    ket = []
    try:
        for bang in ([[run("A")]] * 3, [[run("A")]] * 2, [[run("A")], [run("B")], [run("A")]], [[run("A", "skipped")]] * 3,
                     [[run("A", app=9)]] * 3, [[run("A")], [], [run("A")], [run("A")]]):
            gh_json = gia(bang)
            ket.append(check_on_dinh("o/r", {"A"}) is None)
    finally:
        gh_json = that
    ok = ket == [True, False, False, False, False, True]
    print(("ĐẠT " if ok else "TRƯỢT ") + f"chỉ nhận check ổn định {ket}")
    hong += not ok
    # Chỉ ruleset phủ nhánh mặc định mới được nhận check; repo một người không đòi người duyệt.
    def dk(co, tru=()):
        return {"conditions": {"ref_name": {"include": list(co), "exclude": list(tru)}}}
    phu = [phu_nhanh(x, "main") for x in (dk(["~DEFAULT_BRANCH"]), dk(["~ALL"]), dk(["refs/heads/main"]), dk(["refs/heads/ma*"]), dk(["refs/**"]),
           dk(["refs/heads/release/*"]), dk(["refs/*"]), dk(["~ALL"], ["refs/heads/main"]), dk(["~ALL"], ["~DEFAULT_BRANCH"]), dk([]), {})]
    mot = next(x for x in ruleset_moi({"A"}, True)["rules"] if x["type"] == "pull_request")["parameters"]
    ok = phu == [True] * 5 + [False] * 6 and (mot["required_approving_review_count"], mot["require_last_push_approval"]) == (0, False)
    print(("ĐẠT " if ok else "TRƯỢT ") + f"ruleset phủ nhánh mặc định {phu}")
    hong += not ok
    print(f"{len(ca) + 8 - hong}/{len(ca) + 8} đạt")
    return 1 if hong else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Đưa ruleset về mẫu ADR-0011 2.1 (chỉ siết).")
    ap.add_argument("--org", default="tsumind-org")
    ap.add_argument("--repo", action="append", default=[])
    ap.add_argument("--doi-check", action="append", default=[], metavar="CU=MOI")
    ap.add_argument("--bo-check", action="append", default=[], metavar="TÊN")
    ap.add_argument("--them-check", action="append", default=[], metavar="TÊN")
    ap.add_argument("--ref", default=None, help="nhánh để kiểm job đã gỡ (mặc định nhánh mặc định của repo)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--kiem", action="store_true")
    g.add_argument("--ghi", action="store_true")
    g.add_argument("--tu-kiem", action="store_true")
    a = ap.parse_args(argv)
    if a.tu_kiem:
        return tu_kiem()
    doi_check: dict[str, str] = {}
    for x in a.doi_check:
        cu, sep, moi_ten = x.partition("=")
        if not sep or not cu.strip() or not moi_ten.strip():
            print(f"LỖI: --doi-check cần dạng CU=MOI, nhận `{x}`", file=sys.stderr)
            return 2
        doi_check[cu.strip()] = moi_ten.strip()
    if doi_check and not a.repo:
        print("LỖI: --doi-check cần --repo (đổi tên check từng repo, cùng lúc PR đổi tên job)", file=sys.stderr)
        return 2
    for cu, moi_ten in doi_check.items():
        if NEN_TANG_DUNG.search(moi_ten) and not NEN_TANG_DUNG.search(cu):
            print(f"LỖI: --doi-check `{cu}={moi_ten}` đổi sang tên nền tảng dừng - không cho (chặn chuỗi đổi tên rồi --bo-check)",
                  file=sys.stderr)
            return 2
    bo_check = {x.strip() for x in a.bo_check if x.strip()}
    if a.ref and not bo_check:
        print("LỖI: --ref chỉ dùng cùng --bo-check", file=sys.stderr)
        return 2
    vet = ("", "")
    if bo_check:
        if len(a.repo) != 1 or doi_check:
            print("LỖI: --bo-check cần đúng một --repo và không đi cùng --doi-check (chạy riêng từng việc)", file=sys.stderr)
            return 2
        for ten in sorted(bo_check):
            ly_do = hop_le_bo_check(ten, a.repo[0])
            if ly_do:
                print(f"LỖI: --bo-check `{ten}` bị từ chối - {ly_do}", file=sys.stderr)
                return 2
        repo0 = f"{a.org}/{a.repo[0]}"
        vet = kiem_ref(repo0, a.ref)
        if vet is None:
            return 2
        con = con_song(repo0, bo_check, vet[1])
        if con is None:
            return 2
        if con:
            print(f"LỖI: --bo-check bị từ chối - check còn sống ở `{vet[0]}` ({vet[1][:12]}): "
                  + ", ".join(f"`{t}` ({f})" for t, f in con) + ". Gỡ job trước, hoặc --ref nhánh PR đã gỡ.", file=sys.stderr)
            return 2
    try:
        repos = a.repo or [r["name"] for r in gh_json(f"orgs/{a.org}/repos?per_page=100&type=all", trang=True) if not r.get("archived")]
    except RuntimeError as e:
        print(f"LỖI: {e}", file=sys.stderr)
        return 2
    if bo_check:  # nguyên tử: đọc mọi ruleset trước, một ruleset bị từ chối hoặc tên không có ở đâu ⇒ không ghi gì
        try:
            tim: set[str] = set()
            for tom in gh_json(f"repos/{a.org}/{repos[0]}/rulesets?per_page=100"):
                if tom.get("target") != "branch" or tom.get("source_type") not in (None, "Repository"):
                    continue
                rs = gh_json(f"repos/{a.org}/{repos[0]}/rulesets/{tom['id']}")
                for luat in rs.get("rules", []):
                    if luat.get("type") == "required_status_checks":
                        tim |= {c.get("context") for c in luat.get("parameters", {}).get("required_status_checks", [])}
                tu_choi = [d for d in bien_doi(rs, None, bo_check)[1] if d.startswith("TỪ CHỐI")]
                if tu_choi:
                    print(f"LỖI: ruleset #{tom['id']}: " + "; ".join(tu_choi) + " - không ghi ruleset nào", file=sys.stderr)
                    return 2
        except RuntimeError as e:
            print(f"LỖI: {e}", file=sys.stderr)
            return 2
        thieu = sorted(bo_check - tim)
        if thieu:
            print("LỖI: --bo-check không có trong ruleset nào (gõ sai tên?): " + ", ".join(f"`{t}`" for t in thieu), file=sys.stderr)
            return 2
    them_check = {x.strip() for x in a.them_check if x.strip()}
    if them_check:
        if len(a.repo) != 1 or doi_check or bo_check:
            print("LỖI: --them-check cần đúng một --repo và không đi cùng --doi-check, --bo-check", file=sys.stderr)
            return 2
        try:
            ly_do = check_on_dinh(f"{a.org}/{a.repo[0]}", them_check)
        except RuntimeError as e:
            ly_do = str(e)[:160]
        if ly_do:
            print(f"LỖI: --them-check bị từ chối - {ly_do}", file=sys.stderr)
            return 2
    lech = loi = tay = 0
    for ten in repos:
        da_them = False
        repo = f"{a.org}/{ten}"
        try:
            ds = gh_json(f"repos/{repo}/rulesets?per_page=100")
        except RuntimeError as e:
            print(f"{repo}: BỎ QUA - không đọc được ruleset ({str(e)[:80]})")
            continue
        try:
            quyen = gh_json(f"repos/{repo}/collaborators/{NGUOI_DUYET}/permission").get("permission")
        except RuntimeError:
            quyen = None
        giu_khoa_bot = False
        if repo in KHOA_BOT:
            try:
                sai = khoa_bot_dung(gh_json(f"repos/{repo}/keys?per_page=100"), KHOA_BOT[repo])
            except RuntimeError as e:
                print(f"{repo}: BỎ QUA - không đọc được deploy key nên không xét được ADR-0011 2.8 ({str(e)[:80]})")
                lech += 1
                loi += 1
                continue
            giu_khoa_bot = not sai
            print(f"{repo}: " + (f"ngoại lệ ADR-0011 2.8 KHÔNG áp dụng - {sai}" if sai else "giữ bypass DeployKey cho bot (ADR-0011 2.8)"))
        bao_ve = co_phu = False
        chinh = ""
        if them_check:
            try:
                chinh = gh_json(f"repos/{repo}")["default_branch"]
            except RuntimeError as e:
                print(f"{repo}: BỎ QUA - không đọc được nhánh mặc định ({str(e)[:80]})")
                loi += 1
                continue
        for tom in ds:
            if tom.get("target") != "branch":
                continue
            if tom.get("source_type") not in (None, "Repository"):
                print(f"{repo} #{tom['id']} `{tom.get('name')}`: BỎ QUA - ruleset cấp {tom.get('source_type')} (sửa ở cấp đó)")
                continue
            try:
                rs = gh_json(f"repos/{repo}/rulesets/{tom['id']}")
            except RuntimeError as e:
                print(f"{repo} #{tom['id']}: LỖI ĐỌC ({str(e)[:80]})")
                co_phu = True  # chưa biết nó phủ nhánh nào: không tạo thêm ruleset
                loi += 1
                continue
            if "bypass_actors" not in rs:  # GitHub ẩn trường này khi token thiếu quyền: không được coi là "khớp mẫu"
                print(f"{repo} #{tom['id']} `{rs.get('name')}`: LỖI ĐỌC - không đọc được danh sách người vượt (cần token admin)")
                co_phu = True  # như trên: có thể chính nó đang phủ nhánh
                loi += 1
                continue
            moi, doi = bien_doi(rs, doi_check, bo_check, repo in MOT_NGUOI, giu_khoa_bot, repo in KHOA_BOT)
            phu = bool(chinh) and phu_nhanh(rs, chinh)
            co_phu = co_phu or phu
            if them_check and phu and not da_them and rs.get("enforcement") == "active" and any(
                    x.get("type") == "pull_request" for x in rs.get("rules", [])):
                doi += them_bat_buoc(moi, them_check)
                da_them = True
            if any(d.startswith("TỪ CHỐI") for d in doi):
                print(f"{repo} #{tom['id']}: " + "; ".join(doi) + " - không ghi ruleset này")
                loi += 1
                continue
            co_pr = any(x.get("type") == "pull_request" for x in rs.get("rules", []))
            if co_pr and rs.get("enforcement") != "active":
                print(f"{repo} #{tom['id']} `{rs.get('name')}`: LỆCH - enforcement `{rs.get('enforcement')}` (cần active, sửa tay)")
                lech += 1
                tay += 1
            bao_ve = bao_ve or (co_pr and rs.get("enforcement") == "active")
            if not doi:
                print(f"{repo} #{tom['id']} `{rs.get('name')}`: khớp mẫu")
                continue
            if quyen not in ("admin", "maintain", "write"):
                print(f"{repo} #{tom['id']}: BỎ QUA - {NGUOI_DUYET} quyền `{quyen}` (cần write+, ADR-0011 2.4)")
                lech += 1
                loi += 1
                continue
            print(f"{repo} #{tom['id']} `{rs.get('name')}`: " + "; ".join(doi))
            lech += 1
            if not a.ghi:
                continue
            os.makedirs(SAO_LUU, mode=0o700, exist_ok=True)
            tep = os.path.join(SAO_LUU, f"{ten}-{tom['id']}-{time.strftime('%Y%m%d-%H%M%S')}.json")
            with open(os.open(tep, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w", encoding="utf-8") as f:
                json.dump(rs, f, ensure_ascii=False, indent=2)
            ma, out = gh(["-X", "PUT", f"repos/{repo}/rulesets/{tom['id']}", "--input", "-"], nhap=json.dumps(moi))
            if ma != 0:
                print(f"  LỖI GHI (mã {ma}): {out[:160]} - bản cũ: {tep}")
                loi += 1
            else:
                print(f"  ĐÃ GHI - bản cũ: {tep} (đảo lại: gh api -X PUT repos/{repo}/rulesets/{tom['id']} --input <tệp đã lọc khoá>)")
                if not ghi_kiem_toan([repo, str(tom["id"]), vet[0], vet[1], ", ".join(sorted(bo_check)), "; ".join(doi), tep]):
                    loi += 1
        if them_check and not co_phu:
            print(f"{repo}: chưa có ruleset nào phủ nhánh mặc định `{chinh}` - tạo `main-protection`, bắt buộc " + ", ".join(f"`{t}`" for t in sorted(them_check)))
            lech += 1
            if quyen not in ("admin", "maintain", "write"):
                print(f"{repo}: BỎ QUA - {NGUOI_DUYET} quyền `{quyen}` (cần write+, ADR-0011 2.4)")
                loi += 1
            elif a.ghi:
                ma, out = gh(["-X", "POST", f"repos/{repo}/rulesets", "--input", "-"],
                             nhap=json.dumps(ruleset_moi(them_check, repo in MOT_NGUOI)))
                print(f"  LỖI GHI (mã {ma}): {out[:160]}" if ma else "  ĐÃ TẠO")
                if ma or not ghi_kiem_toan([repo, "mới", vet[0], vet[1], "", "tạo main-protection, bắt buộc " + ", ".join(sorted(them_check)), ""]):
                    loi += 1
        elif them_check and not da_them:
            print(f"{repo}: LỆCH - ruleset phủ `{chinh}` không active hoặc không có luật pull_request nên chưa thêm được check (sửa tay)")
            loi += bool(a.ghi)  # được bảo ghi mà không ghi được thì không báo mã 0
            lech += 1
            tay += 1
        elif not bao_ve:
            print(f"{repo}: LỆCH - không có ruleset nhánh `active` nào có luật pull_request (tạo theo ADR-0011 2.1, sửa tay)")
            lech += 1
            tay += 1
    if a.ghi:
        return 1 if loi else 0
    sua_duoc = lech - tay
    print(f"{lech} ruleset lệch mẫu" + (f" - {sua_duoc} sửa bằng --ghi (chủ dự án chạy)" if sua_duoc else "")
          + (f"; {tay} phải sửa tay trên GitHub (--ghi không sửa được)" if tay else ""))
    return 1 if lech else 0


if __name__ == "__main__":
    sys.exit(main())
