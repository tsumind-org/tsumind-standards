#!/usr/bin/env bash
# b11-pr.sh <repo-name> <owner> "<ghi chú PR>"  - commit, push, mở PR từ worktree ~/projects/.wt-b11/<repo>
set -euo pipefail
n=$1; o=$2; note=$3; cd "$HOME/projects/.wt-b11/$n"; n=${4:-$n}
git add -A
git commit -qm "chore(tm7): B11 đổi URL GitHub tsudev-org -> tsumind-org, nâng bộ quy ước v10.7.0

$note
- sync-standards.sh mồi từ v10.7.0 (bản cũ tìm thư mục tsudev-standards-* nên gãy sau đổi tên repo)."
GH_TOKEN=$(gh auth token --user tsumind-dev); export GH_TOKEN
git push -q -u "${B11_PUSH_URL:-origin}" chore/tm7-b11-tsumind-org 2>&1 | grep -v '^remote:' || true
def=$(gh repo view "$o/$n" --json defaultBranchRef -q .defaultBranchRef.name)
gh pr create -R "$o/$n" --base "$def" --head chore/tm7-b11-tsumind-org \
  --title "chore(tm7): B11 đổi URL GitHub sang tsumind-org, bộ quy ước v10.7.0" \
  --body "Phiếu TM7 mục 8 (B11).
$note
Bản ký trước khi đổi tên org chỉ xác minh được bằng tên org cũ (đã kiểm thực tế: SourceRepositoryOwnerURI), nên tài liệu giữ đoạn riêng cho bản cũ neo đúng thẻ (TMNC-EXCEPTION). Workflow chỉ dùng tên mới. \`check-standards.sh\` đạt ở máy." >/dev/null
gh pr list -R "$o/$n" --head chore/tm7-b11-tsumind-org --json url -q '.[0].url'
