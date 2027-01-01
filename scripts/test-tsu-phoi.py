#!/usr/bin/env python3
"""Kiểm tsu-phoi: các máy giả là các bản clone của một kho bare tạm, không mạng."""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
import unittest.mock
from email.utils import formatdate
from concurrent.futures import ThreadPoolExecutor

O = os.path.dirname(os.path.abspath(__file__))
LENH = os.path.join(O, "tsu-phoi.py")
KIEM_MAY = os.path.join(O, "agent-hooks", "kiem-mot-may.py")
sp = importlib.util.spec_from_file_location("tsu_phoi", LENH)
m = importlib.util.module_from_spec(sp)
sys.dont_write_bytecode = True
sp.loader.exec_module(m)

A, B = ("asus", "asus/feat/a"), ("dell", "dell/feat/b")
GIO = 1_800_000_000


class Thuan(unittest.TestCase):
    def tu_choi(self, chu, ham, *a, **k):
        with self.assertRaises(m.Loi) as e:
            ham(*a, **k)
        self.assertIn(chu, str(e.exception))

    def test_glob(self):
        for t, g, kq in (("docs/a.md", "docs/**", 1), ("docs/x/a.md", "docs/*", 0), ("a/b/pnpm-lock.yaml", "**/pnpm-lock.yaml", 1),
                         ("pnpm-lock.yaml", "**/pnpm-lock.yaml", 1), ("docsx/a", "docs/**", 0), ("a.py\n", "a.py", 0), ("a+b", "a+b", 1)):
            self.assertEqual(m.khop(t, [g]), bool(kq), (t, g))
        for a, b, kq in (("docs/**", "docs/a.md", 1), ("docs/**", "scripts/**", 0), ("docs/a*", "docs/**", 1), ("a.py", "a.py", 1),
                         ("**/x.py", "docs/**", 1), ("docs/a.md", "docs/b.md", 0)):
            self.assertEqual((m.giao(a, b), m.giao(b, a)), (bool(kq), bool(kq)), (a, b))

    def test_vung(self):
        self.assertEqual(m.chuan_vung("./docs/, a.py,a.py"), ["docs/**", "a.py"])
        for g in ("**", "*", "**/*", "", "/etc/x", "../a", "a/../b", "-x", "a`b", "VERSION", "logs/LOCKS.md", "logs/handover/x.md", "a\nb"):
            with self.assertRaises(m.Loi, msg=g):
                m.chuan_vung(g)
        self.assertEqual(m.chuan_vung("docs,a.py", lambda g: g == "docs"), ["docs/**", "a.py"])
        self.assertEqual(len(m.chuan_vung("a" * 157 + "/")[0]), 160)
        for g in ("a" * 158 + "/", "a" * 159 + "/", "**/" * 4 + "a", "*a*a*a*a!"):
            with self.assertRaises(m.Loi, msg=g):
                m.chuan_vung(g)
        self.tu_choi("app/?id?/**", m.chuan_vung, "app/[id]/**")

    def test_du_phong_khop_cong_gop(self):
        self.assertEqual(m.DU_PHONG, 300)
        with open(os.path.join(O, "agent-hooks", "duyet-pr.py"), encoding="utf-8") as f:
            self.assertIn('the["het"] + 300 <= gio', f.read())

    def test_nhan_va_het_han(self):
        b = m.rong()
        m.ap_nhan(b, A, GIO, ["docs/**"])
        self.tu_choi("máy asus", m.ap_nhan, b, B, GIO, ["docs/x.md"])
        self.tu_choi("máy asus", m.ap_nhan, b, ("asus", "asus/fix/c"), GIO, ["docs/x.md"])
        m.ap_nhan(b, B, GIO, ["scripts/**"])
        m.ap_nhan(b, A, GIO + 60, ["tokens/**"])  # mở rộng, gia hạn
        self.assertEqual([len(x["vung"]) for x in b["vung"]], [2, 1])
        het = b["vung"][0]["het"]
        self.tu_choi("máy asus", m.ap_nhan, b, B, het + m.DU_PHONG - 1, ["docs/x.md"])
        m.ap_nhan(b, B, het + m.DU_PHONG, ["docs/x.md"])  # phiên chết: quá hạn thì tự trống
        self.assertEqual([x["may"] for x in b["vung"]], ["dell"])

    def test_the_gop(self):
        b = m.rong()
        het = m.ap_giu(b, A, GIO)["het"]
        self.tu_choi("máy asus", m.ap_giu, b, B, het + m.DU_PHONG - 1)
        self.assertFalse(m.ap_nha(b, B, GIO))
        m.ap_giu(b, A, GIO + 10)
        self.assertEqual(m.ap_giu(b, B, GIO + 10 + 90 * 60 + m.DU_PHONG)["may"], "dell")
        self.assertTrue(m.ap_nha(b, B, GIO))
        self.assertIsNone(b["the"])

    def test_tra_va_thu_hoi(self):
        b = m.rong()
        m.ap_nhan(b, A, GIO, ["docs/**"])
        m.ap_giu(b, A, GIO)
        self.tu_choi("máy khác", m.ap_tra, b, B, GIO, A)
        self.assertTrue(m.ap_tra(b, B, GIO, A, "chủ dự án bảo, máy hỏng"))
        self.assertEqual((b["vung"], b["the"], b["ls"][0]["viec"], b["ls"][0]["may"]), ([], None, "thu-hoi", "dell"))
        self.assertFalse(m.ap_tra(b, A, GIO, A))

    def test_xet(self):
        b = m.rong()
        self.assertEqual([len(x) for x in m.xet(b, A, GIO, ["docs/x.md"], [70])], [0, 1])  # chưa ai dùng bảng: chỉ nhắc
        m.ap_nhan(b, B, GIO, ["scripts/**"])
        self.assertEqual(len(m.xet(b, A, GIO, ["docs/x.md"])[0]), 1)  # máy khác đang dùng bảng thì phải nhận vùng
        m.ap_nhan(b, A, GIO, ["docs/**"])
        self.assertEqual(m.xet(b, A, GIO, ["docs/x.md", "logs/handover/p.md"]), ([], []))
        self.assertEqual(m.xet(b, A, GIO, ["changes/a.md", f"logs/state/{A[0]}.md"]), ([], []))
        self.assertIn("máy khác", m.xet(b, A, GIO, ["logs/state/may-la.md"])[0][0])
        self.assertIn("máy dell", m.xet(b, A, GIO, ["scripts/a.py"])[0][0])
        self.assertIn("chưa nhận", m.xet(b, A, GIO, ["tokens/a"])[0][0])
        self.assertIn("thẻ gộp", m.xet(b, A, GIO, ["VERSION"])[0][0])
        m.ap_giu(b, A, GIO)
        self.assertEqual(m.xet(b, A, GIO, ["VERSION", "logs/STATE.md"]), ([], []))
        self.assertEqual(len(m.xet(b, B, GIO, ["VERSION"])[0]), 1)
        so = m.ap_adr(b, A, GIO, 65)
        self.assertEqual((so, m.ap_adr(b, B, GIO, 65)), (66, 67))
        self.assertEqual(m.xet(b, A, GIO, [], [66])[0], [])
        self.assertIn("máy dell", m.xet(b, A, GIO, [], [67])[0][0])
        self.assertIn("chưa cấp", m.xet(b, A, GIO, [], [68])[0][0])

    def test_so_adr(self):
        self.assertEqual([m.so_adr(t) for t in ("docs/adr/0066-a.md", ".standards/docs/adr/0066-a.md", "docs/adr/x.md")], [66, 0, 0])

    def test_khuon_bang(self):
        b = m.rong()
        m.ap_nhan(b, A, GIO, ["docs/**"], "việc")
        m.ap_giu(b, A, GIO)
        m.ap_adr(b, A, GIO, 1)
        self.assertTrue(m.hop_le(b))
        for sua in (lambda x: x.update(v=2), lambda x: x.pop("the"), lambda x: x["vung"][0].update(may="la"), lambda x: x["vung"][0].update(nhanh="a\nb"),
                    lambda x: x["vung"][0].update(het="1"), lambda x: x["vung"][0].update(vung=["`id`"]), lambda x: x["adr"][0].update(so=True),
                    lambda x: x.update(the=[])):
            c = json.loads(json.dumps(b))
            sua(c)
            self.assertFalse(m.hop_le(c))
        for c in (None, [], {}, "x"):
            self.assertFalse(m.hop_le(c))

    def test_nhan_may_khop_cac_cong_cu(self):
        with open(os.path.join(O, "tsu-kenh.py"), encoding="utf-8") as f:
            nd = f.read()
        for ten in ("MAY", "MAY_THEO_TEN"):
            self.assertIn(f"\n{ten} = {json.dumps(getattr(m, ten))}".replace("[", "(").replace("]", ")"), nd)


class NhieuMay(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.t = t.name
        cfg = os.path.join(self.t, "cfg")
        with open(cfg, "w", encoding="utf-8") as f:
            f.write("[user]\nname=t\nemail=t@example.invalid\n[init]\ndefaultBranch=main\n[commit]\ngpgsign=false\n")
        self.env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "GIT_CONFIG_GLOBAL": cfg, "GIT_CONFIG_SYSTEM": os.devnull}
        self.git(self.t, "init", "-q", "--bare", "kho.git")
        self.dell = self.clone("dell")
        self.sua(self.dell, "VERSION", "1.0.0\n")
        self.sua(self.dell, "docs/adr/0065-x.md", "x\n")
        self.git(self.dell, "push", "-q", "origin", "main")
        self.asus = self.clone("asus")

    def git(self, d, *a, ok=True):
        r = subprocess.run(["git", "-C", d, *a], env=self.env, capture_output=True, encoding="utf-8")
        if ok and r.returncode:
            self.fail(f"git {a}: {r.stderr}")
        return r.stdout if ok else (r.returncode, r.stderr)

    def clone(self, may):
        d = os.path.join(self.t, f"{may}-{time.monotonic_ns()}")
        self.git(self.t, "clone", "-q", os.path.join(self.t, "kho.git"), d)
        self.git(d, "config", "tsumind.may", may)
        return d

    def sua(self, d, tep, nd):
        p = os.path.join(d, tep)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(nd)
        self.git(d, "add", "-A")
        self.git(d, "commit", "-qm", "sửa")

    def chay(self, d, *a):
        r = subprocess.run([sys.executable, "-I", LENH, *a], cwd=d, env=self.env, capture_output=True, encoding="utf-8")
        return r.returncode, r.stdout + r.stderr

    def dat(self, d, *a):
        ma, ra = self.chay(d, *a)
        self.assertEqual(ma, 0, ra)
        return ra

    def nhanh(self, d, ten):
        self.git(d, "switch", "-qc", ten)

    def test_hai_may_cung_luc(self):
        """Bốn máy, tám lượt ghi đồng thời: không mất lượt nào, số ADR không trùng, thẻ gộp chỉ một máy cầm."""
        self.env.update(GIT_AUTHOR_DATE="@1800000000 +0000", GIT_COMMITTER_DATE="@1800000000 +0000")  # ép mọi commit cùng giây
        ds = [self.dell, self.asus, self.clone("lm"), self.clone("vp")]
        for d, may in zip(ds, ("dell", "asus", "lm", "vp")):
            self.nhanh(d, f"{may}/feat/x")
        with ThreadPoolExecutor(8) as ex:
            adr = list(ex.map(lambda d: self.chay(d, "so-adr"), ds * 2))
        self.assertEqual(sorted(x[1].strip() for x in adr), [f"ADR-{i:04d}" for i in range(66, 74)])
        with ThreadPoolExecutor(4) as ex:
            the = list(ex.map(lambda d: self.chay(d, "giu"), ds))
            vung = list(ex.map(lambda d: self.chay(d, "nhan", "--vung", "docs/**"), ds))
        for kq in (the, vung):
            self.assertEqual(sorted(x[0] for x in kq), [0, 1, 1, 1], kq)
        for d in ds:  # không để lại ref tạm
            self.assertEqual(self.git(d, "for-each-ref", "refs/tsumind-tam"), "")

    def test_giao_may_mang_theo_nhat_ky(self):
        self.nhanh(self.dell, "dell/feat/b")
        self.dat(self.dell, "nhan", "--vung", "scripts/**")
        self.sua(self.dell, "logs/state/dell.md", "việc của dell\n")
        self.git(self.dell, "commit", "-q", "--allow-empty", "-m", "giao\n\nMachine: dell\nGiao-may: asus")
        self.git(self.dell, "push", "-q", "origin", "dell/feat/b")
        self.dat(self.dell, "tra")
        self.git(self.asus, "fetch", "-q")
        self.git(self.asus, "switch", "-qc", "asus/feat/b", "origin/dell/feat/b")
        self.dat(self.asus, "nhan", "--vung", "scripts/**")
        self.sua(self.asus, "scripts/a.py", "a\n")
        self.dat(self.asus, "giu")
        self.dat(self.asus, "tra")
        self.dat(self.asus, "nhan", "--vung", "scripts/**")
        # Giao tiếp cho lm: nhật ký của dell vẫn đi theo, không cần dell giao lại.
        self.git(self.asus, "commit", "-q", "--allow-empty", "-m", "giao\n\nMachine: asus\nGiao-may: lm")
        cu = os.getcwd()
        os.chdir(self.asus)
        giao = m.duoc_giao("lm", "origin/main", "HEAD")
        self.assertEqual(sorted(giao), ["asus", "dell"])
        self.assertTrue(m.giu_nguyen("logs/state/dell.md", giao, "HEAD"))
        self.assertEqual(m.duoc_giao("vp", "origin/main", "HEAD"), {})
        os.chdir(cu)
        self.sua(self.asus, "logs/state/dell.md", "asus sửa hộ\n")
        ma, ra = self.chay(self.asus, "giu")
        self.assertEqual(ma, 1, ra)
        self.assertIn("nhật ký của máy khác", ra)
        # Chưa ai giao thì mang theo cũng không được.
        self.nhanh(self.asus, "asus/feat/c")
        self.git(self.asus, "reset", "-q", "--hard", "origin/main")
        self.dat(self.asus, "nhan", "--vung", "docs/**")
        self.sua(self.asus, "logs/state/dell.md", "việc của dell\n")
        self.assertEqual(self.chay(self.asus, "giu")[0], 1)

    def test_hook_khong_tro_vao_worktree(self):
        """Worktree bị xoá sau khi gộp: hook phải trỏ vào bản ở cây chính."""
        self.sua(self.dell, "scripts/tsu-phoi.py", "x\n")
        w = os.path.join(os.path.dirname(self.dell), "wt")
        self.git(self.dell, "worktree", "add", "-q", "--detach", w)
        chinh = os.path.join(os.path.realpath(self.dell), "scripts/tsu-phoi.py")
        self.assertEqual(m.duong_cong_cu(os.path.join(os.path.realpath(w), "scripts/tsu-phoi.py")), chinh)
        self.assertEqual(m.duong_cong_cu(chinh), chinh)
        with tempfile.TemporaryDirectory() as d:  # bản cài ngoài git giữ nguyên
            self.assertEqual(m.duong_cong_cu(os.path.join(d, "tsu-phoi")), os.path.join(d, "tsu-phoi"))

    def test_hai_luot_giong_het(self):
        """Hai lượt ghi cùng nhánh, cùng giây, cùng nội dung: đúng một lượt được nhận."""
        cu = os.getcwd()
        self.addCleanup(os.chdir, cu)
        os.chdir(self.asus)
        env = {**self.env, "GIT_AUTHOR_DATE": "@1800000000 +0000", "GIT_COMMITTER_DATE": "@1800000000 +0000"}
        with unittest.mock.patch.dict(os.environ, env, clear=True):
            b = m.rong()
            m.ap_adr(b, A, GIO, 65)
            self.assertEqual([m.day(b, "", A, "x") for _ in range(2)], [True, False])

    def test_dong_ho(self):
        self.nhanh(self.asus, "asus/feat/a")
        self.dat(self.asus, "nhan", "--vung", "docs/**")
        os.chdir(self.asus)
        self.addCleanup(os.chdir, O)
        class Tra:
            headers = {"Date": formatdate(time.time() - 2400)}
            __enter__ = lambda s: s
            __exit__ = lambda *a: None
        P = unittest.mock.patch
        with P.dict(os.environ, self.env, clear=True), P.object(m.urllib.request, "urlopen", return_value=Tra()):
            m.kiem_gio()  # origin không phải GitHub thì không hỏi giờ
            self.git(self.asus, "config", "remote.origin.url", "https://github.com/a/b")
            with self.assertRaises(m.Loi) as e:
                m.kiem_gio()
            self.assertEqual(e.exception.ma, 2)
        self.git(self.asus, "config", "remote.origin.url", os.path.join(self.t, "kho.git"))
        with P.dict(os.environ, self.env, clear=True), P.object(m.time, "time", return_value=time.time() - 2400):
            with self.assertRaises(m.Loi) as e:
                m.giao_dich(A, "x", lambda b, g: m.ap_giu(b, A, g))
            self.assertIn("tương lai", str(e.exception))

    def test_vung_la_thu_muc(self):
        self.nhanh(self.asus, "asus/feat/a")
        self.sua(self.asus, "app/a.md", "a\n")
        self.assertIn("app/**", self.dat(os.path.join(self.asus, "app"), "nhan", "--vung", "app"))
        self.dat(self.asus, "kiem")

    def test_vung_co_dau_cham(self):
        for vao in ("docs/.", "./docs/", "docs//", "././docs/./"):
            self.assertEqual(m.chuan_vung(vao), ["docs/**"], vao)
        self.assertEqual(m.chuan_vung(".github/./x.yml"), [".github/x.yml"])
        self.assertEqual(m.chuan_vung("a./b"), ["a./b"])  # dấu chấm cuối tên không phải đoạn `.`
        for vao in (".", "./", "./.", "docs/./..", "/./docs"):
            with self.assertRaises(m.Loi, msg=vao):
                m.chuan_vung(vao)

    def test_diff_relative_trong_thu_muc_con(self):
        """`diff.relative` của người dùng không được làm cổng bỏ sót tệp ngoài thư mục đang đứng."""
        self.nhanh(self.dell, "dell/feat/b")
        self.dat(self.dell, "nhan", "--vung", "scripts/**")
        self.nhanh(self.asus, "asus/feat/a")
        self.sua(self.asus, "docs/a.md", "a\n")
        self.sua(self.asus, "scripts/b.py", "b\n")
        self.git(self.asus, "config", "diff.relative", "true")
        ma, ra = self.chay(os.path.join(self.asus, "docs"), "kiem")
        self.assertEqual(ma, 1, ra)
        self.assertIn("scripts/b.py", ra)

    def test_vung_khop_tep_chua_add(self):
        self.nhanh(self.asus, "asus/feat/a")
        os.makedirs(os.path.join(self.asus, "moi"))
        with open(os.path.join(self.asus, "moi", "a.md"), "w", encoding="utf-8") as f:
            f.write("a\n")
        ra = self.dat(self.asus, "nhan", "--vung", "moi")
        self.assertIn("moi/**", ra)
        self.assertNotIn("LƯU Ý", ra)

    def test_cai_tu_cay_chinh_khong_nhac_worktree(self):
        d = os.path.join(self.asus, "scripts")  # thư mục con: git trả hai đường dẫn khác dạng nếu thiếu --path-format
        os.makedirs(d)
        gia = os.path.join(d, "tsu-phoi")
        with open(gia, "w", encoding="utf-8") as f:
            f.write("#!/bin/sh\n")
        os.chmod(gia, 0o700)
        cu = self.env
        self.env = {**cu, "PATH": d + os.pathsep + cu.get("PATH", os.environ["PATH"])}
        self.addCleanup(setattr, self, "env", cu)
        self.assertNotIn("worktree phụ", self.dat(self.asus, "cai"))

    def test_so_adr_trong_thu_muc_con(self):
        self.sua(self.dell, "docs/adr/0070-tên-có-dấu.md", "x\n")
        self.git(self.dell, "push", "-q", "origin", "main")
        self.nhanh(self.asus, "asus/feat/a")
        self.assertIn("ADR-0071", self.dat(os.path.join(self.asus, "docs"), "so-adr"))

    def test_khong_ghi_bang_sai_khuon(self):
        self.addCleanup(os.chdir, O)
        os.chdir(self.asus)
        b = m.rong()
        m.ap_nhan(b, A, GIO, ["a" * 161])
        with unittest.mock.patch.dict(os.environ, self.env, clear=True), self.assertRaises(m.Loi) as e:
            m.day(b, "", A, "x")
        self.assertEqual(e.exception.ma, 2)
        self.assertEqual(self.git(self.asus, "ls-remote", "origin", m.REF), "")

    def test_repo_chua_bat_bang(self):
        self.nhanh(self.asus, "asus/feat/a")
        self.sua(self.asus, "VERSION", "1.0.1\n")
        self.dat(self.asus, "kiem")  # theo ADR-0055, không đòi thẻ
        self.assertEqual(self.chay(self.asus, "kiem", "--nhanh", "asus/feat/a", "--bat-buoc")[0], 2)

    def test_cho_the_thieu_vung_va_mat_mang(self):
        self.nhanh(self.dell, "dell/feat/b")
        self.dat(self.dell, "nhan", "--vung", "scripts/**")
        self.dat(self.dell, "giu")
        self.nhanh(self.asus, "asus/feat/a")
        self.sua(self.asus, "docs/a.md", "a\n")
        self.assertEqual(self.chay(self.asus, "giu", "--cho", "5")[0], 1)  # thẻ bận mà thiếu vùng: từ chối ngay, không chờ
        self.addCleanup(os.chdir, O)
        os.chdir(self.asus)
        P = unittest.mock.patch
        for lan, ma in ((2, 0), (3, 2)):
            with P.dict(os.environ, self.env, clear=True), P.object(m.time, "sleep"), P.object(
                    m, "giao_dich", side_effect=[m.Loi("mạng", 2)] * lan + [{"het": GIO}]):
                self.assertEqual(m.main(["giu", "--cho", "5"]), ma)
        that, lan = m.git, []

        def git_hong(*ts, **k):  # mất mạng ngay ở lượt tải nhánh chính đầu tiên cũng phải được chờ
            if ts[0] == "fetch" and not lan:
                lan.append(1)
                raise m.Loi("mạng", 2)
            return that(*ts, **k)

        with P.dict(os.environ, self.env, clear=True), P.object(m.time, "sleep"), P.object(m, "git", git_hong), P.object(
                m, "giao_dich", return_value={"het": GIO}):
            self.assertEqual(m.main(["giu", "--cho", "5"]), 0)
            self.assertEqual(lan, [1])

    def test_vung_khong_khop_tep_nao(self):
        self.nhanh(self.asus, "asus/feat/a")
        ma, ra = self.chay(self.asus, "nhan", "--vung", "docs/a.md scripts/b.py")
        self.assertEqual(ma, 1, ra)
        self.assertIn("dấu phẩy", ra)
        self.assertIn("LƯU Ý: chưa có tệp nào khớp moi/**", self.dat(self.asus, "nhan", "--vung", "moi/"))
        self.sua(self.asus, "docs/có dấu cách.md", "a\n")
        self.assertNotIn("LƯU Ý", self.dat(self.asus, "nhan", "--vung", "docs/**,docs/c? d?u cách.md"))
        os.symlink("docs", os.path.join(self.asus, "lien"))  # git theo dõi chính liên kết, không theo dõi `lien/**`
        self.assertNotIn("lien/**", self.dat(self.asus, "nhan", "--vung", "lien"))

    def test_cai_tu_worktree_phu(self):
        w = os.path.join(os.path.dirname(self.asus), "wt-phu")
        self.git(self.asus, "worktree", "add", "-q", "--detach", w)
        gia = os.path.join(w, "tsu-phoi")  # bản chỉ có ở worktree phụ, cây chính chưa có
        with open(gia, "w", encoding="utf-8") as f:
            f.write("#!/bin/sh\n")
        os.chmod(gia, 0o700)
        cu = self.env
        self.env = {**cu, "PATH": w + os.pathsep + cu.get("PATH", os.environ["PATH"])}
        self.addCleanup(setattr, self, "env", cu)
        self.assertIn("worktree phụ", self.dat(self.asus, "cai"))

    def test_hook_la_lien_ket_gay(self):
        os.symlink("/khong/co", os.path.join(self.asus, ".git", "hooks", "pre-push"))
        ma, ra = self.chay(self.asus, "cai")
        self.assertEqual(ma, 1, ra)
        self.assertIn("liên kết gãy", ra)

    def test_gio_chuan_hong(self):
        """Proxy trả lời rác: vẫn chạy tiếp, không văng lỗi."""
        self.addCleanup(os.chdir, O)
        os.chdir(self.asus)
        self.git(self.asus, "config", "remote.origin.url", "https://github.com/a/b")
        P = unittest.mock.patch
        for e in (m.http.client.BadStatusLine("x"), m.http.client.InvalidURL("x"), OSError()):
            with P.dict(os.environ, self.env, clear=True), P.object(m.urllib.request, "urlopen", side_effect=e):
                m.kiem_gio()

    def test_giu_khi_vung_da_sang_tay(self):
        self.nhanh(self.asus, "asus/feat/a")
        self.dat(self.asus, "nhan", "--vung", "docs/**")
        self.sua(self.asus, "docs/a.md", "a\n")
        self.dat(self.asus, "tra")
        self.nhanh(self.dell, "dell/feat/b")
        self.dat(self.dell, "nhan", "--vung", "docs/**")
        ma, ra = self.chay(self.asus, "giu", "--cho", "5")
        self.assertEqual(ma, 1, ra)
        self.assertIn("docs/a.md thuộc vùng của máy dell", ra)
        self.dat(self.dell, "giu")  # lượt bị từ chối không để lại thẻ

    def test_hook_trong_cay_ma(self):
        self.git(self.asus, "config", "core.hooksPath", ".githooks")
        self.assertEqual(self.chay(self.asus, "cai")[0], 1)
        self.assertFalse(os.path.exists(os.path.join(self.asus, ".githooks")))

    def test_cong_day(self):
        for d in (self.dell, self.asus):
            self.dat(d, "cai")
            self.dat(d, "cai")  # chạy lại được
        self.nhanh(self.dell, "dell/feat/b")
        self.dat(self.dell, "nhan", "--vung", "scripts/**")
        self.nhanh(self.asus, "asus/feat/a")
        self.dat(self.asus, "nhan", "--vung", "docs/**", "--viec", "sửa tài liệu")
        self.sua(self.asus, "docs/a.md", "a\n")
        self.git(self.asus, "push", "-q", "origin", "asus/feat/a")
        self.sua(self.asus, "scripts/a.py", "a\n")
        ma, loi = self.git(self.asus, "push", "-q", "origin", "asus/feat/a", ok=False)
        self.assertNotEqual(ma, 0)
        self.assertIn("máy dell", loi)
        self.git(self.asus, "reset", "-q", "--hard", "HEAD~1")
        self.sua(self.asus, "VERSION", "1.1.0\n")
        self.assertNotEqual(self.git(self.asus, "push", "-q", "origin", "asus/feat/a", ok=False)[0], 0)
        self.assertIn("1.0.0", self.dat(self.asus, "giu"))
        self.git(self.asus, "push", "-q", "origin", "asus/feat/a")
        self.assertEqual(self.chay(self.dell, "giu")[0], 1)
        self.git(self.dell, "tag", "v9")
        self.assertNotEqual(self.git(self.dell, "push", "-q", "origin", "v9", ok=False)[0], 0)
        self.assertIn("asus/feat/a", self.dat(self.dell, "xem"))
        # kiem-mot-may: nhánh máy khác đã nhận vùng thì chỉ là lưu ý
        r = subprocess.run([sys.executable, "-I", KIEM_MAY], cwd=self.dell, env=self.env, capture_output=True, encoding="utf-8")
        self.assertEqual((r.returncode, "đang giữ vùng" in r.stdout), (0, True), r.stdout)
        self.dat(self.asus, "tra")
        r = subprocess.run([sys.executable, "-I", KIEM_MAY], cwd=self.dell, env=self.env, capture_output=True, encoding="utf-8")
        self.assertEqual(r.returncode, 1, r.stdout)
        self.dat(self.dell, "giu")
        self.git(self.dell, "push", "-q", "origin", ":asus/feat/a")  # xoá nhánh không bị cổng chặn

    def test_kiem_mot_may_bang_het_han_hoac_hong(self):
        """Bảng hết hạn hay hỏng thì kiem-mot-may quay về luật chặt: máy khác vừa đẩy nhánh là DỪNG."""
        self.nhanh(self.asus, "asus/feat/a")
        self.sua(self.asus, "docs/a.md", "a\n")
        self.git(self.asus, "push", "-q", "origin", "asus/feat/a")
        for nd, mong in ((json.dumps({"vung": [{"may": "asus", "nhanh": "asus/feat/a", "het": int(time.time()) + 600}]}), 0),
                         (json.dumps({"vung": [{"may": "asus", "nhanh": "asus/feat/a", "het": int(time.time()) - 1}]}), 1), ("hỏng", 1), ("[]", 1), ('{"vung":[3]}', 1)):
            blob = subprocess.run(["git", "-C", self.dell, "hash-object", "-w", "--stdin"], input=nd, env=self.env, capture_output=True, text=True).stdout.strip()
            cay = subprocess.run(["git", "-C", self.dell, "mktree"], input=f"100644 blob {blob}\tbang.json\n", env=self.env, capture_output=True, text=True).stdout.strip()
            self.git(self.dell, "update-ref", m.REF, self.git(self.dell, "commit-tree", cay, "-m", "x").strip())
            r = subprocess.run([sys.executable, "-I", KIEM_MAY], cwd=self.dell, env=self.env, capture_output=True, encoding="utf-8")
            self.assertEqual(r.returncode, mong, nd + r.stdout)

    def test_gop_nhanh_chinh_moi(self):
        """Merge nhánh chính vào nhánh mình: tệp của người khác đã gộp không bị tính là mình sửa, kể cả khi origin/main cục bộ còn cũ."""
        self.nhanh(self.asus, "asus/feat/a")
        self.dat(self.asus, "nhan", "--vung", "docs/**")
        self.sua(self.asus, "docs/a.md", "a\n")
        self.sua(self.dell, "scripts/x.py", "x\n")
        self.git(self.dell, "push", "-q", "origin", "main")
        cu = self.git(self.asus, "rev-parse", "origin/main").strip()
        self.git(self.asus, "pull", "-q", "--no-rebase", "--no-edit", "origin", "main")
        self.git(self.asus, "update-ref", "refs/remotes/origin/main", cu)
        self.dat(self.asus, "kiem")

    def test_phien_chet(self):
        self.nhanh(self.asus, "asus/feat/a")
        self.dat(self.asus, "nhan", "--vung", "docs/**")
        self.dat(self.asus, "giu")
        self.git(self.asus, "switch", "-q", "main")  # phiên mới cùng máy, nhánh khác
        self.assertEqual(self.chay(self.asus, "tra")[0], 1)
        self.nhanh(self.dell, "dell/feat/b")
        self.assertEqual(self.chay(self.dell, "thu-hoi", "--may", "asus", "--nhanh", "asus/feat/a", "--ly-do", "x")[0], 1)
        self.dat(self.dell, "thu-hoi", "--may", "asus", "--nhanh", "asus/feat/a", "--ly-do", "chủ dự án bảo: máy asus hỏng")
        self.dat(self.dell, "nhan", "--vung", "docs/a.md")
        self.dat(self.clone("dell"), "tra", "--nhanh", "dell/feat/b")
        self.assertIn("đang giữ: 0", self.dat(self.asus, "xem"))

    def test_xem_noi_ro_da_bat_hay_chua(self):
        self.nhanh(self.asus, "asus/feat/a")
        self.assertIn("điều phối: CHƯA BẬT", self.dat(self.asus, "xem"))
        self.dat(self.asus, "nhan", "--vung", "docs/**")
        self.dat(self.asus, "tra")
        ra = self.dat(self.dell, "xem")  # bảng trống nhưng đã bật
        self.assertIn("điều phối: ĐÃ BẬT", ra)
        self.assertIn("đang giữ: 0", ra)

    def test_bang_bi_xoa_hoac_ep_ghi(self):
        self.nhanh(self.asus, "asus/feat/a")
        self.nhanh(self.dell, "dell/feat/b")
        self.dat(self.asus, "nhan", "--vung", "docs/**")
        cu = self.git(self.asus, "rev-parse", m.THAY).strip()
        self.dat(self.dell, "nhan", "--vung", "scripts/**")
        self.dat(self.asus, "xem")
        self.git(self.dell, "push", "-q", "origin", f"+{cu}:{m.REF}")  # lùi về bản cũ
        self.assertEqual(self.chay(self.asus, "kiem")[0], 2)
        self.git(self.dell, "push", "-q", "origin", f":{m.REF}")
        for lenh in (("kiem",), ("giu",), ("so-adr",), ("nhan", "--vung", "a/**")):
            self.assertEqual(self.chay(self.asus, *lenh)[0], 2, lenh)
        moi = self.git(self.asus, "rev-parse", m.THAY).strip()
        self.git(self.asus, "push", "-q", "origin", f"{moi}:{m.REF}")  # khôi phục theo lời hướng dẫn
        self.assertIn("đang giữ: 2", self.dat(self.asus, "xem"))

    def test_doi_ten_va_ci(self):
        """Đổi tên tệp ra khỏi vùng máy khác vẫn là đụng; CI xét theo tên nhánh khi đang ở commit rời."""
        self.nhanh(self.dell, "dell/feat/b")
        self.nhanh(self.asus, "asus/feat/a")
        self.dat(self.dell, "nhan", "--vung", "docs/adr/**")
        self.assertEqual(self.chay(self.asus, "nhan", "--vung", "docs/")[0], 1)
        self.dat(self.asus, "nhan", "--vung", "luu/**")
        os.makedirs(os.path.join(self.asus, "luu"))
        self.git(self.asus, "mv", "docs/adr/0065-x.md", "luu/x.md")
        self.git(self.asus, "commit", "-qm", "dời")
        self.git(self.asus, "switch", "-q", "--detach")
        ma, ra = self.chay(self.asus, "kiem", "--nhanh", "asus/feat/a")
        self.assertEqual((ma, "máy dell" in ra), (1, True), ra)
        self.dat(self.asus, "kiem", "--nhanh", "dependabot/x")
        self.assertEqual(self.chay(self.asus, "kiem", "--nhanh", "feat/x")[0], 1)  # thiếu tiền tố máy không lách được cổng
        for d, n in ((self.dell, "dell/feat/b"), (self.asus, "asus/feat/a")):
            self.dat(d, "tra", "--nhanh", n)
        self.dat(self.asus, "kiem", "--nhanh", "feat/x")

    def test_cho_the(self):
        self.nhanh(self.asus, "asus/feat/a")
        self.nhanh(self.dell, "dell/feat/b")
        self.dat(self.asus, "giu")
        self.assertEqual(self.chay(self.dell, "giu", "--cho", "0.001")[0], 3)

    def test_khong_kiem_duoc(self):
        self.assertEqual(self.chay(self.asus, "nhan", "--vung", "docs/**")[0], 1)  # đang ở main
        self.nhanh(self.asus, "dell/feat/x")
        self.assertEqual(self.chay(self.asus, "giu")[0], 1)  # tiền tố máy khác
        blob = subprocess.run(["git", "-C", self.dell, "hash-object", "-w", "--stdin"], input="{}", env=self.env, capture_output=True, text=True).stdout.strip()
        cay = subprocess.run(["git", "-C", self.dell, "mktree"], input=f"100644 blob {blob}\tbang.json\n", env=self.env, capture_output=True, text=True).stdout.strip()
        self.git(self.dell, "push", "-q", "origin", self.git(self.dell, "commit-tree", cay, "-m", "x").strip() + ":" + m.REF)
        self.assertEqual(self.chay(self.asus, "xem")[0], 2)
        self.assertEqual(self.chay(self.asus, "kiem")[0], 2)
        self.git(self.asus, "remote", "set-url", "origin", os.path.join(self.t, "khong-co"))
        self.assertEqual(self.chay(self.asus, "xem")[0], 2)
        self.assertEqual(self.chay(self.t, "xem")[0], 2)

    def test_hook_co_san(self):
        tep = os.path.join(self.asus, ".git", "hooks", "pre-push")
        os.makedirs(os.path.dirname(tep), exist_ok=True)
        with open(tep, "w", encoding="utf-8") as f:
            f.write("#!/bin/sh\nexit 0\n")
        self.assertEqual(self.chay(self.asus, "cai")[0], 1)
        with open(tep, encoding="utf-8") as f:
            self.assertEqual(f.read(), "#!/bin/sh\nexit 0\n")


if __name__ == "__main__":
    unittest.main()
