#!/usr/bin/env python3
"""Test kiem-quyen-claude.py trên tệp tạm (không chạm cấu hình thật của máy)."""
import glob
import importlib.util
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "kiem-quyen-claude.py")
spec = importlib.util.spec_from_file_location("kq", TOOL)
kq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kq)

fail = 0


def ca(ten, dk):
    global fail
    print(("ĐẠT " if dk else "TRƯỢT ") + ten)
    fail += 0 if dk else 1


A = "GH_TOKEN=$(gh auth token --user tsumind-dev)"
ca("chuỗi env trần (sự cố 04/12) ⇒ sai khuôn", kq.loi_quy_tac(A) is not None)
ca("Bash có $(...) đúng khuôn", kq.loi_quy_tac(f"Bash({A} gh pr view *)") is None)
ca("Bash(git push) đúng", kq.loi_quy_tac("Bash(git push)") is None)
ca("Bash() rỗng ⇒ sai", kq.loi_quy_tac("Bash()") is not None)
ca("':*' giữa chuỗi ⇒ sai", kq.loi_quy_tac("Bash(npm:* run)") is not None)
ca("':*' ở cuối ⇒ đúng", kq.loi_quy_tac("Bash(npm run test:*)") is None)
ca("ngoặc lệch ⇒ sai", kq.loi_quy_tac("Bash(echo $(date)") is not None)
ca("tên công cụ lạ ⇒ sai", kq.loi_quy_tac("Bassh(ls)") is not None)
ca("khoảng trắng đầu ⇒ sai", kq.loi_quy_tac(" Bash(ls)") is not None)
ca("Edit với đường dẫn đúng", kq.loi_quy_tac("Edit(~/.claude/settings.json)") is None)
ca("mcp đúng", kq.loi_quy_tac("mcp__playwright__browser_click") is None)
ca("công cụ trần đúng", kq.loi_quy_tac("WebSearch") is None)
ca("không phải chuỗi ⇒ sai", kq.loi_quy_tac(5) is not None)

perm = {"allow": ["Bash(ls)", "Bash(ls)", A, "Bash(rm *)", "Bash(cat *)"], "ask": ["Bash(cat *)"], "deny": ["Bash(rm *)"]}
loi = kq.kiem_perm(perm)
ma = sorted(m for m, _, _ in loi)
ca("kiem_perm bắt đủ CHET, MO-HO, SAI-KHUON, TRUNG", ma == ["CHET", "MO-HO", "SAI-KHUON", "TRUNG"])

# HD-0002: allow trọn công cụ có tác dụng ⇒ QUA-RONG; chỉ định hẹp hoặc công cụ chỉ đọc ⇒ không.
for r in ("Bash", "Bash(*)", "Bash(:*)", "Bash( * )", "Edit", "Write(**)", "Edit(~/**)"):
    ca(f"QUA-RONG bắt {r}", kq.qua_rong(r))
for r in ("Bash(git push)", "Bash(gh pr view *)", "Read", "Edit(docs/**)", "WebSearch"):
    ca(f"QUA-RONG không bắt {r}", not kq.qua_rong(r))
ca("QUA-RONG chỉ xét allow (deny rộng là hợp lệ)", [m for m, k, _ in kq.kiem_perm({"allow": [], "deny": ["Bash(*)"]})] == [])
p3 = {"allow": ["Bash", "Bash(ls)"]}
kq.sua_perm(p3)
ca("sua_perm gỡ allow QUA-RONG", p3["allow"] == ["Bash(ls)"])

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "settings.json")
    json.dump({"env": {"X": "1"}, "permissions": perm}, open(p, "w"))
    r = subprocess.run([sys.executable, TOOL, "--tep", p], capture_output=True, text=True)
    ca("chế độ kiểm thoát 1 khi có lỗi", r.returncode == 1)
    r = subprocess.run([sys.executable, TOOL, "--tep", p, "--sua"], capture_output=True, text=True)
    sau = json.load(open(p))
    ca("--sua thoát 0", r.returncode == 0)
    ca("--sua gỡ sai khuôn + trùng + chết", sau["permissions"]["allow"] == ["Bash(ls)", "Bash(cat *)"])
    ca("--sua giữ deny và ask", sau["permissions"]["deny"] == ["Bash(rm *)"] and sau["permissions"]["ask"] == ["Bash(cat *)"])
    ca("--sua giữ khoá khác (env)", sau.get("env") == {"X": "1"})
    ca("--sua tạo bản sao lưu", len(glob.glob(p + ".bak-*")) == 1)
    r = subprocess.run([sys.executable, TOOL, "--tep", p], capture_output=True, text=True)
    ca("sau sửa chỉ còn MO-HO (để người quyết)", "MO-HO" in r.stdout and "SAI-KHUON" not in r.stdout)
    r = subprocess.run([sys.executable, TOOL, "--quy-tac", A], capture_output=True, text=True)
    ca("--quy-tac báo sai khuôn", r.returncode == 1)
    r = subprocess.run([sys.executable, TOOL, "--quy-tac", f"Bash({A} gh pr list *)"], capture_output=True, text=True)
    ca("--quy-tac báo đúng", r.returncode == 0)
    r = subprocess.run([sys.executable, TOOL, "--quy-tac", "Bash(*)"], capture_output=True, text=True)
    ca("--quy-tac báo QUA-RONG", r.returncode == 1 and "QUA-RONG" in r.stdout)
    q = os.path.join(d, "hong.json")
    open(q, "w").write("{hỏng")
    r = subprocess.run([sys.executable, TOOL, "--tep", q], capture_output=True, text=True)
    ca("JSON hỏng ⇒ báo, thoát 1", r.returncode == 1 and "KHÔNG ĐỌC ĐƯỢC" in r.stdout)

print(f"{'ĐẠT' if fail == 0 else 'TRƯỢT'}: {fail} ca trượt")
sys.exit(1 if fail else 0)
