#!/usr/bin/env bash
# Chạy bằng root trước mỗi job: thư mục chạy mới hoàn toàn, chuyển cấu hình một lần vào đó.
set -euo pipefail
GOC=/srv/tsu-ci
jit="$GOC/hang/jit"
[ -f "$jit" ] && [ ! -L "$jit" ] || { rm -rf "$jit"; echo "không có cấu hình job hợp lệ" >&2; exit 1; }
rm -rf "$GOC/chay"
install -d -m 700 -o tsu-ci -g tsu-ci "$GOC/chay" "$GOC/chay/nha" "$GOC/chay/tam"
cp -a "$GOC/goc" "$GOC/chay/runner"
chown -R tsu-ci:tsu-ci "$GOC/chay/runner"
chmod u=rwx,go= "$GOC/chay/runner"
install -m 400 -o tsu-ci -g tsu-ci "$jit" "$GOC/chay/jit"
rm -f "$jit"
