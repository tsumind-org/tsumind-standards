#!/usr/bin/env python3
"""Status line hai dòng cho Claude Code (AGENT_PROTOCOL.md 4.3, 4.4). Không tốn token API, không đọc thông tin đăng nhập.

Dòng 1: mô hình · effort | repo@nhánh | ngữ cảnh. Dòng 2: tài khoản | hạn mức CÒN LẠI 5 giờ + tuần, giờ reset.
`--tmux`: in hạn mức còn lại của mọi profile từ cache, cho `status-right` (chỉ số và nhãn "TK n").
Cache: ~/.cache/tsudev/cc-usage/<profile>.json (600, chỉ % và giờ reset) - `ccx ls` đọc cùng tệp.
"""
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import time

HOME = os.path.expanduser("~")
CACHE = os.environ.get("TSU_CC_CACHE") or os.path.join(HOME, ".cache/tsudev/cc-usage")
LIST = os.environ.get("TSU_CC_LIST") or os.path.join(HOME, ".config/cc/accounts.list")
KEYS = (("five_hour", "5 giờ"), ("seven_day", "tuần"))
WD = ("T2", "T3", "T4", "T5", "T6", "T7", "CN")


def num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) else None


def obj(v):
    return v if isinstance(v, dict) else {}


def clean(s):
    """Tên nhánh/thư mục là dữ liệu không tin cậy: bỏ ký tự điều khiển."""
    return re.sub(r"[\x00-\x1f\x7f-\x9f]", "", str(s))


def color(used, txt):
    return f"\033[{'32' if used < 70 else '33' if used < 90 else '31'}m{txt}\033[0m"


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return obj(json.load(f))
    except Exception:
        return {}


def windows(rl, now):
    """Chỉ giữ cửa sổ hợp lệ, chưa qua giờ reset."""
    out = {}
    for k, _ in KEYS:
        v = obj(obj(rl).get(k))
        p, r = num(v.get("used_percentage")), num(v.get("resets_at"))
        if p is not None and (r is None or r > now):
            out[k] = {"used_percentage": min(max(p, 0.0), 100.0), "resets_at": r}
    return out


def profile():
    d = os.path.basename((os.environ.get("CLAUDE_CONFIG_DIR") or "").rstrip("/"))
    return d[8:] if re.fullmatch(r"\.claude-[A-Za-z0-9_+-]+", d) else "default"


def label(name):
    """Số thứ tự như `cc ls`, không in email ra màn hình."""
    if name == "default":
        return "TK mặc định"
    try:
        with open(LIST, encoding="utf-8") as f:
            names = [x.strip().split("@")[0].replace(".", "") for x in f if x.strip() and not x.strip().startswith("#")]
        return f"TK {names.index(name) + 1}"
    except (OSError, ValueError):
        return "TK ?"


def save(name, cur, now):
    """Nhiều phiên chung tài khoản: cùng cửa sổ thì giữ % lớn hơn (phiên rảnh mang số cũ)."""
    if not cur:
        return
    path = os.path.join(CACHE, name + ".json")
    old = windows(load(path).get("rate_limits"), now)
    new, fresh = dict(old), False
    for k, v in cur.items():
        o = old.get(k)
        if not (o and o["resets_at"] == v["resets_at"] and o["used_percentage"] > v["used_percentage"]):
            new[k], fresh = v, True
    if not fresh:
        return
    os.makedirs(CACHE, mode=0o700, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=CACHE, prefix=".tmp-")  # mkstemp tạo tệp 600
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump({"ts": int(now), "rate_limits": new}, f)
        os.replace(tmp, path)
    except OSError:
        os.unlink(tmp)


def left(sec):
    m = max(int(sec // 60), 0)
    if m >= 1440:
        return f"{m // 1440} ngày {m % 1440 // 60} giờ"
    return f"{m // 60}g{m % 60:02d}p" if m >= 60 else f"{m} phút"


def limit_text(k, name, v, now, wide):
    used = v["used_percentage"]
    bar = ""
    if wide:
        n = round((100 - used) / 10)
        bar = "━" * n + "─" * (10 - n) + " "
    txt = color(used, f"{name} {bar}còn {100 - used:.0f}%")
    if v["resets_at"]:
        t = time.localtime(v["resets_at"])
        day = f"{WD[t.tm_wday]} " if k == "seven_day" else ""
        txt += f" reset {day}{time.strftime('%H:%M', t)}"
        if wide:
            txt += f" (sau {left(v['resets_at'] - now)})"
    return txt


def tmux(now):
    out = []
    try:
        files = sorted(f for f in os.listdir(CACHE) if f.endswith(".json"))
    except OSError:
        files = []
    for f in files:
        w = windows(load(os.path.join(CACHE, f)).get("rate_limits"), now)
        if w:
            vals = " ".join(f"{'5g' if k == 'five_hour' else 'tuần'} {100 - w[k]['used_percentage']:.0f}%"
                            for k, _ in KEYS if k in w)
            out.append(f"{label(f[:-5])} còn {vals}")
    print("  ".join(out))


def so_token(v):
    """Số token (`200000`; dạng chuỗi nhận thêm `200k`, `1M`); không dùng được ⇒ 0. Mức sàn của Claude Code là 100000."""
    if isinstance(v, str):
        m = re.fullmatch(r"\s*([0-9]{1,9})([kKmM]?)\s*", v)
        n = int(m[1]) * {"": 1, "k": 1000, "m": 1000000}[m[2].lower()] if m else 0
    else:
        n = int(num(v) or 0)
    return max(n, 100000) if n > 0 else 0


def nguong_nen(d):
    """(ngưỡng tự nén, ghi chú) theo thứ tự ưu tiên của Claude Code: biến môi trường, mục theo mô hình, khoá cấp ngoài.
    Ngưỡng 0 = không biết máy nén ở đâu; khi đó không được báo "sắp tự nén" (KN-0097, HD-0288)."""
    n = so_token(os.environ.get("CLAUDE_CODE_AUTO_COMPACT_WINDOW"))
    if n:
        return n, ""
    cfg = load(os.path.join(HOME, ".claude/settings.json"))
    ten = re.sub(r"(\[[^\]]*\]|-[0-9]{8})+$", "", str(obj(d.get("model")).get("id") or ""))
    rieng = obj(obj(cfg.get("modelSettings")).get(ten)).get("autoCompactWindow")
    if rieng == "auto":
        return 0, "mô hình này để auto"
    for v in (rieng, cfg.get("autoCompactWindow")):
        n = 0 if isinstance(v, str) else so_token(v)  # trong tệp cấu hình chỉ số mới hợp lệ
        if n:
            return n, ""
    return 0, "chưa đặt autoCompactWindow"


def main():
    now = time.time()
    if sys.argv[1:] == ["--tmux"]:
        return tmux(now)
    try:
        d = obj(json.load(sys.stdin))
    except Exception:
        d = {}
    try:
        wide = int(os.environ.get("COLUMNS") or 120) >= 110
    except ValueError:
        wide = True

    head = f"\033[1m{clean(obj(d.get('model')).get('display_name') or '?')}\033[0m"
    eff = d.get("effort")
    eff = eff.get("level") if isinstance(eff, dict) else eff
    if isinstance(eff, str):
        head += f" · {clean(eff)}"
    cwd = str(obj(d.get("workspace")).get("current_dir") or d.get("cwd") or os.getcwd())
    try:
        branch = subprocess.run(["git", "-C", cwd, "branch", "--show-current"],
                                capture_output=True, text=True, timeout=1).stdout.strip()
    except Exception:
        branch = ""
    parts = [head, clean(os.path.basename(cwd) + (f"@{branch}" if branch else ""))]

    # % theo ngân sách nén (autoCompactWindow), không theo cửa sổ 1M của mô hình
    cw = obj(d.get("context_window"))
    cu = obj(cw.get("current_usage"))
    used = sum(int(num(cu.get(k)) or 0) for k in
               ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
    budget, ghi_chu = nguong_nen(d)
    chua_dat = not budget  # máy KHÔNG tự nén ở mốc mặc định dưới đây
    budget = budget or 200000
    cua_so = int(num(cw.get("context_window_size")) or 0)
    if cua_so > 0:  # Claude Code chặn ngưỡng ở cửa sổ của mô hình
        budget = min(budget, cua_so)
    pct = used * 100.0 / budget if used else num(cw.get("used_percentage"))
    if pct is not None:
        txt = f"ctx {pct:.0f}%" + (f" ({used // 1000}k/{budget // 1000}k)" if used else "")
        if pct > 100:
            txt += " VƯỢT NGƯỠNG: /compact ngay"
        elif pct >= 90:
            txt += " chốt PLAN/STATE" if chua_dat else " sắp tự nén; chốt PLAN/STATE"
        if ghi_chu:
            txt += f" ({ghi_chu})"
        parts.append(color(pct, txt))
    print(" | ".join(parts))

    name = profile()
    cur, note = windows(d.get("rate_limits"), now), ""
    try:
        save(name, cur, now)
    except OSError:
        pass
    if not cur:  # trước phản hồi đầu tiên: dùng số đã lưu, ghi rõ tuổi
        c = load(os.path.join(CACHE, name + ".json"))
        cur = windows(c.get("rate_limits"), now)
        if cur and num(c.get("ts")):
            note = f"số lưu {left(now - c['ts'])} trước"
    row = [label(name)] + [limit_text(k, n, cur[k], now, wide) for k, n in KEYS if k in cur]
    if not cur:
        row.append("hạn mức: có sau phản hồi đầu tiên")
    print(" | ".join(row + ([note] if note else [])))


if __name__ == "__main__":
    main()
