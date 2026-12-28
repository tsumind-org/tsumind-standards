#!/usr/bin/env python3
"""Kiểm thử check-ten-moi-truong.py và phần Lotus Share của ruleset-mau.py."""
import importlib.util
import pathlib
import subprocess
import sys
import tempfile

D = pathlib.Path(__file__).resolve().parent
hong = 0


def ca(ten, dat):
    global hong
    hong += not dat
    print(("ĐẠT   " if dat else "TRƯỢT ") + ten)


def chay(noi_dung):
    with tempfile.TemporaryDirectory() as t:
        if noi_dung is not None:
            w = pathlib.Path(t, ".github/workflows")
            w.mkdir(parents=True)
            (w / "a.yml").write_text(noi_dung, encoding="utf-8")
        r = subprocess.run([sys.executable, "-I", str(D / "check-ten-moi-truong.py"), "--root", t], capture_output=True, text=True)
        return r.returncode, r.stdout


for ten in ("release", "release-android", "production", "versions", "staging", "preview", "apple", "packages", "bot", "github-pages"):
    ca(f"nhận {ten}", chay(f"jobs:\n  a:\n    environment: {ten}\n")[0] == 0)
for ten in ("ky-android", "ky-updater", "prod", "Release", "release-", "san-xuat"):
    ma, ra = chay(f"jobs:\n  a:\n    environment: {ten}\n")
    ca(f"bắt {ten} kèm số dòng", ma == 1 and f"a.yml:3 `{ten}`" in ra)
ca("dạng khối", chay("jobs:\n  a:\n    environment:\n      # ghi chú\n      url: https://x\n      name: 'ky-x'\n")[0] == 1)
ca("dạng khối, tên đúng", chay("jobs:\n  a:\n    environment:\n      name: production # web\n      url: https://x\n")[0] == 0)
ca("dạng {name: x}", chay("jobs:\n  a:\n    environment: { name: ky-x, url: https://x }\n")[0] == 1)
ca("khối không có name thì không lấy name của bước sau", chay("jobs:\n  a:\n    environment:\n    name: ky-x\n")[0] == 0)
ca("chú thích không tính", chay("jobs:\n  a:\n    # environment: ky-x\n")[0] == 0)
ma, ra = chay("jobs:\n  a:\n    environment: ${{ inputs.moi_truong }}\n")
ca("biểu thức: bỏ qua và báo", ma == 0 and "1 tên là biểu thức" in ra)
ca("không có workflow", chay(None)[0] == 0)

may = "jobs:\n  ky:\n    runs-on: ${{ vars.CI_RUNNER || 'ubuntu-24.04' }}\n    environment: release\n"
ca("job ký trỏ về máy tự host bị bắt", chay(may)[0] == 1 and "job `ky`" in chay(may)[1])
ca("job kiểm trên máy, job ký trên GitHub thì đạt", chay("jobs:\n  k:\n    runs-on: [self-hosted, tsu-ci]\n  ky:\n    runs-on: ubuntu-24.04\n    environment: release\n")[0] == 0)

for noi in ("\n      - self-hosted", "${{ matrix.os }}", "[self-hosted, x]"):
    ca(f"job ký, runs-on `{noi.strip()}` bị bắt", chay(f"jobs:\n  ky:\n    runs-on: {noi}\n    environment: release\n")[0] == 1)

s = importlib.util.spec_from_file_location("rm", D / "ruleset-mau.py")
rm = importlib.util.module_from_spec(s)
s.loader.exec_module(rm)
for job in ("Build iOS", "Build iPadOS", "Build IPA", "Archive Xcode", "Build TestFlight", "Build Apple", "Build Linux"):
    ca(f"Lotus Share giữ check `{job}`", rm.hop_le_bo_check(job, "tsumind-org/lotus-share") is not None)
ca("Lotus Share vẫn bỏ được check macOS", rm.hop_le_bo_check("Build macOS", "tsumind-org/lotus-share") is None)
ca("repo khác vẫn bỏ được check iOS", rm.hop_le_bo_check("Build iOS", "tsumind-org/tsudisk") is None)

print("ĐẠT hết" if not hong else f"{hong} ca TRƯỢT")
sys.exit(bool(hong))
