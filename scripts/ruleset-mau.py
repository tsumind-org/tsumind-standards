#!/usr/bin/env python3
"""ruleset-mau.py - đưa ruleset nhánh mặc định các repo về mẫu ADR-0011 mục 2.1 (ADR-0024 mục 2.5, phiếu XD-0013 mục 2 điểm 2).

Chỉ SIẾT, không bao giờ nới: với mỗi ruleset nhánh có luật `pull_request` - `required_approving_review_count` = max(1, hiện tại),
`dismiss_stale_reviews_on_push` = true, `require_last_push_approval` = true, `bypass_actors` = [] (0 bypass). Luật khác (check bắt buộc,
chặn xoá/force-push, tên check) giữ nguyên. Hook `quyen-guard.py` chặn agent ghi ruleset (ADR-0011 2.5 điểm 4) ⇒ agent chạy `--kiem`
(chỉ đọc), chủ dự án chạy `--ghi`. Trước khi ghi công cụ chép ruleset cũ vào `~/.local/share/tsumind/ruleset-sao-luu/` (đảo lại được).

`--doi-check CU=MOI` (lặp được): đổi tên check bắt buộc trong luật `required_status_checks` (giữ `integration_id`, không bớt check
nào - chỉ đổi tên, không nới). Dùng khi repo con đổi tên job (vd. `Quy ước tsudev` -> `Quy ước TsuMIND`, NAMING_CONVENTION mục 21):
repo con mở PR đổi tên job, chủ dự án chạy `--ghi --repo <tên> --doi-check ...`, PR đó chạy check tên mới rồi gộp.

`--bo-check TÊN` (lặp được, ADR-0027, phiếu XD-0023): bỏ check bắt buộc của job dựng NỀN TẢNG ĐÃ DỪNG theo ADR-0009 (macOS/iOS/iPadOS/
Apple; Linux trừ Lotus Share). Chỉ nhận khi đủ cả: (1) tên khớp nền tảng dừng và không chứa từ khoá cổng bảo mật/quy ước; (2) tên không
còn xuất hiện trong bất kỳ workflow nào ở `--ref` (mặc định nhánh mặc định; dùng nhánh PR đã gỡ job); (3) ruleset còn ít nhất một check
khác. Đủ điều kiện ⇒ không tính là nới (check không còn job sinh ra, chỉ khoá PR); thiếu một ⇒ từ chối, mã 2.
Mọi lần `--ghi` thành công ghi một dòng kiểm toán vào `~/.local/share/tsumind/ruleset-sao-luu/kiem-toan.tsv`.

Điều kiện tiên quyết (ADR-0011 2.4): tài khoản người duyệt có quyền `write` trở lên trên repo - thiếu ⇒ bỏ qua repo đó, báo.

Chạy:  python3 scripts/ruleset-mau.py [--org tsumind-org] [--repo <tên> ...] [--doi-check CU=MOI ...]
                                     [--bo-check TÊN ... [--ref <nhánh>]] (--kiem | --ghi)
       GH_TOKEN của tài khoản admin org: đặt sẵn `GH_TOKEN=$(gh auth token --user tsumind-tsudev)` trước lệnh.
       --tu-kiem: kiểm thử hàm biến đổi (không mạng).
Mã thoát: 0 khớp mẫu / đã ghi xong, 1 còn repo lệch (với --kiem) hoặc ghi lỗi, 2 lỗi dùng/mạng.
"""
from __future__ import annotations

import argparse
import base64
import copy
import re
import json
import os
import subprocess
import sys
import time

NGUOI_DUYET = "nguyentrangtinhsu"
SAO_LUU = os.path.expanduser("~/.local/share/tsumind/ruleset-sao-luu")
GIU_KHOA = ("name", "target", "enforcement", "conditions", "rules", "bypass_actors")
KIEM_TOAN = os.path.join(SAO_LUU, "kiem-toan.tsv")
# ADR-0027: chỉ check job dựng nền tảng đã dừng theo ADR-0009 mục 2.1 (Linux: trừ Lotus Share - làm song song).
NEN_TANG_DUNG = re.compile(r"(?i)(?<![a-z])(ios|ipados|macos|mac os|apple|xcode|testflight|linux)(?![a-z])")
TU_CAM = re.compile(r"(?i)(gitleaks|codeql|bí mật|bi mat|secret|quy ước|quy uoc|standards|bản quyền|ban quyen|license|scorecard|"
                    r"audit|semgrep|trivy|osv|sbom|chữ ký|chu ky|sign|egress|bảo mật|bao mat|security)")


def hop_le_bo_check(ten: str, repo: str) -> str | None:
    """None nếu `ten` là check job dựng nền tảng đã dừng; ngược lại trả lý do từ chối."""
    m = NEN_TANG_DUNG.search(ten)
    if not m:
        return "tên không thuộc nền tảng đã dừng theo ADR-0009 (macOS/iOS/iPadOS/Apple/Linux)"
    if TU_CAM.search(ten):
        return "tên chứa từ khoá cổng bảo mật/quy ước - không bao giờ bỏ"
    if m.group(1).lower() == "linux" and "lotus" in repo.lower() and not NEN_TANG_DUNG.search(ten.lower().replace("linux", "")):
        return "Lotus Share làm Linux song song (ADR-0009) - check Linux vẫn bảo vệ"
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


def bien_doi(rs: dict, doi_check: dict[str, str] | None = None,
             bo_check: set[str] | None = None) -> tuple[dict, list[str]]:
    """Trả (ruleset mới chỉ gồm khoá PUT nhận, danh sách thay đổi). Không có luật pull_request và không đổi tên check ⇒ rỗng.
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
        p = luat.setdefault("parameters", {})
        cu = p.get("required_approving_review_count") or 0
        if cu < 1:
            p["required_approving_review_count"] = 1
            doi.append(f"người duyệt {cu} -> 1")
        for k in ("dismiss_stale_reviews_on_push", "require_last_push_approval"):
            if p.get(k) is not True:
                p[k] = True
                doi.append(f"{k} -> true")
    if not co_pr:
        return moi, doi
    if moi.get("bypass_actors"):
        doi.append("bỏ bypass " + ",".join(sorted({str(b.get("actor_type")) for b in moi["bypass_actors"]})))
        moi["bypass_actors"] = []
    return moi, doi


def con_trong_workflow(repo: str, ten: set[str], ref: str | None) -> list[tuple[str, str]] | None:
    """Tên check nào còn nguyên văn trong `.github/workflows/*` ở `ref` (fail-closed: lỗi đọc ⇒ None)."""
    q = f"?ref={ref}" if ref else ""
    try:
        ds = gh_json(f"repos/{repo}/contents/.github/workflows{q}")
        con = []
        for tep in ds or []:
            if tep.get("type") != "file" or not tep.get("name", "").endswith((".yml", ".yaml")):
                continue
            nd = gh_json(f"repos/{repo}/contents/{tep['path']}{q}")
            van = base64.b64decode(nd.get("content", "")).decode("utf-8", "replace")
            con += [(t, tep["name"]) for t in sorted(ten) if t in van]
        return con
    except (RuntimeError, ValueError) as e:
        print(f"LỖI: không đọc được workflow của {repo} ở `{ref or 'nhánh mặc định'}` ({str(e)[:120]})", file=sys.stderr)
        return None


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
          and hop_le_bo_check("Quét lộ bí mật (gitleaks)", "x") is not None
          and hop_le_bo_check("CodeQL macOS", "x") is not None
          and hop_le_bo_check("Quy ước TsuMIND", "x") is not None
          and hop_le_bo_check("Lõi Dart + app Flutter", "x") is not None
          and hop_le_bo_check("Windows (vios-test)", "x") is not None)
    print(("ĐẠT " if ok else "TRƯỢT ") + json.dumps(doi + doi2, ensure_ascii=False))
    hong += not ok
    print(f"{len(ca) + 2 - hong}/{len(ca) + 2} đạt")
    return 1 if hong else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Đưa ruleset về mẫu ADR-0011 2.1 (chỉ siết).")
    ap.add_argument("--org", default="tsumind-org")
    ap.add_argument("--repo", action="append", default=[])
    ap.add_argument("--doi-check", action="append", default=[], metavar="CU=MOI")
    ap.add_argument("--bo-check", action="append", default=[], metavar="TÊN")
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
    bo_check = {x.strip() for x in a.bo_check if x.strip()}
    if bo_check and len(a.repo) != 1:
        print("LỖI: --bo-check cần đúng một --repo (bỏ check từng repo, sau khi PR gỡ job)", file=sys.stderr)
        return 2
    for ten in sorted(bo_check):
        ly_do = hop_le_bo_check(ten, a.repo[0])
        if ly_do:
            print(f"LỖI: --bo-check `{ten}` bị từ chối - {ly_do}", file=sys.stderr)
            return 2
    if bo_check:
        con = con_trong_workflow(f"{a.org}/{a.repo[0]}", bo_check, a.ref)
        if con is None:
            return 2
        if con:
            print(f"LỖI: --bo-check bị từ chối - tên còn trong workflow ở `{a.ref or 'nhánh mặc định'}`: "
                  + ", ".join(f"`{t}` ({f})" for t, f in con) + ". Gỡ job trước, hoặc chỉ --ref nhánh PR đã gỡ.", file=sys.stderr)
            return 2
    try:
        repos = a.repo or [r["name"] for r in gh_json(f"orgs/{a.org}/repos?per_page=100&type=all", trang=True) if not r.get("archived")]
    except RuntimeError as e:
        print(f"LỖI: {e}", file=sys.stderr)
        return 2
    lech = loi = tay = 0
    for ten in repos:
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
        bao_ve = False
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
                loi += 1
                continue
            moi, doi = bien_doi(rs, doi_check, bo_check)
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
            with open(tep, "w", encoding="utf-8") as f:
                json.dump(rs, f, ensure_ascii=False, indent=2)
            ma, out = gh(["-X", "PUT", f"repos/{repo}/rulesets/{tom['id']}", "--input", "-"], nhap=json.dumps(moi))
            if ma != 0:
                print(f"  LỖI GHI (mã {ma}): {out[:160]} - bản cũ: {tep}")
                loi += 1
            else:
                print(f"  ĐÃ GHI - bản cũ: {tep}")
                with open(KIEM_TOAN, "a", encoding="utf-8") as f:
                    f.write("\t".join([time.strftime("%Y-%m-%dT%H:%M:%S%z"), repo, str(tom["id"]), "; ".join(doi), tep]) + "\n")
        if not bao_ve:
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
