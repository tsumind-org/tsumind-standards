#!/usr/bin/env python3
"""quet-osv.py - liệt kê toàn cây phụ thuộc từ tệp khoá, xuất SBOM CycloneDX, đối chiếu lỗ hổng ở OSV (Phase UB3).

Dependabot chỉ báo gói nó theo dõi được; script này đọc MỌI tệp khoá git đang theo dõi, gồm cả gói gián tiếp:
npm (package-lock.json), Cargo.lock, pubspec.lock, NuGet (packages.lock.json), pip (requirements*.txt ghim ==).

Dùng (đứng trong repo, chỉ cần Python >= 3.11, không cài gì):
  python3 quet-osv.py                       # báo cáo; mã 0 kể cả khi có lỗ hổng
  python3 quet-osv.py --chan                # mã 1 khi có gói độc hại, lỗ hổng mức HIGH/CRITICAL hoặc chưa rõ mức
  python3 quet-osv.py --sbom sbom.cdx.json  # ghi thêm SBOM CycloneDX 1.6
  python3 quet-osv.py --khong-mang --sbom F # chỉ ghi SBOM

Mã thoát: 0 đạt, 1 bị chặn (--chan), 2 sai cách dùng hoặc tệp khoá hỏng, 3 không hỏi được OSV (KHÔNG có nghĩa là sạch).

Quyền riêng tư: chỉ gửi hệ gói + tên + phiên bản của gói lấy từ kho công khai tới api.osv.dev; không gửi tên repo, đường dẫn hay gói nội bộ.

Miễn trừ: tệp `.osv-mien-tru.tsv` ở gốc repo, mỗi dòng `<mã OSV><TAB><hạn YYYY-MM-DD><TAB><lý do>`. Quá hạn hoặc thiếu lý do thì không còn tác dụng.
"""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.osv.dev/v1/"
KHOI = 1000  # giới hạn của querybatch
PURL = {"npm": "npm", "crates.io": "cargo", "Pub": "pub", "NuGet": "nuget", "PyPI": "pypi"}
CHUA_DOC = re.compile(r"(^|/)(pnpm-lock\.yaml|yarn\.lock|uv\.lock|poetry\.lock|go\.sum|Gemfile\.lock|gradle\.lockfile|bun\.lockb?|composer\.lock)$")
CHAN = {"DOC HAI", "CRITICAL", "HIGH", "CHUA RO"}
THU_TU = ["DOC HAI", "CRITICAL", "HIGH", "CHUA RO", "MODERATE", "LOW"]


class LoiKhoa(Exception):
    pass


def doc_npm(nd):
    d = json.loads(nd)
    if "packages" not in d:
        raise ValueError("lockfileVersion 1 không có mục packages")
    for k, v in d["packages"].items():
        if "node_modules/" not in k or v.get("link") or not v.get("version"):
            continue
        nguon = v.get("resolved", "")
        if nguon and not nguon.startswith("https://registry.npmjs.org/"):
            continue
        if not nguon and not v.get("inBundle"):
            continue
        yield "npm", v.get("name") or k.rsplit("node_modules/", 1)[1], v["version"]


def doc_cargo(nd):
    for p in tomllib.loads(nd).get("package", []):
        if p.get("source", "") in ("registry+https://github.com/rust-lang/crates.io-index", "sparse+https://index.crates.io/"):
            yield "crates.io", p["name"], p["version"]


def doc_pub(nd):
    # pubspec.lock do công cụ sinh, khuôn cố định: không cần thư viện YAML
    if not re.search(r"^packages:", nd, re.M):
        raise ValueError("không có mục packages")
    for m in re.finditer(r"^  (\w+):\n((?:    .*\n?)+)", nd, re.M):
        ten, than = m.groups()
        pb = re.search(r'^    version: "?([^"\n]+)"?$', than, re.M)
        if pb and re.search(r'^    source: "?hosted"?$', than, re.M) and re.search(r'^      url: "?https://pub\.(?:dev|dartlang\.org)/?"?$', than, re.M):
            yield "Pub", ten, pb.group(1)


def doc_nuget(nd):
    for nhom in (json.loads(nd).get("dependencies") or {}).values():
        for ten, v in nhom.items():
            if v.get("type") != "Project" and v.get("resolved"):
                yield "NuGet", ten, v["resolved"]


def doc_pip(nd):
    for d in nd.splitlines():
        m = re.match(r"\s*([A-Za-z0-9][\w.-]*)(?:\[[^\]]*\])?\s*==\s*([\w.!+-]+)", d)
        if m:
            yield "PyPI", re.sub(r"[-_.]+", "-", m.group(1)).lower(), m.group(2)


BO_DOC = [(re.compile(r"(^|/)package-lock\.json$"), doc_npm), (re.compile(r"(^|/)Cargo\.lock$"), doc_cargo),
          (re.compile(r"(^|/)pubspec\.lock$"), doc_pub), (re.compile(r"(^|/)packages\.lock\.json$"), doc_nuget),
          (re.compile(r"(^|/)requirements[\w.-]*\.txt$"), doc_pip)]


def thu_thap(goc, ds):
    """{(hệ, tên, phiên bản): {tệp khoá}} và danh sách tệp khoá chưa biết đọc."""
    goi, bo_qua = {}, []
    for t in ds:
        if CHUA_DOC.search(t):
            bo_qua.append(t)
        for mau, doc in BO_DOC:
            if mau.search(t):
                try:
                    with open(os.path.join(goc, t), encoding="utf-8") as f:
                        for g in doc(f.read()):
                            goi.setdefault(g, set()).add(t)
                except (OSError, ValueError, KeyError, AttributeError, TypeError) as e:
                    raise LoiKhoa(f"{t}: {type(e).__name__} {e}") from e
    return goi, bo_qua


def goi_mang(duong, than=None):
    yc = urllib.request.Request(API + duong, data=json.dumps(than).encode() if than is not None else None,
                                headers={"Content-Type": "application/json", "User-Agent": "quet-osv"})
    for cho in (1, 3, None):
        try:
            with urllib.request.urlopen(yc, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if (e.code < 500 and e.code != 429) or cho is None:
                raise
        except OSError:
            if cho is None:
                raise
        time.sleep(cho)


def hoi(goi, goi_api):
    """{gói: {mã}} - đi hết các trang."""
    kq = {}
    cho = [(g, None) for g in goi]
    while cho:
        dot, cho = cho[:KHOI], cho[KHOI:]
        truy = []
        for (h, t, p), trang in dot:
            q = {"package": {"ecosystem": h, "name": t}, "version": p}
            if trang:
                q["page_token"] = trang
            truy.append(q)
        tra = goi_api("querybatch", {"queries": truy})["results"]
        if len(tra) != len(dot):
            raise ValueError("OSV trả thiếu kết quả")
        for (g, _), r in zip(dot, tra):
            r = r or {}
            for v in r.get("vulns") or []:
                kq.setdefault(g, set()).add(v["id"])
            if r.get("next_page_token"):
                cho.append((g, r["next_page_token"]))
    return kq


def muc(ma, goi_api, dem):
    """(mức, tóm tắt, bí danh); None khi cảnh báo đã rút."""
    if ma not in dem:
        dem[ma] = goi_api("vulns/" + urllib.parse.quote(ma), None)
    v = dem[ma]
    if v.get("withdrawn"):
        return None
    bi_danh = set(v.get("aliases") or [])
    tom = (v.get("summary") or (v.get("details") or "").split("\n")[0])[:110]
    if ma.startswith("MAL-"):
        return "DOC HAI", tom, bi_danh
    m = str((v.get("database_specific") or {}).get("severity") or "").upper()
    if m == "MEDIUM":
        m = "MODERATE"
    if m not in THU_TU:
        m = ""
        if not ma.startswith("GHSA-"):  # RustSec, PyPA thường không ghi mức: lấy ở bản GitHub cùng lỗ hổng
            for b in sorted(x for x in bi_danh if x.startswith("GHSA-")):
                con = muc(b, goi_api, dem)
                if con and con[0] != "CHUA RO":
                    m = con[0]
                    break
    if not m and v.get("affected") and all((a.get("database_specific") or {}).get("informational") for a in v["affected"]):
        m = "LOW"  # RustSec: gói ngừng bảo trì hay ghi chú
    return m or "CHUA RO", tom, bi_danh


def mien_tru(goc, hom_nay):
    con, het = {}, []
    try:
        with open(os.path.join(goc, ".osv-mien-tru.tsv"), encoding="utf-8") as f:
            for d in f:
                if not d.strip() or d.startswith("#"):
                    continue
                o = [x.strip() for x in d.rstrip("\n").split("\t")]
                try:
                    if len(o) >= 3 and o[2] and dt.date.fromisoformat(o[1]) >= hom_nay:
                        con[o[0]] = o[2]
                        continue
                except ValueError:
                    pass
                het.append(o[0])
    except FileNotFoundError:
        pass
    return con, het


def purl(g):
    h, t, p = g
    ten = "/".join(urllib.parse.quote(x, safe="") for x in t.split("/"))
    return f"pkg:{PURL[h]}/{ten}@{urllib.parse.quote(p, safe='')}"


def sbom(goi, ten, luc):
    return {"bomFormat": "CycloneDX", "specVersion": "1.6", "version": 1,
            "metadata": {"timestamp": luc, "component": {"type": "application", "name": ten, "bom-ref": "goc"}},
            "components": [{"type": "library", "bom-ref": purl(g), "name": g[1], "version": g[2], "purl": purl(g)} for g in sorted(goi)]}


def quet(goi, goi_api, con_mien):
    """Danh sách (mức, gói, mã, tóm tắt, được miễn), gộp mã trùng bí danh trong cùng một gói."""
    ra, dem = [], {}
    for g, ds in hoi(goi, goi_api).items():
        nhom = []
        for ma in sorted(ds):
            r = muc(ma, goi_api, dem)
            if not r:
                continue
            m, tom, bd = r
            ten = {ma} | bd
            for n in nhom:
                if n["ten"] & ten:
                    n["ten"] |= ten
                    if m != "CHUA RO" and (n["muc"] == "CHUA RO" or THU_TU.index(m) < THU_TU.index(n["muc"])):
                        n["muc"] = m
                    break
            else:
                nhom.append({"ma": ma, "ten": ten, "muc": m, "tom": tom})
        ra += [(n["muc"], g, n["ma"], n["tom"], bool(n["ten"] & set(con_mien))) for n in nhom]
    return sorted(ra, key=lambda x: (THU_TU.index(x[0]), x[1], x[2]))


def main(argv=None, goi_api=goi_mang):
    ap = argparse.ArgumentParser(description="Liệt kê phụ thuộc, xuất SBOM, đối chiếu OSV")
    ap.add_argument("--chan", action="store_true", help="mã 1 khi có cảnh báo thuộc diện chặn")
    ap.add_argument("--sbom", metavar="TEP", help="ghi SBOM CycloneDX")
    ap.add_argument("--khong-mang", action="store_true", help="không hỏi OSV")
    a = ap.parse_args(argv)
    if a.chan and a.khong_mang:
        ap.error("--chan cần hỏi OSV, không dùng cùng --khong-mang")
    r = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if r.returncode:
        print("quet-osv: phải đứng trong một repo git", file=sys.stderr)
        return 2
    goc = r.stdout.strip()
    ds = subprocess.run(["git", "-C", goc, "ls-files", "-z"], capture_output=True, text=True, check=True).stdout.split("\0")
    try:
        goi, bo_qua = thu_thap(goc, [t for t in ds if t and not t.startswith(".standards/")])
    except LoiKhoa as e:
        print(f"quet-osv: tệp khoá hỏng, chưa quét gì: {e}", file=sys.stderr)
        return 2
    he = {}
    for g in goi:
        he[g[0]] = he.get(g[0], 0) + 1
    print("Gói từ kho công khai: %d (%s)" % (len(goi), ", ".join(f"{k} {v}" for k, v in sorted(he.items())) or "không có"))
    for t in bo_qua:
        print(f"LƯU Ý  {t}: chưa hỗ trợ loại tệp khoá này, KHÔNG được quét")
    if a.sbom:
        with open(a.sbom, "w", encoding="utf-8") as f:
            json.dump(sbom(goi, os.path.basename(goc), dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")), f, ensure_ascii=False, indent=1)
            f.write("\n")
        print(f"Đã ghi SBOM CycloneDX: {a.sbom}")
    if a.khong_mang:
        return 0
    con, het = mien_tru(goc, dt.date.today())
    for m in het:
        print(f"LƯU Ý  miễn trừ {m} quá hạn, sai khuôn hoặc thiếu lý do: không còn tác dụng")
    try:
        kq = quet(goi, goi_api, con)
    except (OSError, ValueError, KeyError) as e:
        print(f"quet-osv: KHÔNG hỏi được OSV ({type(e).__name__}): chưa biết sạch hay không", file=sys.stderr)
        return 3
    chan = 0
    for m, g, ma, tom, mien in kq:
        chan += m in CHAN and not mien
        print(f"{'MIEN' if mien else m:<9} {g[0]} {g[1]} {g[2]}  {ma}  {tom}\n          ở {', '.join(sorted(goi[g]))}")
    print(f"KẾT QUẢ: {len(kq)} cảnh báo, {chan} thuộc diện chặn.")
    return 1 if a.chan and chan else 0


if __name__ == "__main__":
    sys.exit(main())
