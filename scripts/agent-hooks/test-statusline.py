#!/usr/bin/env python3
"""Kiểm thử statusline.py bằng dữ liệu giả, thư mục tạm riêng."""
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import time

SL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "statusline.py")
td = tempfile.TemporaryDirectory()
tmp = td.name
cache, lst = os.path.join(tmp, "c"), os.path.join(tmp, "l")
with open(lst, "w", encoding="utf-8") as fh:
    fh.write("# danh sách\nmot@example.com\nh.ai@example.com\n")
now = int(time.time())
ok = bad = 0


def run(data, *args, cfg="", cols="140"):
    env = dict(os.environ, TSU_CC_CACHE=cache, TSU_CC_LIST=lst, CLAUDE_CONFIG_DIR=cfg, COLUMNS=cols)
    r = subprocess.run([sys.executable, SL, *args], input=data if isinstance(data, str) else json.dumps(data),
                       capture_output=True, text=True, env=env)
    return r.returncode, re.sub(r"\033\[[0-9;]*m", "", r.stdout), r.stdout


def ck(name, cond):
    global ok, bad
    if cond:
        ok += 1
    else:
        bad += 1
        print("TRƯỢT:", name)


def rl(a, b, r5=now + 7300, r7=now + 200000):
    return {"rate_limits": {"five_hour": {"used_percentage": a, "resets_at": r5},
                            "seven_day": {"used_percentage": b, "resets_at": r7}}}


def saved(n):
    with open(os.path.join(cache, n + ".json"), encoding="utf-8") as f:
        return json.load(f)


rc, o, _ = run("không phải json")
ck("JSON hỏng vẫn chạy", rc == 0 and "có sau phản hồi đầu tiên" in o)
rc, o, raw = run({"model": {"display_name": "Opus"}, "effort": {"level": "high"}, "cwd": tmp,
                  "context_window": {"current_usage": {"input_tokens": 1000}}, **rl(42, 95)})
ck("hai dòng", rc == 0 and len(o.splitlines()) == 2)
ck("effort dạng đối tượng", "Opus · high" in o)
ck("còn lại 5 giờ/tuần", "còn 58%" in o and "còn 5%" in o and "reset" in o)
ck("màu theo ngưỡng", "\033[31mtuần" in raw and "\033[32m5 giờ" in raw)
ck("cache 600, thư mục 700", stat.S_IMODE(os.stat(os.path.join(cache, "default.json")).st_mode) == 0o600
   and stat.S_IMODE(os.stat(cache).st_mode) == 0o700)
ck("cache chỉ có % và giờ", set(saved("default")) == {"ts", "rate_limits"})
run(rl(10, 20))
ck("phiên cũ không đè số mới", saved("default")["rate_limits"]["five_hour"]["used_percentage"] == 42)
run(rl(3, 96, r5=now + 18000))
ck("cửa sổ mới thay cửa sổ cũ", saved("default")["rate_limits"]["five_hour"]["used_percentage"] == 3)
ck("chưa có phản hồi: dùng số lưu", "số lưu" in run({})[1])
run(rl(50, 60), cfg="/x/.claude-hai")
ck("tách theo profile", saved("hai")["rate_limits"]["five_hour"]["used_percentage"] == 50)
line2 = run({}, cfg="/x/.claude-hai")[1].splitlines()[1]
ck("nhãn theo số, không in tên", "TK 2" in line2 and "hai" not in line2)
run(rl(1, 97), cfg="/x/.claude-..")
ck("profile lạ không tạo tệp lạ", sorted(os.listdir(cache)) == ["default.json", "hai.json"])
t = run("", "--tmux")[1]
ck("tmux đủ profile, không ký tự #", "TK mặc định" in t and "TK 2 còn 5g 50% tuần 40%" in t and "#" not in t)
ck("hẹp bỏ thanh", "━" not in run(rl(50, 60), cols="80")[1])
ck("cửa sổ hết hạn bị bỏ", "5 giờ" not in run(rl(50, 60, r5=now - 5), cfg="/x/.claude-mot")[1])
ck("kiểu sai không sập", run({"rate_limits": [1], "model": "x", "context_window": 3})[0] == 0)
ck("ký tự điều khiển bị lọc", "\x07" not in run({"model": {"display_name": "a\x07b"}})[2])
home = os.path.join(tmp, "h")  # HOME giả: không đọc cấu hình thật của máy
os.makedirs(os.path.join(home, ".claude"))


def ctx(cai_dat, dung=100000, mo_hinh="claude-opus-5-6", bien=None, cua_so=None):
    """Dòng 1 với cấu hình giả; `cai_dat` là chuỗi thì ghi nguyên văn (tệp hỏng), None thì không có tệp."""
    tep = os.path.join(home, ".claude", "settings.json")
    if os.path.exists(tep):
        os.unlink(tep)
    if cai_dat is not None:
        with open(tep, "w", encoding="utf-8") as f:
            f.write(cai_dat if isinstance(cai_dat, str) else json.dumps(cai_dat))
    cu = dict(os.environ)
    os.environ["HOME"] = home
    os.environ.pop("CLAUDE_CODE_AUTO_COMPACT_WINDOW", None)
    if bien is not None:
        os.environ["CLAUDE_CODE_AUTO_COMPACT_WINDOW"] = bien
    cw = {"current_usage": {"input_tokens": dung}}
    if cua_so:
        cw["context_window_size"] = cua_so
    try:
        return run({"model": {"id": mo_hinh}, "context_window": cw})[1].splitlines()[0]
    finally:
        os.environ.clear()
        os.environ.update(cu)


t = ctx({"autoCompactWindow": 400000})
ck("ctx theo autoCompactWindow", "ctx 25% (100k/400k)" in t and "chưa đặt" not in t)
t = ctx({})
ck("thiếu autoCompactWindow: 200k và báo", "ctx 50% (100k/200k) (chưa đặt autoCompactWindow)" in t)
CHUA = "ctx 50% (100k/200k) (chưa đặt autoCompactWindow)"
for v in (0, -5, True, None, "200000", [1], {"a": 1}):
    ck(f"autoCompactWindow = {v!r} coi như chưa đặt", CHUA in ctx({"autoCompactWindow": v}))
ck("tệp cấu hình hỏng", CHUA in ctx("{hỏng"))
ck("không có tệp cấu hình", CHUA in ctx(None))
t = ctx({}, dung=190000)
ck("chưa đặt: gần đầy không hứa tự nén", "ctx 95%" in t and "tự nén" not in t and "chốt PLAN/STATE" in t)
ck("đã đặt: gần đầy báo sắp tự nén", "sắp tự nén; chốt PLAN/STATE" in ctx({"autoCompactWindow": 200000}, dung=190000))
rieng = {"autoCompactWindow": 300000, "modelSettings": {"claude-opus-5-6": {"autoCompactWindow": 200000},
                                                        "claude-sonnet-5-6": {"autoCompactWindow": "auto"}}}
ck("mục theo mô hình thắng khoá cấp ngoài", "(100k/200k)" in ctx(rieng) and "chưa đặt" not in ctx(rieng))
ck("bỏ đuôi [1m] và ngày trong mã mô hình", "(100k/200k)" in ctx(rieng, mo_hinh="claude-opus-5-6-20261101[1m]"))
ck("mô hình khác dùng khoá cấp ngoài", "(100k/300k)" in ctx(rieng, mo_hinh="claude-haiku-5-5"))
t = ctx(rieng, dung=190000, mo_hinh="claude-sonnet-5-6")
ck("mô hình để auto: nói rõ, không hứa tự nén", "mô hình này để auto" in t and "tự nén" not in t)
ck("biến môi trường thắng mọi khoá", "(100k/250k)" in ctx(rieng, bien="250k"))
ck("biến môi trường sai thì bỏ qua", "(100k/200k)" in ctx(rieng, bien="nhiều"))
ck("dưới sàn 100K tính là 100K", "(50k/100k)" in ctx({"autoCompactWindow": 5000}, dung=50000))
ck("không vượt cửa sổ của mô hình", "(100k/200k)" in ctx({"autoCompactWindow": 400000}, cua_so=200000))
ck("modelSettings sai kiểu không sập", "(100k/400k)" in ctx({"autoCompactWindow": 400000, "modelSettings": [1]}))
print(f"{ok}/{ok + bad} đạt")
sys.exit(bool(bad))
