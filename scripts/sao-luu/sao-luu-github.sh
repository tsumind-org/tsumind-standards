#!/usr/bin/env bash
# sao-luu-github - lớp 1 sao lưu máy agent (ADR-0034 mục 3.5, SECURITY_BASELINE 12.12): mirror bare MỌI repo của từng chủ sở hữu
# GitHub vào ~/sao-luu/github/<owner>/<repo>.git (thư mục 700), kèm đối tượng LFS; KHÔNG prune; lỗi một repo không dừng cả lượt.
#
#   sao-luu-github                 lượt mirror (timer 6 giờ). Thoát 0 = mọi repo đạt + số mirror = số repo; 1 = có repo lỗi/thiếu
#   sao-luu-github --meta          lượt metadata (timer tuần): issues, PR, releases, rulesets (JSON) + tệp của Release mới nhất
#                                  ở repo có updater (tệp kê phiên bản/chữ ký trong Release)
#   sao-luu-github --kiem          chỉ đọc: thoát 1 nếu lượt mirror đạt gần nhất cũ hơn 26 giờ (12.12 điểm 4) hoặc lượt cuối lỗi
#   sao-luu-github --cai-dat       chép script vào ~/.local/bin + cài/bật timer systemd --user (6 giờ + tuần)
#
# Danh sách chủ sở hữu (CHỈ siêu dữ liệu, không token): $SAO_LUU_GH_CHU hoặc ~/.local/share/tsumind/sao-luu-github.tsv
#   Cột (TAB): owner  kieu(org|user)  nguon_token
#   nguon_token: gh:<nhãn>        GH_TOKEN=$(gh auth token --user <nhãn>) - không in, không ghi ra đâu
#                env:<tệp>        tệp KEY=VALUE có GH_TOKEN (token chỉ đọc tầng 3, ADR-0003), nạp bằng set -a; . <tệp>; set +a
#   Không có tệp ⇒ mặc định: tsumind-org, TsuGameLabs (org) và tsumind-tsudev (user), cùng gh:tsumind-tsudev.
#
# Bảo mật: token KHÔNG nằm trong URL, argv hay .git/config - git và git-lfs lấy qua credential helper đọc biến môi trường
# (helper chỉ chứa chuỗi '$GH_TOKEN', shell con của git tự mở rộng). Mỗi lượt kiểm lại không config mirror nào chứa token.
# Chống mất lịch sử: fetch không prune (nhánh/thẻ xoá ở GitHub vẫn còn trong mirror), gc.auto=0, reflog không hết hạn (commit
# bị force-push đè vẫn còn đối tượng). Lớp 2/3 (restic chỉ-thêm) mới là lớp chống ghi đè/xoá hẳn.
#
# Biến cho kiểm thử (scripts/sao-luu/test-sao-luu-github.sh):
#   SAO_LUU_GH_GOC=<thư mục>       gốc mirror (mặc định ~/sao-luu/github)
#   SAO_LUU_GH_DS=<tệp>            bỏ qua API: mỗi dòng `owner<TAB>repo` (danh sách repo hiện có trên GitHub)
#   SAO_LUU_GH_URL=<tiền tố>       thay https://github.com (vd. file:///tmp/x) - không cần token
set -uo pipefail
umask 077

GOC="${SAO_LUU_GH_GOC:-$HOME/sao-luu/github}"
DS_CHU="${SAO_LUU_GH_CHU:-$HOME/.local/share/tsumind/sao-luu-github.tsv}"
URL_GOC="${SAO_LUU_GH_URL:-https://github.com}"
LOG_DIR="$GOC/_log"
TRANG_THAI="$GOC/_trang-thai.tsv"   # thoi_diem  lan  ket_qua  so_repo  so_loi
HAN_GIO=26

# Credential helper đọc token từ môi trường; KHÔNG chứa giá trị. Dùng cho mọi lệnh git/git-lfs chạm mạng.
GIT_CRED=(-c credential.helper= -c 'credential.helper=!f() { test "$1" = get || exit 0; echo username=x-access-token; echo "password=${GH_TOKEN:?}"; }; f')

log() { printf '%s %s\n' "$(date '+%F %T')" "$*" | tee -a "$LOG_FILE" >&2; }

doc_chu() { # in: owner<TAB>kieu<TAB>nguon_token
  if [[ -f "$DS_CHU" ]]; then grep -vE '^[[:space:]]*(#|$)' "$DS_CHU" | grep -v $'^owner\t'
  else printf '%s\t%s\t%s\n' tsumind-org org gh:tsumind-tsudev TsuGameLabs org gh:tsumind-tsudev tsumind-tsudev user gh:tsumind-tsudev
  fi
}

nap_token() { # $1 nguon_token -> export GH_TOKEN (không in)
  unset GH_TOKEN
  [[ -n "${SAO_LUU_GH_URL:-}" ]] && { export GH_TOKEN=test-token-not-real; return 0; }
  case "$1" in
    gh:*) GH_TOKEN="$(gh auth token --user "${1#gh:}" 2>/dev/null)" || return 1 ;;
    env:*) local t="${1#env:}"; t="${t/#\~/$HOME}"; [[ -r "$t" ]] || return 1
           set -a
           # shellcheck disable=SC1090
           . "$t"
           set +a ;;
    *) return 1 ;;
  esac
  [[ -n "${GH_TOKEN:-}" ]] && export GH_TOKEN
}

liet_ke_repo() { # $1 owner $2 kieu -> tên repo, mỗi dòng một tên (GH_TOKEN đã nạp)
  if [[ -n "${SAO_LUU_GH_DS:-}" ]]; then awk -F'\t' -v o="$1" '$1==o {print $2}' "$SAO_LUU_GH_DS"; return 0; fi
  if [[ "$2" == org ]]; then gh api --paginate "orgs/$1/repos?type=all&per_page=100" --jq '.[].name'
  else gh api --paginate 'user/repos?affiliation=owner&per_page=100' --jq ".[] | select(.owner.login == \"$1\") | .name"; fi
}

co_token_trong_config() { # $1 mirror: thoát 0 nếu config/remote chứa thông tin xác thực
  grep -qiE '://[^/@[:space:]]+@|x-access-token|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_' "$1/config" 2>/dev/null
}

mirror_mot() { # $1 owner $2 repo -> 0 đạt
  local m="$GOC/$1/$2.git" url="$URL_GOC/$1/$2.git"
  if [[ ! -d "$m" ]]; then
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
  if git -C "$m" log --all -1 --format=%H -G'filter=lfs' -- '*.gitattributes' 2>/dev/null | grep -q .; then
    command -v git-lfs >/dev/null || { log "LỖI $1/$2: repo dùng LFS nhưng máy thiếu git-lfs"; return 1; }
    git -C "$m" "${GIT_CRED[@]}" lfs fetch --all origin >>"$LOG_FILE" 2>&1 || return 1
  fi
  if co_token_trong_config "$m"; then log "LỖI $1/$2: config mirror chứa thông tin xác thực - đã đặt lại URL trơn"; return 1; fi
  return 0
}

lan_mirror() {
  local tong=0 loi=0 owner kieu nguon repo
  while IFS=$'\t' read -r owner kieu nguon; do
    [[ -n "$owner" ]] || continue
    if ! nap_token "$nguon"; then log "LỖI $owner: không nạp được token từ '${nguon%%:*}:…'"; loi=$((loi + 1)); continue; fi
    local ds; if ! ds="$(liet_ke_repo "$owner" "$kieu" 2>>"$LOG_FILE")"; then log "LỖI $owner: không liệt kê được repo"; loi=$((loi + 1)); continue; fi
    mkdir -p "$GOC/$owner"
    local n=0 n_loi=0
    while IFS= read -r repo; do
      [[ -n "$repo" ]] || continue
      n=$((n + 1))
      if mirror_mot "$owner" "$repo"; then log "ĐẠT  $owner/$repo"; else log "LỖI $owner/$repo"; n_loi=$((n_loi + 1)); fi
    done <<<"$ds"
    # Đối chiếu số mirror = số repo; mirror không còn trên GitHub giữ nguyên (không prune) và được báo.
    local co
    co="$(find "$GOC/$owner" -mindepth 1 -maxdepth 1 -type d -name '*.git' | wc -l)"
    while IFS= read -r m; do
      local r; r="$(basename "$m" .git)"
      grep -qxF "$r" <<<"$ds" || log "LƯU Ý $owner/$r: không còn trên GitHub - giữ mirror"
    done < <(find "$GOC/$owner" -mindepth 1 -maxdepth 1 -type d -name '*.git')
    log "TỔNG $owner: $n repo trên GitHub, $co mirror, $n_loi lỗi"
    if (( co < n )); then log "LỖI $owner: thiếu mirror ($co < $n)"; n_loi=$((n_loi + 1)); fi
    tong=$((tong + n)); loi=$((loi + n_loi))
  done < <(doc_chu)
  unset GH_TOKEN
  local kq=DAT; (( loi == 0 )) || kq=LOI
  printf '%s\tmirror\t%s\t%s\t%s\n' "$(date +%s)" "$kq" "$tong" "$loi" >>"$TRANG_THAI"
  log "KẾT QUẢ lượt mirror: $kq ($tong repo, $loi lỗi)"
  [[ $kq == DAT ]]
}

lan_meta() {
  local loi=0 owner kieu nguon repo d
  local mau_updater='^(latest\.json|version_signed\.xml|version_utf8\.info|.*\.minisig|.*\.sig)$'
  while IFS=$'\t' read -r owner kieu nguon; do
    [[ -n "$owner" ]] || continue
    nap_token "$nguon" || { log "LỖI $owner: không nạp được token"; loi=$((loi + 1)); continue; }
    while IFS= read -r repo; do
      [[ -n "$repo" ]] || continue
      d="$GOC/_meta/$owner/$repo"; mkdir -p "$d"
      local p
      for p in "issues?state=all&per_page=100:issues" "pulls?state=all&per_page=100:pulls" "releases?per_page=100:releases" \
               "rulesets?includes_parents=true:rulesets" "issues/comments?per_page=100:issue-comments"; do
        if gh api --paginate "repos/$owner/$repo/${p%%:*}" >"$d/${p##*:}.json.tmp" 2>>"$LOG_FILE"; then
          mv "$d/${p##*:}.json.tmp" "$d/${p##*:}.json"
        else rm -f "$d/${p##*:}.json.tmp"; log "LƯU Ý $owner/$repo: không đọc được ${p##*:}"; fi
      done
      local tag
      tag="$(gh api "repos/$owner/$repo/releases/latest" --jq '.tag_name' 2>/dev/null)" || continue
      [[ -n "$tag" ]] || continue
      if gh api "repos/$owner/$repo/releases/latest" --jq '.assets[].name' 2>/dev/null | grep -qE "$mau_updater"; then
        local rd="$d/release-$tag"
        [[ -f "$rd/.xong" ]] && continue
        mkdir -p "$rd"
        if gh release download "$tag" --repo "$owner/$repo" --dir "$rd" --clobber 2>>"$LOG_FILE"; then
          (cd "$rd" && sha256sum -- * >SHA256SUMS && touch .xong); log "ĐẠT  $owner/$repo: tệp Release $tag"
        else log "LỖI $owner/$repo: tải tệp Release $tag"; loi=$((loi + 1)); fi
      fi
    done < <(liet_ke_repo "$owner" "$kieu" 2>>"$LOG_FILE")
  done < <(doc_chu)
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
}

case "${1:-}" in
  --cai-dat) cai_dat; exit $? ;;
  --kiem) kiem; exit $? ;;
  ""|--meta) ;;
  -h|--help) sed -n '2,30p' "$0"; exit 0 ;;
  *) echo "Tham số không hợp lệ: $1 (xem --help)" >&2; exit 2 ;;
esac

mkdir -p "$GOC" "$LOG_DIR"; chmod 700 "$GOC"
LOG_FILE="$LOG_DIR/$(date +%Y%m%d).log"
exec 9>"$GOC/.khoa"
flock -n 9 || { echo "Lượt khác đang chạy - bỏ qua" >&2; exit 0; }
find "$LOG_DIR" -name '*.log' -mtime +90 -delete 2>/dev/null
if [[ "${1:-}" == --meta ]]; then lan_meta; else lan_mirror; fi
