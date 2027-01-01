#!/usr/bin/env python3
"""Kiểm thử nang-phien-ban.py trên repo git tạm (không gọi mạng)."""
import json
import os
import pathlib
import subprocess
import sys
import tempfile

SCRIPT = pathlib.Path(__file__).resolve().parent / "nang-phien-ban.py"
DAT = HONG = 0


def xem(ten, dk, them=""):
    global DAT, HONG
    DAT, HONG = DAT + bool(dk), HONG + (not dk)
    print("  %s   %s%s" % ("ĐẠT  " if dk else "TRƯỢT", ten, "" if dk else " | " + them[-300:]))


class Repo:
    def __init__(self, goc, the="v26.12.2301", tep=("pubspec.yaml", "win.rc"), so="26.12.2301"):
        self.d = pathlib.Path(tempfile.mkdtemp(dir=goc))
        self.git("init", "-q", "-b", "main")
        self.ghi("pubspec.yaml", "name: x\nversion: %s+%s\nkhac: 126.12.2301 26.12.23011 26.12.2301.5\n" % (so, "26122301"))
        self.ghi("win.rc", 'FileVersion "%s.0"\r\n' % so)
        self.ghi("CHANGELOG.md", "# Nhật ký\n\n## [Chưa phát hành]\n\n- Sửa A\n\n## [26.12.2301] - 23/12/2026\n\n- Cũ\n")
        self.ghi("app-integrity.json", json.dumps({"version_files": list(tep)}))
        self.commit("chore: mốc")
        self.git("tag", the)

    def git(self, *a):
        moi = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t.invalid", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t.invalid",
                   GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        return subprocess.run(["git", "-C", str(self.d), *a], check=True, capture_output=True, text=True, env=moi).stdout

    def ghi(self, t, s):
        (self.d / t).write_bytes(s.encode())

    def doc(self, t):
        return (self.d / t).read_bytes().decode()

    def commit(self, m):
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", m)

    def chay(self, *a, ngay="2026-12-24"):
        r = subprocess.run([sys.executable, "-I", str(SCRIPT), *a], cwd=self.d, capture_output=True, text=True,
                           env=dict(os.environ, NPB_HOM_NAY=ngay))
        return r.returncode, r.stdout + r.stderr


def main():
    with tempfile.TemporaryDirectory() as goc:
        r = Repo(goc)
        ma, ra = r.chay("--xem")
        xem("không có thay đổi: mã 3", ma == 3, ra)
        r.commit("docs: chỉ tài liệu")
        r.commit("fix(ci): sửa workflow")
        ma, ra = r.chay("--ghi")
        xem("chỉ docs/ci: mã 3, không sửa tệp", ma == 3 and not r.git("status", "--porcelain"), ra)
        r.commit("fix(app): sửa lỗi")
        ma, ra = r.chay("--xem")
        xem("ngày mới: NN = 01", ma == 0 and "-> 26.12.2401" in ra, ra)
        xem("--xem không sửa tệp", not r.git("status", "--porcelain"))
        t = Repo(goc, tep=("pubspec.yaml", "win.rc", "g.kts"))
        t.ghi("win.rc", 'FILEVERSION 26,12,2301,0\r\nPRODUCTVERSION 26, 12, 2301, 0\r\nKHAC 126,12,2301 26,12,23011\r\nVALUE "26.12.2301.0"\r\n')
        t.ghi("g.kts", 'versionName = "26.12.2301"\nversionCode = 2612230100\n')
        t.commit("fix(app): sửa lỗi")
        ma, ra = t.chay("--ghi")
        xem(".rc dạng dấu phẩy: đổi, không khớp giữa số khác", t.doc("win.rc") ==
            'FILEVERSION 26,12,2401,0\r\nPRODUCTVERSION 26, 12, 2401, 0\r\nKHAC 126,12,2301 26,12,23011\r\nVALUE "26.12.2401.0"\r\n', repr(t.doc("win.rc")) + ra)
        xem("versionCode không theo ngày: giữ và báo", ma == 0 and "versionCode 2612230100" in ra and "2612230100" in t.doc("g.kts"), ra)
        ma, ra = r.chay("--xem", ngay="2026-12-23")
        xem("cùng ngày: NN + 1", ma == 0 and "-> 26.12.2302" in ra, ra)
        t = Repo(goc)
        t.commit("fix(app): sửa lỗi")
        t.git("tag", "v26.12.2401-beta.1")
        t.git("tag", "v26.12.2402-rc.2")
        ma, ra = t.chay("--xem")
        xem("không dùng lại số của bản thử cùng ngày", ma == 0 and "26.12.2301 -> 26.12.2403" in ra, ra)
        ma, ra = r.chay("--xem", ngay="2027-01-05")
        xem("đổi năm, tháng một chữ số, ngày hai chữ số", ma == 0 and "-> 27.1.0501 " in ra, ra)
        ma, ra = r.chay("--xem", ngay="2026-12-01")
        xem("đồng hồ lùi: dừng", ma == 1 and "đồng hồ" in ra, ra)

        ma, ra = r.chay("--ghi")
        s = r.doc("pubspec.yaml")
        xem("nâng cả số bản và số build", ma == 0 and "version: 26.12.2401+26122401\n" in s, s)
        xem("không đụng số giống một phần", "khac: 126.12.2301 26.12.23011 26.12.2301.5" in s, s)
        xem("FileVersion bốn phần, giữ CRLF", r.doc("win.rc") == 'FileVersion "26.12.2401.0"\r\n', repr(r.doc("win.rc")))
        c = r.doc("CHANGELOG.md")
        xem("CHANGELOG: mục chờ thành bản kế, bản cũ giữ nguyên",
            "## [Chưa phát hành]\n\n## [26.12.2401] - 24/12/2026\n\n- Sửa A\n\n## [26.12.2301]" in c, c)
        ma, ra = r.chay("--ghi")
        xem("cây chưa sạch: từ chối ghi", ma == 1 and "chưa sạch" in ra, ra)

        r = Repo(goc, tep=("pubspec.yaml", "win.rc", "la.txt"))
        r.commit("feat: thêm")
        ma, ra = r.chay("--ghi")
        xem("thiếu tệp khai: dừng, không sửa nửa chừng", ma == 1 and not r.git("status", "--porcelain"), ra)
        r = Repo(goc, tep=("pubspec.yaml", "win.rc"), so="26.12.2201")
        r.commit("feat: thêm")
        ma, ra = r.chay("--ghi")
        xem("tệp lệch thẻ: dừng", ma == 1 and "không chứa bản hiện tại" in ra and not r.git("status", "--porcelain"), ra)
        r = Repo(goc, tep=("../ngoai.txt",))
        r.commit("feat: thêm")
        ma, ra = r.chay("--ghi")
        xem("đường dẫn ra ngoài repo: dừng", ma == 1 and "ra ngoài repo" in ra, ra)
        r = Repo(goc, the="v26.13.4001")
        r.commit("feat: thêm")
        ma, ra = r.chay("--xem")
        xem("thẻ sai khuôn: báo chưa có thẻ", ma == 1 and "chưa có thẻ" in ra, ra)
        r = Repo(goc)
        r.git("tag", "v26.12.9")
        r.commit("chore(deps): vá CVE-2026-1 của x")
        ma, ra = r.chay("--xem")
        xem("thẻ lạ bị bỏ qua, vá CVE được tính", ma == 0 and "26.12.2301 -> " in ra, ra)
        r = Repo(goc, the="v26.12.0901", tep=("Cargo.toml", "a.dart"))
        r.ghi("Cargo.toml", 'version = "26.12.901"\n')
        r.ghi("a.dart", "const v = '26.12.0901';\n")
        r.commit("fix: sửa")
        ma, ra = r.chay("--ghi", ngay="2027-01-05")
        xem("ngày 01-09: Cargo bỏ số 0 đầu, nơi khác giữ bốn chữ số",
            r.doc("Cargo.toml") == 'version = "27.1.501"\n' and r.doc("a.dart") == "const v = '27.1.0501';\n", ra + r.doc("Cargo.toml"))
        r = Repo(goc)
        ma, ra = r.chay("--xem", "--bat-buoc")
        xem("--bat-buoc nâng cả khi không có thay đổi", ma == 0, ra)
        r = Repo(goc)
        r.git("checkout", "-q", "-b", "cu", "HEAD")
        r.commit("fix: ở nhánh khác")
        r.git("tag", "v26.12.2302")
        r.git("checkout", "-q", "main")
        r.commit("fix: ở main")
        ma, ra = r.chay("--xem")
        xem("thẻ mới nhất ở nhánh khác: dừng, không báo hết việc", ma == 1 and "không nằm trên nhánh" in ra, ra)
        r = Repo(goc)
        r.ghi("pubspec.yaml", "version: 26.12.2301-beta.1+7\n")
        r.commit("fix: sửa")
        ma, ra = r.chay("--ghi")
        xem("tệp đang ghi bản thử: dừng", ma == 1 and "bản thử" in ra and not r.git("status", "--porcelain"), ra)
        r = Repo(goc, tep=("pubspec.yaml", "CHANGELOG.md"))
        r.commit("fix: sửa")
        ma, ra = r.chay("--ghi")
        xem("khai CHANGELOG trong version_files: từ chối", ma == 1 and "nhật ký" in ra, ra)
        r = Repo(goc)
        r.ghi("pubspec.yaml", "version: 26.12.2301+57\nbam: ab26122301cd\n")
        r.ghi("CHANGELOG.md", "# Nhật ký\r\n\r\n## [Chưa phát hành]\r\n\r\n- Sửa\r\n")
        r.commit("fix: sửa")
        ma, ra = r.chay("--ghi")
        xem("số build không theo ngày: giữ và báo; chuỗi băm không đổi",
            ma == 0 and "+57" in ra and r.doc("pubspec.yaml") == "version: 26.12.2401+57\nbam: ab26122301cd\n", ra + r.doc("pubspec.yaml"))
        nk = r.doc("CHANGELOG.md")
        for kieu, mong in (("## v26.12.2301 - 23/12/2026", "## v26.12.2401 - 24/12/2026"), ("## [26.12.2301] - 23/12/2026", "## [26.12.2401] - 24/12/2026")):
            m = Repo(goc)
            m.ghi("CHANGELOG.md", "# Nhật ký\r\n\r\n%s\r\n\r\n- Cũ\r\n" % kieu)
            (m.d / "changes").mkdir()
            m.ghi("changes/dell-a.md", "muc: patch\n\n- Việc A\n")
            m.ghi("changes/vp-b.md", "muc: minor\n\n- Việc B\n")
            m.commit("feat: thêm")
            ma, ra = m.chay("--ghi")
            c = m.doc("CHANGELOG.md")
            xem("gom mẩu changes/ theo kiểu tiêu đề `%s`" % kieu[:6],
                ma == 0 and c.startswith("# Nhật ký\r\n\r\n%s\r\n\r\n- Việc A\r\n- Việc B\r\n\r\n%s" % (mong, kieu))
                and not list((m.d / "changes").glob("*.md")) and c.count("\n") == c.count("\r\n"), ra + repr(c))
        m = Repo(goc)
        (m.d / "changes").mkdir()
        m.ghi("changes/a.md", "muc: patch\n\n- Việc A\n")
        m.commit("feat: thêm")
        ma, ra = m.chay("--ghi")
        xem("vừa có mẩu vừa có mục chờ: dừng, không mất dòng nào", ma == 1 and "chuyển nó thành một mẩu" in ra and not m.git("status", "--porcelain"), ra)
        xem("CHANGELOG dùng CRLF: giữ nguyên kiểu xuống dòng", "[26.12.2401]" in nk and nk.count("\n") == nk.count("\r\n"), repr(nk))
        r = Repo(goc, the="v26.12.0901", tep=("app.json",))
        r.ghi("app.json", '{"version": "26.12.901", "hien": "26.12.0901"}\n')
        r.commit("fix: sửa")
        ma, ra = r.chay("--ghi", ngay="2027-01-05")
        xem("tệp SemVer có cả dạng hiển thị: sửa cả hai, đúng dạng", r.doc("app.json") == '{"version": "27.1.501", "hien": "27.1.0501"}\n', ra + r.doc("app.json"))
        r = Repo(goc)
        r.commit("fix: sửa")
        truoc = r.doc("pubspec.yaml")
        os.chmod(r.d / "win.rc", 0o400)
        ma, ra = r.chay("--ghi")
        if os.getuid():  # root ghi được cả tệp chỉ đọc
            xem("ghi hỏng giữa chừng: trả lại mọi tệp", ma == 1 and "Traceback" not in ra and r.doc("pubspec.yaml") == truoc, ra)
    print("Kết quả: %d đạt, %d hỏng" % (DAT, HONG))
    return 1 if HONG else 0


if __name__ == "__main__":
    sys.exit(main())
