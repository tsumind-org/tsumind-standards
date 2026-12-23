#!/usr/bin/env bash
# Kiểm thử scripts/trang-thai-sao-luu.sh bằng thư mục trạng thái giả (không đụng trạng thái thật).
set -u
SCRIPT="$(cd "$(dirname "$0")" && pwd)/trang-thai-sao-luu.sh"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/test-tt-sl.XXXXXX")" || exit 2
trap 'rm -rf -- "$TMP"' EXIT
FAIL=0
ok()  { echo "  ĐẠT   $1"; }
bad() { echo "  TRƯỢT $1"; FAIL=$((FAIL + 1)); }
export TSU_SAOLUU_DIR="$TMP" TSU_SAOLUU_KHONG_PING=1
BAY=1800000000; export TSU_SAOLUU_BAY=$BAY
chay() { bash "$SCRIPT" "$@" 2>&1; }

echo "[1] chưa có dữ liệu ⇒ KHẨN"
out=$(chay); rc=$?
[ $rc -eq 2 ] && ok "mã thoát 2" || bad "mã thoát 2 (được $rc)"
echo "$out" | grep -q 'KHẨN' && ok "in KHẨN" || bad "in KHẨN"
echo "$out" | grep -q 'Bật laptop LM' && ok "in hướng dẫn bật LM" || bad "in hướng dẫn bật LM"

echo "[2] ĐẠT cách 3 giờ ⇒ 0"
echo $((BAY - 3*3600)) > "$TMP/dat-cuoi"; echo 0 > "$TMP/so-truot"
out=$(chay); rc=$?
[ $rc -eq 0 ] && ok "mã thoát 0" || bad "mã thoát 0 (được $rc)"
echo "$out" | grep -q 'Bật laptop LM' && bad "không được nhắc khi đã đạt" || ok "không nhắc khi đã đạt"

echo "[3] ĐẠT cách 30 giờ ⇒ CẦN XEM (1)"
echo $((BAY - 30*3600)) > "$TMP/dat-cuoi"; echo 12 > "$TMP/so-truot"
out=$(chay); rc=$?
[ $rc -eq 1 ] && ok "mã thoát 1" || bad "mã thoát 1 (được $rc)"
echo "$out" | grep -q 'CẦN XEM' && ok "in CẦN XEM" || bad "in CẦN XEM"

echo "[4] ĐẠT cách 100 giờ ⇒ KHẨN (2) và nhắc git push"
echo $((BAY - 100*3600)) > "$TMP/dat-cuoi"
out=$(chay); rc=$?
[ $rc -eq 2 ] && ok "mã thoát 2" || bad "mã thoát 2 (được $rc)"
echo "$out" | grep -q 'git push' && ok "nhắc git push" || bad "nhắc git push"

echo "[5] --ngan in đúng một dòng"
n=$(chay --ngan | wc -l); [ "$n" -eq 1 ] && ok "một dòng" || bad "một dòng (được $n)"

echo "[6] tầng nóng quá 6 giờ nâng ĐẠT lên CẦN XEM"
echo $((BAY - 2*3600)) > "$TMP/dat-cuoi"; echo $((BAY - 9*3600)) > "$TMP/nong-cuoi"
chay >/dev/null; rc=$?; [ $rc -eq 1 ] && ok "mã thoát 1" || bad "mã thoát 1 (được $rc)"
echo $((BAY - 1*3600)) > "$TMP/nong-cuoi"
chay >/dev/null; rc=$?; [ $rc -eq 0 ] && ok "tầng nóng mới ⇒ 0" || bad "tầng nóng mới ⇒ 0 (được $rc)"

echo "[7] tệp rác không làm hỏng script và không rò nội dung lạ"
echo 'khong-phai-so; echo ROLEAK' > "$TMP/dat-cuoi"
out=$(chay); echo "$out" | grep -q ROLEAK && bad "thực thi nội dung tệp" || ok "chỉ lấy chữ số, không thực thi"

echo "[7b] máy không thuộc diện sao lưu LM"
rm -f "$TMP/dat-cuoi" "$TMP/so-truot" "$TMP/nong-cuoi"
echo 'LM chỉ nối laptop DELL' > "$TMP/khong-ap-dung"
out=$(chay --ngan); rc=$?
{ [ $rc -eq 0 ] && echo "$out" | grep -q 'KHÔNG ÁP DỤNG.*laptop DELL' && [ "$(wc -l <<<"$out")" -eq 1 ]; } && ok "có lý do ⇒ mã 0, một dòng" || bad "có lý do ⇒ mã 0 (được $rc: $out)"
echo "$out" | grep -q 'ĐẠT' && bad "không được nói là ĐẠT" || ok "không nói là ĐẠT"
echo '  ' > "$TMP/khong-ap-dung"; out=$(chay); rc=$?
{ [ $rc -eq 2 ] && echo "$out" | grep -q 'chưa ghi lý do'; } && ok "không lý do ⇒ vẫn KHẨN" || bad "không lý do ⇒ vẫn KHẨN (được $rc)"
echo 'muốn tắt cảnh báo' > "$TMP/khong-ap-dung"
echo $((BAY - 100*3600)) > "$TMP/dat-cuoi"; out=$(chay); rc=$?
{ [ $rc -eq 2 ] && echo "$out" | grep -q 'từng sao lưu'; } && ok "từng ĐẠT ⇒ bỏ qua dấu, vẫn KHẨN" || bad "từng ĐẠT ⇒ bỏ qua dấu (được $rc)"
rm -f "$TMP/dat-cuoi"; echo 3 > "$TMP/so-truot"; chay >/dev/null; rc=$?
[ $rc -eq 2 ] && ok "từng trượt ⇒ bỏ qua dấu" || bad "từng trượt ⇒ bỏ qua dấu (được $rc)"
rm -f "$TMP/khong-ap-dung" "$TMP/so-truot"

echo "[8] địa chỉ LM lấy từ ssh config, không ghi cứng (ssh và ping giả)"
mkdir "$TMP/bin"
printf '#!/bin/sh\necho "user x"; echo "hostname $GIA_HOST"\n' > "$TMP/bin/ssh"
printf '#!/bin/sh\necho "$@" > "%s/ping-goi"\n' "$TMP" > "$TMP/bin/ping"
chmod +x "$TMP/bin/ssh" "$TMP/bin/ping"
chay_gia() { env -u TSU_SAOLUU_LM_IP TSU_SAOLUU_KHONG_PING=0 PATH="$TMP/bin:$PATH" "$@" bash "$SCRIPT" --ngan 2>&1; }
out=$(chay_gia GIA_HOST=may-gia.invalid)
{ echo "$out" | grep -q 'LM thấy' && grep -q 'may-gia.invalid' "$TMP/ping-goi"; } && ok "ping HostName trong ssh config" || bad "ping HostName trong ssh config"
rm -f "$TMP/ping-goi"; out=$(chay_gia GIA_HOST=tsumind-lm)
{ echo "$out" | grep -q 'chưa khai địa chỉ' && [ ! -e "$TMP/ping-goi" ]; } && ok "chưa khai alias ⇒ nói rõ, không ping" || bad "chưa khai alias ⇒ nói rõ, không ping"
chay_gia GIA_HOST=may-gia.invalid TSU_SAOLUU_LM_IP=bien.invalid >/dev/null
grep -q 'bien.invalid' "$TMP/ping-goi" && ok "biến môi trường thắng ssh config" || bad "biến môi trường thắng ssh config"

[ "$FAIL" -eq 0 ] && { echo "KẾT QUẢ: đạt."; exit 0; } || { echo "KẾT QUẢ: $FAIL ca trượt."; exit 1; }
