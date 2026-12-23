#!/usr/bin/env bash
# test-chu-github-la.sh - kiểm mẫu của cổng 5r trong check-standards.sh (HD-0249). Lấy mẫu từ chính tệp cổng, không chép lại.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
eval "$(grep -m1 '^CHU_LA=' check-standards.sh)"
loi=0
ca() { # mong (co|khong) chuỗi
  if grep -qiE "$CHU_LA" <<<"$2"; then kq=co; else kq=khong; fi
  if [[ $kq == "$1" ]]; then echo "  ĐẠT   $2"; else echo "  TRƯỢT ($kq, mong $1) $2"; loi=1; fi
}
ca co 'https://github.com/tsumind/scoop-bucket'
ca co 'git@github.com:Tsumind/x.git'
ca co 'https://raw.githubusercontent.com/tsumind/x/main/a.sh'
ca co 'https://api.github.com/repos/tsumind/x'
ca co 'brew tap tsumind/tap'
ca co 'brew install --cask tsumind/tap/tsudisk'
ca co '      - uses: tsumind/action@v1'
ca co "      - uses: 'tsumind/action@v1'"
ca khong 'scoop install tsumind/tsudisk'
ca khong 'brew install --cask tsumind-org/tap/tsudisk'
ca khong 'https://github.com/tsumind-org/tsumind/releases'
ca khong 'uses: tsumind-org/tsumind/.github/workflows/x.yml@abc'
ca khong "import x from '@tsumind/ui'"
ca khong 'https://tsumind.com/git/scoop-bucket'
ca khong 'https://github.com/tsumind-dev/winget-pkgs'
exit $loi
