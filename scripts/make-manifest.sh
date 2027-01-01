#!/usr/bin/env bash
# make-manifest.sh - sinh MANIFEST.sha256 cho toàn bộ file quy ước.
#
# MANIFEST là thứ cho phép repo con phát hiện mình đã lệch bản quy ước nào,
# và phát hiện file bị sửa tay sau khi đồng bộ. Chỉ chạy ở PR phát hành, sau
# `thay-doi.py gom --ghi` (docs/VERSIONING.md mục 1.1).
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

SHA_CMD="sha256sum"
command -v sha256sum >/dev/null 2>&1 || SHA_CMD="shasum -a 256"

# Chỉ tính các file thuộc bộ quy ước. Không tính file quản trị repo
# (.github/, CHANGELOG, proposals/, exceptions/) vì repo con không lấy.
{
  # Bỏ bộ đệm sinh khi chạy script (python tạo scripts/**/__pycache__ khi import b11.py, test hook...):
  # tính vào thì MANIFEST lệch theo máy và repo con nhận tệp rác.
  find AGENTS.md LICENSE NOTICE VERSION SECURITY.md docs tokens templates scripts \
    \( -name '__pycache__' -o -name 'node_modules' \) -prune -o \
    -type f \
    ! -name 'MANIFEST.sha256' ! -name '*.pyc' ! -name '.DS_Store' \
    -print0 | LC_ALL=C sort -z | xargs -0 $SHA_CMD
} > MANIFEST.sha256

echo "Đã sinh MANIFEST.sha256 với $(wc -l < MANIFEST.sha256) file."
