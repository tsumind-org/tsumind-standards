#!/usr/bin/env bash
# dat-khoa-may.sh - CHỦ DỰ ÁN chạy ở terminal thật: nối một máy vào kho bí mật, đủ ba tài khoản (ADR-0052 mục 3, mẫu của máy LM ở LM-135).
#   bash scripts/kv/dat-khoa-may.sh <dell|lm|vp|asus> [tài khoản...]     mặc định: may-agent-doc may-agent-ghi may-dieu-phoi
# Với từng tài khoản: in tên token cần tạo và hạn, nhận token qua `tsu-kv dat-khoa` (nhập ẩn), dọn clipboard, so project, ghi sổ hạn.
# Script không tạo token (chỉ tạo được trên web, cần 2FA), không nhận token qua đối số, không in giá trị.
# Mã thoát: 0 đủ | 1 có tài khoản chưa đạt | 2 lỗi dùng, hoặc agent gọi
set -euo pipefail
unset TSU_KV_BWS TSU_KV_HOME TSU_KV_TAI_KHOAN TSU_KV_API_THU TSU_SO_HAN  # kẻo kiểm một bản mà chạy bản khác
HERE=$(cd "$(dirname "$0")" && pwd)
KV="$HOME/.local/bin/tsu-kv"
SO_HAN="$HERE/../agent-hooks/so-han.py"
HAN_NGAY=90

if [ -n "${CLAUDECODE:-}${CLAUDE_CODE_SESSION_ID:-}" ]; then
  echo "Việc này chỉ chủ dự án làm, ở terminal riêng ngoài Claude Code (SECURITY_BASELINE 12.7 điểm 3)." >&2; exit 2
fi
MAY="${1:-}"
case "$MAY" in dell | lm | vp | asus) shift ;; *) sed -n '2,3p' "$0" >&2; exit 2 ;; esac
[ -t 0 ] && [ -t 1 ] || { echo "Cần terminal thật để nhập ẩn, không qua ống hay tiền tố '!'." >&2; exit 2; }
[ $# -gt 0 ] || set -- may-agent-doc may-agent-ghi may-dieu-phoi

can_co() { # project mà tài khoản phải đọc được, xếp theo tên (README mục 1.2 bước 4)
  case "$1" in
    may-agent-doc) echo "tsumind-doc" ;;
    may-agent-ghi) echo "tsumind-doc tsumind-ghi" ;;
    may-dieu-phoi) echo "tsumind-dieu-phoi tsumind-doc tsumind-ghi" ;;
    *) return 1 ;;
  esac
}
for tk in "$@"; do can_co "$tk" >/dev/null || { echo "Tài khoản lạ: $tk" >&2; exit 2; }; done

# Công cụ sắp nhận token phải đúng bản đã duyệt trên main, không phải bản ai đó sửa trên máy.
bash "$HERE/cai-kv.sh" --kiem
git -C "$HERE" fetch -q origin main
git -C "$HERE" show origin/main:scripts/kv/tsu-kv.py | cmp -s - "$KV" \
  || { echo "$KV khác bản trên main: chạy 'bash scripts/kv/cai-kv.sh' từ main mới nhất rồi thử lại." >&2; exit 1; }

TU_DON="  CHƯA dọn được clipboard: tự chép đè một chữ bất kỳ, rồi đóng cửa sổ trình duyệt riêng tư."
don_clipboard() {
  if command -v clip.exe >/dev/null; then printf ' ' | clip.exe && echo "  Đã chép đè clipboard. Còn lịch sử: Win+V, chọn Clear all." || echo "$TU_DON"
  elif command -v wl-copy >/dev/null; then wl-copy --clear && wl-copy --primary --clear && echo "  Đã xoá clipboard." || echo "$TU_DON"
  elif command -v xsel >/dev/null; then xsel -bc && xsel -pc && echo "  Đã xoá clipboard." || echo "$TU_DON"
  else echo "$TU_DON"; fi
}
trap 'echo; don_clipboard || true; echo "Đã dừng giữa chừng." >&2; exit 130' INT

nay=$(date +%F); het=$(date -d "+$HAN_NGAY days" +%F); bang=(); hong=0
for tk in "$@"; do
  ten="$tk-$MAY-$(date +%Y%m%d)"
  cat <<EOF

== $tk ==
  1. Mở cửa sổ riêng tư: https://vault.bitwarden.com, vào Secrets Manager, Machine accounts, $tk, Access tokens.
  2. New access token, tên: $ten
     Expires: $HAN_NGAY ngày ($het). Không dùng lại token của máy khác.
  3. Copy token rồi dán vào dòng hỏi bên dưới (không hiện chữ).
EOF
  kq=đạt
  "$KV" dat-khoa "$tk" || kq="chưa lưu được khoá, hoặc đã lưu mà kiểm không đạt (xem lỗi ở trên)"
  don_clipboard || true
  if [ "$kq" = đạt ]; then
    # Giữ nguyên mọi dòng project, kể cả tên lạ: bỏ sót một dòng là báo đạt cho token thừa quyền.
    co=$("$KV" --tai-khoan "$tk" kiem | sed -n 's/^  - //p' | sed 's/ ([^()]*)$//' | LC_ALL=C sort) || co=''
    if [ "$co" != "$(can_co "$tk" | tr ' ' '\n')" ]; then
      kq="sai quyền: đọc được [${co//$'\n'/, }], cần [$(can_co "$tk")]"
    elif ! python3 -I "$SO_HAN" them "bws-$tk.env" BWS_ACCESS_TOKEN bitwarden "may-$MAY" "machine account $tk" "$nay" "$het" "" "$ten" \
      "Secrets Manager > Machine accounts > $tk > Access tokens"; then
      kq="nối được, CHƯA ghi sổ hạn"
    fi
  fi
  [ "$kq" = đạt ] || hong=1
  bang+=("$tk: $kq")
done
printf '\nKết quả máy %s:\n' "$MAY"; printf '  %s\n' "${bang[@]}"
if [ "$hong" = 0 ]; then echo "Báo agent cập nhật dòng nối kho ở logs/STATE.md."; fi
exit "$hong"
