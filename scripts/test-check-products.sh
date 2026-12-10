#!/usr/bin/env bash
# Kiểm thử check-products.mjs + check-contrast.mjs (ADR-0033): màu được trùng, bố cục website không trùng,
# chữ trên nút gradient và trên kính mờ đạt WCAG. Mỗi ca chạy trên bản sao tạm, không đụng repo.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
fails=0

# ca <mô tả> <script> <dat|chan> <chuỗi phải có trong output> <mã JS sửa; có sẵn doc(tệp), ghi(tệp, obj), bang(a, b)>
ca() {
  local d="$TMP/ca" out rc=0
  rm -rf "$d"
  mkdir -p "$d/docs" "$d/scripts"
  cp -r "$ROOT/tokens" "$d/tokens"
  cp "$ROOT"/scripts/*.mjs "$d/scripts/"
  cp "$ROOT/docs/DESIGN_SYSTEM.md" "$d/docs/"
  (cd "$d" && node --input-type=module -e "
    import { readFileSync, writeFileSync } from 'node:fs';
    const doc = (f) => JSON.parse(readFileSync('tokens/' + f + '.json', 'utf8'));
    const ghi = (f, o) => writeFileSync('tokens/' + f + '.json', JSON.stringify(o, null, 2));
    const bang = (a, b) => {
      const s = readFileSync('docs/DESIGN_SYSTEM.md', 'utf8');
      if (!s.includes(a)) throw new Error('không thấy: ' + a);
      writeFileSync('docs/DESIGN_SYSTEM.md', s.replace(a, b));
    };
    $5")
  out="$(node "$d/scripts/$2" 2>&1)" || rc=$?
  if { [[ $3 == dat && $rc -eq 0 ]] || [[ $3 == chan && $rc -eq 1 ]]; } && grep -qF -- "$4" <<<"$out"; then
    echo "ĐẠT: $1"
  else
    echo "TRƯỢT: $1 (mã $rc)"
    tail -5 <<<"$out"
    fails=$((fails + 1))
  fi
}

ca "bản hiện hành" check-products.mjs dat "OK:" ""
ca "hai sản phẩm trùng hẳn màu" check-products.mjs dat "OK:" "
  const a = doc('products/guard'), b = doc('products/tmylink');
  bang('| Tsu Guard | 273 | \`#8BA0FE\` / \`#4E5ECC\` |', '| Tsu Guard | 262 | \`#4785FF\` / \`#0148CB\` |');
  ghi('products/guard', { ...a, hue: b.hue, chroma: b.chroma, locked: true, colors: b.colors });"
ca "trùng hoạ tiết nhưng khác bố cục" check-products.mjs dat "OK:" "
  bang('| tai-lieu | chuan | song-cheo |', '| tai-lieu | chuan | tia-quet |');
  ghi('products/tmylink', { ...doc('products/tmylink'), motif: 'tia-quet' });"
ca "trùng cả bố cục lẫn hoạ tiết" check-products.mjs chan "bố cục website" "
  bang('| tai-lieu | chuan | song-cheo |', '| so-sanh | chuan | tia-quet |');
  ghi('products/tmylink', { ...doc('products/tmylink'), layout: 'so-sanh', motif: 'tia-quet' });"
ca "nút gradient quá sáng cho chữ trắng" check-products.mjs chan "nút gradient" "
  const p = doc('products/tmylink'); p.colors.light['primary-from'] = '#7FAAFF'; ghi('products/tmylink', p);"
ca "màu chính giống nút Xoá" check-products.mjs chan "nút Xoá" "
  const p = doc('products/tmylink'); p.colors.light.primary = '#C81E1E'; ghi('products/tmylink', p);"
ca "gradient giống nút Xoá dù primary vẫn xanh" check-products.mjs chan "primary-from cách danger" "
  const p = doc('products/tmylink'); p.colors.light['primary-from'] = '#DC2626'; p.colors.light['primary-to'] = '#B91C1C'; ghi('products/tmylink', p);"
ca "thiếu vai trò highlight" check-products.mjs chan "phải đủ và đúng thứ tự" "
  const p = doc('products/tmylink'); delete p.colors.dark.highlight; ghi('products/tmylink', p);"
ca "lớp nền hiện hành" check-contrast.mjs dat "đạt ngưỡng WCAG" ""
ca "kính quá trong" check-contrast.mjs chan "chữ trên kính mờ" "
  const t = doc('design-tokens'); t.app.dark.glass = 'rgba(21, 24, 29, 0.4)'; ghi('design-tokens', t);"
ca "kính sai định dạng" check-contrast.mjs chan "phải là rgba" "
  const t = doc('design-tokens'); t.app.light.glass = 'transparent'; ghi('design-tokens', t);"

[[ $fails -eq 0 ]] || { echo "$fails ca trượt"; exit 1; }
echo "Tất cả ca đạt"
