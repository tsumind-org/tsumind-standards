#!/usr/bin/env python3
"""check-action-pins.py - mọi GitHub Action `MUST` ghim bằng SHA 40 ký tự (SECURITY_BASELINE.md mục 4.4),
và với `--mang`, SHA đó `MUST` có thật trong repo của chính action.

Nguồn: phiếu XD-U6WQK (app-lich 13/12/2026): `actions/setup-java` bị ghim bằng SHA của `actions/setup-node`
(cùng chú thích `# v7.2.0`), nằm im nhiều phiên, chỉ lộ khi runner chạy thật.

Cách dùng:
  check-action-pins.py [--root <repo>]          kiểm cú pháp, không gọi mạng
  check-action-pins.py [--root <repo>] --mang   kiểm luôn SHA có thật (cần `gh` + mạng)
Đầu ra: mỗi lỗi một dòng `TRUOT <tệp>:<dòng>: ...`. Mã thoát: 0 đạt, 1 có lỗi, 2 sai tham số.

Bỏ qua: action cục bộ (`./...`), `docker://...`. Workflow dùng lại (`<o>/<r>/.github/workflows/x.yml@ref`) cũng phải ghim SHA.
SHA có thể là commit hoặc ĐỐI TƯỢNG THẺ chú giải (vd. `github/codeql-action`): `commits/<sha>` trả 422 cho thẻ, nên hỏi
thêm `git/tags/<sha>` trước khi báo sai.
"""
import argparse
import os
import re
import subprocess
import sys

USES = re.compile(r'^\s*(?:-\s+)?uses:\s*["\']?([^\s"\'#]+)')
SHA = re.compile(r'@[0-9a-f]{40}$')


def co_that(kho: str, sha: str) -> bool:
    for duong in (f'repos/{kho}/commits/{sha}', f'repos/{kho}/git/tags/{sha}'):
        r = subprocess.run(['gh', 'api', duong, '--jq', '.sha'], capture_output=True, text=True)
        if r.returncode == 0:
            return True
    return False


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default='.')
    ap.add_argument('--mang', action='store_true')
    a = ap.parse_args()
    thu_muc = os.path.join(a.root, '.github', 'workflows')
    loi = 0
    da_kiem = 0
    if os.path.isdir(thu_muc):
        for ten in sorted(os.listdir(thu_muc)):
            if not ten.endswith(('.yml', '.yaml')):
                continue
            tep = os.path.join(thu_muc, ten)
            with open(tep, encoding='utf-8', errors='replace') as f:
                for so, dong in enumerate(f, 1):
                    m = USES.match(dong)
                    if not m:
                        continue
                    ref = m.group(1)
                    if ref.startswith(('./', 'docker://')):
                        continue
                    da_kiem += 1
                    vi_tri = f'.github/workflows/{ten}:{so}'
                    if not SHA.search(ref):
                        print(f"TRUOT {vi_tri}: '{ref}' không ghim bằng SHA 40 ký tự")
                        loi += 1
                        continue
                    if a.mang:
                        kho = '/'.join(ref.split('@')[0].split('/')[:2])
                        sha = ref.rsplit('@', 1)[1]
                        if not co_that(kho, sha):
                            print(f'TRUOT {vi_tri}: SHA {sha} không có trong {kho} (không phải commit, không phải thẻ) - chép nhầm SHA action khác?')
                            loi += 1
    print(f'DA KIEM {da_kiem} action' + (' (kể cả SHA có thật)' if a.mang else ''))
    return 1 if loi else 0


if __name__ == '__main__':
    sys.exit(main())
