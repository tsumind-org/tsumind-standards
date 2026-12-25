#!/usr/bin/env bash
# test-mo-trinh-duyet.sh - kiểm scripts/mo-trinh-duyet bằng clipboard giả, không mở gì trên máy. Chạy: ./scripts/test-mo-trinh-duyet.sh
set -uo pipefail
SCRIPT="$(cd "$(dirname "$0")" && pwd)/mo-trinh-duyet"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
dat=0; truot=0
printf '#!/usr/bin/env bash\ncat > "%s/clip"\n' "$T" > "$T/clip-gia"; chmod +x "$T/clip-gia"
ca() { if [ "$2" = 1 ]; then dat=$((dat + 1)); echo "ĐẠT   $1"; else truot=$((truot + 1)); echo "TRƯỢT $1"; fi; }
goi() { # đặt ma, ra (stdout), loi (stderr), clip
  rm -f "$T/clip"; ra="$(TSU_CLIP="${CLIP_GIA:-$T/clip-gia}" "$SCRIPT" "$@" 2> "$T/loi")"; ma=$?
  loi="$(cat "$T/loi")"; clip="$(cat "$T/clip" 2>/dev/null || true)"
}
U='https://example.com/login/device?a=1&b=2%20x#y'
goi "$U"
ca "liên kết có ? và & giữ nguyên trong clipboard" "$([ "$ma" = 0 ] && [ "$clip" = "$U" ] && echo 1)"
ca "liên kết hiện nguyên vẹn ở stderr, stdout trống" "$(grep -qxF -- "$U" <<<"$loi" && [ -z "$ra" ] && echo 1)"
for x in 'file:///etc/passwd' 'javascript:alert(1)' '' 'https://' '--help' 'https://a.vn/ x' $'https://a.vn/\nx' $'https://a.vn/\x1b[2J' $'https://a.vn/\xe2\x80\xaegpj' $'https://a.vn/\x9b2J' 'https://tsumínd.com/'; do
  goi "$x"; ca "từ chối $(printf '%q' "$x"), không chạm clipboard" "$([ "$ma" = 2 ] && [ ! -e "$T/clip" ] && echo 1)"
done
goi; ca "không tham số: từ chối" "$([ "$ma" = 2 ] && echo 1)"
goi https://a.vn/ https://b.vn/; ca "hai tham số: từ chối" "$([ "$ma" = 2 ] && [ ! -e "$T/clip" ] && echo 1)"
CLIP_GIA=/khong-co goi "$U"; ca "clipboard hỏng: vẫn hiện liên kết, thoát 0" "$([ "$ma" = 0 ] && grep -qxF -- "$U" <<<"$loi" && echo 1)"
echo "---- $dat đạt, $truot trượt"; [ "$truot" = 0 ]
