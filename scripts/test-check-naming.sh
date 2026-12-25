#!/usr/bin/env bash
# test-check-naming.sh - kiểm check-naming.sh KHÔNG fail-open (phiếu TM7X): mẫu allowlist sai cú pháp => thoát 2,
# mẫu BRE đúng vẫn miễn được, tệp mới chưa commit vẫn bị quét; tệp UTF-16 có BOM (.rc) vẫn bị quét (phiếu TM7U).
# Chạy ngoại tuyến trong repo git tạm.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
n_fail=0
bad='Tsu'' Mind'   # biến thể bị cấm (tách chuỗi để chính tệp này không vi phạm)

mk() { # $1 tên ca, $2 nội dung allowlist (rỗng = không có tệp) -> repo có lib/a.txt chứa vi phạm
  local d="$tmp/$1"; mkdir -p "$d/lib" "$d/test"
  git -C "$d" init -q
  printf '%s\n' "$bad" > "$d/lib/a.txt"; printf '%s\n' "$bad" > "$d/test/b.txt"
  [[ -n "$2" ]] && printf '%s\n' "$2" > "$d/allowlist-legacy.txt"
  git -C "$d" add -A >/dev/null; git -C "$d" -c user.name=t -c user.email=t@example.invalid commit -qm init
  echo "$d"
}
expect() { # $1 tên ca, $2 thư mục, $3 mã thoát mong đợi, $4 mẫu mong đợi trong output (grep -E)
  local rc=0 out
  out="$(cd "$2" && NAMING_STRICT=1 bash "$here/check-naming.sh" 2>&1)" || rc=$?
  if [[ $rc -eq $3 ]] && grep -qE "$4" <<<"$out"; then echo "  ĐẠT   $1"
  else echo "  TRƯỢT $1 - mã $rc (mong $3), output:"; printf '%s\n' "$out"; n_fail=$((n_fail + 1)); fi
}

expect vi-pham        "$(mk vi-pham '')"                   1 '2 dòng dùng biến thể'
expect bre-loi        "$(mk bre-loi '^lib/\(')"            2 'lỗi cú pháp'
expect kieu-ere       "$(mk kieu-ere '^(lib|test)/')"      1 'cảnh báo - mẫu'
expect bre-dung       "$(mk bre-dung '^\(lib\|test\)/')"   0 'OK'
expect mot-phan       "$(mk mot-phan '^lib/')"             1 '^test/b.txt'
d="$(mk chua-commit '^\(lib\|test\)/')"; printf '%s\n' "$bad" > "$d/moi.txt"
expect chua-commit    "$d"                                 1 '^moi.txt'

u16le() { printf '\xFF\xFE'; printf '%s\r\n' "$@" | iconv -f UTF-8 -t UTF-16LE; }   # UTF-16 LE có BOM, CRLF như .rc
u16be() { printf '\xFE\xFF'; printf '%s\r\n' "$@" | iconv -f UTF-8 -t UTF-16BE; }
d="$(mk utf16 '^\(lib\|test\)/')"
u16le '// app.rc' 'VALUE "ProductName", "'"$bad"'"' > "$d/app.rc"
git -C "$d" add app.rc; git -C "$d" -c user.name=t -c user.email=t@example.invalid commit -qm rc
expect utf16-le-bom   "$d"                                 1 '^app.rc:2:VALUE "ProductName"'
u16be '; x.ini' "$bad" > "$d/x.ini"   # chưa commit, big-endian
expect utf16-be-bom   "$d"                                 1 '^x.ini:2:'
d="$(mk utf16-mien '^\(lib\|test\)/
^app.rc:')"
u16le "$bad" > "$d/app.rc"; u16le "$bad // TMNC-EXCEPTION: thử" > "$d/ok.rc"
expect utf16-mien     "$d"                                 0 'OK'
d="$(mk utf16-hong '^\(lib\|test\)/')"
printf '\xFF\xFE\x00\xD8' > "$d/hong.rc"   # BOM + nửa cặp surrogate cụt => không chuyển mã được
expect utf16-hong     "$d"                                 2 'không chuyển mã'

# Tên cũ của sản phẩm (NAMING_OLD, phiếu HD-0009): bắt văn bản thường, không bắt giấy phép và dòng Copyright.
d="$(mk ten-cu '^\(lib\|test\)/')"
printf 'Copyright 2020 TenCu\n' > "$d/a.md"; printf 'TenCu\n' > "$d/LICENSE"; mkdir "$d/goi"; printf 'TenCu\n' > "$d/goi/NOTICE.md"
NAMING_OLD='tencu' expect ten-cu-ban-quyen "$d"            0 'OK'
printf 'Ung dung TenCu\n' > "$d/b.md"
NAMING_OLD='tencu' expect ten-cu-van-ban   "$d"            1 '^b.md:1:'
expect ten-cu-khong-bat    "$d"                            0 'OK'
NAMING_OLD='(' expect ten-cu-sai-mau       "$d"            2 'sai cú pháp'
printf '%s\n' "$bad" > "$d/LICENSE"
NAMING_OLD='tencu' expect ten-cu-khong-noi "$d"            1 '^LICENSE:1:'

# NAMING_OLD khớp chuỗi con (phiếu KN-0039): lookahead loại từ thường; naming-old.txt dùng khi không đặt biến, tệp không bị quét.
d="$(mk ten-cu-con '^\(lib\|test\)/')"
printf 'if FileExists(x) then MoveFileEx(y)\n' > "$d/c.md"
NAMING_OLD='filee' expect ten-cu-chuoi-con             "$d" 1 '^c.md:1:'
NAMING_OLD='filee(?!x|ntr|rr|dit)' expect ten-cu-lookahead "$d" 0 'OK'
printf '# tên cũ\n\n  filee(?!x|ntr|rr|dit)  \nlocalsend\n' > "$d/naming-old.txt"
expect ten-cu-tep-sach             "$d" 0 'OK'
printf 'Dung LocalSend de gui\n' > "$d/e.md"
expect ten-cu-tep-bat              "$d" 1 '^e.md:1:'
NAMING_OLD='khongco' expect ten-cu-bien-thang-tep "$d" 0 'OK'
NAMING_OLD='' expect ten-cu-bien-rong-tat-tep       "$d" 0 'CẢNH BÁO - NAMING_OLD đặt rỗng'
printf '\xEF\xBB\xBFlocalsend\r\n' > "$d/naming-old.txt"
expect ten-cu-tep-bom-crlf         "$d" 1 '^e.md:1:'
printf '# chi chu thich\n\n' > "$d/naming-old.txt"
expect ten-cu-tep-rong             "$d" 2 'không có mẫu nào'
printf 'filee(\n' > "$d/naming-old.txt"
expect ten-cu-tep-sai-mau          "$d" 2 'naming-old.txt. sai cú pháp'

# Tệp miễn trừ của cổng mã gói buộc nêu tên cũ: chỉ đúng tệp ở gốc được bỏ qua (HD-0217).
d="$(mk ma-goi-bo-qua '^\(lib\|test\)/')"
printf 'a.json :: %s  # ly do\n' "$bad" > "$d/.standards-ma-goi-bo-qua"
expect ma-goi-o-goc   "$d"                       0 'OK'
mkdir "$d/con"; cp "$d/.standards-ma-goi-bo-qua" "$d/con/"
expect ma-goi-thu-muc-con "$d"                   1 '^con/.standards-ma-goi-bo-qua:1:'

# NAMING_MAX (phiếu KN-0029): cắt bớt thì in số dòng còn lại + thống kê theo tệp; 0 = in hết; giá trị sai => thoát 2.
d="$(mk gioi-han '')"
NAMING_MAX=1 expect max-cat-bot   "$d"                       1 'còn 1 dòng không in'
NAMING_MAX=1 expect max-thong-ke  "$d"                       1 '^ +1 test/b.txt$'
NAMING_MAX=0 expect max-in-het    "$d"                       1 '^test/b.txt:1:'
expect max-mac-dinh               "$d"                       1 '^test/b.txt:1:'
NAMING_MAX=abc expect max-sai     "$d"                       2 'NAMING_MAX phải là số'
expect kieu-ong-bang  "$(mk kieu-ong-bang '^lib/a.txt:1:|')"  1 'ô bảng Markdown'

[[ $n_fail -eq 0 ]] && echo "check-naming: mọi ca đạt." || { echo "check-naming: $n_fail ca trượt." >&2; exit 1; }
