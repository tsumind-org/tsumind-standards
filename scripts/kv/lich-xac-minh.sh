#!/usr/bin/env bash
# lich-xac-minh.sh - mỗi tuần kiểm mọi token trong kho còn sống, trên máy điều phối (ADR-0058 mục 2 điểm 6, LM-134 A7). CHỈ ĐỌC nền tảng.
#   lich-xac-minh.sh cai    cài timer systemd người dùng: thứ Hai 08:37, chạy bù khi máy tắt
#   lich-xac-minh.sh kiem   mã 0 khi timer đang bật
#   lich-xac-minh.sh go     gỡ timer
# Timer gọi bản `tsu-kv` đã cài ở ~/.local/bin, không gọi repo có thể bị dời. Kết quả: `phase-context.py` nhắc ở đầu phiên điều phối;
# chi tiết (tên bó, không giá trị): journalctl --user -u tsumind-kv-xac-minh.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
UNIT="$HOME/.config/systemd/user"
TEN=tsumind-kv-xac-minh

cai() {
  [ -x "$HOME/.local/bin/tsu-kv" ] || { echo "Chưa cài tsu-kv: chạy scripts/kv/cai-kv.sh trước." >&2; exit 2; }
  # Bản cũ không ghi tệp trạng thái và dùng mã 1 cho cả "có bó cần sửa".
  cmp -s "$HERE/tsu-kv.py" "$HOME/.local/bin/tsu-kv" || { echo "tsu-kv đã cài khác bản trong repo: chạy scripts/kv/cai-kv.sh trước." >&2; exit 2; }
  mkdir -p "$UNIT"
  # Mã 3 = có bó cần sửa: đã ghi vào tệp trạng thái để nhắc, không phải lịch hỏng.
  cat >"$UNIT/$TEN.service" <<'EOF'
[Unit]
Description=TsuMIND - kiểm token trong kho còn sống (ADR-0058)
[Service]
Type=oneshot
TimeoutStartSec=300
SuccessExitStatus=3
ExecStart=%h/.local/bin/tsu-kv --tai-khoan may-dieu-phoi xac-minh
EOF
  cat >"$UNIT/$TEN.timer" <<'EOF'
[Unit]
Description=TsuMIND - kiểm token trong kho hằng tuần (ADR-0058)
[Timer]
OnCalendar=Mon *-*-* 08:37:00
Persistent=true
[Install]
WantedBy=timers.target
EOF
  systemctl --user daemon-reload
  systemctl --user enable --now "$TEN.timer"
  echo "Đã cài $TEN.timer: thứ Hai 08:37."
}

go() {
  systemctl --user disable --now "$TEN.timer" 2>/dev/null || true
  rm -f -- "$UNIT/$TEN.service" "$UNIT/$TEN.timer"
  systemctl --user daemon-reload
  echo "Đã gỡ $TEN.timer."
}

case "${1:-}" in
  cai | go) "$1" ;;
  kiem)
    if systemctl --user is-active --quiet "$TEN.timer"; then echo "$TEN.timer đang bật."; else echo "$TEN.timer chưa bật." >&2; exit 1; fi ;;
  *) sed -n '2,7p' "$0"; exit 2 ;;
esac
