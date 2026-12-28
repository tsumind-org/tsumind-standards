#!/usr/bin/env bash
# test-sync-ma-thoat.sh - chạy sync-standards.sh thật trên repo giả (curl giả trả gói dựng từ cây hiện tại, không mạng).
# Bắt ca: đồng bộ xong mà vẫn thoát mã 1 vì package.json không có script token nào, làm `sync && kiểm` dừng giữa chừng.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'chmod -R u+w "$TMP"; rm -rf "$TMP"' EXIT
mkdir -p "$TMP/tsumind-standards-main" "$TMP/bin"
(cd "$ROOT" && git ls-files -z -- . ':!logs' | tar --null -T - -cf -) | tar -xf - -C "$TMP/tsumind-standards-main"
(cd "$TMP/tsumind-standards-main" && find . -type f ! -name MANIFEST.sha256 -print0 | sort -z | xargs -0 sha256sum > "$TMP/m" && mv "$TMP/m" MANIFEST.sha256)
tar -czf "$TMP/goi.tar.gz" -C "$TMP" tsumind-standards-main
printf '#!/bin/sh\ncat "%s"\n' "$TMP/goi.tar.gz" > "$TMP/bin/curl"
chmod +x "$TMP/bin/curl"
fails=0

ca() { # $1 mô tả, $2 nội dung package.json (rỗng = không có), $3 chuỗi phải có
  local d out rc=0
  d="$(mktemp -d -p "$TMP")"
  mkdir -p "$d/scripts" "$d/.standards/tokens"
  cp "$ROOT/scripts/sync-standards.sh" "$d/scripts/"
  [[ -z "$2" ]] || printf '%s\n' "$2" > "$d/package.json"
  out="$(cd "$d" && PATH="$TMP/bin:$PATH" bash scripts/sync-standards.sh 2>&1)" || rc=$?
  if [[ $rc -eq 0 && -f "$d/.standards/VERSION" ]] && grep -qF -- "$3" <<<"$out"; then
    echo "ĐẠT: $1"
  else
    echo "TRƯỢT: $1 (mã $rc)"; tail -4 <<<"$out"; fails=$((fails + 1))
  fi
}

ca "không có package.json" "" "tokens đã đổi"
ca "package.json không có script token" '{"scripts": {"test": "x"}}' "tokens đã đổi"
ca "package.json có script token" '{"scripts": {"tokens:check": "x"}}' "liên quan trong package.json: tokens:check"
# ADR-0061: tạo CLAUDE.md khi repo có AGENTS.md mà chưa có; đã có thì giữ nguyên; không có AGENTS.md thì không tạo.
for co_san in khong co khong-agents; do
  d="$(mktemp -d -p "$TMP")"; mkdir -p "$d/scripts"; cp "$ROOT/scripts/sync-standards.sh" "$d/scripts/"
  [[ $co_san == khong-agents ]] || echo "# A" > "$d/AGENTS.md"
  [[ $co_san != co ]] || echo "giữ nguyên" > "$d/CLAUDE.md"
  (cd "$d" && PATH="$TMP/bin:$PATH" bash scripts/sync-standards.sh >/dev/null 2>&1) || true
  case $co_san in
    khong) dung=0; grep -qx '@AGENTS.md' "$d/CLAUDE.md" && ! grep -q '<tên-repo>' "$d/CLAUDE.md" && [[ -w "$d/CLAUDE.md" ]] && dung=1 ;;
    co) dung=0; [[ "$(cat "$d/CLAUDE.md")" == "giữ nguyên" ]] && dung=1 ;;
    *) dung=0; [[ -f "$d/.standards/VERSION" && ! -e "$d/CLAUDE.md" ]] && dung=1 ;;
  esac
  if [[ $dung == 1 ]]; then echo "ĐẠT: CLAUDE.md, ca $co_san"; else echo "TRƯỢT: CLAUDE.md, ca $co_san"; fails=$((fails + 1)); fi
done
[[ $fails -eq 0 ]] || exit 1
echo "Tất cả ca đạt"
