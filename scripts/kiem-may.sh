#!/usr/bin/env bash
# kiem-may.sh - kiểm CHỈ ĐỌC toolchain và cấu hình của máy agent mới dựng (MACHINE_REBUILD.md mục 18, KN-0071). Không cần sudo, không in bí mật.
#
#   scripts/kiem-may.sh [--apt-luu TỆP]   TỆP: danh sách `apt-mark showmanual` của máy cũ (mặc định ~/.local/share/tsumind/he-thong/apt-manual.txt)
#
# Mỗi dòng: OK | THIẾU | LƯU Ý. Mã thoát: 0 = không có THIẾU, 1 = có THIẾU, 2 = tham số sai.
# Biến cho test: KIEM_MAY_RESOLV, KIEM_MAY_WSLCONF, KIEM_MAY_USRBIN.
set -u
APT_LUU="$HOME/.local/share/tsumind/he-thong/apt-manual.txt"
while [ $# -gt 0 ]; do
  case "$1" in
    --apt-luu) APT_LUU="${2:-}"; shift ;;
    -h|--help) sed -n '2,8p' "$0"; exit 0 ;;
    *) echo "Tham số lạ: $1" >&2; exit 2 ;;
  esac
  shift
done
RESOLV="${KIEM_MAY_RESOLV:-/etc/resolv.conf}"; WSLCONF="${KIEM_MAY_WSLCONF:-/etc/wsl.conf}"; USRBIN="${KIEM_MAY_USRBIN:-/usr/bin}"
THIEU=0
ok()    { echo "OK     $1"; }
thieu() { echo "THIẾU  $1"; THIEU=$((THIEU + 1)); }
luu_y() { echo "LƯU Ý  $1"; }

# 1. DNS: máy chủ tên trong dải riêng bị tường lửa của dịch vụ chặn mà không báo.
if grep -qE '^nameserver[[:space:]]+(10\.|192\.168\.|172\.(1[6-9]|2[0-9]|3[01])\.)' "$RESOLV" 2>/dev/null; then
  thieu "DNS: $RESOLV trỏ máy chủ thuộc dải riêng"
elif grep -q '^nameserver' "$RESOLV" 2>/dev/null; then ok "DNS: máy chủ tên không thuộc dải riêng"
else thieu "DNS: $RESOLV không có nameserver"; fi
if [ -L "$RESOLV" ]; then thieu "DNS: $RESOLV là symlink - khởi động lại sẽ bị ghi đè"; fi
if tr -d '[:blank:]' 2>/dev/null < "$WSLCONF" | sed -n '/^\[network\]/I,/^\[/p' | grep -qi '^generateResolvConf=false'; then ok "wsl.conf: generateResolvConf = false"
else thieu "wsl.conf: chưa đặt generateResolvConf = false"; fi

# 2. Công cụ mà dịch vụ hệ thống gọi phải ở /usr/bin (ProtectHome=yes không thấy ~/.local/bin).
if [ -x "$USRBIN/gh" ]; then ok "gh có ở $USRBIN"; else luu_y "gh không ở $USRBIN - máy có runner/timer hệ thống gọi gh thì phải cài bằng apt"; fi

# 3. Gói apt so với danh sách của máy cũ.
if [ -r "$APT_LUU" ] && command -v dpkg-query >/dev/null 2>&1; then
  vang=$(comm -23 <(grep -vE '^(#|$)' "$APT_LUU" | sed 's/:[a-z0-9]*$//' | sort -u) <(dpkg-query -W -f='${db:Status-Status} ${Package}\n' | sed -n 's/^installed //p' | sort -u) | tr '\n' ' ')
  if [ -z "$vang" ]; then ok "apt: đủ gói theo danh sách máy cũ"; else thieu "apt: vắng ${vang% }"; fi
else luu_y "apt: không có danh sách máy cũ để so ($APT_LUU)"; fi
if pgrep -x apt-get >/dev/null 2>&1; then luu_y "apt-get đang chạy - chờ xong rồi kiểm lại"; fi

# 4. Node của Windows lọt vào PATH.
for c in node npm; do
  p=$(command -v "$c" 2>/dev/null || true)
  case "$p" in
    "") thieu "$c: không có trong PATH" ;;
    /mnt/*) thieu "$c: đang dùng bản Windows ($p)" ;;
    *) ok "$c: $p" ;;
  esac
done

# 5. Danh tính và ký commit đặt toàn cục.
for k in user.name user.email user.signingkey gpg.ssh.allowedSignersFile; do
  if [ -n "$(git config --global --get "$k" 2>/dev/null)" ]; then ok "git toàn cục: có $k"; else thieu "git toàn cục: chưa đặt $k"; fi
done
[ "$(git config --global --get gpg.format 2>/dev/null)" = ssh ] && ok "git toàn cục: gpg.format ssh" || thieu "git toàn cục: gpg.format chưa là ssh"
[ "$(git config --global --type=bool --get commit.gpgsign 2>/dev/null)" = true ] && ok "git toàn cục: commit.gpgsign" || thieu "git toàn cục: commit.gpgsign chưa bật"

echo "KẾT QUẢ: $THIEU mục THIẾU."
[ "$THIEU" -eq 0 ]
