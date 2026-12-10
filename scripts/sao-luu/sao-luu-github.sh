#!/usr/bin/env bash
# sao-luu-github - lớp 1 sao lưu máy agent (ADR-0034 mục 3.5, SECURITY_BASELINE 12.12): mirror bare MỌI repo của từng chủ sở hữu
# GitHub vào ~/sao-luu/github/<owner>/<repo>.git (thư mục 700), kèm đối tượng LFS; KHÔNG prune; lỗi một repo không dừng cả lượt.
#
#   sao-luu-github                 lượt mirror (timer 6 giờ). Thoát 0 = mọi repo trên GitHub đều có mirror cập nhật; 1 = có lỗi/thiếu
#   sao-luu-github --meta          lượt metadata (timer tuần): issues, PR, releases, rulesets, issue comments (JSON) + tệp của Release
#                                  mới nhất ở repo có updater (Release có tệp kê phiên bản/chữ ký)
#   sao-luu-github --kiem          chỉ đọc: thoát 1 nếu lượt mirror đạt gần nhất cũ hơn 26 giờ (12.12 điểm 4) hoặc lượt cuối lỗi
#   sao-luu-github --cai-dat       chép script vào ~/.local/bin + cài/bật timer systemd --user (6 giờ + tuần)
#
# Danh sách chủ sở hữu (CHỈ siêu dữ liệu, không token), BẮT BUỘC - thiếu thì lượt LỖI (không có mặc định):
#   $SAO_LUU_GH_CHU hoặc ~/.local/share/tsumind/sao-luu-github.tsv. Cột (TAB): owner  kieu(org|user)  nguon_token
#   nguon_token: env:<tệp>  tệp KEY=VALUE có GH_TOKEN = fine-grained PAT CHỈ ĐỌC của chủ sở hữu đó (Contents, Metadata, Issues,
#                           Pull requests, Administration: Read; ADR-0003 tầng 3, ADR-0034 3.5). Nạp trong subshell: chỉ lấy GH_TOKEN,
#                           biến khác trong tệp không lọt vào script.
#                gh:<nhãn>  GH_TOKEN=$(gh auth token --user <nhãn>) - token đăng nhập gh (quyền rộng): CHỈ dùng tạm khi chưa có PAT
#                           chỉ đọc; mỗi lượt ghi LƯU Ý.
#
# Bảo mật: token KHÔNG nằm trong URL, argv hay .git/config - git và git-lfs lấy qua credential helper đọc biến môi trường (helper
# chỉ chứa chuỗi '${GH_TOKEN}'); helper CHỈ trả token cho https://github.com (LFS/submodule/chuyển hướng sang host khác không nhận
# token). Mỗi lượt kiểm lại không config mirror nào chứa thông tin xác thực. Tên owner/repo/thẻ từ API được kiểm khuôn trước khi
# thành đường dẫn.
# Chống mất lịch sử: fetch không prune (nhánh/thẻ xoá ở GitHub vẫn còn trong mirror), gc.auto=0, reflog không hết hạn (commit bị
# force-push đè vẫn còn đối tượng). Lớp 2/3 (restic chỉ-thêm) mới là lớp chống ghi đè/xoá hẳn.
#
# Biến cho kiểm thử (scripts/sao-luu/test-sao-luu-github.sh; script cũng `source` được để gọi hàm lẻ):
#   SAO_LUU_GH_GOC=<thư mục>       gốc mirror (mặc định ~/sao-luu/github)
#   SAO_LUU_GH_URL=<tiền tố>       thay https://github.com (vd. file:///tmp/x)
set -uo pipefail
umask 077

GOC="${SAO_LUU_GH_GOC:-$HOME/sao-luu/github}"
DS_CHU="${SAO_LUU_GH_CHU:-$HOME/.local/share/tsumind/sao-luu-github.tsv}"
URL_GOC="${SAO_LUU_GH_URL:-https://github.com}"
LOG_DIR="$GOC/_log"
LOG_FILE="${LOG_FILE:-/dev/null}"
TRANG_THAI="$GOC/_trang-thai.tsv"   # thoi_diem  lan  ket_qua  so_repo  so_loi
HAN_GIO=26
TEN_HOP_LE='^[A-Za-z0-9._-]+$'
export GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never

# Credential helper: KHÔNG chứa giá trị; chỉ trả token khi git hỏi cho https://github.com.
HELPER='!f() { test "$1" = get || exit 0; p=; h=; while IFS== read -r k v; do test -n "$k" || break; case "$k" in protocol) p=$v;; host) h=$v;; esac; done; test "$p" = https && test "$h" = github.com || exit 0; echo username=x-access-token; echo "password=${GH_TOKEN:?}"; }; f'
GIT_CRED=(-c credential.helper= -c "credential.helper=$HELPER")

log() { printf '%s %s\n' "$(date '+%F %T')" "$*" | tee -a "$LOG_FILE" >&2; }

ten_hop_le() { [[ "$1" =~ $TEN_HOP_LE && "$1" != . && "$1" != .. ]]; }

doc_chu() { # in: owner<TAB>kieu<TAB>nguon_token; thoát 1 nếu thiếu tệp
  [[ -f "$DS_CHU" ]] || return 1
  grep -vE '^[[:space:]]*(#|$)' "$DS_CHU" | grep -v $'^owner\t'
  return 0
}

nap_token() { # $1 nguon_token -> export GH_TOKEN (không in)
  unset GH_TOKEN
  case "$1" in
    gh:*) GH_TOKEN="$(gh auth token --user "${1#gh:}" 2>/dev/null)" || return 1
          log "LƯU Ý nguồn token '$1' là token đăng nhập gh (quyền rộng) - trái ADR-0034 3.5, thay bằng env:<PAT chỉ đọc>" ;;
    env:*) local t="${1#env:}"; t="${t/#\~/$HOME}"; [[ -r "$t" ]] || return 1
           # Subshell: chỉ GH_TOKEN đi ra; GOC/PATH/bí mật khác trong tệp không ảnh hưởng script.
           # shellcheck disable=SC1090
           GH_TOKEN="$(unset GH_TOKEN; set -a; . "$t" >/dev/null 2>&1; printf '%s' "${GH_TOKEN:-}")" ;;
    *) return 1 ;;
  esac
  [[ -n "${GH_TOKEN:-}" ]] || return 1
  export GH_TOKEN
}

liet_ke_repo() { # $1 owner $2 kieu -> tên repo, mỗi dòng một tên (GH_TOKEN đã nạp)
  if [[ "$2" == org ]]; then gh api --paginate "orgs/$1/repos?type=all&per_page=100" --jq '.[].name'
  else gh api --paginate 'user/repos?affiliation=owner&per_page=100' --jq ".[] | select(.owner.login == \"$1\") | .name"; fi
}

so_repo_org() { # $1 org -> public_repos + total_private_repos, rỗng nếu token không đọc được số private
  gh api "orgs/$1" --jq 'if .total_private_repos == null then "" else (.public_repos + .total_private_repos | tostring) end' 2>/dev/null
}

co_token_trong_config() { # $1 mirror: thoát 0 nếu config chứa thông tin xác thực
  grep -qiE '://[^/@[:space:]]+@|x-access-token|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_' "$1/config" 2>/dev/null
}

dung_lfs() { # $1 mirror: thoát 0 nếu đỉnh nhánh/thẻ nào có .gitattributes khai filter=lfs
  # Đánh đổi: chỉ xét đỉnh nhánh/thẻ (không quét cả lịch sử mỗi 6 giờ) - repo chỉ dùng LFS ở commit cũ đã bỏ khỏi mọi đỉnh thì không
  # tải đối tượng LFS cũ. Lỗi git grep (khác 0/1) ⇒ coi như có LFS để vẫn thử tải (an toàn hơn bỏ sót).
  local o rc
  while IFS= read -r o; do
    rc=0; git -C "$1" grep -q 'filter=lfs' "$o" -- '.gitattributes' '*/.gitattributes' 2>/dev/null || rc=$?
    (( rc == 1 )) || return 0
  done < <(git -C "$1" for-each-ref --format='%(objectname)' refs/heads refs/tags | sort -u)
  return 1
}

mirror_mot() { # $1 owner $2 repo -> 0 đạt
  local m="$GOC/$1/$2.git" url="$URL_GOC/$1/$2.git"
  if [[ ! -d "$m" ]]; then
    rm -rf "$m.tmp"   # sót từ lượt bị dừng giữa chừng
    git "${GIT_CRED[@]}" clone --quiet --mirror "$url" "$m.tmp" 2>>"$LOG_FILE" || { rm -rf "$m.tmp"; return 1; }
    mv "$m.tmp" "$m"
  fi
  git -C "$m" config remote.origin.url "$url"          # luôn URL trơn
  git -C "$m" config remote.origin.prune false
  git -C "$m" config fetch.prune false
  git -C "$m" config fetch.pruneTags false
  git -C "$m" config gc.auto 0
  git -C "$m" config gc.pruneExpire never
  git -C "$m" config gc.reflogExpire never
  git -C "$m" config gc.reflogExpireUnreachable never
  git -C "$m" config core.logAllRefUpdates always
  git -C "$m" "${GIT_CRED[@]}" fetch --quiet --no-prune origin '+refs/*:refs/*' 2>>"$LOG_FILE" || return 1
  if dung_lfs "$m"; then
    command -v git-lfs >/dev/null || { log "LỖI $1/$2: repo dùng LFS nhưng máy thiếu git-lfs"; return 1; }
    git -C "$m" "${GIT_CRED[@]}" lfs fetch --all origin >>"$LOG_FILE" 2>&1 || return 1
  fi
  if co_token_trong_config "$m"; then log "LỖI $1/$2: config mirror chứa thông tin xác thực"; return 1; fi
  return 0
}

lan_mirror() {
  local tong=0 loi=0 owner kieu nguon repo ds ds_chu
  if ! ds_chu="$(doc_chu)"; then log "LỖI thiếu danh sách chủ sở hữu $DS_CHU"; loi=1; fi
  while IFS=$'\t' read -r owner kieu nguon; do
    [[ -n "$owner" ]] || continue
    if ! ten_hop_le "$owner"; then log "LỖI tên chủ sở hữu không hợp lệ"; loi=$((loi + 1)); continue; fi
    if ! nap_token "$nguon"; then log "LỖI $owner: không nạp được token từ '${nguon%%:*}:…'"; loi=$((loi + 1)); continue; fi
    if ! ds="$(liet_ke_repo "$owner" "$kieu" 2>>"$LOG_FILE")"; then log "LỖI $owner: không liệt kê được repo"; loi=$((loi + 1)); continue; fi
    mkdir -p "$GOC/$owner"
    local n=0 n_loi=0 thieu=0
    while IFS= read -r repo; do
      [[ -n "$repo" ]] || continue
      n=$((n + 1))
      if ! ten_hop_le "$repo"; then log "LỖI $owner: tên repo không hợp lệ - bỏ qua"; n_loi=$((n_loi + 1)); continue; fi
      if mirror_mot "$owner" "$repo"; then log "ĐẠT  $owner/$repo"; else log "LỖI $owner/$repo"; n_loi=$((n_loi + 1)); fi
      [[ -f "$GOC/$owner/$repo.git/HEAD" ]] || thieu=$((thieu + 1))
    done <<<"$ds"
    if (( n == 0 )); then log "LỖI $owner: danh sách repo rỗng (token thiếu quyền?)"; n_loi=$((n_loi + 1)); fi
    if [[ "$kieu" == org ]]; then
      local mong; mong="$(so_repo_org "$owner")"
      if [[ -z "$mong" ]]; then log "LƯU Ý $owner: không đối chiếu được số repo private (token không đọc được total_private_repos)"
      elif [[ "$mong" != "$n" ]]; then log "LỖI $owner: liệt kê $n repo nhưng org khai $mong"; n_loi=$((n_loi + 1)); fi
    fi
    # Mirror không còn trên GitHub giữ nguyên (không prune) và được báo; KHÔNG bù vào số mirror của repo đang có.
    while IFS= read -r m; do
      local r; r="$(basename "$m" .git)"
      grep -qxF "$r" <<<"$ds" || log "LƯU Ý $owner/$r: không còn trên GitHub - giữ mirror"
    done < <(find "$GOC/$owner" -mindepth 1 -maxdepth 1 -type d -name '*.git')
    log "TỔNG $owner: $n repo trên GitHub, $((n - thieu)) có mirror, $n_loi lỗi"
    (( thieu == 0 )) || log "LỖI $owner: $thieu repo chưa có mirror"
    tong=$((tong + n)); loi=$((loi + n_loi))
  done <<<"${ds_chu:-}"
  unset GH_TOKEN
  local kq=DAT; (( loi == 0 )) || kq=LOI
  printf '%s\tmirror\t%s\t%s\t%s\n' "$(date +%s)" "$kq" "$tong" "$loi" >>"$TRANG_THAI"
  log "KẾT QUẢ lượt mirror: $kq ($tong repo, $loi lỗi)"
  [[ $kq == DAT ]]
}

lan_meta() {
  local loi=0 owner kieu nguon repo d ds ds_chu
  local mau_updater='^(latest\.json|version_signed\.xml|version_utf8\.info|.*\.minisig|.*\.sig)$'
  if ! ds_chu="$(doc_chu)"; then log "LỖI thiếu danh sách chủ sở hữu $DS_CHU"; loi=1; fi
  while IFS=$'\t' read -r owner kieu nguon; do
    [[ -n "$owner" ]] || continue
    ten_hop_le "$owner" || { log "LỖI tên chủ sở hữu không hợp lệ"; loi=$((loi + 1)); continue; }
    nap_token "$nguon" || { log "LỖI $owner: không nạp được token"; loi=$((loi + 1)); continue; }
    if ! ds="$(liet_ke_repo "$owner" "$kieu" 2>>"$LOG_FILE")" || [[ -z "$ds" ]]; then
      log "LỖI $owner: không liệt kê được repo"; loi=$((loi + 1)); continue
    fi
    while IFS= read -r repo; do
      [[ -n "$repo" ]] || continue
      ten_hop_le "$repo" || { log "LỖI $owner: tên repo không hợp lệ - bỏ qua"; loi=$((loi + 1)); continue; }
      d="$GOC/_meta/$owner/$repo"; mkdir -p "$d"
      local p ten
      for p in "issues?state=all&per_page=100:issues" "pulls?state=all&per_page=100:pulls" "releases?per_page=100:releases" \
               "issues/comments?per_page=100:issue-comments" "rulesets?includes_parents=true:rulesets"; do
        ten="${p##*:}"
        if gh api --paginate --slurp "repos/$owner/$repo/${p%%:*}" >"$d/$ten.json.tmp" 2>>"$LOG_FILE"; then
          mv "$d/$ten.json.tmp" "$d/$ten.json"
        else
          rm -f "$d/$ten.json.tmp"
          # Repo Private trên gói Free không có ruleset (ADR-0006): chỉ LƯU Ý.
          if [[ $ten == rulesets ]]; then log "LƯU Ý $owner/$repo: không đọc được rulesets"
          else log "LỖI $owner/$repo: không đọc được $ten"; loi=$((loi + 1)); fi
        fi
      done
      local tag
      tag="$(gh api "repos/$owner/$repo/releases/latest" --jq '.tag_name' 2>/dev/null)" || continue
      [[ -n "$tag" ]] || continue
      if [[ "$tag" == -* || "$tag" == *..* || ! "$tag" =~ ^[A-Za-z0-9._/+-]+$ ]]; then
        log "LỖI $owner/$repo: thẻ Release không hợp lệ - bỏ qua"; loi=$((loi + 1)); continue
      fi
      if gh api "repos/$owner/$repo/releases/latest" --jq '.assets[].name' 2>/dev/null | grep -qE "$mau_updater"; then
        local rd="$d/release-${tag//\//_}"
        [[ -f "$rd/.xong" ]] && continue
        mkdir -p "$rd"
        if gh release download "$tag" --repo "$owner/$repo" --dir "$rd" --clobber 2>>"$LOG_FILE"; then
          (cd "$rd" && sha256sum -- * >SHA256SUMS && touch .xong); log "ĐẠT  $owner/$repo: tệp Release $tag"
        else log "LỖI $owner/$repo: tải tệp Release $tag"; loi=$((loi + 1)); fi
      fi
    done <<<"$ds"
  done <<<"${ds_chu:-}"
  unset GH_TOKEN
  local kq=DAT; (( loi == 0 )) || kq=LOI
  printf '%s\tmeta\t%s\t-\t%s\n' "$(date +%s)" "$kq" "$loi" >>"$TRANG_THAI"
  log "KẾT QUẢ lượt meta: $kq ($loi lỗi)"
  [[ $kq == DAT ]]
}

kiem() {
  [[ -f "$TRANG_THAI" ]] || { echo "LỖI: chưa có lượt mirror nào ($TRANG_THAI)"; return 1; }
  local cuoi dat_cuoi
  cuoi="$(awk -F'\t' '$2=="mirror"' "$TRANG_THAI" | tail -n1)"
  dat_cuoi="$(awk -F'\t' '$2=="mirror" && $3=="DAT" {t=$1} END {print t+0}' "$TRANG_THAI")"
  local tuoi=$(( ( $(date +%s) - dat_cuoi ) / 3600 ))
  if (( dat_cuoi == 0 || tuoi > HAN_GIO )); then echo "LỖI: lượt mirror đạt gần nhất cách ${tuoi} giờ (> ${HAN_GIO}) - báo chủ dự án"; return 1; fi
  [[ "$(cut -f3 <<<"$cuoi")" == DAT ]] || { echo "LỖI: lượt mirror cuối có lỗi - xem $LOG_DIR"; return 1; }
  echo "ĐẠT: lượt mirror đạt cách ${tuoi} giờ"
}

cai_dat() {
  local nguon; nguon="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  install -D -m 700 "$nguon/sao-luu-github.sh" "$HOME/.local/bin/sao-luu-github"
  install -d -m 700 "$HOME/.config/systemd/user"
  install -m 600 "$nguon/systemd/"tsumind-saoluu-github*.{service,timer} "$HOME/.config/systemd/user/"
  systemctl --user daemon-reload
  systemctl --user enable --now tsumind-saoluu-github.timer tsumind-saoluu-github-meta.timer
  systemctl --user list-timers 'tsumind-saoluu-github*' --no-pager
  [[ -f "$DS_CHU" ]] || echo "LƯU Ý: chưa có $DS_CHU - lượt sẽ LỖI tới khi tạo (xem đầu script)"
}

# Được `source` (kiểm thử hàm lẻ) thì dừng ở đây.
[[ "${BASH_SOURCE[0]}" == "$0" ]] || return 0

case "${1:-}" in
  --cai-dat) cai_dat; exit $? ;;
  --kiem) kiem; exit $? ;;
  ""|--meta) ;;
  -h|--help) sed -n '2,32p' "$0"; exit 0 ;;
  *) echo "Tham số không hợp lệ: $1 (xem --help)" >&2; exit 2 ;;
esac

mkdir -p "$GOC" "$LOG_DIR"; chmod 700 "$GOC"
LOG_FILE="$LOG_DIR/$(date +%Y%m%d).log"
exec 9>"$GOC/.khoa"
flock -n 9 || { echo "Lượt khác đang chạy - bỏ qua" >&2; exit 0; }
find "$LOG_DIR" -name '*.log' -mtime +90 -delete 2>/dev/null
if [[ "${1:-}" == --meta ]]; then lan_meta; else lan_mirror; fi
