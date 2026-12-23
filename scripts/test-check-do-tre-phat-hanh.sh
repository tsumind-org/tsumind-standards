#!/usr/bin/env bash
# Kiểm thử scripts/check-do-tre-phat-hanh.sh bằng `gh` giả (không gọi mạng).
set -uo pipefail
SCRIPT="$(cd "$(dirname "$0")" && pwd)/check-do-tre-phat-hanh.sh"
command -v jq >/dev/null || { echo "BỎ QUA: cần jq"; exit 0; }
T="$(mktemp -d)"; trap 'rm -rf -- "$T"' EXIT
FAIL=0; DAT=0; export TRE_BAY=1800000000 FX="$T/fx"; mkdir -p "$T/bin" "$FX"
cat > "$T/bin/gh" <<'G'
#!/usr/bin/env bash
u="$2"
case "$u" in
  */releases/latest) f=rel ;; */contents/app-integrity.json*) f=ai ;;
  */compare/*) p="${u##*page=}"; f="cmp$p" ;;
  *) echo '{"default_branch":"main"}'; exit 0 ;;
esac
if [ -f "$FX/$f.502" ]; then echo "gh: Bad Gateway (HTTP 502)" >&2; exit 1; fi
if [ ! -f "$FX/$f" ]; then echo "gh: Not Found (HTTP 404)" >&2; exit 1; fi
cat "$FX/$f"
G
chmod +x "$T/bin/gh"; export PATH="$T/bin:$PATH"
moi() { rm -f "$FX"/*; echo '{"tag_name":"v26.12.0101"}' > "$FX/rel"; echo '{"total_commits":0,"commits":[]}' > "$FX/cmp1"; }
cm() { # cm <giờ trước> <thông điệp>...: dựng trang 1
  local ds='[]'
  while [ $# -gt 0 ]; do
    ds=$(jq -c --arg t "$(date -u -d "@$((TRE_BAY - $1 * 3600))" +%Y-%m-%dT%H:%M:%SZ)" --arg m "$(printf '%b' "$2")" '. + [{sha:"abcdef1234567",commit:{message:$m,committer:{date:$t}}}]' <<<"$ds"); shift 2
  done
  jq -c '{total_commits: length, commits: .}' <<<"$ds" > "$FX/cmp1"
}
bang() { jq -cn --arg c "$(printf '%s' "$1" | base64 -w0)" '{content: $c}' > "$FX/ai"; }
thu() { # thu <mã> <mẫu grep> <tên>
  local ra rc=0; ra=$("$SCRIPT" org/gia 2>&1) || rc=$?
  if [ "$rc" = "$1" ] && grep -qE -- "$2" <<<"$ra"; then DAT=$((DAT + 1)); echo "  ĐẠT   $3"; else FAIL=$((FAIL + 1)); echo "  TRƯỢT $3 (mã $rc, cần $1): $ra"; fi
}
moi; rm "$FX/rel"; thu 0 'không áp dụng' "chưa có Release"
moi; thu 0 'ĐẠT' "không có commit mới"
moi; cm 160 'fix: lỗi A'; thu 0 'ĐẠT.*1 người dùng' "sửa lỗi 6 ngày thì trong trần"
moi; cm 200 'fix: lỗi A' 2 'feat(ui): nút mới'; thu 4 '2 thay đổi.*cũ nhất 8 ngày.*lỗi A' "tính theo commit cũ nhất"
moi; cm 900 'docs: x' 900 'chore: y' 900 'feat(website): z' 900 'fix(ci): t' 900 'fix(ios): u' 900 'chore(deps-dev): v'; thu 0 ' 0 người dùng' "loại và phạm vi không nằm trong tệp cài"
moi; cm 30 'fix(security): kiểm chứng chỉ'; thu 4 '1 bản vá bảo mật.*30 giờ' "vá bảo mật quá 24 giờ"
moi; cm 20 'fix: vá lỗ hổng'; thu 0 'ĐẠT' "vá bảo mật trong 24 giờ"
moi; cm 30 'build(deps): nâng x\n\nVá GHSA-aaaa-bbbb-cccc'; thu 4 'bản vá bảo mật' "mã lỗ hổng trong thân commit phụ thuộc"
moi; cm 30 'feat: đổi tên miền\n\nsửa security.txt và trang bảo mật'; thu 0 'ĐẠT' "chữ security trong thân commit thường không tính"
moi; cm 900 'build(deps): nâng filelock vá CVE-2026-1 ở phụ thuộc phát triển'; thu 0 ' 0 người dùng' "phụ thuộc phát triển"
moi; cm 200 'feat!: phá tương thích' 200 'Merge branch x'; thu 4 '1 thay đổi' "dấu chấm than, commit không theo khuôn"
moi; cm 200 'fix: A'; bang '{"release_freeze":{"reason":"chờ khoá updater của chủ dự án","until":"2027-02-01"}}'; thu 0 'ĐANG ĐÓNG BĂNG tới 2027-02-01' "đóng băng còn hạn"
moi; cm 200 'fix: A'; bang '{"release_freeze":{"reason":"chờ khoá updater của chủ dự án","until":"2027-01-10"}}'; thu 4 'hết hạn 2027-01-10' "đóng băng hết hạn"
moi; cm 200 'fix: A'; bang '{"release_freeze":{"reason":"chờ khoá updater của chủ dự án","until":"2028-01-10"}}'; thu 4 'quá 90 ngày' "đóng băng quá dài"
moi; cm 200 'fix: A'; bang '{"release_freeze":true}'; thu 4 'sai khuôn' "đóng băng thiếu lý do và hạn"
moi; cm 200 'fix: A'; touch "$FX/ai.502"; thu 1 'CHƯA KẾT LUẬN' "không đọc được cờ đóng băng"
moi; touch "$FX/cmp1.502"; thu 1 'CHƯA KẾT LUẬN' "không đọc được danh sách commit thì không báo ĐẠT"
moi; touch "$FX/rel.502"; thu 1 'CHƯA KẾT LUẬN' "không đọc được Release khác với chưa có Release"
moi; jq -cn '{total_commits: 101, commits: [range(100) | {sha:"0123456789a", commit:{message:"docs: x", committer:{date:"2027-01-14T00:00:00Z"}}}]}' > "$FX/cmp1"
jq -cn '{total_commits: 101, commits: [{sha:"0123456789a", commit:{message:"fix: trang hai", committer:{date:"2027-01-01T00:00:00Z"}}}]}' > "$FX/cmp2"
thu 4 'trang hai' "đọc cả trang thứ hai"
echo "Kết quả: $DAT đạt, $FAIL hỏng"; [ "$FAIL" = 0 ]
