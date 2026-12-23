#!/usr/bin/env bash
# Kiểm thử scripts/don-ban-build.sh trong một repo tạm (không đụng repo thật).
set -u
AQUI="$(cd "$(dirname "$0")" && pwd)"
SCRIPT="$AQUI/don-ban-build.sh"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/test-dbb.XXXXXX")" || exit 2
trap 'rm -rf -- "$TMP"' EXIT
FAIL=0
ok()  { echo "  ĐẠT   $1"; }
bad() { echo "  TRƯỢT $1"; FAIL=$((FAIL + 1)); }
co()  { [ -e "$1" ] && ok "$2" || bad "$2"; }
khong() { [ ! -e "$1" ] && ok "$2" || bad "$2"; }

taodu() { # $1 = thư mục, $2 = KB
  mkdir -p "$1"; head -c $(( $2 * 1024 )) /dev/zero > "$1/f.bin"
  touch -d '3 hours ago' "$1/f.bin" "$1"
}

cd "$TMP" && git init -q repo && cd repo || exit 2
git config user.email t@t; git config user.name t; git config core.hooksPath /dev/null
printf 'target/\nnode_modules/\ndist/\nbin/\nobj/\n.env\n' > .gitignore
printf '[package]\nname="x"\n' > Cargo.toml
printf '{}' > package.json
printf '<Project/>' > a.csproj
taodu target 2048
taodu node_modules 2048
taodu bin 2048
taodu obj 2048
taodu dist 2048
taodu sub/target 2048                 # target KHÔNG cạnh Cargo.toml
mkdir -p tracked-build; head -c 2097152 /dev/zero > tracked-build/x.bin
printf 'KEY=gia-tri-gia\n' > .env
mkdir -p build && head -c 2097152 /dev/zero > build/theo-doi.bin   # build có tệp được git theo dõi
git add -A -f build Cargo.toml package.json a.csproj .gitignore tracked-build >/dev/null 2>&1; git commit -qm init

echo "[1] --kiem chỉ đọc"
out=$(bash "$SCRIPT" --kiem 2>&1)
echo "$out" | grep -q 'lệnh xoá' && ok "in lệnh xoá cụ thể" || bad "in lệnh xoá cụ thể"
echo "$out" | grep -q 'sub/target' && bad "liệt kê target không cạnh Cargo.toml" || ok "bỏ qua target không cạnh Cargo.toml"
echo "$out" | grep -q 'tracked-build' && bad "liệt kê thư mục không bị bỏ qua" || ok "bỏ qua thư mục không bị gitignore"
echo "$out" | grep -qE '(^| )build$' && bad "liệt kê build có tệp git theo dõi" || ok "bỏ qua build có tệp git theo dõi"
co target/f.bin "--kiem không xoá target"; co .env "--kiem không đụng .env"

echo "[2] --ap-dung không có --yes bị từ chối"
bash "$SCRIPT" --ap-dung >/dev/null 2>&1; [ $? -eq 2 ] && ok "mã thoát 2" || bad "mã thoát 2"
co target/f.bin "chưa xoá gì"

echo "[3] thư mục vừa ghi (dưới 120 phút) được giữ"
taodu dist 2048; touch dist/f.bin
bash "$SCRIPT" --ap-dung --yes >/dev/null 2>&1
co dist/f.bin "dist vừa ghi được giữ"

echo "[4] --ap-dung --yes xoá đúng thứ cần xoá"
khong target "xoá target"; khong node_modules "xoá node_modules"; khong bin "xoá bin"; khong obj "xoá obj"
co .env "giữ .env"; co tracked-build/x.bin "giữ thư mục git theo dõi"; co build/theo-doi.bin "giữ build có tệp theo dõi"
co sub/target/f.bin "giữ target không cạnh Cargo.toml"; co Cargo.toml "giữ Cargo.toml"

echo "[5] từ chối khi có tiến trình build chạy trong repo"
taodu target 2048
# tiến trình có comm = "node": tệp thực thi tên node (shebang) chạy với thư mục làm việc trong repo
printf '#!/bin/sh\nsleep 20\n' > "$TMP/node"; chmod +x "$TMP/node"
( cd "$TMP/repo" && "$TMP/node" ) & PID=$!
PID2=$PID
sleep 0.5
bash "$SCRIPT" --ap-dung --yes >/dev/null 2>&1; rc=$?
kill "$PID" "$PID2" 2>/dev/null; wait 2>/dev/null
[ $rc -eq 2 ] && ok "từ chối khi node chạy trong repo" || bad "từ chối khi node chạy trong repo (mã $rc)"
co target/f.bin "không xoá lúc đang build"

echo "[6] ngoài repo git"
( cd "$TMP" && bash "$SCRIPT" --kiem >/dev/null 2>&1 ); [ $? -eq 2 ] && ok "từ chối ngoài repo" || bad "từ chối ngoài repo"

echo "[7] --do-o chạy được và chỉ đọc"
bash "$SCRIPT" --do-o 2>&1 | grep -q 'Ổ WSL' && ok "in số đo ổ" || bad "in số đo ổ"

echo "[8] không xoá nhầm (LO-0064, rà độc lập PR #497)"
cd "$TMP" && git init -q r2 && cd r2 || exit 2
git config user.email t@t; git config user.name t; git config core.hooksPath /dev/null; git config commit.gpgsign false
printf 'wt/\ndist/\nartifacts/\nnode_modules/\n.next/\n' > .gitignore
git add .gitignore; git commit -qm init
git worktree add -q wt/a -b a >/dev/null 2>&1
taodu wt/a/dist 2048; git -C wt/a add -f dist/f.bin; git -C wt/a commit -qm dist; taodu wt/a/dist 2048   # tệp theo dõi ở worktree
taodu artifacts 2048; printf 'K=v\n' > artifacts/.env; touch -d '3 hours ago' artifacts/.env
taodu p1/artifacts 2048; mkdir -p p1/artifacts/a/b; : > p1/artifacts/a/b/khoa.jks; touch -d '3 hours ago' p1/artifacts/a/b/khoa.jks
taodu p2/artifacts 2048; mkdir -p p2/artifacts/a/b/c/d; : > p2/artifacts/a/b/c/d/moi                     # vừa ghi, nằm sâu
taodu p3/dist 2048; git init -q p3/dist/long
taodu p4/dist 2048; : > p4/dist/.env.example; touch -d '3 hours ago' p4/dist/.env.example
taodu node_modules 2048; mkdir -p node_modules/goi; : > node_modules/goi/mau.pem; touch -d '3 hours ago' node_modules/goi/mau.pem
taodu p5/dist 2048; git init -q p5/dist/node_modules/goi
taodu p6/artifacts 2048; git init -q --bare p6/artifacts/sao-luu
taodu p7/dist 2048; : > p7/dist/.envrc
taodu p8/dist 2048; : > p8/dist/id_ed25519
find p3 p5 p6 p7 p8 -exec touch -h -d '3 hours ago' {} +
printf 'rieng/\n' >> .gitignore; taodu rieng 2048; taodu $'rieng\n/dist' 2048   # tên có ký tự xuống dòng
out=$(bash "$SCRIPT" --ap-dung --yes 2>&1)
co p5/dist/f.bin "giữ thư mục build có repo trong node_modules lồng"; co p6/artifacts/f.bin "giữ thư mục build chứa repo bare"
co p7/dist/.envrc "giữ thư mục build có .envrc"; co p8/dist/id_ed25519 "giữ thư mục build có khoá SSH"
co rieng/f.bin "không xoá nhầm thư mục do tên có xuống dòng"
co wt/a/dist/f.bin "giữ dist trong worktree lồng nhau"
co artifacts/.env "giữ thư mục build có .env"; co p1/artifacts/a/b/khoa.jks "giữ thư mục build có keystore nằm sâu"
co p2/artifacts/f.bin "giữ thư mục có tệp sâu vừa ghi"; co p3/dist/long/.git "giữ thư mục build chứa repo"
grep -q 'GIỮ (tự xem rồi quyết)  artifacts ' <<< "$out" && ok "nói rõ lý do giữ" || bad "nói rõ lý do giữ"
khong p4/dist "vẫn xoá dist chỉ có .env.example"; khong node_modules "vẫn xoá node_modules có .pem mẫu"

[ "$FAIL" -eq 0 ] && { echo "KẾT QUẢ: đạt."; exit 0; } || { echo "KẾT QUẢ: $FAIL ca trượt."; exit 1; }
