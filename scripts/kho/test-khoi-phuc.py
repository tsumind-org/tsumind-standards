#!/usr/bin/env python3
"""test-khoi-phuc.py - kiểm bốn lệnh dùng khoá khôi phục của tsu-kho (ADR-0073) với tsu-kv giả, kho giả, khoá giả. Không mạng."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DAY = Path(__file__).resolve().parent
if not all(map(shutil.which, ("age", "age-keygen", "ssh-keygen"))):
    print("BỎ QUA: máy chưa có age hoặc ssh-keygen")
    sys.exit(0)
T = Path(tempfile.mkdtemp())
GOC = T / "od" / "kho"
(T / "od").mkdir()
BM = "gia-tri-thu-9182"
LD = ("--ly-do", "thử máy hỏng")
KP = "tsumind-org/tsumind-infra/khoi-phuc/khoa-khoi-phuc"
A = "tsumind-org/app-thu/token"
truot = 0
KV_GIA = f"""#!{sys.executable}
import os, sys
a = sys.argv[1:]
nk = os.path.expanduser("~/.local/state/tsumind/khoi-phuc-nhat-ky.tsv")
open(os.path.expanduser("~/kv-goi"), "a").write(" ".join(a) + "\\n")
if a[:3] != ["--tai-khoan", "may-khoi-phuc", "khoi-phuc-khoa"] or "BẮT ĐẦU" not in open(nk, encoding="utf-8").read().splitlines()[-1]:
    sys.exit("gọi sai hoặc chưa ghi nhật ký")
k = os.path.expanduser("~/ngan")
if not os.path.exists(k):
    sys.exit("kho không trả lời")
os.write(int(a[a.index("--fd") + 1]), open(k, "rb").read())
"""


def chk(ten, dk, ra=""):
    global truot
    print(f"  {'ĐẠT  ' if dk else 'TRƯỢT'} {ten}")
    if not dk:
        truot += 1
        print("     ", ra.replace("\n", "\n      ")[:800])


def goi(*a, may="vp", vao=None):
    nha = T / may
    if not nha.exists():
        (nha / ".local/bin").mkdir(parents=True)
        (nha / ".gitconfig").write_text(f"[tsumind]\n\tmay = {may}\n")
        (nha / ".local/bin/tsu-kv").write_text(KV_GIA)
        (nha / ".local/bin/tsu-kv").chmod(0o700)
    moi_truong = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    moi_truong.update(HOME=str(nha), GIT_CONFIG_NOSYSTEM="1")
    r = subprocess.run([sys.executable, str(DAY / "tsu-kho.py"), *a], env=moi_truong, input=vao, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
    if BM in r.stdout or "AGE-SECRET-KEY" in r.stdout:
        chk("KHÔNG in giá trị bí mật", False)
    return r.returncode, r.stdout


def tao_khoa(ten):
    subprocess.run(["age-keygen", "-o", str(T / f"{ten}.txt")], stderr=subprocess.DEVNULL, check=True)
    rieng = next(d for d in (T / f"{ten}.txt").read_text().splitlines() if not d.startswith("#"))
    (T / ten).write_text(rieng + "\n")
    return subprocess.run(["age-keygen", "-y", str(T / ten)], stdout=subprocess.PIPE, text=True, check=True).stdout.strip()


def ngan(ten, may="vp"):
    (T / may / "ngan").unlink(missing_ok=True)
    if ten:
        shutil.copy(T / ten, T / may / "ngan")


def nhat_ky(may="vp"):
    p = T / may / ".local/state/tsumind/khoi-phuc-nhat-ky.tsv"
    return [d.split("\t") for d in p.read_text(encoding="utf-8").splitlines()] if p.exists() else []


def so_ban():
    return len(list(GOC.rglob("*.age")))


try:
    cu, moi = tao_khoa("cu"), tao_khoa("moi")
    khoa_may = goi("cai-dat", "--goc", str(GOC), "--chu", cu)[1].strip().splitlines()[-1].split(": ")[1]
    goi("cat", f"{A}/mot", "--bien", "MOT_TOKEN", vao=BM)
    goi("cat", f"{A}/hai", "--bien", "HAI_TOKEN", vao=BM)
    goi("cat", "xanuicam/ubnd/token/x", "--bien", "BA_TOKEN", vao=BM)
    ngan("cu")

    print("Diễn tập")
    n = so_ban()
    ma, ra = goi("dien-tap", *LD)
    chk("mở đủ mục, không ghi gì vào kho, bỏ qua xanuicam", ma == 0 and "2/2" in ra and "bỏ qua 1 mục" in ra and so_ban() == n, ra)
    nk = nhat_ky()
    chk("nhật ký có dòng bắt đầu và kết quả, kèm lý do", len(nk) == 2 and nk[0][1:3] == ["vp", "dien-tap"] and nk[0][4:] == ["thử máy hỏng", "BẮT ĐẦU"] and nk[1][5] == "XONG (bitwarden), 2/2 mục đạt, 0 lỗi", str(nk))
    p = T / "vp/.local/state/tsumind/khoi-phuc-nhat-ky.tsv"
    chk("nhật ký chỉ chủ máy đọc được", p.stat().st_mode & 0o77 == 0)
    chk("gọi đích danh thì có xanuicam", "1/1" in goi("dien-tap", "xanuicam", *LD)[1])
    ma, ra = goi("dien-tap", "khong-co", *LD)
    chk("phạm vi trống: không báo đạt", ma == 1 and "chưa chứng minh" in ra, ra)
    truoc = len((T / "vp/kv-goi").read_text().splitlines())
    chk("thiếu lý do: từ chối", goi("dien-tap")[0] == 2 and goi("dien-tap", "--ly-do", "  ")[0] == 2)
    luu = p.read_bytes()
    p.unlink()
    p.mkdir()
    ma, ra = goi("dien-tap", *LD)
    chk("không ghi được nhật ký: không lấy khoá", ma == 2 and len((T / "vp/kv-goi").read_text().splitlines()) == truoc, ra)
    p.rmdir()
    p.write_bytes(luu)

    giu = {x: x.read_bytes() for x in GOC.rglob("*__hai__*")}
    for x in giu:
        x.unlink()
    ma, ra = goi("dien-tap", *LD)
    chk("mục biến mất khỏi kho: TRƯỢT", ma == 1 and "từng thấy v0001" in ra and "1/1" in ra, ra)
    for x, du in giu.items():
        x.write_bytes(du)
    goi("cat-lai", f"{A}/hai")
    giu = {x: x.read_bytes() for x in GOC.rglob("*__hai__v0002__*")}
    for x in giu:
        x.unlink()
    n = so_ban()
    ma, ra = goi("dien-tap", *LD)
    chk("bản mới bị xoá: diễn tập báo lùi bản", len(giu) == 2 and ma == 1 and "từng thấy v0002" in ra, ra)
    chk("bản mới bị xoá: khôi phục không cất bản cũ", goi("khoi-phuc", f"{A}/hai", *LD)[0] == 2 and goi("khoi-phuc", "--tat-ca", *LD)[0] == 1 and so_ban() == n)
    for x, du in giu.items():
        x.write_bytes(du)
    (T / "vp/ngan").write_text("khong-phai-khoa-age\n")
    ma, ra = goi("dien-tap", "--nguon", "bitwarden", *LD)
    chk("giá trị trong ngăn sai khuôn: từ chối, không in ra", ma == 2 and "khuôn" in ra and "khong-phai" not in ra, ra)
    ngan("cu")

    print("Bản mã hoá trong kho")
    ma, ra = goi("cat-khoi-phuc", *LD)
    tep = next(GOC.rglob("*khoa-khoi-phuc*.age"), None)
    chk("cất được", ma == 0 and tep is not None, ra)
    chk("trong kho không có bản rõ", tep and b"AGE-SECRET-KEY" not in tep.read_bytes())
    chk("khoá khôi phục không tự mở bản của chính nó", tep and subprocess.run(["age", "-d", "-i", str(T / "cu"), str(tep)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode != 0)
    for lenh in (("chay", KP, "--", "true"), ("cat", KP, "--ban-moi", str(T / "cu")), ("cat-lai", KP), ("van-tay", KP), ("khoi-phuc", KP, *LD), ("tao", KP, "--ban-moi", "--", "true")):
        ma, ra = goi(*lenh)
        chk(f"lệnh {lenh[0]} không nhận mục này", ma == 2 and "chỉ dùng qua" in ra, ra)
    chk("loại khoi-phuc không dùng cho mục khác", goi("cat", "tsumind-org/app-thu/khoi-phuc/x", "--bien", "X_TOKEN", vao=BM)[0] == 2)
    ma, ra = goi("dien-tap", *LD)
    chk("diễn tập so cả bản trong kho", ma == 0 and "LƯU Ý" not in ra, ra)
    chk("kho vẫn sạch", goi("kiem")[0] == 0)
    ngan(None)
    ma, ra = goi("dien-tap", *LD)
    chk("Bitwarden hỏng: vẫn mở được bằng bản trong kho, nhưng báo để sửa", ma == 1 and "2/2" in ra and "onedrive" in ra, ra)
    chk("nhật ký ghi nguồn đã dùng", nhat_ky()[-1][5].startswith("XONG (onedrive), 2/2"))
    ma, ra = goi("dien-tap", "--nguon", "onedrive", *LD)
    chk("thử riêng bản trong kho", ma == 0 and "2/2" in ra, ra)
    ma, ra = goi("dien-tap", "--nguon", "bitwarden", *LD)
    chk("chỉ Bitwarden mà hỏng: dừng, nhật ký TRƯỢT", ma == 2 and nhat_ky()[-1][5] == "TRƯỢT", ra)

    print("Máy mới thay máy hỏng")
    goi("cai-dat", "--goc", str(GOC), "--chu", cu, may="lm")
    ngan("cu", "lm")
    ma, ra = goi("khoi-phuc", "--tat-ca", *LD, may="lm")
    chk("chưa tin máy đã ghi: dừng trước khi lấy khoá", ma == 2 and "them-may" in ra and "vp" in ra and not nhat_ky("lm"), ra)
    ma, ra = goi("khoi-phuc", "--tat-ca", "--thieu-may", *LD, may="lm")
    chk("--thieu-may: vẫn không dùng bản của máy chưa tin", ma == 1 and "0 mục cất lại" in ra and "chưa được tin" in ra, ra)
    ngan(None, "lm")
    goi("them-may", "vp", khoa_may, may="lm")
    chk("trước khôi phục: máy mới không mở được", goi("chay", f"{A}/mot", "--", "true", may="lm")[0] == 2)
    ma, ra = goi("khoi-phuc", f"{A}/mot", *LD, may="lm")
    chk("không lấy được khoá ở đâu: dừng, nhắc bản giấy", ma == 2 and "bản giấy" in ra, ra)
    ngan("cu", "lm")
    chk("nêu cả mục lẫn --tat-ca, hoặc không nêu gì: từ chối", goi("khoi-phuc", *LD, may="lm")[0] == 2 and goi("khoi-phuc", f"{A}/mot", "--tat-ca", *LD, may="lm")[0] == 2)
    truoc = len(nhat_ky("lm"))
    chk("mục không có: từ chối trước khi lấy khoá", goi("khoi-phuc", f"{A}/khong-co", *LD, may="lm")[0] == 2 and len(nhat_ky("lm")) == truoc)
    ma, ra = goi("khoi-phuc", f"{A}/mot", *LD, may="lm")
    chk("khôi phục một mục", ma == 0 and "1 mục cất lại" in ra, ra)
    chk("in bản nguồn, máy nhận và nhắc mục chưa từng thấy", "do máy vp ghi (*)" in ra and "lm, vp" in ra and "so số bản" in ra, ra)
    ma, ra = goi("chay", f"{A}/mot", "--", "sh", "-c", f'[ "$MOT_TOKEN" = {BM} ]', may="lm")
    chk("giá trị khôi phục đúng", ma == 0, ra)
    ma, ra = goi("khoi-phuc", "--tat-ca", *LD, may="lm")
    chk("--tat-ca: cất mục chưa mở được, bỏ mục đã mở được và xanuicam", ma == 0 and "1 mục cất lại" in ra and "1 mục máy này vốn mở được" in ra and "Bỏ qua 1 mục xanuicam" in ra, ra)
    n = so_ban()
    chk("chạy lại --tat-ca: không cất thêm bản nào", goi("khoi-phuc", "--tat-ca", *LD, may="lm")[0] == 0 and so_ban() == n)
    chk("khôi phục đích danh mục xanuicam", goi("khoi-phuc", "xanuicam/ubnd/token/x", *LD, may="lm")[0] == 0)
    ma, ra = goi("dien-tap", *LD, may="lm")
    chk("máy khác: chỉ lưu ý bản trong kho chưa kiểm được", ma == 0 and "máy này chưa kiểm" in ra, ra)

    print("Chữ ký sai và khoá lệch")
    goi("them-may", "lm", goi("cai-dat", "--goc", str(GOC), "--chu", cu, may="lm")[1].strip().splitlines()[-1].split(": ")[1])
    f = max(GOC.rglob("*__mot__*.age"))
    goc = f.read_bytes()
    f.write_bytes(goc[:-1] + bytes([goc[-1] ^ 1]))
    ma, ra = goi("dien-tap", *LD)
    chk("mục bị sửa: TRƯỢT, mục khác vẫn kiểm", ma == 1 and "1/2" in ra and "chữ ký SAI" in ra, ra)
    n = so_ban()
    chk("mục bị sửa: khôi phục không cất", goi("khoi-phuc", f"{A}/mot", *LD)[0] == 1 and so_ban() == n)
    f.write_bytes(goc)
    ngan("moi")
    ma, ra = goi("dien-tap", *LD)
    chk("khoá trong ngăn khác khoá chủ: LỆCH, không dùng", ma == 2 and "LỆCH" in ra, ra)
    ma, ra = goi("doi-chu", cu, *LD)
    chk("doi-chu sang khoá không có trong ngăn: từ chối", ma == 2 and json.loads((T / "vp/.config/tsumind-kho/tin-cay.json").read_text())["chu"] == [cu], ra)
    ma, ra = goi("doi-chu", moi, *LD)
    chk("doi-chu đúng khoá trong ngăn", ma == 0 and json.loads((T / "vp/.config/tsumind-kho/tin-cay.json").read_text())["chu"] == [moi], ra)
    ma, ra = goi("dien-tap", *LD)
    chk("chưa cat-lai: diễn tập chỉ ra từng mục và bản trong kho cũ", ma == 1 and "0/2" in ra and ra.count("cat-lai") == 2 and "chạy lại cat-khoi-phuc" in ra, ra)
    for m in ("mot", "hai"):
        goi("cat-lai", f"{A}/{m}")
    goi("cat-khoi-phuc", *LD)
    ma, ra = goi("dien-tap", *LD)
    chk("cat-lai xong: đạt", ma == 0 and "2/2" in ra, ra)
    chk("không sót gì trong kho", goi("kiem")[0] == 0)
    ma, ra = goi("dien-tap", "--nguon", "onedrive", *LD, may="lm")
    chk("bản khoá cất khi đã tin lm: lm vẫn không mở được", ma == 2 and "không mã hoá cho máy này" in ra, ra)
    n = len((T / "lm/kv-goi").read_text().splitlines())
    ma, ra = goi("doi-chu", moi[:-1] + ("q" if moi[-1] != "q" else "p"), "--khong-doi-chieu", *LD, may="lm")
    chk("--khong-doi-chieu: chuỗi gõ sai bị từ chối", ma == 2, ra)
    ma, ra = goi("doi-chu", moi, "--khong-doi-chieu", *LD, may="lm")
    chk("--khong-doi-chieu: đổi được, không hỏi Bitwarden, có nhật ký", ma == 0 and len((T / "lm/kv-goi").read_text().splitlines()) == n and nhat_ky("lm")[-1][3] == "khong-doi-chieu", ra)
    ngan("moi", "lm")
    goi("cat-khoi-phuc", *LD, may="lm")
    ma, ra = goi("dien-tap", "--nguon", "onedrive", *LD)
    chk("máy khác cất bản mới hơn: máy này dùng bản của chính mình", ma == 0 and "2/2" in ra, ra)
    mau = sorted(GOC.rglob("*__khoa-khoi-phuc__*__vp__*.age"))[-1]
    la = mau.with_name(mau.name.split("__v0")[0] + "__v9000__la__20270102T000000Z.tar.age")
    la.write_bytes(b"khong phai ban that")
    ten_minh = "vp"
    gia = mau.with_name(mau.name.split("__v0")[0] + f"__v9001__{ten_minh}__20270102T000000Z.tar.age")
    gia.write_bytes(b"khong phai ban that")
    ky = gia.with_name(gia.name + ".sig")
    thu_muc = mau.with_name(gia.name.replace("__v9001__", "__v9002__"))
    for ten, sua in (("thiếu chữ ký", lambda: None), ("chữ ký rác", lambda: ky.write_bytes(b"rac"))):
        sua()
        ma, ra = goi("dien-tap", "--nguon", "onedrive", *LD)
        chk(f"tệp giả mang đúng tên máy này, {ten}: vẫn dùng được khoá, diễn tập báo TRƯỢT", ma == 1 and "2/2" in ra and "TRƯỢT  bỏ qua bản hỏng" in ra and gia.name in ra, ra)
    ma, ra = goi("dien-tap", *LD)
    chk("tệp giả: diễn tập mặc định cũng báo", ma == 1 and "2/2" in ra and gia.name in ra, ra)
    for x in (la, gia, ky):
        x.unlink()
    thu_muc.mkdir()
    ma, ra = goi("dien-tap", "--nguon", "onedrive", *LD)
    ma2, ra2 = goi("kiem")
    thu_muc.rmdir()
    chk("thư mục mang tên bản: không chặn đường dự phòng, kiem báo", ma == 0 and "2/2" in ra and ma2 == 1 and thu_muc.name in ra2, ra + ra2)
    chk("dọn xong thì đạt lại", goi("dien-tap", "--nguon", "onedrive", *LD)[0] == 0)

    print("Dựng lại máy với đúng tên cũ")
    shutil.rmtree(T / "vp/.config/tsumind-kho")
    ma, ra = goi("cai-dat", "--goc", str(GOC), "--chu", moi)
    khoa_moi = ra.strip().splitlines()[-1].split(": ")[1]
    khoa_lm = json.loads((T / "lm/.config/tsumind-kho/tin-cay.json").read_text())["may_tin"]["lm"]
    chk("cài lại: báo có bản ký bằng khoá khác và lệnh cần chạy", ma == 0 and "--khoa-cu" in ra, ra)
    goi("them-may", "lm", khoa_lm)
    ngan("moi")
    chk("chưa nhận khoá cũ: diễn tập TRƯỢT", goi("dien-tap", *LD)[0] == 1)
    chk("khoá cũ sai: không nhận bản nào", goi("them-may", "vp", khoa_lm[:-6] + "AAAAAA", "--khoa-cu")[0] in (1, 2) and goi("them-may", "vp", khoa_moi, "--khoa-cu")[0] == 2)
    xau = max(GOC.rglob("*__mot__*__vp__*.age"))
    goc = xau.read_bytes()
    xau.write_bytes(goc[:-1] + bytes([goc[-1] ^ 1]))
    ma, ra = goi("them-may", "vp", khoa_may, "--khoa-cu")
    chk("bản bị sửa không được nhận", ma == 1 and "TRƯỢT" in ra and xau.name in ra, ra)
    xau.write_bytes(goc)
    ma, ra = goi("them-may", "vp", khoa_may, "--khoa-cu")
    chk("nhận bản cũ", ma == 0 and "TRƯỢT" not in ra, ra)
    chk("khoá cũ không vào danh sách tin", khoa_may not in json.dumps(json.loads((T / "vp/.config/tsumind-kho/tin-cay.json").read_text())))
    ma, ra = goi("khoi-phuc", "--tat-ca", *LD)
    chk("khôi phục đủ mục", ma == 0 and "2 mục cất lại" in ra, ra)
    ma, ra = goi("dien-tap", *LD)
    chk("bản cất cho khoá máy cũ không bị gọi là giả", ma == 0 and "2/2" in ra and "giả" not in ra, ra)
    chk("dùng lại được", goi("chay", f"{A}/mot", "--", "sh", "-c", f'[ "$MOT_TOKEN" = {BM} ]')[0] == 0)
    chk("kho và diễn tập đạt", goi("kiem")[0] == 0 and goi("cat-khoi-phuc", *LD)[0] == 0 and goi("dien-tap", *LD)[0] == 0)
    goi("go-may", "vp", may="lm")
    goi("them-may", "vp", khoa_moi, may="lm")
    chk("máy còn lại: gỡ, tin khoá mới, nhận khoá cũ", goi("them-may", "vp", khoa_may, "--khoa-cu", may="lm")[0] == 0 and goi("kiem", may="lm")[0] == 0
        and goi("chay", f"{A}/mot", "--", "sh", "-c", f'[ "$MOT_TOKEN" = {BM} ]', may="lm")[0] == 0)
    vang = min(GOC.rglob("*__mot__*__vp__*.age"))
    du = vang.read_bytes()
    vang.unlink()
    goi("go-may", "vp", may="lm")
    vang.write_bytes(du)
    tin = json.loads((T / "lm/.config/tsumind-kho/tin-cay.json").read_text())
    chk("gỡ máy: bản nhận bằng khoá cũ thôi dùng, kể cả bản đang vắng mặt", not tin["da_kiem"] and any(vang.name in k for k in tin["da_go"]))
    print("Dựng máy mới khi có một máy bị mất")
    chk("máy lm ghi một mục", goi("cat", f"{A}/cua-lm", "--bien", "X_TOKEN", may="lm", vao="thu-khong-that")[0] == 0)
    goi("cai-dat", "--goc", str(GOC), "--chu", moi, may="moi-dung")
    ngan("moi", "moi-dung")
    goi("them-may", "vp", khoa_moi, may="moi-dung")
    goi("them-may", "vp", khoa_may, "--khoa-cu", may="moi-dung")
    chk("chưa gỡ được máy chưa từng tin", goi("go-may", "lm", may="moi-dung")[0] == 2)
    ma, ra = goi("khoi-phuc", "--tat-ca", *LD, may="moi-dung")
    chk("khôi phục dừng, nêu tên máy bị mất", ma == 2 and "lm" in ra, ra)
    goi("them-may", "lm", khoa_lm, "--chi-ky", may="moi-dung")
    chk("nhận chỉ chữ ký rồi gỡ ngay", goi("go-may", "lm", may="moi-dung")[0] == 0)
    ma, ra = goi("khoi-phuc", "--tat-ca", *LD, may="moi-dung")
    chk("khôi phục không dừng nữa, mục do máy bị mất ghi thì TRƯỢT", "do máy chưa được tin ghi" not in ra and ma == 1 and "ghi trước khi bị gỡ" in ra, ra)
    chk("lấy lại từ nguồn khác thì cất được bản mới", goi("cat", f"{A}/cua-lm", "--bien", "X_TOKEN", "--ban-moi", may="moi-dung", vao="thu-khong-that")[0] == 0
        and goi("kiem", may="moi-dung")[0] == 0)
    chk("khoá không nằm trong nhật ký hay dòng lệnh", "AGE-SECRET" not in (T / "vp/kv-goi").read_text() + p.read_text(encoding="utf-8"))
finally:
    shutil.rmtree(T, ignore_errors=True)
print("ĐẠT hết" if not truot else f"TRƯỢT {truot} ca")
sys.exit(1 if truot else 0)
