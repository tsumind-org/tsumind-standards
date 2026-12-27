#!/usr/bin/env python3
"""test-tsu-kho.py - kiểm tsu-kho với HOME giả, kho giả, khoá giả. Không mạng, không chạm OneDrive hay khoá thật."""
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DAY = Path(__file__).resolve().parent
if not (shutil.which("age") and shutil.which("age-keygen") and shutil.which("ssh-keygen")):
    print("BỎ QUA: máy chưa có age hoặc ssh-keygen")
    sys.exit(0)
T = Path(tempfile.mkdtemp())
GOC = T / "od" / "kho"
(T / "od").mkdir()
BM = "gia-tri-thu-9182"
MANH = "MIIduoikhoabimat0123"
truot = 0
PIDS = set()


def goi(*a, may="vp", vao=None):
    nha = T / may
    nha.mkdir(exist_ok=True)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(HOME=str(nha), GIT_CONFIG_NOSYSTEM="1")
    if not (nha / ".gitconfig").exists():
        (nha / ".gitconfig").write_text(f"[tsumind]\n\tmay = {may}\n")
    r = subprocess.run([sys.executable, str(DAY / "tsu-kho.py"), *a], env=env, input=vao, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if BM in r.stdout or MANH in r.stdout:
        chk("KHÔNG in giá trị bí mật", False)
    return r.returncode, r.stdout


def chk(ten, dk):
    global truot
    print(f"  {'ĐẠT  ' if dk else 'TRƯỢT'} {ten}")
    truot += not dk


def sot():
    """Chỉ đếm thư mục của các tiến trình do test này mở: phiên khác có thể đang dùng kho thật."""
    return [x for x in Path("/dev/shm").glob("tsu-kho.*") if x.name.split(".")[1] in PIDS]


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
    (T / ".env").write_text('LD_PRELOAD=/x\nAPI_BASE_URL=http://a\nhttps_proxy=http://b\nTOT=1\nMO_HO="a b" # chu thich\nNHAY=\'c d\'\n')
    ma, ra = goi("cat", f"{A}/cau-hinh/env", str(T / ".env"))
    kt = 'import os,sys;e=os.environ;sys.exit(not(e.get("TOT")=="1" and e.get("NHAY")=="c d" and not {"LD_PRELOAD","API_BASE_URL","MO_HO"}&set(e) and e.get("https_proxy")!="http://b" and open(e["KHO_VAO"]+"/.env").read()==open(sys.argv[1]).read()))'
    ma2, ra2 = goi("chay", f"{A}/cau-hinh/env", "--", sys.executable, "-c", kt, str(T / ".env"))
    chk("tệp .env cất nguyên vẹn; biến nguy hiểm và dòng mơ hồ không nạp, có báo tên", ma == ma2 == 0 and all(x in ra and x in ra2 for x in ("LD_PRELOAD", "API_BASE_URL", "dòng 5")))
    # Giá trị nhiều dòng: không in mẩu nào, không nạp dòng bên trong thành biến
    for i, x in enumerate((f'KS="AAAABBBBCCCC\n{MANH}="\nSAU=1\n', f'KS="AAAA\nDEBUG=1\n{MANH}==\nzz"\nSAU=1\n', f"KS='AAAA\n{MANH}=\nDEBUG=1\n", f'KS="a\\"\n{MANH}="\nSAU=1\n', f'KS=AA\\\n{MANH}=\nSAU=1\n',
                           f'KS="AA\x0b{MANH}= b"\nSAU=1\n', f'KS="AA\u2028{MANH}= $b"\nSAU=1\n', f'KS=x"AA\n{MANH}="\nSAU=1\n')):
        (T / ".env").write_text(x)
        co_sau = "SAU=1" in x
        ma, _ = goi("cat", f"{A}/cau-hinh/nhieu{i}", str(T / ".env"))
        ma2, _ = goi("chay", f"{A}/cau-hinh/nhieu{i}", "--", sys.executable, "-c", f'import os,sys;e=os.environ;sys.exit(any("{MANH}" in k for k in e) or "DEBUG" in e or (e.get("SAU")=="1")!={co_sau})')
        chk(f".env nhiều dòng, dạng {i + 1}", ma == ma2 == 0)
    (T / ".env").write_text(f"A=1\nKS=AAAA\n{MANH.upper()}= $\nN=don't\nTOKEN=abc\n")
    ma, ra = goi("cat", f"{A}/cau-hinh/hong", str(T / ".env"))
    chk(".env hỏng: chỉ báo số dòng, nói rõ nháy không đóng", ma == 0 and "dòng 3" in ra and "dòng 4-" in ra and "nháy không đóng" in ra and MANH.upper() not in ra and "TOKEN" not in ra)
    for i, (x, co, khong) in enumerate((('K="a\nb"', "dòng 1-2 ", "không đóng"), ("N=don't", "dòng 1 (nháy không đóng)", "1-"), ("N=don't\n", "dòng 1 (nháy không đóng)", "1-"))):
        (T / ".env").write_text(x)
        _, ra = goi("cat", f"{A}/cau-hinh/nhan{i}", str(T / ".env"))
        chk(f".env: nhãn dòng đúng ở cuối tệp ({co.strip()})", co in ra and khong not in ra)
    (T / ".env").write_text("A=1\n" * 300000)
    dau = time.time()
    ma, _ = goi("cat", f"{A}/cau-hinh/to", str(T / ".env"))
    chk(".env lớn không chậm bậc hai", ma == 0 and time.time() - dau < 20)
    lenh = 'mkdir "$KHO_RA/.bien"; printf "x\\n" >"$KHO_RA/.bien/TOT_KEY"; printf y >"$KHO_RA/.bien/api_token"; printf z >"$KHO_RA/khac"'
    ma, ra = goi("tao", f"{A}/token/bien-sai", "--", "sh", "-c", lenh)
    ma2, _ = goi("chay", f"{A}/token/bien-sai", "--", sys.executable, "-c", 'import os,sys;e=os.environ;sys.exit(e.get("TOT_KEY")!="x" or "api_token" in e)')
    chk("tao ghi .bien tên sai: vẫn cất, có báo, mục vẫn dùng được", ma == ma2 == 0 and ".bien/api_token" in ra)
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
    gia = f.with_name(f.name.replace("v0001", "v9998"))
    shutil.copy(f, gia); shutil.copy(sig, str(gia) + ".sig")
    chk("tệp giả mang số v9998: không cất tiếp, không nhớ số giả", goi("tao", KY, "--ban-moi", "--", "sh", "-c", 'echo z >"$KHO_RA/z"')[0] == 2
        and "9998" not in (T / "vp/.config/tsumind-kho/da-thay.json").read_text() and "chữ ký SAI" in goi("liet-ke")[1] and goi("liet-ke")[0] == 1)
    gia.unlink(); Path(str(gia) + ".sig").unlink()
    chk("bỏ tệp giả thì đạt lại", goi("kiem")[0] == 0)

    # Bản cũ hỏng cũng phải thấy
    v1 = next(x for x in GOC.rglob("*cloudflare*v0001*.age"))
    cu = v1.read_bytes(); v1.write_bytes(b"rac")
    chk("bản cũ bị hỏng: --kiem báo", goi("kiem")[0] == 1); v1.write_bytes(cu)

    # Liên kết
    dich = T / "quy.txt"; dich.write_text("giu nguyen")
    (GOC / A / "token" / ".dang-ghi.tmp").symlink_to(dich)
    goi("cat", f"{A}/token/lk", "--bien", "L_TOKEN", vao="q")
    chk("liên kết cài sẵn: không ghi ra ngoài kho, --kiem báo", dich.read_text() == "giu nguyen" and goi("kiem")[0] == 1)
    (GOC / A / "token" / ".dang-ghi.tmp").unlink()
    (T / "ngoai").mkdir(); (GOC / A / "du-lieu").symlink_to(T / "ngoai")
    chk("thư mục loại là liên kết: từ chối, --kiem báo", goi("cat", f"{A}/du-lieu/x", str(chu))[0] == 2 and not list((T / "ngoai").iterdir()) and goi("kiem")[0] == 1)
    (GOC / A / "du-lieu").unlink()

    # Chạy song song không làm mất trí nhớ phiên bản
    ds = [f"{A}/token/ss{i}" for i in range(6)]
    for x in ds:
        goi("cat", x, "--bien", "S_TOKEN", vao="s")
    nho = T / "vp/.config/tsumind-kho/da-thay.json"
    giu = nho.read_bytes(); du = True
    for _ in range(4):
        nho.unlink()
        with ThreadPoolExecutor(6) as ex:
            du &= all(r[0] == 0 for r in ex.map(lambda x: goi("chay", x, "--", "true"), ds)) and all(x in nho.read_text() for x in ds)
    nho.write_bytes(giu); chk("chạy song song: không lượt nào trượt, không mất mục nào", du)
    nho.write_text(""); chk("tệp nhớ phiên bản hỏng: dừng, báo rõ", "hỏng" in goi("chay", KY, "--", "true")[1]); nho.write_bytes(giu)

    # Mục bị xoá khỏi kho
    bo = [x for x in GOC.rglob("*android-upload*")]
    for x in bo:
        x.rename(T / x.name)
    ma, ra = goi("liet-ke", A)
    chk("mục bị xoá: liet-ke báo MẤT; tao không chạy lệnh", ma == 1 and "MẤT" in ra and goi("tao", KY, "--ban-moi", "--", "touch", str(T / "da-chay"))[0] == 2 and not (T / "da-chay").exists())
    for x in bo:
        (T / x.name).rename(x)

    for g in ("$HOME/a\\nb'\"", "'ab'", '"ab"', '"ab', "x #y", "a b=c#d", "$x`y`"):
        goi("cat", f"{A}/token/nhay", "--ban-moi", "--bien", "N_TOKEN", vao=g)
        r = subprocess.run([sys.executable, "-c", "import os,sys;sys.exit(os.environ['N_TOKEN']!=sys.argv[1])", g], env={**os.environ, "N_TOKEN": g})
        chk(f"giá trị {g}: lấy ra đúng như lúc cất", r.returncode == 0 and goi("chay", f"{A}/token/nhay", "--", sys.executable, "-c", "import os,sys;sys.exit(os.environ['N_TOKEN']!=sys.argv[1])", g)[0] == 0)
    chk("giá trị có byte rỗng: từ chối", goi("cat", f"{A}/token/nul", "--bien", "N_TOKEN", vao="a\0b")[0] == 2)
    chk("--bien không nhận biến đổi đích gọi", all(goi("cat", f"{A}/token/px", "--bien", k, vao="x")[0] == 2 for k in ("HTTPS_PROXY", "ANTHROPIC_BASE_URL", "SSL_CERT_FILE", "NODE_OPTIONS")))
    v2 = [x for x in GOC.rglob("*v0002*")]
    for x in v2:
        x.rename(T / x.name)
    chk("mất bản mới nhất: không lặng lẽ dùng bản cũ", goi("chay", TK, "--", "true")[0] == 2 and goi("kiem")[0] == 1)
    chk("mất bản mới nhất: bản kế tiếp không dùng lại số cũ", goi("cat", TK, "--ban-moi", "--bien", "CF_API_TOKEN", vao="ba")[0] == 0 and "v0003" in goi("liet-ke")[1])
    (GOC / "mat-khau.txt").write_text("x")
    chk("tệp rõ nằm trong kho: --kiem báo", goi("kiem")[0] == 1 and "mat-khau.txt" in goi("kiem")[1])
    (GOC / "mat-khau.txt").unlink()
    for ten in ("DOC-TRUOC.txt", "desktop.ini"):
        (GOC / ten).write_text("mat_khau=x")
        chk(f"bản rõ núp trong {ten}: --kiem báo", goi("kiem")[0] == 1); (GOC / ten).unlink()
    (GOC / "desktop.ini").write_bytes("[.ShellClassInfo]\r\nIconResource=C:\\a.ico,0\r\n".encode("utf-16"))
    chk("desktop.ini thật của Windows: bỏ qua", goi("kiem")[0] == 0)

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

    ma, ra = goi("kiem", may="lm")
    chk("máy tin sau chạy --kiem: bản cũ là LƯU Ý, không phải lỗi do không mở được", "không mã hoá cho máy này" in ra and not any("identity" in d or "không mã hoá" in d for d in ra.splitlines() if d.startswith("LỖI")))
    chk("cat-lai: máy tin sau mở được mục cũ, đúng nội dung", goi("cat-lai", KY)[0] == 0
        and goi("chay", KY, "--", "sh", "-c", f'[ "$(cat "$KHO_VAO/khoa.jks")" = {BM} ] && [ -f "$KHO_VAO/con/pw" ]', may="lm")[0] == 0)
    for x in GOC.rglob("*chung*__lm__*"):
        x.unlink()
    LM = f"{A}/token/cua-lm"
    goi("cat", LM, "--bien", "L_TOKEN", vao="1", may="lm")
    chk("mục máy kia ghi: dùng được khi còn tin", goi("chay", LM, "--", "true")[0] == 0)
    ma, ra = goi("go-may", "lm")
    chk("gỡ máy: không tự gỡ mình; báo mục phải cất lại", ma == 0 and LM in ra and goi("go-may", "vp")[0] == 2)
    chk("mục máy đã gỡ ghi: không dùng, --kiem chỉ LƯU Ý", goi("chay", LM, "--", "true")[0] == 2 and goi("kiem")[0] == 0 and goi("liet-ke")[0] == 0)
    chk("cất bản mới sau khi gỡ: dùng được, số bản đi tiếp", goi("cat", LM, "--ban-moi", "--bien", "L_TOKEN", vao="2")[0] == 0
        and goi("chay", LM, "--", "sh", "-c", '[ "$L_TOKEN" = 2 ]')[0] == 0 and "v0002" in goi("liet-ke")[1])
    goi("cat", LM, "--ban-moi", "--bien", "L_TOKEN", vao="3", may="lm")
    chk("máy đã gỡ ghi thêm: là LỖI", goi("kiem")[0] == 1 and goi("chay", LM, "--", "true")[0] == 2)
    for x in GOC.rglob("*cua-lm*__lm__*"):
        if "v0001" not in x.name:
            x.unlink()
    shutil.rmtree(T / "lm")
    khoa_moi = goi("cai-dat", "--goc", str(GOC), "--chu", pub, may="lm")[1].strip().splitlines()[-1].split(": ")[1]
    chk("dựng lại máy cùng tên, khoá mới: tin lại được, --kiem đạt", goi("them-may", "lm", khoa_moi)[0] == 0 and goi("kiem")[0] == 0)
    kn = T / "vp/.config/tsumind-kho/may.key"
    cu = kn.read_bytes(); kn.unlink(); subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(T / "khac")]); shutil.copy(T / "khac", kn)
    chk("khoá máy bị thay: --kiem báo LỖI, không phải LƯU Ý", goi("kiem")[0] == 1); kn.write_bytes(cu)

    # Dọn bộ nhớ tạm
    env = {**os.environ, "HOME": str(T / "vp")}

    def giet(*ds, cach=0.002, lenh=("sleep", "20")):
        p = subprocess.Popen([sys.executable, str(DAY / "tsu-kho.py"), "chay", KY, "--", *lenh], env=env, start_new_session=True, stderr=subprocess.DEVNULL)
        PIDS.add(str(p.pid))
        for _ in range(200):
            if sot():
                break
            time.sleep(0.05)
        time.sleep(0.1)
        co = bool(sot())
        for s in ds:
            try:
                p.send_signal(s)
            except ProcessLookupError:
                pass
            time.sleep(cach)
        p.wait(20)
        return co

    I, Q, H, M = signal.SIGINT, signal.SIGQUIT, signal.SIGHUP, signal.SIGTERM
    for ten, ds in (("SIGTERM", [M]), ("SIGQUIT", [Q]), ("SIGHUP rồi SIGTERM", [H, M]), ("Ctrl-C ba lần", [I, I, I]), ("Ctrl-C giữ liên tục", [I] * 40)):
        chk(f"bị dừng bằng {ten}: dọn sạch bộ nhớ tạm", all(giet(*ds) and not sot() for _ in range(3)))
    chk("tiến trình cháu cũng dừng", giet(M, lenh=("sh", "-c", f'(sleep 3; touch "{T}/chau") & wait')) and (time.sleep(3.2) or not (T / "chau").exists()))
    con = 0
    for i in range(25):  # tín hiệu tới đúng lúc đang khởi chạy lệnh
        dau = f"tsukhothu{os.getpid()}x{i}"
        p = subprocess.Popen([sys.executable, str(DAY / "tsu-kho.py"), "chay", KY, "--", "sh", "-c", f"sleep 9 # {dau}"], env=env, start_new_session=True, stderr=subprocess.DEVNULL)
        PIDS.add(str(p.pid))
        while p.poll() is None and not sot():
            time.sleep(0.001)
        time.sleep(i / 1000); p.terminate(); p.wait(20)
        con += subprocess.run(["pgrep", "-f", f"sleep 9 # {dau}$"], stdout=subprocess.DEVNULL).returncode == 0
    chk("dừng ngay lúc khởi chạy: không sót tiến trình con hay khoá", con == 0 and not sot())
    kq = giet(signal.SIGKILL, lenh=("sleep", "1"))
    goi("kiem")
    chk("bị SIGKILL: lượt sau tự dọn phần sót", kq and not sot())
finally:
    shutil.rmtree(T, ignore_errors=True)
print("ĐẠT hết" if not truot else f"TRƯỢT {truot} ca")
sys.exit(1 if truot else 0)
