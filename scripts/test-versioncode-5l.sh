#!/usr/bin/env bash
#
# test-versioncode-5l.sh - kiểm thử mục 5l của check-standards.sh (Android versionCode tháng hai chữ số, KN-0034).
#
# Dựng repo con giả trong thư mục tạm với pubspec.yaml / build.gradle(.kts) rồi kiểm: mã đúng công thức
# YY*10^6 + M*10^4 + DDNN thì ĐẠT; viết `YYMDDNN` nghĩa đen ở tháng 1-9 (7 chữ số) thì TRƯỢT. Không cần mạng.
#
#   ./scripts/test-versioncode-5l.sh        # mã thoát khác 0 = có ca sai
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GATE="$HERE/check-standards.sh"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
FAILED=0

cd "$TMP" && git init -q .
mkdir -p .standards app/android/app

section5l() { { bash "$GATE" --standards-dir .standards 2>&1 || true; } | sed -n "/^5l\./,/^[0-9][a-z]*\. /p"; }

expect() {
  # $1 = tên ca, $2 = chuỗi bắt buộc có, $3 = chuỗi bắt buộc KHÔNG có (rỗng = bỏ qua)
  local out; out="$(section5l)"
  local ok=1
  grep -qF -- "$2" <<< "$out" || ok=0
  [[ -n "${3:-}" ]] && grep -qF -- "$3" <<< "$out" && ok=0
  if [[ $ok == 1 ]]; then echo "  ĐÚNG $1"; else echo "  SAI   $1"; echo "$out" | sed 's/^/      /'; FAILED=1; fi
}

echo "Kiểm thử mục 5l (Android versionCode, KN-0034)"

if [[ -n "$(section5l)" ]]; then echo "  SAI   repo không có tệp Android vẫn in mục 5l"; FAILED=1; else echo "  ĐÚNG repo không có tệp Android thì bỏ qua"; fi

printf 'name: x\nversion: 26.11.1704+26111704\n' > app/pubspec.yaml && git add -A
expect "tháng 11 đúng công thức thì ĐẠT" "ĐẠT   app/pubspec.yaml: 26.11.1704 -> 26111704" "TRƯỢT"

printf 'name: x\nversion: 27.1.0101+27010101\n' > app/pubspec.yaml
expect "tháng 1 viết tháng hai chữ số thì ĐẠT" "ĐẠT   app/pubspec.yaml: 27.1.0101 -> 27010101" "TRƯỢT"

printf 'name: x\nversion: 27.1.0101+2710101\n' > app/pubspec.yaml
expect "tháng 1 viết YYMDDNN nghĩa đen thì TRƯỢT" "TRƯỢT app/pubspec.yaml: 27.1.0101 có versionCode 2710101, phải là 27010101"

printf 'name: x\nversion: "27.2.0301-beta.1+27020301"\n' > app/pubspec.yaml
expect "bản thử có ngoặc kép vẫn đọc được" "ĐẠT   app/pubspec.yaml: 27.2.0301-beta.1 -> 27020301" "TRƯỢT"

printf 'name: x\nversion: 0.1.0+3\n' > app/pubspec.yaml
expect "khuôn cũ chưa chuyển thì không kiểm" "không có versionCode hằng" "TRƯỢT"

printf 'android {\n  defaultConfig {\n    versionCode 2730101\n    versionName "27.3.0101"\n  }\n}\n' > app/android/app/build.gradle && git add -A
expect "Gradle Groovy hằng lệch thì TRƯỢT" "TRƯỢT app/android/app/build.gradle: 27.3.0101 có versionCode 2730101, phải là 27030101"

rm app/android/app/build.gradle
printf 'android {\n  defaultConfig {\n    versionCode = 27030101\n    versionName = "27.3.0101"\n  }\n}\n' > app/android/app/build.gradle.kts && git add -A
expect "Gradle Kotlin hằng đúng thì ĐẠT" "ĐẠT   app/android/app/build.gradle.kts: 27.3.0101 -> 27030101" "TRƯỢT"

printf 'android {\n  defaultConfig {\n    versionCode = flutter.versionCode\n    versionName = flutter.versionName\n  }\n}\n' > app/android/app/build.gradle.kts
expect "Gradle lấy từ Flutter thì không kiểm Gradle" "không có versionCode hằng" "build.gradle.kts"

printf 'android {\n  defaultConfig {\n    versionCode = 27 * 1000000 + 30101\n    versionName = "27.3.0101"\n  }\n}\n' > app/android/app/build.gradle.kts
expect "Gradle versionCode là biểu thức thì bỏ qua, không báo nhầm" "không có versionCode hằng" "TRƯỢT"

printf 'android {\n  defaultConfig {\n    // versionCode 2730101 cu\n    /* versionCode 1 */\n    versionCode 27030101\n    versionName "27.3.0101"\n  }\n}\n' > app/android/app/build.gradle.kts
expect "comment Gradle không bị đọc" "ĐẠT   app/android/app/build.gradle.kts: 27.3.0101 -> 27030101" "TRƯỢT"

printf 'android {\n  productFlavors {\n    a {\n      versionCode 27030101\n      versionName "27.3.0101"\n    }\n    b {\n      versionCode 2730101\n      versionName "27.3.0101"\n    }\n  }\n}\n' > app/android/app/build.gradle.kts
expect "flavor thứ hai lệch vẫn bị bắt" "TRƯỢT app/android/app/build.gradle.kts: 27.3.0101 có versionCode 2730101"

printf 'android {\n  defaultConfig {\n    versionCode 2730101\n  }\n  productFlavors {\n    a {\n      versionName "27.3.0101"\n    }\n  }\n}\n' > app/android/app/build.gradle.kts
expect "không ghép versionName/versionCode khác khối" "không có versionCode hằng" "TRƯỢT"
rm app/android/app/build.gradle.kts

mkdir -p "ứng dụng"
printf 'name: x\nversion: 27.1.0101+2710101\n' > "ứng dụng/pubspec.yaml" && git add -A
expect "đường dẫn có dấu + khoảng trắng vẫn được kiểm" "TRƯỢT ứng dụng/pubspec.yaml: 27.1.0101 có versionCode 2710101"
rm -r "ứng dụng"

mkdir -p a b
printf 'name: x\xff\nversion: 26.11.1704+26111704\n' > a/pubspec.yaml
printf 'name: x\nversion: 27.1.0101+2710101\n' > b/pubspec.yaml && git add -A
expect "tệp không phải UTF-8 không làm bỏ sót tệp sau" "TRƯỢT b/pubspec.yaml: 27.1.0101 có versionCode 2710101"

exit "$FAILED"
