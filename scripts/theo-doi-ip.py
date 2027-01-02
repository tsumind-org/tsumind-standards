#!/usr/bin/env python3
"""theo-doi-ip.py - theo dõi IP nguồn của máy và kiểm danh sách IP hợp lệ trong kho (ADR-0053). Công cụ không in IP thật cho agent.

  theo-doi-ip.py ghi    ghi IP hiện tại vào ~/.local/share/tsumind/ip-nguon.tsv (600), không in IP
  theo-doi-ip.py cai    cài bộ hẹn giờ của người dùng, chạy `ghi` mỗi giờ khi máy bật
  theo-doi-ip.py go     gỡ bộ hẹn giờ (giữ sổ)
  theo-doi-ip.py xem    bảng IP đã gặp; chỉ hiện IP đầy đủ khi chủ dự án chạy ở terminal thật và gõ CO, còn lại hiện `mạng 1`, `mạng 2`...
  tsu-kv --tai-khoan may-agent-ghi chay ip-tsumind-hop-le -- python3 -I theo-doi-ip.py kiem
                        kiểm cú pháp IP_NHA, IP_CO_QUAN trong kho và IP hiện tại có nằm trong đó không; không in IP
  theo-doi-ip.py chep   CHỦ DỰ ÁN chạy ở terminal thật: chép IP đang dùng vào bộ nhớ tạm để dán vào trang token, không hiện trên màn hình
  <lệnh> 2>&1 | theo-doi-ip.py che
                        in lại đầu ra của lệnh, thay mọi địa chỉ IP bằng <IP>; đặt `set -o pipefail` để giữ mã lỗi của lệnh

Mã thoát: 0 đạt, 1 không đạt, 2 sai cách dùng hoặc không đo được IP.
"""
import datetime
import http.client
import ipaddress
import os
import pathlib
import re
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
    except (OSError, KeyError, ValueError, http.client.HTTPException):
        return None


def la_agent():
    return any(os.environ.get(b) for b in ("CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT"))


def chep():
    if la_agent() or not (sys.stdin.isatty() and sys.stdout.isatty()):
        print("Lệnh này chỉ chủ dự án chạy, ở terminal riêng ngoài Claude Code.", file=sys.stderr)
        return 2
    ip = do_ip()
    if not ip:
        print("không đo được IP (mất mạng?)", file=sys.stderr)
        return 2
    # nhom() gộp IPv6 về /64 vì phần sau tự đổi.
    for lenh in (["clip.exe"], ["wl-copy"], ["xsel", "-bi"]):
        if shutil.which(lenh[0]):
            if subprocess.run(lenh, input=nhom(ip).encode(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=20).returncode == 0:
                print("Đã chép IP đang dùng vào bộ nhớ tạm. Đang dùng mạng di động hay VPN thì đừng thêm IP này.")
                return 0
    print("không chép được vào bộ nhớ tạm, lấy IP theo scripts/kv/README.md mục 1.5 điểm 1", file=sys.stderr)
    return 1


UNG_VIEN = re.compile(r"(?<![\w.:])(?:\d{1,3}(?:\.\d{1,3}){3}|[0-9A-Fa-f:]*:[0-9A-Fa-f:]*:[0-9A-Fa-f:.]*)(?![\w:])")


def che_ip(m):
    chu = m.group(0)
    than = chu.rstrip(".:")
    for thu in (chu, than):
        try:
            ipaddress.ip_address(thu)
            return "<IP>" + chu[len(thu):]
        except ValueError:
            continue
    return chu


def che():
    for dong in sys.stdin.buffer:
        sys.stdout.write(UNG_VIEN.sub(che_ip, dong.decode("utf-8", "replace")))
        sys.stdout.flush()
    return 0


def ghi():
    ip = do_ip()
    if not ip:
        print("không đo được IP (mất mạng?)", file=sys.stderr)
        return 2
    SO.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd = os.open(SO, os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    try:
        os.fchmod(fd, 0o600)
        n = os.fstat(fd).st_size
        # Lần ghi trước bị ngắt giữa chừng: xuống dòng trước, không nối hai lần đo thành một IP giả.
        dau = "\n" if n and os.pread(fd, 1, n - 1) != b"\n" else ""
        os.write(fd, f"{dau}{datetime.datetime.now().astimezone().isoformat(timespec='minutes')}\t{ip}\n".encode())
    finally:
        os.close(fd)
    print("đã ghi một dòng")
    return 0


def nhom(ip):
    """IPv6 gộp theo /64: phần sau là địa chỉ tạm, máy tự đổi thường xuyên dù vẫn ở một mạng."""
    a = ipaddress.ip_address(ip)
    return str(a) if a.version == 4 else str(ipaddress.ip_network((a, 64), strict=False))


def xem():
    if not SO.is_file():
        print("chưa có số liệu, chạy `cai` trước", file=sys.stderr)
        return 2
    do, hong, bay_gio = [], 0, do_ip()
    fd = os.open(SO, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(fd, encoding="utf-8", errors="replace") as f:
        for d in f.read().splitlines():
            luc, _, ip = d.partition("\t")
            try:
                t = datetime.datetime.fromisoformat(luc)
                if t.tzinfo is None:
                    raise ValueError
                do.append((t, nhom(ip)))
            except ValueError:
                hong += 1
    do.sort(key=lambda x: x[0])  # cùng phút thì giữ thứ tự ghi
    gap = {}
    for t, ip in do:
        gap.setdefault(ip, []).append(t)
    # Hiện IP thật chỉ khi người ngồi ở terminal thật và tự xác nhận.
    that = sys.stdout.isatty() and sys.stdin.isatty() and not la_agent()
    if that:
        that = input("Hiện IP đầy đủ trên màn hình này? Gõ CO để hiện: ").strip().upper() == "CO"
    # Không băm IP: IPv4 chỉ có 2^32 giá trị nên dò ngược được. Số thứ tự theo lần gặp đầu.
    so = {ip: f"mạng {i}" for i, ip in enumerate(gap, 1)}
    hien = nhom(bay_gio) if bay_gio else None
    print(f"{'IP':<40} {'Số lần':>6}  {'Lần đầu':<16}  {'Lần cuối':<16}")
    for ip, l in sorted(gap.items(), key=lambda x: -len(x[1])):
        print(f"{ip if that else so[ip]:<40} {len(l):>6}  {l[0]:%H:%M %d/%m/%Y}  {l[-1]:%H:%M %d/%m/%Y}" + ("  <- đang dùng" if ip == hien else ""))
    if do:
        doi = sum(a[1] != b[1] for a, b in zip(do, do[1:]))
        trong = sum(max(0, int((b[0] - a[0]).total_seconds() // 3600) - 1) for a, b in zip(do, do[1:]))
        print(f"{len({t.date() for t, _ in do})} ngày có số liệu, {doi} lần đổi mạng hoặc IP, {trong} giờ không đo (máy tắt hoặc mất mạng)")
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


def kiem_nha_that():
    """THEO_DOI_IP_HOME chỉ để thử `ghi`/`xem`: `systemctl --user` luôn chạm bộ hẹn giờ thật."""
    if "THEO_DOI_IP_HOME" in os.environ:
        sys.exit("`cai` và `go` không chạy với THEO_DOI_IP_HOME")


def cai():
    kiem_nha_that()
    BAN_CAI.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if pathlib.Path(__file__).resolve() != BAN_CAI.resolve():
        tam = BAN_CAI.with_suffix(".moi")
        shutil.copyfile(__file__, tam)  # bản riêng: đổi nhánh git không làm hỏng bộ hẹn giờ
        tam.chmod(0o600)
        os.replace(tam, BAN_CAI)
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
    ghi()  # đang mất mạng thì giờ sau đo tiếp, không tính là cài lỗi
    return 0


def go():
    kiem_nha_that()
    r = systemctl("disable", "--now", f"{TEN}.timer")
    if r.returncode and (UNIT / f"{TEN}.timer").exists():
        print(f"systemctl disable lỗi: {r.stderr.strip()[:200]}", file=sys.stderr)
        return 1
    for d in ("service", "timer"):
        (UNIT / f"{TEN}.{d}").unlink(missing_ok=True)
    systemctl("daemon-reload")
    print("đã gỡ bộ hẹn giờ, sổ IP còn nguyên")
    return 0


if __name__ == "__main__":
    lenh = {"ghi": ghi, "xem": xem, "kiem": kiem, "cai": cai, "go": go, "chep": chep, "che": che}
    if len(sys.argv) != 2 or sys.argv[1] not in lenh:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    try:
        sys.exit(lenh[sys.argv[1]]())
    except Exception as e:  # nội dung lỗi có thể chứa IP nên chỉ in loại
        print(f"lỗi {type(e).__name__}", file=sys.stderr)
        sys.exit(2)
