#!/usr/bin/env python3
"""Kiểm thử kiem-dieu-kien-cloud.py bằng dữ liệu API giả (không gọi mạng)."""
from __future__ import annotations

import base64
import copy
import importlib.util
import json
import pathlib
import sys

DUONG = pathlib.Path(__file__).with_name("kiem-dieu-kien-cloud.py")
spec = importlib.util.spec_from_file_location("kdk", DUONG)
kdk = importlib.util.module_from_spec(spec)
sys.modules["kdk"] = kdk  # dataclass cần module có trong sys.modules
spec.loader.exec_module(kdk)

R = "repos/o/r"


def b64(s: str) -> dict:
    return {"encoding": "base64", "content": base64.b64encode(s.encode()).decode()}


RULESET_MAIN = {
    "id": 1, "name": "main", "target": "branch", "enforcement": "active", "bypass_actors": [],
    "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
    "rules": [
        {"type": "deletion"}, {"type": "non_fast_forward"},
        {"type": "pull_request", "parameters": {
            "required_approving_review_count": 1, "dismiss_stale_reviews_on_push": True,
            "require_last_push_approval": True, "required_review_thread_resolution": True}},
        {"type": "required_status_checks", "parameters": {}},
    ],
}
SETTINGS_DUNG = json.dumps({"attribution": {"commit": "", "pr": "", "sessionUrl": False}})

GOC = {
    R: {"default_branch": "main", "private": False, "visibility": "public",
        "owner": {"login": "o", "type": "Organization"}},
    f"{R}/rulesets?includes_parents=true&per_page=100": [{"id": 1}],
    f"{R}/rulesets/1": RULESET_MAIN,
    f"{R}/pages": None,
    f"{R}/branches?per_page=100": [{"name": "main"}],
    f"{R}/actions/secrets?per_page=100": {"total_count": 0, "secrets": []},
    f"{R}/actions/organization-secrets?per_page=100": {"total_count": 0, "secrets": []},
    f"{R}/contents/.github/workflows?ref=main": [{"name": "ci.yml", "path": ".github/workflows/ci.yml"}],
    f"{R}/contents/.github/workflows/ci.yml?ref=main": b64("on:\n  pull_request:\npermissions: {}\n"),
    f"{R}/environments?per_page=100": {"environments": []},
    f"{R}/actions/permissions/workflow": {"can_approve_pull_request_reviews": False,
                                          "default_workflow_permissions": "read"},
    f"{R}/releases?per_page=100": [],
    f"{R}/tags?per_page=100": [],
    f"{R}/actions/runners?per_page=100": {"total_count": 0},
    f"{R}/contents/AGENTS.md?ref=main": b64("# AGENTS"),
    f"{R}/contents/.claude/settings.json?ref=main": b64(SETTINGS_DUNG),
    "orgs/o/installations?per_page=100": {"installations": [{
        "app_slug": "claude", "repository_selection": "selected",
        "permissions": {"contents": "write", "pull_requests": "write", "metadata": "read"}}]},
}


def chay(du_lieu: dict) -> dict:
    def lay(p):
        return copy.deepcopy(du_lieu.get(p))
    return {k.ma: k for k in kdk.Kiem("o/r", lay).chay()}


LOI = 0


def ca(ten: str, du_lieu: dict, ma: str, muc: str) -> None:
    global LOI
    kq = chay(du_lieu)
    thuc = kq[ma].muc if ma in kq else "(không có)"
    if thuc != muc:
        LOI += 1
        print(f"TRƯỢT  {ten}: {ma} mong {muc}, được {thuc} {kq.get(ma) and kq[ma].chi_tiet}")
    else:
        print(f"ĐẠT    {ten}")


def voi(khoa: str, gia_tri) -> dict:
    d = copy.deepcopy(GOC)
    d[khoa] = gia_tri
    return d


# 1. Repo mẫu đạt đủ (A2 luôn CẦN XEM: chính sách OIDC phía nhà cung cấp không đọc được bằng API GitHub)
kq = chay(GOC)
if any(k.muc != kdk.DAT for m, k in kq.items() if m != "A2") or kq["A2"].muc != kdk.CAN_XEM:
    LOI += 1
    print("TRƯỢT  repo mẫu phải đạt mọi mục:", [(k.ma, k.muc, k.chi_tiet) for k in kq.values() if k.muc != kdk.DAT])
else:
    print("ĐẠT    repo mẫu đạt mọi mục")

rs = copy.deepcopy(RULESET_MAIN)
rs["bypass_actors"] = [{"actor_type": "RepositoryRole", "actor_id": 5}]
ca("ruleset có bypass_actors", voi(f"{R}/rulesets/1", rs), "R1", kdk.TRUOT)

rs = copy.deepcopy(RULESET_MAIN)
del rs["bypass_actors"]
ca("không đọc được bypass_actors", voi(f"{R}/rulesets/1", rs), "R1", kdk.TRUOT)

rs = copy.deepcopy(RULESET_MAIN)
rs["rules"][2]["parameters"]["require_last_push_approval"] = False
ca("thiếu require_last_push_approval", voi(f"{R}/rulesets/1", rs), "R1", kdk.TRUOT)

ca("không ruleset", voi(f"{R}/rulesets?includes_parents=true&per_page=100", []), "R1", kdk.TRUOT)

d = voi(f"{R}/rulesets?includes_parents=true&per_page=100", [])
d[R] = dict(GOC[R], private=True, visibility="private")
ca("Private không ruleset", d, "R0", kdk.TRUOT)

ca("nhánh gh-pages không bảo vệ", voi(f"{R}/branches?per_page=100", [{"name": "main"}, {"name": "gh-pages"}]),
   "R2", kdk.TRUOT)

ca("secret cấp repo", voi(f"{R}/actions/secrets?per_page=100", {"secrets": [{"name": "TOKEN_GHI"}]}), "S1", kdk.TRUOT)

ca("workflow pull_request_target", voi(f"{R}/contents/.github/workflows/ci.yml?ref=main",
                                       b64("on:\n  pull_request_target:\n")), "W1", kdk.CAN_XEM)

d = voi(f"{R}/environments?per_page=100", {"environments": [{"name": "production", "deployment_branch_policy": None}]})
ca("Environment mọi nhánh", d, "E1", kdk.TRUOT)

d = voi(f"{R}/environments?per_page=100", {"environments": [{"name": "production", "deployment_branch_policy": {
    "protected_branches": False, "custom_branch_policies": True}}]})
d[f"{R}/environments/production/deployment-branch-policies?per_page=100"] = {
    "branch_policies": [{"name": "main", "type": "branch"}, {"name": "v*", "type": "tag"}]}
ca("Environment chỉ main + thẻ ⇒ cần xem", d, "E1", kdk.CAN_XEM)
ca("Environment nhận thẻ, repo chưa có thẻ, không ruleset thẻ", d, "T1", kdk.TRUOT)
d[f"{R}/environments/production/deployment-branch-policies?per_page=100"] = {
    "branch_policies": [{"name": "claude/*", "type": "branch"}]}
ca("Environment cho claude/*", d, "E1", kdk.TRUOT)

ca("Actions duyệt được PR", voi(f"{R}/actions/permissions/workflow", {
    "can_approve_pull_request_reviews": True, "default_workflow_permissions": "read"}), "P1", kdk.TRUOT)

ca("có Release, không ruleset thẻ", voi(f"{R}/releases?per_page=100", [{"assets": []}]), "T1", kdk.TRUOT)
d = voi(f"{R}/releases?per_page=100", [{"assets": [{"name": "latest.json"}]}])
d[f"{R}/rulesets?includes_parents=true&per_page=100"] = [{"id": 1}, {"id": 2}]
d[f"{R}/rulesets/2"] = {"id": 2, "name": "the", "target": "tag", "enforcement": "active",
                        "bypass_actors": [{"actor_type": "Integration", "actor_id": 9}],
                        "conditions": {"ref_name": {"include": ["~ALL"], "exclude": []}},
                        "rules": [{"type": "creation"}, {"type": "deletion"}, {"type": "update"}]}
ca("ruleset thẻ chỉ App vượt", d, "T1", kdk.DAT)
ca("repo có updater ⇒ U1 trượt (contents:write thay được tệp Release)", d, "U1", kdk.TRUOT)
kd = copy.deepcopy(d)
kd[f"{R}/immutable-releases"] = {"enabled": True, "enforced_by_owner": False}
ca("immutable bật nhưng Release cũ còn sửa được ⇒ U1 trượt", kd, "U1", kdk.TRUOT)
kd[f"{R}/releases?per_page=100"] = [{"tag_name": "v2", "immutable": True, "assets": [{"name": "latest.json"}]},
                                    {"tag_name": "v1", "immutable": False, "assets": [{"name": "app.exe.sig"}]}]
ca("một Release updater cũ chưa khoá ⇒ U1 trượt", kd, "U1", kdk.TRUOT)
kd[f"{R}/releases?per_page=100"][1] = {"tag_name": "v1", "immutable": False, "assets": [{"name": "app.exe"}]}
ca("Release cũ chưa khoá, chưa có tệp updater ⇒ U1 vẫn trượt", kd, "U1", kdk.TRUOT)
kd[f"{R}/releases?per_page=100"][1]["immutable"] = True
ca("mọi Release đã khoá ⇒ U1 cần xem tay", kd, "U1", kdk.CAN_XEM)
kd[f"{R}/immutable-releases"] = {"enabled": False, "enforced_by_owner": False}
ca("Release đã khoá nhưng cờ tắt lại ⇒ U1 trượt", kd, "U1", kdk.TRUOT)
d[f"{R}/rulesets/2"] = dict(d[f"{R}/rulesets/2"], conditions={"ref_name": {"include": ["refs/tags/v*"], "exclude": []}})
ca("ruleset thẻ chỉ phủ v* ⇒ trượt", d, "T1", kdk.TRUOT)

ca("runner tự host", voi(f"{R}/actions/runners?per_page=100", {"total_count": 1}), "N1", kdk.TRUOT)

ca("thiếu AGENTS/CLAUDE", voi(f"{R}/contents/AGENTS.md?ref=main", None), "F1", kdk.TRUOT)
ca("thiếu cấu hình Claude", voi(f"{R}/contents/.claude/settings.json?ref=main", None), "F2", kdk.TRUOT)
ca("attribution sai", voi(f"{R}/contents/.claude/settings.json?ref=main",
                          b64(json.dumps({"attribution": {"commit": "x"}}))), "F2", kdk.TRUOT)

ca("có wrangler.toml", voi(f"{R}/contents/wrangler.toml?ref=main", b64("name='x'")), "V1", kdk.CAN_XEM)

ca("App chưa cài", voi("orgs/o/installations?per_page=100", {"installations": []}), "A1", kdk.CAN_XEM)
ca("App cài mọi repo", voi("orgs/o/installations?per_page=100", {"installations": [{
    "app_slug": "claude", "repository_selection": "all", "permissions": {}}]}), "A1", kdk.TRUOT)
d = voi("orgs/o/installations?per_page=100", {"installations": [{
    "app_slug": "claude", "repository_selection": "selected", "permissions": {"workflows": "write"}}]})
d[f"{R}/environments?per_page=100"] = {"environments": [{"name": "production", "protection_rules": [],
                                                          "deployment_branch_policy": {"protected_branches": True,
                                                                                       "custom_branch_policies": False}}]}
for ten, quyen, mong in [("administration chỉ đọc", {"administration": "read"}, kdk.DAT),
                         ("administration ghi", {"administration": "write"}, kdk.TRUOT),
                         ("tạo được repo", {"repository_creation": "write"}, kdk.TRUOT),
                         ("thêm được webhook", {"repository_hooks": "write"}, kdk.TRUOT)]:
    ca(f"App: {ten}", voi("orgs/o/installations?per_page=100", {"installations": [{
        "app_slug": "claude", "repository_selection": "selected", "permissions": quyen}]}), "A1", mong)
ca("App có workflows + deploy không người duyệt", d, "A1", kdk.TRUOT)

kq = chay(voi(f"{R}/contents/.github/workflows/ci.yml?ref=main", b64("on: push\npermissions:\n  id-token: write\n")))
if "ci.yml" not in " ".join(kq["A2"].chi_tiet):
    LOI += 1
    print("TRƯỢT  A2 phải nêu tệp xin OIDC")
else:
    print("ĐẠT    A2 nêu tệp xin OIDC")

# Bản rà độc lập PR #475: các dạng khai `on:` khác
for ten, yml in [("một dòng", "on: pull_request_target\n"),
                 ("danh sách", "on:\n  - push\n  - workflow_run\n"),
                 ("ánh xạ dòng", "on: {pull_request_target: {types: [opened]}}\n"),
                 ("mảng", "on: [push, pull_request_target]\n")]:
    ca(f"pull_request_target dạng {ten}", voi(f"{R}/contents/.github/workflows/ci.yml?ref=main", b64(yml)), "W1", kdk.CAN_XEM)
ca("pull_request_target chỉ trong chú thích", voi(f"{R}/contents/.github/workflows/ci.yml?ref=main",
                                                  b64("on: push  # không dùng pull_request_target\n")), "W1", kdk.DAT)

# Cú pháp mẫu của GitHub: `*` không qua `/`
rs2 = copy.deepcopy(RULESET_MAIN)
rs2.update(id=3, name="rel", conditions={"ref_name": {"include": ["refs/heads/release/*"], "exclude": []}})
d = voi(f"{R}/branches?per_page=100", [{"name": "main"}, {"name": "release/a/b"}])
d[f"{R}/rulesets?includes_parents=true&per_page=100"] = [{"id": 1}, {"id": 3}]
d[f"{R}/rulesets/3"] = rs2
ca("release/* không phủ release/a/b", d, "R2", kdk.TRUOT)
d[f"{R}/branches?per_page=100"] = [{"name": "main"}, {"name": "release/a"}]
ca("release/* phủ release/a", d, "R2", kdk.DAT)
rs3 = copy.deepcopy(rs2)
del rs3["bypass_actors"]
d[f"{R}/rulesets/3"] = rs3
ca("nhánh phát hành: không đọc được bypass_actors", d, "R2", kdk.TRUOT)

d = voi("orgs/o/installations?per_page=100", {"installations": [{
    "app_slug": "claude", "repository_selection": "selected", "permissions": {"actions": "write"}}]})
d[f"{R}/environments?per_page=100"] = {"environments": [{"name": "production", "protection_rules": [],
                                                          "deployment_branch_policy": None}]}
ca("App có actions:write + deploy không người duyệt", d, "A1", kdk.TRUOT)

# Lớp ký tự trong mẫu (rà độc lập vòng 2): exclude `release/[0-9]*` phải loại `release/1`
for mau, ref, mong in [("refs/heads/release/[0-9]*", "refs/heads/release/1", True),
                       ("refs/heads/release/[0-9]*", "refs/heads/release/a", False),
                       ("refs/heads/release/[!0-9]*", "refs/heads/release/a", True),
                       ("refs/heads/release/[!0-9]*", "refs/heads/release/1", False),
                       ("refs/heads/a[", "refs/heads/a[", True)]:
    thuc = kdk._ref_khop(mau, ref, "main")
    if thuc != mong:
        LOI += 1
        print(f"TRƯỢT  mẫu {mau} với {ref}: mong {mong}, được {thuc}")
    else:
        print(f"ĐẠT    mẫu {mau} với {ref}")
rs4 = copy.deepcopy(RULESET_MAIN)
rs4.update(id=4, name="rel", conditions={"ref_name": {"include": ["refs/heads/release/**"],
                                                       "exclude": ["refs/heads/release/[0-9]*"]}})
d = voi(f"{R}/branches?per_page=100", [{"name": "main"}, {"name": "release/1"}])
d[f"{R}/rulesets?includes_parents=true&per_page=100"] = [{"id": 1}, {"id": 4}]
d[f"{R}/rulesets/4"] = rs4
ca("nhánh bị exclude bằng lớp ký tự ⇒ không được bảo vệ", d, "R2", kdk.TRUOT)

# 404 ngoài đường cho phép là lỗi, không phải "không có"
if kdk.CHO_404.search("repos/o/r/actions/secrets") or not kdk.CHO_404.search("repos/o/r/pages") \
        or not kdk.CHO_404.search("repos/o/r/contents/AGENTS.md") \
        or not kdk.CHO_404.search("repos/o/r/immutable-releases"):
    LOI += 1
    print("TRƯỢT  CHO_404 sai phạm vi")
else:
    print("ĐẠT    404 chỉ được bỏ qua ở pages/contents/protection/immutable-releases")

if not kdk.ket_luan([kdk.KetQua("x", "x", kdk.CAN_XEM)]).startswith("CẦN XEM TAY"):
    LOI += 1
    print("TRƯỢT  kết luận phải nói CẦN XEM TAY khi còn mục cần xem")
else:
    print("ĐẠT    kết luận CẦN XEM TAY")

print(f"\n{'LỖI' if LOI else 'ĐẠT'}: {LOI} ca trượt")
sys.exit(1 if LOI else 0)
