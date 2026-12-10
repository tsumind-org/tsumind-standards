#!/usr/bin/env bash
# test-sync-scripts-list.sh - test chéo danh sách đồng bộ script (phiếu LO-0033, 10/12/2026).
#
# Bản sync-standards.sh nằm ở repo con KHÔNG tự cập nhật chính nó; nó chỉ chép script cố định của chính nó + tên trong
# `scripts/sync-scripts.list` của GÓI NGUỒN. Script mới chỉ thêm vào MANIFEST hay vào mảng SYNC_SCRIPTS mà quên danh sách
# ⇒ không tới `.standards/scripts/` ở repo con ⇒ cổng `MUST` không chạy được. Test này bắt lỗi đó trước khi phát hành:
#   1. mọi tên trong sync-scripts.list có thật trong scripts/ và đúng dạng sync chấp nhận `[A-Za-z0-9._-]+.(sh|py)`;
#   2. mọi tên trong mảng SYNC_SCRIPTS của sync-standards.sh có trong danh sách;
#   3. mọi `$STD_DIR/scripts/<x>` và `.standards/scripts/<x>` trong check-standards.sh có trong danh sách;
#   4. mọi `.standards/scripts/<x>` trong AGENTS.md, docs/, templates/ có trong danh sách.
# Tham chiếu tới tệp KHÔNG có trong scripts/ (nhánh dự phòng cũ) chỉ được miễn khi nằm trong MIEN bên dưới.
# Chạy: ./scripts/test-sync-scripts-list.sh   (thoát 0 đạt, 1 trượt)
set -euo pipefail
cd "$(dirname "$0")/.."

LIST=scripts/sync-scripts.list
# Nhánh dự phòng có chủ đích: check-standards.sh 5j thử bản .py 13.10.0 khi thiếu vỏ .sh (phiếu LO5) - tệp không còn tồn tại.
MIEN=(check-kien-truc-phu.py)

fail=0
loi() { echo "TRƯỢT: $1"; fail=1; }

declare -A TRONG_DS=()
while IFS= read -r dong || [[ -n "$dong" ]]; do
  dong="${dong%$'\r'}"
  [[ -z "$dong" || "$dong" == \#* ]] && continue
  if [[ ! "$dong" =~ ^[A-Za-z0-9._-]+\.(sh|py)$ ]]; then
    loi "$LIST: '$dong' sai dạng - sync-standards.sh bỏ qua (chỉ nhận tên tệp .sh/.py, không đường dẫn)"
    continue
  fi
  [[ -f "scripts/$dong" ]] || loi "$LIST: '$dong' không có trong scripts/"
  TRONG_DS["$dong"]=1
done < "$LIST"

la_mien() { local m; for m in "${MIEN[@]}"; do [[ "$1" == "$m" ]] && return 0; done; return 1; }

kiem_ten() { # $1 tên, $2 nguồn
  local ten="$1" nguon="$2"
  [[ -n "${TRONG_DS[$ten]:-}" ]] && return 0
  if [[ ! -f "scripts/$ten" ]]; then
    la_mien "$ten" && return 0
    loi "$nguon tham chiếu scripts/$ten nhưng tệp không tồn tại"
    return 0
  fi
  loi "$nguon dùng scripts/$ten nhưng $LIST thiếu - repo con sẽ không có .standards/scripts/$ten"
}

# 2. Mảng cố định trong sync-standards.sh.
mang="$(sed -n 's/^SYNC_SCRIPTS=(\(.*\))$/\1/p' scripts/sync-standards.sh)"
[[ -n "$mang" ]] || loi "không đọc được SYNC_SCRIPTS trong scripts/sync-standards.sh"
for ten in $mang; do kiem_ten "$ten" "sync-standards.sh SYNC_SCRIPTS"; done

# 3 + 4. Tham chiếu trong cổng kiểm và tài liệu. Chỉ lấy tên tệp .sh/.py nằm thẳng dưới scripts/ (thư mục con như apple/ không đồng bộ).
trich() { grep -rhoE "$1" "${@:2}" 2>/dev/null | sed -E 's#.*/scripts/##' | grep -E '^[A-Za-z0-9._-]+\.(sh|py)$' | sort -u || true; }
while IFS= read -r ten; do
  [[ -n "$ten" ]] && kiem_ten "$ten" "check-standards.sh"
done < <(trich '(\$STD_DIR|\$\{STD_DIR\}|\.standards)/scripts/[A-Za-z0-9._-]+' scripts/check-standards.sh)
while IFS= read -r ten; do
  [[ -n "$ten" ]] && kiem_ten "$ten" "tài liệu (AGENTS.md/docs/templates)"
done < <(trich '\.standards/scripts/[A-Za-z0-9._-]+' AGENTS.md docs templates)

# Tự kiểm: test phải bắt được ca thiếu thật (chống test luôn xanh).
if [[ "${TEST_SYNC_TU_KIEM:-1}" == 1 ]]; then
  tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
  cp -R scripts "$tmp/"; mkdir -p "$tmp/docs" "$tmp/templates"; printf '# x\n' > "$tmp/AGENTS.md"
  grep -v '^check-install-update\.sh$' scripts/sync-scripts.list > "$tmp/scripts/sync-scripts.list"
  if TEST_SYNC_TU_KIEM=0 bash "$tmp/scripts/test-sync-scripts-list.sh" >/dev/null 2>&1; then
    loi "tự kiểm: bỏ check-install-update.sh khỏi danh sách mà test vẫn đạt"
  fi
fi

if [[ "$fail" == 0 ]]; then
  echo "ĐẠT: ${#TRONG_DS[@]} script trong $LIST phủ mọi tham chiếu của sync-standards.sh, check-standards.sh và tài liệu."
fi
exit "$fail"
