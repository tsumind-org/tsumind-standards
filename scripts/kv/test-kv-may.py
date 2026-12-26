#!/usr/bin/env python3
"""Kiểm thử dat-khoa-may.sh và lich-xac-minh.sh bằng HOME giả, công cụ giả, terminal giả (không mạng, không bí mật thật)."""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import os, pty, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
V = next(d.split("=", 1)[1].strip() for d in open(HERE + "/bws.sha256") if d.startswith("BWS_VERSION="))
ok = []
def chk(ten, dk): ok.append((ten, bool(dk)))

H = tempfile.mkdtemp(); BIN = H + "/.local/bin"; GIA = H + "/gia"
os.makedirs(BIN); os.makedirs(GIA)
def lenh(p, nd):
    with open(p, "w") as f:
        f.write("#!/bin/bash\n" + nd)
    os.chmod(p, 0o755)
lenh(BIN + "/bws", f'echo "bws {V}"\n')
# tsu-kv giả: dat-khoa đọc một dòng như bản thật, kiem in project theo tài khoản; $H/thieu-quyen làm may-agent-ghi thiếu project.
lenh(BIN + "/tsu-kv", f'''if [ "$1" = dat-khoa ]; then read -r -s x; [ "$x" = dung ]; exit; fi
case "$2" in
  may-agent-doc) p="tsumind-doc" ;;
  may-agent-ghi) p="tsumind-doc tsumind-ghi"; [ -e {H}/thieu-quyen ] && p="tsumind-doc" ;;
  may-dieu-phoi) p="tsumind-doc tsumind-ghi tsumind-dieu-phoi" ;;
esac
echo "$2: đăng nhập được"; for x in $p; do echo "  - $x (id)"; done
''')
lenh(GIA + "/git", f'case "$*" in *" show "*) if [ -e {H}/lech ]; then echo khac; else cat {BIN}/tsu-kv; fi ;; esac\n')
lenh(GIA + "/clip.exe", f"cat >/dev/null; echo x >>{H}/clip\n")
lenh(GIA + "/systemctl", f'echo "$*" >>{H}/systemctl; case "$*" in *is-active*) [ -e {H}/bat ] ;; esac\n')
SO = H + "/so-han.tsv"
ENV = {k: v for k, v in os.environ.items() if k not in ("CLAUDECODE", "CLAUDE_CODE_SESSION_ID")}
ENV.update(HOME=H, PATH=GIA + ":" + os.environ["PATH"], TSU_SO_HAN=SO)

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
open(H + "/lech", "w").close(); c, o = chay_tty("vp", nhap="dung\n" * 3); os.unlink(H + "/lech")
chk("tsu-kv khác bản trên main thì không nhận khoá", c == 1 and "khác bản trên main" in o and "Access tokens" not in o)
c, o = chay_tty("vp", nhap="dung\n" * 3)
so = open(SO).read().splitlines() if os.path.exists(SO) else []
chk("đủ ba tài khoản: mã 0, in tên token theo máy", c == 0 and all(f"{t}-vp-20" in o for t in ("may-agent-doc", "may-agent-ghi", "may-dieu-phoi")))
chk("ghi sổ hạn đúng khuôn, mỗi tài khoản một dòng", len(so) == 4 and sum("\tBWS_ACCESS_TOKEN\tbitwarden\tmay-vp\t" in d for d in so) == 3)
chk("clipboard được dọn sau mỗi lần dán", len(open(H + "/clip").read().split()) == 3)
c, o = chay_tty("vp", nhap="dung\n" * 3); chk("chạy lại không nhân đôi dòng sổ hạn", c == 0 and len(open(SO).read().splitlines()) == 4)
open(H + "/thieu-quyen", "w").close(); c, o = chay_tty("vp", nhap="dung\n" * 3); os.unlink(H + "/thieu-quyen")
chk("thiếu project: mã 1, nói rõ cần gì", c == 1 and "may-agent-ghi: sai quyền" in o and "may-dieu-phoi: đạt" in o)
c, o = chay_tty("vp", "may-agent-doc", nhap="sai\n"); chk("đặt khoá hỏng: mã 1, không báo đạt", c == 1 and "chưa đặt được khoá" in o)

def lich(*a):
    r = subprocess.run(["bash", HERE + "/lich-xac-minh.sh", *a], env=ENV, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr
U = H + "/.config/systemd/user/tsumind-kv-xac-minh"
c, o = lich("cai"); nd = open(U + ".service").read()
chk("lịch: cài đủ hai tệp và bật timer", c == 0 and os.path.isfile(U + ".timer") and "enable --now tsumind-kv-xac-minh.timer" in open(H + "/systemctl").read())
chk("lịch: gọi bản đã cài, không gọi repo", "ExecStart=%h/.local/bin/tsu-kv --tai-khoan may-dieu-phoi xac-minh\n" in nd)
chk("lịch: kiem theo trạng thái timer", lich("kiem")[0] == 1 and (open(H + "/bat", "w").close() or lich("kiem")[0] == 0))
c, o = lich("go"); chk("lịch: gỡ sạch", c == 0 and not os.path.exists(U + ".timer") and not os.path.exists(U + ".service"))
os.rename(BIN + "/tsu-kv", BIN + "/x"); chk("lịch: chưa cài tsu-kv thì từ chối", lich("cai")[0] == 2 and not os.path.exists(U + ".timer"))
sai = [t for t, d in ok if not d]
print(f"{len(ok) - len(sai)}/{len(ok)} dat"); print("SAI:", sai)
sys.exit(1 if sai else 0)
