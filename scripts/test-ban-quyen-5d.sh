#!/usr/bin/env bash
#
# test-ban-quyen-5d.sh - kiểm thử mục 5d của check-standards.sh (cổng bản quyền khớp bản chuẩn, LO-0022).
#
# Dựng một repo con giả trong thư mục tạm có `.standards/templates/ban-quyen/` chép từ bản trung tâm, rồi kiểm:
# khác biệt chỉ ở ghim `uses: <action>@<ref> # <phiên bản>` (Dependabot nâng) thì không báo lệch; đổi tên action
# hay sửa dòng khác vẫn báo lệch. Không cần mạng.
#
#   ./scripts/test-ban-quyen-5d.sh        # mã thoát khác 0 = có ca sai
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GATE="$HERE/check-standards.sh"
STD="$HERE/../templates/ban-quyen"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
FAILED=0

cd "$TMP" && git init -q .
mkdir -p .standards/templates scripts .github/workflows
cp -r "$STD" .standards/templates/ban-quyen
cp "$STD/bao-ve-ban-quyen.mjs" "$STD/bao-ve-ban-quyen.test.mjs" scripts/
cp "$STD/bao-ve-ban-quyen.yml" "$STD/bao-ve-ban-quyen-tu-kiem.yml" .github/workflows/
WF=.github/workflows/bao-ve-ban-quyen.yml

section5d() { { bash "$GATE" --standards-dir .standards 2>&1 || true; } | sed -n "/^5d\./,/^[0-9][a-z]*\. /p"; }

expect() {
  # $1 = tên ca, $2 = chuỗi bắt buộc có, $3 = chuỗi bắt buộc KHÔNG có (rỗng = bỏ qua)
  local out; out="$(section5d)"
  local ok=1
  grep -qF -- "$2" <<< "$out" || ok=0
  [[ -n "${3:-}" ]] && grep -qF -- "$3" <<< "$out" && ok=0
  if [[ $ok == 1 ]]; then echo "  ĐÚNG $1"; else echo "  SAI   $1"; echo "$out" | sed 's/^/      /'; FAILED=1; fi
}

echo "Kiểm thử mục 5d (cổng bản quyền khớp bản chuẩn, LO-0022)"
expect "chép nguyên văn thì khớp" "cổng bản quyền khớp bản chuẩn" "lệch bản chuẩn"

sed -i -E 's#(uses: actions/setup-node@)[^ ]+ \# v[0-9.]+#\10123456789abcdef0123456789abcdef01234567 \# v9.9.9#' "$WF"
grep -q '0123456789abcdef' "$WF" || { echo "  SAI   không dựng được ca nâng ghim"; exit 1; }
expect "Dependabot nâng ghim action thì không báo lệch" "chỉ khác ghim action" "lệch bản chuẩn"
cp "$STD/bao-ve-ban-quyen.yml" "$WF"

# LO-0064: bản Node đủ X.Y.Z được khác mẫu (5p kiểm mức chuẩn); ghim trôi hay nháy lệch vẫn báo lệch.
grep -q "node-version: '" "$WF" || { echo "  SAI   mẫu không còn dòng node-version dạng nháy đơn"; exit 1; }
for v in "'99.1.2'" "99.1.2"; do
  sed -i -E "s#(node-version: ).*#\1$v#" "$WF"
  expect "nâng node-version bản đủ ($v) thì không báo lệch" "hoặc bản Node" "lệch bản chuẩn"
done
for v in "'22'" "lts/jod" "'99.1.2"; do
  sed -i -E "s#(node-version: ).*#\1$v#" "$WF"
  expect "node-version không phải bản đủ ($v) thì báo lệch" "lệch bản chuẩn: $WF"
done
cp "$STD/bao-ve-ban-quyen.yml" "$WF"

sed -i -E 's#(uses: actions/setup-node@)[^ ]+ \# v[0-9.]+#\1main#' "$WF"
expect "hạ ghim SHA xuống nhánh @main thì báo lệch" "lệch bản chuẩn: $WF"
cp "$STD/bao-ve-ban-quyen.yml" "$WF"

sed -i 's#uses: actions/setup-node@#uses: evil/setup-node@#' "$WF"
expect "đổi tên action thì báo lệch" "lệch bản chuẩn: $WF"
cp "$STD/bao-ve-ban-quyen.yml" "$WF"

printf '      - run: echo them\n' >> "$WF"
expect "thêm dòng khác thì báo lệch" "lệch bản chuẩn: $WF"
cp "$STD/bao-ve-ban-quyen.yml" "$WF"

printf '// them\n' >> scripts/bao-ve-ban-quyen.mjs
expect "mã cổng .mjs vẫn so nguyên văn" "lệch bản chuẩn: scripts/bao-ve-ban-quyen.mjs"

exit "$FAILED"
