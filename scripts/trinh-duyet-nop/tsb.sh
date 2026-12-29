#!/usr/bin/env bash
# tsb.sh - lệnh bọc phía WSL cho tsb.cjs: chép mã và tệp bước sang Windows rồi chạy bằng node.exe. Cách dùng: README.md cùng thư mục.
#   tsb.sh cai-dat | status
#   tsb.sh open <chu-so-huu|agent> <play|partner|search|bing|github> --as <phiên>
#   tsb.sh run <tài khoản> <bước.cjs> --as <phiên> [--allow "<nhãn nguyên văn>"]...
#   tsb.sh fields|shot <tài khoản> --as <phiên>
#   tsb.sh close <tài khoản> --as <phiên> [--giu]
set -euo pipefail
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PS=/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe
NODE="/mnt/c/Program Files/nodejs/node.exe"
loi() { echo "LỖI: $*" >&2; exit 2; }
[ -x "$PS" ] && [ -x "$NODE" ] || loi "cần Windows có Node.js (winget install OpenJS.NodeJS.LTS)."
# Hỏi Windows nơi lưu, không ghi cứng tên người dùng
LAD="$(cd /mnt/c && "$PS" -NoProfile -Command '[Console]::OutputEncoding=[Text.Encoding]::UTF8; $env:LOCALAPPDATA' | tr -d '\r\n')"
[ -n "$LAD" ] || loi "không lấy được LOCALAPPDATA."
W="$(wslpath -u "$LAD")/tsumind-nop-duyet"
mkdir -p "$W/steps" "$W/tmp"
cp "$SRC/tsb.cjs" "$SRC/profiles.json" "$W/"
if [ "${1:-}" = cai-dat ]; then
  cp "$SRC/package.json" "$SRC/package-lock.json" "$W/"
  cd "$W"
  exec "$NODE" 'C:\Program Files\nodejs\node_modules\npm\bin\npm-cli.js' ci --ignore-scripts --no-audit --no-fund
fi
[ -d "$W/node_modules/playwright-core" ] || loi "chạy tsb.sh cai-dat trước."
ra=() cho=()
while [ $# -gt 0 ]; do
  case "$1" in
    --allow) [ $# -ge 2 ] || loi "--allow thiếu nhãn."; cho+=("$2"); shift 2 ;;
    *.cjs) [ -f "$1" ] || loi "không thấy $1"; b="$(basename "$1")"; cp "$1" "$W/steps/$b"; ra+=("steps/$b"); shift ;;
    *) ra+=("$1"); shift ;;
  esac
done
if [ ${#cho[@]} -gt 0 ]; then
  f="tmp/cho-phep-$$.json"
  trap 'rm -f "$W/$f"' EXIT
  python3 -I -c 'import json,sys; print(json.dumps(sys.argv[1:], ensure_ascii=False))' "${cho[@]}" >"$W/$f"
  ra+=(--allow-file "$f")
fi
cd "$W"
"$NODE" tsb.cjs "${ra[@]}"
