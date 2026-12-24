#!/usr/bin/env bash
#
# tao-khoa-cap-nhat.sh - CHỦ DỰ ÁN chạy MỘT LẦN mỗi sản phẩm để tạo khoá ký gói cập nhật (ADR-0050 mục 2.3).
# Agent chuẩn bị Environment bằng cau-hinh-phat-hanh.py rồi đưa sẵn cả dòng lệnh; chủ dự án chỉ dán và bấm Enter:
#
#   scripts/tao-khoa-cap-nhat.sh --repo <owner/repo> --secret <TÊN_SECRET> --kid <mã khoá> --jwks <tệp jwks.json trong repo> \
#       --sao-luu <thư mục> [--nguoi-nhan <tệp khoá công khai age>] [--moi-truong release]
#
# 1. Sinh cặp khoá Ed25519 trong bộ nhớ, không ghi bản rõ ra đĩa, không in.
# 2. Sao lưu mã hoá vào <thư mục>/<kid>.age. Có --nguoi-nhan thì không hỏi gì; không có thì age hỏi cụm mật khẩu (hai lần, rồi một lần giải mã thử).
# 3. Nạp khoá riêng vào secret của Environment qua stdin; ghi khoá CÔNG KHAI vào tệp jwks.json.
#
# Script từ chối khi: agent chạy, không phải terminal thật, Environment ký chưa đạt khuôn, secret hoặc khoá công khai đã có (không bao giờ tự xoay
# khoá: bản đã cài chỉ tin khoá cũ).
set -euo pipefail
set +x
umask 077

dung() { echo "DỪNG: $*" >&2; exit 1; }
DAY="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="" BI_MAT="" KID="" JWKS="" SAO_LUU="" NGUOI_NHAN="" MOI_TRUONG=release
while [ $# -gt 0 ]; do
  case "$1" in
    -h|--help) sed -n '3,17p' "$0"; exit 0 ;;
    --repo|--secret|--kid|--jwks|--sao-luu|--nguoi-nhan|--moi-truong) [ $# -ge 2 ] || dung "$1 thiếu giá trị" ;;
    *) dung "tham số lạ: $1" ;;
  esac
  case "$1" in
    --repo) REPO=$2 ;; --secret) BI_MAT=$2 ;; --kid) KID=$2 ;; --jwks) JWKS=$2 ;;
    --sao-luu) SAO_LUU=$2 ;; --nguoi-nhan) NGUOI_NHAN=$2 ;; --moi-truong) MOI_TRUONG=$2 ;;
  esac
  shift 2
done
[ -z "${CLAUDECODE:-}${CLAUDE_CODE_ENTRYPOINT:-}" ] || dung "script này chỉ chủ dự án chạy, trong cửa sổ terminal riêng, không qua agent"
[ -t 0 ] && [ -t 1 ] || dung "chạy trong cửa sổ terminal thật, không qua ống"
[[ "$REPO" =~ ^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9._-]+$ ]] || dung "--repo sai khuôn <owner>/<repo>"
[[ "$BI_MAT" =~ ^[A-Z][A-Z0-9_]{2,60}$ ]] || dung "--secret sai khuôn"
[[ "$KID" =~ ^[a-z0-9][a-z0-9-]{2,60}$ ]] || dung "--kid sai khuôn"
[[ "$JWKS" == /*.json && -d "$(dirname "$JWKS")" ]] || dung "--jwks phải là đường dẫn tuyệt đối tới tệp .json, thư mục đã có"
[[ "$SAO_LUU" == /* && -d "$SAO_LUU" ]] || dung "--sao-luu phải là thư mục đã có, đường dẫn tuyệt đối"
case "$(stat -f -c %T "$SAO_LUU")" in tmpfs|ramfs) dung "thư mục sao lưu nằm trong RAM, mất khi khởi động lại" ;; esac
[ "$(git -C "$SAO_LUU" rev-parse --is-inside-work-tree 2>/dev/null || true)" != true ] || dung "thư mục sao lưu nằm trong một repo git"
TEP="$SAO_LUU/$KID.age"
[ ! -e "$TEP" ] || dung "$TEP đã có, không ghi đè"
[ -z "$NGUOI_NHAN" ] || grep -qE '^age1[0-9a-z]{50,}$' "$NGUOI_NHAN" || dung "--nguoi-nhan không phải tệp khoá công khai age"
for c in gh openssl python3 age cmp; do command -v "$c" >/dev/null || dung "thiếu lệnh $c"; done
if [ -s "$JWKS" ]; then
  python3 -I -c 'import json,sys; sys.exit(1 if json.load(open(sys.argv[1])).get("keys") else 0)' "$JWKS" || dung "$JWKS đã có khoá (hoặc không đọc được)"
fi

nhan=""
for n in tsumind-dev tsumind-tsudev; do command gh auth token --user "$n" >/dev/null 2>&1 && { nhan=$n; break; }; done
[ -n "$nhan" ] || dung "gh chưa đăng nhập tài khoản quản trị org"
gh() { GH_TOKEN="$(command gh auth token --user "$nhan")" command gh "$@"; }
# Khoá chỉ được nạp vào Environment đã đúng khuôn: có người duyệt, chỉ thẻ v* hoặc nhánh main, quản trị không vượt được.
kiem=$(GH_TOKEN="$(command gh auth token --user "$nhan")" python3 -I "$DAY/cau-hinh-phat-hanh.py" --kiem --moi-truong "$MOI_TRUONG" "$REPO" 2>&1 || true)
for muc in "ruleset release-tags" "ruleset release-tags-admin-only" "Environment $MOI_TRUONG"; do
  grep -qxF "  ĐẠT   $muc" <<<"$kiem" || { printf '%s\n' "$kiem" >&2; dung "chưa đạt mục \"$muc\", nhờ agent sửa trước"; }
done
co=$(gh secret list --repo "$REPO" --env "$MOI_TRUONG" --json name --jq '.[].name') || dung "không đọc được danh sách secret"
co+=$'\n'$(gh api "repos/$REPO/actions/secrets?per_page=100" --jq '.secrets[].name') || dung "không đọc được secret cấp repo"
co+=$'\n'$(gh api "repos/$REPO/actions/organization-secrets?per_page=100" --jq '.secrets[].name') || dung "không đọc được secret cấp org"
if grep -qx "$BI_MAT" <<<"$co"; then dung "secret $BI_MAT đã có (Environment, repo hoặc org), không ghi đè"; fi
# Thử quyền ghi trước khi sinh khoá: hỏng ở bước cuối là secret đã nạp mà không có khoá công khai.
TAM="$(mktemp "$(dirname "$JWKS")/.jwks.XXXXXX")" || dung "không ghi được vào thư mục của $JWKS"
trap 'unset khoa; rm -f "$TAM"' EXIT

echo "Tạo khoá '$KID' cho $REPO, secret $BI_MAT ở Environment $MOI_TRUONG, bản sao lưu $TEP"
khoa="$(openssl genpkey -algorithm ED25519)"
x="$(printf '%s\n' "$khoa" | openssl pkey -pubout -outform DER | tail -c 32 | base64 -w0 | tr '+/' '-_' | tr -d '=')"
[ ${#x} -eq 43 ] || dung "khoá công khai sai độ dài"
echo "Khoá CÔNG KHAI (không bí mật): $KID  $x"
printf '{"keys":[{"kty":"OKP","crv":"Ed25519","x":"%s","use":"sig","alg":"EdDSA","kid":"%s"}]}\n' "$x" "$KID" > "$TAM"
chmod 644 "$TAM"
if [ -n "$NGUOI_NHAN" ]; then
  echo "Bản sao lưu chỉ mở được bằng khoá của người nhận sau, hãy đối chiếu với khoá của mình:"
  grep -E '^age1' "$NGUOI_NHAN"
  printf '%s\n' "$khoa" | age -R "$NGUOI_NHAN" -o "$TEP"
else
  printf '%s\n' "$khoa" | age -p -o "$TEP"
  echo "Giải mã thử, nhập lại cụm mật khẩu:"
  cmp -s <(age -d "$TEP") <(printf '%s\n' "$khoa") || dung "giải mã thử không đạt, CHƯA nạp secret. Xoá $TEP rồi chạy lại"
fi
[ -s "$TEP" ] || dung "bản sao lưu rỗng, CHƯA nạp secret"
printf '%s\n' "$khoa" | gh secret set "$BI_MAT" --repo "$REPO" --env "$MOI_TRUONG" >/dev/null \
  || dung "GitHub không nhận secret. Khoá này bỏ: xoá $TEP rồi chạy lại đúng lệnh vừa rồi"
unset khoa
mv -f "$TAM" "$JWKS" || dung "secret ĐÃ nạp nhưng không ghi được $JWKS: gửi agent dòng khoá công khai ở trên, KHÔNG chạy lại"
echo "XONG. Đã nạp secret và ghi $JWKS."
[ -z "$NGUOI_NHAN" ] || echo "Nên mở thử bản sao lưu $TEP trên thiết bị giữ khoá age."
echo "Nhắn agent: đã tạo khoá $KID"
