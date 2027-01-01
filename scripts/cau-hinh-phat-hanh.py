#!/usr/bin/env python3
"""cau-hinh-phat-hanh.py - rà và hoàn thiện cấu hình phát hành trên GitHub của repo có sản phẩm cài được (ADR-0050, phiếu HD-0256).

  cau-hinh-phat-hanh.py --kiem <owner/repo> [--moi-truong release]   CHỈ ĐỌC, in từng mục ĐẠT/TRƯỢT
  cau-hinh-phat-hanh.py --ghi  <owner/repo> [--moi-truong release]   tạo phần còn thiếu hoặc siết thêm, rồi kiểm lại
  Thêm `--chi-the`: chỉ hai ruleset thẻ, cho repo có thẻ `v*` mà không có sản phẩm cài được hay Environment ký (HD-0277)

`--ghi` có khuôn cứng, không nhận nội dung từ người gọi:
  1. Ruleset thẻ `release-tags` (chặn sửa, xoá, đẩy ép `v*`, không ai vượt) và `release-tags-admin-only` (chỉ quản trị tạo thẻ).
     Chưa có thì tạo; đã có cùng tên thì chỉ THÊM luật/khuôn thẻ còn thiếu, bật lại, bỏ người vượt thừa. Không xoá, không bớt.
     Thiếu người vượt thì báo TRƯỢT mà không tự thêm: đó là nới quyền, chủ dự án đặt tay.
  2. Environment ký: chưa có thì tạo (người duyệt, chỉ thẻ `v*`, quản trị không vượt được). Đã có thì KHÔNG sửa, chỉ báo chỗ lệch;
     ngoại lệ: lần tạo trước dở dang (đúng khuôn nhưng danh sách thẻ rỗng) thì thêm nốt thẻ `v*`.
Không đụng ruleset nhánh, không đọc giá trị secret, không chạm khoá ký. Bản cũ của ruleset được chép vào
`~/.local/share/tsumind/ruleset-sao-luu/`, mỗi lần ghi thêm một dòng vào `kiem-toan.tsv` ở đó.

GH_TOKEN: tài khoản quản trị org, `GH_TOKEN=$(gh auth token --user tsumind-dev) python3 scripts/cau-hinh-phat-hanh.py ...`
Mã thoát: 0 mọi mục ĐẠT, 1 còn mục TRƯỢT hoặc ghi lỗi, 2 sai cách dùng hoặc không đọc được GitHub.
"""
from __future__ import annotations

import argparse
import base64
import concurrent.futures
import copy
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse

CHU_DUOC_GHI = {"tsumind-org", "TsuGameLabs", "TsuTmyLINK"}
NGUOI_DUYET = "nguyentrangtinhsu"
# Chỉ loại từ "design" đứng đầu từ; "codesign" vẫn là nơi ký.
TEN_KY = re.compile(r"(?<!(?<![a-z])de)sign|(^|[-_])ky($|[-_])|updater|release", re.I)
SAO_LUU = os.path.expanduser("~/.local/share/tsumind/ruleset-sao-luu")
KHUON_THE = ["refs/tags/v*", "refs/tags/V*"]
CHUA_CO_THE = "chưa nhận thẻ nào, cần v*"
QUAN_TRI = {"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"}
KHUON = {
    "release-tags": {"luat": ["deletion", "update", "non_fast_forward"], "vuot": []},
    "release-tags-admin-only": {"luat": ["creation"], "vuot": [QUAN_TRI]},
}
GIU_KHOA = ("name", "target", "enforcement", "conditions", "rules", "bypass_actors")
SECRET_KY = re.compile(r"(UPDATER|(?<!(?<![A-Z])DE)SIGN|_STORE(_|$)|KEYSTORE|CERT|PRIVATE_KEY|KEY_ALIAS|KEY_PASSWORD|GPG|MINISIGN|P12|PFX)")
MOI_TRUONG_HOP_LE = re.compile(r"^(release|packages|ky-[a-z0-9-]+|[a-z0-9-]*((?<!(?<![a-z])de)sign|updater|release)[a-z0-9-]*)$")


class LoiGitHub(Exception):
    def __init__(self, duong: str, loi: str):
        super().__init__(f"{duong}: {loi}")
        self.ma = next(iter(re.findall(r"HTTP (\d{3})", loi)), "")


def gh(duong: str, phuong_thuc: str = "GET", than=None):
    lenh = ["gh", "api", "-H", "Accept: application/vnd.github+json", "-X", phuong_thuc, duong]
    if than is not None:
        lenh += ["--input", "-"]
    r = subprocess.run(lenh, capture_output=True, text=True, input=None if than is None else json.dumps(than))
    if r.returncode:
        raise LoiGitHub(duong, r.stderr.strip()[:200] or "lỗi không rõ")
    return json.loads(r.stdout) if r.stdout.strip() else None


def doc(duong: str):
    """None khi GitHub trả 404; lỗi khác thì ném ra (không coi lỗi mạng là 'chưa có')."""
    try:
        return gh(duong)
    except LoiGitHub as e:
        if e.ma == "404":
            return None
        raise


def khuon_moi(ten: str) -> dict:
    k = KHUON[ten]
    return {"name": ten, "target": "tag", "enforcement": "active",
            "conditions": {"ref_name": {"include": list(KHUON_THE), "exclude": []}},
            "rules": [{"type": t} for t in k["luat"]], "bypass_actors": copy.deepcopy(k["vuot"])}


def siet(ten: str, cu: dict) -> tuple[dict, list[str]]:
    """Bản siết của ruleset đang có. Chỉ thêm luật, thêm phạm vi, bật lại, bỏ người vượt ngoài khuôn."""
    moi = {k: copy.deepcopy(cu[k]) for k in GIU_KHOA if k in cu}
    doi = []
    if moi.get("enforcement") != "active":
        moi["enforcement"] = "active"
        doi.append("bật ruleset")
    ref = moi.setdefault("conditions", {}).setdefault("ref_name", {})
    if "~ALL" not in ref.get("include", []):
        thieu = [p for p in KHUON_THE if p not in ref.get("include", [])]
        if thieu:
            ref["include"] = ref.get("include", []) + thieu
            doi.append("thêm phạm vi " + ", ".join(thieu))
    if ref.get("exclude"):
        ref["exclude"] = []
        doi.append("bỏ phần loại trừ")
    ref.setdefault("exclude", [])
    co = {r["type"] for r in moi.get("rules", [])}
    for t in KHUON[ten]["luat"]:
        if t not in co:
            moi.setdefault("rules", []).append({"type": t})
            doi.append(f"thêm luật {t}")
    if "bypass_actors" not in cu:  # GitHub ẩn trường này khi token thiếu quyền: không được coi là "không ai vượt"
        raise LoiGitHub(ten, "không đọc được danh sách người vượt, token cần quyền quản trị repo")
    khoa = lambda a: (a.get("actor_type"), a.get("actor_id"))
    duoc = {khoa(a) for a in KHUON[ten]["vuot"]}
    giu = [a for a in moi.get("bypass_actors") or [] if khoa(a) in duoc]
    if len(giu) != len(moi.get("bypass_actors") or []):
        doi.append("bỏ người vượt ngoài khuôn")
    for a in giu:
        if a.get("bypass_mode") not in (None, "always", "pull_request"):  # `exempt` vượt mà không hỏi, không để lại dấu
            a["bypass_mode"] = "always"
            doi.append("đổi kiểu vượt của quản trị về always")
    moi["bypass_actors"] = giu
    return moi, doi


def thieu_nguoi_vuot(ten: str, cu: dict) -> list[str]:
    """Khuôn có người vượt mà ruleset không có: quản trị không tạo được thẻ. Chỉ báo, `--ghi` không thêm vì đó là nới quyền."""
    khoa = lambda a: (a.get("actor_type"), a.get("actor_id"))
    co = {khoa(a) for a in cu.get("bypass_actors") or []}
    if all(khoa(a) in co for a in KHUON[ten]["vuot"]):
        return []
    return ["thiếu người vượt Repository admin theo khuôn nên quản trị không tạo được thẻ v* (hay gặp sau khi repo đổi chủ); "
            "chủ dự án thêm tay: Settings > Rules > Rulesets, mục Bypass list"]


def lay_ruleset(repo: str) -> dict:
    """{tên: ruleset đầy đủ} của các ruleset THẺ đặt ở cấp repo. Trùng tên thì dừng."""
    ra = {}
    for r in gh(f"repos/{repo}/rulesets?per_page=100&includes_parents=false") or []:
        if r.get("target") == "tag" and r.get("name") in KHUON:
            if r["name"] in ra:
                raise LoiGitHub(repo, f"có hai ruleset cùng tên {r['name']} - chủ dự án dọn tay")
            ra[r["name"]] = gh(f"repos/{repo}/rulesets/{r['id']}")
    return ra


def ten_nguoi_duyet(e: dict) -> list[str]:
    return [(r.get("reviewer") or {}).get("login") or "team " + str((r.get("reviewer") or {}).get("slug", "?"))
            for p in e.get("protection_rules", []) if p.get("type") == "required_reviewers" for r in p.get("reviewers", [])]


def lech_moi_truong(repo: str, mt: str) -> list[str]:
    q = urllib.parse.quote(mt, safe="")
    e = doc(f"repos/{repo}/environments/{q}")
    if e is None:
        return ["chưa có Environment"]
    lech = []
    nguoi = ten_nguoi_duyet(e)
    if not nguoi:
        lech.append("chưa có người duyệt")
    elif la := sorted(set(nguoi) - {NGUOI_DUYET}):  # GitHub chỉ cần MỘT người trong danh sách bấm duyệt
        lech.append(f"người duyệt phải chỉ là {NGUOI_DUYET}, đang có thêm: {', '.join(la)}")
    if e.get("can_admins_bypass") is not False:
        lech.append("quản trị vượt được bước duyệt (Settings > Environments, tắt \"Allow administrators to bypass\")")
    if not (e.get("deployment_branch_policy") or {}).get("custom_branch_policies"):
        lech.append("chưa giới hạn nhánh/thẻ được dùng")
    else:
        cs = gh(f"repos/{repo}/environments/{q}/deployment-branch-policies?per_page=100")
        ten = sorted(f"{p.get('type', 'branch')}:{p['name']}" for p in cs["branch_policies"])
        if not ten or set(ten) - {"branch:main", "tag:v*", "tag:V*"}:
            lech.append("phải chỉ nhận thẻ v* hoặc nhánh main, đang có: " + ", ".join(ten) if ten else CHUA_CO_THE)
    return lech


def lech_noi_khac(repo: str, mt: str) -> list[str]:
    """Mọi Environment còn lại: nơi ký phải đạt khuôn như Environment chính; đã đặt người duyệt thì chỉ là NGUOI_DUYET (ADR-0022 mục 2.2.1)."""
    lech = []
    for e in (doc(f"repos/{repo}/environments?per_page=100") or {}).get("environments", []):
        if e["name"] == mt:
            continue
        s = (doc(f"repos/{repo}/environments/{urllib.parse.quote(e['name'], safe='')}/secrets?per_page=100") or {}).get("secrets", [])
        if TEN_KY.search(e["name"]) or any(SECRET_KY.search(x["name"]) for x in s):
            lech += [f"{e['name']} (nơi ký): {x}" for x in lech_moi_truong(repo, e["name"])]
        elif la := sorted(set(ten_nguoi_duyet(e)) - {NGUOI_DUYET}):
            lech.append(f"{e['name']} có người duyệt khác: {', '.join(la)}")
    return lech


def lech_secret(repo: str, mt: str) -> tuple[list[str], int]:
    """So TÊN secret mà workflow có `environment: <mt>` tham chiếu với tên đang có. Không đọc giá trị.
    Secret ký (nhận theo tên) chỉ được nằm ở Environment: ở cấp repo hoặc org thì workflow trên nhánh bất kỳ đọc được, không qua người duyệt."""
    can = set()
    tep = [t["path"] for t in doc(f"repos/{repo}/contents/.github/workflows") or [] if t["name"].endswith((".yml", ".yaml"))]
    with concurrent.futures.ThreadPoolExecutor(6) as nhom:
        for d in nhom.map(lambda t: gh(f"repos/{repo}/contents/{t}"), tep):
            nd = base64.b64decode(d["content"]).decode("utf-8", "replace")
            if re.search(r"(?m)^\s+(environment|name):\s*['\"]?%s['\"]?\s*(#.*)?$" % re.escape(mt), nd) and "environment:" in nd:
                can |= set(re.findall(r"secrets(?:\.|\[['\"])([A-Za-z_][A-Za-z0-9_]*)", nd))
    can.discard("GITHUB_TOKEN")
    co: dict[str, list[str]] = {}
    # Workflow phát hành có thể có job dùng Environment khác (vd. `versions`): gom tên ở mọi Environment.
    mts = [e["name"] for e in (doc(f"repos/{repo}/environments?per_page=100") or {}).get("environments", [])]
    noi = [("cấp repo", f"repos/{repo}/actions/secrets"), ("cấp org", f"repos/{repo}/actions/organization-secrets")] + \
          [(f"Environment {m}", f"repos/{repo}/environments/{urllib.parse.quote(m, safe='')}/secrets") for m in mts]
    for cap, d in noi:
        for s in (doc(d + "?per_page=100") or {}).get("secrets", []):
            co.setdefault(s["name"], []).append(cap)
    lech = [f"thiếu {t}" for t in sorted(can) if t not in co]
    lech += [f"{t} là secret ký mà nằm ở {', '.join(co[t])}, phải chuyển vào Environment có người duyệt"
             for t in sorted(can) if t in co and SECRET_KY.search(t) and any(n.startswith("cấp ") for n in co[t])]
    return lech, len(can)


def kiem(repo: str, mt: str, chi_the: bool = False) -> bool:
    dat = True

    def dong(ten, lech):
        nonlocal dat
        dat = dat and not lech
        print(f"  {'TRƯỢT' if lech else 'ĐẠT  '} {ten}" + (": " + "; ".join(lech) if lech else ""))

    print(repo)
    co = lay_ruleset(repo)
    for ten in KHUON:
        dong(f"ruleset {ten}", siet(ten, co[ten])[1] + thieu_nguoi_vuot(ten, co[ten]) if ten in co else ["chưa có"])
    if chi_the:
        return dat
    dong(f"Environment {mt}", lech_moi_truong(repo, mt))
    dong("người duyệt ở các Environment khác", lech_noi_khac(repo, mt))
    lech, so = lech_secret(repo, mt)
    dong(f"tên secret của workflow phát hành ({so})",
         lech if so else [f"chưa có workflow nào dùng Environment {mt}"])
    return dat


def chep_ban_cu(repo: str, cu: dict):
    """Chạy TRƯỚC khi ghi: không chép được thì không ghi."""
    ten = f"{repo.replace('/', '__')}-{cu['name']}-{time.strftime('%Y%m%d-%H%M%S')}.json"
    with open(os.path.join(SAO_LUU, ten), "w", encoding="utf-8") as f:
        json.dump(cu, f, ensure_ascii=False, indent=1)


def ghi_nhat_ky(repo: str, viec: str):
    luc = time.strftime("%Y%m%d-%H%M%S")
    with open(os.path.join(SAO_LUU, "kiem-toan.tsv"), "a", encoding="utf-8") as f:
        f.write(f"{luc}\t{repo}\tcau-hinh-phat-hanh\t{viec}\n")
    print(f"  ĐÃ GHI {viec}")


def ghi(repo: str, mt: str, chi_the: bool = False):
    os.makedirs(SAO_LUU, mode=0o700, exist_ok=True)
    with open(os.path.join(SAO_LUU, "kiem-toan.tsv"), "a", encoding="utf-8"):
        pass  # không ghi được nhật ký thì dừng trước khi đổi gì
    co = lay_ruleset(repo)
    for ten in KHUON:
        if ten not in co:
            gh(f"repos/{repo}/rulesets", "POST", khuon_moi(ten))
            ghi_nhat_ky(repo, f"tạo ruleset {ten}")
            continue
        moi, doi = siet(ten, co[ten])
        if doi:
            chep_ban_cu(repo, co[ten])
            gh(f"repos/{repo}/rulesets/{co[ten]['id']}", "PUT", moi)
            ghi_nhat_ky(repo, f"siết ruleset {ten}: " + "; ".join(doi))
    if chi_the:
        return
    d = f"repos/{repo}/environments/{mt}"
    if doc(d) is None:
        ma = gh(f"users/{NGUOI_DUYET}")["id"]
        gh(d, "PUT", {"wait_timer": 0, "prevent_self_review": False, "can_admins_bypass": False,
                      "reviewers": [{"type": "User", "id": ma}],
                      "deployment_branch_policy": {"protected_branches": False, "custom_branch_policies": True}})
        ghi_nhat_ky(repo, f"tạo Environment {mt}")
    if lech_moi_truong(repo, mt) == [CHUA_CO_THE]:
        gh(d + "/deployment-branch-policies", "POST", {"name": "v*", "type": "tag"})
        ghi_nhat_ky(repo, f"thêm thẻ v* cho Environment {mt}")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    che_do = p.add_mutually_exclusive_group(required=True)
    che_do.add_argument("--kiem", action="store_true")
    che_do.add_argument("--ghi", action="store_true")
    p.add_argument("--moi-truong", default="release")
    p.add_argument("--chi-the", action="store_true", help="chỉ hai ruleset thẻ, không xét Environment và secret")
    p.add_argument("repo", nargs="+")
    a = p.parse_args()
    if not MOI_TRUONG_HOP_LE.match(a.moi_truong):
        p.error("tên Environment ký không hợp lệ (release, packages, hoặc có sign/updater/release)")
    for r in a.repo:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}", r):
            p.error(f"repo sai khuôn <owner>/<tên>: {r}")
        if a.ghi and r.split("/")[0] not in CHU_DUOC_GHI:
            p.error(f"--ghi chỉ dùng cho repo của {', '.join(sorted(CHU_DUOC_GHI))}: {r}")
    dat = True
    for r in a.repo:
        try:
            if a.ghi:
                ghi(r, a.moi_truong, a.chi_the)
            dat = kiem(r, a.moi_truong, a.chi_the) and dat
        except (LoiGitHub, OSError) as e:
            print(f"LỖI {e}", file=sys.stderr)
            return 1 if a.ghi else 2
    return 0 if dat else 1


if __name__ == "__main__":
    sys.exit(main())
