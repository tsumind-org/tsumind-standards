#!/usr/bin/env bash
# Chạy bằng root trước mỗi job: kiểm lại rào, dọn tài khoản CI, dựng thư mục chạy mới, chuyển cấu hình một lần vào đó.
set -euo pipefail
GOC=/srv/tsu-ci
ND=tsu-ci

# Nhận cấu hình TRƯỚC: mv đổi tên, không đi theo liên kết, và lỗi ở bước sau không để lại tệp làm unit path kích lại mãi.
install -d -m 700 -o root -g root "$GOC/nhan"
rm -rf "$GOC/nhan/jit"
mv -T "$GOC/hang/jit" "$GOC/nhan/jit"
trap 'rm -rf "$GOC/nhan/jit"' EXIT
[ -f "$GOC/nhan/jit" ] && [ ! -L "$GOC/nhan/jit" ] || { echo "không có cấu hình job hợp lệ" >&2; exit 1; }

# Tường lửa nạp lại ở MỖI job: unit oneshot vẫn "active" sau khi ai đó xoá bảng.
if command -v wslinfo >/dev/null 2>&1; then [ "$(wslinfo --networking-mode)" = nat ] || { echo "WSL không ở mạng nat" >&2; exit 1; }; fi
[ $(( $(cat /proc/sys/net/ipv4/tcp_fastopen) & 2 )) = 0 ] || { echo "TCP Fast Open phía máy chủ đang bật" >&2; exit 1; }
nft -f "$GOC/tuong-lua.nft"
nft list table inet tsu_ci >/dev/null

# Không còn gì của job trước: linger, dịch vụ người dùng, tiến trình.
uid="$(id -u "$ND")"
loginctl disable-linger "$ND" 2>/dev/null || true
rm -f "/var/lib/systemd/linger/$ND"
systemctl stop "user@$uid.service" 2>/dev/null || true
pkill -KILL -u "$uid" || true
sleep 1
rc=0; pgrep -u "$uid" >/dev/null || rc=$?
[ "$rc" = 1 ] || { echo "còn tiến trình của $ND (pgrep mã $rc)" >&2; exit 1; }

# Cây thư mục thuộc root trong lúc chép, giao cho tsu-ci sau cùng.
# KHÔNG xoá chính thư mục chay: ReadWritePaths của unit biến nó thành điểm gắn, rm báo "Device or resource busy".
install -d -m 755 -o root -g root "$GOC/chay"
find "$GOC/chay" -mindepth 1 -delete
cp -a "$GOC/goc" "$GOC/chay/runner"
install -d -m 700 "$GOC/chay/nha" "$GOC/chay/tam"
install -m 400 -o "$ND" -g "$ND" "$GOC/nhan/jit" "$GOC/chay/jit"
chown -R "$ND:$ND" "$GOC/chay/runner" "$GOC/chay/nha" "$GOC/chay/tam"
chmod u=rwx,go= "$GOC/chay/runner"
chown "$ND:$ND" "$GOC/chay"
chmod 700 "$GOC/chay"
