#!/usr/bin/env python3
"""Kiểm một repo có đủ điều kiện gắn phiên Claude Code cloud không (ADR-0034 mục 3.2).

Chỉ đọc: gọi `gh api` (REST) bằng GH_TOKEN của môi trường, không ghi gì lên GitHub, không in giá trị bí mật
(chỉ đếm và in tên secret khi cần chỉ chỗ).

Dùng:
    GH_TOKEN=$(gh auth token --user tsumind-tsudev) python3 scripts/kiem-dieu-kien-cloud.py <owner>/<repo> [--json]

Mã thoát: 0 mọi mục ĐẠT (có thể còn CẦN XEM - phải kiểm tay trước khi cài App), 1 có mục TRƯỢT, 2 lỗi gọi API.
Mục không đo được bằng API (quyền `workflows` của Claude GitHub App, chính sách tin cậy OIDC ở nhà cung cấp, bản xem
trước Pages/Vercel/Render) luôn in CẦN XEM.
"""
from __future__ import annotations

import base64
import fnmatch
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from typing import Callable, Optional

DAT, TRUOT, CAN_XEM = "ĐẠT", "TRƯỢT", "CẦN XEM"


class LoiApi(Exception):
    pass


def lay_gh(duong_dan: str):
    """Gọi `gh api` (GET). Trả JSON, hoặc None khi 404."""
    kq = subprocess.run(
        ["gh", "api", "-H", "Accept: application/vnd.github+json", duong_dan],
        capture_output=True,
        text=True,
    )
    if kq.returncode != 0:
        if "HTTP 404" in kq.stderr or "Not Found" in kq.stderr:
            return None
        raise LoiApi(f"{duong_dan}: {kq.stderr.strip()[:200]}")
    return json.loads(kq.stdout) if kq.stdout.strip() else None


@dataclass
class KetQua:
    ma: str
    ten: str
    muc: str
    chi_tiet: list[str] = field(default_factory=list)


def _ref_khop(mau: str, ref: str, mac_dinh: str) -> bool:
    if mau == "~ALL":
        return True
    if mau == "~DEFAULT_BRANCH":
        return ref == f"refs/heads/{mac_dinh}"
    return fnmatch.fnmatchcase(ref, mau)


def _ruleset_ap(rs: dict, ref: str, mac_dinh: str) -> bool:
    dk = (rs.get("conditions") or {}).get("ref_name") or {}
    inc = dk.get("include") or []
    exc = dk.get("exclude") or []
    return any(_ref_khop(m, ref, mac_dinh) for m in inc) and not any(_ref_khop(m, ref, mac_dinh) for m in exc)


def _luat(rs: dict) -> dict:
    return {r.get("type"): (r.get("parameters") or {}) for r in rs.get("rules") or []}


class Kiem:
    def __init__(self, repo: str, lay: Callable[[str], object] = lay_gh):
        self.repo = repo
        self.lay = lay
        self.kq: list[KetQua] = []
        self.env_khong_duyet: list[str] = []
        self.co_updater = False
        self._rulesets: Optional[list[dict]] = None

    # ---- tiện ích ----
    def them(self, ma, ten, muc, *chi_tiet):
        self.kq.append(KetQua(ma, ten, muc, [c for c in chi_tiet if c]))

    def rulesets(self) -> list[dict]:
        if self._rulesets is None:
            ds = self.lay(f"repos/{self.repo}/rulesets?includes_parents=true&per_page=100") or []
            chi_tiet = []
            for r in ds:
                ct = self.lay(f"repos/{self.repo}/rulesets/{r['id']}") or r
                chi_tiet.append(ct)
            self._rulesets = chi_tiet
        return self._rulesets

    def tep(self, duong_dan: str, ref: str) -> Optional[str]:
        d = self.lay(f"repos/{self.repo}/contents/{duong_dan}?ref={ref}")
        if not isinstance(d, dict) or d.get("encoding") != "base64":
            return None
        return base64.b64decode(d.get("content", "")).decode("utf-8", "replace")

    # ---- các mục ----
    def chay(self) -> list[KetQua]:
        info = self.lay(f"repos/{self.repo}")
        if not info:
            raise LoiApi(f"không thấy repo {self.repo}")
        md = info["default_branch"]
        self.k_hien_thi(info)
        self.k_ruleset_mac_dinh(md)
        self.k_nhanh_phat_hanh(md)
        self.k_secret()
        wf = self.k_workflow(md)
        self.k_environment(md)
        self.k_quyen_actions()
        self.k_the(md)
        self.k_runner()
        self.k_tep_repo(md)
        self.k_ban_xem_truoc(md)
        self.k_app(info)
        if wf.get("oidc"):
            self.them("A2", "Chính sách tin cậy OIDC ghim `environment:production`/`ref:refs/heads/main`", CAN_XEM,
                      "workflow xin `id-token: write`: " + ", ".join(wf["oidc"]))
        return self.kq

    def k_hien_thi(self, info):
        if info.get("private") and not self.rulesets():
            self.them("R0", "Repo Private gói Free không có ruleset", TRUOT, "ADR-0006 - chưa gắn")
        else:
            self.them("R0", "Hiển thị repo", DAT, info.get("visibility", ""))

    def k_ruleset_mac_dinh(self, md):
        ref = f"refs/heads/{md}"
        ung = [r for r in self.rulesets() if r.get("target", "branch") == "branch"
               and r.get("enforcement") == "active" and _ruleset_ap(r, ref, md)]
        if not ung:
            self.them("R1", f"Ruleset nhánh mặc định `{md}` (ADR-0011 2.1)", TRUOT, "không có ruleset active áp nhánh này")
            return
        loi: list[str] = []
        co_check = False
        tot = None
        for r in ung:
            luat = _luat(r)
            if "required_status_checks" in luat:
                co_check = True
            pr = luat.get("pull_request")
            if {"deletion", "non_fast_forward"} <= luat.keys() and pr is not None:
                tot = r
        if tot is None:
            loi.append("thiếu `deletion`/`non_fast_forward`/`pull_request` trong cùng một ruleset")
        else:
            pr = _luat(tot)["pull_request"]
            if int(pr.get("required_approving_review_count", 0)) < 1:
                loi.append("`required_approving_review_count` < 1")
            for k in ("dismiss_stale_reviews_on_push", "require_last_push_approval", "required_review_thread_resolution"):
                if not pr.get(k):
                    loi.append(f"`{k}` chưa bật")
        if not co_check:
            bp = self.lay(f"repos/{self.repo}/branches/{md}/protection")
            if not (bp and bp.get("required_status_checks")):
                loi.append("không có check bắt buộc (ruleset hay branch protection)")
        for r in ung:
            if "bypass_actors" not in r:
                loi.append(f"ruleset `{r.get('name')}`: không đọc được `bypass_actors` (token thiếu quyền quản trị)")
            elif r["bypass_actors"]:
                loi.append(f"ruleset `{r.get('name')}` có `bypass_actors` ({len(r['bypass_actors'])})")
        self.them("R1", f"Ruleset nhánh mặc định `{md}` (ADR-0011 2.1)", TRUOT if loi else DAT,
                  *(loi or [", ".join(r.get("name", "?") for r in ung)]))

    def k_nhanh_phat_hanh(self, md):
        nhanh: set[str] = set()
        pages = self.lay(f"repos/{self.repo}/pages")
        if isinstance(pages, dict) and pages.get("build_type") == "legacy":
            b = (pages.get("source") or {}).get("branch")
            if b and b != md:
                nhanh.add(b)
        ds = self.lay(f"repos/{self.repo}/branches?per_page=100") or []
        for b in ds:
            if b["name"] == "gh-pages" or b["name"].startswith("release/"):
                nhanh.add(b["name"])
        if not nhanh:
            self.them("R2", "Nhánh phát hành/deploy có ruleset như nhánh mặc định", DAT, "không có nhánh phát hành riêng")
            return
        thieu = []
        for n in sorted(nhanh):
            ref = f"refs/heads/{n}"
            ok = [r for r in self.rulesets() if r.get("enforcement") == "active" and r.get("target", "branch") == "branch"
                  and _ruleset_ap(r, ref, md) and not r.get("bypass_actors")
                  and {"deletion", "non_fast_forward", "pull_request"} <= _luat(r).keys()]
            if not ok:
                thieu.append(n)
        self.them("R2", "Nhánh phát hành/deploy có ruleset như nhánh mặc định", TRUOT if thieu else DAT,
                  ("chưa bảo vệ: " + ", ".join(thieu)) if thieu else ", ".join(sorted(nhanh)))

    def k_secret(self):
        rp = self.lay(f"repos/{self.repo}/actions/secrets?per_page=100") or {}
        org = self.lay(f"repos/{self.repo}/actions/organization-secrets?per_page=100") or {}
        ten_rp = [s["name"] for s in rp.get("secrets", [])]
        ten_org = [s["name"] for s in org.get("secrets", [])]
        if ten_rp:
            self.them("S1", "Không secret Actions cấp repo (secret ghi chỉ trong Environment `main`)", TRUOT,
                      "secret cấp repo: " + ", ".join(ten_rp))
        else:
            self.them("S1", "Không secret Actions cấp repo (secret ghi chỉ trong Environment `main`)", DAT)
        if ten_org:
            self.them("S2", "Secret cấp org mà repo đọc được chỉ là quyền đọc", CAN_XEM, ", ".join(ten_org))
        else:
            self.them("S2", "Không secret cấp org vào repo", DAT)

    def k_workflow(self, md) -> dict:
        ds = self.lay(f"repos/{self.repo}/contents/.github/workflows?ref={md}") or []
        nguy, oidc = [], []
        for t in ds if isinstance(ds, list) else []:
            if not t.get("name", "").endswith((".yml", ".yaml")):
                continue
            nd = self.tep(t["path"], md) or ""
            if re.search(r"^\s*(pull_request_target|workflow_run)\s*:", nd, re.M) or re.search(
                    r"on:\s*\[[^\]]*(pull_request_target|workflow_run)", nd):
                nguy.append(t["name"])
            if re.search(r"id-token\s*:\s*write", nd) and "ossf/scorecard-action" not in nd:
                # scorecard-action chỉ dùng OIDC để nộp kết quả cho OpenSSF, không nhà cung cấp nào tin token đó để ghi.
                oidc.append(t["name"])
        self.them("W1", "Không workflow `pull_request_target`/`workflow_run` dùng quyền ghi trên mã PR",
                  CAN_XEM if nguy else DAT, ("đọc tay: " + ", ".join(nguy)) if nguy else "")
        return {"oidc": oidc}

    def k_environment(self, md):
        d = self.lay(f"repos/{self.repo}/environments?per_page=100") or {}
        envs = d.get("environments", []) if isinstance(d, dict) else []
        if not envs:
            self.them("E1", "Environment có secret/OIDC chỉ cho nhánh `main`", DAT, "không có Environment")
            return
        loi, xem = [], []
        for e in envs:
            ten = e["name"]
            if not any(r.get("type") == "required_reviewers" and r.get("reviewers")
                       for r in e.get("protection_rules") or []):
                self.env_khong_duyet.append(ten)
            pol = e.get("deployment_branch_policy")
            if pol is None:
                loi.append(f"`{ten}`: mọi nhánh triển khai được")
                continue
            if pol.get("custom_branch_policies"):
                bp = self.lay(f"repos/{self.repo}/environments/{ten}/deployment-branch-policies?per_page=100") or {}
                ngoai = [p["name"] for p in bp.get("branch_policies", [])
                         if not (p.get("type", "branch") == "branch" and p["name"] == md)
                         and p.get("type") != "tag"]
                if ngoai:
                    loi.append(f"`{ten}`: cho nhánh {', '.join(ngoai)}")
            elif pol.get("protected_branches"):
                xem.append(f"`{ten}`: 'protected branches' - đúng chỉ khi mọi nhánh được bảo vệ là nhánh phát hành")
        muc = TRUOT if loi else (CAN_XEM if xem else DAT)
        self.them("E1", "Environment có secret/OIDC chỉ cho nhánh `main`", muc,
                  *(loi + xem or [", ".join(e["name"] for e in envs)]))

    def k_quyen_actions(self):
        p = self.lay(f"repos/{self.repo}/actions/permissions/workflow") or {}
        if p.get("can_approve_pull_request_reviews"):
            self.them("P1", "Tắt 'Allow GitHub Actions to create and approve pull requests'", TRUOT)
        else:
            self.them("P1", "Tắt 'Allow GitHub Actions to create and approve pull requests'", DAT)
        if p.get("default_workflow_permissions") != "read":
            self.them("P2", "`GITHUB_TOKEN` mặc định chỉ đọc", CAN_XEM,
                      f"đang `{p.get('default_workflow_permissions')}` - nên `read`")
        else:
            self.them("P2", "`GITHUB_TOKEN` mặc định chỉ đọc", DAT)

    def k_the(self, md):
        rel = self.lay(f"repos/{self.repo}/releases?per_page=100") or []
        the = self.lay(f"repos/{self.repo}/tags?per_page=1") or []
        if not rel and not the:
            self.them("T1", "Phát hành: ruleset thẻ, chỉ App phát hành vượt", DAT, "repo không có thẻ/Release")
            return
        ok, loi = False, []
        for r in self.rulesets():
            if r.get("target") != "tag" or r.get("enforcement") != "active":
                continue
            if not _ruleset_ap(r, "refs/tags/v1.0.0", md):
                continue
            luat = _luat(r).keys()
            vuot = r.get("bypass_actors") or []
            if not {"creation", "deletion", "update"} <= luat:
                loi.append(f"`{r.get('name')}` thiếu creation/deletion/update")
            elif len(vuot) != 1 or vuot[0].get("actor_type") != "Integration":
                loi.append(f"`{r.get('name')}`: bên vượt phải đúng một GitHub App phát hành")
            else:
                ok = True
        tai_san = sorted({a["name"] for x in rel for a in x.get("assets", [])
                          if re.search(r"(latest\.json|\.sig$|version.*\.(xml|json)$)", a["name"])})
        self.co_updater = bool(tai_san)
        ghi = [f"tệp kiểu updater trong Release: {', '.join(tai_san[:5])}"] if tai_san else []
        self.them("T1", "Phát hành: ruleset thẻ, chỉ App phát hành vượt", DAT if ok else TRUOT,
                  *((loi or ["không có ruleset thẻ (`refs/tags/*`)"]) if not ok else []), *ghi)

    def k_runner(self):
        d = self.lay(f"repos/{self.repo}/actions/runners?per_page=1") or {}
        n = d.get("total_count", 0)
        self.them("N1", "Không runner tự host", TRUOT if n else DAT, f"{n} runner" if n else "")

    def k_tep_repo(self, md):
        co_hd = any(self.tep(t, md) is not None for t in ("AGENTS.md", "CLAUDE.md"))
        self.them("F1", "Có `AGENTS.md`/`CLAUDE.md` nêu lệnh cài, build, test", DAT if co_hd else TRUOT,
                  "" if co_hd else "thiếu cả hai")
        nd = self.tep(".claude/settings.json", md)
        if nd is None:
            self.them("F2", "Cấu hình Claude đã commit tắt chữ ký AI (ADR-0034 3.1.6)", TRUOT,
                      "thiếu `.claude/settings.json` - mẫu `templates/cloud/claude-settings.json`")
            return
        try:
            att = json.loads(nd).get("attribution") or {}
        except json.JSONDecodeError:
            self.them("F2", "Cấu hình Claude đã commit tắt chữ ký AI (ADR-0034 3.1.6)", TRUOT, "JSON hỏng")
            return
        dung = att.get("commit") == "" and att.get("pr") == "" and att.get("sessionUrl") is False
        self.them("F2", "Cấu hình Claude đã commit tắt chữ ký AI (ADR-0034 3.1.6)", DAT if dung else TRUOT,
                  "" if dung else "`attribution` phải là {commit: \"\", pr: \"\", sessionUrl: false}")

    def k_ban_xem_truoc(self, md):
        co = [t for t in ("vercel.json", "render.yaml", "wrangler.toml", "wrangler.jsonc", "netlify.toml")
              if self.tep(t, md) is not None]
        if co:
            self.them("V1", "Bản xem trước từ nhánh `claude/*` không nhận biến bí mật", CAN_XEM,
                      "có " + ", ".join(co) + " - kiểm cấu hình preview trên nền tảng")
        else:
            self.them("V1", "Bản xem trước từ nhánh `claude/*` không nhận biến bí mật", DAT, "không thấy cấu hình nền tảng preview")

    def k_app(self, info):
        ten = "Claude GitHub App: chọn từng repo, không quyền `workflows` khi repo có updater/deploy không người duyệt"
        owner = info["owner"]["login"]
        if info["owner"].get("type") != "Organization":
            self.them("A1", ten, CAN_XEM, "repo cá nhân - xem quyền App ở Settings > Applications")
            return
        try:
            d = self.lay(f"orgs/{owner}/installations?per_page=100") or {}
        except LoiApi as e:
            self.them("A1", ten, CAN_XEM, f"không đọc được App của org ({str(e)[:80]})")
            return
        app = [i for i in d.get("installations", []) if re.search(r"claude", i.get("app_slug", ""), re.I)]
        if not app:
            self.them("A1", ten, CAN_XEM, f"App chưa cài trong `{owner}` - cài rồi chạy lại")
            return
        i = app[0]
        quyen = i.get("permissions") or {}
        loi, ghi = [], [", ".join(f"{k}:{v}" for k, v in sorted(quyen.items()))]
        if i.get("repository_selection") != "selected":
            loi.append("App cài cho MỌI repo - phải chọn từng repo (ADR-0034 3.1 điểm 4)")
        if "workflows" in quyen:
            if self.co_updater:
                loi.append("App có `workflows` và repo có tệp updater trong Release ⇒ chưa gắn")
            if self.env_khong_duyet:
                loi.append("App có `workflows` và Environment không bắt buộc người duyệt: " + ", ".join(self.env_khong_duyet))
        if "administration" in quyen:
            loi.append("App có `administration` - sửa được ruleset/cấu hình repo")
        self.them("A1", ten, TRUOT if loi else DAT, *(loi + ghi))


def in_bang(repo: str, kq: list[KetQua]) -> None:
    print(f"Điều kiện gắn cloud (ADR-0034 mục 3.2) - {repo}")
    for k in kq:
        print(f"  {k.muc:8} {k.ma}  {k.ten}")
        for c in k.chi_tiet:
            print(f"             - {c}")
    t = sum(k.muc == TRUOT for k in kq)
    x = sum(k.muc == CAN_XEM for k in kq)
    print(f"KẾT LUẬN: {'CHƯA GẮN' if t else 'ĐỦ ĐIỀU KIỆN TỰ ĐỘNG'} - {t} trượt, {x} cần xem tay.")


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1 or "/" not in args[0]:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        kq = Kiem(args[0]).chay()
    except LoiApi as e:
        print(f"LỖI: {e}", file=sys.stderr)
        return 2
    if "--json" in argv:
        print(json.dumps([k.__dict__ for k in kq], ensure_ascii=False, indent=2))
    else:
        in_bang(args[0], kq)
    return 1 if any(k.muc == TRUOT for k in kq) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
