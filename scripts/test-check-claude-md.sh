#!/usr/bin/env bash
# test-check-claude-md.sh - kiểm check-claude-md.sh trên thư mục giả.
set -uo pipefail
S="$(cd "$(dirname "$0")" && pwd)/check-claude-md.sh"; GOC="$(dirname "$(dirname "$S")")"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
dat=0; truot=0
ca() { # tên, mã thoát muốn, chuỗi phải có, nội dung AGENTS.md, nội dung CLAUDE.md ("-" = không có tệp)
  local d rc out; d="$(mktemp -d -p "$T")"
  [ "$4" = - ] || printf '%b' "$4" > "$d/AGENTS.md"
  [ "$5" = - ] || printf '%b' "$5" > "$d/CLAUDE.md"
  out="$(bash "$S" --root "$d" 2>&1)"; rc=$?
  if [ "$rc" = "$2" ] && grep -qF -- "$3" <<<"$out"; then dat=$((dat+1)); else echo "TRƯỢT $1: mã $rc, muốn $2; $out"; truot=$((truot+1)); fi
}
dai=""; for i in 1 2 3 4 5 6; do dai+="- Quy tắc số $i: mô tả đủ dài để tính là một dòng nội dung thật.\n"; done
nhieu="$(printf 'x\\n%.0s' $(seq 201))"
ca "không có AGENTS.md" 0 "không có AGENTS.md" - -
ca "thiếu CLAUDE.md" 1 "thiếu CLAUDE.md" "# A\n" -
ca "chỉ ghi link Markdown" 1 "không có dòng đứng riêng" "# A\n" "Đọc [AGENTS.md](AGENTS.md)\n"
ca "nhắc @AGENTS.md giữa câu" 1 "không có dòng đứng riêng" "# A\n" "Xem @AGENTS.md trước\n"
ca "dòng nhập nằm trong khối mã" 1 "không có dòng đứng riêng" "# A\n" '```\n@AGENTS.md\n```\n'
ca "nhập đúng" 0 "nhập AGENTS.md" "# A\n" "# C\n\n@AGENTS.md\n"
ca "nhập đúng, tệp CRLF" 0 "nhập AGENTS.md" "# A\r\n" "# C\r\n@AGENTS.md\r\n"
ca "nhập dạng ./" 0 "nhập AGENTS.md" "# A\n" "@./AGENTS.md\n"
ca "chép lại nội dung" 1 "chép lại" "# A\n$dai" "# C\n@AGENTS.md\n$dai"
ca "phần riêng Claude không bị coi là chép" 0 "nhập AGENTS.md" "# A\n$dai" "@AGENTS.md\n\n# Compact instructions\n\nGiữ Phase đang làm và tệp đang sửa khi nén ngữ cảnh.\n"
ca "AGENTS.md quá 200 dòng" 3 "201 dòng" "$nhieu" "@AGENTS.md\n"
d="$(mktemp -d -p "$T")"; git init -q "$d"; echo "# A" > "$d/AGENTS.md"; cp "$GOC/templates/CLAUDE.downstream.md" "$d/CLAUDE.md"
out="$(bash "$S" --root "$d")"; if [ $? = 1 ] && grep -q "chưa được thêm vào git" <<<"$out"; then dat=$((dat+1)); else echo "TRƯỢT chưa commit: $out"; truot=$((truot+1)); fi
git -C "$d" add -A; if bash "$S" --root "$d" >/dev/null; then dat=$((dat+1)); else echo "TRƯỢT mẫu CLAUDE.downstream.md phải đạt"; truot=$((truot+1)); fi
echo "test-check-claude-md: đạt $dat, trượt $truot"; [ "$truot" = 0 ]
