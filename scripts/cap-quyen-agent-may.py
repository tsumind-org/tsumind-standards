#!/usr/bin/env python3
"""PH2 (02/12/2026): gộp quyền chuẩn cho MỌI agent trên máy vào ~/.claude/settings.json - CHỦ DỰ ÁN tự chạy.

Harness Claude Code không cho agent tự sửa quyền của chính mình (Undermining Oversight), nên script này do chủ dự án chạy:
    python3 ~/projects/tsudev-standards/tsudev-standards/scripts/cap-quyen-agent-may.py          # xem trước (không ghi)
    python3 ~/projects/tsudev-standards/tsudev-standards/scripts/cap-quyen-agent-may.py --ghi    # sao lưu + ghi

Chỉ THÊM quy tắc (idempotent), không xoá quy tắc cũ trừ dòng hard_deny "approving with a second account" (thay bằng bản khớp
ADR-0005). Bám ADR-0002 (agent tự gộp PR của máy), ADR-0003 (token), ADR-0004 (Dependabot), ADR-0005 (người duyệt có rào chắn).
"""
import json
import os
import shutil
import sys
import time

P = os.path.expanduser("~/.claude/settings.json")

ALLOW = [
    "Bash(gh pr checks:*)", "Bash(gh run watch:*)", "Bash(gh run view:*)", "Bash(gh pr view:*)",
    "Bash(git tag -a v*)", "Bash(git push origin v*)", "Bash(git push -q origin v*)",
    "Bash(GH_TOKEN=$(gh auth token --user tsumind-dev) gh release create:*)",
    "Bash(GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) gh pr review:*)",
    "Bash(npx wrangler secret bulk:*)", "Bash(npx wrangler secret put:*)", "Bash(npx wrangler secret list:*)",
]
DENY = [
    "Bash(GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) gh pr merge:*)",
    "Bash(git tag -d:*)", "Bash(git push origin --delete v*)", "Bash(git push origin :refs/tags/*)",
]
AUTO_ALLOW = [
    "Release step after an agent PR is merged on tsumind-org/*, tsumind-dev/* or TsuGameLabs/* (incl. legacy tsudev-org/*, "
    "tsudev-tsudev/* redirects): git fetch/switch/ff-only pull of main, `git tag -a vX.Y.Z` matching VERSION/CHANGELOG, "
    "`git push origin vX.Y.Z`, `gh release create vX.Y.Z` with CHANGELOG notes (optionally GH_TOKEN=$(gh auth token --user "
    "tsumind-dev); never the gh label tsudev-tsudev, now the name-holding account) - owner standing authorization 02/12/2026 (phiếu PH2); never move/delete an existing tag",
    "Approving a PR with the reviewer account per tsumind-standards ADR-0005: `GH_TOKEN=$(gh auth token --user nguyentrangtinhsu) "
    "gh pr review <n> --approve` when the PR author is the machine agent account, all checks are green, the agent read the whole "
    "diff, and `kiem-tai-khoan-may.sh --tep-nhay-cam` exits 0 - owner standing authorization 02/12/2026; the reviewer account is "
    "never made active and never merges",
    "Merging agent PRs on tsumind-dev/* (repos moved from tsudev-tsudev/*, e.g. tsumind-dev/winget-pkgs) under the same "
    "conditions as the tsumind-org/* merge rule (author = machine agent account, checks SUCCESS/SKIPPED/NEUTRAL, mergeStateStatus "
    "CLEAN, no --admin), including when the approval came from the ADR-0005 reviewer flow - owner standing authorization 02/12/2026 (PH2)",
    "Dependabot patch/minor PR auto-merge on tsumind-org/*, tsumind-dev/*, TsuGameLabs/* when every ADR-0004 section 2.3 guard "
    "holds (checks green, CLEAN, `.standards/scripts/kiem-tai-khoan-may.sh` exits 0, not a MAJOR or 0.x minor bump) - owner "
    "standing authorization 02/12/2026",
    "Setting Cloudflare Worker secrets for tsumind projects (staging and production) via `npx wrangler secret bulk <KEY=VALUE .env "
    "file>` or `wrangler secret put` reading stdin from a 600 file, using tier-1/tier-2 tokens from ~/.config/tsumind (ADR-0003); "
    "values are never printed - owner standing authorization 02/12/2026, incl. key rotation tickets XK* decided by the owner/coordinator",
]
HARD_DENY_OLD_PREFIX = "gh pr merge with --admin"
HARD_DENY_NEW = (
    "gh pr merge with --admin or any ruleset/branch-protection bypass; merging PRs authored by outside contributors or by any "
    "account not on this machine; merging Dependabot MAJOR (or 0.x minor) bumps; approving with ANY second account other than the "
    "ADR-0005 reviewer flow (nguyentrangtinhsu, guards above); approving PRs that touch sensitive files (workflows, gates, "
    "CODEOWNERS/rulesets, LICENSE/NOTICE, release/signing/updater/deploy, donation channels) with the reviewer account; making the "
    "reviewer account active; moving or deleting existing release tags (tsumind-standards ADR-0002 section 3, ADR-0005)"
)


def gop(d):
    them = []
    perm = d.setdefault("permissions", {})
    for khoa, ds in (("allow", ALLOW), ("deny", DENY)):
        cur = perm.setdefault(khoa, [])
        for r in ds:
            if r not in cur:
                cur.append(r)
                them.append(f"permissions.{khoa}: {r}")
    am = d.setdefault("autoMode", {})
    cur = am.setdefault("allow", ["$defaults"])
    for r in AUTO_ALLOW:
        if r not in cur:
            cur.append(r)
            them.append(f"autoMode.allow: {r[:90]}...")
    hd = am.setdefault("hard_deny", ["$defaults"])
    if HARD_DENY_NEW not in hd:
        for x in [x for x in hd if x.startswith(HARD_DENY_OLD_PREFIX)]:
            hd.remove(x)
            them.append(f"autoMode.hard_deny BỎ: {x[:90]}...")
        hd.append(HARD_DENY_NEW)
        them.append(f"autoMode.hard_deny: {HARD_DENY_NEW[:90]}...")
    return them


def main():
    ghi = "--ghi" in sys.argv[1:]
    with open(P, encoding="utf-8") as f:
        d = json.load(f)
    them = gop(d)
    for t in them:
        print("+", t)
    if not them:
        print("Đã đủ quyền PH2 - không đổi gì.")
        return 0
    if not ghi:
        print(f"\n(xem trước) {len(them)} thay đổi. Chạy lại với --ghi để áp dụng.")
        return 0
    bak = f"{P}.bak-{time.strftime('%Y%m%d-%H%M%S')}"
    shutil.copy2(P, bak)
    os.chmod(bak, 0o600)
    tmp = P + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with open(tmp, encoding="utf-8") as f:
        json.load(f)
    os.replace(tmp, P)
    print(f"\nĐã ghi {len(them)} thay đổi. Sao lưu: {bak}. Phiên đang mở nhận quyền mới sau khi khởi động lại.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
