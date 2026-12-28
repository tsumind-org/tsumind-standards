#!/usr/bin/env python3
"""Kiểm thử bộ điều phối với API giả (không gọi mạng)."""
import importlib.util
import pathlib
import sys
import tempfile

D = pathlib.Path(__file__).resolve().parent
s = importlib.util.spec_from_file_location("dp", D / "dieu-phoi.py")
dp = importlib.util.module_from_spec(s)
s.loader.exec_module(dp)
hong = 0


def ca(ten, dat):
    global hong
    hong += not dat
    print(("ĐẠT   " if dat else "TRƯỢT ") + ten)


def api_gia(private=True, labels=("self-hosted", "tsu-ci"), su_kien="pull_request", nhanh="x", busy=False, goi=None, fork=False):
    def api(tk, *a, nhap=None):
        if goi is not None:
            goi.append(a)
        p = a[-1] if a[0] != "-X" else a[2]
        if "status=queued" in p:
            return {"workflow_runs": [{"id": 1, "event": su_kien, "head_branch": nhanh}]}
        if "status=in_progress" in p:
            return {"workflow_runs": []}
        if p.endswith("/jobs?per_page=50"):
            return {"jobs": [{"id": 7, "status": "queued", "labels": list(labels)}]}
        if "/runners/" in p:
            return {"busy": busy}
        return {"private": private, "archived": False, "allow_forking": fork}
    return api


with tempfile.TemporaryDirectory() as t:
    dp.DS = pathlib.Path(t, "ds")
    dp.DS.write_text("# chú thích\no/r\ttk\nsai-dong\n", encoding="utf-8")
    ca("đọc danh sách, bỏ chú thích và dòng sai", dp.doc_ds(dp.DS.read_text()) == [("o/r", "tk")])

    def thu(ban=False, **kw):
        giao, cho = [], []
        dp.mot_vong(cho, api_gia(**kw), lambda: ban, lambda *a: giao.append(a[2]) or 9, lambda: 0)
        return giao

    ca("giao job mang nhãn tsu-ci", thu() == [7])
    ca("đang bận thì không giao", thu(ban=True) == [])
    ca("repo công khai không bao giờ được giao", thu(private=False) == [])
    ca("repo cho fork không được giao", thu(fork=True) == [])
    ca("job đòi thêm nhãn lạ bỏ qua", thu(labels=("self-hosted", "tsu-ci", "linux")) == [])
    ca("job nhãn khác bỏ qua", thu(labels=("ubuntu-latest",)) == [])
    ca("lượt release bỏ qua", thu(su_kien="release") == [])
    ca("lượt theo thẻ phiên bản bỏ qua", thu(su_kien="push", nhanh="v26.12.1") == [])
    for busy, mong in ((False, True), (True, False)):
        goi = []
        dp.mot_vong(["o/r", "tk", 9, 0], api_gia(busy=busy, goi=goi), lambda: True, None, lambda: 999)
        ca(f"runner {'bận thì giữ' if busy else 'nằm không quá hạn thì gỡ'}", any("DELETE" in a for a in goi) == mong)

ca("một lần failed không khoá máy", dp.ban("failed", False) is False)
dp._hong = dp.HONG_TOI_DA
ca("failed liên tiếp thì dừng giao", dp.ban("failed", False) is True)
ca("chạy lại được thì không còn chặn", dp.ban("inactive", False) is False)
ca("còn cấu hình trong hàng chờ là bận", dp.ban("inactive", True) is True)

print("ĐẠT hết" if not hong else f"{hong} ca TRƯỢT")
sys.exit(bool(hong))
