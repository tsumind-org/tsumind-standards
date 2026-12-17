#!/usr/bin/env bash
# Kiểm thử templates/cloud/setup.sh trong HOME tạm: chạy hai lần, JSON hợp lệ, attribution tắt, danh tính git đúng ADR-0032.
set -euo pipefail
GOC="$(cd "$(dirname "$0")/.." && pwd)"
TAM="$(mktemp -d)"
trap 'rm -rf "$TAM"' EXIT
loi=0
kiem() { if eval "$2"; then echo "ĐẠT    $1"; else echo "TRƯỢT  $1"; loi=$((loi + 1)); fi; }

for _ in 1 2; do HOME="$TAM" GIT_CONFIG_NOSYSTEM=1 bash "$GOC/templates/cloud/setup.sh" >/dev/null; done

CH="$TAM/.claude/settings.json"
kiem "cấu hình là JSON hợp lệ" "python3 -c 'import json,sys; json.load(open(sys.argv[1]))' '$CH'"
kiem "attribution tắt" "python3 -c 'import json,sys; a=json.load(open(sys.argv[1]))[\"attribution\"]; sys.exit(0 if a==dict(commit=\"\",pr=\"\",sessionUrl=False) else 1)' '$CH'"
kiem "chặn gộp PR" "grep -q 'gh pr merge' '$CH'"
kiem "chặn GraphQL" "grep -q 'gh api graphql' '$CH'"
kiem "không đặt push.default current" "! HOME='$TAM' git config --global push.default >/dev/null"
kiem "quyền 600" "[ \"\$(stat -c %a '$CH')\" = 600 ]"
kiem "luật máy có mục CẤM" "grep -q '^## CẤM' '$TAM/.claude/CLAUDE.md'"
kiem "tên tác giả git" "[ \"\$(HOME='$TAM' git config --global user.name)\" = 'Tsu MIND' ]"
kiem "email tác giả git (ADR-0032 2.1)" "[ \"\$(HOME='$TAM' git config --global user.email)\" = '75172546+nguyentrangtinhsu@users.noreply.github.com' ]"
kiem "mẫu cấu hình repo hợp lệ + attribution tắt" "python3 -c 'import json,sys; a=json.load(open(sys.argv[1]))[\"attribution\"]; sys.exit(0 if a==dict(commit=\"\",pr=\"\",sessionUrl=False) else 1)' '$GOC/templates/cloud/claude-settings.json'"

echo
[ "$loi" -eq 0 ] && echo "ĐẠT: 0 ca trượt" || { echo "LỖI: $loi ca trượt"; exit 1; }
