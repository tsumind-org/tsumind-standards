#!/usr/bin/env bash
# test-sao-luu-github.sh - kiểm sao-luu-github (ADR-0034 3.5, lớp 1) ngoại tuyến: remote file:// + `gh` giả trên PATH.
# Ca: mirror lần đầu, không prune (nhánh xoá ở nguồn còn, commit bị force-push đè còn đối tượng), lỗi một repo không dừng lượt,
# repo biến mất ở nguồn giữ mirror nhưng không bù số, danh sách rỗng/số org lệch/thiếu tệp chủ sở hữu ⇒ LỖI, tên repo lạ bị chặn,
# .tmp sót được dọn, repo rỗng, không thông tin xác thực trong config, helper chỉ trả token cho https://github.com, nạp env: cô lập,
# nhận diện LFS ở đỉnh nhánh, --meta (JSON hợp lệ, tệp Release updater, thẻ lạ bị chặn, lỗi đọc được tính), --kiem, khoá, tham số lạ.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
n_fail=0
ok() { echo "  ĐẠT   $1"; }
no() { echo "  TRƯỢT $1"; n_fail=$((n_fail + 1)); }
chk() { if eval "$2"; then ok "$1"; else no "$1"; fi; }

# ---- gh giả: đọc dữ liệu từ $FAKE (ds.tsv: owner<TAB>repo; org.tsv: owner<TAB>số; rel.tsv: owner/repo<TAB>thẻ<TAB>tệp,tệp; hong: endpoint lỗi)
mkdir -p "$tmp/bin" "$tmp/fake"
cat >"$tmp/bin/gh" <<'GH'
#!/usr/bin/env bash
F="$FAKE"
case "$1 $2" in
  "auth token") echo "test-token-not-real"; exit 0 ;;
  "release download") tag="$3"; shift 3; dir=.
    while (( $# )); do case "$1" in --dir) dir="$2"; shift ;; esac; shift; done
    echo "noi-dung $tag" >"$dir/latest.json"; exit 0 ;;
esac
[[ "$1" == api ]] || exit 9
shift; ep=""; jq=""
while (( $# )); do case "$1" in --paginate|--slurp) ;; --jq) jq="$2"; shift ;; *) ep="$1" ;; esac; shift; done
grep -qxF "$ep" "$F/hong" 2>/dev/null && exit 1
case "$ep" in
  orgs/*/repos*) o="${ep#orgs/}"; o="${o%%/*}"; awk -F'\t' -v o="$o" '$1==o {print $2}' "$F/ds.tsv" ;;
  user/repos*) o="$(sed -n 's/.*login == "\([^"]*\)".*/\1/p' <<<"$jq")"; awk -F'\t' -v o="$o" '$1==o {print $2}' "$F/ds.tsv" ;;
  orgs/*) o="${ep#orgs/}"; awk -F'\t' -v o="$o" '$1==o {print $2}' "$F/org.tsv" 2>/dev/null ;;
  repos/*/releases/latest) r="${ep#repos/}"; r="${r%/releases/latest}"
    line="$(awk -F'\t' -v r="$r" '$1==r' "$F/rel.tsv" 2>/dev/null)"; [[ -n "$line" ]] || exit 1
    if [[ "$jq" == .tag_name ]]; then cut -f2 <<<"$line"; else cut -f3 <<<"$line" | tr ',' '\n'; fi ;;
  repos/*) echo '[[{"id":1}]]' ;;
  *) exit 9 ;;
esac
GH
chmod +x "$tmp/bin/gh"
export PATH="$tmp/bin:$PATH" FAKE="$tmp/fake"

export SAO_LUU_GH_GOC="$tmp/mirror" SAO_LUU_GH_URL="file://$tmp/nguon" SAO_LUU_GH_CHU="$tmp/chu.tsv" \
       GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
printf 'owner\tkieu\tnguon_token\n# chú thích\nchu-a\torg\tgh:gia\nchu-b\tuser\tgh:gia\n' >"$SAO_LUU_GH_CHU"
G=(git -c user.name=t -c user.email=t@example.invalid -c init.defaultBranch=main)

tao_nguon() { # $1 owner/repo -> repo bare nguồn có main + nhánh tinh-nang + thẻ v1
  local w="$tmp/w/$1" b="$tmp/nguon/$1.git"
  mkdir -p "$w" "$(dirname "$b")"; "${G[@]}" init -q "$w"
  echo a >"$w/a"; "${G[@]}" -C "$w" add a; "${G[@]}" -C "$w" commit -qm a
  "${G[@]}" -C "$w" tag v1; "${G[@]}" -C "$w" branch tinh-nang
  git clone -q --bare "$w" "$b"
}
for r in chu-a/mot chu-a/hai chu-b/ba; do tao_nguon "$r"; done
ds() { printf '%s\n' "$@" | tr ' ' '\t' >"$FAKE/ds.tsv"; }
ds "chu-a mot" "chu-a hai" "chu-b ba"
chay() { local rc=0; bash "$here/sao-luu-github.sh" "$@" >"$tmp/out" 2>&1 || rc=$?; echo "$rc"; }

# 1. Lượt đầu
rc="$(chay)"
chk "lượt đầu thoát 0" '[[ $rc == 0 ]]'
chk "đủ 3 mirror bare" '[[ -f $SAO_LUU_GH_GOC/chu-a/mot.git/HEAD && -f $SAO_LUU_GH_GOC/chu-a/hai.git/HEAD && -f $SAO_LUU_GH_GOC/chu-b/ba.git/HEAD ]]'
chk "thư mục gốc + chủ sở hữu quyền 700" '[[ $(stat -c %a "$SAO_LUU_GH_GOC") == 700 && $(stat -c %a "$SAO_LUU_GH_GOC/chu-a") == 700 ]]'
chk "mirror có thẻ v1 và nhánh tinh-nang" 'git -C "$SAO_LUU_GH_GOC/chu-a/mot.git" rev-parse -q --verify refs/tags/v1 >/dev/null && git -C "$SAO_LUU_GH_GOC/chu-a/mot.git" rev-parse -q --verify refs/heads/tinh-nang >/dev/null'
chk "trạng thái ghi DAT" 'tail -n1 "$SAO_LUU_GH_GOC/_trang-thai.tsv" | grep -qP "\tmirror\tDAT\t3\t0$"'
chk "nguồn gh: ghi LƯU Ý token quyền rộng" 'grep -q "LƯU Ý nguồn token .gh:gia." "$tmp/out"'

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
ds "chu-a mot" "chu-a khong-ton-tai" "chu-a hai" "chu-b ba"
rm -rf "$SAO_LUU_GH_GOC/chu-a/hai.git"
rc="$(chay)"
chk "repo lỗi ⇒ thoát 1" '[[ $rc == 1 ]]'
chk "repo sau repo lỗi vẫn được mirror" '[[ -f $SAO_LUU_GH_GOC/chu-a/hai.git/HEAD ]]'
chk "log ghi LỖI đúng repo" 'grep -q "LỖI chu-a/khong-ton-tai" "$tmp/out"'
chk "không để lại thư mục tạm" '[[ ! -e $SAO_LUU_GH_GOC/chu-a/khong-ton-tai.git.tmp && ! -e $SAO_LUU_GH_GOC/chu-a/khong-ton-tai.git ]]'
chk "trạng thái ghi LOI" 'tail -n1 "$SAO_LUU_GH_GOC/_trang-thai.tsv" | grep -qP "\tmirror\tLOI\t"'

# 4. Repo biến mất ở nguồn: giữ mirror, báo LƯU Ý, không tính lỗi
ds "chu-a mot" "chu-b ba"
rc="$(chay)"
chk "repo biến mất không làm lượt lỗi" '[[ $rc == 0 ]]'
chk "mirror của repo biến mất vẫn còn" '[[ -f $SAO_LUU_GH_GOC/chu-a/hai.git/HEAD ]]'
chk "báo LƯU Ý repo biến mất" 'grep -q "LƯU Ý chu-a/hai: không còn trên GitHub" "$tmp/out"'

# 5. Mirror của repo biến mất không bù cho repo mới chưa mirror được (đếm theo từng repo)
tao_nguon chu-a/moi; mv "$tmp/nguon/chu-a/moi.git" "$tmp/nguon/chu-a/moi.git.an"
ds "chu-a mot" "chu-a moi" "chu-b ba"
rc="$(chay)"
chk "repo mới chưa mirror được ⇒ thoát 1 dù số thư mục đủ" '[[ $rc == 1 ]] && grep -q "LỖI chu-a: 1 repo chưa có mirror" "$tmp/out"'
mv "$tmp/nguon/chu-a/moi.git.an" "$tmp/nguon/chu-a/moi.git"

# 6. .tmp sót từ lượt bị dừng được dọn; repo rỗng mirror đạt
mkdir -p "$SAO_LUU_GH_GOC/chu-a/moi.git.tmp/rac"
git init -q --bare "$tmp/nguon/chu-a/rong.git"
ds "chu-a mot" "chu-a moi" "chu-a rong" "chu-b ba"
rc="$(chay)"
chk ".tmp sót được dọn, repo mirror đạt" '[[ $rc == 0 && -f $SAO_LUU_GH_GOC/chu-a/moi.git/HEAD && ! -e $SAO_LUU_GH_GOC/chu-a/moi.git.tmp ]]'
chk "repo rỗng mirror đạt" 'grep -q "ĐẠT  chu-a/rong" "$tmp/out"'

# 7. Danh sách rỗng, số repo org lệch, tên lạ, thiếu tệp chủ sở hữu ⇒ LỖI
ds "chu-a mot" "chu-a moi" "chu-a rong"
rc="$(chay)"
chk "chủ sở hữu có danh sách rỗng ⇒ thoát 1" '[[ $rc == 1 ]] && grep -q "LỖI chu-b: danh sách repo rỗng" "$tmp/out"'
ds "chu-a mot" "chu-a moi" "chu-a rong" "chu-b ba"
printf 'chu-a\t5\n' >"$FAKE/org.tsv"
rc="$(chay)"
chk "org khai nhiều repo hơn danh sách ⇒ thoát 1" '[[ $rc == 1 ]] && grep -q "liệt kê 3 repo nhưng org khai 5" "$tmp/out"'
rm -f "$FAKE/org.tsv"
ds "chu-a mot" "chu-a .." "chu-a ../../thoat" "chu-b ba"
rc="$(chay)"
chk "tên repo lạ bị chặn, không ghi ra ngoài gốc" '[[ $rc == 1 && ! -e $tmp/thoat.git && ! -e $SAO_LUU_GH_GOC/...git ]] && grep -q "tên repo không hợp lệ" "$tmp/out"'
ds "chu-a mot" "chu-a moi" "chu-a rong" "chu-b ba"
mv "$SAO_LUU_GH_CHU" "$SAO_LUU_GH_CHU.an"
rc="$(chay)"
chk "thiếu tệp chủ sở hữu ⇒ thoát 1 (không có mặc định)" '[[ $rc == 1 ]] && grep -q "thiếu danh sách chủ sở hữu" "$tmp/out"'
mv "$SAO_LUU_GH_CHU.an" "$SAO_LUU_GH_CHU"

# 8. Không thông tin xác thực trong config; URL bị chèn thông tin xác thực được đặt lại về URL trơn
git -C "$m" config remote.origin.url "https://x-access-token:test-token-not-real@example.invalid/chu-a/mot.git"
chay >/dev/null
chk "config mirror không chứa thông tin xác thực" '! grep -rqiE "x-access-token|test-token-not-real|://[^/]*@" "$SAO_LUU_GH_GOC"/*/*.git/config'

# 9. Credential helper (hành vi thật qua git credential fill) và nạp env: cô lập
# shellcheck disable=SC1091
( . "$here/sao-luu-github.sh"
  hoi() { printf 'protocol=%s\nhost=%s\npath=o/r.git\n\n' "$1" "$2" | GH_TOKEN=test-token-not-real git "${GIT_CRED[@]}" credential fill 2>/dev/null; }
  hoi https github.com >"$tmp/h1" || true
  hoi https lfs.example.invalid >"$tmp/h2" || true
  hoi http github.com >"$tmp/h3" || true
  printf 'GH_TOKEN=test-token-not-real\nGOC=/khong-duoc-doi\nBI_MAT_KHAC=test-khac-not-real\n' >"$tmp/tk.env"
  nap_token "env:$tmp/tk.env"
  printf '%s|%s|%s\n' "${GH_TOKEN:-}" "$GOC" "${BI_MAT_KHAC:-trong}" >"$tmp/nap" )
chk "helper trả token cho https://github.com" 'grep -q "^password=test-token-not-real$" "$tmp/h1"'
chk "helper KHÔNG trả token cho host khác" '! grep -q "test-token-not-real" "$tmp/h2"'
chk "helper KHÔNG trả token qua http" '! grep -q "test-token-not-real" "$tmp/h3"'
chk "nạp env: chỉ lấy GH_TOKEN, không đổi GOC, không lọt biến khác" '[[ $(cat "$tmp/nap") == "test-token-not-real|$SAO_LUU_GH_GOC|trong" ]]'

# 10. Nhận diện LFS ở đỉnh nhánh (không quét lịch sử)
tao_nguon chu-a/lfs
w="$tmp/w/chu-a/lfs"; mkdir -p "$w/con"; echo '*.bin filter=lfs diff=lfs merge=lfs -text' >"$w/con/.gitattributes"
"${G[@]}" -C "$w" checkout -q -b co-lfs; "${G[@]}" -C "$w" add con; "${G[@]}" -C "$w" commit -qm lfs
git -C "$w" push -q "$tmp/nguon/chu-a/lfs.git" co-lfs
# shellcheck disable=SC1091
chk "nhận ra filter=lfs ở nhánh phụ, thư mục con" '( . "$here/sao-luu-github.sh"; dung_lfs "$tmp/nguon/chu-a/lfs.git" )'
chk "repo không LFS không bị nhận nhầm" '! ( . "$here/sao-luu-github.sh"; dung_lfs "$tmp/nguon/chu-a/mot.git" )'

# 11. --meta
printf 'chu-a/mot\tv1.0\tlatest.json,app.exe\nchu-a/moi\tv2\tapp.zip\nchu-b/ba\t../x\tlatest.json\n' >"$FAKE/rel.tsv"
rc="$(chay --meta)"
md="$SAO_LUU_GH_GOC/_meta"; export md   # dùng trong chk (eval)
chk "--meta: thẻ lạ ⇒ thoát 1" '[[ $rc == 1 ]] && grep -q "chu-b/ba: thẻ Release không hợp lệ" "$tmp/out"'
chk "--meta: JSON hợp lệ cho issues/pulls/releases/rulesets" 'for f in issues pulls releases rulesets issue-comments; do python3 -c "import json,sys; json.load(open(sys.argv[1]))" "$md/chu-a/mot/$f.json" || exit 1; done'
chk "--meta: tải tệp Release của repo có updater + SHA256SUMS" '[[ -f $md/chu-a/mot/release-v1.0/latest.json && -f $md/chu-a/mot/release-v1.0/SHA256SUMS ]]'
chk "--meta: repo không updater không tải Release" '[[ ! -e $md/chu-a/moi/release-v2 ]]'
chk "--meta: thẻ lạ không tạo thư mục ngoài" '[[ ! -e $md/chu-b/x && ! -e $md/chu-b/ba/release-.._x ]]'
printf 'chu-a/mot\tv1.0\tlatest.json\n' >"$FAKE/rel.tsv"
printf 'repos/chu-a/rong/rulesets?includes_parents=true\n' >"$FAKE/hong"
rc="$(chay --meta)"
chk "--meta: không đọc được rulesets chỉ LƯU Ý" '[[ $rc == 0 ]] && grep -q "LƯU Ý chu-a/rong: không đọc được rulesets" "$tmp/out"'
printf 'repos/chu-a/rong/issues?state=all&per_page=100\n' >"$FAKE/hong"
rc="$(chay --meta)"
chk "--meta: không đọc được issues ⇒ LỖI" '[[ $rc == 1 ]] && grep -q "LỖI chu-a/rong: không đọc được issues" "$tmp/out"'
printf 'orgs/chu-a/repos?type=all&per_page=100\n' >"$FAKE/hong"
rc="$(chay --meta)"
chk "--meta: không liệt kê được repo ⇒ LỖI" '[[ $rc == 1 ]] && grep -q "LỖI chu-a: không liệt kê được repo" "$tmp/out"'
rm -f "$FAKE/hong"

# 12. --kiem
chay >/dev/null
rc="$(chay --kiem)"
chk "--kiem đạt khi lượt đạt mới" '[[ $rc == 0 ]] && grep -q "^ĐẠT" "$tmp/out"'
printf '%s\tmirror\tDAT\t2\t0\n' "$(( $(date +%s) - 27 * 3600 ))" >"$SAO_LUU_GH_GOC/_trang-thai.tsv"
rc="$(chay --kiem)"
chk "--kiem lỗi khi trượt quá 26 giờ" '[[ $rc == 1 ]] && grep -q "26" "$tmp/out"'
printf '%s\tmirror\tDAT\t2\t0\n%s\tmirror\tLOI\t2\t1\n' "$(date +%s)" "$(date +%s)" >"$SAO_LUU_GH_GOC/_trang-thai.tsv"
rc="$(chay --kiem)"
chk "--kiem lỗi khi lượt cuối có lỗi" '[[ $rc == 1 ]]'

# 13. Khoá chống chạy chồng; tham số lạ
exec 8>"$SAO_LUU_GH_GOC/.khoa"; flock 8
rc="$(chay)"
chk "lượt chồng bị bỏ qua, thoát 0" '[[ $rc == 0 ]] && grep -q "bỏ qua" "$tmp/out"'
flock -u 8; exec 8>&-
rc="$(chay --khong-co)"
chk "tham số lạ thoát 2" '[[ $rc == 2 ]]'

if (( n_fail )); then echo "test-sao-luu-github: $n_fail ca TRƯỢT"; exit 1; fi
echo "test-sao-luu-github: mọi ca đạt"
