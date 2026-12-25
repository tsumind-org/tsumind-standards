#!/usr/bin/env python3
"""tao-ruleset-the.py - tạo hai ruleset bảo vệ thẻ phát hành `v*` theo mẫu ADR-0011 mục 2.9 (phiếu HD-0277).

  tao-ruleset-the.py --kiem <repo> [<repo> ...]                 chỉ đọc; thoát 1 khi có repo còn thiếu
  tao-ruleset-the.py --ghi [--da-kiem-quy-trinh] <repo> [...]   tạo phần còn thiếu
  tao-ruleset-the.py --tu-kiem                                  tự kiểm, không gọi mạng

CHỈ TẠO MỚI. Công cụ không có đường nào sửa, hạ hay xoá ruleset, và không đụng ruleset nhánh. Repo đã có ruleset thẻ mang tên khác mẫu thì
bỏ qua, để người xem lại. `--ghi` dừng ở repo có workflow tạo bản phát hành mà không chạy theo thẻ: thẻ do `GITHUB_TOKEN` tạo sẽ bị
`release-tags-admin-only` chặn. Đã kiểm quy trình thật thì thêm `--da-kiem-quy-trinh`. Chỉ nhận repo trong `tsumind-org`.
"""
import base64
import json
import re
import subprocess
import sys

ORG = "tsumind-org"
DK = {"ref_name": {"include": ["refs/tags/v*", "refs/tags/V*"], "exclude": []}}
MAU = (
    {"name": "release-tags", "target": "tag", "enforcement": "active", "bypass_actors": [], "conditions": DK,
     "rules": [{"type": "deletion"}, {"type": "update"}, {"type": "non_fast_forward"}]},
    {"name": "release-tags-admin-only", "target": "tag", "enforcement": "active",
     "bypass_actors": [{"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"}], "conditions": DK,
     "rules": [{"type": "creation"}]},
)
TEN_MAU = frozenset(m["name"] for m in MAU)
TAO_THE = re.compile(r"gh release create|action-gh-release|tauri-apps/tauri-action|goreleaser|git push[^\n]*(--tags|refs/tags|\bv\$)")
THEO_THE = re.compile(r"^\s*(push:\s*\{[^}\n]*)?tags:", re.M)


class Loi(Exception):
    pass


def gh(duong: str, vao: dict | None = None, trang: bool = False):
    """Đọc (GET) hoặc tạo (POST khi có `vao`). Không có phương thức nào khác."""
    lenh = ["gh", "api", duong]
    if trang:
        lenh += ["--paginate", "--slurp"]
    if vao is not None:
        lenh += ["--method", "POST", "--input", "-"]
    r = subprocess.run(lenh, input=json.dumps(vao) if vao is not None else None, capture_output=True, text=True, timeout=60)
    if r.returncode:
        raise Loi(f"gh api {duong}: {r.stderr.strip()[:200]}")
    d = json.loads(r.stdout)
    return [x for t in d for x in t] if trang else d


def can_tao(rulesets: list[dict]) -> tuple[list[dict], str]:
    """Trả về (các mẫu cần tạo, ghi chú). Có ruleset thẻ lạ tên thì không tạo gì."""
    the = [r for r in rulesets if r.get("target") == "tag"]
    la = sorted(r["name"] for r in the if r["name"] not in TEN_MAU)
    if la:
        return [], "đã có ruleset thẻ khác mẫu (" + ", ".join(la) + ") - bỏ qua, xem lại bằng tay"
    tat = sorted(r["name"] for r in the if r.get("enforcement") != "active")
    if tat:
        return [], "ruleset thẻ đang tắt (" + ", ".join(tat) + ") - chủ dự án bật lại, công cụ không sửa"
    co = {r["name"] for r in the}
    return [m for m in MAU if m["name"] not in co], ""


def quy_trinh_nghi(repo: str) -> list[str]:
    """Workflow có bước tạo bản phát hành hoặc đẩy thẻ mà không chạy theo thẻ."""
    try:
        ds = gh(f"repos/{ORG}/{repo}/contents/.github/workflows")
    except Loi as e:
        if "HTTP 404" in str(e):
            return []
        raise
    ra = []
    for t in ds:
        if not t["name"].endswith((".yml", ".yaml")):
            continue
        nd = base64.b64decode(gh(f"repos/{ORG}/{repo}/contents/{t['path']}")["content"]).decode("utf-8", "replace")
        if nghi(nd):
            ra.append(t["name"])
    return ra


def nghi(noi_dung: str) -> bool:
    return bool(TAO_THE.search(noi_dung)) and not THEO_THE.search(noi_dung)


def tu_kiem() -> int:
    r = lambda n, t="tag", e="active": {"name": n, "target": t, "enforcement": e}
    ca = [
        ("chưa có gì: tạo cả hai", [m["name"] for m in can_tao([r("main", "branch")])[0]] == ["release-tags", "release-tags-admin-only"]),
        ("thiếu một: chỉ tạo phần thiếu", [m["name"] for m in can_tao([r("release-tags")])[0]] == ["release-tags-admin-only"]),
        ("đủ hai: không tạo", can_tao([r(n) for n in TEN_MAU]) == ([], "")),
        ("tên lạ: không tạo", can_tao([r("khac")])[0] == [] and "khác mẫu" in can_tao([r("khac")])[1]),
        ("đang tắt: không tạo, báo", can_tao([r("release-tags", e="disabled")])[0] == [] and "đang tắt" in can_tao([r("release-tags", e="disabled")])[1]),
        ("luật xoá và ghi đè không ai vượt được", MAU[0]["bypass_actors"] == []),
        ("workflow theo thẻ: không nghi", not nghi("on:\n  push:\n    tags: ['v*']\njobs: gh release create")),
        ("workflow theo thẻ, viết gọn: không nghi", not nghi("on:\n  push: { branches: [main], tags: ['v*'] }\n x: gh release create")),
        ("workflow chạy tay rồi tạo thẻ: nghi", nghi("on: workflow_dispatch\n run: gh release create v1")),
        ("không phát hành: không nghi", not nghi("on: push\n run: npm test")),
    ]
    goi = []

    def gia(lenh, **k):
        goi.append(lenh)
        return subprocess.CompletedProcess(lenh, 0, "[]", "")
    that, subprocess.run = subprocess.run, gia
    try:
        gh("a"); gh("a", trang=True); gh("a", vao={})
    finally:
        subprocess.run = that
    pt = {x[x.index("--method") + 1] for x in goi if "--method" in x}
    ca.append(("phương thức ghi duy nhất là POST", pt == {"POST"} and len(goi) == 3))
    hong = [t for t, ok in ca if not ok]
    for t, ok in ca:
        print("ĐẠT  " if ok else "TRƯỢT", t)
    print(f"---- {len(ca) - len(hong)} đạt, {len(hong)} trượt")
    return 1 if hong else 0


def main(a: list[str]) -> int:
    if a == ["--tu-kiem"]:
        return tu_kiem()
    da_kiem = "--da-kiem-quy-trinh" in a
    a = [x for x in a if x != "--da-kiem-quy-trinh"]
    if len(a) < 2 or a[0] not in ("--kiem", "--ghi"):
        print(__doc__)
        return 2
    ghi, repos = a[0] == "--ghi", [x.removeprefix(ORG + "/") for x in a[1:]]
    sai = [x for x in repos if not re.fullmatch(r"[A-Za-z0-9._-]+", x)]
    if sai:
        print(f"✘ chỉ nhận repo trong {ORG}: {', '.join(sai)}")
        return 2
    ma = 0
    for repo in repos:
        try:
            tao, ghi_chu = can_tao(gh(f"repos/{ORG}/{repo}/rulesets?per_page=100", trang=True))
            if ghi_chu:
                print(f"LƯU Ý {repo}: {ghi_chu}")
                ma = 1
                continue
            if not tao:
                print(f"✓ {repo}: đủ hai ruleset thẻ")
                continue
            ten = ", ".join(m["name"] for m in tao)
            nghi_van = quy_trinh_nghi(repo)
            if nghi_van:
                print(f"LƯU Ý {repo}: workflow tạo bản phát hành mà không chạy theo thẻ: {', '.join(nghi_van)}")
            if not ghi or (nghi_van and not da_kiem):
                print(f"✘ {repo}: thiếu {ten}" + (" - chưa tạo, kiểm quy trình trên rồi thêm --da-kiem-quy-trinh" if ghi else ""))
                ma = 1
                continue
            for m in tao:
                d = gh(f"repos/{ORG}/{repo}/rulesets", vao=m)
                print(f"✓ {repo}: đã tạo {d['name']} ({d['enforcement']}, id {d['id']})")
        except Loi as e:
            print(f"✘ {repo}: {e}")
            ma = 1
    return ma


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
