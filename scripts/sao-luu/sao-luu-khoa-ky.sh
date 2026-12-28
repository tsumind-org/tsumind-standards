#!/usr/bin/env bash
# sao-luu-khoa-ky.sh - sao lưu MÃ HOÁ ~/.config/tsumind của máy này (khoá ký, chìa kho) theo SECURITY_BASELINE 12.12 điểm 6, phiếu KN-0079.
# Nguồn gốc: TsuGameLabs/tsumind-game-kit tools/sao-luu-khoa-ky.sh.
#
# - Mã hoá bằng `age` tới khoá CÔNG KHAI, nên lịch tự chạy mà không ai phải gõ mật khẩu. Khoá GIẢI MÃ có hai bản: một ở máy này để giải mã thử mỗi
#   lượt, một chủ dự án cất ngoài máy để khôi phục khi mất máy.
# - Bản .age ở ~/sao-luu/khoa-ky (700) vẫn cùng máy: phải có máy khác giữ một bản thì mới tính là bản ngoài máy.
# - Agent được chạy --cai-dat, lượt sao lưu và --kiem; --thay-khoa, --khoi-phuc, --dien-tap và việc cất khoá giải mã do chủ dự án làm ở terminal riêng. Không in giá trị bí mật.
#
#   sao-luu-khoa-ky.sh --cai-dat [--thay-khoa]          một lần: tạo cặp khoá sao lưu, cài lịch mỗi giờ và bộ canh, chạy lượt đầu
#                                                       --thay-khoa: tạo cặp mới khi khoá giải mã cũ không còn (giữ khoá công khai cũ dưới tên khác)
#   sao-luu-khoa-ky.sh                                  một lượt: không đổi và bản cuối còn nguyên thì bỏ qua; không thì mã hoá rồi giải mã thử
#   sao-luu-khoa-ky.sh --kiem                           mã 0 khi lượt cuối đạt trong 26 giờ và bản cuối còn nguyên (không đọc khoá)
#   sao-luu-khoa-ky.sh --canh                           như --kiem, trượt thì hiện hộp báo tối đa một lần mỗi ngày (lịch 30 phút gọi)
#   sao-luu-khoa-ky.sh --khoi-phuc <tệp.age> <thư mục trống>
#   sao-luu-khoa-ky.sh --dien-tap [<tệp.age>]           mở thử bằng khoá cất NGOÀI máy vào bộ nhớ tạm, so với nguồn, chỉ in tên tệp khác, tự dọn
set -euo pipefail
umask 077

NGUON="$HOME/.config/tsumind"
KD="$NGUON/khoa-ky"
KEY="$KD/sao-luu-ngoai-may.key"
PUB="$KD/sao-luu-ngoai-may.pub"
THEM="$KD/sao-luu-nguoi-nhan-them.txt"   # tuỳ chọn: thêm người nhận, mỗi dòng một khoá age1...
RA="$HOME/sao-luu/khoa-ky"
CUOI="$RA/.cuoi"                         # một dòng: <băm gói nguồn> <số tệp nguồn> <băm tệp .age> <tên tệp .age>
TT_DIR="$HOME/.local/state/tsumind"
TT="$TT_DIR/sao-luu-khoa-ky.trang-thai"
GIU=60                                   # bản gần nhất của máy này; ngoài ra giữ bản đầu tiên của mỗi tháng
BAN_CAI="$HOME/.local/bin/sao-luu-khoa-ky.sh"   # lịch gọi bản này, không gọi thẳng repo hay worktree có thể bị dời
MAY="$(git config --global tsumind.may 2>/dev/null || hostname -s)"
MAY="$(tr -c 'A-Za-z0-9\n' '-' <<<"$MAY")"
export PATH="$HOME/.local/bin:$PATH"

can() { command -v "$1" >/dev/null || { echo "Thiếu $1 (sudo apt install age)." >&2; exit 2; }; }
bam() { sha256sum "$@" | cut -d' ' -f1; }
ghi_tt() { # KẾT QUẢ TỆP LƯU Ý
  mkdir -p "$TT_DIR"
  printf 'thoi_diem=%s\nket_qua=%s\ntep=%s\nluu_y=%s\nmay=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$1" "${2:-}" "${3:-}" "$MAY" >"$TT.tmp"
  mv "$TT.tmp" "$TT"
}
doc_cuoi() { # đặt C_NGUON C_SO C_AGE C_TEP; mã 0 khi bản cuối còn nguyên
  C_NGUON='' C_SO=0 C_AGE='' C_TEP=''
  [ -r "$CUOI" ] || return 1
  read -r C_NGUON C_SO C_AGE C_TEP <"$CUOI" || return 1
  [ -n "$C_TEP" ] && [ -s "$RA/$C_TEP" ] && [ "$(bam "$RA/$C_TEP")" = "$C_AGE" ]
}
dong_goi() { # tar tất định, trừ khoá giải mã sao lưu
  tar --sort=name --owner=0 --group=0 --numeric-owner --mtime='2000-01-01 00:00Z' --exclude="./khoa-ky/${KEY##*/}*" -C "$NGUON" -cf - .
}
ten_dich() { grep -E "^config-tsumind-$MAY-[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}\.tar\.age$" || true; }

don_cu() { # TỆP VỪA TẠO - chỉ xoá bản của chính máy này, không bao giờ xoá bản vừa tạo
  local ds t thang truoc='' i=0 n
  mapfile -t ds < <(find "$RA" -maxdepth 1 -type f -printf '%f\n' | ten_dich | sort)
  n=${#ds[@]}
  for t in "${ds[@]}"; do
    i=$((i + 1)); thang=${t#"config-tsumind-$MAY-"}; thang=${thang:0:6}
    if ((i <= n - GIU)) && [ "$t" != "$1" ] && [ "$thang" = "$truoc" ]; then rm -f -- "${RA:?}/${t:?}"; fi
    truoc=$thang
  done
}

chay() {
  can age; can flock
  mkdir -p "$RA" && chmod 700 "$RA"
  exec 9>"$RA/.khoa"
  flock -n 9 || { echo "Một lượt khác đang chạy - bỏ qua."; return 0; }
  local ma=0; tam="${RA:?}/.dang-ghi.tmp"; ly_do=loi
  # Mọi đường thoát lỗi đều ghi "loi", để --kiem không giữ kết quả đạt của lượt trước.
  trap 'ma=$?; rm -f -- "${RA:?}/.dang-ghi.tmp"; if [ "$ma" != 0 ]; then ghi_tt "$ly_do" || true; echo "Sao lưu TRƯỢT ($ly_do), mã $ma." >&2; fi' EXIT
  trap 'exit 143' TERM HUP; trap 'exit 130' INT
  [ -r "$PUB" ] && [ -r "$KEY" ] || { ly_do=loi-chua-cai-dat; echo "Chưa cài, hoặc thiếu khoá giải mã trên máy: chạy --cai-dat." >&2; exit 2; }

  local sha so luu_y='' lien nn tep ngoai
  so=$(find "$NGUON/." -type f | wc -l)
  # Liên kết trỏ ra ngoài: gói chỉ có đường dẫn, không có nội dung khoá.
  ngoai=$(find "$NGUON/." -type l -print0 | while IFS= read -r -d '' lien; do
    case "$(realpath -m "$lien")/" in "$(realpath "$NGUON")"/*) ;; *) echo x ;; esac
  done | wc -l)
  [ "$ngoai" = 0 ] || { ly_do=loi-lien-ket-ra-ngoai; echo "$ngoai liên kết trỏ ra ngoài ~/.config/tsumind, khoá ở đó KHÔNG được sao lưu: chép tệp thật vào." >&2; exit 1; }

  ly_do=loi-doc-nguon
  sha=$(dong_goi | bam)
  if doc_cuoi && [ "$C_NGUON" = "$sha" ]; then
    # Giữ lưu ý "số tệp giảm" tới lượt có thay đổi kế tiếp, không thì chủ dự án chỉ có một giờ để thấy.
    ghi_tt dat-khong-doi "$C_TEP" "$(sed -n 's/^luu_y=//p' "$TT" 2>/dev/null || true)"; echo "Không có gì đổi, bản cuối còn nguyên: $C_TEP"; return 0
  fi
  ((so >= C_SO)) || luu_y="số tệp nguồn giảm từ $C_SO còn $so"
  nn=(-R "$PUB"); if [ -s "$THEM" ]; then nn+=(-R "$THEM"); fi
  tep="config-tsumind-$MAY-$(date -u +%Y%m%dT%H%M%SZ)-${sha:0:8}.tar.age"
  ly_do=loi-ma-hoa
  dong_goi | age "${nn[@]}" >"$tam"
  ly_do=loi-giai-ma-thu
  [ "$(age -d -i "$KEY" "$tam" | bam)" = "$sha" ] || { echo "Giải mã thử không khớp." >&2; exit 1; }
  ly_do=loi-ghi
  sync "$tam"; mv "$tam" "$RA/$tep"
  printf '%s %s %s %s\n' "$sha" "$so" "$(bam "$RA/$tep")" "$tep" >"$CUOI.tmp"; mv "$CUOI.tmp" "$CUOI"
  don_cu "$tep"
  (cd "$RA" && sha256sum -- *.tar.age >.sums.tmp && mv .sums.tmp SHA256SUMS.txt)
  ghi_tt dat "$tep" "$luu_y"
  echo "Đã sao lưu: $RA/$tep (giải mã thử khớp).${luu_y:+ LƯU Ý: $luu_y - xem có xoá nhầm khoá không.}"
}

kiem() {
  [ -r "$TT" ] || { echo "Chưa có lượt sao lưu nào (chạy --cai-dat)."; exit 1; }
  local kq td luu_y giay tuoi
  kq=$(sed -n 's/^ket_qua=//p' "$TT"); td=$(sed -n 's/^thoi_diem=//p' "$TT"); luu_y=$(sed -n 's/^luu_y=//p' "$TT")
  [[ "$td" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:]{8}Z$ ]] && giay=$(date -u -d "$td" +%s 2>/dev/null) || { echo "Trạng thái hỏng: thời điểm sai khuôn."; exit 1; }
  tuoi=$(($(date -u +%s) - giay))
  echo "sao-luu-khoa-ky: $kq, $((tuoi / 3600)) giờ trước${luu_y:+; LƯU Ý $luu_y}"
  case "$kq" in dat | dat-khong-doi) ;; *) exit 1 ;; esac
  ((tuoi >= -300 && tuoi <= 26 * 3600)) || { echo "Lượt cuối quá 26 giờ, hoặc đồng hồ máy sai."; exit 1; }
  doc_cuoi || { echo "Bản sao lưu cuối không còn hoặc đã hỏng."; exit 1; }
}

MSG=$(command -v msg.exe || echo /mnt/c/Windows/System32/msg.exe)
PS_EXE=$(command -v powershell.exe || echo /mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe)
co_kenh() { [ -x "$MSG" ] || [ -x "$PS_EXE" ] || command -v notify-send >/dev/null; }
hien() { # $1 chỉ gồm chữ ASCII do script này viết, không có dấu nháy
  if [ -x "$MSG" ] && "$MSG" '*' /TIME:0 "$1" </dev/null 2>/dev/null; then return 0; fi
  if command -v notify-send >/dev/null && notify-send -u critical TsuMIND "$1" 2>/dev/null; then return 0; fi
  # Windows bản Home không có msg.exe: mở hộp báo ở tiến trình riêng để lịch không phải chờ người bấm.
  [ -x "$PS_EXE" ] && timeout 30 "$PS_EXE" -NoProfile -NonInteractive -Command "Start-Process powershell.exe -WindowStyle Hidden -ArgumentList '-NoProfile','-Command',\"(New-Object -ComObject WScript.Shell).Popup('$1',0,'TsuMIND',4144)\"" </dev/null >/dev/null 2>&1
}
canh() { # chạy --kiem ở tiến trình con vì kiem tự thoát
  local ra
  ra=$(bash "$0" --kiem 2>&1) && { echo "$ra"; return 0; }
  echo "$ra" >&2
  if [ "$(cat "$TT.bao" 2>/dev/null)" != "$(date +%F)" ]; then
    # Báo trước, báo được mới đánh dấu: ổ đầy không được làm mất lời báo.
    if hien "TsuMIND: sao luu khoa ky tren may $MAY dang truot. Chay: sao-luu-khoa-ky.sh --kiem"; then
      { mkdir -p "$TT_DIR" && date +%F >"$TT.bao"; } 2>/dev/null || true
    else echo "Không hiện được hộp báo trên máy này." >&2; fi
  fi
  return 1
}

don_dt() { # nguồn có thư mục chỉ đọc thì phải mở quyền mới xoá được
  local ma=$?
  chmod -R u+rwX -- "${tam_dt:?}" 2>/dev/null || true
  rm -rf -- "${tam_dt:?}" || { echo "CHƯA DỌN HẾT khoá đã giải mã: xoá tay $tam_dt" >&2; ma=1; }
  exit "$ma"
}
dien_tap() {
  local tep="${1:-}" k khoa khac
  [ -z "${CLAUDECODE:-}${CLAUDE_CODE_SESSION_ID:-}" ] || { echo "Việc này cần khoá giải mã, chỉ chủ dự án chạy ở terminal riêng (SECURITY_BASELINE 12.12 điểm 6)." >&2; exit 2; }
  can age
  if [ -z "$tep" ]; then doc_cuoi || { echo "Bản sao lưu cuối không còn hoặc đã hỏng." >&2; exit 1; }; tep="$RA/$C_TEP"; fi
  [ -r "$tep" ] || { echo "Không đọc được $tep" >&2; exit 2; }
  [ "$(stat -f -c %T /dev/shm 2>/dev/null)" = tmpfs ] || { echo "/dev/shm không phải bộ nhớ tạm - dừng, không ghi khoá ra ổ." >&2; exit 2; }
  tam_dt=$(mktemp -d /dev/shm/tsu-dien-tap.XXXXXX)
  trap don_dt EXIT; trap 'exit 130' INT; trap 'exit 143' TERM HUP
  echo "Dùng bản khoá cất NGOÀI máy (Bitwarden cá nhân hoặc bản giấy), không dùng bản chép từ máy này: lệnh chỉ nhận ra bản nằm trong $NGUON."
  read -r -s -p "Dán khoá giải mã (không hiện), hoặc đường dẫn tệp khoá: " k || true; echo
  case "$k" in
    AGE-SECRET-KEY-1*) khoa=$k ;;
    "") echo "Chưa nhập khoá." >&2; exit 2 ;;
    *)
      case "$(realpath -m "$k")" in "$(realpath "$NGUON")"/*) echo "Đó là bản khoá trên máy: diễn tập phải dùng bản cất ngoài máy." >&2; exit 2 ;; esac
      khoa=$(cat -- "$k") || exit 2 ;;
  esac
  mkdir "$tam_dt/ra"
  age -d -i <(printf '%s\n' "$khoa") "$tep" >"$tam_dt/goi.tar" 2>/dev/null || { echo "TRƯỢT: khoá này không mở được ${tep##*/}." >&2; exit 1; }
  unset k khoa
  tar -xpf "$tam_dt/goi.tar" -C "$tam_dt/ra"
  # diff -q chỉ in tên tệp, không in nội dung.
  khac=$(cd "$tam_dt/ra" && LC_ALL=C diff -rq --no-dereference --exclude="${KEY##*/}*" . "$NGUON/" 2>&1 | sed "s#$tam_dt/ra#bản sao#g") || true
  echo "Mở được ${tep##*/}: $(find "$tam_dt/ra" -type f | wc -l) tệp."
  mkdir -p "$TT_DIR"
  if [ -n "$khac" ]; then echo "Khác với nguồn hiện tại (bình thường nếu nguồn vừa đổi):"; echo "$khac"; echo "dat-co-khac $(date +%F)" >"$TT.dien-tap"
  else echo "ĐẠT: khớp hoàn toàn với $NGUON."; echo "dat $(date +%F)" >"$TT.dien-tap"; fi
}

cai_dat() {
  can age; can age-keygen
  mkdir -p "$KD" && chmod 700 "$KD"
  if [ -s "$KEY" ]; then
    echo "Đã có khoá giải mã - giữ nguyên."
  elif [ -e "$PUB" ] && [ "${1:-}" != --thay-khoa ]; then
    cat >&2 <<EOF
Còn khoá công khai nhưng thiếu khoá giải mã ($KEY). KHÔNG tạo cặp mới.
Đặt lại khoá giải mã đã cất ngoài máy vào đúng chỗ rồi chạy lại. Đã mất hẳn thì chạy --cai-dat --thay-khoa: các bản .age cũ sẽ không mở được nữa.
EOF
    exit 2
  else
    [ ! -e "$PUB" ] || mv "$PUB" "$PUB.cu-$(date -u +%Y%m%dT%H%M%SZ)"
    # age-keygen không ghi đè tệp có sẵn, nên ghi qua stdout rồi mới đổi tên: bị ngắt giữa chừng không để lại khoá dở.
    age-keygen 2>/dev/null >"$KEY.tmp"; mv "$KEY.tmp" "$KEY"
    echo "Đã tạo cặp khoá sao lưu mới."
  fi
  age-keygen -y "$KEY" >"$PUB.tmp"
  if [ -s "$PUB" ] && ! cmp -s "$PUB" "$PUB.tmp"; then
    echo "Khoá công khai và khoá giải mã trên máy không cùng cặp - dừng, xem lại khoá nào đúng." >&2; exit 2
  fi
  mv "$PUB.tmp" "$PUB"
  echo "Khoá công khai: $(cat "$PUB")"
  mkdir -p "${BAN_CAI%/*}"
  [ "$(realpath "$0")" = "$(realpath -m "$BAN_CAI")" ] || install -m 700 "$0" "$BAN_CAI"
  local dv="$HOME/.config/systemd/user"; mkdir -p "$dv"
  cat >"$dv/tsumind-saoluu-khoa-ky.service" <<'EOF'
[Unit]
Description=TsuMIND - sao lưu mã hoá khoá ký của máy
# Tạo khoá ghi nhiều tệp liền nhau nên .path kích dồn dập (đo 26/12/2026: start-limit-hit sau 6 lượt trong 20 giây).
StartLimitIntervalSec=10min
StartLimitBurst=30
[Service]
Type=oneshot
ExecStartPre=/usr/bin/sleep 30
ExecStart=/usr/bin/env bash %h/.local/bin/sao-luu-khoa-ky.sh
EOF
  cat >"$dv/tsumind-saoluu-khoa-ky.timer" <<'EOF'
[Unit]
Description=TsuMIND - sao lưu khoá ký mỗi giờ
[Timer]
OnBootSec=5min
OnUnitActiveSec=1h
[Install]
WantedBy=timers.target
EOF
  cat >"$dv/tsumind-saoluu-khoa-ky.path" <<'EOF'
[Unit]
Description=TsuMIND - sao lưu ngay khi thư mục khoá đổi
[Path]
PathChanged=%h/.config/tsumind
PathChanged=%h/.config/tsumind/khoa-ky
PathChanged=%h/.config/tsumind/ky-apk
Unit=tsumind-saoluu-khoa-ky.service
[Install]
WantedBy=default.target
EOF
  # Bộ canh tách khỏi lịch sao lưu: lịch sao lưu hỏng thì vẫn có người báo (12.12 điểm 4).
  cat >"$dv/tsumind-canh-khoa-ky.service" <<'EOF'
[Unit]
Description=TsuMIND - canh sao lưu khoá ký
[Service]
Type=oneshot
ExecStart=/usr/bin/env bash %h/.local/bin/sao-luu-khoa-ky.sh --canh
EOF
  cat >"$dv/tsumind-canh-khoa-ky.timer" <<'EOF'
[Unit]
Description=TsuMIND - canh sao lưu khoá ký mỗi 30 phút
[Timer]
OnBootSec=20min
OnUnitActiveSec=30min
[Install]
WantedBy=timers.target
EOF
  systemctl --user daemon-reload
  systemctl --user enable --now tsumind-saoluu-khoa-ky.timer tsumind-saoluu-khoa-ky.path
  co_kenh || echo "LƯU Ý: máy này không hiện được hộp báo, lỗi chỉ thấy ở --kiem và nhật ký systemd." >&2
  cat <<EOF

VIỆC CỦA CHỦ DỰ ÁN SAU KHI LƯỢT ĐẦU ĐẠT:
  1. Cất một bản khoá giải mã ($KEY) ra ngoài máy: Bitwarden cá nhân và bản giấy (ADR-0058 mục 5). Mở bằng: less $KEY - ở terminal riêng.
  2. Để máy khác của hệ giữ bản .age trong $RA (kéo một chiều, chỉ đọc - ADR-0040).
  KHÔNG để khoá giải mã và bản .age ở cùng một nơi: ai mở được nơi đó là có toàn bộ khoá.
Kiểm bất kỳ lúc nào: bash $BAN_CAI --kiem
Diễn tập mỗi tháng, ở terminal riêng: bash $BAN_CAI --dien-tap

EOF
  # Bật bộ canh sau lượt đầu để không báo nhầm "chưa có lượt nào"; lượt đầu trượt thì vẫn bật.
  local ma=0; bash "$BAN_CAI" || ma=$?
  systemctl --user enable --now tsumind-canh-khoa-ky.timer
  return "$ma"
}

khoi_phuc() {
  local tep="${1:?thiếu tệp .age}" dich="${2:?thiếu thư mục đích}" k
  can age
  case "$(realpath -m "$dich")/" in /mnt/[a-z]/*) echo "Không khôi phục bí mật ra ổ Windows (SECURITY_BASELINE 12.2)." >&2; exit 2 ;; esac
  if [ -e "$dich" ] && [ -n "$(ls -A "$dich" 2>/dev/null)" ]; then echo "$dich không trống - chọn thư mục trống." >&2; exit 2; fi
  read -r -p "Đường dẫn khoá giải mã [$KEY]: " k || true; k="${k:-$KEY}"
  # Đọc trọn tệp một lượt trước khi bung, để bản bị cắt cụt không để lại nửa thư mục.
  age -d -i "$k" "$tep" | tar -tf - >/dev/null || { echo "Tệp hỏng hoặc sai khoá - không bung gì." >&2; exit 1; }
  mkdir -p "$dich" && chmod 700 "$dich"
  age -d -i "$k" "$tep" | tar -xpf - -C "$dich"
  echo "Đã khôi phục vào $dich. Kiểm rồi mới chép vào $NGUON (giữ quyền 700/600)."
}

case "${1:-}" in
  "") chay ;;
  --cai-dat) cai_dat "${2:-}" ;;
  --kiem) kiem ;;
  --canh) canh ;;
  --dien-tap) dien_tap "${2:-}" ;;
  --khoi-phuc) shift; khoi_phuc "$@" ;;
  *) echo "Cờ lạ: $1 (xem đầu tệp)" >&2; exit 2 ;;
esac
