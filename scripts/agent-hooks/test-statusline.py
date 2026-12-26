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


def ctx(cai_dat):
    with open(os.path.join(home, ".claude", "settings.json"), "w", encoding="utf-8") as f:
        json.dump(cai_dat, f)
    cu, os.environ["HOME"] = os.environ.get("HOME", ""), home
    try:
        return run({"context_window": {"current_usage": {"input_tokens": 100000}}})[1].splitlines()[0]
    finally:
        os.environ["HOME"] = cu


t = ctx({"autoCompactWindow": 400000})
ck("ctx theo autoCompactWindow", "ctx 25% (100k/400k)" in t and "chưa đặt" not in t)
t = ctx({})
ck("thiếu autoCompactWindow: 200k và báo", "ctx 50% (100k/200k) (chưa đặt autoCompactWindow)" in t)
print(f"{ok}/{ok + bad} đạt")
sys.exit(bool(bad))
