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

[ "$FAIL" -eq 0 ] && { echo "KẾT QUẢ: đạt."; exit 0; } || { echo "KẾT QUẢ: $FAIL ca trượt."; exit 1; }
