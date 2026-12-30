#!/usr/bin/env bash
# test-keo-moi-repo.sh - kiểm scripts/keo-moi-repo.sh trên repo giả (không mạng, không chạm ~/projects thật).
set -uo pipefail
S="$(cd "$(dirname "$0")" && pwd)/keo-moi-repo.sh"
T="$(mktemp -d)"; trap 'rm -rf -- "${T:?}"' EXIT
export GIT_CONFIG_GLOBAL="$T/cfg" GIT_CONFIG_NOSYSTEM=1
git config --global user.name thu; git config --global user.email thu@example.invalid
git config --global init.defaultBranch main; git config --global commit.gpgsign false
P="$T/p"; dat=0; truot=0
ca() { if [ "$2" = "$3" ]; then dat=$((dat + 1)); else truot=$((truot + 1)); echo "TRƯỢT: $1: cần [$2], được [$3]"; fi; }
co() { if grep -qF -- "$2" <<<"$ra"; then dat=$((dat + 1)); else truot=$((truot + 1)); echo "TRƯỢT: $1: thiếu [$2] trong: $ra"; fi; }
tao() { # <owner/repo>: bản gốc 1 commit, clone, rồi bản gốc thêm 1 commit sửa a.txt và thêm moi.txt
  git init -q --bare "$T/goc/$1.git"; git clone -q "$T/goc/$1.git" "$T/nguon/$1" 2>/dev/null
  echo 1 >"$T/nguon/$1/a.txt"; git -C "$T/nguon/$1" add .; git -C "$T/nguon/$1" commit -qm 1; git -C "$T/nguon/$1" push -q origin HEAD:main
  git clone -q "$T/goc/$1.git" "$P/$1"
  echo 2 >"$T/nguon/$1/a.txt"; echo m >"$T/nguon/$1/moi.txt"; git -C "$T/nguon/$1" add .; git -C "$T/nguon/$1" commit -qm 2; git -C "$T/nguon/$1" push -q origin HEAD:main
}
h() { git -C "$P/$1" rev-parse "${2:-HEAD}"; }

tao o/cham; tao o/do; tao o/nhanh; tao o/rieng; tao o/trung; tao o/cay; tao o/la; tao "o/có cách"
echo "do" >"$P/o/do/a.txt"
git -C "$P/o/nhanh" switch -qc viec; echo v >"$P/o/nhanh/v.txt"; git -C "$P/o/nhanh" add .; git -C "$P/o/nhanh" commit -qm v
echo r >"$P/o/rieng/r.txt"; git -C "$P/o/rieng" add .; git -C "$P/o/rieng" commit -qm r
echo cua-toi >"$P/o/trung/moi.txt"
git -C "$P/o/cay" switch -qc viec; git -C "$P/o/cay" worktree add -q "$T/wt" main
echo x >"$P/o/la/khac.txt"
ln -s cham "$P/o/ten-cu"
truoc_rieng="$(h o/rieng)"; truoc_viec="$(h o/nhanh)"; truoc_cham="$(h o/cham)"

ra="$(bash "$S" --goc "$P" --thu)"; ca "thử: mã 1" 1 $?
ca "thử: không đổi HEAD" "$truoc_cham" "$(h o/cham)"
co "thử: báo sẽ kéo" "SE_KEO o/cham"
ra="$(bash "$S" --goc "$P")"; ca "chạy: mã 1 vì có repo cần xem" 1 $?
ca "chậm: đã tua nhanh" "$(h o/cham origin/main)" "$(h o/cham)"
ca "tên có dấu cách: đã tua nhanh" "$(h "o/có cách" origin/main)" "$(h "o/có cách")"
ca "đang sửa dở: nội dung giữ nguyên" "do" "$(cat "$P/o/do/a.txt")"; co "đang sửa dở: báo" "XEM o/do chậm 1, có 1 tệp đang sửa dở"
ca "nhánh việc: không đổi" "$truoc_viec" "$(h o/nhanh)"
ca "nhánh việc: vẫn ở nhánh việc" viec "$(git -C "$P/o/nhanh" symbolic-ref --short HEAD)"
ca "nhánh việc: main đã tua nhanh" "$(h o/nhanh origin/main)" "$(h o/nhanh main)"
ca "main có commit riêng: không đổi" "$truoc_rieng" "$(h o/rieng)"; co "main có commit riêng: báo" "XEM o/rieng main có 1 commit riêng, chậm 1"
ca "tệp mới trùng đường dẫn: giữ nguyên" cua-toi "$(cat "$P/o/trung/moi.txt")"; co "tệp trùng: báo" "XEM o/trung"
co "main mở ở worktree khác: báo" "XEM o/cay chậm 1, main đang mở ở worktree khác"
ca "tệp lạ không trùng: vẫn kéo" "$(h o/la origin/main)" "$(h o/la)"; ca "tệp lạ còn nguyên" x "$(cat "$P/o/la/khac.txt")"
co "symlink không tính" "8 repo: 0 đã mới, 4 vừa kéo, 0 sẽ kéo, 4 để nguyên cần xem, 0 không kiểm được."
rm -rf -- "${P:?}/o/do" "${P:?}/o/rieng" "${P:?}/o/trung" "${P:?}/o/cay"
ra="$(bash "$S" --goc "$P")"; ca "mọi repo đã mới: mã 0" 0 $?
mv "$T/goc/o/cham.git" "$T/goc/o/mat.git"
ra="$(bash "$S" --goc "$P")"; ca "không fetch được: mã 2" 2 $?; co "không fetch được: báo" "LOI o/cham"

# Các ca do rà độc lập nêu: tệp bị bỏ qua, refspec riêng, thẻ, nhánh chính đổi tên, hook, submodule, rebase dở, không có repo.
P="$T/p2"; tao o/env; tao o/refspec; tao o/ten; tao o/hook; tao o/rb; tao o/sub
day() { git -C "$T/nguon/$1" push -q origin HEAD:main; }
echo moi.txt >>"$P/o/env/.git/info/exclude"; echo bi-mat-gia >"$P/o/env/moi.txt"
r="$P/o/refspec"; git -C "$r" branch quy; git -C "$r" switch -q --detach; git -C "$r" config remote.origin.fetch '+refs/heads/*:refs/heads/*'
git -C "$r" config fetch.pruneTags true; git -C "$r" tag cua-toi; quy="$(h o/refspec quy)"
git -C "$T/nguon/o/ten" push -q origin HEAD:chinh; git -C "$T/goc/o/ten.git" symbolic-ref HEAD refs/heads/chinh
printf '#!/bin/sh\ntouch "%s/hook-chay"\n' "$T" >"$P/o/hook/.git/hooks/post-merge"; chmod +x "$P/o/hook/.git/hooks/post-merge"
mkdir "$P/o/rb/.git/rebase-merge"; rb="$(h o/rb)"
git -C "$T/nguon/o/sub" update-index --add --cacheinfo "160000,$(git -C "$T/nguon/o/sub" rev-parse HEAD),con"; mkdir "$T/nguon/o/sub/z"
for i in $(seq 4000); do : >"$T/nguon/o/sub/z/tep-ten-dai-de-day-ong-dan-$i"; done; git -C "$T/nguon/o/sub" add z; git -C "$T/nguon/o/sub" commit -qm s; day o/sub
mkdir -p "$P/o/wt"; echo "gitdir: /khong-co" >"$P/o/wt/.git"
ra="$(bash "$S" --goc "$P")"; ca "đợt 2: mã 1" 1 $?
ca "tệp bị bỏ qua: không bị ghi đè" bi-mat-gia "$(cat "$P/o/env/moi.txt")"; co "tệp bị bỏ qua: báo" "XEM o/env"
ca "refspec riêng: nhánh cục bộ còn nguyên" "$quy" "$(h o/refspec quy)"; ca "thẻ cục bộ còn" "$quy" "$(h o/refspec cua-toi)"
ca "refspec riêng: main vẫn tua nhanh" "$(git -C "$T/goc/o/refspec.git" rev-parse main)" "$(h o/refspec main)"
co "nhánh chính đổi tên: báo" "XEM o/ten nhánh chính trên GitHub là chinh"
ca "nhánh chính đổi tên: main cũ không bị dời" "$(git -C "$T/nguon/o/ten" rev-parse HEAD~1)" "$(h o/ten main)"
ca "hook của repo không chạy" khong "$([ -e "$T/hook-chay" ] && echo co || echo khong)"; co "repo có hook vẫn kéo" "KEO o/hook"
ca "rebase dở: để nguyên" "$rb" "$(h o/rb)"; co "rebase dở: báo" "đang dở thao tác git (rebase-merge)"
co "submodule: báo" "KEO o/sub 2 commit; có submodule"; co ".git là tệp: báo" "tách rời): o/wt"
tao o/thu; bash "$S" --goc "$P" --thu >/dev/null; ca "thử có repo sẽ kéo: mã 1" 1 $?
mkdir "$T/rong"; bash "$S" --goc "$T/rong" >/dev/null 2>&1; ca "không có repo: mã 2" 2 $?
bash "$S" --la >/dev/null 2>&1; ca "tham số lạ: mã 2" 2 $?
echo "test-keo-moi-repo: đạt $dat, trượt $truot"; [ "$truot" = 0 ]
