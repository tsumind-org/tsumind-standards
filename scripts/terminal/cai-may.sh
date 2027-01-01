#!/usr/bin/env bash
# cai-may.sh - cài + kiểm bộ công cụ terminal/hook cho một máy mới (LO-0028).
#
#   cai-may.sh --kiem      CHỈ ĐỌC: so bản đã cài với bản gốc trong repo, in ĐỦ / THIẾU / LỆCH, thoát 1 nếu có THIẾU hoặc LỆCH
#                          (gồm ngưỡng tự nén 200K trong cấu hình Claude Code; tmux >= 3.3, fzf, linger theo ADR-0068: chỉ báo, không sửa)
#   cai-may.sh             cài tệp THIẾU; tệp LỆCH thì BÁO rồi dừng (không đè)
#   cai-may.sh --de        như trên, nhưng tệp LỆCH được sao lưu `<tệp>.bak-<YYYYMMDD-HHMMSS>` rồi mới đè
#
# Cài: hook agent (statusline, noleak-*, phase-context...) vào ~/.claude/hooks; da, nang, can-xem, ccx, cc-ls, ten-phien, tsu-phieu, tsu-kenh, tsu-phoi vào ~/.local/bin;
# tmux.conf vào ~/.config/tmux. KHÔNG sửa ~/.claude/settings.json (mẫu ở scripts/agent-hooks/README.md) và không đọc bí mật.
# Chạy bởi CHỦ DỰ ÁN hoặc phiên điều phối: agent thường bị quyen-guard.py chặn ghi vào ~/.claude/hooks (SECURITY_BASELINE 12.9).
# Bài học (LO-0028): sửa bản đã cài mà không sửa bản gốc thì lần cài sau xoá mất, không báo - nên LỆCH phải được báo trước khi đè.
set -uo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOKS="${TSU_HOOKS_DIR:-$HOME/.claude/hooks}"
BIN="${TSU_BIN_DIR:-$HOME/.local/bin}"
TMUXD="${TSU_TMUX_DIR:-$HOME/.config/tmux}"
CAUHINH="${TSU_CONFIG_DIR:-$HOME/.config}"
mode=cai
case "${1:-}" in
  "") ;; --kiem) mode=kiem ;; --de) mode=de ;;
  -h|--help) sed -n '2,12p' "$0" | sed '/^set /d'; exit 0 ;;
  *) echo "đối số lạ: $1 (dùng --kiem | --de)" >&2; exit 2 ;;
esac

# "nguồn|đích|quyền"
muc=()
for f in "$repo"/scripts/agent-hooks/*.py; do
  case "$(basename "$f")" in test-*) continue ;; esac
  muc+=("$f|$HOOKS/$(basename "$f")|700")
done
muc+=("$repo/scripts/kiem-tai-khoan-may.sh|$HOOKS/kiem-tai-khoan-may.sh|700")
for t in da nang can-xem ccx cc-ls ten-phien; do muc+=("$repo/scripts/terminal/$t|$BIN/$t|755"); done
for t in tsu-phieu tsu-kenh tsu-phoi; do muc+=("$repo/scripts/$t.py|$BIN/$t|755"); done
muc+=("$repo/scripts/terminal/tmux.conf|$TMUXD/tmux.conf|644" "$repo/scripts/terminal/starship.toml|$CAUHINH/starship.toml|644")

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
# Ngưỡng tự nén (KN-0097): chỉ đọc, so với mẫu. Mục theo mô hình thắng khoá cấp ngoài nên cũng phải đúng.
nen="$(python3 -I - "$repo/templates/claude-permissions.json" "${TSU_SETTINGS:-$HOME/.claude/settings.json}" <<'PY'
import json, sys
w = json.load(open(sys.argv[1], encoding="utf-8"))["autoCompactWindow"]
try:
    d = json.load(open(sys.argv[2], encoding="utf-8"))
    d = d if isinstance(d, dict) else {}
except (OSError, ValueError):
    d = {}
ms = d.get("modelSettings") if isinstance(d.get("modelSettings"), dict) else {}
sai = [] if d.get("autoCompactWindow") == w else ["autoCompactWindow"]
sai += [k for k, v in ms.items() if isinstance(v, dict) and v.get("autoCompactWindow", w) != w]
if sai:
    print("%s chưa phải %d" % (", ".join(sai), w))
PY
)" || nen="không kiểm được ngưỡng tự nén"
[ -z "$nen" ] || { echo "THIẾU  ngưỡng tự nén: $nen"; echo "       chủ dự án chạy: ! /usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi"; }
# Điều kiện để dùng tmux (ADR-0068): chỉ báo lệnh, không tự cài vì cần sudo.
nen_tmux=0
bao_nen() { echo "THIẾU  $1"; echo "       chủ dự án chạy: ! $2"; nen_tmux=$((nen_tmux+1)); }
ban_tmux="$(tmux -V 2>/dev/null)" || ban_tmux=""
so_tmux="$(sed -nE 's/^tmux (next-)?([0-9]+\.[0-9]+).*/\2/p' <<<"$ban_tmux")"
if [ -z "$so_tmux" ] || [ "$(printf '3.3\n%s\n' "$so_tmux" | sort -V | head -n 1)" != 3.3 ]; then
  bao_nen "tmux từ 3.3 (đang có: ${ban_tmux:-chưa cài})" "sudo apt install tmux"
  echo "       Ubuntu dưới 24.04 chỉ có tmux cũ hơn: phải nâng bản Ubuntu"
fi
command -v fzf >/dev/null 2>&1 || [ -x "$BIN/fzf" ] || bao_nen "fzf (lệnh da cần)" "sudo apt install fzf"
if command -v loginctl >/dev/null 2>&1; then
  [ "$(loginctl show-user "$(id -un)" -p Linger --value 2>/dev/null)" = yes ] || bao_nen "linger: đóng cửa sổ cuối là mất phiên tmux" "sudo loginctl enable-linger $(id -un)"
else
  echo "LƯU Ý  máy không có loginctl: không kiểm được linger"
fi
# Giao diện chung (ADR-0068 mục 2 điểm 4): script này chỉ kiểm; đặt bằng giao-dien.py --ghi.
gd="$(python3 -I "$repo/scripts/terminal/giao-dien.py" --kiem 2>&1)" || { printf '%s\n' "${gd:-THIẾU  giao diện terminal: không kiểm được}"; nen_tmux=$((nen_tmux+1)); }
echo "--- ${du} đủ, $((${#thieu[@]} + nen_tmux)) thiếu, ${#lech[@]} lệch"

[ "$mode" = kiem ] && { [ $((${#thieu[@]} + ${#lech[@]})) -eq 0 ] && [ -z "$nen" ] && [ "$nen_tmux" = 0 ]; exit $?; }

# Cài vào nơi hook tự chạy: chỉ từ bản gốc ĐÃ commit (cây làm việc sạch, mọi tệp nguồn do git theo dõi).
if [ -z "${TSU_CAI_BO_KIEM_GIT:-}" ] && [ -n "$(git -C "$repo" status --porcelain -- scripts/agent-hooks scripts/terminal scripts/kiem-tai-khoan-may.sh scripts/tsu-phieu.py scripts/tsu-kenh.py scripts/tsu-phoi.py 2>/dev/null)" ]; then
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
