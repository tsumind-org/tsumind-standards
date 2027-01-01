#!/usr/bin/env python3
"""Kiểm thử tsu-phieu.py (ADR-0017). Chạy: python3 -I scripts/test-tsu-phieu.py. Thoát 0 khi mọi ca đạt."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path

TOOL = Path(__file__).resolve().parent / "tsu-phieu.py"
GATE = Path(__file__).resolve().parent / "check-phieu.sh"
OK = 0
FAIL = 0


def ca(ten: str, dieu_kien: bool, chi_tiet: str = "") -> None:
    global OK, FAIL
    if dieu_kien:
        OK += 1
    else:
        FAIL += 1
        print(f"TRƯỢT: {ten}\n{chi_tiet}", file=sys.stderr)


def run(env: dict, *args: str, cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", str(TOOL), *args], capture_output=True, text=True, env=env, cwd=cwd)


def git(root: Path, *a: str, env: dict | None = None) -> None:
    subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True, env=env)


def repo_moi(base: Path, ten: str) -> Path:
    r = base / ten
    (r / "logs" / "handover").mkdir(parents=True)
    git(r, "init", "-q", "-b", "main")
    git(r, "config", "user.email", "test@example.invalid")
    git(r, "config", "user.name", "test")
    git(r, "config", "commit.gpgsign", "false")
    return r


def phieu(r: Path, ten: str, ma: str | None, tt: str = "MỞ", them: str = "") -> Path:
    f = r / "logs" / "handover" / ten
    dong_ma = f"- **Mã phiếu**: {ma}\n" if ma else ""
    f.write_text(f"# PHIẾU - thử\n\n{dong_ma}- **Trạng thái**: {tt}\n\n{them}\n", encoding="utf-8")
    return f


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        env = dict(os.environ, TSU_SO_PHIEU=str(base / "so" / "so-phieu.tsv"), TSU_PHIEU_QUET=str(base / "projects"),
                   GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null", TSU_PHIEU_MAY="")
        env.pop("GITHUB_HEAD_REF", None)
        proj = base / "projects"
        a = repo_moi(proj, "repo-a")
        b = repo_moi(proj, "repo-b")

        # 1. cấp số tuần tự toàn hệ, không reset theo repo
        r1 = run(env, "moi", "KN", "bay-wsl", "--repo", str(a))
        r2 = run(env, "moi", "KN", "ci-cham", "--repo", str(b))
        r3 = run(env, "moi", "LO", "loi-sync", "--repo", str(b))
        ca("moi cấp KN-0001", r1.stdout.splitlines()[:1] == ["KN-0001"], r1.stdout + r1.stderr)
        ca("moi cấp KN-0002 ở repo khác", r2.stdout.splitlines()[:1] == ["KN-0002"], r2.stdout + r2.stderr)
        ca("mỗi LOAI một dãy: LO-0001", r3.stdout.splitlines()[:1] == ["LO-0001"], r3.stdout)
        l2 = r2.stdout.splitlines()[1:2]
        ca("moi in đường dẫn tuyệt đối thuộc repo nhận", bool(l2) and os.path.isabs(l2[0]) and l2[0].startswith(str(b)), r2.stdout)
        ca("sổ quyền 600", oct(os.stat(env["TSU_SO_PHIEU"]).st_mode & 0o777) == "0o600")

        # 1b. XD-0100: mỗi máy một dãy số, hai máy cấp cùng lúc từ cùng một số lớn nhất không trùng
        def may(nhan: str, *lenh: str) -> str:
            em = dict(env, TSU_PHIEU_MAY=nhan, TSU_PROJECTS_MAP=str(base / "ban-do.tsv"), TSU_SO_PHIEU=str(base / "so" / f"{nhan}.tsv"))
            return "".join(run(em, *lenh).stdout.splitlines()[:1])
        (base / "ban-do.tsv").write_text("PRJ-0101\tapp\n")
        for lenh, tien in ((("moi", "RS", "hai-may", "--repo", str(a), "--xem-truoc"), "RS"), (("prj",), "PRJ")):
            ra_may = [may(m, *lenh) for m in ("vp", "dell", "lm", "asus")]
            du = [int(x.rsplit("-", 1)[1]) % 4 if x.startswith(tien) else -1 for x in ra_may]
            ca(f"bốn máy cấp {tien} cùng lúc không trùng", du == [1, 2, 3, 0], str(ra_may))
        day = [may("dell", "moi", "RS", f"lien-tiep-{i}", "--repo", str(a)) for i in range(3)]
        ca("cùng máy cấp liên tiếp: đúng dãy của máy, không lặp", day == ["RS-0002", "RS-0006", "RS-0010"], str(day))
        ca("máy chưa khai nhãn ⇒ cảnh báo", "chưa khai nhãn" in r1.stderr, r1.stderr)

        # 2. đối chiếu đĩa: tệp KN-0040 có sẵn (máy khác cấp) ⇒ số kế là 41
        phieu(a, "20261204_KN-0040_tu-may-khac.md", "KN-0040")
        r = run(env, "moi", "KN", "sau-doi-chieu", "--repo", str(a))
        ca("đối chiếu đĩa trước khi cấp ⇒ KN-0041", r.stdout.startswith("KN-0041"), r.stdout + r.stderr)

        # 3. đồng thời: 12 tiến trình cấp cùng lúc ⇒ 12 số khác nhau
        procs = [subprocess.Popen([sys.executable, "-I", str(TOOL), "moi", "HD", f"dong-thoi-{i}", "--repo", str(a)],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=env) for i in range(12)]
        mas = [p.communicate()[0].splitlines()[0] for p in procs]
        ca("cấp đồng thời 12 tiến trình ⇒ 12 mã khác nhau", len(set(mas)) == 12 and all(m.startswith("HD-") for m in mas),
           repr(mas))
        ca("cấp đồng thời ⇒ dãy liền 1..12", sorted(mas) == [f"HD-{i:04d}" for i in range(1, 13)], repr(sorted(mas)))

        # 4. chủ đề không an toàn bị từ chối
        for cd, ly in [("xoay-cloudflare-token", "tên loại bí mật"), ("Co-Dau", "hoa/dấu"), ("a/../b", "dấu /"),
                       ("x" * 61, "dài"), ("khoa-9f8e7d6c5b4a39281706", "chuỗi ngẫu nhiên"), ("may-10-0-0-1", "IP")]:
            r = run(env, "moi", "XK", cd, "--repo", str(a))
            ca(f"từ chối chủ đề ({ly})", r.returncode == 1 and "LỖI" in r.stderr, r.stdout + r.stderr)
        r = run(env, "moi", "ZZ", "abc", "--repo", str(a))
        ca("từ chối LOAI chưa đăng ký", r.returncode == 1, r.stderr)

        # 5. --tao ghi tệp có dòng Mã phiếu; phiếu con
        r = run(env, "moi", "DP", "quy-uoc-moi", "--repo", str(a), "--con", "repo-b,repo-c", "--tao")
        ma = r.stdout.splitlines()[0]
        tao = list((a / "logs/handover").glob(f"*_{ma}_quy-uoc-moi.md"))
        ca("--tao ghi tệp phiếu", len(tao) == 1 and f"**Mã phiếu**: {ma}" in tao[0].read_text(), r.stdout + r.stderr)
        ra2 = run(env, "moi", "KN", "co-mau", "--repo", str(a), "--tao", "--mau", str(TOOL.parent.parent / "docs/templates/PHIEU_TRAO_DOI.md"))
        tm = list((a / "logs/handover").glob("*_co-mau.md"))
        ca("--tao --mau thay cả dòng Mã phiếu của mẫu", len(tm) == 1 and "<LOAI>" not in tm[0].read_text().split("**Mã phiếu**")[1].splitlines()[0], ra2.stdout + ra2.stderr)
        ca("phiếu con in đường dẫn .repo-b", f"_{ma}.repo-b_quy-uoc-moi.md" in r.stdout, r.stdout)

        # 6. cổng kiem
        rk = run(env, "kiem", "--root", str(a))
        ca("kiem đạt trên repo sạch", rk.returncode == 0, rk.stdout + rk.stderr)
        c = repo_moi(proj, "repo-c")
        phieu(c, "20261205-LO1_kieu-cu-sau-hieu-luc.md", "LO1")
        phieu(c, "20261205_KN-0007_dong-ma-lech.md", "KN-0008")
        phieu(c, "20261205_KN-0009_trung-1.md", "KN-0009")
        phieu(c, "20261206_KN-0009_trung-2.md", "KN-0009")
        phieu(c, "20261205_ZZ-0001_loai-la.md", "ZZ-0001")
        phieu(c, "20261205_HD-0003_thieu-dong-ma.md", None)
        (c / "logs/handover/20261205_KN-0010_mat-khau-db.md").write_text("- **Mã phiếu**: KN-0010\n", encoding="utf-8")
        rk = run(env, "kiem", "--root", str(c))
        out = rk.stdout
        ca("kiem TRƯỢT ⇒ mã thoát 1", rk.returncode == 1, out + rk.stderr)
        ca("bắt khuôn cũ sau ngày hiệu lực", "20261205-LO1" in out and "phải theo khuôn" in out, out)
        ca("bắt dòng Mã phiếu lệch tên tệp", "khác tên tệp" in out, out)
        ca("bắt mã trùng trong repo", "mã KN-0009 dùng cho 2 tệp" in out, out)
        ca("bắt LOAI lạ", "LOAI 'ZZ'" in out, out)
        ca("bắt thiếu dòng Mã phiếu", "thiếu dòng" in out, out)
        ca("bắt chủ đề lộ loại bí mật", "mat-khau" in out, out)
        d = repo_moi(proj, "repo-d")
        phieu(d, "20261203-LO1_cu-a.md", "LO1")
        phieu(d, "20261203-LO1_cu-b.md", "LO1")
        phieu(d, "20261205_KN-TQ7XA_tu-dam-may.md", "KN-TQ7XA")
        rk = run(env, "kiem", "--root", str(d))
        ca("phiếu cũ trùng còn MỞ + mã tạm ⇒ chỉ LƯU Ý (thoát 3)", rk.returncode == 3 and "LO1" in rk.stdout
           and "mã tạm" in rk.stdout, rk.stdout + rk.stderr)
        ca("vỏ cổng check-phieu.sh giữ mã thoát", subprocess.run(["bash", str(GATE), "--root", str(d)], env=env,
           capture_output=True).returncode == 3)

        # 7. chinh-thuc: mã tạm ⇒ số chính, ghi bí danh
        git(d, "add", "-A"); git(d, "commit", "-qm", "init")
        r = run(env, "chinh-thuc", str(d / "logs/handover/20261205_KN-TQ7XA_tu-dam-may.md"))
        moi = list((d / "logs/handover").glob("*_KN-00*_tu-dam-may.md"))
        ca("chinh-thuc đổi tên + sửa dòng Mã phiếu", len(moi) == 1 and "KN-TQ7XA" not in moi[0].read_text(),
           r.stdout + r.stderr)
        rt = run(env, "tra", "KN-TQ7XA")
        ca("tra mã tạm cũ ⇒ thấy bí danh", rt.returncode == 0 and "thay KN-TQ7XA" in rt.stdout, rt.stdout + rt.stderr)
        # bi-danh cho phiếu cũ trùng
        rb = run(env, "bi-danh", "LO1@20261203", "--repo", str(d), "--sua", str(d / "logs/handover/20261203-LO1_cu-b.md"))
        ca("bi-danh cấp mã LO mới", rb.returncode == 0 and "⇒ LO-" in rb.stdout, rb.stdout + rb.stderr)
        ca("bi-danh ghi mã mới đầu phiếu", "Mã mới (ADR-0017)" in (d / "logs/handover/20261203-LO1_cu-b.md").read_text())
        rb2 = run(env, "bi-danh", "LO1@20261203", "--repo", str(d))
        ca("bi-danh lặp lại không cấp số mới", "đã có bí danh" in rb2.stdout, rb2.stdout)

        # 7b. LO-0019: phiếu chỉ có ở nhánh khác vẫn được tính khi cấp; mã khuôn mới trùng đổi bằng bi-danh --sua
        g = repo_moi(proj, "repo-g")
        phieu(g, "20261201_XD-0900_goc.md", "XD-0900", "ĐÓNG")
        git(g, "add", "-A"); git(g, "commit", "-qm", "goc")
        git(g, "checkout", "-qb", "nhanh-khac")
        phieu(g, "20261204_XD-0901_nhanh-khac.md", "XD-0901", "ĐÓNG")
        git(g, "add", "-A"); git(g, "commit", "-qm", "khac")
        git(g, "checkout", "-q", "main")
        rx = run(env, "moi", "XD", "thu-nhanh", "--repo", str(g), "--xem-truoc")
        ca("moi tính cả phiếu ở nhánh khác (LO-0019)", rx.stdout.startswith("XD-0902"), rx.stdout + rx.stderr)
        phieu(g, "20261205_XD-0900_den-sau.md", "XD-0900 · **Từ**: may-b")
        rt = run(env, "bi-danh", "XD-0900", "--repo", str(g))
        ca("bi-danh mã mới thiếu --sua ⇒ từ chối", rt.returncode != 0 and "--sua" in rt.stderr, rt.stdout + rt.stderr)
        rt = run(env, "bi-danh", "XD-0900", "--repo", str(g), "--sua", str(g / "logs/handover/20261205_XD-0900_den-sau.md"))
        moi_g = list((g / "logs/handover").glob("20261205_XD-*_den-sau.md"))
        ca("bi-danh mã trùng: đổi tên tệp + dòng Mã phiếu, phiếu đến trước giữ",
           rt.returncode == 0 and len(moi_g) == 1 and "XD-0900" not in moi_g[0].name
           and f"**Mã phiếu**: {moi_g[0].name.split('_')[1]} · **Từ**: may-b" in moi_g[0].read_text()
           and (g / "logs/handover/20261201_XD-0900_goc.md").exists(), rt.stdout + rt.stderr)
        rt = run(env, "bi-danh", "XD-0900", "--repo", str(g), "--sua", str(g / "logs/handover/20261201_XD-0900_goc.md"))
        ca("bi-danh mã không còn trùng ⇒ từ chối", rt.returncode != 0, rt.stdout + rt.stderr)

        # 8. don: chỉ phiếu ĐÓNG > 30 ngày, không được tham chiếu
        e = repo_moi(proj, "repo-e")
        phieu(e, "20260901-KN1_cu-dong.md", "KN1", "HOÀN THÀNH")
        phieu(e, "20260901-KN2_cu-dong-duoc-nhac.md", "KN2", "ĐÃ XỬ LÝ (02/09)")
        phieu(e, "20260901-KN3_cu-mo.md", "KN3", "MỞ")
        phieu(e, "20260901-KN4_dong-mot-phan.md", "KN4", "ĐÓNG phần bộ quy ước")
        phieu(e, "20260901_KN-0100_moi-dong.md", "KN-0100", "ĐÓNG")
        phieu(e, "20260901-KN6_xong-chua-phat-hanh.md", "KN6", "NỘI DUNG XONG, CHƯA PHÁT HÀNH")
        phieu(e, "20260901-07_dong-duoc-mo-nhac.md", None, "HOÀN THÀNH")
        phieu(e, "20260901-KN8_mo-nhac-phieu-khac.md", "KN8", "ĐANG XỬ LÝ", "xem phiếu `20260901-07`")
        (e / "logs/STATE.md").write_text("# STATE\n\n> xem 20260901-KN2_cu-dong-duoc-nhac\n", encoding="utf-8")
        old = dict(env, GIT_AUTHOR_DATE="2026-09-01T10:00:00", GIT_COMMITTER_DATE="2026-09-01T10:00:00")
        git(e, "add", "-A", env=old); git(e, "commit", "-qm", "cu", env=old)
        phieu(e, "20261202-KN5_dong-gan-day.md", "KN5", "ĐÓNG")
        git(e, "add", "-A"); git(e, "commit", "-qm", "moi")
        rd = run(env, "don", "--kiem", "--root", str(e))
        o = rd.stdout
        ca("don --kiem chọn phiếu đóng cũ không tham chiếu", "KN1_cu-dong" in o and "KN-0100_moi-dong" in o, o + rd.stderr)
        ca("don --kiem bỏ phiếu được STATE nhắc", "KN2_" not in o, o)
        ca("don --kiem bỏ phiếu MỞ + đóng một phần", "KN3_" not in o and "KN4_" not in o, o)
        ca("don --kiem bỏ phiếu đóng < 30 ngày", "KN5_" not in o, o)
        ca("don --kiem bỏ 'XONG, CHƯA PHÁT HÀNH'", "KN6_" not in o, o)
        ca("don --kiem bỏ phiếu khuôn cũ được phiếu mở nhắc bằng <ngày>-<mã>", "20260901-07_" not in o, o)
        ca("don --kiem không xoá gì", (e / "logs/handover/20260901-KN1_cu-dong.md").exists())
        ca("don --ngay < 30 bị từ chối", run(env, "don", "--kiem", "--ngay", "7", "--root", str(e)).returncode == 1)
        rx = run(env, "don", "--xoa", "--root", str(e))
        idx = e / "logs/handover/DA-DON.tsv"
        ca("don --xoa git rm + ghi DA-DON.tsv có SHA", rx.returncode == 0 and not (e / "logs/handover/20260901-KN1_cu-dong.md").exists()
           and idx.exists() and len(idx.read_text().splitlines()) == 3, rx.stdout + rx.stderr)
        sha = idx.read_text().splitlines()[1].split("\t")[2]
        show = subprocess.run(["git", "-C", str(e), "show", f"{sha}:logs/handover/20260901-KN1_cu-dong.md"],
                              capture_output=True, text=True)
        ca("đọc lại phiếu đã dọn bằng git show <sha>:<đường dẫn>", "HOÀN THÀNH" in show.stdout, show.stderr)
        ca("DA-DON ghi mã khuôn cũ kèm ngày", "20260901-KN1\t" in idx.read_text(), idx.read_text())
        rt0 = run(env, "tra", "20260901-KN1")
        ca("tra mã khuôn cũ đã dọn", rt0.returncode == 0 and "show" in rt0.stdout, rt0.stdout + rt0.stderr)
        rt = run(env, "tra", "KN-0100")
        ca("tra mã đã dọn ⇒ in lệnh git show", "git -C" in rt.stdout and "show" in rt.stdout, rt.stdout)

        # 9. adr-so tính trên mọi nhánh
        f = repo_moi(proj, "repo-f")
        (f / "docs/adr").mkdir(parents=True)
        (f / "docs/adr/0001-a.md").write_text("a"); git(f, "add", "-A"); git(f, "commit", "-qm", "a")
        git(f, "checkout", "-qb", "docs/adr-moi")
        (f / "docs/adr/0002-b.md").write_text("b"); git(f, "add", "-A"); git(f, "commit", "-qm", "b")
        git(f, "checkout", "-q", "main")
        ra = run(env, "adr-so", "--root", str(f))
        ca("adr-so thấy số trên nhánh khác ⇒ 0003", ra.stdout.strip() == "0003", ra.stdout + ra.stderr)
        (f / "docs/adr/0001-c.md").write_text("c")
        rk = run(env, "kiem", "--root", str(f))
        ca("kiem bắt ADR trùng số trong cây", rk.returncode == 1 and "số ADR 0001" in rk.stdout, rk.stdout)

        # 10. tam không cần sổ
        env2 = dict(env, TSU_SO_PHIEU=str(base / "khong-co" / "x.tsv"))
        rt = run(env2, "tam", "KN")
        ca("tam in mã tạm hợp lệ, không tạo sổ", rt.stdout.strip().startswith("KN-T") and len(rt.stdout.strip()) == 8
           and not (base / "khong-co").exists(), rt.stdout)

        # 11. phiếu LO-0001: --repo theo tên (origin), thư mục máy còn tên cũ; --xem-truoc không ghi sổ
        g = repo_moi(proj / "nhom-cu", "tsudev-x")
        kho = base / "kho" / "tsumind-x.git"
        kho.mkdir(parents=True)
        git(kho, "init", "-q", "--bare", "-b", "main")
        git(g, "remote", "add", "origin", str(kho))
        x1 = run(env, "moi", "BG", "xem-thu", "--repo", "tsumind-x", "--xem-truoc", cwd=proj)
        x2 = run(env, "moi", "BG", "xem-thu", "--repo", "tsumind-x", "--xem-truoc", cwd=proj)
        ma_x = x1.stdout.splitlines()[:1]
        ca("--xem-truoc hai lần cùng mã (không ghi sổ)", x1.returncode == 0 and ma_x == x2.stdout.splitlines()[:1], x1.stdout + x1.stderr)
        rn = run(env, "moi", "BG", "theo-ten", "--repo", "tsumind-x", "--tao", cwd=proj)
        ca("moi --tao sau xem trước nhận đúng mã đã xem", rn.stdout.splitlines()[:1] == ma_x, rn.stdout + rn.stderr)
        ca("--repo theo tên tạo tệp ở repo thật (origin khớp, thư mục tên cũ)",
           len(list((g / "logs/handover").glob("*_theo-ten.md"))) == 1, rn.stdout + rn.stderr)
        ca("không sinh thư mục lạc theo tên mới", not (proj / "tsumind-x").exists() and not (proj / "nhom-cu" / "tsumind-x").exists())
        so_truoc = (base / "so" / "so-phieu.tsv").read_text(encoding="utf-8")
        rk2 = run(env, "moi", "BG", "khong-ton-tai", "--repo", "khong-co-repo", "--tao", cwd=proj)
        ca("--repo tên không có ⇒ lỗi, không ghi sổ", rk2.returncode == 1
           and (base / "so" / "so-phieu.tsv").read_text(encoding="utf-8") == so_truoc, rk2.stdout + rk2.stderr)
        rk3 = run(env, "moi", "BG", "ngoai-git", "--repo", str(base / "so"), "--tao")
        ca("--repo thư mục ngoài git ⇒ lỗi, không tạo logs/", rk3.returncode == 1 and not (base / "so" / "logs").exists(),
           rk3.stdout + rk3.stderr)
        rw = run(env, "moi", "BG", "chua-tao", "--repo", str(g))
        ca("moi không --tao ⇒ cảnh báo đã ghi sổ", "LƯU Ý: đã GHI SỔ" in rw.stderr, rw.stderr)

        # 12. HD-0263: máy khác đã đẩy phiếu lên GitHub, máy này chưa fetch ⇒ không cấp lại số đó
        def may_khac_day(kho_xa: Path, ten: str, nhanh: str) -> None:
            m = base / "may-khac" / nhanh
            subprocess.run(["git", "clone", "-q", str(kho_xa), str(m)], check=True, capture_output=True, env=env)
            (m / "logs/handover").mkdir(parents=True, exist_ok=True)
            phieu(m, ten, None)
            git(m, "checkout", "-q", "-b", nhanh, env=env)
            git(m, "add", "-A", env=env)
            git(m, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "phiếu", env=env)
            git(m, "push", "-q", "origin", nhanh, env=env)

        may_khac_day(kho, "20261225_HD-0500_may-kia.md", "phieu-hd")
        r12 = run(env, "moi", "HD", "sau-may-kia", "--repo", str(g), "--tao")
        ca("mã máy khác vừa đẩy ở repo nhận ⇒ lấy số kế tiếp", r12.stdout.splitlines()[:1] == ["HD-0501"], r12.stdout + r12.stderr)
        ca("nhắc đẩy phiếu ngay", "ĐẨY NGAY" in r12.stderr, r12.stderr)
        may_khac_day(kho, "20261225_XD-0950_repo-khac.md", "phieu-xd")
        r12b = run(env, "moi", "XD", "o-repo-khac", "--repo", str(a), "--tao")
        ca("mã máy khác đẩy ở repo KHÁC cũng thấy", r12b.stdout.splitlines()[:1] == ["XD-0951"], r12b.stdout + r12b.stderr)
        may_khac_day(kho, "20261225_KN-0800_doi-ma.md", "phieu-kn")
        tam = phieu(a, "20261225_KN-TAB12_tam-thu.md", "KN-TAB12")
        r12c = run(env, "chinh-thuc", str(tam))
        ca("chinh-thuc cũng thấy mã máy khác", "KN-0801" in r12c.stdout, r12c.stdout + r12c.stderr)

        # 13. mất mạng: repo nhận ⇒ mã tạm; repo khác ⇒ cảnh báo, vẫn cấp số; chinh-thuc ⇒ dừng mã 2, không đổi tên tệp
        kho.rename(kho.with_name("mat-mang"))
        r13 = run(env, "moi", "HD", "khi-mat-mang", "--repo", str(g), "--tao")
        ma13 = r13.stdout.splitlines()[0]
        ca("mất mạng ⇒ mã tạm", r13.returncode == 0 and ma13.startswith("HD-T") and "MÃ TẠM" in r13.stderr, r13.stdout + r13.stderr)
        t13 = next((g / "logs/handover").glob("*_khi-mat-mang.md"))
        r13b = run(env, "chinh-thuc", str(t13))
        ca("chinh-thuc mất mạng ⇒ mã 2, giữ tệp", r13b.returncode == 2 and t13.is_file(), r13b.stdout + r13b.stderr)
        r13c = run(env, "moi", "HD", "repo-khac-hong", "--repo", str(a), "--tao")
        ca("repo khác hỏng ⇒ cảnh báo, vẫn cấp số", r13c.stdout.splitlines()[:1] == ["HD-0502"] and "tsumind-x" in r13c.stderr,
           r13c.stdout + r13c.stderr)
        r13e = run(env, "moi", "RS", "cha-con", "--repo", str(g), "--con", "con1", "--tao")
        ma_cha = r13e.stdout.splitlines()[0]
        kho.with_name("mat-mang").rename(kho)
        con = phieu(a, f"20261225_{ma_cha}.con1_cha-con.md", f"{ma_cha}.con1")
        r_cha = run(env, "chinh-thuc", str(next((g / "logs/handover").glob("*_cha-con.md"))))
        r_con = run(env, "chinh-thuc", str(con))
        so_cha = r_cha.stdout.split("⇒ ")[-1].split(":")[0]
        ca("mã tạm cha và con đổi sang CÙNG số", so_cha.startswith("RS-0") and f"⇒ {so_cha}.con1:" in r_con.stdout, r_cha.stdout + r_con.stdout)
        r13d = run(env, "chinh-thuc", str(t13))
        ca("có mạng lại ⇒ chinh-thuc nhận số", "HD-0503" in r13d.stdout, r13d.stdout + r13d.stderr)

        # 14. chạy từ worktree khi bản clone chính cũng nằm trong gốc quét: một kho fetch một lần, không tự tranh khoá
        git(g, "-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty", "-m", "gốc", env=env)
        wt = base / "worktrees" / "x"
        git(g, "worktree", "add", "-q", "-b", "thu", str(wt), env=env)
        sai = []
        for i in range(4):
            m = base / "may-khac" / f"nhieu{i}"
            subprocess.run(["git", "clone", "-q", str(kho), str(m)], check=True, capture_output=True, env=env)
            git(m, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "--allow-empty", "-m", "x", env=env)
            git(m, "push", "-q", "origin", *[f"HEAD:refs/heads/n{i}-{j}" for j in range(8)], env=env)
            r = run(env, "moi", "DP", f"tu-worktree-{i}", "--repo", str(wt))
            if not r.stdout.startswith("DP-0"):
                sai.append(r.stdout + r.stderr)
        ca("cấp mã từ worktree luôn ra số chính", not sai, "".join(sai))

        # 14. BG-0049: --repo theo tên khi đang đứng trong worktree của repo đó ⇒ tệp nằm ở worktree, không sang bản clone chính
        rw2 = run(env, "moi", "BG", "o-worktree", "--repo", "tsumind-x", "--tao", cwd=wt)
        tw = list((wt / "logs/handover").glob("*_o-worktree.md"))
        ca("--repo theo tên trong worktree ⇒ tạo tệp ở worktree", len(tw) == 1
           and not list((g / "logs/handover").glob("*_o-worktree.md")), rw2.stdout + rw2.stderr)

        # 15. phiếu kênh #6: chinh-thuc giữ phần sau dấu `·` cùng dòng Mã phiếu
        (wt / "logs/handover").mkdir(parents=True, exist_ok=True)
        tc = phieu(wt, "20261228_KN-TQ7XB_giu-duoi.md", "`KN-TQ7XB` · **Từ**: may-khac · **Ưu tiên**: cao")
        rc2 = run(env, "chinh-thuc", str(tc))
        mc = list((wt / "logs/handover").glob("*_KN-0*_giu-duoi.md"))
        nd = mc[0].read_text(encoding="utf-8") if len(mc) == 1 else ""
        ca("chinh-thuc giữ phần sau dấu ·", " · **Từ**: may-khac · **Ưu tiên**: cao\n" in nd and "KN-TQ7XB" not in nd
           and nd.count("**Mã phiếu**: KN-0") == 1, rc2.stdout + rc2.stderr + nd)

        tm = phieu(wt, "20261228_KN-TQ7XC_dong-mau.md", "<LOAI>-<NNNN> · chép mã vào đây")
        rc3 = run(env, "chinh-thuc", str(tm))
        mm = list((wt / "logs/handover").glob("*_KN-0*_dong-mau.md"))
        nd = mm[0].read_text(encoding="utf-8") if len(mm) == 1 else ""
        ca("dòng mẫu chưa điền ⇒ thay cả dòng", "**Mã phiếu**: KN-0" in nd and "chép mã" not in nd and "NNNN" not in nd, rc3.stdout + rc3.stderr + nd)

    print(f"tsu-phieu: {OK} ca đạt, {FAIL} ca trượt")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
