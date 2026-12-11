#!/usr/bin/env bash
# test-tmux.sh - kiểm tmux.conf + can-xem trên máy chủ tmux RIÊNG (socket riêng), không đụng phiên đang chạy.
set -uo pipefail
cd "$(dirname "$0")" || exit 2
command -v tmux >/dev/null || { echo "BỎ QUA: thiếu tmux"; exit 0; }
sock="tsutest-$$"; T() { tmux -L "$sock" "$@"; }
trap 'T kill-server 2>/dev/null' EXIT
dat=0; truot=0
ok() { if [ "$2" = "$3" ]; then echo "ĐẠT  $1"; dat=$((dat+1)); else echo "TRƯỢT $1: muốn [$3], được [$2]"; truot=$((truot+1)); fi; }
co() { case "$2" in *"$3"*) echo "ĐẠT  $1"; dat=$((dat+1));; *) echo "TRƯỢT $1: thiếu [$3] trong [$2]"; truot=$((truot+1));; esac; }
khong() { case "$2" in *"$3"*) echo "TRƯỢT $1: thừa [$3]"; truot=$((truot+1));; *) echo "ĐẠT  $1"; dat=$((dat+1));; esac; }

for f in da can-xem nang; do bash -n "$f"; ok "cú pháp $f" $? 0; done
loi=$(T -f tmux.conf new-session -d -s a -x 200 -y 40 2>&1); ok "nạp tmux.conf không lỗi" "$loi" ""
T new-window -d -t a: ; T new-session -d -s b
ok "set-clipboard external" "$(T show -sv set-clipboard)" external
ok "allow-rename off" "$(T show -gwv allow-rename)" off
ok "monitor-activity off" "$(T show -gwv monitor-activity)" off
ok "nền thanh trong suốt" "$(T show -gv status-style)" "bg=default,fg=colour244"
ok "thanh ở dưới" "$(T show -gv status-position)" bottom
sr() { T display-message -p -t "$1" "$(T show -gv status-right)"; }
ok "status-right-length đủ chỗ cho hạn mức" "$(T show -gv status-right-length)" 200
co "status-right có hạn mức mọi tài khoản" "$(T show -gv status-right)" "statusline.py --tmux"
khong "chưa có gì cần xem" "$(sr a:1)" "cần xem"

# can-xem đặt cờ cho cửa sổ 2 (không ai đang nhìn: không client nào gắn vào)
p2=$(T display-message -p -t a:2 '#{pane_id}')
# shim: can-xem gọi "tmux" sẽ trúng máy chủ thử nghiệm
shim=$(mktemp -d); trap 'T kill-server 2>/dev/null; rm -rf "$shim"' EXIT
printf '#!/bin/sh\nexec %s -L %s "$@"\n' "$(command -v tmux)" "$sock" > "$shim/tmux"; chmod 755 "$shim/tmux"
cx() { TMUX_PANE="$p2" PATH="$shim:$PATH" ./can-xem "$@"; }
cx; ok "can-xem thoát 0" $? 0
ok "cờ @can_xem đã đặt" "$(T show -wv -t a:2 @can_xem)" 1
co "đếm 1 cần xem (thấy từ phiên khác)" "$(sr b:1)" "● 1 cần xem"
co "tab cửa sổ 2 có ●" "$(T display-message -p -t a:2 "$(T show -gv window-status-format)")" "● 2"
cx xoa
khong "can-xem xoa gỡ cờ" "$(sr b:1)" "cần xem"
cx
T select-window -t a:2
khong "chọn tới cửa sổ thì tự gỡ cờ" "$(sr b:1)" "cần xem"
TMUX_PANE='' ./can-xem; ok "ngoài tmux: im lặng thoát 0" $? 0
echo "--- $dat đạt, $truot trượt"; [ "$truot" = 0 ]
