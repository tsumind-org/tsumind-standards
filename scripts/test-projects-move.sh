#!/usr/bin/env bash
# test-projects-move.sh - kiểm scripts/projects-move.py trên cây giả (không chạm ~/projects thật).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
S="$PWD/scripts/projects-move.py"
T=$(mktemp -d); T=$(cd "$T" && pwd -P); trap 'rm -rf "$T"' EXIT
export TSU_PROJECTS_ROOT="$T/projects" TSU_WORKTREES_ROOT="$T/worktrees" TSU_CLAUDE_PROJECTS="$T/claude" TSU_MOVE_LOG="$T/log"
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
R="$T/projects"; mkdir -p "$R" "$T/claude"
dat=0; truot=0
kiem() { local t="$1"; shift; if "$@" >/dev/null 2>&1; then dat=$((dat+1)); else echo "TRƯỢT: $t"; truot=$((truot+1)); fi; }
khong() { ! "$@"; }
chay() { python3 -I "$S" "$@"; }
tao() {  # $1 thư mục, $2 owner/repo; đã "đẩy" (có ref remote)
  git init -q -b main "$R/$1"; git -C "$R/$1" remote add origin "https://user:test-token-not-real@github.com/$2.git"
  git -C "$R/$1" -c user.email=t@t -c user.name=t -c commit.gpgsign=false commit -q --allow-empty -m init
  git -C "$R/$1" update-ref refs/remotes/origin/main HEAD
}
ma() { sed 's/[^A-Za-z0-9]/-/g' <<<"$1"; }

tao demo-cu Chu-So/Demo.Moi; tao vo/trong Chu-So/khac; tao cham Chu-So/.github
git -C "$R/demo-cu" worktree add -q -b feat/mot "$R/demo-wt"
git -C "$R/demo-cu" worktree add -q -b feat/hai "$R/demo-cu/.wt/hai" && echo .wt > "$R/demo-cu/.git/info/exclude"
git init -q "$R/khong-remote"; ln -s demo-cu "$R/lk"
mkdir -p "$T/claude/$(ma "$R/demo-cu")/memory" "$T/claude/$(ma "$R/demo-wt")"; echo nho > "$T/claude/$(ma "$R/demo-cu")/memory/M.md"

# 1. Kế hoạch chỉ đọc
truoc=$(find "$T" -not -path '*/.git/*' | sort)
kh=$(python3 -I "$S" 2>/dev/null)
kiem "kế hoạch không ghi gì" test "$truoc" = "$(find "$T" -not -path '*/.git/*' | sort)"
kiem "repo cần dời" grep -q "^CAN-DOI.$R/demo-cu.$R/Chu-So/Demo.Moi.1.2.0.0" <<<"$kh"
kiem "repo trong thư mục vỏ" grep -q "$R/vo/trong.$R/Chu-So/khac" <<<"$kh"
kiem "repo tên bắt đầu bằng dấu chấm" grep -q "$R/Chu-So/.github" <<<"$kh"
kiem "thiếu remote" grep -q "^THIEU-REMOTE.$R/khong-remote" <<<"$kh"
kiem "không lộ thông tin đăng nhập" khong grep -q test-token <<<"$kh"
kiem "bỏ symlink" khong grep -q "$R/lk" <<<"$kh"

# 2. Các lý do chặn
kiem "--ghi thiếu --doi" khong chay --ghi
kiem "chạy thử đạt" chay --doi "$R/demo-cu"
kiem "chạy thử không dời" test -d "$R/demo-cu/.git"
LD="chỉ còn phiếu bàn giao đã rà"
touch "$R/demo-wt/moi"; kiem "chặn khi worktree có tệp chưa theo dõi" khong chay --doi "$R/demo-cu" --ghi
kiem "đã rà tệp chưa theo dõi thì chạy thử đạt" chay --doi "$R/demo-cu" --da-ra "$LD"
kiem "--da-ra lý do quá ngắn" khong chay --doi "$R/demo-cu" --da-ra ok
git -C "$R/demo-wt" add moi; kiem "tệp đang sửa luôn chặn, kể cả --da-ra" khong chay --doi "$R/demo-cu" --ghi --da-ra "$LD"
git -C "$R/demo-wt" reset -q; rm "$R/demo-wt/moi"
git -C "$R/vo/trong" -c user.email=t@t -c user.name=t -c commit.gpgsign=false commit -q --allow-empty -m chua-day
kiem "chặn khi còn commit chưa đẩy" khong chay --doi "$R/vo/trong" --ghi
kiem "đã rà commit chưa đẩy thì chạy thử đạt" chay --doi "$R/vo/trong" --da-ra "$LD"
(cd "$R/demo-cu" && exec sleep 60) & p=$!; sleep 0.3
kiem "chặn khi có tiến trình đang dùng" khong chay --doi "$R/demo-cu" --ghi --da-ra "$LD"; kill $p; wait $p 2>/dev/null || true
mkdir -p "$R/Chu-So/Demo.Moi"; kiem "chặn khi đích đã có" khong chay --doi "$R/demo-cu" --ghi; rmdir "$R/Chu-So/Demo.Moi"
kiem "chặn symlink" khong chay --doi "$R/lk" --ghi
kiem "chặn repo thiếu remote" khong chay --doi "$R/khong-remote" --ghi

# 3. Lỗi giữa chừng thì tự hoàn tác
touch "$T/log"; kiem "lỗi ghi nhật ký trả mã khác 0" khong chay --doi "$R/demo-cu" --ghi; rm "$T/log"
kiem "hoàn tác: repo ở chỗ cũ" test -d "$R/demo-cu/.git" -a ! -L "$R/demo-cu"
kiem "hoàn tác: worktree còn chạy" git -C "$R/demo-wt" status
kiem "hoàn tác: bộ nhớ còn" test -f "$T/claude/$(ma "$R/demo-cu")/memory/M.md"

# 4. Dời thật, giữ nguyên tệp chưa theo dõi
touch "$R/demo-cu/phieu.md"
kiem "dời thật" chay --doi "$R/demo-cu" --ghi --da-ra "$LD"
kiem "tệp chưa theo dõi đi theo" test -f "$R/Chu-So/Demo.Moi/phieu.md"
kiem "repo ở chỗ mới" git -C "$R/Chu-So/Demo.Moi" status
kiem "worktree ở chỗ mới" git -C "$T/worktrees/Chu-So/Demo.Moi/feat-mot" status
kiem "worktree lồng đi theo repo" git -C "$R/Chu-So/Demo.Moi/.wt/hai" status
kiem "git thấy đúng worktree" grep -q "$T/worktrees/Chu-So/Demo.Moi/feat-mot" <<<"$(git -C "$R/Chu-So/Demo.Moi" worktree list)"
kiem "đường dẫn cũ còn dùng được" git -C "$R/demo-cu" status
kiem "symlink cũ hơn vẫn tới nơi" git -C "$R/lk" status
kiem "bộ nhớ Claude đi theo" test -f "$T/claude/$(ma "$R/Chu-So/Demo.Moi")/memory/M.md"
kiem "chạy lại: đã đúng chỗ" chay --doi "$R/Chu-So/Demo.Moi"

# 5. Hoàn tác theo nhật ký
kiem "hoàn tác" chay --hoan-tac "$(find "$T/log" -name '*.json')"
kiem "repo về chỗ cũ" test -d "$R/demo-cu/.git" -a ! -L "$R/demo-cu"
kiem "worktree về chỗ cũ" git -C "$R/demo-wt" status
kiem "bộ nhớ về chỗ cũ" test -f "$T/claude/$(ma "$R/demo-cu")/memory/M.md"

# 6. Lỗi git không được coi là sạch
nk=$(find "$T/log" -name '*.json')
echo x > "$R/demo-cu/theo-doi"; git -C "$R/demo-cu" add theo-doi; cp "$R/demo-cu/.git/index" "$T/index"; echo hong > "$R/demo-cu/.git/index"
kiem "chặn khi git status lỗi" khong chay --doi "$R/demo-cu" --ghi --da-ra "$LD"
kiem "git status lỗi: repo còn nguyên chỗ" test -d "$R/demo-cu/.git" -a ! -L "$R/demo-cu"
cp "$T/index" "$R/demo-cu/.git/index"; git -C "$R/demo-cu" reset -q; rm "$R/demo-cu/theo-doi" "$R/demo-cu/phieu.md"
git -C "$R/demo-cu" checkout -q --detach; git -C "$R/demo-cu" -c user.email=t@t -c user.name=t -c commit.gpgsign=false commit -q --allow-empty -m roi
kiem "chặn commit chưa đẩy trên HEAD tách rời" khong chay --doi "$R/demo-cu"
git -C "$R/demo-cu" checkout -q main

# 7. Hoàn tác kiểm hiện trạng trước, không báo thành công sai
kiem "hoàn tác lần hai bị chặn" khong chay --hoan-tac "$nk"
rm -r "$T/log"; kiem "dời lại" chay --doi "$R/demo-cu" --ghi
nk=$(find "$T/log" -name '*.json'); rm "$R/demo-cu"; git init -q "$R/demo-cu"
kiem "chặn khi đường cũ có repo khác" khong chay --hoan-tac "$nk"
kiem "bị chặn thì worktree vẫn ở chỗ mới" git -C "$T/worktrees/Chu-So/Demo.Moi/feat-mot" status
rm -r "$R/demo-cu"; echo '{"doi": []}' > "$T/la.json"
kiem "nhật ký thiếu khoá" khong chay --hoan-tac "$T/la.json"
kiem "nhật ký thiếu khoá không văng traceback" khong grep -q Traceback <<<"$(chay --hoan-tac "$T/la.json" 2>&1 || true)"
mkdir "$T/ngoai"; printf '{"ten":"a/b","repo_cu":"%s","repo_moi":"%s","worktree_cu":[],"doi":[["%s","%s"]],"lien":[]}' "$T/ngoai2" "$T/ngoai" "$T/ngoai2" "$T/ngoai" > "$T/la.json"
kiem "nhật ký trỏ ngoài phạm vi" khong chay --hoan-tac "$T/la.json"
kiem "ngoài phạm vi thì không đổi tên" test -d "$T/ngoai"
# Thư mục cha chỉ đọc: báo từng bước không lùi được, không văng traceback (bỏ qua khi chạy bằng root)
if [[ $EUID != 0 ]]; then
  chmod 500 "$R/Chu-So"; ra="$(chay --hoan-tac "$nk" 2>&1)" && ma_ra=0 || ma_ra=$?; chmod 700 "$R/Chu-So"
  kiem "hoàn tác lỗi: mã khác 0" test "$ma_ra" != 0
  kiem "hoàn tác lỗi: nêu bước còn thiếu" grep -q "HOÀN TÁC THIẾU" <<<"$ra"
  kiem "hoàn tác lỗi: không văng traceback" khong grep -q Traceback <<<"$ra"
  kiem "hoàn tác lỗi: repo còn ở chỗ mới" git -C "$R/Chu-So/Demo.Moi" status
fi
kiem "hoàn tác dở dang, symlink đã gỡ: chạy lại xong nốt" chay --hoan-tac "$nk"
kiem "worktree chạy sau hoàn tác" git -C "$R/demo-wt" status
# Lần trước sửa worktree lỗi: .git của worktree còn trỏ chỗ mới đã không còn
sed -i "s#$R/demo-cu/#$R/Chu-So/Demo.Moi/#" "$R/demo-wt/.git"
kiem "dựng ca: worktree đang gãy" khong git -C "$R/demo-wt" status
kiem "thư mục đã về, worktree gãy: chạy lại sửa được" chay --hoan-tac "$nk"
kiem "worktree chạy sau lần sửa" git -C "$R/demo-wt" status
kiem "mọi thứ đã xong thì vẫn bị chặn" khong chay --hoan-tac "$nk"

# 8. Đích chồng nhau và submodule ở worktree phụ
tao Long Long/Long; kiem "chặn đích nằm trong nguồn" khong chay --doi "$R/Long"
tao trung Chu-So/trung; git -C "$R/trung" worktree add -q -b x/y "$R/w1"; git -C "$R/trung" worktree add -q -b x-y "$R/w2"
kiem "chặn hai worktree cùng đích" khong chay --doi "$R/trung"
tao con Chu-So/con; tao co-sm Chu-So/co-sm; git -C "$R/co-sm" worktree add -q -b sm "$R/wsm"
kiem "worktree chưa có submodule thì đạt" chay --doi "$R/co-sm"
git -C "$R/wsm" -c protocol.file.allow=always submodule --quiet add "$R/con" sm 2>/dev/null
git -C "$R/wsm" -c user.email=t@t -c user.name=t -c commit.gpgsign=false commit -q -m sm
git -C "$R/co-sm" update-ref refs/remotes/origin/sm sm
kiem "chặn worktree phụ có submodule" grep -q 'worktree phụ có submodule' <<<"$(chay --doi "$R/co-sm" 2>&1 || true)"

echo "test-projects-move: đạt $dat, trượt $truot"
(( truot == 0 ))
