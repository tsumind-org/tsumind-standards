#!/usr/bin/env bash
# test-chuoi-cung-ung-ci.sh - kiểm thử cổng 5q (check-action-pins.py, check-gradle-wrapper.py), không cần mạng.
set -euo pipefail
goc="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
tam="$(mktemp -d)"; trap 'rm -rf "$tam"' EXIT
dat=0; truot=0
mong() { # <mô tả> <mã mong đợi> <lệnh...>
  local mo="$1" ma="$2"; shift 2
  local rc=0; "$@" >/dev/null 2>&1 || rc=$?
  if [[ $rc -eq $ma ]]; then dat=$((dat + 1)); else echo "TRƯỢT: $mo (mã $rc, mong $ma)" >&2; truot=$((truot + 1)); fi
}

r="$tam/repo"; mkdir -p "$r/.github/workflows" "$r/apps/a/android/gradle/wrapper"; git -C "$r" init -q
SHA=11bd71901bbe5b1630ceea73d27597364c9af683
printf 'jobs:\n  a:\n    steps:\n      - uses: actions/checkout@%s # v4\n      - uses: ./local\n      - uses: docker://alpine:3\n' "$SHA" > "$r/.github/workflows/ci.yml"
mong "action ghim SHA đủ => đạt" 0 python3 "$goc/scripts/check-action-pins.py" --root "$r"
printf '      - uses: actions/setup-node@v4\n' >> "$r/.github/workflows/ci.yml"
mong "action ghim nhãn => trượt" 1 python3 "$goc/scripts/check-action-pins.py" --root "$r"
printf '  b:\n    uses: o/r/.github/workflows/x.yml@main\n' > "$r/.github/workflows/goi.yml"
sed -i '$d' "$r/.github/workflows/ci.yml"
mong "workflow dùng lại ghim nhánh => trượt" 1 python3 "$goc/scripts/check-action-pins.py" --root "$r"
rm "$r/.github/workflows/goi.yml"
mkdir -p "$r/.github/actions/x"; printf 'runs:\n  using: composite\n  steps:\n    - uses: actions/z@v1\n' > "$r/.github/actions/x/action.yml"
mong "action composite ghim nhãn => trượt" 1 python3 "$goc/scripts/check-action-pins.py" --root "$r"
rm -r "$r/.github/actions"

p="$r/apps/a/android/gradle/wrapper/gradle-wrapper.properties"
printf 'distributionUrl=https\\://services.gradle.org/distributions/gradle-9.5.0-all.zip\n' > "$p"
mong "chưa git theo dõi => không xét" 0 python3 "$goc/scripts/check-gradle-wrapper.py" --root "$r"
git -C "$r" add "$p"
mong "wrapper thiếu distributionSha256Sum => trượt" 1 python3 "$goc/scripts/check-gradle-wrapper.py" --root "$r"
printf 'distributionSha256Sum=%064d\n' 0 >> "$p"
mong "wrapper có distributionSha256Sum => đạt" 0 python3 "$goc/scripts/check-gradle-wrapper.py" --root "$r"

echo "test-chuoi-cung-ung-ci: $dat đạt, $truot trượt"
[[ $truot -eq 0 ]]
