#!/usr/bin/env python3
"""Kiểm thử dat-khoa-may.sh và lich-xac-minh.sh bằng HOME giả, công cụ giả, terminal giả (không mạng, không bí mật thật)."""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import atexit, hashlib, os, pty, re, shutil, subprocess, tempfile
GOC = os.path.dirname(os.path.abspath(__file__))
ok = []
def chk(ten, dk): ok.append((ten, bool(dk)))

H = tempfile.mkdtemp(); atexit.register(shutil.rmtree, H, True)
HERE = H + "/repo/kv"  # bản chép của scripts/kv để ghim mã băm của bws giả
shutil.copytree(GOC, HERE); os.makedirs(H + "/repo/agent-hooks"); shutil.copy(GOC + "/../agent-hooks/so-han.py", H + "/repo/agent-hooks/")
BIN = H + "/.local/bin"; GIA = H + "/gia"
os.makedirs(BIN); os.makedirs(GIA)
def lenh(p, nd):
    with open(p, "w") as f:
        f.write("#!/bin/bash\n" + nd)
    os.chmod(p, 0o700)
lenh(BIN + "/bws", "exit 9\n")
def ghim(ma):
    nd = re.sub(r"(?m)^[0-9a-f]{64}(?=  bws$)", ma, open(HERE + "/bws.sha256").read())
    open(HERE + "/bws.sha256", "w").write(nd)
ghim(hashlib.sha256(open(BIN + "/bws", "rb").read()).hexdigest())
# tsu-kv giả: dat-khoa đọc một dòng như bản thật, kiem in project theo tài khoản; $H/thieu-quyen làm may-agent-ghi thiếu project.
lenh(BIN + "/tsu-kv", f'''if [ "$1" = dat-khoa ]; then read -r -s x; [ "$x" = dung ]; exit; fi
case "$2" in
  may-agent-doc) p="tsumind-doc" ;;
  may-agent-ghi) p="tsumind-doc tsumind-ghi"; [ -e {H}/thieu-quyen ] && p="tsumind-doc" ;;
  may-khoi-phuc) p="tsumind-khoi-phuc" ;;
esac
echo "$2: đăng nhập được"; for x in $p; do echo "  - $x (id)"; done
[ "$2" = may-agent-doc ] && [ -e {H}/thua-quyen ] && echo "  - Khach Bi_Mat2 (id)"; true
''')
lenh(GIA + "/git", f'case "$*" in *" show "*) if [ -e {H}/lech ]; then echo khac; else cat {BIN}/tsu-kv; fi ;; esac\n')
lenh(GIA + "/clip.exe", f"cat >/dev/null; [ ! -e {H}/clip-hong ] || exit 1; echo x >>{H}/clip\n")
lenh(GIA + "/systemctl", f'echo "$*" >>{H}/systemctl; case "$*" in *is-active*) [ -e {H}/bat ] ;; esac\n')
SO = H + "/.local/share/tsumind/so-han.tsv"
ENV = {k: v for k, v in os.environ.items() if k not in ("CLAUDECODE", "CLAUDE_CODE_SESSION_ID")}
ENV.update(HOME=H, PATH=GIA + ":" + os.environ["PATH"], TSU_SO_HAN=H + "/so-la.tsv", TSU_KV_BWS="/khong/co")

def chay_tty(*a, nhap="", env=ENV):
    """Chạy trong terminal giả; -> (mã, chữ in ra)."""
    cha, con = pty.openpty()
    p = subprocess.Popen(["bash", HERE + "/dat-khoa-may.sh", *a], stdin=con, stdout=con, stderr=con, env=env)
    os.close(con)
    os.write(cha, nhap.encode())
    ra = b""
    while True:
        try:
            x = os.read(cha, 4096)
        except OSError:
            break
        if not x:
            break
        ra += x
    os.close(cha)
    return p.wait(), ra.decode("utf-8", "replace")

c, o = chay_tty("vp", env=dict(ENV, CLAUDECODE="1")); chk("agent gọi bị từ chối", c == 2 and "chủ dự án" in o)
c, o = chay_tty("may-la"); chk("tên máy lạ bị từ chối", c == 2)
c, o = chay_tty("vp", "may-ubnd"); chk("tài khoản ngoài danh sách bị từ chối", c == 2 and "Tài khoản lạ" in o)
r = subprocess.run(["bash", HERE + "/dat-khoa-may.sh", "vp"], input="dung\n", env=ENV, capture_output=True, text=True)
chk("không có terminal thì từ chối", r.returncode == 2 and not os.path.exists(SO))
open(H + "/lech", "w").close(); c, o = chay_tty("vp", nhap="dung\n" * 2); os.unlink(H + "/lech")
chk("tsu-kv khác bản trên main thì không nhận khoá", c == 1 and "khác bản trên main" in o and "Access tokens" not in o)
c, o = chay_tty("vp", nhap="dung\n" * 2)
so = open(SO).read().splitlines() if os.path.exists(SO) else []
chk("mặc định hai tài khoản: mã 0, in tên token theo máy, không đụng ngăn khôi phục", c == 0 and all(f"{t}-vp-20" in o for t in ("may-agent-doc", "may-agent-ghi")) and "may-khoi-phuc" not in o)
chk("ghi sổ hạn đúng khuôn, mỗi tài khoản một dòng", len(so) == 3 and sum("\tBWS_ACCESS_TOKEN\tbitwarden\tmay-vp\t" in d for d in so) == 2)
chk("clipboard được dọn sau mỗi lần dán", len(open(H + "/clip").read().split()) == 2)
c, o = chay_tty("vp", nhap="dung\n" * 2); chk("chạy lại không nhân đôi dòng sổ hạn", c == 0 and len(open(SO).read().splitlines()) == 3)
open(H + "/thieu-quyen", "w").close(); c, o = chay_tty("vp", nhap="dung\n" * 2); os.unlink(H + "/thieu-quyen")
chk("thiếu project: mã 1, nói rõ cần gì", c == 1 and "may-agent-ghi: sai quyền" in o and "may-agent-doc: đạt" in o)
c, o = chay_tty("dell", "may-khoi-phuc", nhap="dung\n"); chk("ngăn khôi phục: chỉ đặt khi gọi đích danh", c == 0 and "may-khoi-phuc-dell-20" in o and "may-khoi-phuc: đạt" in o)
c, o = chay_tty("vp", "may-agent-doc", nhap="sai\n"); chk("đặt khoá hỏng: mã 1, không báo đạt", c == 1 and "chưa lưu được khoá" in o and ": đạt" not in o)
open(H + "/thua-quyen", "w").close(); c, o = chay_tty("vp", nhap="dung\n" * 2); os.unlink(H + "/thua-quyen")
chk("thừa project tên lạ: mã 1, nêu tên", c == 1 and "may-agent-doc: sai quyền" in o and "Khach Bi_Mat2" in o)
open(H + "/clip-hong", "w").close(); c, o = chay_tty("vp", "may-agent-doc", nhap="dung\n"); os.unlink(H + "/clip-hong")
chk("dọn clipboard hỏng thì nói rõ", "CHƯA dọn được clipboard" in o)
chk("biến TSU_* kế thừa bị bỏ", not os.path.exists(H + "/so-la.tsv"))
that = open(HERE + "/bws.sha256").read(); ghim("0" * 64); c, o = chay_tty("vp", nhap="dung\n" * 2); open(HERE + "/bws.sha256", "w").write(that)
chk("bws lệch mã băm thì không nhận khoá", c == 1 and "không khớp mã băm" in o and "Access tokens" not in o)

def lich(*a):
    r = subprocess.run(["bash", HERE + "/lich-xac-minh.sh", *a], env=ENV, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr
U = H + "/.config/systemd/user/tsumind-kv-xac-minh"
c, o = lich("cai"); chk("lịch: tsu-kv đã cài khác bản repo thì từ chối", c == 2 and not os.path.exists(U + ".timer"))
shutil.copy(HERE + "/tsu-kv.py", BIN + "/tsu-kv")
c, o = lich("cai"); nd = open(U + ".service").read()
chk("lịch: cài đủ hai tệp và bật timer", c == 0 and os.path.isfile(U + ".timer") and "enable --now tsumind-kv-xac-minh.timer" in open(H + "/systemctl").read())
chk("lịch: chỉ mã 3 được coi là chạy xong", "\nSuccessExitStatus=3\n" in nd)
chk("lịch: gọi bản đã cài, không gọi repo", "ExecStart=%h/.local/bin/tsu-kv --tai-khoan may-agent-ghi xac-minh\n" in nd)
chk("lịch: kiem theo trạng thái timer", lich("kiem")[0] == 1 and (open(H + "/bat", "w").close() or lich("kiem")[0] == 0))
c, o = lich("go"); chk("lịch: gỡ sạch", c == 0 and not os.path.exists(U + ".timer") and not os.path.exists(U + ".service"))
os.rename(BIN + "/tsu-kv", BIN + "/x"); chk("lịch: chưa cài tsu-kv thì từ chối", lich("cai")[0] == 2 and not os.path.exists(U + ".timer"))
sai = [t for t, d in ok if not d]
print(f"{len(ok) - len(sai)}/{len(ok)} dat"); print("SAI:", sai)
sys.exit(1 if sai else 0)
