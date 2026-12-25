#!/usr/bin/env bash
# test-gh-ra-quet.sh - test scripts/gh-ra-quet.sh bằng `gh`/`gitleaks`/`tsuguard` giả (không gọi mạng). Chạy: ./scripts/test-gh-ra-quet.sh
# Ca: repo sạch (thoát 0, dòng TSV đúng cột), workflow đỏ, secret scanning (chỉ đếm, không in giá trị), Dependabot cao cũ/mới,
# PR Dependabot quá hạn, code scanning 403 ⇒ "-" không tính vi phạm, ruleset (số người duyệt, bypass), --sau: gitleaks sai sha256
# ⇒ không chạy, tsuguard đếm `.report.findings`, npm audit đếm `metadata.vulnerabilities.total`; XD-0034 trần Scorecard BranchProtectionID.
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SCRIPT="$HERE/gh-ra-quet.sh"
command -v jq >/dev/null 2>&1 || { echo "BỎ QUA: cần jq"; exit 0; }
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
PASS=0; FAILN=0
mkdir -p "$T/bin" "$T/fx" "$T/repo"

cat > "$T/bin/gh" <<'G'
#!/usr/bin/env bash
FX="$FX_DIR"
case "$1 $2" in
  "auth status") exit 0 ;;
  "repo view") echo org/gia; exit 0 ;;
  "run list") [[ -f "$FX/run.hong" ]] && { echo "HTTP 502" >&2; exit 1; }; if [[ "$*" != *--branch* && -f "$FX/run_all.json" ]]; then cat "$FX/run_all.json"; else cat "$FX/run.json"; fi; exit 0 ;;
  "release view")
    [[ "$*" == *--json* ]] || exit 0
    [[ -f "$FX/tgrel.hong" ]] && { echo "HTTP 502" >&2; exit 1; }
    cat "$FX/tgrel.txt" 2>/dev/null; exit 0 ;;
  "pr list") [[ -f "$FX/pr.hong" ]] && { echo "error connecting to api.github.com" >&2; exit 1; }; cat "$FX/pr.json"; exit 0 ;;
esac
if [[ "$1" == api ]]; then
  url="$2"; shift 2; q="."
  while [[ $# -gt 0 ]]; do [[ "$1" == --jq ]] && q="$2"; shift; done
  case "$url" in
    user) echo agent; exit 0 ;;
    */code-scanning/*) f=cs ;; */dependabot/*) f=db ;; */secret-scanning/*) f=ss ;;
    */contents/logs/RA_QUET.md*) f=raquet ;;
    */compare/*) if [[ -f "$FX/cmp.json" ]]; then f=cmp; else echo '{"total_commits":0,"commits":[]}'; exit 0; fi ;;
    */contents/app-integrity.json*) f=ai ;; */releases/latest) f=rel ;; */releases\?*) echo '[]'; exit 0 ;;
    */git/matching-refs/tags/v) f=the ;;
    */rules/branches/*) f=rules ;; */rulesets/*) f="rs-${url##*/}" ;; */rulesets*) f=rulesets ;;
    */branches/*) f=nhanh ;;
    repos/*/*) f=repo ;;
    *) echo "HTTP 404" >&2; exit 1 ;;
  esac
  [[ -f "$FX/$f.403" ]] && { echo "gh: Forbidden (HTTP 403)" >&2; exit 1; }
  [[ -f "$FX/$f.rl" ]] && { echo "gh: API rate limit exceeded for user ID 1. (HTTP 403)" >&2; exit 1; }
  [[ -f "$FX/$f.502" ]] && { echo "gh: Bad Gateway (HTTP 502)" >&2; exit 1; }
  [[ -f "$FX/$f.json" ]] || { echo "gh: Not Found (HTTP 404)" >&2; exit 1; }
  jq -r "$q" "$FX/$f.json"; exit 0
fi
exit 0
G
# gitleaks giả: sha256 sẽ KHÔNG khớp ghim ⇒ script phải từ chối chạy (nếu chạy sẽ để lại dấu vết).
printf '#!/usr/bin/env bash\ntouch "$FX_DIR/gitleaks-da-chay"; echo "[]" > /dev/null\n' > "$T/bin/gitleaks"
cat > "$T/bin/tsuguard" <<'TG'
#!/usr/bin/env bash
cat "$FX_DIR/tg.json"
TG
cat > "$T/bin/npm" <<'N'
#!/usr/bin/env bash
# Mất mạng: npm audit thật vẫn in JSON nhưng chỉ có "message"/"error" (đo 17/12/2026, npm 10)
[ -f "$FX_DIR/npm-hong" ] && { echo '{"message":"request to https://registry.npmjs.org/-/npm/v1/security/advisories/bulk failed","error":{}}'; exit 1; }
echo '{"metadata":{"vulnerabilities":{"total":3}}}'
exit 1   # npm audit thật thoát 1 khi CÓ lỗ hổng (phiếu LO4: pipefail + `|| echo 0` nối thêm "0")
N
cat > "$T/bin/dotnet" <<'DN'
#!/usr/bin/env bash
[ -f "$FX_DIR/dotnet-hong" ] && { echo "error NETSDK1045"; exit 1; }
printf '%s\n' "$2" >> "$FX_DIR/dotnet-goi"
printf 'Project `a` has the following vulnerable packages\n   [net8.0]:\n   > Goi.A   1.0   1.0   High\n'
DN
cat > "$T/bin/flutter" <<'FL'
#!/usr/bin/env bash
[ -f "$FX_DIR/flutter-hong" ] && exit 1
echo '{"packages":[{"package":"a","isDiscontinued":true},{"package":"b"}]}'
FL
cat > "$T/bin/cargo" <<'C'
#!/usr/bin/env bash
[ -f "$FX_DIR/cargo-hong" ] && { echo 'khong-phai-json'; exit 1; }
echo '{"vulnerabilities":{"count":2}}'
exit 1
C
printf '#!/usr/bin/env bash\nexit 0\n' > "$T/bin/cargo-audit"
cat > "$T/bin/curl" <<'CU'
#!/usr/bin/env bash
[ -f "$FX_DIR/bk.json" ] || exit 22
cat "$FX_DIR/bk.json"
CU
chmod +x "$T/bin/"*
G=(git -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false -c core.hooksPath=/dev/null)
"${G[@]}" -C "$T/repo" init -q 2>/dev/null; "${G[@]}" -C "$T/repo" commit -q --allow-empty -m a   # repo không commit nào thì không được coi là đã rà

ISO() { date -u -d "$1 days ago" +%Y-%m-%dT%H:%M:%SZ; }
lam_sach() {
  rm -f "$T/fx/"*
  echo '{"default_branch":"main","security_and_analysis":{"secret_scanning":{"status":"enabled"},"secret_scanning_push_protection":{"status":"enabled"},"dependabot_security_updates":{"status":"enabled"}}}' > "$T/fx/repo.json"
  echo '[{"workflowName":"CI","status":"completed","conclusion":"success","databaseId":1},{"workflowName":"CI","status":"completed","conclusion":"failure","databaseId":0}]' > "$T/fx/run.json"
  echo '[]' > "$T/fx/cs.json"; echo '[]' > "$T/fx/db.json"; echo '[]' > "$T/fx/ss.json"; echo '[]' > "$T/fx/pr.json"
  echo '[{"type":"pull_request","parameters":{"required_approving_review_count":1}},{"type":"deletion"},{"type":"non_fast_forward"},{"type":"required_status_checks","parameters":{"required_status_checks":[{"context":"CI"}]}}]' > "$T/fx/rules.json"
  echo '[{"id":7,"target":"branch"},{"id":8,"target":"tag"}]' > "$T/fx/rulesets.json"
  echo '{"bypass_actors":[]}' > "$T/fx/rs-7.json"
  echo '{"report":{"findings":[]}}' > "$T/fx/tg.json"
  echo '[]' > "$T/fx/the.json"
  raquet "$(date -d '2 days ago' +'%H:%M %d/%m/%Y')"
}
raquet() { # RA_QUET.md giả trên nhánh mặc định với các dòng thời điểm cho trước
  local t; t=$(printf '| Thời điểm | Vi phạm | Tóm tắt |\n'; for x in "$@"; do printf '| %s | 0 | `x` |\n' "$x"; done)
  jq -n --arg c "$(printf '%s\n' "$t" | base64 -w0)" '{content:$c}' > "$T/fx/raquet.json"
}
run() { (cd "$T/repo" && PATH="$T/bin:$PATH" FX_DIR="$T/fx" "$SCRIPT" "$@" 2>&1) ; }
expect() { # expect <mã> <mô tả> <mẫu grep phải có ("" = bỏ qua)> <mẫu KHÔNG được có ("" = bỏ qua)> -- <đối số...>
  local ma="$1" mt="$2" co="$3" khong="$4"; shift 5
  local out rc; out="$(run "$@")"; rc=$?
  if [[ "$rc" == "$ma" ]] && { [[ -z "$co" ]] || grep -qE -- "$co" <<<"$out"; } && { [[ -z "$khong" ]] || ! grep -qE -- "$khong" <<<"$out"; }; then
    PASS=$((PASS + 1)); echo "ĐẠT  $mt"
  else
    FAILN=$((FAILN + 1)); echo "TRƯỢT $mt (thoát $rc, mong $ma)"; printf '%s\n' "$out" | sed 's/^/    | /' | tail -25
  fi
}
TAB=$'\t'

lam_sach
expect 0 "repo sạch: --cong thoát 0, TSV đủ 13 cột, duyệt 1, bypass 0" \
  "^org/gia${TAB}0${TAB}0${TAB}0${TAB}0${TAB}0\(0\)${TAB}1${TAB}0${TAB}-${TAB}-${TAB}-${TAB}0$" "" -- --tom-tat --cong
expect 0 "repo sạch: báo cáo đầy đủ không vi phạm" "Không vi phạm ngưỡng RQ1" "" -- org/gia

lam_sach
echo '[{"workflowName":"CI","status":"completed","conclusion":"failure","databaseId":2},{"workflowName":"CI","status":"in_progress","conclusion":"","databaseId":3}]' > "$T/fx/run.json"
expect 4 "workflow đỏ (bỏ qua lượt đang chạy) ⇒ thoát 4" "workflow đỏ trên main hoặc startup_failure: 1" "" -- --cong
expect 0 "không --cong thì vi phạm vẫn thoát 0" "VI PHẠM NGƯỠNG \(1\)" "" -- org/gia
# KN-0056: startup_failure ở workflow chạy trên nhánh PR (không có lượt trên main) vẫn tính đỏ; lượt sau đã xanh thì không.
lam_sach
echo '[{"workflowName":"CI","status":"completed","conclusion":"success","databaseId":1}]' > "$T/fx/run.json"
echo '[{"workflowName":"Gan nhan PR","status":"completed","conclusion":"startup_failure","databaseId":9},{"workflowName":"CI","status":"completed","conclusion":"success","databaseId":1}]' > "$T/fx/run_all.json"
expect 4 "startup_failure ngoài nhánh mặc định ⇒ đỏ (KN-0056)" "workflow đỏ trên main hoặc startup_failure: 1" "" -- --cong
expect 0 "báo cáo in tên workflow startup_failure" "startup_failure .*Gan nhan PR" "" -- org/gia
echo '[{"workflowName":"Gan nhan PR","status":"completed","conclusion":"success","databaseId":10},{"workflowName":"Gan nhan PR","status":"completed","conclusion":"startup_failure","databaseId":9}]' > "$T/fx/run_all.json"
echo '[{"workflowName":"CI","status":"completed","conclusion":"failure","databaseId":2}]' > "$T/fx/run.json"
echo '[{"workflowName":"CI","status":"completed","conclusion":"startup_failure","databaseId":3}]' > "$T/fx/run_all.json"
expect 4 "đỏ trên main + startup_failure nhánh khác cùng workflow ⇒ chỉ đếm 1" "workflow đỏ trên main hoặc startup_failure: 1" "" -- --cong
echo '[{"workflowName":"CI","status":"completed","conclusion":"success","databaseId":1}]' > "$T/fx/run.json"
echo '[{"workflowName":"Gan nhan PR","status":"completed","conclusion":"success","databaseId":10},{"workflowName":"Gan nhan PR","status":"completed","conclusion":"startup_failure","databaseId":9}]' > "$T/fx/run_all.json"
expect 0 "startup_failure cũ đã có lượt xanh sau ⇒ không đỏ" "" "workflow đỏ trên main" -- --cong
lam_sach

lam_sach
echo '[{"number":1,"secret":"GIA-BI-MAT-KHONG-THAT","secret_type":"x"}]' > "$T/fx/ss.json"
expect 4 "secret scanning mở ⇒ vi phạm HARD STOP, KHÔNG in giá trị" "secret scanning mở: 1 \(HARD STOP" "GIA-BI-MAT" -- --cong

lam_sach
echo "[{\"number\":5,\"created_at\":\"$(ISO 10)\",\"security_advisory\":{\"severity\":\"high\",\"ghsa_id\":\"GHSA-x\"},\"dependency\":{\"package\":{\"name\":\"ws\"},\"manifest_path\":\"package-lock.json\"}},
{\"number\":6,\"created_at\":\"$(ISO 1)\",\"security_advisory\":{\"severity\":\"critical\",\"ghsa_id\":\"GHSA-y\"},\"dependency\":{\"package\":{\"name\":\"a\"},\"manifest_path\":\"p\"}},
{\"number\":7,\"created_at\":\"$(ISO 30)\",\"security_advisory\":{\"severity\":\"low\",\"ghsa_id\":\"GHSA-z\"},\"dependency\":{\"package\":{\"name\":\"b\"},\"manifest_path\":\"p\"}}]" > "$T/fx/db.json"
expect 4 "Dependabot: chỉ cảnh báo cao cũ > 7 ngày tính vi phạm (1/3)" "Dependabot cao/nghiêm trọng mở > 7 ngày: 1" "" -- --cong
NGAY_TRAN=0 expect 4 "NGAY_TRAN=0 ⇒ cả cảnh báo cao mới tính (2)" "mở > 0 ngày: 2" "" -- --cong
expect 4 "báo cáo đầy đủ liệt kê GHSA" "5 high ws package-lock.json GHSA-x" "" -- --cong

lam_sach
echo "[{\"number\":11,\"title\":\"bump ws\",\"author\":{\"login\":\"app/dependabot\"},\"createdAt\":\"$(ISO 9)\"},{\"number\":12,\"title\":\"feat\",\"author\":{\"login\":\"tsumind-dev\"},\"createdAt\":\"$(ISO 30)\"}]" > "$T/fx/pr.json"
expect 4 "PR Dependabot quá hạn ⇒ vi phạm; PR agent cũ không tính" "PR Dependabot mở > 7 ngày: 1" "" -- --cong
expect 4 "TSV cột PR Dependabot = 1(1)" "${TAB}1\(1\)${TAB}" "" -- --tom-tat --cong

lam_sach
touch "$T/fx/cs.403"; rm -f "$T/fx/cs.json"
echo '[{"type":"pull_request","parameters":{"required_approving_review_count":0}}]' > "$T/fx/rules.json"
echo '{"bypass_actors":[{"actor_id":5}]}' > "$T/fx/rs-7.json"
expect 0 "code scanning 403 ⇒ '-' không vi phạm; ruleset 0 người duyệt, bypass 1 được báo" \
  "Code scanning mở: - .*tắt/không quyền|số người duyệt bắt buộc = 0 .*bypass_actors = 1" "" -- --cong
echo '{"name":"khong-co-bypass"}' > "$T/fx/rs-7.json"
expect 0 "không đủ quyền đọc bypass_actors ⇒ '?'" "bypass_actors = \?" "" -- org/gia

# XD-0034: Scorecard BranchProtectionID (trần ADR-0011) không tính vi phạm khi ruleset đạt RQ1; CodeReviewID và công cụ khác vẫn tính.
BP() { echo "{\"number\":$1,\"created_at\":\"$(ISO 20)\",\"tool\":{\"name\":\"$2\"},\"rule\":{\"id\":\"$3\",\"security_severity_level\":\"high\"},\"most_recent_instance\":{\"location\":{\"path\":\"x\",\"start_line\":1}}}"; }
lam_sach
echo "[$(BP 13 Scorecard BranchProtectionID)]" > "$T/fx/cs.json"
expect 0 "XD-0034: BranchProtectionID + ruleset đạt RQ1 ⇒ chỉ báo, không vi phạm" "chỉ báo \(XD-0034\): 1 cảnh báo" "VI PHẠM" -- --cong
echo '{"bypass_actors":[{"actor_id":5}]}' > "$T/fx/rs-7.json"
expect 4 "XD-0034: bypass 1 (không đạt RQ1) ⇒ BranchProtectionID vẫn vi phạm" "code scanning cao/nghiêm trọng mở > 7 ngày: 1" "chỉ báo \(XD-0034" -- --cong
echo '{"name":"khong-co-bypass"}' > "$T/fx/rs-7.json"
expect 4 "XD-0034: bypass không đọc được ('?') ⇒ vẫn vi phạm" "mở > 7 ngày: 1" "" -- --cong
lam_sach
echo '[{"type":"pull_request","parameters":{"required_approving_review_count":0}}]' > "$T/fx/rules.json"
echo "[$(BP 13 Scorecard BranchProtectionID)]" > "$T/fx/cs.json"
expect 4 "XD-0034: 0 người duyệt ⇒ vẫn vi phạm" "mở > 7 ngày: 1" "" -- --cong
lam_sach
echo "[$(BP 13 Scorecard BranchProtectionID),$(BP 14 Scorecard CodeReviewID),$(BP 15 CodeQL BranchProtectionID)]" > "$T/fx/cs.json"
expect 4 "XD-0034: CodeReviewID và công cụ khác cùng mã luật vẫn tính (2)" "mở > 7 ngày: 2" "" -- --cong
# KN-0041: chỉ miễn khi ruleset còn ĐỦ luật mẫu ADR-0011 2.1; check bắt buộc được nhận từ branch protection cổ điển.
lam_sach
echo '[{"type":"pull_request","parameters":{"required_approving_review_count":1}},{"type":"deletion"},{"type":"required_status_checks","parameters":{"required_status_checks":[{"context":"CI"}]}}]' > "$T/fx/rules.json"
echo "[$(BP 13 Scorecard BranchProtectionID)]" > "$T/fx/cs.json"
expect 4 "KN-0041: thiếu non_fast_forward ⇒ BranchProtectionID vẫn vi phạm" "thiếu luật mẫu ADR-0011 2.1: non_fast_forward \\(" "chỉ báo \(XD-0034" -- --cong
echo '[{"type":"pull_request","parameters":{"required_approving_review_count":1}},{"type":"non_fast_forward"}]' > "$T/fx/rules.json"
expect 4 "KN-0041: thiếu deletion + check bắt buộc (không có ở cả cổ điển) ⇒ vi phạm" "thiếu luật mẫu ADR-0011 2.1: deletion required_status_checks" "chỉ báo \(XD-0034" -- --cong
echo '[{"type":"pull_request","parameters":{"required_approving_review_count":1}},{"type":"deletion"},{"type":"non_fast_forward"}]' > "$T/fx/rules.json"
echo '{"protection":{"required_status_checks":{"enforcement_level":"everyone","contexts":["CI"],"checks":[{"context":"CI"}]}}}' > "$T/fx/nhanh.json"
expect 0 "KN-0041: check bắt buộc ở branch protection cổ điển ⇒ đủ luật, chỉ báo" "chỉ báo \(XD-0034\): 1 cảnh báo" "VI PHẠM|thiếu luật mẫu" -- --cong
echo '{"protection":{"required_status_checks":{"enforcement_level":"non_admins","contexts":["CI"],"checks":[{"context":"CI"}]}}}' > "$T/fx/nhanh.json"
expect 4 "KN-0041: check cổ điển chỉ non_admins (admin vượt được) ⇒ vi phạm" "thiếu luật mẫu ADR-0011 2.1: required_status_checks \\(" "chỉ báo \\(XD-0034" -- --cong
echo '{"protection":{"required_status_checks":{"contexts":[],"checks":[]}}}' > "$T/fx/nhanh.json"
expect 4 "KN-0041: branch protection cổ điển không có check ⇒ vi phạm" "thiếu luật mẫu ADR-0011 2.1: required_status_checks" "chỉ báo \(XD-0034" -- --cong
echo '[{"type":"pull_request","parameters":{"required_approving_review_count":1}},{"type":"deletion"},{"type":"non_fast_forward"},{"type":"required_status_checks","parameters":{"required_status_checks":[]}}]' > "$T/fx/rules.json"
rm -f "$T/fx/nhanh.json"
expect 4 "KN-0041: luật check rỗng trong ruleset, không có cổ điển ⇒ vi phạm" "thiếu luật mẫu ADR-0011 2.1: required_status_checks \\(" "chỉ báo \\(XD-0034" -- --cong
rm -f "$T/fx/rules.json"
expect 4 "KN-0041: không đọc được luật ⇒ không miễn" "mở > 7 ngày: 1" "chỉ báo \(XD-0034" -- --cong

lam_sach
echo '{"report":{"findings":[{"rule":"a"},{"rule":"b"}]}}' > "$T/fx/tg.json"
echo '{}' > "$T/repo/package-lock.json"
expect 4 "--sau: gitleaks sai sha256 KHÔNG chạy; tsuguard đếm .report.findings = 2; npm audit = 3" \
  "KHÔNG khớp sha256 ghim" "" -- --sau --cong
if [[ -f "$T/fx/gitleaks-da-chay" ]]; then FAILN=$((FAILN + 1)); echo "TRƯỢT gitleaks sai sha256 vẫn bị chạy"; else PASS=$((PASS + 1)); echo "ĐẠT  gitleaks sai sha256 không bị chạy"; fi
expect 4 "--sau: dòng TSV có audit 3, gitleaks sai-sha, tsuguard 2, vi phạm 2" "${TAB}3${TAB}sai-sha${TAB}2${TAB}2$" "" -- --sau --tom-tat --cong
expect 4 "--sau: tsuguard vi phạm HARD STOP" "tsuguard: 2 phát hiện" "" -- --sau --cong

# KN-0010: in vị trí từng phát hiện tsuguard (luật/tệp/dòng/commit), KHÔNG in masked/context; gợi ý .tsuguard.toml khi thiếu.
echo '{"report":{"findings":[{"rule":"generic-api-key","path":"vec/khoa.json","line":7,"commit":"0123456789abcdef0123","masked":"MASKED-GIA-KHONG-IN","context":"NGU-CANH-KHONG-IN"}]}}' > "$T/fx/tg.json"
expect 4 "--sau (KN-0010): in luật + tệp:dòng + commit 12 ký tự" "generic-api-key  vec/khoa.json:7  0123456789ab$" "MASKED-GIA|NGU-CANH" -- --sau --cong
printf '[[allowlists]]\ndescription = "vector cong khai"\npaths = ["vec/"]\n' > "$T/repo/.gitleaks.toml"
expect 4 "--sau (KN-0010): allowlist gitleaks mà thiếu .tsuguard.toml ⇒ gợi ý" "GỢI Ý: .gitleaks.toml có allowlist" "" -- --sau --cong
printf '[[allow]]\nrule = "generic-api-key"\npath = \x27\x27\x27^vec/\x27\x27\x27\nreason = "vector"\n' > "$T/repo/.tsuguard.toml"
expect 4 "--sau (KN-0010): đã có .tsuguard.toml ⇒ không gợi ý" "" "GỢI Ý: .gitleaks.toml" -- --sau --cong
rm -f "$T/repo/.gitleaks.toml" "$T/repo/.tsuguard.toml"
echo '{"report":{"findings":[{"rule":"a"},{"rule":"b"}]}}' > "$T/fx/tg.json"

# npm audit ở thư mục con (website/) được cộng; node_modules bị bỏ qua.
mkdir -p "$T/repo/website" "$T/repo/node_modules/goi"
echo '{}' > "$T/repo/website/package-lock.json"; echo '{}' > "$T/repo/node_modules/goi/package-lock.json"
expect 4 "--sau: npm audit cả gốc lẫn website/ (3 + 3), bỏ node_modules" "npm audit \(website\): 3 lỗ hổng" "node_modules" -- --sau --cong
expect 4 "--sau: TSV cộng audit = 6" "${TAB}6${TAB}sai-sha${TAB}2${TAB}2$" "" -- --sau --tom-tat --cong
rm -rf "$T/repo/website" "$T/repo/node_modules" "$T/repo/package-lock.json"

# LO4: cargo audit thoát 1 khi có lỗ hổng ⇒ vẫn đúng MỘT số, chạy tiếp tới tsuguard; đầu ra hỏng ⇒ 0, không lỗi số học.
echo '' > "$T/repo/Cargo.lock"
expect 4 "--sau (LO4): cargo audit thoát 1 ⇒ đếm 2, chạy tiếp tới tsuguard" "cargo audit \(\.\): 2 lỗ hổng" "arithmetic|syntax error" -- --sau --cong
expect 4 "--sau (LO4): TSV in đủ, audit = 2, cargo audit tính vi phạm (3)" "${TAB}2${TAB}sai-sha${TAB}2${TAB}3$" "" -- --sau --tom-tat --cong
touch "$T/fx/cargo-hong"
expect 4 "--sau (T-1): cargo audit không ra JSON ⇒ chưa kết luận, KHÔNG tính 0" \
  "cargo audit \(\.\): KHÔNG ra kết quả.*|chưa kết luận: 1 audit phụ thuộc" "cargo audit \(\.\): 0 lỗ hổng|arithmetic|syntax error" -- --sau --cong
expect 4 "--sau (T-1): TSV cột audit '?' khi audit hỏng" "${TAB}\?${TAB}sai-sha${TAB}2${TAB}3$" "" -- --sau --tom-tat --cong
rm -f "$T/repo/Cargo.lock" "$T/fx/cargo-hong"

# ---- T-1 (rà #454): nguồn hỏng KHÔNG được tính là 0 ----
lam_sach
echo '{}' > "$T/repo/package-lock.json"; touch "$T/fx/npm-hong"
expect 4 "T-1: npm audit mất mạng (JSON không có metadata) ⇒ chưa kết luận" "npm audit \(\.\): KHÔNG ra kết quả" "npm audit \(\.\): 0 lỗ hổng" -- --sau --cong
mkdir -p "$T/repo/web"; echo '{}' > "$T/repo/web/package-lock.json"
rm -f "$T/repo/package-lock.json"; rm -f "$T/fx/npm-hong"
expect 4 "T-1: npm đọc được thì vẫn đếm như cũ, cột audit là số" "npm audit \(web\): 3 lỗ hổng" "KHÔNG ra kết quả" -- --sau --cong
rm -rf "$T/repo/web"
touch "$T/fx/run.hong"
expect 4 "T-1: gh run list hỏng ⇒ workflow '-' + chưa kết luận (không báo 0 đỏ)" "chưa kết luận: không đọc được run run_all" "workflow đỏ trên" -- --cong
expect 4 "T-1: TSV cột workflow '-'" "^org/gia${TAB}-${TAB}" "" -- --tom-tat --cong
echo '[{"workflowName":"CI","status":"completed","conclusion":"failure","databaseId":2}]' > "$T/fx/run.json"; rm -f "$T/fx/run.hong"
touch "$T/fx/pr.hong"
expect 4 "T-1: gh pr list hỏng ⇒ PR Dependabot '-(-)' + chưa kết luận; vẫn báo workflow đỏ" \
  "PR mở \(Dependabot: -, quá hạn: -\).*|chưa kết luận: không đọc được pr " "" -- --cong
expect 4 "T-1: hỏng pr không che vi phạm khác" "workflow đỏ trên main hoặc startup_failure: 1" "" -- --cong
lam_sach
touch "$T/fx/db.502"
expect 4 "T-1: API Dependabot lỗi 502 ⇒ chưa kết luận" "chưa kết luận: không đọc được db " "" -- --cong
rm -f "$T/fx/db.502"; touch "$T/fx/ss.rl"
expect 4 "T-1: hết hạn mức (cũng là HTTP 403) ⇒ chưa kết luận, không coi là 'tắt'" "chưa kết luận: không đọc được ss .*|lỗi: hết hạn mức" "" -- --cong
rm -f "$T/fx/ss.rl"; touch "$T/fx/ss.403"
expect 0 "T-1: 403 thật (tính năng tắt) vẫn chỉ '-', không vi phạm" "Secret scanning mở .*: -" "chưa kết luận" -- --cong
lam_sach

# .NET: truyền rõ solution có dự án C# (bỏ solution chỉ C++), không có solution thì từng .csproj; lỗi ⇒ chưa kết luận
printf 'Project("{8BC9}") = "a", "src/a/a.csproj"\n' > "$T/repo/A.sln"; printf 'Project("{8BC9}") = "c", "c.vcxproj"\n' > "$T/repo/C.sln"
rm -f "$T/fx/dotnet-goi"
expect 4 "dotnet: chỉ solution có .csproj, đếm gói '>'" "dotnet list package --vulnerable \(A\.sln\): 1 gói" "C\.sln" -- --sau --cong
if [[ "$(cat "$T/fx/dotnet-goi" 2>/dev/null)" == "$T/repo/A.sln" ]]; then PASS=$((PASS + 1)); echo "ĐẠT  dotnet nhận đúng đường dẫn solution"
else FAILN=$((FAILN + 1)); echo "TRƯỢT dotnet nhận: $(cat "$T/fx/dotnet-goi" 2>/dev/null)"; fi
rm -f "$T/repo/"*.sln; mkdir -p "$T/repo/src/b"; touch "$T/repo/src/b/b.csproj"
expect 4 "dotnet: không solution ⇒ từng .csproj" "dotnet list package --vulnerable \(src/b/b\.csproj\): 1 gói" "" -- --sau --cong
out=$(cd "$T" && PATH="$T/bin:$PATH" FX_DIR="$T/fx" "$SCRIPT" --sau --cong --thu-muc repo org/gia 2>&1)
if grep -q "dotnet list package --vulnerable (src/b/b.csproj): 1 gói" <<<"$out"; then PASS=$((PASS + 1)); echo "ĐẠT  --thu-muc tương đối ⇒ dotnet vẫn tìm thấy dự án (ra #456)"
else FAILN=$((FAILN + 1)); echo "TRƯỢT --thu-muc tương đối"; printf '%s\n' "$out" | grep -i dotnet; fi
touch "$T/fx/dotnet-hong"
expect 4 "T-1: dotnet lỗi khôi phục ⇒ chưa kết luận" "dotnet list package \(src/b/b\.csproj\): KHÔNG ra kết quả" "0 gói" -- --sau --cong
rm -rf "$T/repo/src" "$T/fx/dotnet-hong"
touch "$T/repo/pubspec.lock"
expect 4 "flutter: đếm gói ngừng (1)" "flutter pub outdated: 1 gói" "" -- --sau --cong
touch "$T/fx/flutter-hong"
expect 4 "T-1: flutter không ra kết quả ⇒ chưa kết luận" "flutter pub outdated: KHÔNG ra kết quả" "flutter pub outdated: 0 gói" -- --sau --cong
rm -f "$T/repo/pubspec.lock" "$T/fx/flutter-hong"
lam_sach

expect 1 "tuỳ chọn lạ ⇒ thoát 1" "Tuỳ chọn lạ" "" -- --khong-co

# ---------- HD-0061: rà sâu định kỳ ----------
lam_sach
expect 1 "--ghi-nhat-ky không kèm --sau ⇒ thoát 1" "chỉ dùng cùng --sau" "" -- --ghi-nhat-ky
raquet "$(date -d '20 days ago' +'%H:%M %d/%m/%Y')" "$(date -d '15 days ago' +'%H:%M %d/%m/%Y')"
expect 4 "cổng tuần: rà sâu gần nhất 15 ngày > 14 ⇒ vi phạm (lấy dòng MỚI nhất)" "rà sâu gần nhất cách 15 ngày > 14" "" -- --cong
raquet "$(date -d '30 days ago' +'%H:%M %d/%m/%Y')" "$(date -d '13 days ago' +'%H:%M %d/%m/%Y')"
expect 0 "cổng tuần: 13 ngày ⇒ không vi phạm, báo cáo ghi số ngày" "Rà sâu gần nhất .*: 13 ngày trước" "" -- --cong
rm -f "$T/fx/raquet.json"
expect 4 "cổng tuần: chưa có RA_QUET.md ⇒ vi phạm" "chưa có lần rà sâu nào" "" -- --cong
echo x > "$T/fx/raquet.403"
expect 0 "cổng tuần: lỗi API khác 404 (403) ⇒ không kết luận, không vi phạm" "" "chưa có lần rà sâu" -- --cong
rm -f "$T/fx/raquet.403"
expect 0 "--sau: không xét tuổi RA_QUET.md trên xa (đang rà sâu)" "" "chưa có lần rà sâu" -- --sau

lam_sach
cat > "$T/bin/npm" <<'N'
#!/usr/bin/env bash
echo '{"metadata":{"vulnerabilities":{"total":4}},"vulnerabilities":{"cross-spawn":{"severity":"critical","fixAvailable":true},"a":{"severity":"high","fixAvailable":false},"b":{"severity":"high","fixAvailable":{"name":"b","isSemVerMajor":true}},"c":{"severity":"moderate","fixAvailable":true}}}'
exit 1
N
echo '{}' > "$T/repo/package-lock.json"
expect 4 "--sau: npm audit cao/nghiêm trọng CÓ bản vá = 2 ⇒ vi phạm (không có bản vá/moderate không tính)" \
  "npm audit \(\.\): 4 lỗ hổng \(2 cao/nghiêm trọng có bản vá\).*|audit phụ thuộc: 2 lỗ hổng" "" -- --sau --cong
rm -f "$T/repo/package-lock.json"

mkdir -p "$T/repo/logs/handover"
printf -- '- **Trạng thái**: MỞ\n' > "$T/repo/logs/handover/$(date -d '20 days ago' +%Y%m%d)_LO-0001_cu.md"
printf -- '- **Trạng thái**: MỞ\n' > "$T/repo/logs/handover/$(date +%Y%m%d)_LO-0002_moi.md"
printf -- '- **Trạng thái**: ĐÓNG\n' > "$T/repo/logs/handover/$(date -d '40 days ago' +%Y%m%d)_LO-0003_dong.md"
expect 4 "--sau: phiếu MỞ quá hạn chỉ đếm phiếu cũ còn MỞ (1), không tính vi phạm" "phiếu logs/handover MỞ quá 7 ngày: 1 " "LO-0002|LO-0003|VI PHẠM NGƯỠNG \\(2" -- --sau --cong

rm -f "$T/repo/logs/RA_QUET.md"
expect 4 "--ghi-nhat-ky (cả khi vi phạm): tạo logs/RA_QUET.md" "Đã ghi nhật ký: logs/RA_QUET.md" "" -- --sau --cong --ghi-nhat-ky
for _ in $(seq 1 35); do run --sau --ghi-nhat-ky >/dev/null; done
n=$(grep -cE '^\| [0-9]{2}:[0-9]{2} [0-9]{2}/[0-9]{2}/[0-9]{4} \| [0-9]+ \| `org/gia ' "$T/repo/logs/RA_QUET.md")
if [[ "$n" == 30 ]] && head -1 "$T/repo/logs/RA_QUET.md" | grep -q '^# RA_QUET.md'; then PASS=$((PASS + 1)); echo "ĐẠT  nhật ký giữ đúng 30 dòng, giữ tiêu đề"
else FAILN=$((FAILN + 1)); echo "TRƯỢT nhật ký có $n dòng (mong 30)"; fi
rm -rf "$T/repo/logs"
mkdir -p "$T/khonggit"
out=$(cd "$T/khonggit" && PATH="$T/bin:$PATH" FX_DIR="$T/fx" "$SCRIPT" --sau --ghi-nhat-ky --thu-muc "$T/khonggit" org/gia 2>&1)
if grep -q "Không ghi nhật ký" <<<"$out" && [[ ! -e "$T/khonggit/logs" ]]; then PASS=$((PASS + 1)); echo "ĐẠT  không phải bản sao git ⇒ không ghi nhật ký, không tạo logs/"
else FAILN=$((FAILN + 1)); echo "TRƯỢT thư mục không git vẫn ghi nhật ký"; fi
echo "gitdir: $T/khong-con" > "$T/khonggit/.git"   # worktree hỏng liên kết: gitleaks quét 0 commit ⇒ sạch giả
out=$(cd "$T/khonggit" && PATH="$T/bin:$PATH" FX_DIR="$T/fx" "$SCRIPT" --sau --ghi-nhat-ky --thu-muc "$T/khonggit" org/gia 2>&1)
if grep -q "Không ghi nhật ký" <<<"$out" && grep -q "không phải bản sao git - bỏ qua" <<<"$out" && [[ ! -e "$T/khonggit/logs" ]]; then PASS=$((PASS + 1)); echo "ĐẠT  worktree hỏng liên kết ⇒ không rà, không ghi nhật ký"
else FAILN=$((FAILN + 1)); echo "TRƯỢT worktree hỏng liên kết vẫn được coi là đã rà"; fi
out=$(cd "$T/khonggit" && PATH="$T/bin:$PATH" FX_DIR="$T/fx" "$SCRIPT" --sau --cong --thu-muc "$T/khonggit" org/gia 2>&1); ma=$?
if [[ $ma == 4 ]] && grep -q "rà sâu không chạy được" <<<"$out"; then PASS=$((PASS + 1)); echo "ĐẠT  --sau --cong mà không rà được ⇒ vi phạm, không báo sạch"
else FAILN=$((FAILN + 1)); echo "TRƯỢT --sau --cong không rà được mà thoát $ma"; fi
"${G[@]}" init -q "$T/goc" && "${G[@]}" -C "$T/goc" commit -q --allow-empty -m a && "${G[@]}" -C "$T/goc" worktree add -q "$T/wt" 2>/dev/null
out=$(cd "$T/wt" && PATH="$T/bin:$PATH" FX_DIR="$T/fx" "$SCRIPT" --sau --ghi-nhat-ky --thu-muc "$T/wt" org/gia 2>&1)
if [[ -f "$T/wt/.git" && -s "$T/wt/logs/RA_QUET.md" ]] && ! grep -q "không phải bản sao git" <<<"$out"; then PASS=$((PASS + 1)); echo "ĐẠT  worktree thật ⇒ rà sâu chạy và ghi nhật ký"
else FAILN=$((FAILN + 1)); echo "TRƯỢT worktree thật bị bỏ qua"; fi
echo "khong-phai-json" > "$T/fx/tg.json"   # tsuguard không cho kết quả ⇒ TG = "-"
expect 4 "--ghi-nhat-ky: tsuguard không cho kết quả ⇒ tính vi phạm 'chưa đủ công cụ'" "rà sâu chưa đủ công cụ" "" -- --sau --cong --ghi-nhat-ky
expect 4 "--sau không --ghi-nhat-ky: tsuguard hỏng không thêm vi phạm đó" "" "chưa đủ công cụ" -- --sau --cong
# XD-0082: máy không cài được tsuguard vì Release chưa có bản cho hệ điều hành này ⇒ LƯU Ý; mọi ca không chắc vẫn là vi phạm.
printf 'SHA256SUMS.txt\ntsuguard_26.12.2401_windows-x64-setup.exe\n' > "$T/fx/tgrel.txt"
if [[ "$(uname -s)" == Linux ]]; then
  expect 4 "XD-0082: tsuguard có trên máy nhưng hỏng ⇒ vẫn vi phạm" "rà sâu chưa đủ công cụ" "chưa có bản cho hệ" -- --sau --cong --ghi-nhat-ky
  mv "$T/bin/tsuguard" "$T/tsuguard.cat"
  if command -v tsuguard >/dev/null; then echo "BỎ QUA XD-0082: máy này có tsuguard thật trong PATH"
  else
    TGTHIEU='rà sâu chưa đủ công cụ .tsuguard'
    expect 4 "XD-0082: Release chỉ có bản Windows ⇒ LƯU Ý, không vi phạm" "chưa có bản cho hệ điều hành này" "$TGTHIEU" -- --sau --cong --ghi-nhat-ky
    echo 'tsuguard_26.12.2401_linux-x64.tar.gz' >> "$T/fx/tgrel.txt"
    expect 4 "XD-0082: Release có bản Linux ⇒ vi phạm" "$TGTHIEU" "chưa có bản cho hệ" -- --sau --cong --ghi-nhat-ky
    printf 'tsuguard_1_windows-x64-setup.exe\ntsuguard_1_amd64.deb\n' > "$T/fx/tgrel.txt"
    expect 4 "XD-0082: gói .deb không ghi linux trong tên ⇒ vẫn là có bản, vi phạm" "$TGTHIEU" "chưa có bản cho hệ" -- --sau --cong --ghi-nhat-ky
    : > "$T/fx/tgrel.txt"
    expect 4 "XD-0082: danh sách tệp rỗng ⇒ vi phạm" "$TGTHIEU" "chưa có bản cho hệ" -- --sau --cong --ghi-nhat-ky
    echo 'SHA256SUMS.txt' > "$T/fx/tgrel.txt"
    expect 4 "XD-0082: tên tệp không cho biết hệ điều hành ⇒ vi phạm" "$TGTHIEU" "chưa có bản cho hệ" -- --sau --cong --ghi-nhat-ky
    touch "$T/fx/tgrel.hong"
    expect 4 "XD-0082: không đọc được danh sách tệp ⇒ vi phạm" "$TGTHIEU" "chưa có bản cho hệ" -- --sau --cong --ghi-nhat-ky
    rm -f "$T/fx/tgrel.hong"
  fi
  mv "$T/tsuguard.cat" "$T/bin/tsuguard"
fi
rm -f "$T/fx/tgrel.txt"
echo '{"report":{"findings":[]}}' > "$T/fx/tg.json"
rm -rf "$T/repo/logs" "$T/khonggit"

# ---- HD-0211: Release chính thức cao hơn latest bản kê quá 24 giờ ----
ai_fx() { jq -n --arg c "$(printf '%s' "$1" | base64 -w0)" '{content:$c}' > "$T/fx/ai.json"; }
AI_GH='{"product":"sp","channels":["github"],"version_raise":{"environment":"versions"}}'
lam_sach; ai_fx "$AI_GH"
echo "{\"tag_name\":\"v26.12.0101\",\"published_at\":\"$(ISO 3)\"}" > "$T/fx/rel.json"
echo '{"products":{"sp":{"channels":{"github":{"latest":"26.11.3001"}}}}}' > "$T/fx/bk.json"
expect 4 "HD-0211: bản kê thấp hơn Release > 24 giờ ⇒ vi phạm" "cổng cập nhật không hoạt động" "" -- --cong
echo '{"products":{}}' > "$T/fx/bk.json"
expect 4 "HD-0211: bản kê chưa có sản phẩm ⇒ vi phạm" "= chưa có, Release" "" -- --cong
echo '{"products":{"sp":{"channels":{"github":{"latest":"26.12.0101"}}}}}' > "$T/fx/bk.json"
expect 0 "HD-0211: bản kê bằng Release ⇒ không vi phạm" "" "cổng cập nhật không hoạt động" -- --cong
echo '{"products":{"sp":{"channels":{"github":{"latest":"26.12.0102"}}}}}' > "$T/fx/bk.json"
expect 0 "HD-0211: bản kê cao hơn Release ⇒ không vi phạm" "" "cổng cập nhật không hoạt động" -- --cong
echo '{"products":{}}' > "$T/fx/bk.json"
echo "{\"tag_name\":\"v26.12.0101\",\"published_at\":\"$(date -u -d '2 hours ago' +%Y-%m-%dT%H:%M:%SZ)\"}" > "$T/fx/rel.json"
expect 0 "HD-0211: Release mới 2 giờ ⇒ chưa tính" "" "cổng cập nhật không hoạt động" -- --cong
echo "{\"tag_name\":\"v26.12.0101\",\"published_at\":\"$(ISO 3)\"}" > "$T/fx/rel.json"
rm -f "$T/fx/bk.json"
expect 0 "HD-0211: không đọc được bản kê ⇒ không kết luận" "" "cổng cập nhật không hoạt động" -- --cong
echo '{"products":{}}' > "$T/fx/bk.json"
ai_fx '{"product":"sp","channels":["github"],"version_raise":{"na":"chỉ cửa hàng"}}'
expect 0 "HD-0211: version_raise na ⇒ bỏ qua" "" "cổng cập nhật không hoạt động" -- --cong
ai_fx "$AI_GH"; echo "{\"tag_name\":\"v26.12.0101\",\"published_at\":\"$(ISO 3)\"}" > "$T/fx/rel.json"
echo '{"products":{"sp":{"channels":{"github":{"latest":"99"}}}}}' > "$T/fx/bk.json"
expect 4 "HD-0211: latest sai khuôn trên bản kê ⇒ như chưa có, vi phạm" "= chưa có, Release" "" -- --cong
echo '{"products":{}}' > "$T/fx/bk.json"
echo '{"tag_name":"v26.12.0101","published_at":""}' > "$T/fx/rel.json"
expect 0 "HD-0211: published_at rỗng ⇒ không kết luận" "" "cổng cập nhật không hoạt động" -- --cong
ai_fx "$AI_GH"; echo "{\"tag_name\":\"tsudev-x-v26.11.10.2\",\"published_at\":\"$(ISO 3)\"}" > "$T/fx/rel.json"
expect 0 "HD-0211: thẻ khuôn cũ ⇒ bỏ qua" "" "cổng cập nhật không hoạt động" -- --cong
lam_sach

# ---- 17/12/2026: hết chỗ ghi tệp tạm ⇒ dừng, không ra số liệu giả, không đụng nhật ký (giả lập bằng ulimit -f 0: mọi lệnh ghi tệp lỗi) ----
mkdir -p "$T/repo/logs"; printf '| 00:00 01/12/2026 | 0 | `cu` |\n' > "$T/repo/logs/RA_QUET.md"
out=$(trap '' XFSZ; ulimit -f 0; run --sau --cong --ghi-nhat-ky); rc=$?
if [[ "$rc" == 1 ]] && grep -q "Không ghi được tệp tạm" <<<"$out" && ! grep -qE "VI PHẠM|Không vi phạm|Đã ghi" <<<"$out" \
   && [[ "$(cat "$T/repo/logs/RA_QUET.md")" == '| 00:00 01/12/2026 | 0 | `cu` |' ]]; then PASS=$((PASS + 1)); echo "ĐẠT  hết chỗ từ đầu ⇒ thoát 1, nhật ký nguyên vẹn"
else FAILN=$((FAILN + 1)); echo "TRƯỢT hết chỗ từ đầu (thoát $rc)"; printf '%s\n' "$out" | tail -8; fi
# Phản hồi API lớn hơn phần còn trống (ulimit 512 KB, vượt lần ghi thử 256 KB) ⇒ bị cắt, phải dừng chứ không thành "-" (không vi phạm).
jq -n '[range(6000)|{number:.,created_at:"2026-01-01T00:00:00Z",rule:{id:"x",security_severity_level:"high"},tool:{name:"CodeQL"},most_recent_instance:{location:{path:"x",start_line:1}}}]' > "$T/fx/cs.json"
out=$(trap '' XFSZ; ulimit -f 512; run --cong); rc=$?
if [[ "$rc" == 1 ]] && grep -q "Không ghi được tệp tạm" <<<"$out"; then PASS=$((PASS + 1)); echo "ĐẠT  hết chỗ giữa chừng ⇒ thoát 1"
else FAILN=$((FAILN + 1)); echo "TRƯỢT hết chỗ giữa chừng (thoát $rc)"; printf '%s\n' "$out" | tail -8; fi
lam_sach
# app-integrity.json không ghi được ⇒ phải dừng, không bỏ qua kiểm HD-0211 trong im lặng (rà độc lập #454).
{ printf '{"product":"sp","channels":["github"],"version_raise":{"environment":"versions"},"dem":"'; head -c 700000 /dev/zero | tr '\0' x; printf '"}'; } | base64 -w0 > "$T/ai.b64"
jq -n --rawfile c "$T/ai.b64" '{content:$c}' > "$T/fx/ai.json"
out=$(trap '' XFSZ; ulimit -f 512; run --cong); rc=$?
if [[ "$rc" == 1 ]] && grep -q "Không ghi được tệp tạm" <<<"$out"; then PASS=$((PASS + 1)); echo "ĐẠT  hết chỗ khi ghi app-integrity.json ⇒ thoát 1"
else FAILN=$((FAILN + 1)); echo "TRƯỢT hết chỗ khi ghi app-integrity.json (thoát $rc)"; printf '%s\n' "$out" | tail -8; fi
rm -rf "$T/repo/logs"; lam_sach

# ---- HD-0252: main bỏ xa bản đã phát hành ----
echo '{"tag_name":"v26.12.0101","published_at":"2026-12-01T00:00:00Z","assets":[{"name":"a-setup.exe"}]}' > "$T/fx/rel.json"
jq -n --arg t "$(ISO 9)" '{total_commits:1,commits:[{sha:"0123456789a",commit:{message:"fix: lỗi cũ",committer:{date:$t}}}]}' > "$T/fx/cmp.json"
expect 4 "HD-0252: sửa lỗi 9 ngày chưa phát hành ⇒ vi phạm" "cũ nhất 9 ngày" "" -- --cong
jq -n --arg t "$(ISO 2)" '{total_commits:1,commits:[{sha:"0123456789a",commit:{message:"fix: lỗi mới",committer:{date:$t}}}]}' > "$T/fx/cmp.json"
expect 0 "HD-0252: sửa lỗi 2 ngày ⇒ không vi phạm" "độ trễ phát hành .*ĐẠT" "QUÁ TRẦN" -- --cong
touch "$T/fx/rel.502"
expect 4 "HD-0252: không đọc được Release ⇒ chưa kết luận, không báo ĐẠT" "chưa kết luận.*do-tre-phat-hanh" "" -- --cong
lam_sach

# ---- HD-0277: thẻ phát hành v* phải được ruleset khoá ----
DK='"conditions":{"ref_name":{"include":["refs/tags/v*","refs/tags/V*"],"exclude":[]}}'
the_fx() { # $1 = trạng thái ruleset thẻ, $2 = bypass của ruleset cấm xoá
  echo '[{"ref":"refs/tags/v26.12.0101"}]' > "$T/fx/the.json"
  echo "[{\"id\":7,\"target\":\"branch\"},{\"id\":8,\"target\":\"tag\",\"enforcement\":\"$1\"},{\"id\":9,\"target\":\"tag\",\"enforcement\":\"$1\"}]" > "$T/fx/rulesets.json"
  echo "{\"bypass_actors\":$2,$DK,\"rules\":[{\"type\":\"deletion\"},{\"type\":\"update\"}]}" > "$T/fx/rs-8.json"
  echo "{\"bypass_actors\":[{\"actor_type\":\"RepositoryRole\",\"actor_id\":5}],$DK,\"rules\":[{\"type\":\"creation\"}]}" > "$T/fx/rs-9.json"
}
the_fx active '[]'
expect 0 "HD-0277: đủ hai ruleset thẻ ⇒ không vi phạm" "Không vi phạm ngưỡng" "chưa được ruleset khoá" -- --cong
the_fx disabled '[]'
expect 4 "HD-0277: ruleset thẻ đang tắt ⇒ vi phạm" "thiếu luật: deletion update creation" "" -- --cong
the_fx active '[{"actor_id":5}]'
expect 4 "HD-0277: có người vượt được luật cấm xoá ⇒ vi phạm" "thiếu luật: deletion update \(" "" -- --cong
the_fx active '[]'; sed -i 's#refs/tags/v\*#refs/tags/nightly*#' "$T/fx/rs-9.json"
expect 4 "HD-0277: ruleset không áp cho v* ⇒ vi phạm" "thiếu luật: creation \(" "" -- --cong
the_fx active '[]'; touch "$T/fx/rs-9.502"
expect 4 "HD-0277: không đọc được ruleset ⇒ chưa kết luận" "chưa kết luận.*ruleset-the" "" -- --cong
the_fx active '[]'; sed -i 's/"actor_id":5/"actor_id":4/' "$T/fx/rs-9.json"
expect 4 "HD-0277: vai trò khác admin tạo được thẻ ⇒ vi phạm" "thiếu luật: creation \(" "" -- --cong
the_fx active '[]'; sed -i 's/"bypass_actors":[^]]*],//' "$T/fx/rs-9.json"
expect 4 "HD-0277: không thấy danh sách người vượt ⇒ vi phạm" "thiếu luật: creation \(" "" -- --cong
the_fx active '[]'; touch "$T/fx/rulesets.403"
expect 4 "HD-0277: repo Public không đọc được ruleset ⇒ chưa kết luận" "chưa kết luận.*ruleset-the" "" -- --cong
echo '{"default_branch":"main","private":true}' > "$T/fx/repo.json"
expect 0 "HD-0277: repo Private gói Free ⇒ chỉ báo" "chỉ báo \(HD-0277\)" "chưa kết luận" -- --cong
lam_sach; echo '[{"ref":"refs/tags/vendor-1"}]' > "$T/fx/the.json"
expect 0 "HD-0277: thẻ không phải bản phát hành ⇒ bỏ qua" "" "chưa được ruleset khoá" -- --cong
lam_sach

echo "---- $PASS đạt, $FAILN trượt"
[[ "$FAILN" == 0 ]]
