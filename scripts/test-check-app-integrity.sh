#!/usr/bin/env bash
#
# test-check-app-integrity.sh - kiểm thử mục 5e của check-standards.sh (CN1: cổng phát hành, app-integrity.json).
#
# Dựng repo giả trong thư mục tạm, chạy cổng qua từng ca. Không cần mạng.
#
#   ./scripts/test-check-app-integrity.sh        # mã thoát khác 0 = có ca sai
set -euo pipefail

GATE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/check-standards.sh"
STD="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
FAILED=0

cd "$TMP" && git init -q .
# Ghim ngày trước hạn 23/12/2026 để ca LƯU Ý không tự đỏ theo lịch; ca sau hạn đặt STANDARDS_TODAY riêng.
section5e() { { STANDARDS_TEST=1 STANDARDS_TODAY="${STANDARDS_TODAY:-20261209}" bash "$GATE" --standards-dir "$STD" 2>&1 || true; } | awk '/^5e\./{f=1;print;next} f&&/^[0-9]+[a-z]?\. /{exit} f'; }

expect() {
  # $1 = tên ca, $2 = "dat" | "luu-y", $3 = chuỗi bắt buộc có trong đầu ra (rỗng = bỏ qua)
  local out ok=1; out="$(section5e)"
  grep -q '^5e\.' <<< "$out" || ok=0
  if [[ "$2" == dat ]]; then grep -q 'ĐẠT' <<< "$out" || ok=0; grep -q 'LƯU Ý' <<< "$out" && ok=0; fi
  if [[ "$2" == luu-y ]]; then grep -q 'LƯU Ý' <<< "$out" || ok=0; fi
  grep -q 'TRƯỢT' <<< "$out" && ok=0
  if [[ -n "${3:-}" ]] && ! grep -qF -- "$3" <<< "$out"; then ok=0; fi
  if [[ $ok == 1 ]]; then echo "  ĐÚNG $1"; else echo "  SAI   $1"; echo "$out" | sed 's/^/      /'; FAILED=1; fi
}

expect "không có workflow phát hành" dat

mkdir -p .github/workflows
printf 'on: push\njobs:\n  r:\n    runs-on: ubuntu-latest\n    steps:\n      - run: .standards/scripts/check-install-update.sh\n      - run: python3 -I .standards/scripts/nang-ban-ke.py --kiem-da-noi --version 1\n      - run: gh release create v1\n' > .github/workflows/release.yml
expect "có workflow phát hành, thiếu app-integrity.json" luu-y "thiếu app-integrity.json"

mkdir -p tests && : > tests/update_gate_test.dart
cp "$STD/templates/versions-raise/kenh-phat-hanh.yml" .github/workflows/kenh-phat-hanh.yml
mkdir -p assets/icon-update && : > tests/update_badge_test.dart
printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows","linux"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"since":"26.12.0101","test":"tests/update_gate_test.dart","silent_test":"tests/update_gate_test.dart","badge":{"icons":"assets/icon-update","test":"tests/update_badge_test.dart"}},"legacy_mechanism":null,"version_raise":{"environment":"versions","workflow":".github/workflows/kenh-phat-hanh.yml"},"install_scope":"per-user","silent_update":true}\n' > app-integrity.json
expect "app-integrity.json hợp lệ" dat

printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","badge":{"na":"CLI thuần, in dòng cảnh báo"}},"version_raise":{"environment":"versions","workflow":".github/workflows/kenh-phat-hanh.yml"},"install_scope":"per-user","silent_update":{"na":"CLI qua Scoop, in lệnh scoop update"}}\n' > app-integrity.json
expect "badge.na (sản phẩm không giao diện)" dat

# HD-0211: luật F (workflow gọi --kiem-da-noi) + G (unofficial_test) hiện LƯU Ý ở 5e trước hạn 01/02/2027
AI_TAM="$(mktemp)"; cp app-integrity.json "$AI_TAM"
sed -i 's/"unofficial_test":{"na":"test giả"},//' app-integrity.json
expect "HD-0211 luật G thiếu unofficial_test ⇒ LƯU Ý" luu-y "unofficial_test"
cp "$AI_TAM" app-integrity.json
sed -i 's/,"tamper_test":{"na":"test giả"}//' app-integrity.json
expect "ADR-0056 luật K thiếu tamper_test ⇒ LƯU Ý" luu-y "tamper_test"
cp "$AI_TAM" app-integrity.json
sed -i 's/ --kiem-da-noi --version 1/ --version 1/' .github/workflows/release.yml
expect "HD-0211 luật F thiếu --kiem-da-noi ⇒ LƯU Ý" luu-y "--kiem-da-noi"
sed -i 's/nang-ban-ke.py --version 1/nang-ban-ke.py --kiem-da-noi --version 1/' .github/workflows/release.yml
mv "$AI_TAM" app-integrity.json

printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","badge":{"na":"CLI"}},"silent_update":true}\n' > app-integrity.json
expect "thiếu install_scope (CN2)" luu-y "install_scope"

printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","badge":{"na":"CLI"}},"install_scope":"per-machine","silent_update":true}\n' > app-integrity.json
expect "install_scope per-machine bị từ chối" luu-y "per-machine"

printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows","android"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","badge":{"na":"CLI"}},"install_scope":"sandbox","silent_update":true}\n' > app-integrity.json
expect "sandbox cho máy tính bị từ chối" luu-y "phải \"per-user\""

printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","badge":{"na":"CLI"}},"install_scope":"per-user"}\n' > app-integrity.json
expect "thiếu silent_update (CN2)" luu-y "silent_update"

printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","badge":{"na":"CLI"}},"install_scope":"per-user","silent_update":false}\n' > app-integrity.json
expect "silent_update false bị từ chối" luu-y "silent_update"

printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","badge":{"na":"CLI"}},"install_scope":"per-user","silent_update":{"na":" "}}\n' > app-integrity.json
expect "silent_update.na rỗng không được miễn" luu-y "silent_update"

printf '{"v":1,"product":"x","channels":["github"],"platforms":["android"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","silent_test":"tests/update_gate_test.dart","badge":{"na":"CLI"}},"version_raise":{"environment":"versions","workflow":".github/workflows/kenh-phat-hanh.yml"},"install_scope":"sandbox","silent_update":true}\n' > app-integrity.json
expect "sandbox cho Android-only hợp lệ" dat

# 13.70.0 (KN-0049): check-install-update.sh trong 5e - LƯU Ý tới hạn 23/12/2026, sau hạn TRƯỢT.
printf '{"v":1,"product":"x","channels":["github"],"platforms":["android"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","badge":{"na":"CLI"}},"install_scope":"sandbox","silent_update":true}\n' > app-integrity.json
expect "silent_update true thiếu silent_test (KN-0049)" luu-y "silent_test"
iu_sau_han="$(STANDARDS_TEST=1 STANDARDS_TODAY=20261223 section5e)"
iu_ne_han="$( { STANDARDS_TODAY=20000101 bash "$GATE" --standards-dir "$STD" 2>&1 || true; } | awk '/^5e\./{f=1;print;next} f&&/^[0-9]+[a-z]?\. /{exit} f')"
iu_cho="LƯU Ý"; [[ "$(date +%Y%m%d)" -ge 20261223 ]] && iu_cho="TRƯỢT"
if grep -q "$iu_cho.*silent_test" <<< "$iu_ne_han"; then echo "  ĐÚNG STANDARDS_TODAY bị bỏ qua khi không có STANDARDS_TEST=1"; else echo "  SAI   STANDARDS_TODAY không có STANDARDS_TEST=1 vẫn được nhận"; echo "$iu_ne_han" | sed 's/^/      /'; FAILED=1; fi
if grep -q 'TRƯỢT.*silent_test' <<< "$iu_sau_han"; then echo "  ĐÚNG sau hạn 23/12/2026 thành TRƯỢT"; else echo "  SAI   sau hạn 23/12/2026 thành TRƯỢT"; echo "$iu_sau_han" | sed 's/^/      /'; FAILED=1; fi
printf '{"v":1,"product":"x","channels":["github"],"platforms":["android"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","silent_test":"tests/update_gate_test.dart","badge":{"na":"CLI"}},"install_scope":"sandbox","silent_update":true}\n' > app-integrity.json
sed -i '/check-install-update/d' .github/workflows/release.yml
expect "workflow phát hành chưa gọi check-install-update.sh" luu-y "chưa chạy check-install-update.sh"

# 13.71.0 (KN-0050): version_raise - CI tự nâng bản kê. LƯU Ý tới hết 31/12/2026, TRƯỢT từ 01/01/2027.
printf 'on: push\njobs:\n  r:\n    runs-on: ubuntu-latest\n    steps:\n      - run: .standards/scripts/check-install-update.sh\n      - run: python3 -I .standards/scripts/nang-ban-ke.py --kiem-da-noi --version 1\n      - run: gh release create v1\n' > .github/workflows/release.yml
BASE='{"v":1,"product":"x","channels":["github"],"platforms":["android"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","silent_test":"tests/update_gate_test.dart","badge":{"na":"CLI"}},"install_scope":"sandbox","silent_update":true'
BASE_WS="${BASE/'"channels":["github"]'/'"channels":["github","winget","scoop"]'}"
printf '%s}\n' "$BASE" > app-integrity.json
expect "thiếu version_raise (KN-0050)" luu-y "thiếu \"version_raise\""
vr_sau="$(STANDARDS_TEST=1 STANDARDS_TODAY=20270101 section5e)"
if grep -q 'TRƯỢT.*version_raise' <<< "$vr_sau"; then echo "  ĐÚNG version_raise sau hạn 01/01/2027 thành TRƯỢT"; else echo "  SAI   version_raise sau hạn"; echo "$vr_sau" | sed 's/^/      /'; FAILED=1; fi
printf '%s,"version_raise":{"na":"chỉ Play, cửa hàng tự quản phiên bản"}}\n' "$BASE" > app-integrity.json
expect "version_raise.na có lý do" dat "version_raise: na"
printf '%s,"version_raise":{"environment":"release","workflow":".github/workflows/kenh-phat-hanh.yml"}}\n' "$BASE" > app-integrity.json
expect "version_raise environment khác versions" luu-y '"versions"'
printf '%s,"version_raise":{"environment":"versions","workflow":".github/workflows/khong-co.yml"}}\n' "$BASE" > app-integrity.json
expect "version_raise workflow không tồn tại" luu-y "không tồn tại"
printf 'on: push\njobs:\n  n:\n    runs-on: ubuntu-latest\n    # environment: versions\n    steps:\n      - run: python3 -I .standards/scripts/nang-ban-ke.py --channel github --version 26.12.0101\n' > .github/workflows/nang-sai.yml
printf '%s,"version_raise":{"environment":"versions","workflow":".github/workflows/nang-sai.yml"}}\n' "$BASE" > app-integrity.json
expect "workflow thiếu environment: versions (chú thích không tính)" luu-y "environment: versions"
printf 'on: push\njobs:\n  n:\n    environment: versions\n    steps:\n      - run: curl -X POST https://tsumind.com/api/versions/raise/x/github -d "{\\"url\\":\\"https://github.com/o/x/releases/latest\\"}"\n      - run: gh api repos/o/x/releases/latest\n' > .github/workflows/nang-sai.yml
expect "url releases/latest bị bắt, lời gọi API GitHub không" luu-y "nang-sai.yml:6 dùng releases/latest"
out_rl="$(section5e)"; if grep -q 'nang-sai.yml:7' <<< "$out_rl"; then echo "  SAI   gh api repos/.../releases/latest bị bắt nhầm"; FAILED=1; else echo "  ĐÚNG gh api repos/.../releases/latest không bị bắt"; fi
printf 'on: push\njobs:\n  n:\n    environment:\n      name: versions # Environment riêng\n    steps:\n      - run: python3 -I .standards/scripts/nang-ban-ke.py --channel github --version 26.12.0101\n      - run: echo "Tải bản mới nhất https://github.com/o/x/releases/latest/download/x.exe" >> notes.md\n' > .github/workflows/nang-sai.yml
expect "environment dạng name: có chú thích + link releases/latest trong ghi chú không bị bắt" dat "Environment versions"
printf 'on: push\njobs:\n  n:\n    environment: versions\n    steps:\n      - run: curl -X POST https://tsumind.com/api/versions/raise-oidc/x/github -d "$than"\n' > .github/workflows/nang-sai.yml
expect "đường OIDC raise-oidc được nhận" dat "Environment versions"
printf 'on: push\njobs:\n  n:\n    environment: versions\n    steps:\n      # /api/versions/raise-oidc/x/github\n      - run: echo chưa nâng\n' > .github/workflows/nang-sai.yml
expect "raise-oidc chỉ nằm trong chú thích không tính" luu-y "chưa gọi"
printf 'on: push\njobs:\n  n:\n    environment: versions\n    steps:\n      - run: curl -X POST https://tsumind.com/api/versions/raise-oidc/x/github -d "{\\"url\\":\\"https://github.com/o/x/releases/latest\\"}"\n' > .github/workflows/nang-sai.yml
expect "đường OIDC cũng cấm url releases/latest" luu-y "nang-sai.yml:6 dùng releases/latest"
rm .github/workflows/nang-sai.yml
printf '%s,"version_raise":{"environment":"versions","workflow":".github/workflows/kenh-phat-hanh.yml"}}\n' "$BASE_WS" > app-integrity.json
expect "channels winget+scoop thiếu khai" luu-y "version_raise.winget"
printf '%s,"version_raise":{"environment":"versions","workflow":".github/workflows/kenh-phat-hanh.yml","winget":"tsumind.TsuX","scoop":{"manifest":"tsux","asset":"tsux_{version}_windows-x64-portable.exe"}}}\n' "$BASE_WS" > app-integrity.json
expect "version_raise đủ winget + scoop" dat "Environment versions"

printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart"}}\n' > app-integrity.json
expect "thiếu update_gate.badge (HD9)" luu-y "update_gate.badge"

printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","badge":{"icons":"assets/khong-co","test":"tests/update_badge_test.dart"}}}\n' > app-integrity.json
expect "badge.icons trỏ thư mục không tồn tại" luu-y "badge.icons"

printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart","badge":{"na":"  "}}}\n' > app-integrity.json
expect "badge.na rỗng không được miễn" luu-y "badge.icons"

printf '{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/khong-co.dart"}}\n' > app-integrity.json
expect "update_gate.test trỏ tệp không tồn tại" luu-y "không tồn tại"

printf '{"v":1,"product":"x","channels":["github"],"platforms":["amiga"],"update_gate":{"no_skip_test":{"na":"test giả"},"unofficial_test":{"na":"test giả"},"relaunch":{"na":"test giả"},"tamper_test":{"na":"test giả"},"test":"tests/update_gate_test.dart"}}\n' > app-integrity.json
expect "nền tảng lạ" luu-y '"platforms"'

printf '{"v":1,' > app-integrity.json
expect "JSON hỏng" luu-y "không đọc được JSON"

# LO-0033: bộ quy ước thiếu check-install-update.sh. Ghim >= 13.76.1 ⇒ TRƯỢT (sync hỏng); ghim cũ hơn ⇒ LƯU Ý nâng bộ quy ước.
STD_THIEU="$TMP/std-thieu"; mkdir -p "$STD_THIEU"
git -C "$STD" ls-files -z | tar -C "$STD" --null -T - -cf - 2>/dev/null | tar -C "$STD_THIEU" -xf -
rm -f "$STD_THIEU/scripts/check-install-update.sh"
thieu_cong() { # $1 tên ca, $2 VERSION ghim, $3 "truot" | "luu-y", $4 chuỗi bắt buộc
  local out ok=1; echo "$2" > "$STD_THIEU/VERSION"
  out="$({ STANDARDS_TEST=1 STANDARDS_TODAY=20261209 bash "$GATE" --standards-dir "$STD_THIEU" 2>&1 || true; } \
    | awk '/^5e\./{f=1;print;next} f&&/^[0-9]+[a-z]?\. /{exit} f' | grep 'check-install-update.sh' || true)"
  if [[ "$3" == truot ]]; then grep -q 'TRƯỢT' <<< "$out" || ok=0; else grep -q 'LƯU Ý' <<< "$out" || ok=0; grep -q 'TRƯỢT' <<< "$out" && ok=0; fi
  grep -qF -- "$4" <<< "$out" || ok=0
  if [[ $ok == 1 ]]; then echo "  ĐÚNG $1"; else echo "  SAI   $1"; echo "$out" | sed 's/^/      /'; FAILED=1; fi
}
thieu_cong "thiếu cổng, ghim 13.76.1 ⇒ sync hỏng" 13.76.1 truot "sync hỏng"
thieu_cong "thiếu cổng, ghim 13.80.0 ⇒ sync hỏng" 13.80.0 truot "sync hỏng"
thieu_cong "thiếu cổng, ghim 13.74.0 ⇒ LƯU Ý nâng bộ quy ước" 13.74.0 luu-y ">= 13.76.1"

if [[ $FAILED == 0 ]]; then echo "test-check-app-integrity: mọi ca đúng"; else echo "test-check-app-integrity: CÓ CA SAI" >&2; exit 1; fi
