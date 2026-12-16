#!/usr/bin/env python3
r"""check-lien-ket-github.py - dò liên kết/địa chỉ tới repo/Org GitHub CỦA HỆ trên bề mặt người dùng thấy (PRODUCT_POLICY.md mục 3.10,
ADR-0036, phiếu HD-0220 - chủ dự án 16/12/2026: gỡ mọi liên kết, nút dẫn tới repo/Org GitHub khỏi sản phẩm; giữ repo Public; giữ URL
lớp máy mà updater/winget/Scoop cần và giữ công khai khối lệnh cài sao chép được).

Cách dùng:
    python3 -I check-lien-ket-github.py [--root THƯ_MỤC] [--chu TÊN]... [--bo-qua GLOB]... [--han YYYYMMDD]

Quét tệp git theo dõi (không có git ⇒ duyệt thư mục). Tệp được xét (bề mặt người dùng thấy hoặc mã sinh ra nó):
  - mã giao diện/web/app: *.html *.htm *.astro *.tsx *.jsx *.ts *.js *.mjs *.cjs *.vue *.svelte *.mdx *.dart *.kt *.java *.cs *.xaml
    *.axaml *.swift *.rs;
  - chuỗi app: *.arb, *.resx, `res/values*/strings.xml`, *.json dưới thư mục `l10n/ i18n/ locales/ locale/ lang/ messages/`;
  - nội dung/cửa hàng: *.md, *.txt dưới thư mục `content/ pages/ src/ public/ site/ web/ website/ store/ fastlane/ metadata/`; mọi `security.txt`.
Không xét: README/CONTRIBUTING/SECURITY.md/tài liệu trong repo (*.md ngoài các thư mục trên), `docs/`, `.github/`, `packaging/`, CHANGELOG*, logs/,
.standards/, migrations/, node_modules/, tệp test; manifest, tệp khai JSON (`tauri.conf.json`, `app-integrity.json`, `network-egress.json`,
`package.json`), *.ps1, *.sh, *.py, *.yml - đó là lớp máy (ADR-0036 mục 2 điểm 2).

Mỗi dòng khớp là một VI PHẠM (`<chủ>` = mọi org/tài khoản của hệ, mặc định DS_CHU dưới đây, `--chu` thêm):
  A. URL `github.com/<chủ>`, `raw.githubusercontent.com/<chủ>`, `codeload.github.com/<chủ>`, `api.github.com/repos/<chủ>`, `<chủ>.github.io`.
  B. Chuỗi `<chủ>/<repo>` đứng riêng trong dấu nháy (vd. `repo: 'tsumind-org/tsucwico'`).
  C. URL ghép (LO-0043): `github.com/${...}`, `github.com/' + x`, `github.com/" + x`, `github.com/{x}`; hằng tên chủ
     (`ORG = 'tsumind-org'`, `owner: "TsuGameLabs"` - tên có org/owner/chu/account).
Không tính (tự động):
  - dòng chỉ là chú thích trong mã (`//`, `/*`, `* `, `*/`) - không áp cho *.md, *.txt, *.mdx, *.html, *.arb, *.resx;
  - dòng là lệnh cài sao chép được (`scoop bucket add`, `winget install`, `brew tap`, `irm ... | iex`...) KHÔNG có `href` (PRODUCT_POLICY 3.10
    điểm 3, chủ dự án 16/12/2026); URL git hoặc tên bucket/tap (`[github.com/]<chủ>/scoop-bucket`, `<chủ>/homebrew-tap`) trên dòng KHÔNG có `href`
    (hằng dựng lệnh cài).
Miễn trừ theo dòng (đặt trên chính dòng hoặc dòng ngay trước):
  - `GHLINK-MAY: <URL dùng vào việc gì>` - lớp máy (updater, tải tệp, API build), vĩnh viễn; thiếu lý do (< 8 ký tự) = VI PHẠM.
  - `GHLINK-EXCEPTION: <lý do> hạn DD/MM/YYYY` - chưa kịp đổi; BẮT BUỘC có hạn; thiếu hạn, quá hạn, hạn sai mẫu = VI PHẠM.
Miễn trừ theo tệp: `.standards-lien-ket-github-bo-qua` ở gốc repo, mỗi dòng `<glob>[ :: <chuỗi>]  # <lý do>`; lý do bắt đầu `máy:` (lớp máy,
vĩnh viễn) hoặc có `hạn DD/MM/YYYY` (tạm). Thiếu cả hai, quá hạn, glob chỉ gồm ký tự đại diện, chuỗi không chứa tên chủ = VI PHẠM.
Cổng in LƯU Ý số tệp/dòng được miễn (miễn trừ không bao giờ vô hình).

--han YYYYMMDD: trước ngày này có vi phạm ⇒ mã 3 (LƯU Ý); từ ngày này ⇒ mã 1 (TRƯỢT). Ngày hôm nay chỉ ghi đè được bằng STANDARDS_TODAY
khi STANDARDS_TEST=1 (kiểm thử).

Mã thoát: 0 đạt, 1 có vi phạm (TRƯỢT), 2 lỗi dùng, 3 có vi phạm nhưng chưa tới --han (LƯU Ý).
"""
from __future__ import annotations

import argparse
import fnmatch
import os
import re
import subprocess
import sys
import unicodedata
from datetime import date
from pathlib import Path, PurePosixPath

DS_CHU = ("tsumind-org", "tsudev-org", "tsudev-tsudev", "tsumind-tsudev", "nguyentrangtinhsu", "TsuGameLabs", "TsuTmyLINK")
LENH_CAI = re.compile(
    r"\bwinget\s+(install|upgrade)\b|\bscoop\s+(install|bucket\s+add)\b|\bapt(-get)?\s+install\b|\b(dnf|yum|zypper)\s+install\b"
    r"|\bbrew\s+(install|tap)\b|\bchoco\s+install\b|\b(irm|iwr|Invoke-RestMethod|Invoke-WebRequest)\b.*\|\s*iex\b|\b(curl|wget)\b.*\|\s*(sudo\s+)?(ba)?sh\b",
    re.I,
)
HREF = re.compile(r"\bhref\b|\bxlink:href\b|<a\s|\bLink\b|\blaunchUrl\b|\bopenUrl\b|\bopen_url\b|\bLaunchUriAsync\b", re.I)
URL_GHEP = re.compile(r"github\.com/(?:\$\{|\{|['\"`]\s*\+|['\"`]\s*\.\.|['\"`]\s*\.\s)", re.I)
HAN_MIEN = re.compile(r"\bhạn\s{0,20}:?\s{0,20}(\d{1,2})/(\d{1,2})/(\d{4})(?!\d)", re.I)
HAN_SAI = re.compile(r"(?<!giới )(?<!gioi )\bh[ạa]n\b\D{0,20}(?:\d{1,4}[./\-]\d{1,2}|20\d\d)", re.I)
TACH_LY_DO = re.compile(r"\s+#\s+")
MAY = re.compile(r"GHLINK-MAY\s*:\s*(.*)")
NGOAI_LE = re.compile(r"GHLINK-EXCEPTION\s*:\s*(.*)")

DUOI_MA = {".html", ".htm", ".astro", ".tsx", ".jsx", ".ts", ".js", ".mjs", ".cjs", ".vue", ".svelte", ".mdx", ".dart", ".kt", ".java",
           ".cs", ".xaml", ".axaml", ".swift", ".rs", ".arb", ".resx"}
TM_CHUOI = {"l10n", "i18n", "locales", "locale", "lang", "messages"}
TM_NOI_DUNG = {"content", "pages", "src", "public", "site", "web", "website", "store", "fastlane", "metadata"}
BO_THU_MUC = ("logs/", "docs/", ".github/", ".standards/", "migrations/", "node_modules/", ".git/", "packaging/")
# Tài liệu nằm trong repo (đã ở trên GitHub) - bỏ ở mọi cấp, kể cả `website/README.md`.
TEN_BO = re.compile(r"^(README|CONTRIBUTING|SECURITY|CODE_OF_CONDUCT|AGENTS|CLAUDE)([._-][^/]*)?\.(md|txt)$|^CHANGELOG", re.I)
TEST_RE = re.compile(r"(^|/)(tests?|__tests__|test_driver|integration_test)/|[._](test|spec)\.[A-Za-z0-9]+$|(^|/)tests?\.rs$|_tests?\.(rs|dart|py)$")
TOI_DA = 2_000_000
# Dòng chỉ là chú thích trong mã (người dùng không thấy). Không áp cho *.md/*.txt/*.mdx (`* ` là gạch đầu dòng hiển thị).
CHU_THICH = re.compile(r"^\s*(//|/\*|\*/|\*(\s|$)|<!--)")
DUOI_CHU_THICH = DUOI_MA - {".mdx", ".arb", ".resx", ".html", ".htm"}
TEP_BO_QUA = ".standards-lien-ket-github-bo-qua"


def mau(chu: list[str]) -> dict[str, re.Pattern]:
    c = "|".join(re.escape(x) for x in chu)
    return {
        "A": re.compile(
            rf"(?<![\w.-])(?:www\.)?(?:github\.com|raw\.githubusercontent\.com|codeload\.github\.com|api\.github\.com/repos)/(?:{c})(?![\w-])"
            rf"|(?<![\w.-])(?:{c})\.github\.io(?![\w-])",
            re.I,
        ),
        "B": re.compile(rf"([\"'`])(?:{c})/[\w.-]+/?\1", re.I),
        "C": re.compile(rf"\b\w*(?:org|owner|chu|account)\w*[\"']?\s*[:=]\s*([\"'`])(?:{c})\1", re.I),
        "BUCKET": re.compile(rf"(?:github\.com/)?(?:{c})/(?:scoop-bucket|homebrew-tap)(?:\.git)?(?![\w.-])", re.I),
        "CHU": re.compile(rf"(?<![\w-])(?:{c})(?![\w-])", re.I),
    }


def ds_tep(root: Path) -> list[str]:
    try:
        r = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True)
        return [p for p in r.stdout.decode("utf-8", "replace").split("\0") if p]
    except (OSError, subprocess.CalledProcessError):
        out = []
        for d, dirs, files in os.walk(root):
            dirs[:] = [x for x in dirs if x not in {".git", "node_modules"}]
            for f in files:
                out.append(Path(d, f).relative_to(root).as_posix())
        return out


def duoc_xet(rel: str) -> bool:
    pp = PurePosixPath(rel)
    ten, duoi, cha = pp.name, pp.suffix.lower(), [x.lower() for x in pp.parts[:-1]]
    if TEN_BO.match(ten) and ten.lower() != "security.txt":
        return False
    p = "/" + rel
    if any(p.startswith("/" + t) or ("/" + t) in p for t in BO_THU_MUC):
        return False
    if TEST_RE.search(rel):
        return False
    if ten.lower() == "security.txt":
        return True
    if duoi in DUOI_MA:
        return True
    if duoi == ".json" and any(x in TM_CHUOI for x in cha):
        return True
    if ten == "strings.xml" and cha and cha[-1].startswith("values"):
        return True
    if duoi in (".md", ".txt") and any(x in TM_NOI_DUNG for x in cha):
        return True
    return False


def hom_nay() -> str:
    st = os.environ.get("STANDARDS_TODAY", "")
    if os.environ.get("STANDARDS_TEST") == "1" and re.fullmatch(r"[0-9]{8}", st):
        return st
    return date.today().strftime("%Y%m%d")


def han_hop_le(ly_do: str) -> str:
    """'' nếu có hạn đúng mẫu và chưa qua; ngược lại trả lời lỗi."""
    ly_do = unicodedata.normalize("NFC", ly_do)
    if HAN_SAI.search(HAN_MIEN.sub(" ", ly_do)):
        return "hạn sai mẫu (viết `hạn DD/MM/YYYY`)"
    ds = HAN_MIEN.findall(ly_do)
    if not ds:
        return "thiếu `hạn DD/MM/YYYY`"
    for d, m, y in ds:
        try:
            if date(int(y), int(m), int(d)).strftime("%Y%m%d") < hom_nay():
                return "đã quá hạn"
        except ValueError:
            return "ngày hạn không tồn tại"
    return ""


def xet_dau(dong: str) -> tuple[bool, str]:
    """(được miễn, lỗi của dấu miễn trừ) cho một dòng có thể mang dấu."""
    m = MAY.search(dong)
    if m:
        ly_do = re.sub(r"(-->|\*/|\}|#>)\s*$", "", m.group(1)).strip()
        return (True, "") if len(ly_do) >= 8 else (False, "`GHLINK-MAY:` thiếu lý do (URL dùng vào việc gì)")
    m = NGOAI_LE.search(dong)
    if m:
        loi = han_hop_le(m.group(1))
        return (True, "") if not loi else (False, f"`GHLINK-EXCEPTION:` {loi}")
    return False, ""


def doc_bo_qua(root: Path, m_chu: re.Pattern) -> tuple[list[str], list[str]]:
    f = root / TEP_BO_QUA
    if not f.is_file() or f.is_symlink():
        return [], []
    globs, loi = [], []
    try:
        noi_dung = f.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return [], [f"{TEP_BO_QUA}: không đọc được ({e.strerror})"]
    for i, dong in enumerate(noi_dung.splitlines(), 1):
        dong = dong.strip()
        if not dong or dong.startswith("#"):
            continue
        phan = TACH_LY_DO.split(dong, maxsplit=1)
        g, ly_do = phan[0], (phan[1] if len(phan) > 1 else "").strip()
        if not ly_do:
            loi.append(f"{TEP_BO_QUA}:{i}: miễn trừ thiếu lý do (viết `<glob>  # máy: <lý do>` hoặc `# <lý do> hạn DD/MM/YYYY`): {dong[:160]}")
            continue
        if not re.match(r"máy\s*:\s*\S{3,}", unicodedata.normalize("NFC", ly_do), re.I):
            l2 = han_hop_le(ly_do)
            if l2:
                loi.append(f"{TEP_BO_QUA}:{i}: miễn trừ tạm {l2} (lớp máy thì viết `# máy: <lý do>`): {dong[:160]}")
                continue
        mau_g, co_chuoi, chuoi = (x.strip() for x in g.partition("::"))
        if co_chuoi and (not mau_g or not m_chu.search(chuoi)):
            loi.append(f"{TEP_BO_QUA}:{i}: chuỗi miễn trừ phải chứa tên chủ GitHub của hệ: {g[:80]}")
            continue
        if not mau_g.strip("*?/.[]"):
            loi.append(f"{TEP_BO_QUA}:{i}: glob quá rộng (tắt cả cổng) - ghi thư mục/tệp cụ thể: {g[:80]}")
            continue
        globs.append(g)
    return globs, loi


MO_TA = {
    "A": "liên kết tới GitHub của hệ",
    "B": "địa chỉ `<chủ>/<repo>` của hệ",
    "C": "URL GitHub ghép từ hằng/tên chủ",
}


def vi_pham_dong(dong: str, m: dict[str, re.Pattern]) -> str | None:
    """Loại vi phạm của một dòng (sau khi bỏ phần được phép), None nếu sạch."""
    co_href = bool(HREF.search(dong))
    con = dong
    if not co_href:
        if LENH_CAI.search(con):
            return None
        con = m["BUCKET"].sub(" ", con)
    for k in ("A", "B"):
        if m[k].search(con):
            return k
    if URL_GHEP.search(con) or m["C"].search(con):
        return "C"
    return None


def quet(root: Path, chu: list[str], bo_qua: list[str]) -> tuple[list[str], int, int]:
    m = mau(chu)
    tep_globs, vi_pham = doc_bo_qua(root, m["CHU"])
    bo_qua = list(bo_qua) + tep_globs
    ca_tep = [g for g in bo_qua if "::" not in g]
    theo_chuoi = [tuple(x.strip() for x in g.split("::", 1)) for g in bo_qua if "::" in g]
    so_tep, so_dong = 0, 0
    for rel in sorted(ds_tep(root)):
        if not duoc_xet(rel):
            continue
        if any(fnmatch.fnmatch(rel, g) for g in ca_tep):
            so_tep += 1
            continue
        f = root / rel
        try:
            if not f.is_file() or f.is_symlink() or f.stat().st_size > TOI_DA:
                continue
            text = f.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if not re.search(r"github|" + "|".join(re.escape(x) for x in chu), text, re.I):
            continue
        mien = [c for g, c in theo_chuoi if fnmatch.fnmatch(rel, g)]
        dong_ds = text.splitlines()
        bo_chu_thich = PurePosixPath(rel).suffix.lower() in DUOI_CHU_THICH
        for i, dong in enumerate(dong_ds, 1):
            if bo_chu_thich and CHU_THICH.match(dong):
                continue
            con = dong
            for c in mien:
                if c in con:
                    con = con.replace(c, " ")
                    so_dong += 1
            k = vi_pham_dong(con, m)
            if k is None:
                continue
            duoc, loi = xet_dau(dong)
            if not duoc and not loi and i > 1:
                duoc, loi = xet_dau(dong_ds[i - 2])
            if duoc:
                so_dong += 1
                continue
            vi_pham.append(f"{rel}:{i}: {MO_TA[k]}{' - ' + loi if loi else ''}: {dong.strip()[:160]}")
    return vi_pham, so_tep, so_dong


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Dò liên kết GitHub của hệ trên bề mặt người dùng thấy (ADR-0036, HD-0220)")
    ap.add_argument("--root", default=".")
    ap.add_argument("--chu", action="append", default=[])
    ap.add_argument("--bo-qua", action="append", default=[])
    ap.add_argument("--han", default="")
    try:
        a = ap.parse_args(argv)
    except SystemExit:
        return 2
    root = Path(a.root)
    if not root.is_dir():
        print(f"LỖI: --root {a.root} không phải thư mục", file=sys.stderr)
        return 2
    if a.han and not re.fullmatch(r"[0-9]{8}", a.han):
        print(f"LỖI: --han {a.han} phải dạng YYYYMMDD", file=sys.stderr)
        return 2
    if any(not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}", c) for c in a.chu):
        print("LỖI: --chu phải là tên tài khoản/org GitHub hợp lệ", file=sys.stderr)
        return 2
    vp, so_tep, so_dong = quet(root, list(DS_CHU) + a.chu, a.bo_qua)
    if so_tep or so_dong:
        print(f"LƯU Ý miễn trừ: {so_tep} tệp ({TEP_BO_QUA}/--bo-qua), {so_dong} dòng (GHLINK-MAY/GHLINK-EXCEPTION/`:: chuỗi`)")
    for v in vp:
        print(f"VI PHẠM {v}")
    if vp:
        print(f"{len(vp)} dòng còn dẫn tới GitHub của hệ trên bề mặt người dùng thấy (PRODUCT_POLICY.md mục 3.10, ADR-0036, HD-0220)")
        return 3 if a.han and hom_nay() < a.han else 1
    print("ĐẠT không còn liên kết GitHub của hệ trên bề mặt người dùng thấy")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
