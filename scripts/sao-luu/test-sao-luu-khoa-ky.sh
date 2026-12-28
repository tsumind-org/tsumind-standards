#!/usr/bin/env bash
# test-sao-luu-khoa-ky.sh - kiểm sao-luu-khoa-ky.sh trong HOME giả, `systemctl` giả, dữ liệu giả. Không chạm ~/.config/tsumind thật.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
command -v age >/dev/null && command -v age-keygen >/dev/null || { echo "BỎ QUA: máy chưa có age (sudo apt install age)"; exit 0; }
tmp="$(mktemp -d)"; trap 'rm -rf -- "${tmp:?}"' EXIT
unset CLAUDECODE CLAUDE_CODE_SESSION_ID
export HOME="${tmp:?}/nha"; N="$HOME/.config/tsumind"; RA="$HOME/sao-luu/khoa-ky"; TT="$HOME/.local/state/tsumind/sao-luu-khoa-ky.trang-thai"
KEY="$N/khoa-ky/sao-luu-ngoai-may.key"; PUB="${KEY%.key}.pub"
mkdir -p "$N/ky-apk" "$tmp/bin"; echo 'gia-tri-thu-khong-that' >"$N/ky-apk/a.txt"
git config --global tsumind.may vp
printf '#!/bin/sh\necho "$@" >>"%s/systemctl.log"\n' "$tmp" >"$tmp/bin/systemctl"; chmod +x "$tmp/bin/systemctl"; export PATH="$tmp/bin:$PATH"
SC="$here/sao-luu-khoa-ky.sh"; n_fail=0
chk() { if eval "$2"; then echo "  ĐẠT   $1"; else echo "  TRƯỢT $1"; n_fail=$((n_fail + 1)); fi; }
chay() { bash "$SC" >/dev/null 2>&1; }
kiem() { bash "$SC" --kiem >/dev/null 2>&1; }
dem() { find "$RA" -name "config-tsumind-vp-2*.tar.age" | wc -l; }
cuoi() { cut -d' ' -f4 "$RA/.cuoi"; }
doi() { echo "$RANDOM$RANDOM" >"$N/ky-apk/doi.txt"; }
cat_di() { mv -- "$1" "$tmp/bo-$RANDOM$RANDOM"; }  # bỏ một tệp khỏi chỗ cũ

chk "chưa cài: --kiem mã 1, chạy một lượt thì từ chối" '! kiem && ! chay'
bash "$SC" --cai-dat >"$tmp/ra" 2>&1
chk "cài đặt: một bản, quyền 600 và 700" '[ "$(dem)" = 1 ] && [ "$(stat -c %a "$RA")" = 700 ] && [ -z "$(find "$RA" -name "*.age" ! -perm 600)" ]'
chk "cài đặt: lịch gọi bản ở ~/.local/bin" 'grep -q "%h/.local/bin/sao-luu-khoa-ky.sh" "$HOME/.config/systemd/user/tsumind-saoluu-khoa-ky.service" && [ -x "$HOME/.local/bin/sao-luu-khoa-ky.sh" ] && grep -q enable "$tmp/systemctl.log"'
chk "không in giá trị hay khoá giải mã" '! grep -q "gia-tri-thu\|AGE-SECRET-KEY-1" "$tmp/ra"'
chk "--kiem đạt" kiem
# Bộ canh và diễn tập
printf '#!/bin/sh\n[ ! -e "%s/hong" ] || exit 1\necho x >>"%s/bao.log"\n' "$tmp" "$tmp" >"$tmp/bin/msg.exe"
printf '#!/bin/sh\nexit 1\n' >"$tmp/bin/notify-send"; printf '#!/bin/sh\n[ ! -e "%s/hong" ] || exit 1\necho "$*" >>"%s/ps.log"\n' "$tmp" "$tmp" >"$tmp/bin/powershell.exe"; chmod +x "$tmp/bin/"*
canh() { bash "$SC" --canh >/dev/null 2>&1; }
dt() { printf '%s\n' "$1" | bash "$SC" --dien-tap >"$tmp/dt" 2>&1; }
chk "cài đặt: có bộ canh riêng" 'grep -q -- "--canh" "$HOME/.config/systemd/user/tsumind-canh-khoa-ky.service" && grep -q "tsumind-canh-khoa-ky.timer" "$tmp/systemctl.log"'
chk "canh: đạt thì im lặng" 'canh && [ ! -e "$tmp/bao.log" ]'
mv "$TT" "$tmp/tt"; chk "canh: trượt thì mã 1, báo một lần mỗi ngày" '! canh && ! canh && [ "$(wc -l <"$tmp/bao.log")" = 1 ]'
BAO="$TT.bao"; rm -f "$BAO" "$tmp/bao.log"; touch "$tmp/hong"; chk "canh: hộp báo không hiện được thì không đánh dấu đã báo" '! canh && [ ! -e "$BAO" ]'; rm "$tmp/hong"
cp "$tmp/bin/msg.exe" "$tmp/msg"; printf '#!/bin/sh\nexit 1\n' >"$tmp/bin/msg.exe"
chk "canh: không có msg.exe thì báo qua PowerShell" '! canh && grep -q "dang truot" "$tmp/ps.log" && [ -s "$BAO" ]'; cp "$tmp/msg" "$tmp/bin/msg.exe"; rm -f "$BAO"
mkdir "$BAO"; chk "canh: không ghi được dấu vẫn báo" '! canh && [ "$(wc -l <"$tmp/bao.log")" = 1 ]'; rmdir "$BAO"; mv "$tmp/tt" "$TT"
cp "$KEY" "$tmp/khoa-ngoai"
# shellcheck disable=SC2034  # dùng trong chuỗi eval của chk
ma_khoa=$(grep AGE-SECRET-KEY "$KEY")
chk "diễn tập: dán khoá thì đạt, không in khoá hay giá trị" 'dt "$ma_khoa" && grep -q "ĐẠT: khớp" "$tmp/dt" && ! grep -q "AGE-SECRET-KEY-1\|gia-tri-thu" "$tmp/dt"'
chk "diễn tập: nhận tệp khoá cất ngoài" 'dt "$tmp/khoa-ngoai" && grep -q "ĐẠT: khớp" "$tmp/dt"'
chk "diễn tập: từ chối khoá đang nằm trên máy" '! dt "$KEY"'
cp "$KEY" "$KEY.bak"; chk "diễn tập: từ chối bản chép cạnh khoá gốc" '! dt "$KEY.bak" && grep -q "cất ngoài máy" "$tmp/dt"'; rm "$KEY.bak"
age-keygen 2>/dev/null >"$tmp/khoa-sai"; chk "diễn tập: sai khoá thì trượt" '! dt "$tmp/khoa-sai" && grep -q "TRƯỢT" "$tmp/dt"'
echo them >"$N/ky-apk/moi.txt"; chk "diễn tập: chỉ in tên tệp khác" 'dt "$ma_khoa" && grep -q "moi.txt" "$tmp/dt" && ! grep -q "^them" "$tmp/dt"'; cat_di "$N/ky-apk/moi.txt"
chk "diễn tập: agent gọi thì từ chối" '! CLAUDECODE=1 dt "$ma_khoa"'
mkdir "$N/chi-doc"; echo r >"$N/chi-doc/r"; chmod 500 "$N/chi-doc"; sleep 1; chay
chk "diễn tập: nguồn có thư mục chỉ đọc vẫn đạt" 'dt "$ma_khoa" && grep -q "ĐẠT: khớp" "$tmp/dt"'
chk "diễn tập: không để lại gì trong bộ nhớ tạm" '[ -z "$(find /dev/shm -maxdepth 1 -name "tsu-dien-tap.*" -user "$(id -u)" 2>/dev/null)" ]'
chmod 700 "$N/chi-doc"; rm -r "$N/chi-doc"; find "$RA" -maxdepth 1 -name '*.tar.age' ! -name "$(cuoi)" -delete; sleep 1; chay; find "$RA" -maxdepth 1 -name '*.tar.age' ! -name "$(cuoi)" -delete
chay; chk "không đổi thì không thêm bản" '[ "$(dem)" = 1 ]'

# Bản sao mất hoặc hỏng
cat_di "$RA/$(cuoi)"; chk "mất bản cuối: --kiem mã 1" '! kiem'
chay; chk "mất bản cuối: lượt sau tạo lại dù nguồn không đổi" '[ "$(dem)" = 1 ] && kiem'
: >"$RA/$(cuoi)"; chk "bản cuối rỗng: --kiem mã 1" '! kiem'
sleep 1; chay; chk "bản cuối rỗng: lượt sau tạo bản mới" 'kiem && [ -s "$RA/$(cuoi)" ]'

# Khôi phục
b="$RA/$(cuoi)"
echo "$KEY" | bash "$SC" --khoi-phuc "$b" "$tmp/kp" >/dev/null
chk "khôi phục đủ tệp, không kèm khoá giải mã" 'cmp -s "$N/ky-apk/a.txt" "$tmp/kp/ky-apk/a.txt" && [ -f "$tmp/kp/khoa-ky/${PUB##*/}" ] && [ ! -e "$tmp/kp/khoa-ky/${KEY##*/}" ]'
chk "khôi phục vào thư mục không trống: từ chối" '! echo | bash "$SC" --khoi-phuc "$b" "$tmp/kp" >/dev/null 2>&1'
chk "khôi phục vào ổ Windows: từ chối" '! echo | bash "$SC" --khoi-phuc "$b" /mnt/z/kp-thu >/dev/null 2>&1 && [ ! -e /mnt/z/kp-thu ]'
head -c 400 "$b" >"$tmp/cut.age"
chk "khôi phục bản bị cắt cụt: không để lại tệp" '! echo | bash "$SC" --khoi-phuc "$tmp/cut.age" "$tmp/kp2" >/dev/null 2>&1 && [ ! -e "$tmp/kp2" ]'

# Lượt lỗi phải hiện ra ở --kiem
doi; cp "$PUB" "$tmp/pub"; age-keygen 2>/dev/null | age-keygen -y >"$PUB"
chk "khoá công khai lệch: lượt trượt, --kiem mã 1, không sót tệp tạm" '! chay && ! kiem && [ ! -e "$RA/.dang-ghi.tmp" ]'
cp "$tmp/pub" "$PUB"; chay; chk "sửa xong thì đạt lại" kiem
if [ "$(id -u)" != 0 ]; then
  doi; chmod 000 "$N/ky-apk/a.txt"; chk "tệp nguồn không đọc được: lượt trượt, --kiem mã 1" '! chay && ! kiem'; chmod 600 "$N/ky-apk/a.txt"
fi
echo x >"$tmp/ngoai"; ln -s "$tmp/ngoai" "$N/lk"; chk "liên kết trỏ ra ngoài: lượt trượt" '! chay && ! kiem'; cat_di "$N/lk"
sleep 1; chay
for td in "" 2099-01-01T00:00:00Z 2020-01-01T00:00:00Z linh-tinh; do
  sed -i "s/^thoi_diem=.*/thoi_diem=$td/" "$TT"; chk "--kiem từ chối thời điểm '${td:-trống}'" '! kiem'
done
cat_di "$N/ky-apk/doi.txt"; sleep 1; bash "$SC" >"$tmp/ra2"; chk "số tệp nguồn giảm thì có lưu ý" 'grep -q "LƯU Ý" "$tmp/ra2" && bash "$SC" --kiem >/dev/null'
chay; chk "lưu ý còn nguyên sau lượt không đổi" 'bash "$SC" --kiem | grep -q "LƯU Ý"'
sleep 1; doi; chay; chk "thêm tệp lại thì hết lưu ý" 'kiem && ! bash "$SC" --kiem | grep -q "LƯU Ý"'
mv "$N" "$tmp/that"; ln -s "$tmp/that" "$N"; cat_di "$N/ky-apk/doi.txt"; sleep 1; chay
chk "thư mục khoá là liên kết: vẫn đếm đúng số tệp" 'kiem && bash "$SC" --kiem | grep -q "LƯU Ý"'
cat_di "$N"; mv "$tmp/that" "$N"
sleep 1; doi; so_truoc=$(dem); (flock 9; chay) 9>"$RA/.khoa" || true
chk "lượt khác đang chạy thì bỏ qua" "[ \"\$(dem)\" = $so_truoc ]"

# Dọn bản cũ
for i in $(seq 10 75); do
  : >"$RA/config-tsumind-vp-2-20200101T0000${i}Z-00000000.tar.age"; : >"$RA/config-tsumind-vp-20200101T0000${i}Z-00000000.tar.age"
  : >"$RA/config-tsumind-vp-20990101T0000${i}Z-00000000.tar.age"
done
: >"$RA/config-tsumind-vp-20190101T000000Z-00000000.tar.age"
sleep 1; doi; chay
chk "dọn: không xoá bản vừa tạo dù có bản mang thời điểm tương lai" kiem
chk "dọn: không chạm bản của máy tên gần giống" '[ "$(find "$RA" -name "config-tsumind-vp-2-*" | wc -l)" = 66 ]'
chk "dọn: giữ bản đầu mỗi tháng, bỏ bản cũ còn lại" '[ -f "$RA/config-tsumind-vp-20190101T000000Z-00000000.tar.age" ] && [ -f "$RA/config-tsumind-vp-20200101T000010Z-00000000.tar.age" ] && [ ! -f "$RA/config-tsumind-vp-20200101T000011Z-00000000.tar.age" ]'
chk "sổ băm khớp mọi tệp còn lại" '(cd "$RA" && sha256sum --quiet -c SHA256SUMS.txt)'

# Cài lại
cp "$KEY" "$tmp/key"; bash "$SC" --cai-dat >/dev/null 2>&1; chk "cài lại: giữ cặp khoá" 'cmp -s "$KEY" "$tmp/key"'
cat_di "$PUB"; bash "$SC" --cai-dat >/dev/null 2>&1; chk "thiếu khoá công khai: sinh lại đúng cặp" 'cmp -s "$PUB" "$tmp/pub"'
cat_di "$KEY"; chk "thiếu khoá giải mã: từ chối, giữ khoá công khai" '! bash "$SC" --cai-dat >/dev/null 2>&1 && [ ! -e "$KEY" ] && cmp -s "$PUB" "$tmp/pub"'
bash "$SC" --cai-dat --thay-khoa >/dev/null 2>&1; chk "--thay-khoa: cặp mới, còn khoá công khai cũ" '! cmp -s "$PUB" "$tmp/pub" && cmp -s "$(find "$N/khoa-ky" -name "*.pub.cu-*")" "$tmp/pub" && kiem'
[ "$n_fail" = 0 ] && echo "ĐẠT hết" || { echo "TRƯỢT $n_fail ca"; exit 1; }
