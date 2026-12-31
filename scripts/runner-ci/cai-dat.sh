#!/usr/bin/env bash
# cai-dat.sh - dựng máy chạy CI dự phòng cho các repo Private (ADR-0064). Chủ máy chạy MỘT lần, chạy lại được:
#   sudo bash scripts/runner-ci/cai-dat.sh
# Thiết kế dựa trên runner CI của xanuicam/ubnd (đã đo trên WSL): tài khoản riêng không sudo, ẩn /home, /mnt, /run/WSL, tường lửa
# chặn localhost và mạng riêng. Khác: mỗi job một cấu hình dùng một lần (JIT) và một bản runner chép mới, không có khoá đăng ký lưu lại.
set -euo pipefail
PHIEN_BAN=2.339.1
SHA=54f810059f43463d2caf9d57fec2fc04fab8f57fd207c6d77be57ff7f07ba11f # linux-x64, từ ghi chú phát hành v2.339.1
GOC=/srv/tsu-ci
ND=tsu-ci
NGUON="$(cd "$(dirname "$(realpath "$0")")" && pwd)"

[ "$(id -u)" = 0 ] || { echo "Chạy bằng: sudo bash $0" >&2; exit 1; }
CHU="${SUDO_USER:?chạy bằng sudo từ tài khoản của chủ máy, không đăng nhập thẳng root}"
NHA_CHU="$(getent passwd "$CHU" | cut -d: -f6)"
[ "$(stat -c %a "$NHA_CHU")" = 700 ] || chmod 700 "$NHA_CHU"
# Luật tường lửa xét chủ gói SYN-ACK chỉ đúng ở mạng NAT và khi máy chủ không bật TCP Fast Open.
if command -v wslinfo >/dev/null 2>&1; then
  [ "$(wslinfo --networking-mode)" = nat ] || { echo "WSL không ở chế độ mạng nat - dừng" >&2; exit 1; }
fi
[ $(( $(cat /proc/sys/net/ipv4/tcp_fastopen) & 2 )) = 0 ] || { echo "TCP Fast Open phía máy chủ đang bật - dừng" >&2; exit 1; }

echo "1/6 Gói cần cho job"
thieu=""
for l in nft:nftables shellcheck:shellcheck age:age jq:jq git:git curl:curl zip:zip unzip:unzip; do command -v "${l%%:*}" >/dev/null 2>&1 || thieu="$thieu ${l##*:}"; done
[ -z "$thieu" ] || { apt-get update -q >/dev/null; DEBIAN_FRONTEND=noninteractive apt-get install -y -q $thieu >/dev/null; }

echo "2/6 Tài khoản $ND (không sudo, không nhóm phụ)"
id "$ND" >/dev/null 2>&1 || useradd --system --user-group --no-create-home --home-dir "$GOC/chay/nha" --shell /usr/sbin/nologin "$ND"
[ "$(id -nG "$ND")" = "$ND" ] || { echo "$ND đang ở nhóm phụ - dừng" >&2; exit 1; }

systemctl stop tsu-ci.path tsu-ci.service 2>/dev/null || true
install -d -m 755 "$GOC" "$GOC/bin"
install -d -m 750 -o root -g "$ND" "$GOC/goc"
install -d -m 755 -o root -g root "$GOC/chay"
# Chủ máy chỉ ghi được cấu hình một lần vào hàng chờ; tsu-ci không vào được.
install -d -m 730 -o root -g "$(id -gn "$CHU")" "$GOC/hang"

echo "3/6 Runner $PHIEN_BAN"
if [ "$(cat "$GOC/goc/.phien-ban" 2>/dev/null || true)" != "$PHIEN_BAN" ]; then
  tam="$(mktemp -d)"
  curl -fsSL -o "$tam/r.tar.gz" "https://github.com/actions/runner/releases/download/v$PHIEN_BAN/actions-runner-linux-x64-$PHIEN_BAN.tar.gz"
  echo "$SHA  $tam/r.tar.gz" | sha256sum -c - >/dev/null
  find "$GOC/goc" -mindepth 1 -delete
  tar -xzf "$tam/r.tar.gz" -C "$GOC/goc" --no-same-owner
  DOTNET_EnableDiagnostics=0 "$GOC/goc/bin/Runner.Listener" --version >/dev/null || { echo "runner không chạy được - thiếu thư viện" >&2; exit 1; }
  echo "$PHIEN_BAN" > "$GOC/goc/.phien-ban"
  chown -R root:"$ND" "$GOC/goc"; chmod -R u=rwX,g=rX,o= "$GOC/goc"
  rm -rf "$tam"
fi
install -m 755 -o root -g root "$NGUON/truoc-job.sh" "$NGUON/chay-mot-job.sh" "$NGUON/kiem-rao.sh" "$GOC/bin/"

# Một .exe thật để đo cầu nối Windows có bị chặn trong rào không.
exe=/mnt/c/Windows/System32/whoami.exe
[ ! -f "$exe" ] || install -m 755 -o root -g root "$exe" "$GOC/bin/thu.exe"

echo "4/6 Tường lửa và polkit"
cat > "$GOC/tuong-lua.nft" <<NFT
table inet tsu_ci
delete table inet tsu_ci
table inet tsu_ci {
  chain ra {
    type filter hook output priority 0; policy accept;
    meta skuid "$ND" fib daddr type local tcp dport 0-32767 reject with icmpx type admin-prohibited
    meta skuid "$ND" fib daddr type local meta l4proto udp reject with icmpx type admin-prohibited
    meta skuid "$ND" fib daddr type local tcp flags & (syn|ack) == syn ct mark set 0x74737531
    meta skuid "$ND" ip daddr { 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 169.254.0.0/16, 100.64.0.0/10 } reject with icmpx type admin-prohibited
    meta skuid "$ND" ip6 daddr { fc00::/7, fe80::/10 } reject with icmpx type admin-prohibited
    # Cổng cao: job chỉ nối được tới dịch vụ do chính nó mở (xét chủ của gói SYN-ACK).
    ct mark 0x74737531 tcp flags & (syn|ack) == (syn|ack) meta skuid "$ND" accept
    ct mark 0x74737531 tcp flags & (syn|ack) == (syn|ack) drop
    fib daddr type local tcp flags & (syn|ack) == (syn|ack) ct state invalid,untracked drop
  }
}
NFT
nft -f "$GOC/tuong-lua.nft"
cat > /etc/polkit-1/rules.d/10-tsu-ci.rules <<POL
// Do scripts/runner-ci/cai-dat.sh ghi: tài khoản CI không được làm gì qua polkit (linger, dịch vụ, máy).
polkit.addRule(function (action, subject) { if (subject.user == "$ND") return polkit.Result.NO; });
POL
chmod 644 /etc/polkit-1/rules.d/10-tsu-ci.rules

echo "5/6 Dịch vụ"
RAO="NoNewPrivileges=yes
CapabilityBoundingSet=
AmbientCapabilities=
ProtectSystem=strict
ProtectHome=yes
ProtectProc=invisible
InaccessiblePaths=-/mnt -/usr/lib/wsl -/run/WSL -/run/dbus -/run/user -/srv/ubnd-ci -/srv/tsu-ci/hang -/srv/tsu-ci/nhan
InaccessiblePaths=-/run/postgresql -/var/lib/postgresql -/etc/postgresql -/var/log/postgresql -/run/snapd.socket -/run/snapd-snap.socket
InaccessiblePaths=-/run/systemd/io.systemd.Manager -/run/systemd/io.systemd.Login -/run/systemd/io.systemd.Credentials
IPAddressDeny=10.0.0.0/8 172.16.0.0/12 192.168.0.0/16 169.254.0.0/16 100.64.0.0/10 fc00::/7 fe80::/10
PrivateTmp=yes
PrivateDevices=yes
ProtectKernelTunables=yes
ProtectKernelModules=yes
ProtectKernelLogs=yes
ProtectControlGroups=yes
ProtectClock=yes
ProtectHostname=yes
LockPersonality=yes
RestrictNamespaces=yes
RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6 AF_NETLINK
UMask=0077
RemoveIPC=yes"
cat > /etc/systemd/system/tsu-ci-tuong-lua.service <<UNIT
[Unit]
Description=Tường lửa của máy chạy CI tsu-ci
[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/usr/sbin/nft -f $GOC/tuong-lua.nft
[Install]
WantedBy=multi-user.target
UNIT
cat > /etc/systemd/system/tsu-ci.service <<UNIT
[Unit]
Description=Một job CI (tsu-ci, ADR-0064)
After=network-online.target tsu-ci-tuong-lua.service
Requires=tsu-ci-tuong-lua.service
[Service]
User=$ND
Group=$ND
ExecStartPre=+$GOC/bin/truoc-job.sh
ExecStart=$GOC/bin/chay-mot-job.sh
ExecStopPost=+/usr/bin/find $GOC/chay -mindepth 1 -delete
Environment=HOME=$GOC/chay/nha
Environment=TMPDIR=$GOC/chay/tam
# Không mở socket chẩn đoán .NET: một bước của job không nạp được mã vào Runner.Worker.
Environment=DOTNET_EnableDiagnostics=0
KillMode=control-group
TimeoutStopSec=2min
RuntimeMaxSec=2h
Nice=10
CPUWeight=20
IOWeight=20
# Không đặt MemoryHigh, giới hạn swap: chạm trần thì tiến trình ngốn nhất bị dừng và bước đó đỏ ngay. Bản trước bóp dần, job kẹt trong
# swap, kéo chậm cả máy tới khi GitHub mất liên lạc (31/12/2026, tsu-kenh #31). OOMPolicy=continue: runner còn sống để báo lỗi.
MemoryMax=4G
MemorySwapMax=512M
OOMPolicy=continue
TasksMax=4096
ReadWritePaths=-$GOC/chay
$RAO
UNIT
cat > /etc/systemd/system/tsu-ci.path <<UNIT
[Unit]
Description=Chờ cấu hình job cho tsu-ci
[Path]
PathExists=$GOC/hang/jit
[Install]
WantedBy=multi-user.target
UNIT
systemctl daemon-reload
systemctl enable --now tsu-ci-tuong-lua.service >/dev/null
systemctl restart tsu-ci-tuong-lua.service

echo "6/6 Đo rào chắn thật bằng tài khoản $ND"
props=(); while IFS= read -r d; do props+=(-p "$d"); done <<<"$RAO"
if ! systemd-run --quiet --wait --pipe --collect -p User="$ND" "${props[@]}" "$GOC/bin/kiem-rao.sh" "$NHA_CHU"; then
  systemctl disable --now tsu-ci.path >/dev/null
  echo "Rào chắn KHÔNG đạt - đã tắt máy chạy CI. Gửi các dòng trên cho phiên điều phối." >&2; exit 1
fi
# Đo NGOÀI rào: polkit phải từ chối tsu-ci tự bật linger, nếu không job dựng được dịch vụ người dùng ngoài rào.
# polkitd nạp luật mới không tức thì: thử lại vài lần.
for _ in 1 2 3 4 5; do
  rc=0; runuser -u "$ND" -- bash -c 'pkcheck --action-id org.freedesktop.login1.set-self-linger --process $$' >/dev/null 2>&1 || rc=$?
  [ "$rc" = 1 ] && break
  sleep 1
done
if [ "$rc" != 1 ]; then systemctl disable --now tsu-ci.path >/dev/null 2>&1 || true; echo "polkit KHÔNG từ chối $ND bật linger (pkcheck mã $rc) - không bật máy chạy CI" >&2; exit 1; fi
echo "  đạt: polkit từ chối $ND bật linger"
systemctl reset-failed tsu-ci.service tsu-ci.path 2>/dev/null || true
systemctl enable --now tsu-ci.path >/dev/null
echo "XONG. Phiên agent bật bộ điều phối bằng: python3 scripts/runner-ci/dieu-phoi.py --cai"
