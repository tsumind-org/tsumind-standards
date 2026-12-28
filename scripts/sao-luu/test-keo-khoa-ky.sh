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
printf '#!/bin/sh\n[ ! -e "%s/hong" ] || exit 1\necho x >>"%s/bao.log"\n' "$tmp" "$tmp" >"$tmp/bin/msg.exe"
printf '#!/bin/sh\nexit 1\n' >"$tmp/bin/notify-send"; printf '#!/bin/sh\n[ ! -e "%s/hong" ] || exit 1\necho "$*" >>"%s/ps.log"\n' "$tmp" "$tmp" >"$tmp/bin/powershell.exe"
chmod +x "$tmp/bin/"*; export PATH="$tmp/bin:$PATH"
SC="$here/keo-khoa-ky.sh"; n_fail=0
chk() { if eval "$2"; then echo "  ĐẠT   $1"; else echo "  TRƯỢT $1"; n_fail=$((n_fail + 1)); fi; }
# shellcheck disable=SC2120  # tham số được truyền trong chuỗi eval của chk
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

chk "cấu hình hỏng khi chạy theo lịch: có báo" '[ "$(bao)" -ge 1 ]'
lai() { rm -f -- "$tmp/bao.log" "$TT.bao" "$HOME/.local/state/tsumind/keo-khoa-ky.bao"; }
lai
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
chmod 600 "$x"; sed -i '$d' "$x"; chmod 400 "$x"; chk "sửa lại đúng nội dung: --kiem đạt" 'chay --kiem'

# Đường trượt không được im lặng (rà độc lập 27/12/2026)
sed -i '$d' "$D/DA-NHAN.sha256"; chk "đứt trước khi ghi sổ: lượt sau ghi bù" 'chay && [ "$(wc -l <"$D/DA-NHAN.sha256")" = 4 ] && chay --kiem'
cp "$D/DA-NHAN.sha256" "$tmp/so"; : >"$D/DA-NHAN.sha256"; chk "mất sổ: dựng lại từ bản đang giữ" 'chay && grep -q "LƯU Ý" "$tmp/ra" && [ "$(wc -l <"$D/DA-NHAN.sha256")" = 4 ] && chay --kiem'
if [ "$(id -u)" != 0 ]; then
  : >"$D/DA-NHAN.sha256"; chmod 000 "$x"; chk "bản đang giữ không đọc được: trượt, không ghi dòng sổ hỏng" '! chay && ! grep -qvE "^[0-9a-f]{64}  " "$D/DA-NHAN.sha256"'
  chmod 400 "$x"; chk "đọc được lại thì đạt" 'chay && chay --kiem'
fi
ban 5 e; so; truncate -s -1 "$NG/SHA256SUMS.txt"; chk "sổ thiếu xuống dòng cuối: vẫn nhận bản cuối" 'chay && [ "$(dem)" = 5 ]'
mkdir -p "$D/.cho/config-tsumind-lm-20270101T000006Z-00000006.tar.age/x"; chmod 500 "$D/.cho/"*; ban 6 f; so; chk "vùng chờ có thư mục lạ: tự dọn" 'chay && [ "$(dem)" = 6 ]'
mv "$NG" "$NG.tat"; touch -d '+300 days' "$TT.dat"; lai; chk "giờ lượt đạt ở tương lai: coi là hết hạn, có báo" '! chay && [ "$(bao)" = 1 ]'
touch "$tmp/hong"; lai; chk "không hiện được hộp báo: không đánh dấu đã báo" '! chay && [ ! -e "$TT.bao" ]'; rm "$tmp/hong"
chk "lượt sau báo lại được" '! chay && [ "$(bao)" = 1 ]'
cp "$tmp/bin/msg.exe" "$tmp/msg"; printf '#!/bin/sh\nexit 1\n' >"$tmp/bin/msg.exe"; lai
chk "không có msg.exe: báo qua PowerShell" '! chay && grep -q "chua keo duoc" "$tmp/ps.log" && [ -s "$TT.bao" ]'; cp "$tmp/msg" "$tmp/bin/msg.exe"
lai; rm -f "$TT.loi"; mkdir "$TT.loi" "$TT.bao"; chk "không ghi được trạng thái: vẫn báo" '! chay && [ "$(bao)" = 1 ]'; rmdir "$TT.loi" "$TT.bao"
lai; mkdir "$TT.bao"; chk "canh: không ghi được dấu thì mỗi lượt chỉ một hộp" '! chay --canh && [ "$(bao)" = 1 ]'; rmdir "$TT.bao"
lai; chk "canh: quá hạn và kéo lại vẫn trượt thì báo một lần" '! chay --canh && ! chay --canh && [ "$(bao)" = 1 ]'
mv "$NG.tat" "$NG"; lai; chk "canh: kéo lại được thì im lặng" 'chay --canh && [ "$(bao)" = 0 ]'
ban 7 g; so; chmod 400 "$D/DA-NHAN.sha256"; lai
if [ "$(id -u)" != 0 ]; then chk "không ghi được sổ: có báo và ghi lỗi" '! chay && [ "$(bao)" = 1 ] && [ -s "$TT.loi" ]'; fi
chmod 600 "$D/DA-NHAN.sha256"; chk "ghi được lại thì đạt" 'chay && [ "$(dem)" = 7 ] && chay --kiem'
cp "$C" "$tmp/conf"; printf 'MAY=lm\nNGUON=a@b:/\nKHOA_SSH=/khong/co\nKNOWN_HOSTS=/dev/null\nHOST_ALIAS=lm\n' >"$C"; lai; chk "mất khoá SSH: có báo" '! chay && [ "$(bao)" = 1 ]'
rm "$C"; lai; chk "mất cấu hình: có báo" '! chay && [ "$(bao)" = 1 ]'; cp "$tmp/conf" "$C"
mv "$TT.dat" "$tmp/dat"; chk "chưa có lượt đạt: không cài lịch" '! chay --cai-dat'; mv "$tmp/dat" "$TT.dat"
chk "cài lịch: gọi bản ở ~/.local/bin" 'chay --cai-dat && [ -x "$HOME/.local/bin/keo-khoa-ky.sh" ] && grep -q "%h/.local/bin/keo-khoa-ky.sh" "$HOME/.config/systemd/user/tsumind-keo-khoa-ky.service" && grep -q "enable --now tsumind-keo-khoa-ky.timer tsumind-canh-keo-khoa-ky.timer" "$tmp/systemctl.log"'
[ "$n_fail" = 0 ] && echo "ĐẠT hết" || { echo "TRƯỢT $n_fail ca"; exit 1; }
