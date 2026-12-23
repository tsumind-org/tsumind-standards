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
#   5. mọi `scripts/<x>` viết trần trong tài liệu quy trình mà repo nào cũng phải làm theo (AGENTS.md, AGENT_PROTOCOL.md,
#      DISK_AND_WSL_SAFETY.md) có trong danh sách, trừ script khai ở CHI_TRUNG_TAM (phiếu LO-0064).
# Tham chiếu tới tệp KHÔNG có trong scripts/ (nhánh dự phòng cũ) chỉ được miễn khi nằm trong MIEN bên dưới.
# Chạy: ./scripts/test-sync-scripts-list.sh   (thoát 0 đạt, 1 trượt)
set -euo pipefail
cd "$(dirname "$0")/.."

LIST=scripts/sync-scripts.list
# Nhánh dự phòng có chủ đích: check-standards.sh 5j thử bản .py 13.10.0 khi thiếu vỏ .sh (phiếu LO5) - tệp không còn tồn tại.
MIEN=(check-kien-truc-phu.py)
# Script chỉ chạy ở repo trung tâm hoặc do chủ dự án chạy - repo con không cần bản sao.
CHI_TRUNG_TAM=(cap-quyen-agent-may.py test-sigstore-exempt.sh test-upstream-exempt.sh)

fail=0
loi() { echo "TRƯỢT: $1"; fail=1; }

declare -A TRONG_DS=()
while IFS= read -r dong || [[ -n "$dong" ]]; do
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

# 2. Mảng cố định trong sync-standards.sh (một dòng; nối thêm bằng += thì test không đọc được ⇒ trượt).
mang="$(sed -n 's/^SYNC_SCRIPTS=(\(.*\))$/\1/p' scripts/sync-standards.sh)"
[[ -n "$mang" ]] || loi "không đọc được SYNC_SCRIPTS trong scripts/sync-standards.sh"
if grep -qE 'SYNC_SCRIPTS\+=' scripts/sync-standards.sh; then loi "sync-standards.sh nối SYNC_SCRIPTS bằng += - khai trong một dòng"; fi
for ten in $mang; do kiem_ten "$ten" "sync-standards.sh SYNC_SCRIPTS"; done

# 3 + 4. Tham chiếu trong cổng kiểm và tài liệu. Chỉ lấy tên tệp nằm thẳng dưới scripts/ (thư mục con như apple/ không đồng bộ). Đuôi
# .mjs/.js cũng lấy: sync không chép được loại này nên tham chiếu tới nó luôn là lỗi. Không trích được gì = biểu thức hỏng ⇒ trượt.
trich() { # $1 biểu thức trước /scripts/, còn lại: nơi quét
  grep -rhoE "($1)/scripts/[A-Za-z0-9._-]+" "${@:2}" | sed -E 's#.*/scripts/##; s#\.+$##' | grep -E '\.(sh|py|mjs|js)$' | sort -u
}
kiem_nguon() { # $1 tên nguồn, còn lại: tham số của trich
  local ds ten
  if ! ds="$(trich "${@:2}")" || [[ -z "$ds" ]]; then loi "không trích được tham chiếu nào từ $1"; return 0; fi
  while IFS= read -r ten; do kiem_ten "$ten" "$1"; done <<< "$ds"
}
kiem_nguon "check-standards.sh" '\$STD_DIR"?|\$\{STD_DIR[^}]*\}"?|\.standards' scripts/check-standards.sh
kiem_nguon "tài liệu (AGENTS.md/docs/templates)" '\.standards' AGENTS.md docs templates

# 5. Tham chiếu trần trong tài liệu quy trình.
tran="$(grep -hoE '(^|[^A-Za-z0-9_./-])(\./)?scripts/[A-Za-z0-9._-]+\.(sh|py)' AGENTS.md docs/AGENT_PROTOCOL.md docs/DISK_AND_WSL_SAFETY.md \
  | sed -E 's#.*scripts/##' | sort -u || true)"
[[ -n "$tran" ]] || loi "không trích được tham chiếu nào từ tài liệu quy trình"
while IFS= read -r ten; do
  [[ -z "$ten" || " ${CHI_TRUNG_TAM[*]} " == *" $ten "* ]] || kiem_ten "$ten" "tài liệu quy trình"
done <<< "$tran"

# Tự kiểm (chống test luôn xanh): bản sao nguyên vẹn phải đạt; bỏ một tên mà CHỈ một nguồn tham chiếu thì đúng nguồn đó phải bắt.
if [[ "${TEST_SYNC_TU_KIEM:-1}" == 1 && "$fail" == 0 ]]; then
  tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
  cp -R scripts docs templates AGENTS.md "$tmp/"
  chay() { TEST_SYNC_TU_KIEM=0 bash "$tmp/scripts/test-sync-scripts-list.sh" 2>&1; }
  chay >/dev/null || loi "tự kiểm: bản sao nguyên vẹn không đạt"
  bat() { # $1 tên ca, $2 chuỗi phải có trong đầu ra
    local out
    if out="$(chay)"; then loi "tự kiểm: $1 mà test vẫn đạt"
    elif ! grep -qF -- "$2" <<< "$out"; then loi "tự kiểm: $1 trượt sai lý do"; fi
    cp "$LIST" "$tmp/$LIST"
  }
  bo() { grep -vxF -- "$1" "$LIST" > "$tmp/$LIST"; bat "bỏ $1" "$2 dùng scripts/$1"; }
  bo check-install-update.sh "sync-standards.sh SYNC_SCRIPTS"
  bo check-phieu.sh "check-standards.sh"
  bo kiem-lan-a.py "tài liệu (AGENTS.md/docs/templates)"
  bo don-ban-build.sh "tài liệu quy trình"
  bo trang-thai-sao-luu.sh "tài liệu quy trình"
  sed 's/^kiem-lan-a\.py$/&\r/' "$LIST" > "$tmp/$LIST"
  bat "dòng CRLF" "sai dạng"
fi

if [[ "$fail" == 0 ]]; then
  echo "ĐẠT: ${#TRONG_DS[@]} script trong $LIST phủ mọi tham chiếu của sync-standards.sh, check-standards.sh và tài liệu."
fi
exit "$fail"
