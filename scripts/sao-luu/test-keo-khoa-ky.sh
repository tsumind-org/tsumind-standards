#!/usr/bin/env bash
# test-keo-khoa-ky.sh - kiểm keo-khoa-ky.sh với thư mục nguồn cục bộ, HOME giả, công cụ giả. Không mạng, không khoá thật.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
command -v rsync >/dev/null || { echo "BỎ QUA: máy chưa có rsync"; exit 0; }
tmp="$(mktemp -d)"; trap 'rm -rf -- "${tmp:?}"' EXIT
export HOME="${tmp:?}/nha"; unset KEO_CONF
C="$HOME/.config/tsumind-keo-khoa-ky.conf"; NG="$tmp/nguon"; D="$HOME/sao-luu/khoa-ky-lm"; TT="$HOME/.local/state/tsumind/keo-khoa-ky-lm"
mkdir -p "$HOME/.config" "$NG" "$tmp/bin"
printf '#!/bin/sh\necho "$@" >>"%s/systemctl.log"\n' "$tmp" >"$tmp/bin/systemctl"
printf '#!/bin/sh\necho x >>"%s/bao.log"\n' "$tmp" >"$tmp/bin/msg.exe"
chmod +x "$tmp/bin/systemctl" "$tmp/bin/msg.exe"; export PATH="$tmp/bin:$PATH"
SC="$here/keo-khoa-ky.sh"; n_fail=0
chk() { if eval "$2"; then echo "  ĐẠT   $1"; else echo "  TRƯỢT $1"; n_fail=$((n_fail + 1)); fi; }
chay() { bash "$SC" "$@" >"$tmp/ra" 2>&1; }
dem() { find "$D" -maxdepth 1 -name '*.tar.age' | wc -l; }
so() { (cd "$NG" && sha256sum -- *.tar.age >SHA256SUMS.txt); }
ban() { printf 'age-encryption.org/v1\n%s\n' "$2" >"$NG/config-tsumind-lm-20270101T00000$1Z-0000000$1.tar.age"; }
bao() { cat "$tmp/bao.log" 2>/dev/null | wc -l; }

chk "thiếu cấu hình: mã 2" '! chay && grep -q "Thiếu cấu hình" "$tmp/ra"'
for sai in 'MAY=../x' 'MAY=lm;id'; do printf '%s\nNGUON=%s\n' "$sai" "$NG" >"$C"; chk "từ chối $sai" '! chay && grep -q "sai khuôn" "$tmp/ra"'; done
for sai in 'a@b:/ -o ProxyCommand=x' '-oProxyCommand=x:/' 'a@b:/khac'; do printf 'MAY=lm\nNGUON=%s\n' "$sai" >"$C"; chk "từ chối NGUON=$sai" '! chay && grep -q "sai khuôn" "$tmp/ra"'; done
printf 'MAY=lm\nNGUON=a@b:/\nKHOA_SSH=/x -o ProxyCommand=y\nKNOWN_HOSTS=/dev/null\nHOST_ALIAS=lm\n' >"$C"; chk "từ chối KHOA_SSH có dấu cách" '! chay && grep -q "đường dẫn đầy đủ" "$tmp/ra"'
printf 'MAY=lm\nNGUON=%s\nLA=$(touch %s/chay-roi)\n' "$NG" "$tmp" >"$C"

ban 1 a; ban 2 b; so
chk "kéo lần đầu: đủ bản, chỉ đọc, --kiem đạt" 'chay && [ "$(dem)" = 2 ] && [ -z "$(find "$D" -name "*.tar.age" ! -perm 400)" ] && chay --kiem'
chk "tệp cấu hình không bị chạy như mã" '[ ! -e "$tmp/chay-roi" ]'
ban 3 c; touch -d 2027-01-01 "$NG"/*; so; touch -d 2027-01-01 "$NG/SHA256SUMS.txt"
chk "có bản mới thì nhận thêm" 'chay && [ "$(dem)" = 3 ]'
rm -- "$NG/config-tsumind-lm-20270101T000001Z-00000001.tar.age"; so
chk "nguồn dọn bản cũ: bên này vẫn giữ" 'chay && [ "$(dem)" = 3 ] && chay --kiem'
ban 2 doi; so; chk "nguồn đổi bản đã nhận: mã 1, báo người" '! chay && grep -q "đổi mã băm" "$tmp/ra" && [ "$(bao)" = 1 ]'
ban 2 b; ban 4 d; so; echo hong >>"$NG/config-tsumind-lm-20270101T000004Z-00000004.tar.age"
chk "mã băm không khớp: không nhận, một ngày báo một lần" '! chay && [ "$(dem)" = 3 ] && [ "$(bao)" = 1 ]'
printf 'khong phai age\n' >"$NG/config-tsumind-lm-20270101T000004Z-00000004.tar.age"; so; chk "không phải tệp age: không nhận" '! chay && [ "$(dem)" = 3 ]'
echo "$(printf '0%.0s' $(seq 64))  ../../x" >>"$NG/SHA256SUMS.txt"; chk "sổ băm có đường dẫn lạ: từ chối" '! chay && grep -q "sai khuôn" "$tmp/ra"'
ban 4 d; so; chk "sửa xong thì đạt lại, hết lỗi" 'chay && [ "$(dem)" = 4 ] && [ ! -e "$TT.loi" ] && chay --kiem'
mv "$NG" "$NG.tat"; chk "không nối được, chưa quá 26 giờ: mã 0, có ghi lỗi" 'chay && [ -s "$TT.loi" ]'
touch -d '27 hours ago' "$TT.dat"; chk "không nối được quá 26 giờ: mã 1, --kiem mã 1" '! chay && ! chay --kiem'
mv "$NG.tat" "$NG"; chay
x="$D/config-tsumind-lm-20270101T000002Z-00000002.tar.age"; chmod 600 "$x"; echo z >>"$x"; chk "bản đã nhận bị sửa: --kiem mã 1" '! chay --kiem'
chk "cài lịch: gọi bản ở ~/.local/bin" 'chay --cai-dat && [ -x "$HOME/.local/bin/keo-khoa-ky.sh" ] && grep -q "%h/.local/bin/keo-khoa-ky.sh" "$HOME/.config/systemd/user/tsumind-keo-khoa-ky.service" && grep -q "enable --now tsumind-keo-khoa-ky.timer" "$tmp/systemctl.log"'
[ "$n_fail" = 0 ] && echo "ĐẠT hết" || { echo "TRƯỢT $n_fail ca"; exit 1; }
