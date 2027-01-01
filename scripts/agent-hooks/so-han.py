#!/usr/bin/env python3
"""So han token nen tang cua MAY (HT1, SECURITY_BASELINE 12.2/12.6) - CHI sieu du lieu, KHONG BAO GIO gia tri.

So: ~/.local/share/tsumind/so-han.tsv (doi bang bien TSU_SO_HAN). Ten tep co y KHONG chua "token"/"secret" de
noleak-guard khong coi la tep bi mat (so chi co ten tep/bien/nen tang/ngay - khong gia tri, khong id token).

Cot (TSV, dong dau la tieu de):
  tep  bien  nen_tang  du_an  quyen_tom_tat  ngay_tao  ngay_het_han  nhac_tao_lai  ghi_chu  ten_hien_thi  trang_quan_ly
`ten_hien_thi` = ten token tren dashboard nen tang (chu du an tim theo ten nay, khong theo ten tep); `trang_quan_ly` =
noi quan ly (vd. "Cloudflare > Manage Account > Account API Tokens" hoac "My Profile > API Tokens"). So cu 9 cot van doc duoc.
Ngay: YYYY-MM-DD hoac DD/MM/YYYY. `ngay_het_han` = `khong-han` (token vo han - can dat han theo 12.6) hoac `khong-ro`.
Nhac tu 3 ngay truoc han (HD-0257), luon tinh tu `ngay_het_han`; cot `nhac_tao_lai` cua so cu bi bo qua.
Mot noi nhac duy nhat: `nhac-han.py` o moi phien, moi may moi ngay mot lan.

Dung:
  python3 so-han.py kiem [--ngay N]        # liet ke dong sap het han (<= N ngay, mac dinh 3) / da het
  python3 so-han.py ics [<tep.ics>]         # sinh lich gop moi dong (mac dinh ~/so-han-tsumind.ics)
  python3 so-han.py them <tep> <bien> <nen_tang> <du_an> <quyen> <ngay_tao> <ngay_het_han> [ghi_chu] [ten_hien_thi]
                         [trang_quan_ly]
Ma thoat `kiem`: 0 = khong co gi can lam, 1 = co dong can nhac.
"""
import sys; sys.dont_write_bytecode = True  # noqa: E702
import datetime as dt
import os
import re

COLS = ["tep", "bien", "nen_tang", "du_an", "quyen_tom_tat", "ngay_tao", "ngay_het_han", "nhac_tao_lai", "ghi_chu",
        "ten_hien_thi", "trang_quan_ly"]
NHAC_TRUOC = 3
# Chuoi giong gia tri bi mat (lien, dai, co ca chu va so; duong dan co "/" khong tinh) - tu choi ghi vao so.
GIONG_BI_MAT = re.compile(r"(?=[A-Za-z_+=-]*[0-9])(?=[0-9_+=-]*[A-Za-z])[A-Za-z0-9_+=-]{32,}")


def duong_dan():
    return os.path.expanduser(os.environ.get("TSU_SO_HAN", "~/.local/share/tsumind/so-han.tsv"))


def doc_ngay(s):
    s = (s or "").strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return dt.datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return None


def doc(path=None):
    """Tra danh sach dong (dict). Tep khong co/hong => []. Khong bao gio nem loi (hook dung)."""
    path = path or duong_dan()
    rows = []
    try:
        with open(path, encoding="utf-8") as f:
            for i, line in enumerate(f):
                line = line.rstrip("\n")
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                parts = line.split("\t")
                if i == 0 and parts[0] == "tep":
                    continue
                parts += [""] * (len(COLS) - len(parts))
                rows.append(dict(zip(COLS, parts[:len(COLS)])))
    except (OSError, UnicodeDecodeError):
        return []
    return rows


def ngay_nhac(r):
    h = doc_ngay(r.get("ngay_het_han"))
    return h - dt.timedelta(days=NHAC_TRUOC) if h else None


def can_nhac(rows, hom_nay=None, ngay=NHAC_TRUOC):
    """[(muc_do, dong, so_ngay_con)] - muc_do: 'HET HAN' | 'SAP HET' | 'HONG' (han khong doc duoc). Token khong han hay khong ro han: khong nhac."""
    hom_nay = hom_nay or dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).date()  # gio Viet Nam, giong nhac-han.py
    out = []
    for r in rows:
        h = doc_ngay(r.get("ngay_het_han"))
        if not h:
            if (r.get("ngay_het_han") or "").strip() not in ("khong-han", "khong-ro"):
                out.append(("HONG", r, None))  # im lang vi so sai trong giong het im lang vi chua toi han
            continue
        con = (h - hom_nay).days
        if con < 0:
            out.append(("HET HAN", r, con))
        elif con <= ngay:
            out.append(("SAP HET", r, con))
    return out


def dong_nhac(items):
    """Dong ngan cho hook: chi ten tep/bien/ngay - khong gia tri."""
    lines = []
    for muc, r, con in items:
        ten = f"`{r['tep']}`" + (f" ({r['bien']})" if r.get("bien") else "") + _noi_tim(r)
        ghi = f" - {r['ghi_chu']}" if r.get("ghi_chu") else ""
        if muc == "HONG":
            lines.append(f"- ⚠ So han co dong khong doc duoc ngay het han: {ten} - sua lai bang `so-han.py them`")
            continue
        ngay = doc_ngay(r["ngay_het_han"]).strftime("%d/%m/%Y")
        if muc == "HET HAN":
            lines.append(f"- ⚠ TOKEN DA HET HAN {-con} ngay ({ngay}): {ten}{ghi}")
        else:
            lines.append(f"- ⚠ Token sap het han ({con} ngay, {ngay}): {ten}{ghi}")
    return [_loc(x) for x in lines]


def _loc(dong):
    """So sua tay khong qua bo loc cua `them`: che chuoi giong bi mat truoc khi in."""
    return GIONG_BI_MAT.sub("[da che]", dong)


def _noi_tim(r):
    """' - dashboard: "<ten>" @ <trang>' khi so co - giup chu du an tim dung token tren nen tang."""
    ten, trang = (r.get("ten_hien_thi") or "").strip(), (r.get("trang_quan_ly") or "").strip()
    if not (ten or trang):
        return ""
    return " - dashboard: " + (f'"{ten}"' if ten else "?") + (f" @ {trang}" if trang else "")


def _ics_escape(s):
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def ics(rows, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    out = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//tsumind//so-han//VI", "CALSCALE:GREGORIAN",
           "X-WR-CALNAME:Han token TsuMIND"]
    for r in rows:
        h = doc_ngay(r.get("ngay_het_han"))
        if not h:
            continue
        nhac = ngay_nhac(r)
        ten = r["tep"] + (f" ({r['bien']})" if r.get("bien") else "")
        mo_ta = (f"Nen tang: {r.get('nen_tang', '')}. Du an: {r.get('du_an', '')}. Quyen: {r.get('quyen_tom_tat', '')}. "
                 f"Het han: {h.strftime('%d/%m/%Y')}.{_noi_tim(r)}. Tao lai token moi, ghi vao tep, sua so-han.tsv. {r.get('ghi_chu', '')}")
        uid_goc = re.sub(r"[^A-Za-z0-9]+", "-", f"{r['tep']}-{r.get('bien', '')}").strip("-").lower()
        su_kien = [("nhac", nhac, f"Tao lai token: {ten}", NHAC_TRUOC), ("het", h, f"HET HAN token: {ten}", 1)]
        for loai, ngay, tieu_de, so_ngay in su_kien:
            if not ngay:
                continue
            out += ["BEGIN:VEVENT", f"UID:{uid_goc}-{loai}-{h.strftime('%Y%m%d')}@so-han.tsumind",
                    f"DTSTAMP:{stamp}", f"DTSTART;VALUE=DATE:{ngay.strftime('%Y%m%d')}",
                    f"DTEND;VALUE=DATE:{(ngay + dt.timedelta(days=1)).strftime('%Y%m%d')}",
                    f"SUMMARY:{_ics_escape(tieu_de)}", f"DESCRIPTION:{_ics_escape(mo_ta)}"]
            if so_ngay > 1:
                out.append(f"RRULE:FREQ=DAILY;COUNT={so_ngay}")
            # bao 09:00 cua chinh ngay do, khong bao som hon moc 3 ngay
            out += ["BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{_ics_escape(tieu_de)}", "TRIGGER:PT9H", "END:VALARM", "END:VEVENT"]
    out.append("END:VCALENDAR")
    return "\r\n".join(out) + "\r\n"


def them(path, vals):
    if len(vals) < 7:
        print(__doc__.strip())
        return 2
    vals = list(vals[:10]) + [""] * (10 - len(vals[:10]))
    tep, bien, nen_tang, du_an, quyen, tao, het, ghi_chu, ten_hien_thi, trang = vals
    for v in vals:
        if "\t" in v or "\n" in v or GIONG_BI_MAT.search(v):
            print("   tu choi: gia tri co tab/xuong dong hoac giong bi mat (so chi ghi sieu du lieu)")
            return 2
    if not (doc_ngay(tao) or tao == "khong-ro") or not (doc_ngay(het) or het in ("khong-han", "khong-ro")):
        print("   ngay khong hop le (YYYY-MM-DD hoac DD/MM/YYYY; ngay tao co the la khong-ro, het han co the la "
              "khong-han/khong-ro)")
        return 2
    try:
        with open(path, encoding="utf-8") as f:
            f.read()
    except FileNotFoundError:
        pass
    except (OSError, UnicodeDecodeError):  # doc() tra rong cho so hong: ghi tiep la xoa het dong cu
        print(f"   tu choi: khong doc duoc so cu {path} - sua hoac doi ten tep do truoc, khong ghi de")
        return 2
    rows = [r for r in doc(path) if not (r["tep"] == tep and r["bien"] == bien)]
    rows.append(dict(zip(COLS, [tep, bien, nen_tang, du_an, quyen, tao, het, "", ghi_chu,
                                ten_hien_thi, trang])))
    os.makedirs(os.path.dirname(path), mode=0o700, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("\t".join(COLS) + "\n")
        for r in rows:
            f.write("\t".join(r.get(c, "") for c in COLS) + "\n")
    os.chmod(tmp, 0o600)
    os.replace(tmp, path)
    print(f"   da ghi {tep} ({bien}) het {het} vao {path}")
    return 0


def main(argv):
    path = duong_dan()
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if argv else 2
    cmd = argv[0]
    if cmd == "kiem":
        n = int(argv[argv.index("--ngay") + 1]) if "--ngay" in argv else NHAC_TRUOC
        rows = doc(path)
        items = can_nhac(rows, ngay=n)
        print(f"So han: {path} ({len(rows)} dong)")
        for line in dong_nhac(items) or ["- khong co token nao can nhac"]:
            print(line)
        return 1 if items else 0
    if cmd == "ics":
        out = os.path.expanduser(argv[1]) if len(argv) > 1 else os.path.expanduser("~/so-han-tsumind.ics")
        rows = doc(path)
        with open(out, "w", encoding="utf-8", newline="") as f:
            f.write(ics(rows))
        print(f"   da sinh {out} ({sum(1 for r in rows if doc_ngay(r.get('ngay_het_han')))} token co han)")
        return 0
    if cmd == "them":
        return them(path, argv[1:])
    print(__doc__.strip())
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
