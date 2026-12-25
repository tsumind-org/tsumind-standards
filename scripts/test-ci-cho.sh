#!/usr/bin/env bash
# test-ci-cho.sh - test scripts/ci-cho.sh bằng `gh`/`curl` giả (không gọi mạng). Chạy: ./scripts/test-ci-cho.sh
# Ca: xanh, đỏ (in job + dòng lỗi), check ứng dụng ngoài không tính, 0 run ⇒ dispatch đúng workflow một lần, hết trần + sự cố ⇒ 3,
# check mới nhất theo tên (KN4: đỏ cũ/xanh mới, xanh cũ/đỏ mới, run trùng), chờ run trễ sau dispatch (KN4), thiếu check bắt buộc ⇒ 5,
# workflow còn xếp hàng chưa có check ⇒ không XANH sớm (LO-0002).
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SCRIPT="$HERE/ci-cho.sh"
command -v jq >/dev/null 2>&1 || { echo "BỎ QUA: cần jq cho gh giả"; exit 0; }
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
PASS=0; FAILN=0

mkdir -p "$T/bin" "$T/repo/.github/workflows" "$T/fx"
# gh giả: pulls/<n> ⇒ sha<n>/nhanh<n>; check-runs đọc $T/fx/<sha>.json qua jq; workflow run ghi vào $T/fx/dispatch.log.
cat > "$T/bin/gh" <<'G'
#!/usr/bin/env bash
FX="$FX_DIR"
# Lỗi HTTP như gh thật: thân JSON ra stdout, "gh: ... (HTTP nnn)" ra stderr, thoát 1. LOI_HTTP="<mẫu đường dẫn>|<mã>|<số lần>" (LO-0007).
if [[ "$1" == api && -n "${LOI_HTTP:-}" ]]; then
  IFS='|' read -r lm lma lsl <<<"$LOI_HTTP"
  if [[ "$2" == *$lm* ]]; then
    n=$(cat "$FX/dem-loi" 2>/dev/null || echo 0); echo $((n + 1)) > "$FX/dem-loi"
    if (( n < lsl )); then
      [[ "$lma" == mang ]] && { echo "error connecting to api.github.com" >&2; exit 1; }
      tb="API rate limit exceeded"; [[ "$lma" == 403q ]] && tb="Resource not accessible"
      echo "{\"message\":\"$tb\",\"status\":\"${lma%q}\"}"; echo "gh: $tb (HTTP ${lma%q})" >&2; exit 1
    fi
  fi
fi
case "$1 $2" in
  "api user") echo agent; exit 0 ;;
  "repo view") echo upstream/goc; exit 0 ;;   # như hard fork chưa `gh repo set-default`: gh trả repo upstream (LO1)
  "workflow run") echo "$3 $*" >> "$FX/dispatch.log"
    # Mô phỏng lần chạy thật 03/12: run dispatch có ngay ($FX/sau-kich.json); run trễ của sự kiện PR tới sau ($FX/tre.json, TRE_GIA giây).
    ref="${!#}"; s="sha${ref#nhanh}"
    [[ -f "$FX/sau-kich.json" ]] && cp "$FX/sau-kich.json" "$FX/$s.json"
    # Ghi nguyên tử (cp ra tệp tạm rồi mv): cp thẳng làm script đọc trúng JSON dở trên runner chậm ⇒ ca chập chờn (CI #314).
    [[ -f "$FX/tre.json" ]] && ( sleep "${TRE_GIA:-1}"; cp "$FX/tre.json" "$FX/$s.json.tmp" && mv -f "$FX/$s.json.tmp" "$FX/$s.json" ) >/dev/null 2>&1 &
    exit 0 ;;
  "run view") echo "2026-12-03T00:00:00.0Z   TRƯỢT test_gia hỏng"; exit 0 ;;
esac
if [[ "$1" == api ]]; then
  url="$2"; shift 2; q="."
  while [[ $# -gt 0 ]]; do [[ "$1" == --jq ]] && q="$2"; shift; done
  case "$url" in
    */pulls/77) n=$(cat "$FX/loi77" 2>/dev/null || echo 0); echo $((n + 1)) > "$FX/loi77"   # lỗi mạng vài lần đầu rồi hết (LO-0007)
      (( n < ${LOI_GIA:-2} )) && { echo "error connecting to api.github.com" >&2; exit 1; }
      echo '{"head":{"sha":"sha1","ref":"nhanh1"},"base":{"ref":"main"},"mergeable_state":""}' | jq -r "$q" ;;
    */pulls/404) echo '{"message":"Not Found","status":"404"}'; echo "gh: Not Found (HTTP 404)" >&2; exit 1 ;;   # gh api 404 kèm --jq: in "  -" rồi thoát 1 (LO1)
    */pulls/*) n="${url##*/pulls/}"; echo "{\"head\":{\"sha\":\"sha$n\",\"ref\":\"nhanh$n\"},\"base\":{\"ref\":\"main\"},$(cat "$FX/pr-$n" 2>/dev/null)\"mergeable_state\":\"$(cat "$FX/ms" 2>/dev/null)\"}" | jq -r "$q" ;;
    */branches/*/protection/required_status_checks) f="$FX/protection.json"; [[ -f "$f" ]] || echo '{"contexts":[]}' > "$f"; jq -r "$q" "$f" ;;
    graphql) [[ -f "$FX/luong.json" ]] || { echo "gh: Bad Gateway (HTTP 502)" >&2; exit 1; }; jq -r "$q" "$FX/luong.json" ;;
    */rules/branches/*) f="$FX/rules.json"; [[ -f "$f" ]] || echo '[]' > "$f"; jq -r "$q" "$f" ;;
    */commits/rutgon) echo '{"sha":"sha92"}' | jq -r "$q" ;;
    */commits/khong-co) echo '{"message":"No commit found","status":"422"}'; echo "gh: No commit found (HTTP 422)" >&2; exit 1 ;;
    */commits/*/status) { cat "$FX/statuses.json" 2>/dev/null || echo '{"statuses":[]}'; } | jq -r "$q" ;;
    */commits/*/check-runs*) s="${url#*/commits/}"; s="${s%%/*}"
      f="$FX/$s.json"; [[ -f "$f" ]] || echo '{"check_runs":[]}' > "$f"; jq -r "$q" "$f" ;;
    */actions/runs*) s="${url#*head_sha=}"; s="${s%%&*}"   # run đang chạy gắn SHA: $FX/runs-<sha>.json (LO-0002)
      f="$FX/runs-$s.json"; [[ -f "$f" ]] || f=/dev/null; { cat "$f" 2>/dev/null; [[ -s "$f" ]] || echo '{"workflow_runs":[]}'; } | jq -r "$q" ;;
    *) echo '[]' ;;
  esac
  exit 0
fi
exit 0
G
cat > "$T/bin/curl" <<'C'
#!/usr/bin/env bash
cat "$FX_DIR/status.json"
C
chmod +x "$T/bin/gh" "$T/bin/curl"
echo '{"components":[{"name":"Actions","status":"operational"}],"incidents":[]}' > "$T/fx/status.json"
printf 'on:\n  pull_request:\n  workflow_dispatch:\n' > "$T/repo/.github/workflows/ci.yml"
printf 'on:\n  push:\n    branches: [main]\n  workflow_dispatch:\n' > "$T/repo/.github/workflows/scorecard.yml"
printf 'on:\n  pull_request:\n' > "$T/repo/.github/workflows/khong-dispatch.yml"
git -C "$T/repo" init -q 2>/dev/null

run() { (cd "$T/repo" && PATH="$T/bin:$PATH" FX_DIR="$T/fx" GH_TOKEN=gia REPO=org/gia NHIP=0 "$@") ; }
cr() { # cr <sha> <json các check_run>
  echo "{\"check_runs\":[$2]}" > "$T/fx/$1.json"
}
A='"app":{"slug":"github-actions"}'
expect() { # expect <mã mong đợi> <mô tả> <mẫu grep phải có trong output | -> <lệnh...>
  local want="$1" name="$2" pat="$3" out got; shift 3
  out=$(run "$@" 2>&1); got=$?
  if [[ "$got" == "$want" ]] && { [[ "$pat" == - ]] || grep -qE -- "$pat" <<<"$out"; }; then
    PASS=$((PASS+1)); echo "  ok   $name"
  else
    FAILN=$((FAILN+1)); echo "  HỎNG $name (mong $want, được $got)"; tail -5 <<<"$out"
  fi
}

cr sha1 "{\"name\":\"build\",\"status\":\"completed\",\"conclusion\":\"success\",$A}"
expect 0 "PR xanh" "XANH 1" "$SCRIPT" 1

cr sha2 "{\"name\":\"build\",\"status\":\"completed\",\"conclusion\":\"failure\",\"html_url\":\"https://github.com/org/gia/actions/runs/7/job/9\",$A},{\"name\":\"lint\",\"status\":\"completed\",\"conclusion\":\"success\",$A}"
expect 1 "PR đỏ in job hỏng + dòng TRƯỢT" "build \[failure\]" "$SCRIPT" 1 2
expect 1 "PR đỏ in dòng lỗi từ log" "TRƯỢT test_gia" "$SCRIPT" 2

# Check của ứng dụng ngoài (GitGuardian) không tính là CI đã chạy; 0 run + TRE=0 ⇒ dispatch workflow có pull_request + workflow_dispatch.
cr sha3 '{"name":"GitGuardian","status":"completed","conclusion":"success","app":{"slug":"gitguardian"}}'
rm -f "$T/fx/dispatch.log"
expect 2 "0 run github-actions ⇒ không coi là xong, hết trần" "HẾT TRẦN" env TRE=0 HAN_CHO=0 "$SCRIPT" 3
if [[ "$(cat "$T/fx/dispatch.log" 2>/dev/null)" == "ci.yml workflow run ci.yml -R org/gia --ref nhanh3" ]]; then
  PASS=$((PASS+1)); echo "  ok   dispatch đúng ci.yml --ref nhánh PR, bỏ scorecard (push) và workflow thiếu workflow_dispatch"
else
  FAILN=$((FAILN+1)); echo "  HỎNG dispatch sai: $(cat "$T/fx/dispatch.log" 2>/dev/null)"
fi
rm -f "$T/fx/dispatch.log"
expect 2 "--khong-kich không dispatch" - env TRE=0 HAN_CHO=0 "$SCRIPT" --khong-kich 3
if [[ ! -f "$T/fx/dispatch.log" ]]; then PASS=$((PASS+1)); echo "  ok   --khong-kich: không có lệnh workflow run"
else FAILN=$((FAILN+1)); echo "  HỎNG --khong-kich vẫn dispatch"; fi

echo '{"components":[{"name":"Actions","status":"major_outage"}],"incidents":[{"name":"Incident with Actions","status":"investigating"}]}' > "$T/fx/status.json"
expect 3 "hết trần, 0 run, GitHub sự cố ⇒ thoát 3" "Actions=major_outage" env TRE=0 HAN_CHO=0 "$SCRIPT" 3

cr sha4 "{\"name\":\"build\",\"status\":\"in_progress\",\"conclusion\":null,$A}"
expect 2 "check còn chạy ⇒ chờ tới trần (không báo xanh sớm)" "HẾT TRẦN" env HAN_CHO=0 "$SCRIPT" 4
expect 4 "tham số lạ ⇒ thoát 4" - "$SCRIPT" --la
expect 4 "HAN_CHO lẻ ⇒ thoát 4, không treo" "số giây nguyên" env HAN_CHO=0.5 "$SCRIPT" 1

# KN4 lỗi 1: kết luận theo check-run MỚI NHẤT theo tên (ruleset chỉ xét bản mới nhất).
ck() { # ck <tên> <kết luận> <started_at> <id>
  echo "{\"name\":\"$1\",\"status\":\"completed\",\"conclusion\":\"$2\",\"started_at\":\"$3\",\"id\":$4,\"html_url\":\"https://github.com/org/gia/actions/runs/$4/job/1\",$A}"
}
echo '{"components":[{"name":"Actions","status":"operational"}],"incidents":[]}' > "$T/fx/status.json"
cr sha5 "$(ck build failure 2026-12-03T01:00:00Z 51),$(ck build success 2026-12-03T02:00:00Z 52)"
expect 0 "đỏ cũ + xanh mới cùng tên (chạy lại job) ⇒ XANH" "XANH 5 .* 1 check" "$SCRIPT" 5
cr sha6 "$(ck build success 2026-12-03T01:00:00Z 61),$(ck build failure 2026-12-03T02:00:00Z 62)"
expect 1 "xanh cũ + đỏ mới cùng tên ⇒ ĐỎ, chỉ in check mới" "runs/62/" "$SCRIPT" 6
if run "$SCRIPT" 6 2>&1 | grep -q "runs/61/"; then FAILN=$((FAILN+1)); echo "  HỎNG in cả check xanh cũ"
else PASS=$((PASS+1)); echo "  ok   không in check cũ đã bị thay"; fi
cr sha7 "$(ck build success 2026-12-03T01:00:00Z 71),$(ck lint success 2026-12-03T01:00:00Z 72),$(ck build success 2026-12-03T02:00:00Z 73),$(ck lint success 2026-12-03T02:00:00Z 74)"
expect 0 "run trùng (dispatch + sự kiện PR) không đếm đôi" "XANH 7 .* 2 check" "$SCRIPT" 7
cr sha8 "$(ck build success 2026-12-03T01:00:00Z 81),{\"name\":\"build\",\"status\":\"queued\",\"conclusion\":null,\"started_at\":null,\"id\":82,$A}"
expect 2 "xanh cũ + bản mới đang xếp hàng ⇒ chưa xong" "HẾT TRẦN" env HAN_CHO=0 "$SCRIPT" 8

# KN4 lỗi 2: đã dispatch ⇒ sau khi xanh chờ thêm CI_CHO_SAU_KICH cho run trễ của sự kiện PR.
rm -f "$T/fx/dispatch.log"
cr sau-kich "$(ck build success 2026-12-03T01:00:00Z 91)"
expect 0 "dispatch xanh, không run trễ ⇒ chờ thêm rồi XANH" "chờ thêm 1s cho run trễ" env TRE=0 CI_CHO_SAU_KICH=1 NHIP=0.2 HAN_CHO=20 "$SCRIPT" 9
cr tre "$(ck build success 2026-12-03T01:00:00Z 101),$(ck build failure 2026-12-03T02:00:00Z 102)"
expect 1 "run trễ của sự kiện PR đỏ tới trong lúc chờ ⇒ ĐỎ" "runs/102/" env TRE=0 CI_CHO_SAU_KICH=3 TRE_GIA=1 NHIP=0.2 HAN_CHO=20 "$SCRIPT" 10
expect 0 "không dispatch ⇒ không chờ thêm" "XANH 1" env CI_CHO_SAU_KICH=999 HAN_CHO=5 "$SCRIPT" 1
rm -f "$T/fx/sau-kich.json" "$T/fx/tre.json"

# Tuỳ chọn KN4: check bắt buộc của ruleset chưa có ⇒ thoát 5.
echo '[{"type":"required_status_checks","parameters":{"required_status_checks":[{"context":"build"},{"context":"Quét bảo mật"}]}}]' > "$T/fx/rules.json"
expect 5 "thiếu check bắt buộc của ruleset ⇒ thoát 5, in tên" "Quét bảo mật" env TRE=0 "$SCRIPT" 1
expect 2 "thiếu check bắt buộc ⇒ chờ thêm tới TRE, không kết luận sớm (LO-0002)" "còn đòi: build,Quét bảo mật|còn đòi: Quét bảo mật" env TRE=999 HAN_CHO=1 NHIP=0.2 "$SCRIPT" 1
echo '[{"type":"required_status_checks","parameters":{"required_status_checks":[{"context":"build"}]}}]' > "$T/fx/rules.json"
expect 0 "đủ check bắt buộc ⇒ XANH" "XANH 1" "$SCRIPT" 1
echo '{"contexts":["build","Quét secret (gitleaks)"]}' > "$T/fx/protection.json"
expect 5 "thiếu check bắt buộc của bảo vệ nhánh cổ điển ⇒ thoát 5" "Quét secret" env TRE=0 "$SCRIPT" 1
rm -f "$T/fx/protection.json"
echo blocked > "$T/fx/ms"
expect 0 "xanh nhưng PR vẫn blocked (sự cố) ⇒ LƯU Ý, mã 0" "LƯU Ý: GitHub vẫn chặn gộp #1" "$SCRIPT" 1
rm -f "$T/fx/ms"

echo '[]' > "$T/fx/rules.json"   # ruleset không đòi check riêng: cô lập lớp (a) khỏi lớp (c)
# LO-0002: workflow CodeQL xong (3 check xanh) nhưng workflow CI còn xếp hàng, chưa tạo check-run ⇒ KHÔNG báo XANH.
cr sha11 "$(ck "Analyze (rust)" success 2026-12-04T01:00:00Z 111),$(ck "Analyze (js)" success 2026-12-04T01:00:00Z 112)"
echo '{"workflow_runs":[{"id":1,"name":"CodeQL","status":"completed"},{"id":2,"name":"CI","status":"queued"}]}' > "$T/fx/runs-sha11.json"
expect 2 "LO-0002: check xanh nhưng còn workflow run xếp hàng ⇒ chưa xong" "còn 1 workflow run chưa xong" env HAN_CHO=1 NHIP=0.2 "$SCRIPT" 11
if run env HAN_CHO=1 NHIP=0.2 "$SCRIPT" 11 2>&1 | grep -q "XANH 11"; then FAILN=$((FAILN+1)); echo "  HỎNG LO-0002 vẫn báo XANH sớm"
else PASS=$((PASS+1)); echo "  ok   LO-0002: không in XANH khi còn run xếp hàng"; fi
echo '{"workflow_runs":[{"id":1,"name":"CodeQL","status":"completed"},{"id":2,"name":"CI","status":"completed"}]}' > "$T/fx/runs-sha11.json"
expect 0 "LO-0002: mọi run xong ⇒ XANH" "XANH 11 .* 2 check" "$SCRIPT" 11
echo '{"workflow_runs":[{"id":3,"name":"Deploy","status":"waiting"}]}' > "$T/fx/runs-sha11.json"
expect 0 "run 'waiting' (chờ duyệt environment) không chặn mãi" "XANH 11" "$SCRIPT" 11
rm -f "$T/fx/runs-sha11.json"

# LO1: repo fork có `upstream`, chưa set-default ⇒ lấy REPO từ origin, không theo `gh repo view`; PR không có ⇒ mã 4.
git -C "$T/repo" remote add origin git@github.com:org/fork.git
git -C "$T/repo" remote add upstream https://github.com/upstream/goc.git
cr sha1 "{\"name\":\"build\",\"status\":\"completed\",\"conclusion\":\"success\",$A}"
expect 0 "fork (LO1): REPO lấy từ origin (ssh), không lấy upstream" "ci-cho: org/fork," env -u REPO "$SCRIPT" 1
git -C "$T/repo" remote set-url origin https://github.com/org/fork.git
expect 0 "fork (LO1): origin https cũng chuẩn hoá về org/fork" "ci-cho: org/fork," env -u REPO "$SCRIPT" 1
git -C "$T/repo" remote remove origin
expect 0 "không có origin ⇒ dự phòng gh repo view" "ci-cho: upstream/goc," env -u REPO "$SCRIPT" 1
git -C "$T/repo" remote remove upstream
loi() { rm -f "$T/fx/dem-loi"; } # đặt lại bộ đếm lỗi giả
loi; expect 0 "LO-0007: 403 giới hạn tần suất một lần ⇒ thử lại, rồi XANH" "lỗi tạm thời .lần 1/5" env "LOI_HTTP=pulls/1|403|1" NHIP=0.1 HAN_CHO=20 "$SCRIPT" 1
loi; expect 4 "LO-0007: 403 mãi ⇒ mã 4, không nói 'không thấy PR'" "KHÔNG phải CI đỏ" env "LOI_HTTP=pulls/1|403|99" NHIP=0.1 HAN_CHO=20 "$SCRIPT" 1
cp "$T/fx/rules.json" "$T/fx/rules.bak" 2>/dev/null || echo '[]' > "$T/fx/rules.bak"
echo '[{"type":"required_status_checks","parameters":{"required_status_checks":[{"context":"BB"}]}}]' > "$T/fx/rules.json"
loi; expect 4 "LO-0007: đọc ruleset lỗi mạng ⇒ mã 4, KHÔNG báo XANH" "check bắt buộc" env "LOI_HTTP=rules/branches|mang|99" TRE=0 NHIP=0.1 HAN_CHO=20 "$SCRIPT" 1
loi; expect 5 "LO-0007: đọc ruleset lỗi 2 lần rồi được ⇒ vẫn bắt check thiếu" "BB" env "LOI_HTTP=rules/branches|502|2" TRE=0 NHIP=0.1 HAN_CHO=20 "$SCRIPT" 1
loi; expect 5 "LO-0007: bảo vệ cổ điển 403 thiếu quyền ⇒ vẫn xét ruleset" "BB" env "LOI_HTTP=/protection/|403q|99" TRE=0 NHIP=0.1 HAN_CHO=20 "$SCRIPT" 1
loi; expect 0 "ruleset 403 thiếu quyền ⇒ kèm LƯU Ý" "không có quyền đọc ruleset" env "LOI_HTTP=rules/branches|403q|99" TRE=0 NHIP=0.1 HAN_CHO=20 "$SCRIPT" 1
loi; expect 5 "LO-0007: bảo vệ cổ điển 404 ⇒ vẫn xét ruleset" "BB" env "LOI_HTTP=/protection/|404|99" TRE=0 NHIP=0.1 HAN_CHO=20 "$SCRIPT" 1
mv "$T/fx/rules.bak" "$T/fx/rules.json"
sed 's/"conclusion": *"success"/"conclusion":"startup_failure"/g' "$T/fx/sha1.json" > "$T/fx/sha78.json"
expect 1 "check kết thúc startup_failure ⇒ ĐỎ" "startup_failure" env HAN_CHO=20 "$SCRIPT" 78
loi; expect 4 "LO-0007: --tat-ca, đọc danh sách PR lỗi ⇒ mã 4, không nói 'không có PR'" "danh sách PR" env "LOI_HTTP=pulls?state|mang|99" NHIP=0.1 "$SCRIPT" --tat-ca
loi; expect 4 "LO-0007: --tat-ca, đọc tài khoản lỗi ⇒ mã 4 có giải thích" "đọc tài khoản" env "LOI_HTTP=user|mang|99" NHIP=0.1 "$SCRIPT" --tat-ca
rm -f "$T/fx/loi77"
expect 0 "LO-0007: gh api lỗi 2 nhịp đầu ⇒ thử lại, rồi XANH" "lỗi tạm thời .lần 2/5" env NHIP=0.2 HAN_CHO=20 "$SCRIPT" 77
rm -f "$T/fx/loi77"
expect 4 "LO-0007: gh api lỗi mãi ⇒ mã 4 có giải thích, không phải 1" "KHÔNG phải CI đỏ" env LOI_GIA=99 NHIP=0.2 HAN_CHO=20 "$SCRIPT" 77
expect 4 "PR không tồn tại (LO1) ⇒ mã 4, in 'không thấy PR'" "không thấy PR 404 ở org/gia" "$SCRIPT" 404
expect 4 "REPO sai dạng ⇒ mã 4" "không xác định được REPO" env REPO=khong-hop-le "$SCRIPT" 1

# LO-0066: năm ca còn báo nhầm.
echo '[]' > "$T/fx/rules.json"
cr sha80 "{\"name\":\"build\",\"status\":\"in_progress\",\"conclusion\":\"success\",\"id\":801,\"html_url\":\"https://github.com/org/gia/actions/runs/80/job/801\",$A}"
echo '{"workflow_runs":[{"id":80,"workflow_id":1,"name":"CI","status":"in_progress","conclusion":null}]}' > "$T/fx/runs-sha80.json"
expect 0 "LO-0066: check kẹt in_progress đã có kết luận ⇒ XANH, in lệnh chạy lại" "gh run rerun -R org/gia --job 801" env TRE=0 HAN_CHO=20 "$SCRIPT" 80
expect 2 "LO-0066: check kẹt chưa đủ TRE giây ⇒ còn chờ run" "HẾT TRẦN" env TRE=999 HAN_CHO=1 NHIP=0.2 "$SCRIPT" 80
sed 's/"success"/"failure"/' "$T/fx/sha80.json" > "$T/fx/sha81.json"
expect 1 "LO-0066: check kẹt mà kết luận hỏng ⇒ ĐỎ" "build \[failure\]" env HAN_CHO=20 "$SCRIPT" 81
cr sha82 "$(ck build stale 2026-12-23T01:00:00Z 820)"
expect 1 "LO-0066: stale không tính xanh" "build \[stale\]" env HAN_CHO=20 "$SCRIPT" 82
cr sha83 "$(ck build success 2026-12-23T01:00:00Z 830)"
echo '"merged_at":"2026-12-23T01:00:00Z","state":"closed",' > "$T/fx/pr-83"
expect 6 "LO-0066: PR đã gộp ⇒ dừng, mã 6" "PR đã gộp" "$SCRIPT" 83
cr sha84 "{\"name\":\"build\",\"status\":\"in_progress\",\"conclusion\":null,$A}"
echo '"merged_at":null,"state":"closed",' > "$T/fx/pr-84"
expect 6 "LO-0066: PR đã đóng khi check còn chạy ⇒ dừng, mã 6" "PR đã đóng" env HAN_CHO=20 "$SCRIPT" 84
expect 1 "LO-0066: một PR đỏ, một PR đã gộp ⇒ vẫn mã 1" "PR đã gộp" "$SCRIPT" 82 83
echo '{"workflow_runs":[{"id":850,"workflow_id":1,"name":"CI","status":"completed","conclusion":"startup_failure","html_url":"https://github.com/org/gia/actions/runs/850"}]}' > "$T/fx/runs-sha85.json"
expect 1 "LO-0066: startup_failure không sinh check nào ⇒ ĐỎ ngay, không chờ trần" "workflow CI \[startup_failure\]" env TRE=999 HAN_CHO=20 "$SCRIPT" 85
cp "$T/fx/runs-sha85.json" "$T/fx/runs-sha86.json"; cr sha86 "$(ck lint success 2026-12-23T01:00:00Z 860)"
expect 1 "LO-0066: startup_failure cạnh check xanh khác ⇒ ĐỎ" "workflow CI \[startup_failure\]" env HAN_CHO=20 "$SCRIPT" 86
echo '{"workflow_runs":[{"id":870,"workflow_id":1,"name":"CI","status":"completed","conclusion":"startup_failure"},{"id":871,"workflow_id":1,"name":"CI","status":"completed","conclusion":"success"}]}' > "$T/fx/runs-sha87.json"
cr sha87 "$(ck build success 2026-12-23T01:00:00Z 871)"
expect 0 "LO-0066: startup_failure cũ, run mới xanh ⇒ XANH" "XANH 87" env HAN_CHO=20 "$SCRIPT" 87
echo '[{"type":"required_status_checks","parameters":{"required_status_checks":[{"context":"build"},{"context":"GitGuardian"}]}}]' > "$T/fx/rules.json"
gg() { echo "{\"name\":\"GitGuardian\",\"status\":\"$1\",\"conclusion\":$2,\"id\":9,\"app\":{\"slug\":\"gitguardian\"}}"; }
B="$(ck build success 2026-12-23T01:00:00Z 880)"
cr sha88 "$B,$(gg completed '"failure"')"
expect 1 "LO-0066: check bắt buộc của ứng dụng ngoài đỏ ⇒ ĐỎ" "- GitGuardian" env HAN_CHO=20 "$SCRIPT" 88
cr sha89 "$B,$(gg in_progress null)"
expect 5 "LO-0066: check bắt buộc của ứng dụng ngoài chưa xong ⇒ thiếu, mã 5" "GitGuardian" env TRE=0 HAN_CHO=20 "$SCRIPT" 89
cr sha90 "$B,$(gg completed '"success"')"
expect 0 "LO-0066: check bắt buộc của ứng dụng ngoài xanh ⇒ XANH" "XANH 90" env HAN_CHO=20 "$SCRIPT" 90
echo '[{"type":"required_status_checks","parameters":{"required_status_checks":[{"context":"build"},{"context":"ci/ngoai"}]}}]' > "$T/fx/rules.json"
echo '{"statuses":[{"context":"ci/ngoai","state":"error"}]}' > "$T/fx/statuses.json"
expect 1 "LO-0066: commit status bắt buộc bị lỗi ⇒ ĐỎ" "- ci/ngoai" env HAN_CHO=20 "$SCRIPT" 90
rm -f "$T/fx/statuses.json"; echo '[]' > "$T/fx/rules.json"; cr sha91 "$B,$(gg completed '"failure"')"
expect 0 "LO-0071: ứng dụng ngoài đỏ nhưng không bắt buộc ⇒ mã 0, nêu tên, không gọi là XANH" "check đỏ .không bắt buộc.: GitGuardian" env HAN_CHO=20 "$SCRIPT" 91
khong_xanh() { if run env HAN_CHO=20 NHIP=0.1 TRE=0 "$SCRIPT" "$1" 2>&1 | grep -q "XANH $1"; then FAILN=$((FAILN+1)); echo "  HỎNG $2"; else PASS=$((PASS+1)); echo "  ok   $2"; fi; }
khong_xanh 91 "LO-0071: không in XANH khi check ngoài đỏ"
echo '[{"type":"pull_request","parameters":{"required_review_thread_resolution":true}}]' > "$T/fx/rules.json"
cp "$T/fx/sha90.json" "$T/fx/sha97.json"
lg() { echo "{\"data\":{\"repository\":{\"pullRequest\":{\"reviewThreads\":{\"pageInfo\":{\"hasNextPage\":${2:-false}},\"nodes\":[$1]}}}}}" > "$T/fx/luong.json"; }
lg '{"isResolved":false},{"isResolved":true},{"isResolved":false}'
expect 0 "LO-0071: còn luồng bình luận mở ⇒ nêu số luồng" "2 luồng bình luận chưa giải quyết" env HAN_CHO=20 "$SCRIPT" 97
khong_xanh 97 "LO-0071: không in XANH khi còn luồng mở"
lg '{"isResolved":true}'; expect 0 "LO-0071: mọi luồng đã giải quyết ⇒ XANH" "XANH 97" env HAN_CHO=20 "$SCRIPT" 97
rm "$T/fx/luong.json"; expect 0 "LO-0071: không đọc được luồng ⇒ nói rõ" "không đọc đủ luồng bình luận" env HAN_CHO=20 "$SCRIPT" 97
echo '[]' > "$T/fx/rules.json"
expect 0 "LO-0071: ruleset không đòi giải quyết luồng ⇒ XANH" "XANH 97" env HAN_CHO=20 "$SCRIPT" 97
lg '{"isResolved":false}'
expect 0 "LO-0071: không đòi mà còn luồng mở ⇒ XANH kèm LƯU Ý" "LƯU Ý: còn 1 luồng" env HAN_CHO=20 "$SCRIPT" 97
loi; expect 0 "LO-0071: repo Private không đọc được ruleset, còn luồng ⇒ CÒN VIỆC" "CÒN VIỆC 97" env "LOI_HTTP=rules/branches|403q|99" TRE=0 NHIP=0.1 HAN_CHO=20 "$SCRIPT" 97
lg '{"isResolved":true}'
loi; expect 0 "LO-0071: repo Private không đọc được ruleset, hết luồng ⇒ XANH" "XANH 97" env "LOI_HTTP=rules/branches|403q|99" TRE=0 NHIP=0.1 HAN_CHO=20 "$SCRIPT" 97
echo '[{"type":"pull_request","parameters":{"required_review_thread_resolution":true}}]' > "$T/fx/rules.json"
lg '{"isResolved":true}' true; expect 0 "LO-0071: hơn 100 luồng ⇒ không kết luận XANH" "CÒN VIỆC 97" env HAN_CHO=20 "$SCRIPT" 97
echo '[]' > "$T/fx/rules.json"; rm "$T/fx/luong.json"
cr sha98 "$B,$(gg in_progress null)"
expect 0 "LO-0071: check ngoài chưa xong quá hạn ⇒ CÒN VIỆC, nêu tên" "check chưa xong: GitGuardian" env TRE=0 HAN_CHO=20 "$SCRIPT" 98
khong_xanh 98 "LO-0071: không in XANH khi check ngoài còn chạy"
( sleep 1; cr sha98 "$B,$(gg completed '"success"')" ) & expect 0 "LO-0071: check ngoài xong trong hạn ⇒ chờ rồi XANH" "XANH 98" env TRE=15 NHIP=0.2 HAN_CHO=20 "$SCRIPT" 98; wait
cp "$T/fx/sha90.json" "$T/fx/sha99.json"; echo '{"statuses":[{"context":"ci/ngoai","state":"pending"}]}' > "$T/fx/statuses.json"
expect 0 "LO-0071: commit status còn pending ⇒ CÒN VIỆC" "check chưa xong: ci/ngoai" env TRE=0 HAN_CHO=20 "$SCRIPT" 99
rm "$T/fx/statuses.json"

# Rà độc lập PR #501: workflow hỏng với 0 job, kẹt + hỏng cùng lúc, lỗi API danh sách run, hơn 100 check.
hongf='{"id":920,"workflow_id":5,"name":".github/workflows/ci.yml","status":"completed","conclusion":"failure","check_suite_id":5920}'
cr sha92 "$(ck lint success 2026-12-23T01:00:00Z 921)"
echo "{\"workflow_runs\":[$hongf]}" > "$T/fx/runs-sha92.json"
expect 1 "run failure 0 job cạnh check xanh ⇒ ĐỎ" "ci.yml \[failure\] không sinh job" env HAN_CHO=20 "$SCRIPT" 92
cp "$T/fx/runs-sha92.json" "$T/fx/runs-sha93.json"
expect 1 "run failure 0 job, không check nào ⇒ ĐỎ ngay" "ci.yml \[failure\]" env TRE=999 HAN_CHO=20 "$SCRIPT" 93
cr sha94 "{\"name\":\"tuy-chon\",\"status\":\"completed\",\"conclusion\":\"success\",\"id\":941,\"check_suite\":{\"id\":5940},$A}"
echo '{"workflow_runs":[{"id":940,"workflow_id":6,"name":"CI","status":"completed","conclusion":"failure","check_suite_id":5940}]}' > "$T/fx/runs-sha94.json"
expect 0 "run failure nhưng có check-run ⇒ kết luận theo check mới nhất, không đếm đôi" "XANH 94" env HAN_CHO=20 "$SCRIPT" 94
cp "$T/fx/sha80.json" "$T/fx/sha95.json"
echo "{\"workflow_runs\":[{\"id\":80,\"workflow_id\":1,\"name\":\"CI\",\"status\":\"in_progress\",\"conclusion\":null},{\"id\":81,\"workflow_id\":2,\"name\":\"Quet\",\"status\":\"completed\",\"conclusion\":\"startup_failure\"}]}" > "$T/fx/runs-sha95.json"
expect 1 "check kẹt + workflow khác hỏng ⇒ ĐỎ, không quên workflow hỏng" "Quet \[startup_failure\]" env TRE=0 HAN_CHO=20 "$SCRIPT" 95
loi; expect 4 "đọc danh sách run lỗi mãi ⇒ mã 4, KHÔNG báo XANH" "danh sách workflow run" env "LOI_HTTP=actions/runs|502|99" NHIP=0.1 HAN_CHO=20 "$SCRIPT" 92
loi; expect 1 "đọc danh sách run lỗi 2 lần rồi được ⇒ vẫn bắt workflow hỏng" "ci.yml \[failure\]" env "LOI_HTTP=actions/runs|502|2" NHIP=0.1 HAN_CHO=20 "$SCRIPT" 92
echo "{\"total_count\":101,\"check_runs\":[$(ck build success 2026-12-23T01:00:00Z 960)]}" > "$T/fx/sha96.json"
expect 2 "còn check chưa đọc được (hơn 100) ⇒ không kết luận XANH" "hơn 100 check-run" env HAN_CHO=1 NHIP=0.2 "$SCRIPT" 96

expect 1 "SHA rút gọn được đổi thành SHA đủ trước khi đọc workflow run" "ĐỎ rutgon .sha92" env HAN_CHO=20 "$SCRIPT" rutgon
expect 4 "đích không tồn tại ⇒ mã 4" - env NHIP=0.1 HAN_CHO=20 "$SCRIPT" khong-co

echo "Kết quả: $PASS đạt, $FAILN hỏng"
[[ $FAILN == 0 ]]
