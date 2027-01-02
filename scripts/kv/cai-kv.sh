#!/usr/bin/env bash
# cai-kv.sh - cài bộ kho bí mật cho máy agent (ADR-0007): bws ghim sha256 + tsu-kv + tsu-nhan-bi-mat (đường dự phòng).
# KHÔNG `curl | sh`. Tải bằng `gh release download` (HTTPS, repo chính thức bitwarden/sdk-sm), kiểm mã băm ghim trong bws.sha256
# VÀ tệp checksum của bản phát hành; lệch bất kỳ ⇒ dừng, không cài.
#   bash scripts/kv/cai-kv.sh            # cài/cập nhật
#   bash scripts/kv/cai-kv.sh --kiem     # chỉ kiểm bản đã cài khớp ghim
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
BIN="$HOME/.local/bin"; SHARE="$HOME/.local/share/tsumind"; CFG="$HOME/.config/tsumind"
V=$(sed -n 's/^BWS_VERSION=//p' "$HERE/bws.sha256")
ZIP="bws-x86_64-unknown-linux-gnu-$V.zip"
WANT=$(awk -v z="$ZIP" '$2==z{print $1}' "$HERE/bws.sha256")
WANT_BIN=$(awk '$2=="bws"{print $1}' "$HERE/bws.sha256")
[ -n "$V" ] && [ ${#WANT} = 64 ] && [ ${#WANT_BIN} = 64 ] || { echo "[cai-kv] bws.sha256 hỏng" >&2; exit 2; }
[ "$(uname -m)" = x86_64 ] || { echo "[cai-kv] chỉ ghim bản x86_64 - kiến trúc khác cần PR thêm mã băm" >&2; exit 2; }

if [ "${1:-}" = --kiem ]; then
  # So mã băm, không hỏi `bws --version`: tệp giả tự khai được phiên bản, và `bws` là tiến trình nhận access token.
  have=$(sha256sum "$BIN/bws" 2>/dev/null | cut -d' ' -f1 || true)
  [ "$have" = "$WANT_BIN" ] && { echo "[cai-kv] bws $V đúng ghim"; exit 0; }
  echo "[cai-kv] bws đã cài không khớp mã băm ghim của bản $V (hoặc chưa cài)" >&2; exit 1
fi

T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
gh release download "bws-v$V" --repo bitwarden/sdk-sm -D "$T" -p "$ZIP" -p "bws-sha256-checksums-$V.txt"
got=$(sha256sum "$T/$ZIP" | cut -d' ' -f1)
rel=$(awk -v z="$ZIP" '$2==z{print $1}' "$T/bws-sha256-checksums-$V.txt")
[ "$got" = "$WANT" ] && [ "$rel" = "$WANT" ] || { echo "[cai-kv] MÃ BĂM LỆCH (ghim/tự tính/bản phát hành khác nhau) - KHÔNG cài, báo chủ dự án" >&2; exit 3; }
mkdir -p "$T/x" && unzip -q -o "$T/$ZIP" bws -d "$T/x"
[ "$(sha256sum "$T/x/bws" | cut -d' ' -f1)" = "$WANT_BIN" ] || { echo "[cai-kv] mã băm tệp bws sau giải nén lệch dòng ghim - KHÔNG cài" >&2; exit 3; }
install -d -m 755 "$BIN"; install -m 755 "$T/x/bws" "$BIN/bws"
install -m 755 "$HERE/tsu-kv.py" "$BIN/tsu-kv"
install -m 755 "$HERE/tsu-nhan-bi-mat" "$BIN/tsu-nhan-bi-mat"
install -d -m 700 "$SHARE"; install -m 644 "$HERE/tsu-clip.ps1" "$SHARE/tsu-clip.ps1"
install -d -m 700 "$CFG" "$CFG/bws"; chmod 700 "$CFG"
if [ ! -f "$CFG/bws/config" ]; then
  "$BIN/bws" config -f "$CFG/bws/config" -o none server-base https://vault.bitwarden.com >/dev/null
  "$BIN/bws" config -f "$CFG/bws/config" -o none state-opt-out true >/dev/null
fi
chmod 600 "$CFG/bws/config"
echo "[cai-kv] đã cài: $("$BIN/bws" --version) (sha256 khớp ghim), tsu-kv, tsu-nhan-bi-mat, tsu-clip.ps1; cấu hình bws: US, không cache phiên"
# Timer hằng tuần ghi sẵn tên tài khoản: bản cũ gọi tài khoản đã bỏ thì tuần nào cũng trượt.
if [ -f "$HOME/.config/systemd/user/tsumind-kv-xac-minh.timer" ]; then
  bash "$HERE/lich-xac-minh.sh" cai || echo "[cai-kv] LƯU Ý: chưa cập nhật được lịch kiểm hằng tuần, chạy: bash scripts/kv/lich-xac-minh.sh cai" >&2
fi
