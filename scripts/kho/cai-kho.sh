#!/usr/bin/env bash
# cai-kho.sh - cài hoặc cập nhật tsu-kho vào ~/.local/bin (ADR-0060). Không chạm khoá hay kho.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
for c in python3 age ssh-keygen openssl; do command -v "$c" >/dev/null || { echo "Thiếu $c (sudo apt install age openssh-client openssl)" >&2; exit 2; }; done
install -Dm755 "$here/tsu-kho.py" "$HOME/.local/bin/tsu-kho"
echo "Đã cài ~/.local/bin/tsu-kho. Lần đầu trên máy: xem scripts/kho/README.md mục 1."
