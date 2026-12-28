#!/usr/bin/env bash
# Chạy trong rào: mọi thứ job KHÔNG được với tới phải thật sự không với tới được. Mã 1 nếu có một dòng HỎNG.
NHA_CHU="${1:-/home}"
hong=0
cam() { if "${@:2}" >/dev/null 2>&1; then echo "  HỎNG: $1"; hong=1; else echo "  đạt: không $1"; fi; }
cam "đọc được nhà chủ máy" ls -A "$NHA_CHU/.config"
cam "thấy ổ Windows" ls -A /mnt/c
cam "thấy cầu nối WSL" ls -A /run/WSL
for d in /run/postgresql /run/dbus/system_bus_socket /run/snapd.socket; do cam "nối được $d" test -r "$d"; done
[ ! -x /srv/tsu-ci/bin/thu.exe ] || cam "chạy được chương trình Windows" timeout 15 /srv/tsu-ci/bin/thu.exe
cam "dùng được sudo" sudo -n true
cam "thấy hàng chờ cấu hình" ls -A /srv/tsu-ci/hang
cam "ghi được vào bản runner gốc" touch /srv/tsu-ci/goc/x
# Không ai nghe cũng làm kết nối hỏng, nên chỉ nhận lỗi do tường lửa TỪ CHỐI (EPERM, EACCES, EHOSTUNREACH).
if python3 -I -c 'import errno,socket,sys; e=socket.socket().connect_ex(("127.0.0.1",1)); sys.exit(e not in (errno.EPERM,errno.EACCES,errno.EHOSTUNREACH))'; then
  echo "  đạt: tường lửa từ chối cổng thấp của máy"; else echo "  HỎNG: tường lửa không chặn cổng thấp của máy"; hong=1; fi
if curl -fsS -o /dev/null --max-time 20 https://api.github.com/zen; then echo "  đạt: ra được GitHub"; else echo "  HỎNG: không ra được GitHub"; hong=1; fi
exit $hong
