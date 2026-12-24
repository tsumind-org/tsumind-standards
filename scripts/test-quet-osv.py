#!/usr/bin/env python3
"""Kiểm thử quet-osv.py bằng tệp khoá và API giả, không mạng. In "N/N đạt"."""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import contextlib
import datetime as dt
import http.client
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

def that(ds):
    return {x for x in ds if x[0] != m.BO}


def bo(ds):
    return {x[1] for x in ds if x[0] == m.BO}


ca("npm: gói kho công khai, bí danh, gói kèm; bỏ workspace, báo kho riêng",
   that(m.doc_npm(NPM)) == {("npm", "a", "1.0.0"), ("npm", "@s/b", "2.0.0"), ("npm", "that", "3.0.0"), ("npm", "kem", "0.1.0")}
   and bo(m.doc_npm(NPM)) == {"rieng"})
L = json.dumps({"packages": {"node_modules/x": {"version": "1.0.0"}, "node_modules/y": {"version": "1.0.0", "resolved": "https://registry.yarnpkg.com/y.tgz"}}})
ca("npm: thiếu resolved hoặc kho soi gương vẫn hỏi", len(that(m.doc_npm(L))) == 2)
ca("cargo: chỉ crates.io, báo gói git", that(m.doc_cargo(CARGO)) == {("crates.io", "serde", "1.0.0")} and bo(m.doc_cargo(CARGO)) == {"tu-git"})
ca("pub: chỉ pub.dev, báo kho riêng, bỏ gói path", that(m.doc_pub(PUB)) == {("Pub", "http", "1.2.0")} and bo(m.doc_pub(PUB)) == {"rieng"})
ca("pub: nháy đơn, kho soi gương", len(that(m.doc_pub(PUB.replace('"https://pub.dev"', "'https://pub.flutter-io.cn'")))) == 1)
ca("nuget: bỏ project nội bộ", list(m.doc_nuget(NUGET)) == [("NuGet", "X.Y", "4.0.0")])
ca("pip: tên chuẩn hoá, bỏ hash, báo dòng không ghim", that(m.doc_pip(PIP)) == {("PyPI", "pillow-x", "13.0.0")} and bo(m.doc_pip(PIP)) == {"khong-ghim"})
ca("pip: ===, ngoặc, marker", len(that(m.doc_pip('a===2.0\nb (==2.0)\nc==1.0 ; python_version < "3.12"  # x\n'))) == 3)
ca("pip: ~=, không ghim, nhiều điều kiện, ==2.* đều báo", bo(m.doc_pip("a~=2.0\nb\nc>=2.0,==2.0\nd==2.*\n")) == {"a", "b", "c", "d"})
ca("pip: kho riêng => báo, không gửi tên", not that(m.doc_pip("--extra-index-url https://vi-du.test/simple\na==1.0\n")) and not that(m.doc_pip("-ihttps://vi-du.test\na==1.0\n")))
ca("pip: -e git+ => báo", bo(m.doc_pip("-e git+https://vi-du.test/x.git\n-e .\n")) == {"git+https://vi-du.test/x.git"})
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
HAN = (dt.date.today() + dt.timedelta(days=30)).isoformat()
for ten, nhom, mien, mong in (("mã độc không miễn được qua bí danh", {"GHSA-a", "MAL-1"}, {"GHSA-a", "MAL-1"}, False),
                              ("nhiều CVE, miễn một => không", {"RUSTSEC-9", "CVE-1", "CVE-2"}, {"CVE-1"}, False),
                              ("nhiều CVE, miễn qua mã RustSec => không", {"RUSTSEC-9", "CVE-1", "CVE-2"}, {"RUSTSEC-9"}, False),
                              ("nhiều CVE, miễn đủ => được", {"RUSTSEC-9", "CVE-1", "CVE-2"}, {"CVE-1", "CVE-2"}, True),
                              ("một lỗ hổng nhiều tên => được", {"RUSTSEC-9", "CVE-1", "GHSA-a"}, {"GHSA-a"}, True)):
    ca("miễn trừ: " + ten, m.duoc_mien(nhom, "serde", {(x, "serde") for x in mien}) == mong)
ca("miễn trừ gói này không áp cho gói khác", not m.duoc_mien({"CVE-1"}, "khac", {("CVE-1", "serde")}))
kq = m.quet({G: {"x"}}, api({"serde": ["RUSTSEC-1", "GHSA-cao", "RUSTSEC-2", "GHSA-rut"]}), {})
ca("gộp bí danh, bỏ cảnh báo đã rút, 'ngừng bảo trì' là LOW", [(k[0], k[2]) for k in kq] == [("HIGH", "GHSA-cao (CVE-1, RUSTSEC-1)"), ("LOW", "RUSTSEC-2")])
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
    ca("OSV trả null => mã 3", chay(d, goi=lambda *_: None)[0] == 3 and chay(d, goi=lambda *_: {"results": None})[0] == 3)

    def dut(*_):
        raise http.client.IncompleteRead(b"")
    ca("đứt giữa chừng => mã 3", chay(d, goi=dut)[0] == 3)
    ca("có lưu ý gói không quét được", "rieng" in ra and "tu-git" in ra and "KHÔNG được quét" in ra)
    ghi(".osv-mien-tru.tsv", f"# mã\tgói\thạn\tlý do\nCVE-1\tserde\t{HAN}\tkhông dùng tới hàm lỗi\n")
    ma, ra = chay(d, "--chan", goi=api({"serde": ["GHSA-cao"]}))
    ca("miễn trừ còn hạn (theo bí danh CVE) => mã 0, vẫn in MIEN", ma == 0 and "MIEN" in ra)
    for ten, dong in (("quá hạn", "GHSA-cao\tserde\t2020-01-01\tcũ"), ("thiếu lý do", f"GHSA-cao\tserde\t{HAN}\t"), ("hạn sai khuôn", "GHSA-cao\tserde\t01/01/2027\tx"),
                      ("quá 180 ngày", "GHSA-cao\tserde\t9999-12-31\tx")):
        ghi(".osv-mien-tru.tsv", dong + "\n")
        ma, ra = chay(d, "--chan", goi=api({"serde": ["GHSA-cao"]}))
        ca(f"miễn trừ {ten} => vẫn chặn, có báo", ma == 1 and "không còn tác dụng" in ra)
    f = os.path.join(d, "ra.json")
    ma, ra = chay(d, "--khong-mang", "--sbom", f, goi=hong)
    with open(f, encoding="utf-8") as fh:
        s = json.load(fh)
    ca("--khong-mang --sbom: không gọi mạng, đủ thành phần", ma == 0 and s["bomFormat"] == "CycloneDX" and len(s["components"]) == 5
       and any(c["purl"] == "pkg:cargo/serde@1.0.0" for c in s["components"]))
    with open(os.path.join(d, ".osv-mien-tru.tsv"), "wb") as fh:
        fh.write(b"\xff\n")
    ca("tệp miễn trừ hỏng mã hoá => mã 2", chay(d, "--chan")[0] == 2)
    ghi(".osv-mien-tru.tsv", "")
    ghi("app/A.csproj", '<Project><ItemGroup><PackageReference Include="X" Version="1.0.0" /></ItemGroup></Project>')
    ghi("web/apps/noi-bo/package.json", '{"dependencies": {"a": "1"}}')
    ra = chay(d)[1]
    ca("csproj không có tệp khoá => báo; package.json thuộc workspace của khoá cha => không", "1 tệp khai báo" in ra and "app/A.csproj" in ra)
    ghi("web/e2e/package.json", '{"devDependencies": {"a": "1"}}')
    ca("package.json ngoài workspace dù cha có khoá => báo", "web/e2e/package.json" in chay(d)[1])
    ghi("con/Cargo.toml", '[package]\nname = "goc"\n[dependencies]\nserde = "1"\n')
    ca("Cargo.toml là thành viên của khoá cha => không báo", "con/Cargo.toml" not in chay(d)[1])
    ghi("con/Cargo.toml", '[package]\nname = "le"\n[target.x.dependencies]\nserde = "1"\n')
    ca("Cargo.toml không có trong khoá cha => báo", "con/Cargo.toml" in chay(d)[1])
    for t in ("con/Cargo.toml", "app/A.csproj", "web/e2e/package.json"):
        ghi(t, "")
    for dong in ('implementation(libs.androidx.core)', 'testImplementation("junit:junit:4.13.2")', "debugImplementation 'a:b:1'",
                 'implementation(platform("a:b:1"))', "implementation group: 'a', name: 'b'"):
        ghi("and/build.gradle.kts", "dependencies {\n    " + dong + "\n}\n")
        ca("Gradle không khoá: " + dong, "and/build.gradle.kts" in chay(d)[1])
    ghi("and/build.gradle.kts", 'android { namespace = "x" }\n')
    ca("Gradle không có phụ thuộc => không báo", "and/build.gradle.kts" not in chay(d)[1])
    ghi("nuget.config", "<packageSources><add key='r' value='./kho' /></packageSources>")
    ghi("app/packages.lock.json", NUGET)
    da_gui = []
    ra = chay(d, goi=api({}, ghi=da_gui))[1]
    ca("NuGet có kho riêng => báo, không gửi tên", "kho gói riêng" in ra and "X.Y" not in json.dumps(da_gui))
    ghi("pnpm-lock.yaml", "x")
    ca("tệp khoá chưa hỗ trợ => báo rõ", "KHÔNG được quét" in chay(d)[1])
    for ten, nd in (("JSON hỏng", "{"), ("lockfileVersion 1", '{"lockfileVersion": 1, "dependencies": {}}')):
        ghi("web/package-lock.json", nd)
        ca(f"tệp khoá {ten} => mã 2", chay(d, "--chan")[0] == 2)

print(f"{ok}/{total} đạt")
sys.exit(0 if ok == total else 1)
