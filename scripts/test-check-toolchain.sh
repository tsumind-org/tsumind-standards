#!/usr/bin/env bash
# Kiểm thử scripts/check-toolchain.py (ADR-0041). Chạy: bash scripts/test-check-toolchain.sh
set -uo pipefail
D="$(cd "$(dirname "$0")/.." && pwd)"; G="$D/scripts/check-toolchain.py"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
dat=0; truot=0
cat > "$T/chuan.json" <<'EOF'
{"schema":1,"han_ngay":30,"cong_cu":{
 "flutter":{"chuan":"3.50.3","truoc":"3.50.2","nang_ngay":"2026-12-18","toi_thieu_bao_mat":null},
 "rust":{"chuan":"1.100.1","truoc":"1.99.1","nang_ngay":"2026-12-18","toi_thieu_bao_mat":"1.95.0"},
 "node":{"chuan":"26.15.0","truoc":"26.14.0","nang_ngay":"2026-12-18","toi_thieu_bao_mat":null},
 "jdk":{"chuan":"21","truoc":"17","nang_ngay":"2026-12-18","toi_thieu_bao_mat":null}}}
EOF
ca() { # ca <tên> <mã mong đợi> <chuỗi phải có> <ngày>
  local out rc; out="$(python3 "$G" --root "$T/r" --chuan "$T/chuan.json" --hom-nay "$4" 2>&1)"; rc=$?
  if [[ $rc -eq $2 ]] && grep -q -- "$3" <<< "$out"; then dat=$((dat+1)); echo "  DAT  $1"
  else truot=$((truot+1)); echo "  TRUOT $1 (ma $rc, mong $2)"; printf '%s\n' "$out" | sed 's/^/        /'; fi
}
moi() { rm -rf "$T/r"; mkdir -p "$T/r/.github/workflows" "$T/r/.tsu"; }

moi; ca "repo không ghim gì" 0 "không ghim" 2026-12-20
moi; printf '[toolchain]\nchannel = "1.100.1"\n' > "$T/r/rust-toolchain.toml"; echo 26.14.0 > "$T/r/.nvmrc"
printf "    - uses: x\n      with:\n        flutter-version: '3.50.2'\n        java-version: '21'\n" > "$T/r/.github/workflows/ci.yml"
ca "đúng chuẩn và bản liền trước" 0 "DAT flutter 3.50.2" 2026-12-20
moi; echo 'env:\n  FLUTTER_VERSION: "3.47.8"' > "$T/r/.github/workflows/ci.yml"; printf 'env:\n  FLUTTER_VERSION: "3.47.8"\n' > "$T/r/.github/workflows/ci.yml"
ca "lệch trong hạn = LƯU Ý" 0 "LUU Y flutter 3.47.8" 2026-12-20
ca "ngày liền trước hạn chót còn LƯU Ý (LO-0064)" 0 "LUU Y flutter 3.47.8.*TRƯỢT từ 17/01/2027" 2027-01-16
ca "đúng ngày hạn chót = TRƯỢT (LO-0064)" 1 "TRUOT flutter 3.47.8" 2027-01-17
ca "lệch quá hạn = TRƯỢT" 1 "TRUOT flutter 3.47.8" 2027-01-20
moi; printf '[toolchain]\nchannel = "stable"\n' > "$T/r/rust-toolchain.toml"
ca "ghim trôi trong hạn" 0 "ghim trôi" 2026-12-20
ca "ghim trôi quá hạn" 1 "TRUOT rust stable" 2027-02-01
moi; printf '[toolchain]\nchannel = "1.90.0"\n' > "$T/r/rust-toolchain.toml"
ca "dưới mức tối thiểu bảo mật TRƯỢT ngay" 1 "tối thiểu bảo mật" 2026-12-19
printf '[{"cong_cu":"rust","ban":"1.90.0","ly_do":"thu","het_han":"2027-06-01"}]' > "$T/r/.tsu/toolchain-ngoai-le.json"
ca "ngoại lệ KHÔNG miễn mức tối thiểu bảo mật" 1 "tối thiểu bảo mật" 2026-12-19
moi; echo 24 > "$T/r/.nvmrc"; printf '[{"cong_cu":"node","ban":"24","ly_do":"fork upstream","het_han":"2027-03-01"}]' > "$T/r/.tsu/toolchain-ngoai-le.json"
ca "ngoại lệ còn hạn" 0 "ngoại lệ tới 2027-03-01" 2027-02-15
ca "ngoại lệ hết hạn" 1 "TRUOT node 24" 2027-03-02
moi; printf '      - run: echo\n        # java-version: 11\n        java-version: 17.0.9\n' > "$T/r/.github/workflows/a.yml"
ca "JDK so theo bản lớn, bỏ dòng chú thích" 0 "DAT jdk 17.0.9" 2027-05-01
moi; echo 'khong-phai-json' > "$T/r/.tsu/toolchain-ngoai-le.json"; echo 26.15.0 > "$T/r/.nvmrc"
ca "tệp ngoại lệ hỏng = TRƯỢT" 1 "không phải mảng JSON" 2026-12-20

moi; printf '      - if: env.FLUTTER_VERSION == "3.47.0"\n        run: FLUTTER_VERSION=$(cat .v)\n' > "$T/r/.github/workflows/a.yml"
ca "không bắt nhầm == và \$( (góp ý rà độc lập b)" 0 "không ghim" 2027-05-01
moi; printf '      - uses: actions/setup-node@x\n        with:\n          node-version: 18.20.0\n      - uses: dtolnay/rust-toolchain@x\n        with:\n          toolchain: 1.99.1\n' > "$T/r/.github/workflows/a.yml"
ca "đọc node-version và toolchain trong workflow" 1 "TRUOT node 18.20.0" 2027-05-01
moi; printf '[{"cong_cu":"rust","ban":"1.96.0","ly_do":"x","het_han":"31/12/2027"}]' > "$T/r/.tsu/toolchain-ngoai-le.json"; printf '[toolchain]\nchannel = "1.96.0"\n' > "$T/r/rust-toolchain.toml"
ca "lỗi đầu vào bất ngờ ra mã 2 (góp ý a)" 2 "LOI ValueError" 2026-12-20

# --mau: quét thư mục mẫu lồng nhau, lệch là TRƯỢT ngay kể cả trong hạn (LO-0064)
ca_mau() {
  local out rc; out="$(python3 "$G" --mau "$T/mau" --chuan "$T/chuan.json" --hom-nay 2026-12-20 2>&1)"; rc=$?
  if [[ $rc -eq $2 ]] && grep -qF -- "$3" <<< "$out"; then dat=$((dat+1)); echo "  DAT  $1"
  else truot=$((truot+1)); echo "  TRUOT $1 (ma $rc, mong $2)"; printf '%s\n' "$out" | sed 's/^/        /'; fi
}
ca_mau "--mau thiếu thư mục = mã 2" 2 "LOI không có thư mục mẫu"
mkdir -p "$T/mau/a/b"; ca_mau "--mau không có dòng ghim nào = mã 2" 2 "LOI không đọc được dòng ghim"
printf "          node-version: '26.15.0'\n" > "$T/mau/a/b/x.yml"
ca_mau "--mau đúng chuẩn" 0 "DAT node 26.15.0"
printf "          node-version: '22'\n" > "$T/mau/a/b/y.yaml"
ca_mau "--mau ghim trôi TRƯỢT ngay trong hạn" 1 "TRUOT node 22 (a/b/y.yaml:1)"
moi; printf '[{"cong_cu":"node","ban":"22","ly_do":"x","het_han":"2027-06-01"}]' > "$T/r/.tsu/toolchain-ngoai-le.json"
out="$(python3 "$G" --root "$T/r" --mau "$T/mau" --chuan "$T/chuan.json" --hom-nay 2026-12-20 2>&1)"; rc=$?
if [[ $rc -eq 1 ]]; then dat=$((dat+1)); echo "  DAT  --mau không nhận ngoại lệ của repo"
else truot=$((truot+1)); echo "  TRUOT --mau không nhận ngoại lệ của repo (ma $rc)"; fi

echo "Kết quả: $dat đạt, $truot trượt"
[[ $truot -eq 0 ]]
