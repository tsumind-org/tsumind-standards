#!/usr/bin/env python3
"""Kiểm thử check-chu-github-la.py: mẫu, miễn trừ câu cấm, chạy thật trên repo git tạm."""
import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path

CONG = Path(__file__).resolve().parent / "check-chu-github-la.py"
sp = importlib.util.spec_from_file_location("cong", CONG)
m = importlib.util.module_from_spec(sp)
sp.loader.exec_module(m)

MA = {
    "vi-pham": """https://github.com/tsumind/scoop-bucket
git@github.com:Tsumind/x.git
https://raw.githubusercontent.com/tsumind/x/main/a.sh
https://api.github.com/repos/tsumind/x
brew tap tsumind/tap
brew install --cask tsumind/tap/tsudisk
brew install 'tsumind/tap/x'
brew upgrade tsumind/tap/x
brew install tsumind/khac/x
tap "tsumind/tap"
- uses: tsumind/action@v1
- uses: 'tsumind/action@v1'
repository: tsumind/x
gh repo clone tsumind/x
npm i github:tsumind/x
image: ghcr.io/tsumind/x:1""",
    "sach": """scoop install tsumind/tsudisk
brew install --cask tsumind-org/tap/tsudisk
macOS: brew install --cask tsumind-org/tap/x. Windows: scoop install tsumind/x
https://github.com/tsumind-org/tsumind/releases
uses: tsumind-org/tsumind/.github/workflows/x.yml@abc
import x from '@tsumind/ui'
https://tsumind.com/git/scoop-bucket
https://github.com/tsumind-dev/winget-pkgs
~/projects/tsumind/tapes""",
}
loi = 0


def ca(ten, dung):
    global loi
    loi += not dung
    print("  ĐẠT  " if dung else "  TRƯỢT", ten)


for mong, ds in MA.items():
    for d in ds.splitlines():
        ca(f"{mong}: {d}", m.xet(d, False) == mong)
ca("md: câu cấm được miễn", m.xet("- `MUST NOT` dùng `github.com/tsumind/...`, tap `tsumind/tap`: của người khác.", True) == "mien")
ca("md: KHÔNG BAO GIỜ được miễn", m.xet("KHÔNG BAO GIỜ dùng `tsumind/...` (vd. `brew install tsumind/tap/x`).", True) == "mien")
ca("md: câu cấm ở câu sau không cứu", m.xet("Chạy `brew tap tsumind/tap` ngay. MUST NOT dùng bản cũ.", True) == "vi-pham")
ca("md: câu cấm ở câu trước không cứu", m.xet("MUST NOT dùng bản cũ. Chạy `brew tap tsumind/tap`.", True) == "vi-pham")
ca("mã: câu cấm không miễn", m.xet("# MUST NOT dùng tsumind/tap", False) == "vi-pham")
with tempfile.TemporaryDirectory() as t:

    def chay():
        subprocess.run(["git", "add", "-A"], cwd=t, check=True)
        return subprocess.run([sys.executable, "-I", str(CONG), "--root", t], capture_output=True, text=True).returncode

    subprocess.run(["git", "init", "-q"], cwd=t, check=True)
    (Path(t) / "a.md").write_text("scoop install tsumind/x\n", encoding="utf-8")
    (Path(t) / "logs").mkdir()
    (Path(t) / "logs/b.md").write_text("brew tap tsumind/tap\n", encoding="utf-8")
    ca("repo sạch, bỏ qua logs/ => 0", chay() == 0)
    (Path(t) / "Brewfile").write_text('tap "tsumind/tap"\n', encoding="utf-8")
    ca("repo có vi phạm => 1", chay() == 1)
print("KẾT QUẢ:", "đạt hết" if not loi else f"{loi} ca trượt")
sys.exit(bool(loi))
