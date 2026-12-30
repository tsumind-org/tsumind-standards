#!/usr/bin/env python3
"""Kiểm thử check-do-tre-phat-hanh.py, thay hàm đọc GitHub bằng dữ liệu giả (không gọi mạng)."""
import base64
import datetime as dt
import importlib.util
import json
import os
import re
import sys

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-do-tre-phat-hanh.py")
sp = importlib.util.spec_from_file_location("tre", p)
tre = importlib.util.module_from_spec(sp)
sp.loader.exec_module(tre)
BAY = 1800000000.0
DAT = HONG = 0


def cm(gio, m, cha=(), sha=None):
    cm.n += 1
    t = dt.datetime.fromtimestamp(BAY - gio * 3600, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {"sha": sha or "%040x" % cm.n, "parents": [{"sha": x} for x in cha], "commit": {"message": m, "committer": {"date": t}}}


cm.n = 0


def noi(*cs):
    """Nối các commit thành một đường thẳng, cũ trước."""
    for a, b in zip(cs, cs[1:]):
        b["parents"] = [{"sha": a["sha"]}]
    return list(cs)


def thu(ten, ma, mau, cs=(), rel=True, tep=("a-setup.exe",), pre=(), ai=None, hong="", tong=None, sau=0, khong="", cham=None):
    global DAT, HONG
    cs = list(cs)

    def doc(u):
        if hong and hong in u:
            raise tre.ChuaRo("GitHub trả lỗi")
        if u.endswith("/releases/latest"):
            return {"tag_name": "v1", "assets": [{"name": x} for x in tep]} if rel else None
        if "/releases?" in u:
            return list(pre)
        if "/compare/" in u:
            t = int(u.rsplit("page=", 1)[1])
            return {"total_commits": len(cs) if tong is None else tong, "behind_by": sau, "commits": cs[(t - 1) * 100:t * 100]}
        if "/commits/" in u:
            t = (cham or {}).get(u.rsplit("/", 1)[1])
            return None if t is None else {"files": [x if isinstance(x, dict) else {"filename": x} for x in t]}
        if "app-integrity" in u:
            return None if ai is None else {"content": base64.b64encode(json.dumps(ai).encode()).decode()}
        return {"default_branch": "main"}

    tre.doc = doc
    try:
        m, cau = tre.kiem("org/gia", BAY, 7, 24)
    except tre.ChuaRo as e:
        m, cau = 1, "CHƯA KẾT LUẬN - %s" % e
    if m == ma and re.search(mau, cau, re.S) and not (khong and re.search(khong, cau)):
        DAT += 1
        print("  ĐẠT  ", ten)
    else:
        HONG += 1
        print("  TRƯỢT %s (mã %s, cần %s): %s" % (ten, m, ma, cau))


BANG = "chờ khoá updater của chủ dự án"
thu("chưa có Release", 0, "chưa có Release", rel=False)
thu("Release không có tệp cài (thư viện, bộ quy ước)", 0, "không áp dụng", [cm(900, "feat: x")], tep=("SHA256SUMS.txt",))
thu("chỉ có Pre-release thì vẫn đo", 4, "Pre-release", [cm(900, "feat: x")], rel=False, pre=[{"tag_name": "b1", "assets": [{"name": "a.apk"}]}])
thu("bản nháp không tính là Release", 0, "chưa có Release", rel=False, pre=[{"tag_name": "b1", "draft": True}])
thu("không có commit mới", 0, "ĐẠT")
thu("6 ngày thì trong trần", 0, "ĐẠT.*1 người dùng", [cm(150, "fix: A")])
thu("tính theo thay đổi cũ nhất", 4, "2 thay đổi.*cũ nhất 8 ngày.*lỗi A", noi(cm(200, "fix: lỗi A"), cm(2, "feat(ui): nút")))
for m in ("docs: x", "chore: y", "feat(website): z", "fix(ci): t", "fix(ios): u", "chore(deps-dev): v", "build(deps): bump the actions group", "Merge branch x",
          "chore(deps): Bump astro in /website", "build(deps): nâng filelock vá CVE-2026-1 ở phụ thuộc phát triển", "docs: ghi CVE-2026-1", "ci: vá CVE-2026-2",
          "chore(state): ghi CVE-2026-1 đã xử lý", "fix(deps): vá CVE-2026-1 của website", "chore(deps): bump softprops/action-gh-release from 1 to 2",
          "chore(deps): bump gitleaks/gitleaks-action from 1 to 2", "fix(website): a\n\n* fix(security): b"):
    thu("không nằm trong tệp cài: " + m, 0, " 0 người dùng", [cm(900, m)], khong="không theo khuôn")
for m in ("chore(rust): nâng x\n\nRUSTSEC-2026-1", "refactor(auth): y CVE-2026-1", "chore(deps-rust): z CVE-2026-1", "fix(build): t CVE-2026-1", "sec(auth): u",
          "Bump openssl from 1 to 2 (GHSA-aaaa)", "chore(standards): v\n\n* fix(security): serde GHSA-bbbb", "fix(security): w", "fix: vá lỗ hổng", "Merge pull request #1\n\nCVE-2026-9",
          "chore(deps): nâng serde CVE-2026-3 và phụ thuộc phát triển", "chore(standards): v\n\n* fix(security): vá serde_json", "chore(security): x",
          "fix(deps): vá rustls RUSTSEC-2026-1, css-what in /website", "fix(app): va lo hong", "refactor(bao-mat): x"):
    thu("vá bảo mật quá 24 giờ: " + m.replace("\n", " "), 4, "1 bản vá bảo mật.*30 giờ", [cm(30, m)])
thu("vá bảo mật trong 24 giờ", 0, "ĐẠT", [cm(20, "fix: vá lỗ hổng")])
for m in ("feat(ui): thêm trang bảo mật", "feat: đổi tên miền\n\nsửa security.txt", "fix(app): đọc khoá theo SECURITY_BASELINE", "fix(app): sửa SECURITY.md"):
    thu("chữ bảo mật không phải bản vá: " + m.replace("\n", " "), 0, "ĐẠT", [cm(30, m)])
for m in ("Fix: A", "fix (app): A", 'Revert "feat: x"', "feat!: A", "fix(web): A", "Bump thiserror from 1 to 2", "hotfix: A", "feature: A", "deps(pub): freezed 4.0.1"):
    thu("khuôn viết lệch vẫn tính: " + m, 4, "1 thay đổi", [cm(200, m)])
for m in ("sửa linh tinh", "ui: sửa nút", "wip(deps): x"):
    thu("không theo khuôn thì nêu ra: " + m, 0, "1 commit không theo khuôn", [cm(900, m)])
thu("Release mới thiếu tệp cài mà bản trước có", 1, "tải lên hỏng", [cm(900, "feat: x")], tep=(), pre=[{"tag_name": "v0", "assets": [{"name": "a.exe"}]}])
a, b = cm(900, "chore: gốc"), cm(1, "x")
nhanh = cm(800, "fix: viết lâu rồi mới gộp", [a["sha"]])
thu("tuổi tính từ lúc gộp nhánh", 0, "ĐẠT.*1 người dùng", [a, nhanh, cm(5, "Merge pull request #2", [a["sha"], nhanh["sha"]])])
thu("đọc cả trang sau", 4, "trang hai", noi(*[cm(300, "docs: x") for _ in range(100)], cm(200, "fix: trang hai")))
thu("đọc thiếu commit thì không báo ĐẠT", 1, "0/300", [], tong=300)
thu("thẻ nằm ngoài nhánh mặc định thì nói rõ", 0, "không nằm trên nhánh", [cm(2, "fix: A")], sau=3)
cu = [cm(200, "fix: A")]
thu("đóng băng còn hạn", 0, "ĐANG ĐÓNG BĂNG tới 2027-02-01", cu, ai={"release_freeze": {"reason": BANG, "until": "2027-02-01"}}, khong="BẢO MẬT")
thu("đóng băng mà có bản vá bảo mật thì phải nhắc", 0, "BẢN VÁ BẢO MẬT", [cm(200, "fix(security): A")], ai={"release_freeze": {"reason": BANG, "until": "2027-02-01"}})
thu("đóng băng hết hạn", 4, "hết hạn 2027-01-10", cu, ai={"release_freeze": {"reason": BANG, "until": "2027-01-10"}})
thu("đóng băng quá 90 ngày", 4, "quá 90 ngày", cu, ai={"release_freeze": {"reason": BANG, "until": "2028-01-10"}})
thu("đóng băng sai khuôn", 4, "sai khuôn", cu, ai={"release_freeze": True})
thu("app-integrity.json không có release_freeze", 4, "QUÁ TRẦN", cu, ai={"product": "x"})
BM = "chore(security): khai ngoại lệ"
for ten, m, tep in (("vá bảo mật", BM, (".tsuguard.toml", "allowlist-legacy.txt", "logs/RA_QUET.md")),
                    ("người dùng thấy", "fix: A", ("docs/a.md", ".github/dependabot.yml", "tests/a.py", ".standards/VERSION"))):
    c = cm(200, m)
    thu("chỉ chạm tệp ngoài sản phẩm thì không tính: " + ten, 0, "ĐẠT.* 0 người dùng.*bỏ 1 commit", [c], cham={c["sha"]: tep})
for ten, tep in (("có src/", ("logs/a.md", "src/a.rs")), ("dời từ src/ sang docs/", ({"filename": "docs/a.md", "previous_filename": "src/a.md"},)),
                 ("danh sách rỗng", ()), ("danh sách có thể bị cắt", tuple("logs/%d" % i for i in range(300))), ("không đọc được", None),
                 ("tên chỉ giống thư mục ngoài", ("docs.rs",)), ("thư mục cùng tên nằm sâu trong mã", ("src/logs/a.rs",)), ("dữ liệu lạ", ({"x": 1},)),
                 ("workflow phát hành ghim bộ công cụ build", ("logs/a.md", ".github/workflows/release.yml")), ("action dựng bản", (".github/actions/build/action.yml",)),
                 ("tệp ngoại lệ có đuôi khác", ("allowlist-a.txt.rs",)), ("tên có xuống dòng", ("allowlist-a.txt\n",))):
    c = cm(30, BM)
    thu("vẫn tính vá bảo mật: " + ten, 4, "1 bản vá bảo mật", [c], cham={c["sha"]: tep}, khong="bỏ")
c = cm(30, BM)
thu("API lỗi khi đọc danh sách tệp thì vẫn tính", 4, "1 bản vá bảo mật", [c], hong="/commits/", cham={c["sha"]: ("logs/a",)})
a, b = noi(cm(60, BM), cm(30, "fix(security): vá thật"))
thu("bỏ commit ngoài sản phẩm nhưng giữ bản vá thật", 4, "bỏ 1 commit.*1 bản vá bảo mật.*30 giờ.*vá thật", [a, b], cham={a["sha"]: ("logs/a",), b["sha"]: ("src/a.rs",)})
nhieu = noi(*[cm(100 - i, BM) for i in range(41)])
thu("chỉ đọc tệp của 40 commit cũ nhất, commit thứ 41 vẫn tính", 4, "bỏ 40 commit.*1 bản vá bảo mật.*cũ nhất 60 giờ", nhieu, cham={x["sha"]: ("logs/a",) for x in nhieu})
for h, t in (("app-integrity", cu), ("/compare/", ()), ("/releases/latest", ()), ("/releases?", ())):
    thu("API lỗi ở %s thì không báo ĐẠT" % h, 1, "CHƯA KẾT LUẬN", t, hong=h, rel=h != "/releases?")
print("Kết quả: %d đạt, %d hỏng" % (DAT, HONG))
sys.exit(1 if HONG else 0)
