#!/usr/bin/env bash
#
# check-install-update.sh - cổng CHẶN PHÁT HÀNH: cài theo người dùng vào thư mục TsuMIND + cập nhật một chạm.
#
# Chuẩn: docs/INSTALL_LOCATIONS.md mục 1-3, 7 và docs/APP_INTEGRITY.md mục 2.7, 8.1 (chỉ đạo chủ dự án 09/12/2026, phiếu KN-0049).
# Workflow phát hành của repo con `MUST` chạy cổng này TRƯỚC khi tạo Release/đẩy lên cửa hàng; mã thoát khác 0 = không phát hành.
# check-standards.sh mục 5e cũng gọi cổng này (LƯU Ý tới hạn, sau hạn TRƯỢT).
#
#   .standards/scripts/check-install-update.sh [--root <thư mục repo>]
#
# Kiểm (chỉ đọc, không mạng):
#   A. app-integrity.json: có (khi repo có workflow phát hành hoặc bộ cài), "install_scope" + "silent_update" hợp lệ,
#      "silent_update": true ⇒ "update_gate.silent_test" trỏ tệp có thật (test 6 ca của APP_INTEGRITY.md mục 2.7).
#   B. Inno Setup (*.iss): PrivilegesRequired=lowest, không PrivilegesRequiredOverridesAllowed, DefaultDirName dưới
#      {userpf}|{autopf}\TsuMIND\, lối tắt Start Menu dưới ...\TsuMIND\ (hoặc {group} với DefaultGroupName=TsuMIND), không {common*}.
#   C. NSIS tự viết (*.nsi): RequestExecutionLevel user, InstallDir dưới $LOCALAPPDATA\Programs\TsuMIND\, không
#      SetShellVarContext all, CreateShortCut $SMPROGRAMS chỉ dưới $SMPROGRAMS\TsuMIND\.
#   D. WiX (*.wxs): không perMachine, không ProgramFilesFolder.
#   E. Tauri (tauri.conf.json, tauri.windows.conf.json): không gói "msi", nsis.installMode "currentUser" (hoặc bỏ trống = mặc định),
#      nsis.startMenuFolder "TsuMIND", plugins.updater.windows.installMode "quiet".
# Macro đơn giản (#define X "..." của Inno, !define X "..." của NSIS) được thế trước khi kiểm.
set -euo pipefail

ROOT="."
while [[ $# -gt 0 ]]; do
  case "$1" in
    --root) ROOT="$2"; shift 2 ;;
    -h|--help) sed -n '2,22p' "$0"; exit 0 ;;
    *) echo "tham số lạ: $1" >&2; exit 2 ;;
  esac
done
cd "$ROOT"

exec python3 -I - <<'PY'
import json, os, re, subprocess, sys

loi, ok = [], []
BO_QUA = {".git", ".standards", "node_modules", "target", "build", "dist", "out", "bin", "obj", ".dart_tool", "vendor", "third_party"}

def tep_theo_doi():
    try:
        r = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True)
        ds = [p for p in r.stdout.decode("utf-8", "replace").split("\0") if p]
        if ds:
            return ds
    except Exception:
        pass
    ds = []
    for g, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in BO_QUA]
        ds += [os.path.relpath(os.path.join(g, f)) for f in files]
    return ds

TEP = [p for p in tep_theo_doi() if not any(part in BO_QUA for part in p.split("/")[:-1]) and os.path.isfile(p)]

def doc(p):
    with open(p, encoding="utf-8-sig", errors="replace") as f:
        return f.read()

def the_macro(s, macro, mau):
    for _ in range(5):
        moi = re.sub(mau, lambda m: macro.get(m.group(1), m.group(0)), s)
        if moi == s:
            break
        s = moi
    return s

def bo_ngoac(v):
    v = v.strip()
    return v[1:-1] if len(v) >= 2 and v[0] == v[-1] == '"' else v

# ---------- A. app-integrity.json ----------
REL_RE = re.compile(r"gh release create|action-gh-release|tauri-apps/tauri-action|upload-google-play|goreleaser|electron-builder[^#]*--publish")
rel_wf = [p for p in TEP if re.match(r"\.github/workflows/[^/]+\.ya?ml$", p) and REL_RE.search(doc(p))]
BO_CAI = [p for p in TEP if p.endswith((".iss", ".nsi", ".wxs")) or os.path.basename(p) in ("tauri.conf.json", "tauri.windows.conf.json")]

if os.path.isfile("app-integrity.json"):
    try:
        d = json.loads(doc("app-integrity.json"))
    except Exception as e:
        loi.append(f"app-integrity.json: không đọc được JSON ({e})")
        d = None
    if isinstance(d, dict):
        pf = d.get("platforms") if isinstance(d.get("platforms"), list) else []
        may_tinh = bool(set(pf) & {"windows", "linux", "macos"})
        sc = d.get("install_scope")
        if sc not in ("per-user", "sandbox"):
            loi.append(f'app-integrity.json: "install_scope" = {sc!r} - phải "per-user" (máy tính) hoặc "sandbox" (INSTALL_LOCATIONS.md mục 1)')
        elif sc == "sandbox" and may_tinh:
            loi.append('app-integrity.json: "install_scope" = "sandbox" nhưng "platforms" có máy tính - phải "per-user"')
        su = d.get("silent_update")
        g = d.get("update_gate") if isinstance(d.get("update_gate"), dict) else {}
        if su is True:
            st = g.get("silent_test")
            if not isinstance(st, str) or not st:
                loi.append('app-integrity.json: "silent_update": true mà thiếu "update_gate.silent_test" (test 6 ca, APP_INTEGRITY.md mục 2.7)')
            elif not os.path.exists(st):
                loi.append(f'app-integrity.json: "update_gate.silent_test" trỏ tới {st} - không tồn tại')
        elif not (isinstance(su, dict) and isinstance(su.get("na"), str) and su["na"].strip()):
            loi.append('app-integrity.json: "silent_update" phải là true hoặc {"na": lý do} (cập nhật một chạm, APP_INTEGRITY.md mục 2.7)')
        if not loi:
            ok.append("app-integrity.json: install_scope + silent_update hợp lệ")
elif rel_wf or BO_CAI:
    loi.append(f"thiếu app-integrity.json mà có {'workflow phát hành ' + rel_wf[0] if rel_wf else 'bộ cài ' + BO_CAI[0]} (APP_INTEGRITY.md mục 8.1)")

def bat_buoc_tsumind(gia_tri, goc_hop_le):
    g = gia_tri.replace("/", "\\").lower()
    return any(g.startswith(x.lower() + "\\tsumind\\") or g == x.lower() + "\\tsumind" for x in goc_hop_le)

# ---------- B. Inno Setup ----------
for p in [x for x in TEP if x.endswith(".iss")]:
    raw = doc(p)
    macro = {m.group(1): m.group(2) for m in re.finditer(r'(?im)^\s*#define\s+(\w+)\s+"([^"]*)"', raw)}
    phan, setup, icons = None, {}, []
    for dong in raw.splitlines():
        s = dong.strip()
        if not s or s.startswith(";") or s.startswith("//"):
            continue
        m = re.match(r"^\[(\w+)\]$", s)
        if m:
            phan = m.group(1).lower(); continue
        s = the_macro(s, macro, r"\{#(\w+)\}")
        if phan == "setup" and "=" in s:
            k, v = s.split("=", 1); setup[k.strip().lower()] = bo_ngoac(v)
        elif phan == "icons":
            m = re.search(r'Name:\s*"([^"]+)"', s)
            if m: icons.append(m.group(1))
    l0 = len(loi)
    if setup.get("privilegesrequired", "").lower() != "lowest":
        loi.append(f"{p}: PrivilegesRequired phải là lowest (đang: {setup.get('privilegesrequired', 'không khai = admin')}) - cài theo người dùng, không UAC")
    if "privilegesrequiredoverridesallowed" in setup:
        loi.append(f"{p}: bỏ PrivilegesRequiredOverridesAllowed={setup['privilegesrequiredoverridesallowed']} - cho người dùng chọn cài theo máy (cần UAC)")
    dd = setup.get("defaultdirname", "")
    if not bat_buoc_tsumind(dd, ["{userpf}", "{autopf}", "{localappdata}\\Programs"]):
        loi.append(f"{p}: DefaultDirName={dd or '(trống)'} - phải là {{userpf}}\\TsuMIND\\<Sp> (INSTALL_LOCATIONS.md mục 2)")
    nhom = setup.get("defaultgroupname", "")
    for ic in icons:
        icl = ic.lower()
        if icl.startswith(("{commonprograms}", "{commondesktop}", "{commonstartmenu}", "{commonstartup}")):
            loi.append(f"{p}: lối tắt {ic} nằm ở vùng mọi người dùng - dùng {{autoprograms}}/{{autodesktop}}")
        elif icl.startswith(("{autoprograms}", "{userprograms}")):
            if not re.match(r"(?i)^\{(auto|user)programs\}\\TsuMIND\\", ic):
                loi.append(f"{p}: lối tắt {ic} - phải nằm trong nhóm Start Menu {{autoprograms}}\\TsuMIND\\ (INSTALL_LOCATIONS.md mục 2)")
        elif icl.startswith("{group}") and not re.match(r"(?i)^TsuMIND(\\|$)", nhom):
            loi.append(f"{p}: lối tắt {ic} dùng {{group}} nhưng DefaultGroupName={nhom or '(trống)'} - phải là TsuMIND")
    if len(loi) == l0:
        ok.append(f"{p}: cài theo người dùng vào TsuMIND")

# ---------- C. NSIS tự viết ----------
for p in [x for x in TEP if x.endswith(".nsi")]:
    raw = doc(p)
    macro = {m.group(1): m.group(2) for m in re.finditer(r'(?im)^\s*!define\s+(?:/\w+\s+)?(\w+)\s+"([^"]*)"', raw)}
    dong = [the_macro(d.split(";", 1)[0].strip() if not d.strip().startswith(("#", ";")) else "", macro, r"\$\{(\w+)\}") for d in raw.splitlines()]
    l0 = len(loi)
    rel = [d for d in dong if re.match(r"(?i)^RequestExecutionLevel\s", d)]
    if not rel or any(not re.match(r"(?i)^RequestExecutionLevel\s+user\s*$", d) for d in rel):
        loi.append(f"{p}: phải có RequestExecutionLevel user (đang: {rel[0] if rel else 'không khai = admin'})")
    idir = [d for d in dong if re.match(r"(?i)^InstallDir\s", d)]
    for d in idir or ["InstallDir (trống)"]:
        v = bo_ngoac(d.split(None, 1)[1]) if len(d.split(None, 1)) > 1 else ""
        if not bat_buoc_tsumind(v, ["$LOCALAPPDATA\\Programs"]):
            loi.append(f"{p}: {d} - phải là $LOCALAPPDATA\\Programs\\TsuMIND\\<Sp> (INSTALL_LOCATIONS.md mục 2)")
    if any(re.match(r"(?i)^SetShellVarContext\s+all\b", d) for d in dong):
        loi.append(f"{p}: SetShellVarContext all - cài/lối tắt cho mọi người dùng bị cấm")
    for d in dong:
        m = re.match(r'(?i)^CreateShortCut\s+"?(\$SMPROGRAMS[^"\s]*)', d)
        if m and not bat_buoc_tsumind(m.group(1).rsplit("\\", 1)[0], ["$SMPROGRAMS"]):
            loi.append(f"{p}: lối tắt {m.group(1)} - phải nằm trong $SMPROGRAMS\\TsuMIND\\")
    if len(loi) == l0:
        ok.append(f"{p}: cài theo người dùng vào TsuMIND")

# ---------- D. WiX ----------
for p in [x for x in TEP if x.endswith(".wxs")]:
    raw = doc(p)
    l0 = len(loi)
    if re.search(r'(?i)(Install)?Scope\s*=\s*"perMachine"', raw):
        loi.append(f"{p}: Scope=perMachine - phải perUser")
    if re.search(r"ProgramFiles(64)?Folder", raw):
        loi.append(f"{p}: cài vào ProgramFilesFolder - phải LocalAppDataFolder\\Programs\\TsuMIND\\<Sp>")
    if len(loi) == l0:
        ok.append(f"{p}: không cài theo máy")

# ---------- E. Tauri ----------
for p in [x for x in TEP if os.path.basename(x) in ("tauri.conf.json", "tauri.windows.conf.json")]:
    try:
        d = json.loads(doc(p))
    except Exception as e:
        loi.append(f"{p}: không đọc được JSON ({e})"); continue
    l0 = len(loi)
    b = d.get("bundle") if isinstance(d.get("bundle"), dict) else {}
    tg = b.get("targets", "all")
    tg = [tg] if isinstance(tg, str) else (tg or [])
    if "msi" in tg or "all" in tg:
        loi.append(f'{p}: bundle.targets có {"msi" if "msi" in tg else "all (gồm msi)"} - gói MSI của Tauri cài theo máy; chỉ dùng "nsis" cho Windows')
    co_nsis = "nsis" in tg or "all" in tg
    nsis = ((b.get("windows") or {}).get("nsis") or {}) if isinstance(b.get("windows"), dict) else {}
    if co_nsis or nsis:
        im = nsis.get("installMode", "currentUser")
        if im != "currentUser":
            loi.append(f'{p}: bundle.windows.nsis.installMode = "{im}" - phải "currentUser"')
        if nsis.get("startMenuFolder") != "TsuMIND":
            loi.append(f'{p}: bundle.windows.nsis.startMenuFolder = {nsis.get("startMenuFolder")!r} - phải "TsuMIND" (lối tắt ...\\Programs\\TsuMIND\\)')
    up = (d.get("plugins") or {}).get("updater") if isinstance(d.get("plugins"), dict) else None
    if isinstance(up, dict):
        wm = (up.get("windows") or {}).get("installMode", "passive")
        if wm != "quiet":
            loi.append(f'{p}: plugins.updater.windows.installMode = "{wm}" - phải "quiet" (không cửa sổ trình cài, APP_INTEGRITY.md mục 2.7)')
    if len(loi) == l0:
        ok.append(f"{p}: Tauri cài theo người dùng, Start Menu TsuMIND")

for m in ok:
    print(f"  ĐẠT  {m}")
for m in loi:
    print(f"  TRƯỢT {m}")
if not ok and not loi:
    print("  ĐẠT  không có bộ cài/app-integrity.json - không áp dụng")
sys.exit(1 if loi else 0)
PY
