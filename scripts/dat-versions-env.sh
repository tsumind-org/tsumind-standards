#!/usr/bin/env bash
#
# dat-versions-env.sh - thiết lập MỘT LẦN mỗi repo Environment `versions` giữ secret `TSU_VERSIONS_TOKEN` để CI nâng bản kê phiên bản
# (APP_INTEGRITY.md mục 2.1.3, phiếu KN-0050). Chỉ phiên điều phối chạy; không dấu nhắc tương tác, KHÔNG BAO GIỜ in giá trị bí mật.
#
#   scripts/dat-versions-env.sh --chi-moi-truong tsumind-org/<repo>   # tạo Environment + 2 chính sách, KHÔNG đặt secret
#     (mã thoát 1 với dòng "chưa có secret" là BÌNH THƯỜNG ở bước này - secret do tsumind đặt sau)
#   tsu-kv --tai-khoan may-agent-ghi chay versions-raise-<sp> -- scripts/dat-versions-env.sh tsumind-org/<repo>
#   scripts/dat-versions-env.sh --oidc tsumind-org/<repo>     # repo nâng bằng OIDC: tạo Environment + 2 chính sách, kiểm KHÔNG có secret nào
#   scripts/dat-versions-env.sh --kiem [--oidc] tsumind-org/<repo>     # chỉ đọc: Environment, chính sách nhánh/thẻ, TÊN secret
#
# Bí mật RIÊNG từng sản phẩm (HD-0210, VR1/HD-0065): phiên website chính `tsumind` cấp bằng `scripts/bi-mat-nang-ban-ke.sh --dat <sp>
# <repo> <kênh,...>` (sinh, đặt secret repo, đăng ký băm ở máy chủ). Cách thường dùng: `--chi-moi-truong` rồi gửi phiếu cho tsumind.
# Biến nhận token khi tự đặt: TSU_VERSIONS_TOKEN hoặc VERSIONS_RAISE_SECRET (bó riêng sản phẩm). Máy chủ đòi >= 32 ký tự.
# `VERSIONS_RAISE_TOKEN` (bí mật CHUNG cũ) bị TỪ CHỐI: bí mật chung không được rải thêm sang repo nào.
# GH_TOKEN trống ⇒ lấy của tài khoản admin org `tsumind-dev` (không đổi tài khoản active, không in).
# Làm gì: (1) PUT environments/versions với chính sách triển khai tuỳ chọn; (2) thêm chính sách nhánh `main` + thẻ `v*` còn thiếu;
# (3) đặt secret qua stdin (không nằm trong argv); (4) kiểm lại CHỈ bằng tên: đúng 2 chính sách, chỉ một secret, có ruleset thẻ. Mã thoát khác 0 = có repo chưa đạt.
set -euo pipefail

ENV_NAME=versions
SECRET=TSU_VERSIONS_TOKEN
KIEM=0
CHI_MT=0
OIDC=0
repos=()
for a in "$@"; do
  case "$a" in
    --kiem) KIEM=1 ;;
    --chi-moi-truong) CHI_MT=1 ;;
    --oidc) OIDC=1; CHI_MT=1 ;;
    -h|--help) sed -n '2,/^set -euo/p' "$0" | sed '$d'; exit 0 ;;
    -*) echo "tham số lạ: $a" >&2; exit 2 ;;
    *)
      if [[ ! "$a" =~ ^[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}$ ]]; then echo "repo sai khuôn <owner>/<tên>: $a" >&2; exit 2; fi
      repos+=("$a") ;;
  esac
done
[[ ${#repos[@]} -gt 0 ]] || { echo "dùng: $0 [--kiem|--chi-moi-truong|--oidc] <owner/repo>..." >&2; exit 2; }

if [[ -z "${GH_TOKEN:-}" ]]; then
  GH_TOKEN="$(gh auth token --user tsumind-dev 2>/dev/null || true)"
  [[ -n "$GH_TOKEN" ]] || { echo "thiếu GH_TOKEN và máy này không có nhãn tsumind-dev: chạy lại với GH_TOKEN=\$(gh auth token --user <nhãn quản trị org>), hoặc gh auth login" >&2; exit 2; }
fi
export GH_TOKEN

tok=""
if [[ $KIEM == 0 && $CHI_MT == 0 ]]; then
  if [[ -n "${VERSIONS_RAISE_TOKEN:-}" && -z "${TSU_VERSIONS_TOKEN:-}${VERSIONS_RAISE_SECRET:-}" ]]; then
    echo "từ chối VERSIONS_RAISE_TOKEN (bí mật CHUNG, HD-0210) - dùng bí mật riêng sản phẩm: --chi-moi-truong rồi phiếu cho tsumind (bi-mat-nang-ban-ke.sh --dat)" >&2
    exit 2
  fi
  tok="${TSU_VERSIONS_TOKEN:-${VERSIONS_RAISE_SECRET:-}}"
  if [[ -n "${VERSIONS_RAISE_TOKEN:-}" && "$tok" == "$VERSIONS_RAISE_TOKEN" ]]; then
    echo "từ chối: token cần đặt trùng VERSIONS_RAISE_TOKEN (bí mật CHUNG, HD-0210) - dùng bí mật riêng sản phẩm" >&2
    exit 2
  fi
  if [[ ${#tok} -lt 32 ]]; then
    echo "thiếu token nâng bản kê (TSU_VERSIONS_TOKEN/VERSIONS_RAISE_SECRET riêng sản phẩm, >= 32 ký tự; đang có ${#tok} ký tự) - hoặc dùng --chi-moi-truong" >&2
    exit 2
  fi
fi

kiem_repo() {
  local r="$1" ok=0 pol names
  if ! gh api "repos/$r/environments/$ENV_NAME" --jq .name >/dev/null 2>&1; then
    echo "  TRƯỢT $r: chưa có Environment $ENV_NAME"; return 1
  fi
  pol="$(gh api "repos/$r/environments/$ENV_NAME/deployment-branch-policies" --jq '.branch_policies[] | "\(.type // "branch"):\(.name)"' 2>/dev/null || true)"
  grep -qx 'branch:main' <<< "$pol" || { echo "  TRƯỢT $r: thiếu chính sách nhánh main"; ok=1; }
  grep -qx 'tag:v\*' <<< "$pol" || { echo "  TRƯỢT $r: thiếu chính sách thẻ v*"; ok=1; }
  thua="$(grep -vx -e 'branch:main' -e 'tag:v\*' <<< "$pol" | grep -v '^$' | paste -sd ' ' - || true)"
  [[ -z "$thua" ]] || { echo "  TRƯỢT $r: chính sách triển khai thừa ($thua) - chỉ được branch:main + tag:v*"; ok=1; }
  names="$(gh secret list --env "$ENV_NAME" -R "$r" --json name --jq '.[].name' 2>/dev/null)" || { names=""; echo "  TRƯỢT $r: không đọc được danh sách secret của Environment $ENV_NAME"; ok=1; }
  if [[ $OIDC == 1 ]]; then
    khac="$(grep -v '^$' <<< "$names" | paste -sd ' ' - || true)"
    [[ -z "$khac" ]] || { echo "  TRƯỢT $r: Environment $ENV_NAME còn secret ($khac) - đường OIDC không dùng secret, gỡ khi lượt nâng bằng OIDC đã chạy được"; ok=1; }
  else
    grep -qx "$SECRET" <<< "$names" || { echo "  TRƯỢT $r: Environment $ENV_NAME chưa có secret $SECRET"; ok=1; }
    khac="$(grep -vx "$SECRET" <<< "$names" | grep -v '^$' | paste -sd ' ' - || true)"
    [[ -z "$khac" ]] || { echo "  TRƯỢT $r: Environment $ENV_NAME có secret khác ($khac) - chỉ được giữ $SECRET"; ok=1; }
  fi
  # Chính sách thẻ v* chỉ cô lập được khi thẻ v* có ruleset (chặn người ghi repo đẩy thẻ trỏ commit nhánh phụ có workflow bị sửa).
  rs="$(gh api "repos/$r/rulesets" --jq '.[] | select(.target == "tag" and .enforcement == "active") | .name' 2>/dev/null || true)"
  [[ -n "$rs" ]] || { echo "  TRƯỢT $r: chưa có ruleset thẻ đang bật bảo vệ v* (APP_INTEGRITY.md 2.1.3 điểm 1)"; ok=1; }
  local mo_ta="chỉ secret $SECRET"
  [[ $OIDC == 0 ]] || mo_ta="không secret (OIDC)"
  [[ $ok == 0 ]] && echo "  ĐẠT  $r: Environment $ENV_NAME (main + v*), $mo_ta, ruleset thẻ có"
  return $ok
}

dat_repo() {
  local r="$1" pol
  # Gọi trong `if !` nên errexit tắt ở đây: mọi bước tự `|| return 1`. Chỉ tạo khi chưa có: PUT lên Environment đã có có thể
  # ghi đè người duyệt/hẹn giờ chủ dự án đã thêm.
  if ! gh api "repos/$r/environments/$ENV_NAME" --jq .name >/dev/null 2>&1; then
    printf '%s' '{"deployment_branch_policy":{"protected_branches":false,"custom_branch_policies":true}}' \
      | gh api -X PUT "repos/$r/environments/$ENV_NAME" --input - >/dev/null || return 1
  fi
  pol="$(gh api "repos/$r/environments/$ENV_NAME/deployment-branch-policies" --jq '.branch_policies[] | "\(.type // "branch"):\(.name)"')" || return 1
  if ! grep -qx 'branch:main' <<< "$pol"; then
    gh api -X POST "repos/$r/environments/$ENV_NAME/deployment-branch-policies" -f name=main -f type=branch >/dev/null || return 1
  fi
  if ! grep -qx 'tag:v\*' <<< "$pol"; then
    gh api -X POST "repos/$r/environments/$ENV_NAME/deployment-branch-policies" -f 'name=v*' -f type=tag >/dev/null || return 1
  fi
  [[ $CHI_MT == 1 ]] && return 0
  # stdin là ống ⇒ gh đọc giá trị từ stdin, không dấu nhắc, không nằm trong argv/ps.
  printf '%s' "$tok" | gh secret set "$SECRET" --env "$ENV_NAME" -R "$r" >/dev/null || return 1
}

loi=0
for r in "${repos[@]}"; do
  if [[ $KIEM == 0 ]]; then
    if ! dat_repo "$r"; then echo "  TRƯỢT $r: lỗi khi đặt Environment/secret (quyền admin repo?)"; loi=1; continue; fi
  fi
  kiem_repo "$r" || loi=1
done
exit $loi
