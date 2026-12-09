#!/usr/bin/env python3
"""Kiem tra AN TOAN tep bi mat: chi in ten khoa + sieu du lieu, KHONG BAO GIO in gia tri.

Dung: python3 ~/.claude/hooks/noleak-inspect.py <tep|thu-muc> [...]   (thu muc: chi ten muc + quyen + kich thuoc, khong mo tep)
      python3 ~/.claude/hooks/noleak-inspect.py --to-env <BIEN> <tep>          (doi tep token tho -> KEY=VALUE)
      python3 ~/.claude/hooks/noleak-inspect.py --ma-hoa-pem <BIEN_PASS> <tep.pem> (PEM ban ro -> PKCS#8 ma hoa tai cho)
Ma thoat: 0 = tat ca tep dung dinh dang; 3 = co tep RAW_TOKEN/MIXED_RAW (HARD STOP, bao chu du an).
         Thu muc KHONG kiem dinh dang tep ben trong (khong mo tep) - chay tung tep de kiem RAW_TOKEN.
"""
import sys; sys.dont_write_bytecode = True  # khong sinh __pycache__
import os
import stat as _st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noleaklib import STOP_MSG, inspect_file, safe_name  # noqa: E402


def to_env(var, path):
    """Doi tep RAW_TOKEN 1 dong thanh `VAR='gia_tri'` tai cho. Chi CHU DU AN uy quyen moi chay.

    Khong in gia tri. Kiem chung: nap lai bang bash, so sha256 gia tri cu/moi.
    """
    import hashlib
    import re
    import subprocess
    import tempfile
    if not re.fullmatch(r"[A-Z_][A-Z0-9_]*", var):
        print(f"   ten bien khong hop le: {var}")
        return 2
    p = os.path.expanduser(path)
    r = inspect_file(p)
    if r.get("format") != "RAW_TOKEN" or r.get("content_lines") != 1:
        print(f"   bo qua {path}: chi doi tep RAW_TOKEN dung 1 dong (hien: {r.get('format')}, {r.get('content_lines')} dong)")
        return 2
    with open(p, encoding="utf-8") as f:
        lines = [ln for ln in f.read().splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    val = lines[0].rstrip("\r\n")
    h0 = hashlib.sha256(val.encode()).hexdigest()
    quoted = val if re.fullmatch(r"[A-Za-z0-9_./:@%+-]+", val) else "'" + val.replace("'", "'\\''") + "'"
    st = os.stat(p)
    d = os.path.dirname(p)
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".noleak-")
    try:
        os.fchmod(fd, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(f"{var}={quoted}\n")
        chk = subprocess.run(["bash", "-c", f'set -a; . "$1"; set +a; printf %s "${{{var}}}" | sha256sum', "_", tmp],
                             capture_output=True, text=True, timeout=10)
        h1 = chk.stdout.split()[0] if chk.stdout else ""
        if chk.returncode != 0 or h1 != h0:
            os.unlink(tmp)
            print(f"   THAT BAI {path}: nap lai khong khop (giu nguyen tep cu)")
            return 1
        os.replace(tmp, p)
        os.chmod(p, 0o600)
    except Exception as e:  # noqa: BLE001
        if os.path.exists(tmp):
            os.unlink(tmp)
        print(f"   THAT BAI {path}: {type(e).__name__}")
        return 1
    print(f"   da doi {path} -> {var}=... (quyen 600, nap lai khop sha256; quyen cu {oct(st.st_mode & 0o777)})")
    return 0


def ma_hoa_pem(var, path):
    """MH1: ma hoa TAI CHO khoa rieng PEM ban ro -> PKCS#8 (AES-256-CBC, PBKDF2-HMAC-SHA256 200000 vong), CUNG khoa.

    Passphrase lay tu bien moi truong <var> (nap bang `set -a; . <tep.env>; set +a`), KHONG qua argv. Khong in gia tri khoa.
    Kiem chung: khoa cong khai (DER) cua ban ma hoa == ban ro, giai ma lai duoc; chi khi dat moi ghi de (shred) ban ro.
    """
    import hashlib
    import re
    import subprocess
    import tempfile
    if not re.fullmatch(r"[A-Z_][A-Z0-9_]*", var) or not os.environ.get(var):
        print(f"   thieu bien passphrase {var} (nap: set -a; . <tep.env>; set +a)")
        return 2
    if len(os.environ[var]) < 20:
        print(f"   passphrase {var} qua ngan (< 20 ky tu)")
        return 2
    p = os.path.expanduser(path)
    if not os.path.isfile(p) or os.path.islink(p):
        print(f"   bo qua {path}: khong phai tep thuong")
        return 2
    if os.path.realpath(p).startswith("/mnt/"):
        print(f"   bo qua {path}: nam tren o Windows - chuyen ve o Linux truoc")
        return 2
    with open(p, "rb") as f:
        pem = f.read()
    if b"-----BEGIN ENCRYPTED PRIVATE KEY-----" in pem:  # gitleaks:allow - chuỗi nhận diện định dạng, không phải khoá
        print(f"   {path}: da ma hoa san - khong doi")
        return 0
    if not re.search(rb"-----BEGIN (RSA |EC |)PRIVATE KEY-----", pem):
        print(f"   bo qua {path}: khong phai khoa rieng PEM ban ro (PKCS#8/RSA/EC)")
        return 2
    env = {**os.environ, "NOLEAK_PASS_TAM": os.environ[var]}

    def pub(data, passin):
        cmd = ["openssl", "pkey", "-pubout", "-outform", "DER"] + (["-passin", "env:NOLEAK_PASS_TAM"] if passin else [])
        r = subprocess.run(cmd, input=data, capture_output=True, env=env, timeout=60)
        return hashlib.sha256(r.stdout).hexdigest() if r.returncode == 0 and r.stdout else None

    h0 = pub(pem, False)
    if not h0:
        print(f"   THAT BAI {path}: openssl khong doc duoc khoa (giu nguyen)")
        return 1
    enc = subprocess.run(["openssl", "pkcs8", "-topk8", "-v2", "aes-256-cbc", "-v2prf", "hmacWithSHA256", "-iter", "200000",
                          "-passout", "env:NOLEAK_PASS_TAM"], input=pem, capture_output=True, env=env, timeout=120)
    if enc.returncode != 0 or b"-----BEGIN ENCRYPTED PRIVATE KEY-----" not in enc.stdout:
        print(f"   THAT BAI {path}: openssl pkcs8 loi (giu nguyen)")
        return 1
    if pub(enc.stdout, True) != h0:
        print(f"   THAT BAI {path}: khoa cong khai lech sau ma hoa (giu nguyen)")
        return 1
    d = os.path.dirname(p) or "."
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".noleak-")
    try:
        os.fchmod(fd, 0o600)
        with os.fdopen(fd, "wb") as f:
            f.write(enc.stdout)
        if pub(open(tmp, "rb").read(), True) != h0:
            raise RuntimeError("doc lai lech")
        subprocess.run(["shred", "-n", "3", "-z", p], check=True, capture_output=True, timeout=60)
        os.replace(tmp, p)
        os.chmod(p, 0o600)
    except Exception as e:  # noqa: BLE001
        if os.path.exists(tmp):
            os.unlink(tmp)
        print(f"   THAT BAI {path}: {type(e).__name__} (kiem tra tep goc)")
        return 1
    print(f"   da ma hoa {path} -> PKCS#8 AES-256 PBKDF2 200000 (quyen 600, khoa cong khai khop sha256 {h0[:12]}, ban ro da shred)")
    return 0


def ten_in_duoc(n):
    """Tên mục có ký tự điều khiển (xuống dòng, ESC...) ⇒ thay `?`, để không giả được dòng kết quả hay mã ANSI."""
    return "".join("?" if ord(c) < 0x20 or ord(c) == 0x7F else c for c in n)


def liet_ke_thu_muc(d):
    """Thư mục bí mật (XD-0027): chỉ tên mục + loại + kích thước + quyền, KHÔNG mở tệp, không đệ quy.
    Luật `deny Read(~/.config/tsumind/**)` giữ nguyên; đây là đường được phép thay `ls`."""
    st = os.stat(d)
    canh = " (CANH BAO: thu muc bi mat nen chmod 700)" if st.st_mode & 0o077 else ""
    print(f"   la thu muc, quyen {oct(st.st_mode & 0o777)}{canh}")
    try:
        ten = sorted(os.listdir(d))
    except OSError as e:
        print(f"   khong liet ke duoc: {type(e).__name__}")
        return
    if not ten:
        print("   (rong)")
    khong_stat = 0
    for n in ten:
        try:
            s = os.lstat(os.path.join(d, n))
        except OSError:
            khong_stat += 1
            continue
        loai = "lien-ket" if _st.S_ISLNK(s.st_mode) else "thu-muc" if _st.S_ISDIR(s.st_mode) else "tep"
        mo = " (CANH BAO: nhom/nguoi khac doc duoc)" if loai != "lien-ket" and s.st_mode & 0o077 else ""
        co = f", {s.st_size} byte" if loai == "tep" else ""
        print(f"   - {ten_in_duoc(safe_name(n))} [{loai}{co}, quyen {oct(s.st_mode & 0o777)}]{mo}")
    if khong_stat:
        print(f"   ({khong_stat} muc khong doc duoc sieu du lieu - thu muc thieu quyen x?)")


def main(argv):
    if not argv:
        print(__doc__.strip())
        return 2
    if argv[0] == "--to-env" and len(argv) == 3:
        return to_env(argv[1], argv[2])
    if argv[0] == "--ma-hoa-pem" and len(argv) == 3:
        return ma_hoa_pem(argv[1], argv[2])
    rc = 0
    for p in argv:
        r = inspect_file(os.path.expanduser(p))
        print(f"== {p}")
        if not r.get("exists"):
            print("   khong ton tai")
            continue
        if "size" not in r:
            liet_ke_thu_muc(os.path.expanduser(p))
            continue
        perm = r["mode"] + (" (CANH BAO: nhom/nguoi khac doc duoc - nen chmod 600)" if r["group_or_world_readable"] else "")
        print(f"   kich thuoc {r['size']} byte, quyen {perm}, dinh dang: {r.get('format', '?')}")
        for item in r.get("keys") or []:
            if isinstance(item, (tuple, list)) and len(item) == 2:
                print(f"   - {safe_name(str(item[0]))}: {item[1]}")
            else:
                print(f"   - {safe_name(str(item))}")  # khoa JSON cap 1: chi ten
        if r.get("format") in ("RAW_TOKEN", "MIXED_RAW"):
            lines = ",".join(map(str, r.get("raw_line_numbers", [])))
            print("   " + STOP_MSG.format(path=p, lines=lines))
            rc = 3
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
