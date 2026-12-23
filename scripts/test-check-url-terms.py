#!/usr/bin/env python3
"""Kiểm thử check-url-terms.py."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
dat = hong = 0


def ca(ten, ma, mau, tep, *doi):
    global dat, hong
    with tempfile.TemporaryDirectory() as d:
        for t, nd in tep.items():
            p = Path(d, t)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(nd if isinstance(nd, bytes) else nd.encode())
        r = subprocess.run([sys.executable, "-I", str(GOC / "scripts/check-url-terms.py"), *doi], cwd=d, capture_output=True, text=True)
    ra = r.stdout + r.stderr
    if r.returncode == ma and mau in ra:
        dat += 1
    else:
        hong += 1
        print(f"HỎNG {ten}: mã {r.returncode} (cần {ma})\n{ra}")


T = ["--trang", "p"]
ca("trang chuẩn", 0, "5 trang", {"p/index.astro": "", "p/404.astro": "", "p/docs/[page].astro": "", "p/sitemap.xml.ts": "",
                                "p/security/architecture.astro": "", "p/_parts/Tai_Ve.astro": ""}, *T)
ca("tên cũ", 1, "dùng 'download'", {"p/tai-ve.astro": ""}, *T)
ca("tên cũ ở thư mục", 1, "dùng 'docs'", {"p/huong-dan/index.astro": ""}, *T)
ca("tên cũ lồng", 1, "dùng 'architecture'", {"p/security/kien-truc.astro": ""}, *T)
ca("chữ hoa", 1, "kebab-case", {"p/Download.astro": ""}, *T)
ca("gạch dưới giữa", 1, "kebab-case", {"p/code_signing.astro": ""}, *T)
ca("bỏ qua", 0, "1 trang", {"p/tai-ve.astro": "", "p/index.astro": ""}, *T, "--bo-qua", "*tai-ve*")
ca("thư mục rỗng không báo đạt", 2, "không thấy trang", {"p/x.txt": ""}, *T)
ca("thiếu thư mục", 2, "không có thư mục", {}, *T)
ca("không đối số", 2, "cần --trang", {})
C = ["--chuoi", "vi.arb"]
ca("nhãn đúng", 0, "0 vi phạm", {"vi.arb": '{"cancel": "Huỷ", "x": "Hủy kết nối đang chạy"}'}, *C)
ca("nhãn cấm", 1, "dùng 'Huỷ'", {"vi.arb": '{"cancel": "Hủy"}'}, *C)
ca("nhãn cấm dạng tách dấu", 1, "dùng 'Xoá'", {"vi.arb": '{"d": "Xo\u0301a"}'}, *C)
ca("OK không phân biệt hoa", 1, "dùng 'Xác nhận'", {"vi.arb": '{"c": "ok"}'}, *C)
ca("khoá không phải nhãn", 0, "0 vi phạm", {"vi.arb": '{"download": "Tải về", "OK" : "Xác nhận"}'}, *C)
ca("resx", 1, "dùng 'Cài đặt'", {"vi.resx": "<value>Thiết lập</value>"}, "--chuoi", "vi.resx")
ca("utf-16", 1, "dùng 'Cài đặt'", {"vi.rc": '"Thiết lập"'.encode("utf-16")}, "--chuoi", "vi.rc")
ca("thiếu tệp", 2, "không có tệp", {}, *C)

bang = json.loads((GOC / "templates/ui-terms.vi.json").read_text())["terms"]
nhan = {t["label"].casefold() for t in bang.values()}
cam = [s.casefold() for t in bang.values() for s in t["avoid"]]
if len(nhan) == len(bang) and not nhan & set(cam):
    dat += 1
else:
    hong += 1
    print("HỎNG bảng thuật ngữ: nhãn trùng nhau hoặc nhãn chuẩn nằm trong danh sách cấm")
print(f"Kết quả: {dat} đạt, {hong} hỏng")
sys.exit(1 if hong else 0)
