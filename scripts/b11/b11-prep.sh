#!/usr/bin/env bash
# b11-prep.sh <repo-dir-under-~/projects>: worktree từ origin/<default>, thay URL, mồi sync-standards.sh mới, đồng bộ ref đang ghim (B11_REF=v10.7.0 để nâng)
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd)
r=$1; name=$(basename "$r"); W=$HOME/projects/.wt-b11/$name
src=$HOME/projects/$r
git -C "$src" fetch -q origin || [ -n "${B11_NOFETCH:-}" ] || exit 1   # B11_NOFETCH=1: đã fetch tay (remote SSH không có khoá)
def=$(git -C "$src" symbolic-ref -q --short refs/remotes/origin/HEAD | sed 's|origin/||'); def=${def:-main}
[ -d "$W" ] || git -C "$src" worktree add -q -b chore/tm7-b11-tsumind-org "$W" "origin/$def" || exit 1
cd "$W" || exit 1
echo "=== $r (base origin/$def)"
python3 -I "$here/b11.py" .
if [ -f scripts/sync-standards.sh ]; then
  git -C "${STANDARDS_DIR:-$HOME/projects/tsumind-org/tsumind-standards}" show v10.7.0:scripts/sync-standards.sh > scripts/sync-standards.sh
  # Mồi script mới (bản cũ gãy khi giải nén tsumind-standards-*) nhưng GIỮ ref đang ghim; nâng major là việc B0.
  ref=${B11_REF:-$(sed -n 's/^ref=//p' .standards-version 2>/dev/null)}; ref=${ref:-v10.7.0}
  ./scripts/sync-standards.sh --ref "$ref" >/dev/null 2>&1 && ./scripts/sync-standards.sh --ref "$ref" 2>&1 | tail -1
  [ -x scripts/check-standards.sh ] && { ./scripts/check-standards.sh >"${TMPDIR:-/tmp}/chk-$name.txt" 2>&1; echo "check-standards exit=$? : $(tail -1 "${TMPDIR:-/tmp}/chk-$name.txt")"; }
else echo "(không có sync-standards.sh)"; fi
echo "còn: $(git grep -nE 'tsudev-org|TsuGameLabs/tsudev-' -- . ':!logs/' ':!.standards/' ':!CHANGELOG*' | wc -l) dòng"
