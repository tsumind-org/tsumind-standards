#!/usr/bin/env python3
"""Kiểm thử quet-osv.py bằng tệp khoá và API giả, không mạng. In "N/N đạt"."""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import contextlib
import importlib.util
import io
import json
import os
import subprocess
import tempfile
import urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["GIT_CONFIG_GLOBAL"] = os.devnull
spec = importlib.util.spec_from_file_location("quet_osv", os.path.join(HERE, "quet-osv.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
ok = total = 0


def ca(ten, dk):
    global ok, total
    total += 1
    ok += bool(dk)
    print(("ĐẠT   " if dk else "TRƯỢT ") + ten)


NPM = json.dumps({"lockfileVersion": 3, "packages": {
    "": {"name": "goc"}, "apps/noi-bo": {"name": "@noi/bo", "version": "1.0.0"}, "node_modules/@noi/bo": {"link": True, "resolved": "apps/noi-bo"},
    "node_modules/a": {"version": "1.0.0", "resolved": "https://registry.npmjs.org/a/-/a-1.0.0.tgz"},
    "node_modules/a/node_modules/@s/b": {"version": "2.0.0", "resolved": "https://registry.npmjs.org/@s/b/-/b-2.0.0.tgz", "dev": True},
    "node_modules/bi-danh": {"name": "that", "version": "3.0.0", "resolved": "https://registry.npmjs.org/that/-/that-3.0.0.tgz"},
    "node_modules/a/node_modules/kem": {"version": "0.1.0", "inBundle": True},
    "node_modules/rieng": {"version": "9.0.0", "resolved": "https://npm.vi-du.test/rieng.tgz"}}})
CARGO = '''version = 4
[[package]]
name = "goc"
version = "0.1.0"
[[package]]
name = "serde"
version = "1.0.0"
source = "registry+https://github.com/rust-lang/crates.io-index"
[[package]]
name = "tu-git"
version = "1.0.0"
source = "git+https://vi-du.test/x#abc"
'''
PUB = '''# sinh tự động
packages:
  http:
    dependency: "direct main"
    description:
      name: http
      sha256: "00"
      url: "https://pub.dev"
    source: hosted
    version: "1.2.0"
  rieng:
    dependency: "direct main"
    description:
      name: rieng
      url: "https://pub.vi-du.test"
    source: hosted
    version: "1.0.0"
  tai_cho:
    dependency: "direct main"
    description:
      path: "../x"
      relative: true
    source: path
    version: "0.0.1"
sdks:
  dart: ">=3.0.0 <4.0.0"
'''
NUGET = json.dumps({"version": 1, "dependencies": {"net10.0": {"X.Y": {"type": "Transitive", "resolved": "4.0.0"}, "NoiBo": {"type": "Project"}}}})
PIP = "# ghi chú\nPillow_X[extra]==13.0.0 \\\n    --hash=sha256:00\nkhong-ghim>=1\n-r khac.txt\n"

ca("npm: gói kho công khai, bí danh, gói kèm; bỏ workspace và kho riêng",
   set(m.doc_npm(NPM)) == {("npm", "a", "1.0.0"), ("npm", "@s/b", "2.0.0"), ("npm", "that", "3.0.0"), ("npm", "kem", "0.1.0")})
ca("cargo: chỉ crates.io", list(m.doc_cargo(CARGO)) == [("crates.io", "serde", "1.0.0")])
ca("pub: chỉ pub.dev", list(m.doc_pub(PUB)) == [("Pub", "http", "1.2.0")])
ca("nuget: bỏ project nội bộ", list(m.doc_nuget(NUGET)) == [("NuGet", "X.Y", "4.0.0")])
ca("pip: tên chuẩn hoá, chỉ dòng ghim ==", list(m.doc_pip(PIP)) == [("PyPI", "pillow-x", "13.0.0")])
ca("purl có phạm vi", m.purl(("npm", "@s/b", "2.0.0")) == "pkg:npm/%40s/b@2.0.0")

VULN = {
    "GHSA-cao": {"summary": "cao", "database_specific": {"severity": "HIGH"}, "aliases": ["CVE-1"]},
    "RUSTSEC-1": {"summary": "cùng lỗ hổng", "aliases": ["GHSA-cao", "CVE-1"]},
    "GHSA-vua": {"summary": "vừa", "database_specific": {"severity": "MODERATE"}},
    "RUSTSEC-2": {"summary": "ngừng bảo trì", "affected": [{"database_specific": {"informational": "unmaintained"}}]},
    "GHSA-rut": {"withdrawn": "2026-01-01T00:00:00Z", "database_specific": {"severity": "CRITICAL"}},
    "MAL-1": {"summary": "gói độc"},
    "GHSA-la": {"summary": "không ghi mức"},
}


def api(ban_do, trang2=None, ghi=None):
    """ban_do: {tên gói: [mã]}; trang2: {tên gói: [mã]} trả ở trang sau."""
    def f(duong, than=None):
        if duong.startswith("vulns/"):
            return VULN[duong[6:]]
        ra = []
        for q in than["queries"]:
            if ghi is not None:
                ghi.append(q)
            t = q["package"]["name"]
            if q.get("page_token"):
                ra.append({"vulns": [{"id": x} for x in trang2[t]]})
            else:
                r = {"vulns": [{"id": x} for x in ban_do.get(t, [])]} if t in ban_do else {}
                if trang2 and t in trang2:
                    r["next_page_token"] = "tt"
                ra.append(r)
        return {"results": ra}
    return f


G = ("crates.io", "serde", "1.0.0")
kq = m.quet({G: {"x"}}, api({"serde": ["RUSTSEC-1", "GHSA-cao", "RUSTSEC-2", "GHSA-rut"]}), {})
ca("gộp bí danh, bỏ cảnh báo đã rút, 'ngừng bảo trì' là LOW", [(k[0], k[2]) for k in kq] == [("HIGH", "GHSA-cao"), ("LOW", "RUSTSEC-2")])
ca("mức của RustSec lấy từ bản GitHub", m.quet({G: {"x"}}, api({"serde": ["RUSTSEC-1"]}), {})[0][0] == "HIGH")
ca("đi hết các trang", len(m.quet({G: {"x"}}, api({"serde": ["GHSA-vua"]}, {"serde": ["MAL-1"]}), {})) == 2)
cu, m.KHOI = m.KHOI, 2
nhieu = {("npm", f"g{i}", "1.0.0"): {"x"} for i in range(5)}
ca("chia khối, không sót gói", len(m.quet(nhieu, api({f"g{i}": ["GHSA-vua"] for i in range(5)}), {})) == 5)
m.KHOI = cu


def chay(d, *a, goi=None):
    o, e, cu = io.StringIO(), io.StringIO(), os.getcwd()
    os.chdir(d)
    try:
        with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
            ma = m.main(list(a), goi or api({}))
    finally:
        os.chdir(cu)
    return ma, o.getvalue() + e.getvalue()


def hong(*_):
    raise urllib.error.URLError("mất mạng")


with tempfile.TemporaryDirectory() as d:
    def ghi(ten, nd):
        p = os.path.join(d, ten)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(nd)
        subprocess.run(["git", "-C", d, "add", "-A"], check=True)
    ca("ngoài repo git => mã 2", chay(d)[0] == 2)
    subprocess.run(["git", "init", "-q", d], check=True)
    ghi("Cargo.lock", CARGO)
    ghi("web/package-lock.json", NPM)
    ghi(".standards/package-lock.json", "{hỏng")
    da_gui = []
    ma, ra = chay(d, "--chan", goi=api({}, ghi=da_gui))
    ca("sạch => mã 0, bỏ qua .standards", ma == 0 and "0 cảnh báo" in ra and "crates.io 1, npm 4" in ra)
    chu = json.dumps(da_gui)
    ca("chỉ gửi hệ, tên, phiên bản gói công khai", all(set(q) == {"package", "version"} for q in da_gui)
       and not any(x in chu for x in ("rieng", "noi", "tu-git", "goc", os.path.basename(d), "Cargo.lock")))
    for ten, vuln, mong in (("HIGH", "GHSA-cao", 1), ("gói độc hại", "MAL-1", 1), ("chưa rõ mức", "GHSA-la", 1), ("MODERATE", "GHSA-vua", 0)):
        ca(f"--chan với {ten} => mã {mong}", chay(d, "--chan", goi=api({"serde": [vuln]}))[0] == mong)
    ma, ra = chay(d, goi=api({"serde": ["GHSA-cao"]}))
    ca("không --chan => mã 0 nhưng vẫn in, có tên tệp khoá", ma == 0 and "GHSA-cao" in ra and "Cargo.lock" in ra)
    ca("mất mạng => mã 3, không báo sạch", (lambda x: x[0] == 3 and "KẾT QUẢ" not in x[1])(chay(d, "--chan", goi=hong)))
    ca("OSV trả thiếu => mã 3", chay(d, goi=lambda *_: {"results": []})[0] == 3)
    ghi(".osv-mien-tru.tsv", "# mã\thạn\tlý do\nCVE-1\t2999-01-01\tkhông dùng tới hàm lỗi\n")
    ma, ra = chay(d, "--chan", goi=api({"serde": ["GHSA-cao"]}))
    ca("miễn trừ còn hạn (theo bí danh CVE) => mã 0, vẫn in MIEN", ma == 0 and "MIEN" in ra)
    for ten, dong in (("quá hạn", "GHSA-cao\t2020-01-01\tcũ"), ("thiếu lý do", "GHSA-cao\t2999-01-01\t"), ("hạn sai khuôn", "GHSA-cao\t01/01/2999\tx")):
        ghi(".osv-mien-tru.tsv", dong + "\n")
        ma, ra = chay(d, "--chan", goi=api({"serde": ["GHSA-cao"]}))
        ca(f"miễn trừ {ten} => vẫn chặn, có báo", ma == 1 and "không còn tác dụng" in ra)
    f = os.path.join(d, "ra.json")
    ma, ra = chay(d, "--khong-mang", "--sbom", f, goi=hong)
    with open(f, encoding="utf-8") as fh:
        s = json.load(fh)
    ca("--khong-mang --sbom: không gọi mạng, đủ thành phần", ma == 0 and s["bomFormat"] == "CycloneDX" and len(s["components"]) == 5
       and any(c["purl"] == "pkg:cargo/serde@1.0.0" for c in s["components"]))
    ghi("pnpm-lock.yaml", "x")
    ca("tệp khoá chưa hỗ trợ => báo rõ", "KHÔNG được quét" in chay(d)[1])
    for ten, nd in (("JSON hỏng", "{"), ("lockfileVersion 1", '{"lockfileVersion": 1, "dependencies": {}}')):
        ghi("web/package-lock.json", nd)
        ca(f"tệp khoá {ten} => mã 2", chay(d, "--chan")[0] == 2)

print(f"{ok}/{total} đạt")
sys.exit(0 if ok == total else 1)
