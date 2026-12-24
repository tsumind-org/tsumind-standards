#!/usr/bin/env bash
#
# nap-cloudflare-website.sh - CHỦ DỰ ÁN chạy để nạp token Cloudflare cho các repo tự deploy website qua CI, rồi deploy luôn.
#
#   scripts/nap-cloudflare-website.sh <owner/repo> [<owner/repo> ...]
#
# Tạo token trước ở Cloudflare Dashboard (Manage Account > Account API Tokens > Create Custom Token): Account > Workers Scripts > Edit,
# Zone > Workers Routes > Edit, hạn tối đa 30 ngày. Dán token MỘT lần, màn hình không hiện. Chạy lại được, kể cả khi thay token.
#
# Kiểm hết mọi repo và token trước, đạt mới ghi: Environment `production` chỉ cho nhánh `main`; workflow deploy-website.yml có khai tài khoản
# ghim; token còn hiệu lực, hạn không quá 30 ngày và dùng được đúng tài khoản đó. Token chỉ đi qua stdin, không ghi ra đĩa, không in.
set -euo pipefail
set +x
umask 077

dung() { echo "DỪNG: $*" >&2; exit 1; }
case "${1:-}" in ""|-h|--help) sed -n '3,12p' "$0"; exit 0 ;; esac
[ -z "${CLAUDECODE:-}${CLAUDE_CODE_ENTRYPOINT:-}" ] || dung "script này chỉ chủ dự án chạy, trong cửa sổ terminal riêng, không qua agent"
[ -t 0 ] && [ -t 1 ] || dung "chạy trong cửa sổ terminal thật, không qua ống"
for c in gh curl python3; do command -v "$c" >/dev/null || dung "thiếu lệnh $c"; done
nhan=""
for n in tsumind-dev tsumind-tsudev; do command gh auth token --user "$n" >/dev/null 2>&1 && { nhan=$n; break; }; done
[ -n "$nhan" ] || dung "gh chưa đăng nhập tài khoản quản trị org"
gh() { GH_TOKEN="$(command gh auth token --user "$nhan")" command gh "$@"; }

TK=""
for r in "$@"; do
  [[ "$r" =~ ^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9._-]+$ ]] || dung "tên repo sai khuôn: $r"
  nhanh=$(gh api "repos/$r/environments/production/deployment-branch-policies" --jq '[.branch_policies[]|"\(.type // "branch"):\(.name)"]|join(",")' 2>/dev/null) \
    || dung "$r chưa có Environment production giới hạn nhánh, nhờ agent tạo trước"
  [ "$nhanh" = "branch:main" ] || dung "$r: Environment production phải chỉ cho nhánh main (đang là: ${nhanh:-không giới hạn})"
  t=$(gh api -H 'Accept: application/vnd.github.raw' "repos/$r/contents/.github/workflows/deploy-website.yml" 2>/dev/null \
    | sed -nE 's/^ *GHIM_ACCOUNT_ID: *([0-9a-f]{32}) *$/\1/p') || true
  [[ "$t" =~ ^[0-9a-f]{32}$ ]] || dung "$r: deploy-website.yml trên main không khai GHIM_ACCOUNT_ID"
  [ -z "$TK" ] || [ "$TK" = "$t" ] || dung "$r dùng tài khoản Cloudflare khác các repo trước, hãy chạy riêng"
  TK=$t
  echo "ĐẠT   $r"
done

read -rsp "Dán token Cloudflare rồi bấm Enter (màn hình không hiện gì): " token; echo
trap 'unset token' EXIT
token="${token//[[:space:]]/}"
[[ "$token" =~ ^[A-Za-z0-9_-]{30,200}$ ]] || dung "token sai khuôn, hãy chép lại từ Cloudflare"
# Token vào curl qua stdin (--config -), không nằm trong dòng lệnh.
cf() { printf 'header = "Authorization: Bearer %s"\n' "$token" | curl -sS --max-time 20 --config - "https://api.cloudflare.com/client/v4/$1"; }
cf "accounts/$TK/tokens/verify" | python3 -I -c '
import datetime as d, json, sys
try: k = json.load(sys.stdin)
except ValueError: sys.exit("DỪNG: Cloudflare không trả lời đúng, thử lại sau")
r = k.get("result") or {}
if not k.get("success") or r.get("status") != "active": sys.exit("DỪNG: Cloudflare báo token không còn hiệu lực hoặc chép thiếu")
if not r.get("expires_on"): sys.exit("DỪNG: token không có hạn. Sửa token, đặt TTL tối đa 30 ngày")
con = d.datetime.fromisoformat(r["expires_on"].replace("Z", "+00:00")) - d.datetime.now(d.timezone.utc)
if con > d.timedelta(days=31): sys.exit(f"DỪNG: token còn hạn {con.days} ngày. Sửa token, đặt TTL tối đa 30 ngày")
print(f"ĐẠT   token còn hiệu lực, còn {con.days} ngày")
' || exit 1
cf "accounts/$TK/workers/scripts" | python3 -I -c '
import json, sys
try: ok = json.load(sys.stdin).get("success")
except ValueError: ok = False
if not ok: sys.exit("DỪNG: token không đọc được Workers của tài khoản ghim. Kiểm mục Account Resources và quyền Workers Scripts")
print("ĐẠT   token dùng được đúng tài khoản")
' || exit 1

for r in "$@"; do
  printf '%s' "$token" | gh secret set CLOUDFLARE_API_TOKEN --repo "$r" --env production >/dev/null || dung "$r không nhận secret, chạy lại lệnh này"
  printf '%s' "$TK" | gh secret set CLOUDFLARE_ACCOUNT_ID --repo "$r" --env production >/dev/null || dung "$r không nhận secret, chạy lại lệnh này"
  gh variable set WEBSITE_DEPLOY --repo "$r" --body 1 >/dev/null || dung "$r không nhận biến WEBSITE_DEPLOY, chạy lại lệnh này"
  gh workflow run deploy-website.yml --repo "$r" --ref main >/dev/null || dung "$r đã nạp xong nhưng chưa deploy được, nhắn agent"
  echo "XONG  $r: đã nạp và bắt đầu deploy"
done
echo "Nhắn agent: đã nạp token Cloudflare"
