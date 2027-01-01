#!/usr/bin/env bash
#
# test-dat-versions-env.sh - kiểm thử scripts/dat-versions-env.sh bằng `gh` giả (không mạng, token giả rõ ràng).
#   ./scripts/test-dat-versions-env.sh     # mã thoát khác 0 = có ca sai
set -euo pipefail

SCRIPT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/dat-versions-env.sh"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
FAILED=0
mkdir -p "$TMP/bin"
# gh giả: trạng thái trong $STATE (env=1, chính sách, secret). Ghi nhật ký lệnh (không ghi stdin của secret, chỉ độ dài).
cat > "$TMP/bin/gh" <<'GH'
#!/usr/bin/env bash
S="$STATE"; echo "$*" >> "$S/log"
case "$1 $2" in
  "auth token") echo "gh-token-gia"; exit 0 ;;
esac
if [[ "$1" == api ]]; then
  [[ -f "$S/forbid" ]] && { echo "HTTP 403" >&2; exit 1; }
  args="$*"
  if [[ "$args" == *"-X PUT"*"/environments/versions"* ]]; then cat > /dev/null; touch "$S/env"; exit 0; fi
  if [[ "$args" == *"-X POST"*"deployment-branch-policies"* ]]; then
    [[ "$args" == *"name=main"* ]] && echo "branch:main" >> "$S/pol"
    [[ "$args" == *"name=v*"* ]] && echo "tag:v*" >> "$S/pol"
    exit 0
  fi
  if [[ "$args" == *"deployment-branch-policies"* ]]; then [[ -f "$S/env" ]] || exit 1; cat "$S/pol" 2>/dev/null; exit 0; fi
  if [[ "$args" == *"/rulesets"* ]]; then [[ -f "$S/norules" ]] || echo "the-v"; exit 0; fi
  if [[ "$args" == *"/environments/versions"* ]]; then [[ -f "$S/env" ]] && { echo versions; exit 0; }; exit 1; fi
  exit 1
fi
if [[ "$1 $2" == "secret set" ]]; then v="$(cat)"; echo "${#v}" > "$S/secret_len"; echo TSU_VERSIONS_TOKEN > "$S/secret"; exit 0; fi
if [[ "$1 $2" == "secret list" ]]; then [[ -f "$S/nolist" ]] && exit 1; cat "$S/secret" "$S/secret_khac" 2>/dev/null; exit 0; fi
exit 1
GH
chmod +x "$TMP/bin/gh"

run() { STATE="$1" PATH="$TMP/bin:$PATH" bash "$SCRIPT" "${@:2}" 2>&1; }
ok() { echo "  ĐÚNG $1"; }
sai() { echo "  SAI   $1"; printf '%s\n' "$2" | sed 's/^/      /'; FAILED=1; }
TOK="test-token-not-real-0123456789abcdef-xyz"

# 1. thiếu token ⇒ mã 2, không gọi API ghi
s="$TMP/s1"; mkdir -p "$s"
out="$(env -u TSU_VERSIONS_TOKEN -u VERSIONS_RAISE_TOKEN -u VERSIONS_RAISE_SECRET GH_TOKEN=x STATE="$s" PATH="$TMP/bin:$PATH" bash "$SCRIPT" tsumind-org/a 2>&1)" && rc=0 || rc=$?
if [[ $rc == 2 && ! -f "$s/env" ]] && grep -q "thiếu token" <<< "$out"; then ok "thiếu token ⇒ dừng, không ghi"; else sai "thiếu token" "$out"; fi

# 1b. chỉ có VERSIONS_RAISE_TOKEN (bí mật CHUNG cũ) ⇒ từ chối, không ghi (HD-0210)
s="$TMP/s1b"; mkdir -p "$s"
out="$(env -u TSU_VERSIONS_TOKEN -u VERSIONS_RAISE_SECRET VERSIONS_RAISE_TOKEN="$TOK" GH_TOKEN=x STATE="$s" PATH="$TMP/bin:$PATH" bash "$SCRIPT" tsumind-org/a 2>&1)" && rc=0 || rc=$?
if [[ $rc == 2 && ! -f "$s/env" ]] && grep -q "từ chối VERSIONS_RAISE_TOKEN" <<< "$out" && ! grep -qF "$TOK" <<< "$out"; then ok "bí mật chung bị từ chối"; else sai "bí mật chung" "$out"; fi

# 1b2. TSU_VERSIONS_TOKEN trùng VERSIONS_RAISE_TOKEN chung ⇒ từ chối
s="$TMP/s1b2"; mkdir -p "$s"
out="$(env -u VERSIONS_RAISE_SECRET TSU_VERSIONS_TOKEN="$TOK" VERSIONS_RAISE_TOKEN="$TOK" GH_TOKEN=x STATE="$s" PATH="$TMP/bin:$PATH" bash "$SCRIPT" tsumind-org/a 2>&1)" && rc=0 || rc=$?
if [[ $rc == 2 && ! -f "$s/env" ]] && grep -q "trùng VERSIONS_RAISE_TOKEN" <<< "$out" && ! grep -qF "$TOK" <<< "$out"; then ok "token trùng bí mật chung bị từ chối"; else sai "token trùng chung" "$out"; fi

# 1c. --chi-moi-truong ⇒ tạo Environment + 2 chính sách, không đặt secret, --kiem báo thiếu secret
s="$TMP/s1c"; mkdir -p "$s"
out="$(env -u TSU_VERSIONS_TOKEN -u VERSIONS_RAISE_SECRET -u VERSIONS_RAISE_TOKEN GH_TOKEN=x STATE="$s" PATH="$TMP/bin:$PATH" bash "$SCRIPT" --chi-moi-truong tsumind-org/a 2>&1)" && rc=0 || rc=$?
if [[ $rc == 1 && -f "$s/env" && ! -f "$s/secret" && "$(wc -l < "$s/pol")" == 2 ]] && grep -q "chưa có secret" <<< "$out"; then ok "--chi-moi-truong không đặt secret"; else sai "--chi-moi-truong" "$out"; fi

# 1d. VERSIONS_RAISE_SECRET (tệp riêng sản phẩm) được nhận
s="$TMP/s1d"; mkdir -p "$s"
out="$(env -u TSU_VERSIONS_TOKEN -u VERSIONS_RAISE_TOKEN VERSIONS_RAISE_SECRET="$TOK" GH_TOKEN=x STATE="$s" PATH="$TMP/bin:$PATH" bash "$SCRIPT" tsumind-org/a 2>&1)" && rc=0 || rc=$?
if [[ $rc == 0 && "$(cat "$s/secret_len")" == "${#TOK}" ]] && ! grep -qF "$TOK" <<< "$out"; then ok "nhận VERSIONS_RAISE_SECRET riêng sản phẩm"; else sai "secret riêng" "$out"; fi

# 2. đặt mới ⇒ ĐẠT, secret qua stdin đủ độ dài, token không xuất hiện trong đầu ra/argv
s="$TMP/s2"; mkdir -p "$s"
out="$(TSU_VERSIONS_TOKEN="$TOK" GH_TOKEN=x run "$s" tsumind-org/a)" && rc=0 || rc=$?
if [[ $rc == 0 ]] && grep -q "ĐẠT  tsumind-org/a" <<< "$out" && [[ "$(cat "$s/secret_len")" == "${#TOK}" ]] \
   && ! grep -qF "$TOK" <<< "$out" && ! grep -qF "$TOK" "$s/log"; then ok "đặt Environment + 2 chính sách + secret qua stdin"; else sai "đặt mới" "$out"; fi

# 3. chạy lại ⇒ không thêm chính sách trùng
out="$(TSU_VERSIONS_TOKEN="$TOK" GH_TOKEN=x run "$s" tsumind-org/a)" && rc=0 || rc=$?
if [[ $rc == 0 && "$(wc -l < "$s/pol")" == 2 ]]; then ok "chạy lại an toàn (không trùng chính sách)"; else sai "chạy lại" "$out"; fi

# 4. --kiem trên repo chưa có ⇒ TRƯỢT, không cần token, không ghi
s="$TMP/s4"; mkdir -p "$s"
out="$(env -u TSU_VERSIONS_TOKEN -u VERSIONS_RAISE_TOKEN GH_TOKEN=x STATE="$s" PATH="$TMP/bin:$PATH" bash "$SCRIPT" --kiem tsumind-org/b 2>&1)" && rc=0 || rc=$?
if [[ $rc == 1 && ! -f "$s/env" ]] && grep -q "TRƯỢT tsumind-org/b: chưa có Environment" <<< "$out"; then ok "--kiem chỉ đọc"; else sai "--kiem" "$out"; fi

# 5. API từ chối (không quyền admin) ⇒ TRƯỢT, không đặt secret
s="$TMP/s5"; mkdir -p "$s"; touch "$s/forbid"
out="$(TSU_VERSIONS_TOKEN="$TOK" GH_TOKEN=x run "$s" tsumind-org/c)" && rc=0 || rc=$?
if [[ $rc == 1 && ! -f "$s/secret" ]] && grep -q "TRƯỢT tsumind-org/c: lỗi khi đặt" <<< "$out"; then ok "lỗi quyền ⇒ dừng repo đó, không đặt secret"; else sai "lỗi quyền" "$out"; fi

# 6. repo sai khuôn ⇒ mã 2
out="$(TSU_VERSIONS_TOKEN="$TOK" GH_TOKEN=x run "$TMP/s5" 'a/b;rm')" && rc=0 || rc=$?
if [[ $rc == 2 ]]; then ok "repo sai khuôn bị từ chối"; else sai "repo sai khuôn" "$out"; fi

# 7. --kiem: secret thừa, chính sách thừa, thiếu ruleset thẻ ⇒ TRƯỢT từng điều
s="$TMP/s2"; echo DEPLOY_TOKEN > "$s/secret_khac"; echo 'branch:*' >> "$s/pol"; touch "$s/norules"
out="$(GH_TOKEN=x run "$s" --kiem tsumind-org/a)" && rc=0 || rc=$?
if [[ $rc == 1 ]] && grep -q "secret khác (DEPLOY_TOKEN)" <<< "$out" && grep -q 'thừa (branch:\*)' <<< "$out" && grep -q "ruleset thẻ" <<< "$out"; then
  ok "--kiem bắt secret thừa, chính sách thừa, thiếu ruleset thẻ"; else sai "--kiem thừa" "$out"; fi

# 8. Environment đã có ⇒ không PUT lại (giữ người duyệt chủ dự án đã thêm)
s="$TMP/s8"; mkdir -p "$s"; touch "$s/env"
out="$(TSU_VERSIONS_TOKEN="$TOK" GH_TOKEN=x run "$s" tsumind-org/d)" && rc=0 || rc=$?
if [[ $rc == 0 ]] && ! grep -q -- "-X PUT" "$s/log"; then ok "Environment đã có ⇒ không PUT ghi đè"; else sai "không PUT lại" "$out"; fi

# 9. --oidc: không cần token, không đặt secret, ĐẠT khi Environment trống; còn secret ⇒ TRƯỢT
s="$TMP/s9"; mkdir -p "$s"
out="$(env -u TSU_VERSIONS_TOKEN -u VERSIONS_RAISE_SECRET -u VERSIONS_RAISE_TOKEN GH_TOKEN=x STATE="$s" PATH="$TMP/bin:$PATH" bash "$SCRIPT" --oidc tsumind-org/e 2>&1)" && rc=0 || rc=$?
if [[ $rc == 0 && ! -f "$s/secret" && "$(wc -l < "$s/pol")" == 2 ]] && grep -q "ĐẠT  tsumind-org/e.*OIDC" <<< "$out"; then ok "--oidc ĐẠT không cần secret"; else sai "--oidc" "$out"; fi
echo TSU_VERSIONS_TOKEN > "$s/secret"
out="$(GH_TOKEN=x run "$s" --kiem --oidc tsumind-org/e)" && rc=0 || rc=$?
if [[ $rc == 1 ]] && grep -q "còn secret (TSU_VERSIONS_TOKEN)" <<< "$out"; then ok "--kiem --oidc bắt secret còn sót"; else sai "--kiem --oidc" "$out"; fi
rm "$s/secret"; touch "$s/nolist"
out="$(GH_TOKEN=x run "$s" --kiem --oidc tsumind-org/e)" && rc=0 || rc=$?
if [[ $rc == 1 ]] && grep -q "không đọc được danh sách secret" <<< "$out"; then ok "không đọc được danh sách secret ⇒ không báo ĐẠT"; else sai "--oidc không đọc được" "$out"; fi

exit $FAILED
