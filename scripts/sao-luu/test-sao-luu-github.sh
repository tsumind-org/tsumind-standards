#!/usr/bin/env bash
# test-sao-luu-github.sh - kiểm sao-luu-github (ADR-0034 3.5, lớp 1) ngoại tuyến bằng remote file://: mirror lần đầu, không prune
# (nhánh xoá ở nguồn vẫn còn, commit bị force-push đè vẫn còn đối tượng), lỗi một repo không dừng cả lượt, số mirror = số repo,
# repo biến mất ở nguồn giữ mirror, không thông tin xác thực trong config, quyền 700, --kiem (26 giờ), khoá chống chạy chồng.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
n_fail=0
ok() { echo "  ĐẠT   $1"; }
no() { echo "  TRƯỢT $1"; n_fail=$((n_fail + 1)); }
chk() { if eval "$2"; then ok "$1"; else no "$1"; fi; }

export SAO_LUU_GH_GOC="$tmp/mirror" SAO_LUU_GH_URL="file://$tmp/nguon" SAO_LUU_GH_DS="$tmp/ds.tsv" \
       SAO_LUU_GH_CHU="$tmp/chu.tsv" GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
printf 'owner\tkieu\tnguon_token\n# chú thích\nchu-a\torg\tgh:khong-dung\nchu-b\tuser\tgh:khong-dung\n' >"$SAO_LUU_GH_CHU"
G=(git -c user.name=t -c user.email=t@example.invalid -c init.defaultBranch=main)

tao_nguon() { # $1 owner/repo -> repo bare nguồn có main + nhánh tinh-nang + thẻ v1
  local w="$tmp/w/$1" b="$tmp/nguon/$1.git"
  mkdir -p "$w" "$(dirname "$b")"; "${G[@]}" init -q "$w"
  echo a >"$w/a"; "${G[@]}" -C "$w" add a; "${G[@]}" -C "$w" commit -qm a
  "${G[@]}" -C "$w" tag v1; "${G[@]}" -C "$w" branch tinh-nang
  git clone -q --bare "$w" "$b"
}
for r in chu-a/mot chu-a/hai chu-b/ba; do tao_nguon "$r"; done
printf 'chu-a\tmot\nchu-a\thai\nchu-b\tba\n' >"$SAO_LUU_GH_DS"
chay() { local rc=0; bash "$here/sao-luu-github.sh" "$@" >"$tmp/out" 2>&1 || rc=$?; echo "$rc"; }

# 1. Lượt đầu
rc="$(chay)"
chk "lượt đầu thoát 0" '[[ $rc == 0 ]]'
chk "đủ 3 mirror bare" '[[ -f $SAO_LUU_GH_GOC/chu-a/mot.git/HEAD && -f $SAO_LUU_GH_GOC/chu-a/hai.git/HEAD && -f $SAO_LUU_GH_GOC/chu-b/ba.git/HEAD ]]'
chk "thư mục gốc quyền 700" '[[ $(stat -c %a "$SAO_LUU_GH_GOC") == 700 ]]'
chk "thư mục chủ sở hữu quyền 700" '[[ $(stat -c %a "$SAO_LUU_GH_GOC/chu-a") == 700 ]]'
chk "mirror có thẻ v1 và nhánh tinh-nang" 'git -C "$SAO_LUU_GH_GOC/chu-a/mot.git" rev-parse -q --verify refs/tags/v1 >/dev/null && git -C "$SAO_LUU_GH_GOC/chu-a/mot.git" rev-parse -q --verify refs/heads/tinh-nang >/dev/null'
chk "trạng thái ghi DAT" 'tail -n1 "$SAO_LUU_GH_GOC/_trang-thai.tsv" | grep -qP "\tmirror\tDAT\t3\t0$"'

# 2. Nguồn xoá nhánh + force-push đè main
cu="$(git -C "$tmp/nguon/chu-a/mot.git" rev-parse main)"; export cu   # dùng trong chk (eval)
w="$tmp/w/chu-a/mot"; echo b >"$w/b"; "${G[@]}" -C "$w" add b; "${G[@]}" -C "$w" commit -q --amend -m doi
git -C "$w" push -q --force "$tmp/nguon/chu-a/mot.git" main
git -C "$tmp/nguon/chu-a/mot.git" branch -q -D tinh-nang
rc="$(chay)"
m="$SAO_LUU_GH_GOC/chu-a/mot.git"
chk "lượt hai thoát 0" '[[ $rc == 0 ]]'
chk "main mirror theo nguồn mới" '[[ $(git -C "$m" rev-parse main) == $(git -C "$tmp/nguon/chu-a/mot.git" rev-parse main) ]]'
chk "nhánh xoá ở nguồn vẫn còn (không prune)" 'git -C "$m" rev-parse -q --verify refs/heads/tinh-nang >/dev/null'
chk "commit bị force-push đè vẫn còn đối tượng" 'git -C "$m" cat-file -e "$cu^{commit}"'
chk "reflog giữ main cũ" 'git -C "$m" reflog show main 2>/dev/null | grep -q .'
chk "gc.auto=0 và pruneExpire=never" '[[ $(git -C "$m" config gc.auto) == 0 && $(git -C "$m" config gc.pruneExpire) == never ]]'

# 3. Một repo lỗi không dừng cả lượt; repo sau nó vẫn đạt
printf 'chu-a\tmot\nchu-a\tkhong-ton-tai\nchu-a\thai\nchu-b\tba\n' >"$SAO_LUU_GH_DS"
rm -rf "$SAO_LUU_GH_GOC/chu-a/hai.git"
rc="$(chay)"
chk "repo lỗi ⇒ thoát 1" '[[ $rc == 1 ]]'
chk "repo sau repo lỗi vẫn được mirror" '[[ -f $SAO_LUU_GH_GOC/chu-a/hai.git/HEAD ]]'
chk "log ghi LỖI đúng repo" 'grep -q "LỖI chu-a/khong-ton-tai" "$tmp/out"'
chk "không để lại thư mục tạm" '[[ ! -e $SAO_LUU_GH_GOC/chu-a/khong-ton-tai.git.tmp && ! -e $SAO_LUU_GH_GOC/chu-a/khong-ton-tai.git ]]'
chk "trạng thái ghi LOI" 'tail -n1 "$SAO_LUU_GH_GOC/_trang-thai.tsv" | grep -qP "\tmirror\tLOI\t"'

# 4. Repo biến mất ở nguồn: giữ mirror, báo LƯU Ý, không tính lỗi
printf 'chu-a\tmot\nchu-b\tba\n' >"$SAO_LUU_GH_DS"
rc="$(chay)"
chk "repo biến mất không làm lượt lỗi" '[[ $rc == 0 ]]'
chk "mirror của repo biến mất vẫn còn" '[[ -f $SAO_LUU_GH_GOC/chu-a/hai.git/HEAD ]]'
chk "báo LƯU Ý repo biến mất" 'grep -q "LƯU Ý chu-a/hai: không còn trên GitHub" "$tmp/out"'

# 5. Không thông tin xác thực trong config; URL bị chèn thông tin xác thực được đặt lại về URL trơn
git -C "$m" config remote.origin.url "https://x-access-token:test-token-not-real@example.invalid/chu-a/mot.git"
chay >/dev/null
chk "config mirror không chứa thông tin xác thực" '! grep -rqiE "x-access-token|test-token-not-real|://[^/]*@" "$SAO_LUU_GH_GOC"/*/*.git/config'
chk "helper chỉ chứa tên biến, không giá trị" 'grep -q "password=\${GH_TOKEN:?}" "$here/sao-luu-github.sh"'

# 6. --kiem
rc="$(chay --kiem)"
chk "--kiem đạt khi lượt đạt mới" '[[ $rc == 0 ]] && grep -q "^ĐẠT" "$tmp/out"'
printf '%s\tmirror\tDAT\t2\t0\n' "$(( $(date +%s) - 27 * 3600 ))" >"$SAO_LUU_GH_GOC/_trang-thai.tsv"
rc="$(chay --kiem)"
chk "--kiem lỗi khi trượt quá 26 giờ" '[[ $rc == 1 ]] && grep -q "26" "$tmp/out"'
printf '%s\tmirror\tDAT\t2\t0\n%s\tmirror\tLOI\t2\t1\n' "$(date +%s)" "$(date +%s)" >"$SAO_LUU_GH_GOC/_trang-thai.tsv"
rc="$(chay --kiem)"
chk "--kiem lỗi khi lượt cuối có lỗi" '[[ $rc == 1 ]]'

# 7. Khoá chống chạy chồng
exec 8>"$SAO_LUU_GH_GOC/.khoa"; flock 8
rc="$(chay)"
chk "lượt chồng bị bỏ qua, thoát 0" '[[ $rc == 0 ]] && grep -q "bỏ qua" "$tmp/out"'
flock -u 8; exec 8>&-

# 8. Tham số lạ
rc="$(chay --khong-co)"
chk "tham số lạ thoát 2" '[[ $rc == 2 ]]'

if (( n_fail )); then echo "test-sao-luu-github: $n_fail ca TRƯỢT"; exit 1; fi
echo "test-sao-luu-github: mọi ca đạt"
