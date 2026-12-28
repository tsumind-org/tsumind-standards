#!/usr/bin/env bash
# test-projects-inventory.sh - kiểm scripts/projects-inventory.sh trên cây giả (không chạm ~/projects thật).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
S="$PWD/scripts/projects-inventory.sh"
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
dat=0; truot=0
ok()   { if "$@" >/dev/null 2>&1; then dat=$((dat+1)); else echo "TRƯỢT (mong thoát 0): $*"; truot=$((truot+1)); fi; }
sai()  { if "$@" >/dev/null 2>&1; then echo "TRƯỢT (mong thoát khác 0): $*"; truot=$((truot+1)); else dat=$((dat+1)); fi; }

# 1. Tên repo sắp tạo
for t in tsumind-org/tsufiles TsuGameLabs/tsumind-nuicam3d TsuTmyLINK/tsutmylink tsumind-org/.github tsumind-org/homebrew-tap \
         tsumind-org/app-la-ban mot-owner-khac/web-ca-nhan tsumind-org/tsu2015; do ok "$S" --kiem-ten "$t"; done
for t in tsufiles -sai/tsufiles tsumind-org/Tsu-Files tsumind-org/tsu_files tsumind-org/app-la-ban-a9 tsumind-org/tsuswico-pro3 \
         tsumind-org/tsufiles-v2 tsumind-org/web-demo-tong tsumind-org/tsufiles- "tsumind-org/tệp" tsumind-org/a/b ../x; do sai "$S" --kiem-ten "$t"; done

# 2. Kiểm kê cây giả: bố cục mới + mục cũ + worktree + khong-phai-du-an
R="$T/projects"; mkdir -p "$R/tsumind-org" "$R/logs"
git init -q "$R/tsumind-org/tsudemo"; git -C "$R/tsumind-org/tsudemo" remote add origin "https://user:test-token-not-real@github.com/tsumind-org/tsudemo.git"
git -C "$R/tsumind-org/tsudemo" -c user.email=t@t -c user.name=t commit -q --allow-empty -m init
mkdir -p "$R/tsumind-org/tsudemo/.tsu"; printf '{"v":1,"id":"PRJ-0099","aliases":["tsudemo-cu"],"name":"TsuDemo"}' > "$R/tsumind-org/tsudemo/.tsu/project.json"
git -C "$R/tsumind-org/tsudemo" worktree add -q "$R/tsudemo-wt" 2>/dev/null
git init -q "$R/tsucu"
git init -q "$R/tsumind-org/ten-lech"; git -C "$R/tsumind-org/ten-lech" remote add origin https://github.com/tsumind-org/Ten-Lech.git
printf '@AGENTS.md\n' > "$R/CLAUDE.md"
out=$(TSU_PROJECTS_ROOT="$R" TSU_PROJECTS_MAP=/dev/null "$S")
grep -q $'^tsumind-org/tsudemo\trepo\tdung\ttsumind-org/tsudemo' <<<"$out" && dat=$((dat+1)) || { echo "TRƯỢT: repo bố cục mới"; truot=$((truot+1)); }
grep -q $'^tsumind-org/ten-lech\trepo\tkhong' <<<"$out" && dat=$((dat+1)) || { echo "TRƯỢT: tên thư mục lệch hoa/thường với remote"; truot=$((truot+1)); }
grep -q $'^tsudemo-wt\tworktree\tkhong' <<<"$out" && dat=$((dat+1)) || { echo "TRƯỢT: worktree cạnh repo"; truot=$((truot+1)); }
grep -q $'^logs\tkhong-phai-du-an' <<<"$out" && dat=$((dat+1)) || { echo "TRƯỢT: thư mục không phải dự án"; truot=$((truot+1)); }
grep -q 'test-token-not-real' <<<"$out" && { echo "TRƯỢT: lộ thông tin đăng nhập trong remote"; truot=$((truot+1)); } || dat=$((dat+1))
grep -q '^CLAUDE.md' <<<"$out" && { echo "TRƯỢT: CLAUDE.md gốc bị tính là mục"; truot=$((truot+1)); } || dat=$((dat+1))
cot() { TSU_PROJECTS_ROOT="$R" TSU_PROJECTS_MAP=/dev/null "$S" | awk -F'\t' -v m="$1" 'NR==1{for(i=1;i<=NF;i++) if($i=="claude_nhap_agents") c=i} $1==m{print $c}'; }
N="$R/tsumind-org/tsudemo"
[[ -z "$(cot tsumind-org/tsudemo)" ]] && dat=$((dat+1)) || { echo "TRƯỢT: không có AGENTS.md thì cột nhập để trống"; truot=$((truot+1)); }
echo "# A" > "$N/AGENTS.md"
[[ "$(cot tsumind-org/tsudemo)" == khong ]] && dat=$((dat+1)) || { echo "TRƯỢT: thiếu CLAUDE.md phải báo khong"; truot=$((truot+1)); }
printf '# C\n\n@AGENTS.md\n' > "$N/CLAUDE.md"
[[ "$(cot tsumind-org/tsudemo)" == y ]] && dat=$((dat+1)) || { echo "TRƯỢT: CLAUDE.md nhập AGENTS.md phải báo y"; truot=$((truot+1)); }
sai env TSU_PROJECTS_ROOT="$R" TSU_PROJECTS_MAP=/dev/null "$S" --tom-tat
ok  env TSU_PROJECTS_ROOT="$R" TSU_PROJECTS_MAP=/dev/null "$S" --tim tsudemo-cu
ok  env TSU_PROJECTS_ROOT="$R" TSU_PROJECTS_MAP=/dev/null "$S" --tim PRJ-0099
sai env TSU_PROJECTS_ROOT="$R" TSU_PROJECTS_MAP=/dev/null "$S" --tim khong-ton-tai-xyz
sai "$S" --tham-so-la

echo "test-projects-inventory: đạt $dat, trượt $truot"
(( truot == 0 ))
