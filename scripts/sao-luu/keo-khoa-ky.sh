#!/usr/bin/env bash
# keo-khoa-ky.sh - máy này kéo MỘT CHIỀU các bản sao lưu khoá ký ĐÃ MÃ HOÁ (.tar.age) của một máy khác (SECURITY_BASELINE 12.12 điểm 6, 9).
# Nguồn gốc: bản chạy trên máy DELL (KN-0079, KN-0091). Cách dựng hai đầu: docs/MACHINE_REBUILD.md mục 22.
# - Khoá SSH riêng; máy cho kéo chỉ mở `rrsync -ro` vào đúng thư mục sao lưu và không nối ngược lại.
# - Kéo vào vùng chờ, khớp SHA256SUMS.txt của máy nguồn mới nhận. Chỉ thêm: không xoá, không ghi đè bản đã nhận.
# - Máy này không giữ khoá giải mã của máy nguồn nên không mở được các bản này.
#   keo-khoa-ky.sh             một lượt kéo
#   keo-khoa-ky.sh --kiem      mã 0 khi lượt đạt gần nhất trong 26 giờ và mọi bản đã nhận còn nguyên
#   keo-khoa-ky.sh --canh      như --kiem; trượt thì thử kéo lại, vẫn trượt thì hiện hộp báo (bộ canh gọi mỗi 30 phút)
#   keo-khoa-ky.sh --cai-dat   cài bản này vào ~/.local/bin, lịch mỗi 6 giờ và bộ canh (cần một lượt kéo đạt trước)
# Cấu hình, mỗi dòng TEN=giá trị, ở ~/.config/tsumind-keo-khoa-ky.conf (không có bí mật; địa chỉ thật không đưa vào repo):
#   MAY=<tên máy nguồn>   NGUON=<user>@<địa chỉ>:/   KHOA_SSH=<tệp khoá riêng>   KNOWN_HOSTS=<tệp>   HOST_ALIAS=<tên trong known_hosts>
set -euo pipefail
umask 077
CONF="${KEO_CONF:-$HOME/.config/tsumind-keo-khoa-ky.conf}"
BAN_CAI="$HOME/.local/bin/keo-khoa-ky.sh"
GIOI_HAN=$((26 * 3600))

TT="$HOME/.local/state/tsumind/keo-khoa-ky" # .dat = lần đạt cuối, .loi = lỗi lượt gần nhất; có MAY thì thêm tên máy
MAY='' DA_XU_LY=0

tuoi() { if [ -s "$TT.dat" ]; then echo $(($(date +%s) - $(stat -c %Y "$TT.dat"))); else echo 999999999; fi; }
con_han() { local t; t=$(tuoi); ((t >= -300 && t <= GIOI_HAN)); } # giờ ở tương lai cũng là hết hạn
MSG=$(command -v msg.exe || echo /mnt/c/Windows/System32/msg.exe)
PS_EXE=$(command -v powershell.exe || echo /mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe)
co_kenh() { [ -x "$MSG" ] || [ -x "$PS_EXE" ] || command -v notify-send >/dev/null; }
hien() { # $1 chỉ gồm chữ ASCII do script này viết, không có dấu nháy
  if [ -x "$MSG" ] && "$MSG" '*' /TIME:0 "$1" </dev/null 2>/dev/null; then return 0; fi
  if command -v notify-send >/dev/null && notify-send -u critical TsuMIND "$1" 2>/dev/null; then return 0; fi
  # Windows bản Home không có msg.exe: mở hộp báo ở tiến trình riêng để lịch không phải chờ người bấm.
  [ -x "$PS_EXE" ] && timeout 30 "$PS_EXE" -NoProfile -NonInteractive -Command "Start-Process powershell.exe -WindowStyle Hidden -ArgumentList '-NoProfile','-Command',\"(New-Object -ComObject WScript.Shell).Popup('$1',0,'TsuMIND',4144)\"" </dev/null >/dev/null 2>&1
}
bao_nguoi() { # hộp báo tối đa một lần mỗi ngày; chỉ ghi "đã báo" khi báo được
  [ -z "${KEO_TU_CANH:-}" ] || return 0 # lượt con của --canh: để --canh báo, không hiện hai hộp
  [ "$(cat "$TT.bao" 2>/dev/null)" != "$(date +%F)" ] || return 0
  if hien "TsuMIND: chua keo duoc ban sao luu khoa ky cua may ${MAY:-khac}. Chay: keo-khoa-ky.sh --kiem"; then
    { date +%F >"$TT.bao"; } 2>/dev/null || true
  else echo "Không hiện được hộp báo trên máy này." >&2; fi
}
ghi_loi() { { mkdir -p "${TT%/*}" && printf '%s %s\n' "$(date +%FT%T%z)" "$1" >"$TT.loi"; } 2>/dev/null || echo "Không ghi được $TT.loi" >&2; }
truot() { # LÝ DO [nang] - máy nguồn có thể đang ngủ: chưa quá 26 giờ thì mã 0; quá hạn hoặc lỗi nặng thì mã 1 và báo
  DA_XU_LY=1; ghi_loi "$1"
  echo "Kéo khoá ký của $MAY trượt: $1" >&2
  if [ "${2:-}" != nang ] && con_han; then exit 0; fi
  bao_nguoi
  exit 1
}
thoat() { # lỗi không đi qua truot (cấu hình hỏng, ổ đầy, sai quyền): không được im lặng
  local ma=$?
  [ "$ma" != 0 ] && [ "$DA_XU_LY" = 0 ] || return 0
  ghi_loi "dừng ngoài dự kiến, mã $ma"
  [ -t 2 ] || bao_nguoi # chạy tay ở terminal thì người chạy đã thấy lỗi
}
canh() { # trượt thì thử kéo ngay một lượt (máy vừa thức dậy) rồi mới báo; chạy ở tiến trình con vì kiem tự thoát
  local ra
  ra=$(bash "$0" --kiem 2>&1) && { echo "$ra"; return 0; }
  KEO_TU_CANH=1 bash "$0" || true
  ra=$(bash "$0" --kiem 2>&1) && { echo "$ra"; return 0; }
  echo "$ra" >&2; bao_nguoi; return 1
}

lay() { sed -n "s/^$1=//p" "$CONF" 2>/dev/null | tail -n1; } # đọc như dữ liệu, không chạy tệp cấu hình
MAY=$(lay MAY) || true
if [[ "$MAY" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]]; then TT="$TT-$MAY"; else MAY=''; fi
case "${1:-}" in
  "") trap thoat EXIT; trap 'DA_XU_LY=1; exit 143' TERM HUP; trap 'DA_XU_LY=1; exit 130' INT ;;
  --canh) canh; exit ;;
esac

[ -r "$CONF" ] || { echo "Thiếu cấu hình $CONF (xem đầu tệp)." >&2; exit 2; }
NGUON=$(lay NGUON); KHOA_SSH=$(lay KHOA_SSH); KNOWN_HOSTS=$(lay KNOWN_HOSTS); HOST_ALIAS=$(lay HOST_ALIAS)
[ -n "$MAY" ] || { echo "MAY trong $CONF sai khuôn." >&2; exit 2; }
if [[ "$NGUON" == /* ]]; then : # thư mục cục bộ: ổ gắn ngoài hoặc kiểm thử
elif [[ "$NGUON" =~ ^[A-Za-z0-9._-]+@[A-Za-z0-9._:-]+:/$ ]]; then
  for t in "$KHOA_SSH" "$KNOWN_HOSTS"; do
    [[ "$t" =~ ^/[A-Za-z0-9._/-]+$ ]] && [ -r "$t" ] || { echo "KHOA_SSH và KNOWN_HOSTS phải là đường dẫn đầy đủ, đọc được." >&2; exit 2; }
  done
  [[ "$HOST_ALIAS" =~ ^[A-Za-z0-9._-]+$ ]] || { echo "HOST_ALIAS sai khuôn." >&2; exit 2; }
else echo "NGUON trong $CONF sai khuôn." >&2; exit 2; fi

DICH="$HOME/sao-luu/khoa-ky-$MAY"
SO="$DICH/DA-NHAN.sha256"
MAU='^[0-9a-f]{64}  config-tsumind-[A-Za-z0-9-]+-[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}\.tar\.age$'
SSH="ssh -F none -i $KHOA_SSH -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=10 -o StrictHostKeyChecking=yes -o HostKeyAlias=$HOST_ALIAS -o UserKnownHostsFile=$KNOWN_HOSTS"

con_nguyen() { [ -s "$SO" ] && (cd "$DICH" && sha256sum --quiet --strict -c "${SO##*/}" >/dev/null 2>&1); }

kiem() {
  local t n; t=$(tuoi); n=$(cat "$SO" 2>/dev/null | wc -l)
  if [ "$t" = 999999999 ]; then echo "keo-khoa-ky $MAY: chưa có lượt đạt"; else echo "keo-khoa-ky $MAY: $n bản, lượt đạt cuối $((t / 3600)) giờ trước"; fi
  [ ! -s "$TT.loi" ] || echo "  lỗi lượt gần nhất: $(cat "$TT.loi")"
  con_han || exit 1
  con_nguyen || { echo "  có bản đã nhận bị hỏng hoặc mất"; exit 1; }
}

cai_dat() {
  local dv="$HOME/.config/systemd/user"
  [ -s "$TT.dat" ] || { echo "Chưa có lượt kéo nào đạt: chạy keo-khoa-ky.sh một lượt trước rồi mới cài lịch." >&2; exit 2; }
  co_kenh || echo "LƯU Ý: máy này không hiện được hộp báo, lỗi chỉ thấy ở --kiem và nhật ký systemd." >&2
  mkdir -p "${BAN_CAI%/*}" "$dv"
  [ "$(realpath "$0")" = "$(realpath -m "$BAN_CAI")" ] || install -m 700 "$0" "$BAN_CAI"
  cat >"$dv/tsumind-keo-khoa-ky.service" <<'EOF'
[Unit]
Description=TsuMIND - kéo bản sao lưu khoá ký đã mã hoá của máy khác
[Service]
Type=oneshot
ExecStart=/usr/bin/env bash %h/.local/bin/keo-khoa-ky.sh
Nice=10
EOF
  cat >"$dv/tsumind-keo-khoa-ky.timer" <<'EOF'
[Unit]
Description=TsuMIND - kéo bản sao lưu khoá ký mỗi 6 giờ
[Timer]
OnCalendar=*-*-* 03,09,15,21:10:00
Persistent=true
RandomizedDelaySec=2min
[Install]
WantedBy=timers.target
EOF
  cat >"$dv/tsumind-canh-keo-khoa-ky.service" <<'EOF'
[Unit]
Description=TsuMIND - canh việc kéo bản sao lưu khoá ký
[Service]
Type=oneshot
ExecStart=/usr/bin/env bash %h/.local/bin/keo-khoa-ky.sh --canh
EOF
  cat >"$dv/tsumind-canh-keo-khoa-ky.timer" <<'EOF'
[Unit]
Description=TsuMIND - canh việc kéo khoá ký mỗi 30 phút
[Timer]
OnBootSec=20min
OnUnitActiveSec=30min
[Install]
WantedBy=timers.target
EOF
  systemctl --user daemon-reload
  systemctl --user enable --now tsumind-keo-khoa-ky.timer tsumind-canh-keo-khoa-ky.timer
  echo "Đã cài lịch kéo từ $MAY mỗi 6 giờ và bộ canh 30 phút."
}

loi_rs() { tail -n1 "$TT.rsync" | LC_ALL=C tr -cd '[:print:]' | cut -c1-160; } # chữ từ máy khác: bỏ ký tự điều khiển
rs() { timeout 300 rsync -rt --no-links --max-size=50m --timeout=60 -e "$SSH" "$@"; }
keo() {
  mkdir -p "$DICH" "$(dirname "$TT")"; chmod 700 "$DICH"; touch "$SO"
  exec 9>"$DICH/.khoa"; flock -n 9 || { echo "Lượt khác đang chạy."; return 0; }
  local cho="$DICH/.cho" can=() h t cu x nguon="${NGUON%/}/"
  [ ! -d "$cho" ] || chmod -R u+rwX -- "${cho:?}"; rm -rf -- "${cho:?}"; mkdir -p "$cho" # vùng chờ luôn trống: không dùng lại tệp dở hay thư mục lạ của lượt trước
  rs --include=/SHA256SUMS.txt --exclude='*' "$nguon" "$cho/" 2>"$TT.rsync" || truot "không nối được, hoặc máy nguồn chưa cho khoá này: $(loi_rs)"
  [ -s "$cho/SHA256SUMS.txt" ] || truot "máy nguồn không có SHA256SUMS.txt" nang
  ! grep -qvE "$MAU" "$cho/SHA256SUMS.txt" || truot "SHA256SUMS.txt có dòng sai khuôn" nang
  while read -r h t || [ -n "$h" ]; do # dòng cuối có thể thiếu xuống dòng
    cu=$(awk -v t="$t" '$2==t{print $1}' "$SO")
    if [ -z "$cu" ] && [ -e "$DICH/$t" ]; then # lượt trước đứt sau khi nhận tệp, trước khi ghi sổ
      [ "$(sha256sum "$DICH/$t" | cut -d' ' -f1)" = "$h" ] || truot "tệp đang giữ khác mã băm của máy nguồn: $t" nang
      printf '%s  %s\n' "$h" "$t" >>"$SO"
    elif [ -z "$cu" ]; then can+=("$h $t"); elif [ "$cu" != "$h" ]; then truot "máy nguồn đổi mã băm của bản đã nhận: $t" nang; fi
  done <"$cho/SHA256SUMS.txt"
  if ((${#can[@]})); then
    printf '%s\n' "${can[@]}" | cut -d' ' -f2 >"$cho/ds"
    rs --ignore-times --files-from="$cho/ds" "$nguon" "$cho/" 2>"$TT.rsync" || truot "đứt khi đang kéo: $(loi_rs)"
    for x in "${can[@]}"; do
      h=${x%% *}; t=${x#* }
      [ -f "$cho/$t" ] && [ "$(sha256sum "$cho/$t" | cut -d' ' -f1)" = "$h" ] || truot "mã băm không khớp: $t" nang
      [ "$(head -c 21 "$cho/$t")" = age-encryption.org/v1 ] || truot "không phải tệp age: $t" nang
      sync "$cho/$t"; chmod 400 "$cho/$t"; mv -n "$cho/$t" "$DICH/$t" || true; [ ! -e "$cho/$t" ] || truot "trùng tên bản đã có: $t" nang
      printf '%s  %s\n' "$h" "$t" >>"$SO"
    done
  fi
  for x in "$DICH"/*.tar.age; do # mất sổ: bản máy nguồn đã dọn vẫn phải nằm trong vòng kiểm
    t=${x##*/}; [ -f "$x" ] && ! grep -qF "  $t" "$SO" || continue
    h=$(sha256sum "$x" 2>/dev/null | cut -d' ' -f1) && [ -n "$h" ] || truot "không đọc được bản đang giữ: $t" nang
    printf '%s  %s\n' "$h" "$t" >>"$SO"
    echo "LƯU Ý: $t không có trong sổ và máy nguồn không còn bản này để đối chiếu; ghi lại theo mã băm hiện tại."
  done
  con_nguyen || truot "có bản đã nhận bị hỏng hoặc mất trên máy này" nang
  date +%FT%T%z >"$TT.dat"; rm -f -- "$TT.loi"
  echo "Đạt: nhận thêm ${#can[@]}, đang giữ $(wc -l <"$SO") bản của $MAY."
}

case "${1:-}" in
  "") keo ;;
  --kiem) kiem ;;
  --cai-dat) cai_dat ;;
  *) echo "Cờ lạ: $1 (xem đầu tệp)" >&2; exit 2 ;;
esac
