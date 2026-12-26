#!/usr/bin/env python3
"""test-tsu-kho.py - kiểm tsu-kho với HOME giả, kho giả, khoá giả. Không mạng, không chạm OneDrive hay khoá thật."""
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

DAY = Path(__file__).resolve().parent
if not (shutil.which("age") and shutil.which("age-keygen") and shutil.which("ssh-keygen")):
    print("BỎ QUA: máy chưa có age hoặc ssh-keygen")
    sys.exit(0)
T = Path(tempfile.mkdtemp())
GOC = T / "od" / "kho"
(T / "od").mkdir()
BM = "gia-tri-thu-9182"
truot = 0


def goi(*a, may="vp", vao=None):
    nha = T / may
    nha.mkdir(exist_ok=True)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(HOME=str(nha), GIT_CONFIG_NOSYSTEM="1")
    if not (nha / ".gitconfig").exists():
        (nha / ".gitconfig").write_text(f"[tsumind]\n\tmay = {may}\n")
    r = subprocess.run([sys.executable, str(DAY / "tsu-kho.py"), *a], env=env, input=vao, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if BM in r.stdout:
        chk("KHÔNG in giá trị bí mật", False)
    return r.returncode, r.stdout


def chk(ten, dk):
    global truot
    print(f"  {'ĐẠT  ' if dk else 'TRƯỢT'} {ten}")
    truot += not dk


def sot():
    return [x for x in Path("/dev/shm").glob("tsu-kho.*") if x.stat().st_uid == os.getuid()]


try:
    chu = T / "chu.key"
    subprocess.run(["age-keygen", "-o", str(chu)], stderr=subprocess.DEVNULL, check=True)
    pub = subprocess.run(["age-keygen", "-y", str(chu)], stdout=subprocess.PIPE, text=True, check=True).stdout.strip()
    A = "tsumind-org/app-thu"
    KY = f"{A}/ky-phat-hanh/android-upload"
    TK = f"{A}/token/cloudflare-pages"

    chk("chưa cài: mã 2", goi("liet-ke")[0] == 2)
    chk("--chu sai khuôn: từ chối", goi("cai-dat", "--goc", str(GOC), "--chu", "AGE-SECRET-KEY-1X")[0] == 2)
    ma, ra = goi("cai-dat", "--goc", str(GOC), "--chu", pub)
    chk("cài đặt", ma == 0 and "ssh-ed25519" in ra and (T / "vp/.config/tsumind-kho/may.key").stat().st_mode & 0o77 == 0)
    khoa_vp = ra.strip().splitlines()[-1].split(": ")[1]
    chk("cài lại: giữ khoá máy", khoa_vp in goi("cai-dat", "--goc", str(GOC), "--chu", pub)[1])

    for m in ("a/b/c", "../x/token/y", f"{A}/khac/x", f"{A}/token/a__b", "a/b/token/.x"):
        chk(f"từ chối mục {m}", goi("cat", m, "--bien", "X_TOKEN", vao=BM)[0] == 2)

    tao = ["tao", KY, "--", "sh", "-c", f'mkdir "$KHO_RA/con"; echo {BM} >"$KHO_RA/khoa.jks"; echo x >"$KHO_RA/con/pw"']
    chk("tạo khoá: cất mọi tệp lệnh ghi ra", goi(*tao)[0] == 0)
    chk("tạo lần hai: từ chối, không sinh khoá mới", goi(*tao)[0] == 2 and len(list(GOC.rglob("*.age"))) == 1)
    chk("lệnh tạo khoá trượt: không cất gì", goi("tao", f"{A}/ky-cap-nhat/x", "--", "sh", "-c", 'echo a >"$KHO_RA/a"; exit 3')[0] == 2 and "ky-cap-nhat" not in goi("liet-ke")[1])
    f = next(GOC.rglob("*.age"))
    chk("tên và chỗ đúng quy ước", f.parent == GOC / A / "ky-phat-hanh" and f.name.startswith("app-thu__ky-phat-hanh__android-upload__v0001__vp__"))
    chk("tệp trong kho đã mã hoá", f.read_bytes().startswith(b"age-encryption.org/v1") and BM.encode() not in f.read_bytes())
    chk("dùng khoá: đủ tệp trong $KHO_VAO", goi("chay", KY, "--", "sh", "-c", f'[ "$(cat "$KHO_VAO/khoa.jks")" = {BM} ] && [ -f "$KHO_VAO/con/pw" ]')[0] == 0)
    chk("trả đúng mã thoát của lệnh", goi("chay", KY, "--", "sh", "-c", "exit 7")[0] == 7)
    for l in ("cat", "/usr/bin/env", "printenv", "cp"):
        chk(f"từ chối lệnh chỉ để xem: {l}", goi("chay", KY, "--", l)[0] == 2)

    chk("cất token từ stdin", goi("cat", TK, "--bien", "CF_API_TOKEN", vao=BM + "\n")[0] == 0)
    chk("dùng token qua biến môi trường", goi("chay", TK, "--", "sh", "-c", f'[ "$CF_API_TOKEN" = {BM} ]')[0] == 0)
    chk("không nhận biến điều khiển tiến trình", goi("cat", f"{A}/token/x", "--bien", "BASH_ENV", vao="x")[0] == 2)
    (T / ".env").write_text("LD_PRELOAD=/x\n")
    chk("tệp .env có LD_PRELOAD: từ chối", goi("cat", f"{A}/cau-hinh/x", str(T / ".env"))[0] == 2)
    (T / "rong").touch()
    chk("tệp rỗng: từ chối", goi("cat", f"{A}/cau-hinh/x", str(T / "rong"))[0] == 2)
    os.symlink(chu, T / "lk")
    chk("liên kết: từ chối", goi("cat", f"{A}/cau-hinh/x", str(T / "lk"))[0] == 2)
    chk("đổi token: có --ban-moi mới được, giữ bản cũ", goi("cat", TK, "--bien", "CF_API_TOKEN", vao="moi")[0] == 2
        and goi("cat", TK, "--ban-moi", "--bien", "CF_API_TOKEN", vao="moi")[0] == 0 and "v0002" in goi("liet-ke", A)[1])
    chk("lấy bản mới nhất; --phien lấy bản cũ", goi("chay", TK, "--", "sh", "-c", '[ "$CF_API_TOKEN" = moi ]')[0] == 0
        and goi("chay", TK, "--phien", "1", "--", "sh", "-c", f'[ "$CF_API_TOKEN" = {BM} ]')[0] == 0)
    chk("liệt kê lọc đúng repo", goi("liet-ke", "tsumind-org/app")[1] == "")
    chk("--kiem đạt", goi("kiem")[0] == 0)

    # Khôi phục khi mất máy: chỉ cần age và khoá của chủ dự án
    r = subprocess.run(f'age -d -i "{chu}" "{f}" | tar -xO khoa.jks', shell=True, stdout=subprocess.PIPE, text=True)
    chk("chủ dự án mở được bằng khoá ngoài máy", r.stdout.strip() == BM)

    # Kho bị can thiệp
    goc_f, sig = f.read_bytes(), f.with_name(f.name + ".sig")
    f.write_bytes(subprocess.run(["age", "-r", pub, "-r", khoa_vp], input=b"gia", stdout=subprocess.PIPE).stdout)
    chk("tệp bị thay bằng bản mã hoá khác: không dùng, --kiem báo", goi("chay", KY, "--", "true")[0] == 2 and goi("kiem")[0] == 1)
    f.write_bytes(goc_f)
    doi = f.with_name(f.name.replace("v0001", "v0002"))
    shutil.copy(f, doi); shutil.copy(sig, str(doi) + ".sig")
    chk("chép tệp thật sang số bản khác: chữ ký không nhận", "chữ ký SAI" in goi("chay", KY, "--", "true")[1])
    doi.unlink(); Path(str(doi) + ".sig").unlink()
    v2 = [x for x in GOC.rglob("*v0002*")]
    for x in v2:
        x.rename(T / x.name)
    chk("mất bản mới nhất: không lặng lẽ dùng bản cũ", goi("chay", TK, "--", "true")[0] == 2 and goi("kiem")[0] == 1)
    chk("mất bản mới nhất: bản kế tiếp không dùng lại số cũ", goi("cat", TK, "--ban-moi", "--bien", "CF_API_TOKEN", vao="ba")[0] == 0 and "v0003" in goi("liet-ke")[1])
    (GOC / "mat-khau.txt").write_text("x")
    chk("tệp rõ nằm trong kho: --kiem báo", goi("kiem")[0] == 1 and "mat-khau.txt" in goi("kiem")[1])
    (GOC / "mat-khau.txt").unlink()

    # Máy thứ hai
    ma, ra = goi("cai-dat", "--goc", str(GOC), "--chu", pub, may="lm")
    khoa_lm = ra.strip().splitlines()[-1].split(": ")[1]
    chk("máy chưa được tin không dùng được", goi("chay", KY, "--", "true", may="lm")[0] == 2)
    chk("tin máy nhau", goi("them-may", "vp", khoa_vp, may="lm")[0] == 0 and goi("them-may", "lm", khoa_lm)[0] == 0)
    chk("không đè khoá máy đã tin", goi("them-may", "lm", khoa_vp)[0] == 2)
    chk("mục cất trước khi tin: máy mới chưa mở được", goi("chay", KY, "--", "true", may="lm")[0] == 2)
    goi("cat", f"{A}/token/chung", "--bien", "A_TOKEN", vao="z")
    chk("mục cất sau khi tin: máy mới dùng được", goi("chay", f"{A}/token/chung", "--", "sh", "-c", '[ "$A_TOKEN" = z ]', may="lm")[0] == 0)
    x = next(GOC.rglob("*chung*.age"))
    shutil.copy(x, x.with_name(x.name.replace("__vp__", "__lm__")))
    chk("hai tệp cùng số bản: dừng, không tự chọn", "cùng lúc" in goi("chay", f"{A}/token/chung", "--", "true")[1])

    # Dọn bộ nhớ tạm
    env = {**os.environ, "HOME": str(T / "vp")}
    p = subprocess.Popen([sys.executable, str(DAY / "tsu-kho.py"), "chay", KY, "--", "sleep", "20"], env=env, start_new_session=True)
    for _ in range(100):
        if sot():
            break
        time.sleep(0.1)
    co = bool(sot())
    os.killpg(p.pid, signal.SIGTERM)
    p.wait(10)
    chk("bị dừng giữa chừng: dọn sạch bộ nhớ tạm", co and not sot())
finally:
    shutil.rmtree(T, ignore_errors=True)
print("ĐẠT hết" if not truot else f"TRƯỢT {truot} ca")
sys.exit(1 if truot else 0)
