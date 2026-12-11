#!/usr/bin/env bash
# test-cai-may.sh - kiểm cai-may.sh trên thư mục tạm (không đụng ~/.claude, ~/.local/bin, ~/.config).
set -uo pipefail
cd "$(dirname "$0")" || exit 2
t="$(mktemp -d)"; trap 'rm -rf "$t"' EXIT
export TSU_HOOKS_DIR="$t/hooks" TSU_BIN_DIR="$t/bin" TSU_TMUX_DIR="$t/tmux"
dat=0; truot=0
ok() { if [ "$2" = "$3" ]; then echo "ĐẠT  $1"; dat=$((dat+1)); else echo "TRƯỢT $1: muốn [$3], được [$2]"; truot=$((truot+1)); fi; }

bash -n cai-may.sh; ok "cú pháp cai-may.sh" $? 0
out=$(bash cai-may.sh --kiem 2>&1); rc=$?
ok "máy trống: --kiem thoát 1" "$rc" 1
case "$out" in *"THIẾU  $t/hooks/statusline.py"*) ok "báo THIẾU statusline.py" 1 1;; *) ok "báo THIẾU statusline.py" 0 1;; esac
ok "--kiem không ghi gì" "$(find "$t" -type f | wc -l)" 0

bash cai-may.sh >/dev/null 2>&1; ok "cài máy trống thoát 0" $? 0
ok "statusline.py đã cài, 755" "$(stat -c %a "$t/hooks/statusline.py")" 755
ok "tmux.conf đã cài, 644" "$(stat -c %a "$t/tmux/tmux.conf")" 644
bash cai-may.sh --kiem >/dev/null 2>&1; ok "sau khi cài: --kiem thoát 0" $? 0
[ -e "$t/hooks/test-statusline.py" ]; ok "không cài tệp test-*" $? 1

echo "# sửa tay" >> "$t/hooks/statusline.py"
bash cai-may.sh --kiem >/dev/null 2>&1; ok "tệp sửa tay: --kiem thoát 1" $? 1
before=$(sha256sum "$t/hooks/statusline.py")
bash cai-may.sh >/dev/null 2>&1; ok "cài thường gặp LỆCH thì dừng (thoát 1)" $? 1
ok "...và không đè" "$(sha256sum "$t/hooks/statusline.py")" "$before"
bash cai-may.sh --de >/dev/null 2>&1; ok "--de thoát 0" $? 0
bash cai-may.sh --kiem >/dev/null 2>&1; ok "sau --de: --kiem thoát 0" $? 0
ok "có đúng một bản sao lưu" "$(ls "$t/hooks" | grep -c '^statusline.py.bak-')" 1
grep -q "sửa tay" "$t"/hooks/statusline.py.bak-*; ok "bản sao lưu giữ phần sửa tay" $? 0
echo "--- $dat đạt, $truot trượt"; [ "$truot" = 0 ]
