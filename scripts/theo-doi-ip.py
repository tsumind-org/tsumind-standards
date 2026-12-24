#!/usr/bin/env python3
"""theo-doi-ip.py - theo dõi IP nguồn của máy và kiểm danh sách IP hợp lệ trong kho (ADR-0053). Agent không bao giờ thấy IP thật.

  theo-doi-ip.py ghi    ghi IP hiện tại vào ~/.local/share/tsumind/ip-nguon.tsv (600), không in IP
  theo-doi-ip.py cai    cài bộ hẹn giờ của người dùng, chạy `ghi` mỗi giờ khi máy bật
  theo-doi-ip.py go     gỡ bộ hẹn giờ (giữ sổ)
  theo-doi-ip.py xem    bảng IP đã gặp; chỉ hiện IP đầy đủ khi CHỦ DỰ ÁN chạy ở terminal thật, còn lại hiện `mạng 1`, `mạng 2`...
  tsu-kv --tai-khoan may-dieu-phoi chay ip-tsumind-hop-le -- python3 -I theo-doi-ip.py kiem
                        kiểm cú pháp IP_NHA, IP_CO_QUAN trong kho và IP hiện tại có nằm trong đó không; không in IP

Mã thoát: 0 đạt, 1 không đạt, 2 sai cách dùng hoặc không đo được IP.
"""
import datetime
import ipaddress
import os
import pathlib
import shutil
import subprocess
import sys
import urllib.request

HOME = pathlib.Path(os.environ.get("THEO_DOI_IP_HOME") or pathlib.Path.home())
SO = HOME / ".local/share/tsumind/ip-nguon.tsv"
BAN_CAI = HOME / ".local/share/tsumind/theo-doi-ip.py"
UNIT = HOME / ".config/systemd/user"
TEN = "tsumind-theo-doi-ip"
BIEN = ("IP_NHA", "IP_CO_QUAN")
# Dải rộng hơn mức này gần như không lọc gì, thường là gõ nhầm.
RONG_NHAT = {4: 24, 6: 48}


def do_ip():
    """IP nguồn mà Cloudflare nhìn thấy, đúng thứ bộ lọc token so khớp. None khi không có mạng."""
    if "THEO_DOI_IP_GIA" in os.environ:  # chỉ cho kiểm thử
        return os.environ["THEO_DOI_IP_GIA"] or None
    try:
        with urllib.request.urlopen("https://www.cloudflare.com/cdn-cgi/trace", timeout=10) as r:
            dong = dict(d.split("=", 1) for d in r.read(4096).decode().splitlines() if "=" in d)
        return str(ipaddress.ip_address(dong["ip"]))
    except (OSError, KeyError, ValueError):
        return None


def ghi():
    ip = do_ip()
    if not ip:
        print("không đo được IP (mất mạng?)", file=sys.stderr)
        return 2
    SO.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd = os.open(SO, os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "a", encoding="utf-8") as f:
        os.fchmod(f.fileno(), 0o600)
        f.write(f"{datetime.datetime.now().astimezone().isoformat(timespec='minutes')}\t{ip}\n")
    print("đã ghi một dòng")
    return 0


def xem():
    if not SO.is_file():
        print("chưa có số liệu, chạy `cai` trước", file=sys.stderr)
        return 2
    gap, hong, bay_gio = {}, 0, do_ip()
    for d in SO.read_text(encoding="utf-8").splitlines():
        luc, _, ip = d.partition("\t")
        try:
            gap.setdefault(str(ipaddress.ip_address(ip)), []).append(datetime.datetime.fromisoformat(luc))
        except ValueError:
            hong += 1
    that = sys.stdout.isatty() and sys.stdin.isatty() and not os.environ.get("CLAUDECODE")
    print(f"{'IP':<40} {'Số lần':>6}  {'Lần đầu':<16}  {'Lần cuối':<16}  Khung giờ")
    # Không băm IP: IPv4 chỉ có 2^32 giá trị nên dò ngược được. Số thứ tự theo lần gặp đầu.
    so = {ip: f"mạng {i}" for i, ip in enumerate(gap, 1)}
    for ip, l in sorted(gap.items(), key=lambda x: -len(x[1])):
        gio = sorted({t.hour for t in l})
        print(f"{ip if that else so[ip]:<40} {len(l):>6}  {min(l):%H:%M %d/%m/%Y}  {max(l):%H:%M %d/%m/%Y}  {gio[0]}h-{gio[-1]}h"
              + ("  <- đang dùng" if ip == bay_gio else ""))
    if hong:
        print(f"bỏ qua {hong} dòng hỏng trong sổ", file=sys.stderr)
    return 0


def doc_dai(ten):
    """Danh sách dải của một biến. Lỗi nêu vị trí mục, không nêu giá trị."""
    ra, loi = [], []
    for i, x in enumerate((os.environ.get(ten) or "").replace("\n", ",").split(","), 1):
        x = x.strip()
        if not x:
            continue
        try:
            m = ipaddress.ip_network(x)
        except ValueError:
            loi.append(f"{ten} mục {i}: không đúng dạng IP hoặc CIDR")
            continue
        if m.prefixlen < RONG_NHAT[m.version]:
            loi.append(f"{ten} mục {i}: dải quá rộng, rộng nhất cho phép là /{RONG_NHAT[m.version]}")
        elif not m.is_global:
            loi.append(f"{ten} mục {i}: là IP nội bộ, cần IP công khai")
        else:
            ra.append(m)
    return ra, loi


def kiem():
    dat, dai = True, {}
    for ten in BIEN:
        dai[ten], loi = doc_dai(ten)
        for l in loi:
            print("TRƯỢT:", l)
        if not dai[ten] and not loi:
            print(f"TRƯỢT: {ten} chưa có trong kho hoặc rỗng")
        dat = dat and not loi and bool(dai[ten])
        print(f"{ten}: {len(dai[ten])} mục đúng dạng")
    ip = do_ip()
    if not ip:
        print("không đo được IP hiện tại", file=sys.stderr)
        return 2
    o = [t for t in BIEN if any(ipaddress.ip_address(ip) in m for m in dai[t])]
    print("IP hiện tại:", f"HỢP LỆ, thuộc {', '.join(o)}" if o else "KHÔNG nằm trong danh sách")
    return 0 if dat and o else 1


def systemctl(*a):
    return subprocess.run(["systemctl", "--user", *a], capture_output=True, text=True)


def cai():
    BAN_CAI.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if pathlib.Path(__file__).resolve() != BAN_CAI.resolve():
        shutil.copyfile(__file__, BAN_CAI)  # bản riêng: đổi nhánh git không làm hỏng bộ hẹn giờ
    UNIT.mkdir(parents=True, exist_ok=True)
    (UNIT / f"{TEN}.service").write_text(
        f"[Unit]\nDescription=TsuMIND ghi IP nguon (ADR-0053)\n\n[Service]\nType=oneshot\nExecStart=/usr/bin/python3 -I {BAN_CAI} ghi\n")
    (UNIT / f"{TEN}.timer").write_text(
        "[Unit]\nDescription=TsuMIND ghi IP nguon moi gio (ADR-0053)\n\n[Timer]\nOnCalendar=hourly\nPersistent=true\n\n[Install]\nWantedBy=timers.target\n")
    for a in (("daemon-reload",), ("enable", "--now", f"{TEN}.timer")):
        r = systemctl(*a)
        if r.returncode:
            print(f"systemctl {a[0]} lỗi: {r.stderr.strip()[:200]}", file=sys.stderr)
            return 1
    print("đã cài, ghi mỗi giờ")
    return ghi()


def go():
    systemctl("disable", "--now", f"{TEN}.timer")
    for d in ("service", "timer"):
        (UNIT / f"{TEN}.{d}").unlink(missing_ok=True)
    systemctl("daemon-reload")
    print("đã gỡ bộ hẹn giờ, sổ IP còn nguyên")
    return 0


if __name__ == "__main__":
    lenh = {"ghi": ghi, "xem": xem, "kiem": kiem, "cai": cai, "go": go}
    if len(sys.argv) != 2 or sys.argv[1] not in lenh:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    sys.exit(lenh[sys.argv[1]]())
