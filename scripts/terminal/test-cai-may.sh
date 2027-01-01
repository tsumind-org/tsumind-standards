#!/usr/bin/env bash
# test-cai-may.sh - kiểm cai-may.sh trên thư mục tạm (không đụng ~/.claude, ~/.local/bin, ~/.config).
set -uo pipefail
cd "$(dirname "$0")" || exit 2
t="$(mktemp -d)"; trap 'rm -rf "$t"' EXIT
export TSU_HOOKS_DIR="$t/hooks" TSU_BIN_DIR="$t/bin" TSU_TMUX_DIR="$t/tmux"
export TSU_CONFIG_DIR="$t/cfg" TSU_NHA="$t.gia" TSU_O_C="$t.gia/c"
export TSU_SETTINGS="$t.settings.json"; trap 'rm -rf "$t" "$t.settings.json"' EXIT   # cấu hình giả, để ngoài $t cho ca "không ghi gì"
echo '{"autoCompactWindow": 200000}' > "$TSU_SETTINGS"
export TSU_CAI_BO_KIEM_GIT=1  # test chạy được khi cây làm việc đang sửa dở; kiểm git có ca riêng bên dưới
# lệnh giả cho điều kiện tmux, để kết quả không phụ thuộc máy chạy test
mkdir -p "$t.gia"; trap 'rm -rf "$t" "$t.settings.json" "$t.gia"' EXIT
gia() { printf '#!/bin/sh\necho "%s"\n' "$2" > "$t.gia/$1"; chmod 755 "$t.gia/$1"; }
# giao diện đủ: starship giả, dòng nạp, phông, Windows Terminal đã đặt
wt="$t.gia/c/Users/u/AppData/Local/Packages/Microsoft.WindowsTerminal_x/LocalState"; mkdir -p "$wt" "$t.gia/c/Windows/Fonts"
: > "$t.gia/c/Windows/Fonts/JetBrainsMonoNerdFont-Regular.ttf"; echo 'eval "$(starship init bash)"' > "$t.gia/.bashrc"
echo '{"profiles":{"defaults":{"colorScheme":"One Half Dark","font":{"face":"JetBrainsMono NF","size":11}}}}' > "$wt/settings.json"
gia starship 0; gia tmux "tmux 3.4"; gia fzf 0; gia loginctl yes; export PATH="$t.gia:$PATH"
dat=0; truot=0
ok() { if [ "$2" = "$3" ]; then echo "ĐẠT  $1"; dat=$((dat+1)); else echo "TRƯỢT $1: muốn [$3], được [$2]"; truot=$((truot+1)); fi; }

bash -n cai-may.sh; ok "cú pháp cai-may.sh" $? 0
out=$(bash cai-may.sh --kiem 2>&1); rc=$?
ok "máy trống: --kiem thoát 1" "$rc" 1
case "$out" in *"THIẾU  $t/hooks/statusline.py"*) ok "báo THIẾU statusline.py" 1 1;; *) ok "báo THIẾU statusline.py" 0 1;; esac
ok "--kiem không ghi gì" "$(find "$t" -type f | wc -l)" 0

bash cai-may.sh >/dev/null 2>&1; ok "cài máy trống thoát 0" $? 0
ok "statusline.py đã cài, 700" "$(stat -c %a "$t/hooks/statusline.py")" 700
ok "tmux.conf đã cài, 644" "$(stat -c %a "$t/tmux/tmux.conf")" 644
bash cai-may.sh --kiem >/dev/null 2>&1; ok "sau khi cài: --kiem thoát 0" $? 0
nen() { # tên ca, nội dung cấu hình, mã thoát muốn
  printf '%s' "$2" > "$TSU_SETTINGS"
  out=$(bash cai-may.sh --kiem 2>&1); ok "ngưỡng nén $1: mã thoát" $? "$3"
  case "$out" in *"THIẾU  ngưỡng tự nén"*) c=1 ;; *) c=0 ;; esac; ok "ngưỡng nén $1: báo THIẾU" "$c" "$3"
}
nen "chưa đặt" '{}' 1
nen "300K" '{"autoCompactWindow": 300000}' 1
nen "tệp hỏng" '{hỏng' 1
nen "một mô hình để auto" '{"autoCompactWindow": 200000, "modelSettings": {"m": {"autoCompactWindow": "auto"}}}' 1
nen "đúng cả hai chỗ" '{"autoCompactWindow": 200000, "modelSettings": {"m": {"autoCompactWindow": 200000}, "n": {"effortLevel": "low"}}}' 0
moi() { # tên ca, mã thoát muốn
  bash cai-may.sh --kiem >/dev/null 2>&1; ok "$1" $? "$2"
}
for v in "tmux 3.2a" "tmux 2.9" "lạ"; do gia tmux "$v"; moi "$v: THIẾU" 1; done
for v in "tmux 3.3a" "tmux 3.10" "tmux next-3.7"; do gia tmux "$v"; moi "$v: đủ" 0; done
echo "{}" > "$t.gia/.bashrc"; moi "thiếu dòng nạp starship: THIẾU" 1; echo 'eval "$(starship init bash)"' > "$t.gia/.bashrc"; moi "đủ giao diện" 0
gia loginctl no; moi "chưa bật linger: THIẾU" 1; gia loginctl yes
# máy không có fzf: PATH chỉ còn lệnh hệ thống, trừ fzf
mkdir "$t.gia/he"; ln -s /usr/bin/* "$t.gia/he/" 2>/dev/null; rm -f "$t.gia/he/fzf" "$t.gia/he/tmux" "$t.gia/he/loginctl" "$t.gia/fzf"
cu="$PATH"; export PATH="$t.gia:$t.gia/he"; moi "thiếu fzf: THIẾU" 1; gia fzf 0; moi "có lại fzf: đủ" 0; export PATH="$cu"
if [ -e "$t/hooks/test-statusline.py" ]; then c=có; else c=không; fi; ok "không cài tệp test-*" "$c" không

echo "# sửa tay" >> "$t/hooks/statusline.py"
bash cai-may.sh --kiem >/dev/null 2>&1; ok "tệp sửa tay: --kiem thoát 1" $? 1
before=$(sha256sum "$t/hooks/statusline.py")
bash cai-may.sh >/dev/null 2>&1; ok "cài thường gặp LỆCH thì dừng (thoát 1)" $? 1
ok "...và không đè" "$(sha256sum "$t/hooks/statusline.py")" "$before"
bash cai-may.sh --de >/dev/null 2>&1; ok "--de thoát 0" $? 0
bash cai-may.sh --kiem >/dev/null 2>&1; ok "sau --de: --kiem thoát 0" $? 0
sl=("$t"/hooks/statusline.py.bak-*); ok "có đúng một bản sao lưu" "${#sl[@]}" 1
grep -q "sửa tay" "$t"/hooks/statusline.py.bak-*; ok "bản sao lưu giữ phần sửa tay" $? 0
# kiểm git: không bỏ qua ⇒ cây sạch thì qua, cây bẩn thì dừng (chỉ chạy được khi repo có git)
if git -C .. rev-parse --git-dir >/dev/null 2>&1; then
  sach=$(git status --porcelain -- . ../agent-hooks ../kiem-tai-khoan-may.sh | wc -l)
  if [ "$sach" = 0 ]; then
    t2="$(mktemp -d)"; TSU_CAI_BO_KIEM_GIT='' TSU_HOOKS_DIR="$t2/h" TSU_BIN_DIR="$t2/b" TSU_TMUX_DIR="$t2/t" bash cai-may.sh >/dev/null 2>&1
    ok "cây sạch + tệp đã theo dõi: cài thoát 0" $? 0; rm -rf "$t2"
  else echo "BỎ QUA ca git sạch (cây đang sửa dở)"; fi
fi

# ccx rm: gỡ tài khoản cuối cùng thật sự làm danh sách rỗng, không để tệp tạm, quyền 600
h="$t/home"; mkdir -p "$h/.config/cc"; echo "mot@example.com" > "$h/.config/cc/accounts.list"
HOME="$h" bash ./ccx rm 1 >/dev/null 2>&1; ok "ccx rm tài khoản cuối thoát 0" $? 0
ok "danh sách rỗng sau rm" "$(wc -c < "$h/.config/cc/accounts.list")" 0
cl=("$h"/.config/cc/*); ok "không sót tệp tạm" "${#cl[@]}" 1
ok "accounts.list quyền 600" "$(stat -c %a "$h/.config/cc/accounts.list")" 600
echo "--- $dat đạt, $truot trượt"; [ "$truot" = 0 ]
