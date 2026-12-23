#!/usr/bin/env bash
# check-do-tre-phat-hanh.sh - `main` có bỏ xa bản đã phát hành không (VERSIONING.md mục 2.7, HD-0252). CHỈ ĐỌC qua `gh api`.
#
# Dùng: scripts/check-do-tre-phat-hanh.sh [owner/repo]        (mặc định: repo của thư mục hiện tại)
#
# Lấy commit trên nhánh mặc định sau Release chính thức mới nhất, giữ những commit người dùng thấy, tính tuổi commit CŨ NHẤT chưa phát hành:
#   - feat, fix, perf, security, revert, và nâng phụ thuộc chạy cùng sản phẩm (`deps`): trần NGAY_TRE ngày (mặc định 7);
#   - vá bảo mật (loại `security`, hoặc thông điệp có mã CVE-/GHSA-/RUSTSEC-, hoặc dòng đầu có "bảo mật"/"lỗ hổng"/"security"): trần GIO_TRE_BM giờ (mặc định 24).
# Phạm vi không nằm trong tệp cài thì bỏ qua: ci, docs, test, website, công cụ, `deps-dev`, nền tảng đang dừng... (biến NGOAI bên dưới).
# Nâng phụ thuộc mà dòng đầu ghi là của phần phát triển thì cũng bỏ qua.
# Đóng băng: app-integrity.json có "release_freeze": {"reason": "<ít nhất 15 ký tự>", "until": "YYYY-MM-DD"}, hạn không quá 90 ngày.
#
# Mã thoát: 0 trong trần, đang đóng băng, hoặc repo chưa có Release | 1 lỗi dùng hoặc CHƯA KẾT LUẬN (không đọc được GitHub) | 4 quá trần.
# Không chặn gộp PR: chặn gộp thì không vá được gì. Biến thử nghiệm: TRE_BAY (epoch "bây giờ").
set -u -o pipefail
NGAY_TRE="${NGAY_TRE:-7}"; GIO_TRE_BM="${GIO_TRE_BM:-24}"; BAY="${TRE_BAY:-$(date -u +%s)}"
NGOAI='ci|cd|deploy|ios|macos|apple|docs?|readme|tests?|e2e|lint|build|dev|deps-dev|handover|bg|state|plan|standards|quy-uoc|website|web|site|scripts?|tools?|release|packaging|brand'

case "${1:-}" in -h|--help) sed -n '2,15p' "$0"; exit 0 ;; -*) echo "Tuỳ chọn lạ: $1" >&2; exit 1 ;; esac
command -v jq >/dev/null || { echo "Thiếu 'jq'" >&2; exit 1; }
R="${1:-$(gh repo view --json nameWithOwner --jq .nameWithOwner 2>/dev/null)}"
[[ "$R" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || { echo "Không xác định được repo. Truyền dạng owner/repo." >&2; exit 1; }

chua_ro() { echo "độ trễ phát hành $R: CHƯA KẾT LUẬN - $1"; exit 1; }
doc() { # doc <đường dẫn>: in JSON; mã 44 = không có (404), mã 1 = lỗi khác
  local ra
  ra=$(gh api "$1" 2>&1) && { printf '%s' "$ra"; return 0; }
  case "$ra" in *"HTTP 404"*) return 44 ;; *) return 1 ;; esac
}

BR=$(doc "repos/$R" | jq -r '.default_branch // empty') || chua_ro "không đọc được repo"
[ -n "$BR" ] || chua_ro "không đọc được nhánh mặc định"
rc=0; rel=$(doc "repos/$R/releases/latest") || rc=$?
[ "$rc" = 44 ] && { echo "độ trễ phát hành $R: chưa có Release chính thức, không áp dụng"; exit 0; }
[ "$rc" = 0 ] || chua_ro "không đọc được Release mới nhất"
THE=$(jq -r '.tag_name // empty' <<<"$rel" 2>/dev/null); [ -n "$THE" ] || chua_ro "Release mới nhất không có thẻ"
the_url=$(jq -rn --arg t "$THE" '$t|@uri'); br_url=$(jq -rn --arg t "$BR" '$t|@uri')

# So sánh trả commit cũ trước, mỗi trang 100. Quá 1000 commit thì phần cũ nhất đã đủ để kết luận.
ds='[]'; trang=1; tong=0
while [ "$trang" -le 10 ]; do
  rc=0; kq=$(doc "repos/$R/compare/$the_url...$br_url?per_page=100&page=$trang") || rc=$?
  [ "$rc" = 44 ] && chua_ro "không so được thẻ $THE với $BR (thẻ đã xoá?)"
  [ "$rc" = 0 ] || chua_ro "không đọc được danh sách commit"
  tong=$(jq -r '.total_commits // 0' <<<"$kq" 2>/dev/null) || chua_ro "GitHub trả dữ liệu lạ"
  them=$(jq -c '.commits | map({sha: .sha[0:9], t: (.commit.committer.date | fromdateiso8601), m: .commit.message})' <<<"$kq" 2>/dev/null) || chua_ro "GitHub trả dữ liệu lạ"
  n=$(jq length <<<"$them")
  ds=$(printf '%s%s' "$ds" "$them" | jq -cs add)
  { [ "$n" -lt 100 ] || [ $((trang * 100)) -ge "$tong" ]; } && break
  trang=$((trang + 1))
done

# Dòng đầu quyết định loại và phạm vi; `chore(deps)`/`build(deps)` là phụ thuộc chạy cùng sản phẩm.
kq=$(jq -r --arg ngoai "$NGOAI" --argjson bay "$BAY" '
  map(. + {d: (.m | split("\n")[0])})
  | map(. + {k: ((.d | capture("^(?<l>[a-z]+)(\\((?<p>[^)]*)\\))?!?:")) // {l: "", p: null})})
  | map(select(
      ((.k.l | test("^(feat|fix|perf|security|revert)$")) and ((.k.p // "") | ascii_downcase | test("^(" + $ngoai + ")$") | not))
      or ((.k.l | test("^(chore|build)$")) and ((.k.p // "") == "deps"))))
  | map(select(((.k.p // "") == "deps" and (.d | test("phụ thuộc phát triển|requirements-dev|dev[- ]dependenc"; "i"))) | not))
  | map(. + {bm: (.k.l == "security" or (.m | test("CVE-[0-9]|GHSA-|RUSTSEC-[0-9]")) or (.d | test("bảo mật|lỗ hổng|security"; "i"))), gio: ((($bay - .t) / 3600) | floor)})
  | sort_by(.t) as $a | ($a | map(select(.bm))) as $b
  | def ten($x): ($x // {}) | "\(.sha // "") \(.d // "")";
    [($a | length), ($a[0].gio // -1), ten($a[0]), ($b | length), ($b[0].gio // -1), ten($b[0])]
  | map(tostring | gsub("[[:cntrl:]]"; " ")) | join("\u001f")' <<<"$ds" 2>/dev/null) || chua_ro "không phân loại được commit"
IFS=$'\x1f' read -r N GIO CU NB GIOB CUB <<<"$kq"

LOI=()
[ "$N" -gt 0 ] && [ "$GIO" -gt $((NGAY_TRE * 24)) ] && LOI+=("$N thay đổi người dùng thấy chưa phát hành, cũ nhất $((GIO / 24)) ngày (trần $NGAY_TRE): ${CU:0:110}")
[ "$NB" -gt 0 ] && [ "$GIOB" -gt "$GIO_TRE_BM" ] && LOI+=("$NB bản vá bảo mật chưa phát hành, cũ nhất $GIOB giờ (trần $GIO_TRE_BM): ${CUB:0:110}")
if [ "${#LOI[@]}" -eq 0 ]; then
  echo "độ trễ phát hành $R: ĐẠT - sau $THE có $tong commit, $N người dùng thấy"
  exit 0
fi

rc=0; ai=$(doc "repos/$R/contents/app-integrity.json?ref=$br_url") || rc=$?
if [ "$rc" = 0 ]; then
  bang=$(jq -r '.content // ""' <<<"$ai" | base64 -d 2>/dev/null | jq -c '.release_freeze // empty' 2>/dev/null) || bang=""
  if [ -n "$bang" ]; then
    ly=$(jq -r 'if type == "object" then (.reason // "" | tostring | gsub("[[:cntrl:]]"; " ")) else "" end' <<<"$bang")
    den=$(jq -r 'if type == "object" then (.until // "" | tostring) else "" end' <<<"$bang")
    het=0; [[ "$den" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] && het=$(date -u -d "$den 23:59:59" +%s 2>/dev/null || echo 0)
    if [ "${#ly}" -lt 15 ] || [ "$het" = 0 ]; then LOI+=("release_freeze khai sai khuôn (cần reason từ 15 ký tự, until YYYY-MM-DD) nên không có hiệu lực")
    elif [ "$het" -gt $((BAY + 91 * 86400)) ]; then LOI+=("release_freeze có hạn quá 90 ngày nên không có hiệu lực")
    elif [ "$het" -lt "$BAY" ]; then LOI+=("release_freeze đã hết hạn $den: phát hành hoặc xin chủ dự án hạn mới")
    else
      echo "độ trễ phát hành $R: ĐANG ĐÓNG BĂNG tới $den (${ly:0:120}) - $N thay đổi đang chờ"
      exit 0
    fi
  fi
elif [ "$rc" != 44 ]; then chua_ro "quá trần nhưng không đọc được app-integrity.json để biết có đóng băng không"
fi
echo "độ trễ phát hành $R: QUÁ TRẦN (sau $THE)"
printf '  - %s\n' "${LOI[@]}"
exit 4
