#!/usr/bin/env bash
# test-kiem-tai-khoan-may.sh - kiểm kiem-tai-khoan-may.sh (ADR-0004, ADR-0005) ngoại tuyến, không gọi GitHub.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
n_fail=0
export TAI_KHOAN_MAY="$here/../templates/tai-khoan-may.tsv"
# st <tk...>: tài khoản ĐẦU TIÊN là active (giống thứ tự gh auth status). st_khong_active: không dòng "Active account: true".
st() { local d=true; for a in "$@"; do printf '  ✓ Logged in to github.com account %s (/x/hosts.yml)\n  - Active account: %s\n' "$a" "$d"; d=false; done > "$tmp/s"; echo "$tmp/s"; }
st_khong_active() { for a in "$@"; do printf '  ✓ Logged in to github.com account %s (/x/hosts.yml)\n' "$a"; done > "$tmp/s0"; echo "$tmp/s0"; }
nc() { printf '%s\n' "$@" > "$tmp/tep"; bash "$k" --tep-nhay-cam < "$tmp/tep"; }
expect() { # $1 tên ca, $2 mã mong đợi, $3 mẫu output (grep -E), rest: lệnh
  local ten=$1 ma=$2 mau=$3 rc=0 out; shift 3
  out="$("$@" 2>&1)" || rc=$?
  if [[ $rc -eq $ma ]] && grep -qE -- "$mau" <<<"$out"; then echo "  ĐẠT   $ten"
  else echo "  TRƯỢT $ten - mã $rc (mong $ma):"; printf '%s\n' "$out"; n_fail=$((n_fail + 1)); fi
}
k="$here/kiem-tai-khoan-may.sh"
expect dung-may        0 'OK'               env KIEM_GH_STATUS="$(st tsumind-dev tsudev-tsudev dieuhanhcongviecxanuicam)" bash "$k"
expect duyet-khong-act 0 'OK'               env KIEM_GH_STATUS="$(st tsumind-dev nguyentrangtinhsu)" bash "$k"
expect duyet-active    1 'active MUST là'   env KIEM_GH_STATUS="$(st nguyentrangtinhsu tsumind-dev)" bash "$k"
expect cam-active      1 "vai trò 'cam'"    env KIEM_GH_STATUS="$(st tsudev-tsudev tsumind-dev)" bash "$k"
expect khong-active    2 'fail-closed'      env KIEM_GH_STATUS="$(st_khong_active tsumind-dev)" bash "$k"
printf '  ✓ Logged in to github.com account tsumind-dev (GH_TOKEN)\n  - Active account: true\n' > "$tmp/env"
printf '  ✓ Logged in to github.com account nguyentrangtinhsu (/x/hosts.yml)\n  - Active account: true\n' >> "$tmp/env"
expect env-che-active  1 'active MUST là'   env KIEM_GH_STATUS="$tmp/env" bash "$k"
expect tai-khoan-la    1 'không có trong'   env KIEM_GH_STATUS="$(st tsumind-dev someone-else)" bash "$k"
expect vai-agent       0 '^agent$'          bash "$k" --vai-tro TSUMIND-dev
expect vai-ten-cu      0 '^ngoai$'          bash "$k" --vai-tro tsumind-tsudev
expect vai-bot         0 '^bot-dependabot$' bash "$k" --vai-tro 'dependabot[bot]'
expect vai-la          0 '^ngoai$'          bash "$k" --vai-tro renovate
expect vai-duyet       0 '^nguoi-duyet$'    bash "$k" --vai-tro nguyentrangtinhsu
# --tep-nhay-cam (ADR-0005 mục 2.3)
expect tep-thuong      0 'không tệp nhạy'   nc src/main.rs docs/README.md package.json design-tokens.json docs/design.md
expect tep-standards   0 'MANIFEST'         nc .standards/scripts/check-naming.sh .standards/VERSION
expect phieu-md        0 'không tệp nhạy'   nc logs/handover/20261204_KN-0019_loc-tag-release.md logs/handover/x_ban-quyen.md
expect phieu-khong-md  1 'NHẠY CẢM'         nc logs/handover/release.sh
expect phieu-noi-khac  1 'NHẠY CẢM'         nc docs/release.md
expect ma-nguon-license 0 'không tệp nhạy' nc src/LicenseStore.cs lib/license_page.dart src/NoticeBar.tsx
expect license-txt     1 'NHẠY CẢM'         nc LICENSE.txt LICENSE-MIT
expect license-ma       1 '3/3 tệp nhạy cảm'  nc src/LICENSE.ts src/LicenseKeys.cs lib/license_keys.dart
expect license-khoa    1 'NHẠY CẢM'         nc src/license_signing.dart
expect tep-trong       2 'không có tệp'     nc ''
for t in .github/workflows/ci.yml .github/CODEOWNERS docs/CODEOWNERS .github/rulesets/main.json LICENSE NOTICE.md \
         config/ban-quyen.json scripts/bao-ve-ban-quyen.mjs scripts/check-naming.sh .gitleaks.toml .github/dependabot.yml \
         wrangler.toml src-tauri/tauri.conf.json src/ForkConfig.h android/key.properties android/app/upload.jks keys/updater.pub \
         .github/FUNDING.yml web/src/pages/ung-ho.astro scripts/release.sh tools/sign.ps1 build/codesign-windows.ps1 \
         scripts/agent-hooks/quyen-guard.py scripts/agent-hooks/README.md .claude/settings.json app/.claude/settings.local.json \
         .claude/hooks/x.py; do
  expect "nhay-cam:$t" 1 'NHẠY CẢM'       nc src/ok.ts "$t"
done
# --pr (HD3, AGENT_PROTOCOL 6.3.1) - dữ liệu PR giả qua KIEM_PR_DATA
pr() { local f="$tmp/pr$RANDOM"; printf '%s\n' "$@" > "$f"; KIEM_PR_DATA="$f" bash "$k" --pr 7; }
expect pr-may          0 'của máy'          pr 'pr tsumind-dev' 'commit aaa tsumind-dev tsumind-dev' 'commit bbb tsumind-dev web-flow'
expect pr-gom-bot      0 'của máy'          pr 'pr tsumind-dev' 'commit aaa dependabot[bot] tsumind-dev'
expect pr-bot-webflow  1 'NGOÀI MÁY'        pr 'pr tsumind-dev' 'commit aaa dependabot[bot] web-flow'
expect pr-dependabot   3 'Dependabot'       pr 'pr dependabot[bot]' 'commit aaa dependabot[bot] web-flow'
expect pr-tac-gia-la   1 'NGOÀI MÁY: tác giả' pr 'pr renovate' 'commit aaa tsumind-dev tsumind-dev'
expect pr-tac-gia-cam  1 "vai trò 'cam'"    pr 'pr tsudev-tsudev' 'commit aaa tsudev-tsudev tsudev-tsudev'
expect pr-tac-gia-duyet 1 'nguoi-duyet'     pr 'pr nguyentrangtinhsu' 'commit aaa nguyentrangtinhsu nguyentrangtinhsu'
expect pr-commit-la    1 "commit bbb tác giả 'someone'" pr 'pr tsumind-dev' 'commit aaa tsumind-dev tsumind-dev' 'commit bbb someone someone'
expect pr-commit-cam   1 'NGOÀI MÁY: commit' pr 'pr tsumind-dev' 'commit aaa tsudev-tsudev web-flow'
expect pr-email-tron   1 'không gắn tài khoản' pr 'pr tsumind-dev' 'commit aaa - -'
expect pr-email-goi-y  1 'GỢI Ý: email commit' pr 'pr tsumind-dev' 'commit aaa - -'
expect pr-khong-commit 2 'không có commit'  pr 'pr tsumind-dev'
expect pr-khong-tac-gia 2 'thiếu tác giả'   pr 'commit aaa tsumind-dev tsumind-dev'
expect pr-so-hong      2 'Cách dùng'        bash "$k" --pr abc
printf 'x\tx\tsieu-quyen\t-\t-\n' > "$tmp/hong.tsv"
expect vai-hong        2 'không hợp lệ'     env TAI_KHOAN_MAY="$tmp/hong.tsv" bash "$k" --vai-tro x
expect thieu-ds        2 'thiếu danh sách'  env TAI_KHOAN_MAY="$tmp/khong-co.tsv" bash "$k"
[[ $n_fail -eq 0 ]] && echo "kiem-tai-khoan-may: mọi ca đạt." || { echo "kiem-tai-khoan-may: $n_fail ca trượt." >&2; exit 1; }
