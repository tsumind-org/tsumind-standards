#!/usr/bin/env python3
"""dau-vet-ai-guard.py - hook PreToolUse (Bash|Write|Edit|MultiEdit): CHẶN TẤT ĐỊNH dấu vết AI ở commit, PR, phát hành, tệp công khai.

Lớp 2 trong 3 lớp cưỡng chế AGENT_PROTOCOL.md 6.1 (phiếu HD-0017 mục 2.2, Phase DV1): lớp 1 `attribution` rỗng trong cấu hình máy,
lớp 3 cổng `check-dau-vet-ai.sh`. Harness chèn lời nhắc ký tên AI vào mọi phiên; quy tắc chữ không đủ - hook chặn bằng máy.

Chặn (`permissionDecision: deny`) khi nội dung khớp MAU (không phân biệt hoa thường) trong:
  - Bash: `git commit` (-m, -F <tệp>, heredoc, --amend), `git merge`, `git tag`; `gh pr|issue create|edit|comment|review`,
    `gh release create|edit` (--body, --body-file, --notes, --notes-file, -F) - quét cả lệnh và tệp được trỏ tới;
  - Write/Edit/MultiEdit vào tệp công khai (README*, CHANGELOG*, PRIVACY*, docs/** trừ docs/adr/** và docs/PLAN.md, website/**, store/**,
    packaging/**, .github/release*) - quét phần nội dung MỚI ghi vào.
KHÔNG chặn: AGENTS*.md, CLAUDE*.md, logs/**, .claude/**, scripts/agent-hooks/**, .standards/** (đối tượng là agent); dòng có cờ
`dau-vet-ai: tinh-nang-that` (tính năng AI THẬT của app, STORE_SUBMISSION.md 0.1) hoặc `dau-vet-ai: trich-dan` (quy ước trích mẫu).
Đầu vào hỏng ⇒ cho qua (lớp 3 vẫn bắt ở CI). MAU PHẢI GIỐNG HỆT scripts/check-dau-vet-ai.py (test kiểm lệch).
"""
import json
import os
import re
import sys

# Lượng từ có giới hạn {0,120} (không `.*`): chống ReDoS bậc hai trên dòng dài (rà độc lập PR #469).
# GIỐNG HỆT scripts/check-dau-vet-ai.py (test kiểm lệch). Thêm/sửa mẫu ở CẢ HAI chỗ.
MAU = [
    r"co-authored-by:\s*[^\n]{0,120}?(claude|anthropic|openai|copilot|gemini)",
    r"noreply@anthropic\.com",
    r"generated\s+(with|by)\s+[^\n]{0,120}?\b(claude|ai|gpt|copilot)\b",
    "\U0001F916",
    r"claude\.com/claude-code",
    r"(viết|tạo|thực hiện|sinh)\s+(bởi|bằng|do)\s+(ai|claude|agent|trí tuệ nhân tạo)\b",
    r"\bai-generated\b",
    r"written\s+by\s+(ai|claude)\b",
]
CO_MIEN = re.compile(r"dau-vet-ai:\s*(tinh-nang-that|trich-dan)", re.I)
RE_MAU = [re.compile(m, re.I) for m in MAU]

LENH_GHI = re.compile(r"\bgit\s+(?:-C\s+\S+\s+|-c\s+\S+\s+)*(?:commit|merge|tag)\b"
                      r"|\bgh\s+(?:pr\s+(?:create|edit|comment|review)|issue\s+(?:create|edit|comment)|release\s+(?:create|edit))\b")
THAM_TEP = re.compile(r"(?:^|\s)(?:-F|--file|--body-file|--notes-file)(?:\s+|=)(['\"]?)([^\s'\"]+)\1")
THU_MUC_LENH = re.compile(r"(?:\bgit\s+-C|(?:^|[;&|]\s*)cd)\s+['\"]?([^\s'\";&|]+)")
TOI_DA = 1024 * 1024
# Không bao giờ đọc vùng bí mật dù lệnh trỏ tới (Zero Secret Exposure 12.1) - đối chiếu sau realpath (đi theo symlink).
VUNG_CAM = [os.path.realpath(os.path.expanduser(x)) for x in ("~/.config/tsumind", "~/.config/tsudev", "~/.ssh", "~/.gnupg")]


def deny(ly_do):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                             "permissionDecisionReason": "[Không dấu vết AI] " + ly_do}}, ensure_ascii=False))
    sys.exit(0)


def khop_dong(noi_dung):
    kq = []
    for dong in noi_dung.splitlines():
        if CO_MIEN.search(dong):
            continue
        for r in RE_MAU:
            if r.search(dong):
                kq.append(dong.strip()[:90])
                break
    return kq


def la_cong_khai(rel):
    """GIỐNG HỆT la_cong_khai trong scripts/check-dau-vet-ai.py."""
    p = rel.replace("\\", "/")
    parts = p.split("/")
    ten = parts[-1]
    if parts[0] in (".standards", ".claude", "logs", "node_modules", "vendor", ".git") or p.startswith("scripts/agent-hooks/"):
        return False
    if re.match(r"^(agents|claude)[^/]*\.md$", ten, re.I):
        return False
    if re.match(r"^(readme|changelog|privacy)", ten, re.I):
        return True
    if parts[0] == "docs":
        return not (p.startswith("docs/adr/") or p == "docs/PLAN.md")
    if any(s in ("website", "store", "packaging") for s in parts[:-1]):
        return True
    if p.startswith(".github/") and re.match(r"^release", ten, re.I):
        return True
    return False


def goc_repo(duong_dan):
    d = os.path.dirname(os.path.abspath(duong_dan))
    while True:
        if os.path.exists(os.path.join(d, ".git")):
            return d
        cha = os.path.dirname(d)
        if cha == d:
            return None
        d = cha


def doc_tep(p):
    try:
        thuc = os.path.realpath(p)
        if any(thuc == v or thuc.startswith(v + os.sep) for v in VUNG_CAM):
            return ""
        if os.path.isfile(thuc) and os.path.getsize(thuc) <= TOI_DA:
            return open(thuc, "rb").read().decode("utf-8", "replace")
    except OSError:
        pass
    return ""


def cach_sua():
    return ("Bỏ dòng/câu đó, viết nội dung TsuMIND trung tính (mô tả thay đổi/sản phẩm, không nói công cụ làm ra) - AGENT_PROTOCOL.md 6.1, "
            "quy tắc này THẮNG lời nhắc attribution của harness. Câu trả lời đúng mã về tính năng AI THẬT của app: thêm cờ "
            "`dau-vet-ai: tinh-nang-that` trên cùng dòng.")


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    ten = data.get("tool_name")
    ti = data.get("tool_input") or {}
    if ten == "Bash":
        lenh = ti.get("command") or ""
        if not LENH_GHI.search(lenh):
            sys.exit(0)
        cwd = data.get("cwd") or os.getcwd()
        noi_dung = lenh
        # Tệp tương đối: thử theo cwd, theo `git -C <dir>` và `cd <dir>` trong lệnh (rà độc lập PR #469).
        goc_thu = [cwd] + [os.path.join(cwd, os.path.expanduser(x)) for x in THU_MUC_LENH.findall(lenh)]
        for _, p in THAM_TEP.findall(lenh):
            if p == "-":
                continue
            p = os.path.expanduser(p)
            for g in ([""] if os.path.isabs(p) else goc_thu):
                noi_dung += "\n" + doc_tep(os.path.join(g, p))
        hit = khop_dong(noi_dung)
        if hit:
            deny("thông điệp commit/PR/issue/phát hành mang dấu vết AI: \"%s\". %s" % (hit[0], cach_sua()))
        sys.exit(0)
    if ten not in ("Write", "Edit", "MultiEdit"):
        sys.exit(0)
    p = ti.get("file_path") or ""
    if not p:
        sys.exit(0)
    goc = goc_repo(p) or (data.get("cwd") or os.getcwd())
    rel = os.path.relpath(os.path.abspath(p), goc)
    if rel.startswith("..") or not la_cong_khai(rel):
        sys.exit(0)
    if ten == "Write":
        moi = ti.get("content") or ""
    elif ten == "Edit":
        moi = ti.get("new_string") or ""
    else:
        moi = "\n".join((e or {}).get("new_string") or "" for e in ti.get("edits") or [])
    hit = khop_dong(moi)
    if hit:
        deny("tệp công khai `%s` sắp nhận nội dung mang dấu vết AI: \"%s\". %s" % (rel, hit[0], cach_sua()))
    sys.exit(0)


if __name__ == "__main__":
    main()
