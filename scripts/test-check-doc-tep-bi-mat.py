#!/usr/bin/env python3
"""Kiểm thử check-doc-tep-bi-mat.py (ADR-0058). Chạy: python3 -I scripts/test-check-doc-tep-bi-mat.py"""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import os
import subprocess
import tempfile

CONG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-doc-tep-bi-mat.py")
sai = []
D = "~/.config/tsumind/"


def ca(ten, tep, mong, chua=""):
    with tempfile.TemporaryDirectory() as g:
        subprocess.run(["git", "init", "-q", g], check=True)
        for p, nd in tep.items():
            os.makedirs(os.path.dirname(os.path.join(g, p)) or g, exist_ok=True)
            with open(os.path.join(g, p), "w", encoding="utf-8") as f:
                f.write(nd)
        subprocess.run(["git", "-C", g, "add", "-A"], check=True)
        r = subprocess.run([sys.executable, "-I", CONG, "--root", g, "--hom-nay", "2026-12-26"], capture_output=True, text=True)
    dat = r.returncode == mong and chua in r.stdout
    print(("đạt  " if dat else "SAI  ") + ten)
    if not dat:
        sai.append(f"{ten}: mã {r.returncode}, {r.stdout}{r.stderr}")


SH = f"set -a; . {D}cloudflare-tsumind-pages.env; set +a\n"
ca("repo sạch dùng tsu-kv", {"a.sh": "tsu-kv chay cloudflare-tsumind-pages -- npx wrangler pages deploy dist\n"}, 0)
ca("source tệp token", {"a.sh": SH}, 1, "a.sh:1: cloudflare-tsumind-pages.env")
ca("tên có biến và $HOME", {"a.sh": '. "$HOME/.config/tsumind/${TK}-pages.env"\n'}, 1)
ca("đường dẫn cũ tsudev", {"a.py": 'P = "~/.config/tsudev/x.env"\n'}, 1)
ca("path.join trong JS", {"a.mjs": 'const p = join(homedir(), ".config", "tsumind", "vercel.env");\n'}, 1, "vercel.env")
ca("workflow", {".github/workflows/x.yml": f"run: . {D}x.env\n"}, 1)
ca("package.json", {"package.json": '{"scripts":{"d":". ~/.config/tsumind/x.env && deploy"}}\n'}, 1)
ca("chìa mở kho là ngoại lệ", {"a.sh": f"test -f {D}bws-may-agent-doc.env\n"}, 0)
ca("dòng chú thích", {"a.sh": "# cũ: " + SH, "b.mjs": "// " + SH}, 0)
ca("tài liệu không quét", {"README.md": SH}, 0)
ca("bản sao bộ quy ước không quét", {".standards/scripts/a.sh": SH}, 0)
ca("Path / trong Python", {"a.py": 'P = Path.home() / ".config" / "tsumind" / "x.env"\n'}, 1, "x.env")
ca("join hai phần", {"a.py": 'P = os.path.join(H, ".config/tsumind", "x.env")\n'}, 1)
ca("XDG_CONFIG_HOME", {"a.sh": '. "${XDG_CONFIG_HOME:-$HOME/.config}/tsumind/x.env"\n'}, 1)
ca("biến thư mục", {"a.sh": 'D="$HOME/.config/tsumind"\n. "$D/x.env"\n'}, 1, "a.sh:2: x.env")
ca("nhánh case *)", {"a.sh": f"case $1 in\n  *) . {D}x.env ;;\nesac\n"}, 1)
ca("script không đuôi", {"scripts/deploy": "#!/bin/sh\n" + SH, "GHICHU": SH}, 1, "scripts/deploy:2")
ca("tệp mẫu .example", {"a.sh": f"cp {D}x.env.example y\n"}, 0)
ca("dòng chỉ in hướng dẫn", {"a.sh": f'echo "Xem {D}x.env" >&2\n'}, 0)
ca("echo rồi đọc vẫn bắt", {"a.sh": f'echo "a"; . {D}x.env\n', "b.sh": f'echo "$(cat {D}x.env)"\n'}, 1, "b.sh:1")
ca("chú thích cuối dòng", {"a.sh": f"deploy  # trước đây: {D}x.env\n"}, 0)
ca("so-sanh bằng tsu-kv", {"a.sh": f"tsu-kv so-sanh x {D}x.env\n"}, 0)
ca("so-sanh rồi đọc vẫn bắt", {"a.sh": f"tsu-kv chay x -- y; . {D}x.env\n"}, 1)
ca("nap rồi đọc tệp vẫn bắt", {"a.sh": f"tsu-kv nap x && . {D}x.env\n", "b.sh": f"tsu-kv nap x; set -a; . {D}x.env; set +a\n"}, 1, "b.sh:1")
ca("dòng rất dài không làm treo", {"a.sh": "a=" * 200000 + "\n" + (".config/tsumind/" * 20000) + "\n"}, 0)
ca("miễn theo dòng", {"a.py": f'T = "{D}x.env"  # TEP-TOKEN-NGOAI-LE: chỉ in trong lời hướng dẫn\n'}, 0)
M = ".standards-tep-bi-mat-bo-qua"
ca("miễn trừ còn hạn", {"a.sh": SH, M: "a.sh | chờ kho có bó này | 2027-01-31\n"}, 0, "miễn trừ 1")
ca("miễn trừ chỉ cho đúng tệp", {"a.sh": SH, "b.sh": SH, M: "a.sh | chờ kho có bó này | 2027-01-31\n"}, 1, "b.sh:1")
ca("miễn trừ hết hạn", {"a.sh": SH, M: "a.sh | chờ kho có bó này | 2026-12-25\n"}, 1, "hết hạn")
ca("miễn trừ quá 90 ngày", {"a.sh": SH, M: "a.sh | chờ kho có bó này | 2027-12-25\n"}, 1, "quá 90 ngày")
ca("miễn trừ thiếu lý do", {"a.sh": SH, M: "a.sh | - | 2027-01-31\n"}, 1, "thiếu lý do")
ca("khoá ký miễn trừ không hạn", {"a.sh": SH, M: "a.sh | khoa-ky: mật khẩu keystore Android | khong-han\n"}, 0)
ca("không phải khoá ký thì phải có hạn", {"a.sh": SH, M: "a.sh | chờ kho có bó này | khong-han\n"}, 1, "chỉ dành cho khoá ký")
ca("khoa-ky: bỏ trống lý do", {"a.sh": SH, M: "a.sh | khoa-ky:     | khong-han\n"}, 1, "thiếu lý do")
ca("miễn trừ sai khuôn", {"a.sh": SH, M: "a.sh\n"}, 1, "phải là")
print("SAI:" if sai else "Mọi ca đạt", *sai, sep="\n" if sai else "")
sys.exit(bool(sai))
