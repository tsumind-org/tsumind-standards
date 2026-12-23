#!/usr/bin/env bash
# Kiểm thử scripts/kiem-may.sh bằng HOME, PATH và tệp cấu hình giả (không đọc cấu hình thật của máy).
set -u
SCRIPT="$(cd "$(dirname "$0")" && pwd)/kiem-may.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/test-kiem-may.XXXXXX")" || exit 2
trap 'rm -rf -- "$T"' EXIT
HONG=0
mkdir -p "$T/home" "$T/bin" "$T/usrbin"
for c in node npm dpkg-query; do printf '#!/bin/sh\n' > "$T/bin/$c"; done
printf '#!/bin/sh\nprintf "installed git\\ninstalled curl\\nconfig-files gh\\n"\n' > "$T/bin/dpkg-query"
printf '#!/bin/sh\nexit 1\n' > "$T/bin/pgrep"
printf '#!/bin/sh\n' > "$T/usrbin/gh"; chmod +x "$T"/bin/* "$T/usrbin/gh"
printf 'nameserver 1.1.1.1\n' > "$T/resolv"; printf '[network]\ngenerateResolvConf = false\n' > "$T/wsl"
printf 'git\ncurl\n' > "$T/apt"
cat > "$T/home/.gitconfig" <<'G'
[user]
 name = X
 email = x@example.com
 signingkey = /k.pub
[gpg]
 format = ssh
[gpg "ssh"]
 allowedSignersFile = /a
[commit]
 gpgsign = true
G
chay() { env -u GIT_CONFIG_GLOBAL -u XDG_CONFIG_HOME HOME="$T/home" PATH="$T/bin:/usr/bin:/bin" KIEM_MAY_RESOLV="$T/resolv" KIEM_MAY_WSLCONF="$T/wsl" \
  KIEM_MAY_USRBIN="$T/usrbin" "$@" bash "$SCRIPT" --apt-luu "$T/apt" 2>&1; }
ca() { # ca <mô tả> <mã> <chuỗi phải có> [biến=giá trị...]
  local ten="$1" ma="$2" chuoi="$3" ra rc; shift 3
  ra=$(chay "$@"); rc=$?
  if [ "$rc" -eq "$ma" ] && [[ "$ra" == *"$chuoi"* ]]; then echo "  ĐẠT   $ten"
  else echo "  TRƯỢT $ten (mã $rc)"; echo "$ra" | sed 's/^/        /'; HONG=$((HONG + 1)); fi
}
ca "máy đủ" 0 "KẾT QUẢ: 0 mục THIẾU"
printf 'nameserver 10.255.255.254\n' > "$T/r2"; ca "DNS dải riêng" 1 "THIẾU  DNS" KIEM_MAY_RESOLV="$T/r2"
ln -s "$T/resolv" "$T/r3"; ca "resolv.conf là symlink" 1 "là symlink" KIEM_MAY_RESOLV="$T/r3"
: > "$T/w2"; ca "wsl.conf chưa tắt sinh resolv" 1 "generateResolvConf" KIEM_MAY_WSLCONF="$T/w2"
ca "thiếu gh ở /usr/bin chỉ là LƯU Ý" 0 "LƯU Ý  gh" KIEM_MAY_USRBIN="$T/khong-co"
echo gh >> "$T/apt"; ca "gói đã gỡ (config-files) tính là vắng" 1 "apt: vắng gh"; printf 'git\ncurl\n' > "$T/apt"
sed -i 's/gpgsign = true/gpgsign = false/' "$T/home/.gitconfig"; ca "chưa bật ký commit" 1 "commit.gpgsign chưa bật"
[ "$HONG" -eq 0 ] && echo "KẾT QUẢ: đạt." || { echo "KẾT QUẢ: $HONG ca trượt."; exit 1; }
