#!/usr/bin/env bash
# cai-may.sh - cài + kiểm bộ công cụ terminal/hook cho một máy mới (LO-0028).
#
#   cai-may.sh --kiem      CHỈ ĐỌC: so bản đã cài với bản gốc trong repo, in ĐỦ / THIẾU / LỆCH, thoát 1 nếu có THIẾU hoặc LỆCH
#   cai-may.sh             cài tệp THIẾU; tệp LỆCH thì BÁO rồi dừng (không đè)
#   cai-may.sh --de        như trên, nhưng tệp LỆCH được sao lưu `<tệp>.bak-<YYYYMMDD-HHMMSS>` rồi mới đè
#
# Cài: hook agent (statusline, noleak-*, phase-context...) vào ~/.claude/hooks; da, nang, can-xem, ccx, cc-ls vào ~/.local/bin;
# tmux.conf vào ~/.config/tmux. KHÔNG sửa ~/.claude/settings.json (mẫu ở scripts/agent-hooks/README.md) và không đọc bí mật.
# Chạy bởi CHỦ DỰ ÁN hoặc phiên điều phối: agent thường bị quyen-guard.py chặn ghi vào ~/.claude/hooks (SECURITY_BASELINE 12.9).
# Bài học (LO-0028): sửa bản đã cài mà không sửa bản gốc thì lần cài sau xoá mất, không báo - nên LỆCH phải được báo trước khi đè.
set -uo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOKS="${TSU_HOOKS_DIR:-$HOME/.claude/hooks}"
BIN="${TSU_BIN_DIR:-$HOME/.local/bin}"
TMUXD="${TSU_TMUX_DIR:-$HOME/.config/tmux}"
mode=cai
case "${1:-}" in
  "") ;; --kiem) mode=kiem ;; --de) mode=de ;;
  -h|--help) sed -n '2,12p' "$0"; exit 0 ;;
  *) echo "đối số lạ: $1 (dùng --kiem | --de)" >&2; exit 2 ;;
esac

# "nguồn|đích|quyền"
muc=()
for f in "$repo"/scripts/agent-hooks/*.py; do
  case "$(basename "$f")" in test-*) continue ;; esac
  muc+=("$f|$HOOKS/$(basename "$f")|700")
done
muc+=("$repo/scripts/kiem-tai-khoan-may.sh|$HOOKS/kiem-tai-khoan-may.sh|700")
for t in da nang can-xem ccx cc-ls; do muc+=("$repo/scripts/terminal/$t|$BIN/$t|755"); done
muc+=("$repo/scripts/terminal/tmux.conf|$TMUXD/tmux.conf|644")

thieu=(); lech=(); du=0
for m in "${muc[@]}"; do
  IFS='|' read -r src dst _ <<<"$m"
  [ -f "$src" ] || { echo "LỖI: thiếu bản gốc $src" >&2; exit 2; }
  if [ ! -e "$dst" ]; then thieu+=("$m"); echo "THIẾU  $dst"
  elif cmp -s "$src" "$dst"; then du=$((du+1))
  else lech+=("$m"); echo "LỆCH   $dst  (khác bản gốc trong repo)"; fi
done
# tmux nhận UTF-8 theo TÊN locale, không theo bảng mã thật: `vi_VN` không đuôi thì chữ có dấu thành `_` (LM-124).
ten_locale="${LC_ALL:-${LC_CTYPE:-${LANG:-}}}"
case "$ten_locale" in
  *[Uu][Tt][Ff]-8* | *[Uu][Tt][Ff]8*) ;;
  *) echo "LƯU Ý  locale '${ten_locale:-trống}' thiếu đuôi UTF-8: tmux hiện chữ có dấu thành '_' (cách sửa: scripts/terminal/README.md)" ;;
esac
echo "--- ${du} đủ, ${#thieu[@]} thiếu, ${#lech[@]} lệch"

[ "$mode" = kiem ] && { [ $((${#thieu[@]} + ${#lech[@]})) -eq 0 ]; exit $?; }

# Cài vào nơi hook tự chạy: chỉ từ bản gốc ĐÃ commit (cây làm việc sạch, mọi tệp nguồn do git theo dõi).
if [ -z "${TSU_CAI_BO_KIEM_GIT:-}" ] && [ -n "$(git -C "$repo" status --porcelain -- scripts/agent-hooks scripts/terminal scripts/kiem-tai-khoan-may.sh 2>/dev/null)" ]; then
  echo "LỖI: bản gốc trong repo đang sửa dở hoặc có tệp chưa theo dõi (git status). Commit/dọn rồi chạy lại." >&2; exit 1
fi
for m in "${muc[@]}"; do
  IFS='|' read -r src _ _ <<<"$m"
  git -C "$repo" ls-files --error-unmatch -- "${src#"$repo"/}" >/dev/null 2>&1 || { echo "LỖI: ${src#"$repo"/} chưa được git theo dõi" >&2; exit 1; }
done

if [ "${#lech[@]}" -gt 0 ] && [ "$mode" != de ]; then
  echo "Có tệp đã cài LỆCH bản gốc: xem diff (diff <gốc> <đích>), đưa phần đáng giữ về repo, rồi chạy lại với --de (có sao lưu)." >&2
  exit 1
fi

ts="$(date +%Y%m%d-%H%M%S)"
cai() { # nguồn đích quyền
  install -d "$(dirname "$2")" && install -m "$3" "$1" "$2" && echo "ĐÃ CÀI $2"
}
for m in "${thieu[@]}"; do IFS='|' read -r s d q <<<"$m"; cai "$s" "$d" "$q" || exit 1; done
for m in "${lech[@]}"; do
  IFS='|' read -r s d q <<<"$m"
  cp -p "$d" "$d.bak-$ts" || { echo "LỖI: không sao lưu được $d - dừng, chưa đè" >&2; exit 1; }
  echo "SAO LƯU $d.bak-$ts"
  cai "$s" "$d" "$q" || exit 1
done
echo "Xong. Việc còn lại (👤): gộp mẫu settings.json (scripts/agent-hooks/README.md), hook can-xem (scripts/terminal/README.md), tmux source-file."
