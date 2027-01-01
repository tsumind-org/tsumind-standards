#!/usr/bin/env bash
#
# test-check-install-update.sh - kiểm thử check-install-update.sh (KN-0049: cổng chặn phát hành cài theo người dùng vào TsuMIND).
#
# Dựng repo giả trong thư mục tạm, mỗi ca một bộ tệp; ca "dat" phải thoát 0, ca "truot" phải thoát 1 và in đúng chuỗi.
#
#   ./scripts/test-check-install-update.sh        # mã thoát khác 0 = có ca sai
set -euo pipefail

GATE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/check-install-update.sh"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
FAILED=0
N=0

AI_OK='{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"test":"t.dart","silent_test":"t.dart","badge":{"na":"CLI"}},"install_scope":"per-user","silent_update":true}'

# ca <tên> <dat|truot> <chuỗi bắt buộc hoặc rỗng> ; tệp đã dựng sẵn trong $R
moi() { N=$((N + 1)); R="$TMP/r$N"; mkdir -p "$R"; git -C "$R" init -q; : > "$R/t.dart"; }
ca() {
  git -C "$R" add -A >/dev/null 2>&1 || true
  local out rc=0; out="$(bash "$GATE" --root "$R" ${THAM_SO:-} 2>&1)" || rc=$?
  local ok=1
  if [[ $2 == dat && $rc != 0 ]]; then ok=0; fi
  if [[ $2 == truot && $rc != 1 ]]; then ok=0; fi
  if [[ -n "$3" ]] && ! grep -qF -- "$3" <<< "$out"; then ok=0; fi
  if [[ $ok == 1 ]]; then echo "  ĐÚNG $1"; else echo "  SAI   $1 (mã $rc)"; echo "$out" | sed 's/^/      /'; FAILED=1; fi
}

moi; ca "repo trống - không áp dụng" dat "không áp dụng"

moi; mkdir -p "$R/.github/workflows"; printf 'jobs:\n  r:\n    steps:\n      - run: gh release create v1\n' > "$R/.github/workflows/rel.yml"
ca "workflow phát hành thiếu app-integrity.json" truot "thiếu app-integrity.json"

moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"; ca "app-integrity.json đủ" dat "install_scope + silent_update hợp lệ"

moi; printf '%s\n' "$AI_OK" | sed 's/,"silent_test":"t.dart"//' > "$R/app-integrity.json"; ca "silent_update true thiếu silent_test" truot "silent_test"
moi; printf '%s\n' "$AI_OK" | sed 's/"silent_test":"t.dart"/"silent_test":"khong-co.dart"/' > "$R/app-integrity.json"; ca "silent_test trỏ tệp không có" truot "không tồn tại"
moi; printf '%s\n' "$AI_OK" | sed 's/"per-user"/"per-machine"/' > "$R/app-integrity.json"; ca "install_scope per-machine" truot "install_scope"
moi; printf '%s\n' "$AI_OK" | sed 's/"silent_update":true/"silent_update":{"na":"chỉ App Store"}/' > "$R/app-integrity.json"; ca "silent_update na có lý do" dat ""

# ---- Inno Setup ----
ISS_OK='#define Sp "TsuMau"
[Setup]
AppName={#Sp}
DefaultDirName={userpf}\TsuMIND\{#Sp}
DefaultGroupName=TsuMIND
PrivilegesRequired=lowest
[InstallDelete]
Type: files; Name: "{autoprograms}\Tsu Mau cu.lnk"
[Icons]
Name: "{autoprograms}\TsuMIND\{#Sp}"; Filename: "{app}\a.exe"
Name: "{group}\Gỡ {#Sp}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#Sp}"; Filename: "{app}\a.exe"'
iss() { moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"; printf '%s\n' "$1" > "$R/setup.iss"; }
iss "$ISS_OK"; ca "Inno đúng chuẩn (macro, {group}=TsuMIND, InstallDelete cũ)" dat "setup.iss: cài theo người dùng"
iss "$(sed 's/{userpf}/{autopf}/' <<< "$ISS_OK")"; ca "Inno {autopf}\\TsuMIND với lowest" dat ""
iss "$(sed 's/^PrivilegesRequired=lowest/;PrivilegesRequired=lowest/' <<< "$ISS_OK")"; ca "Inno lowest bị chú thích" truot "PrivilegesRequired phải là lowest"
iss "$(sed 's/^PrivilegesRequired=lowest/PrivilegesRequired=admin/' <<< "$ISS_OK")"; ca "Inno admin" truot "đang: admin"
iss "$(sed 's/^PrivilegesRequired=lowest$/PrivilegesRequired=lowest\nPrivilegesRequiredOverridesAllowed=dialog/' <<< "$ISS_OK")"; ca "Inno cho chọn cài theo máy" truot "PrivilegesRequiredOverridesAllowed"
iss "$(sed 's/TsuMIND\\{#Sp}$/{#Sp}/' <<< "$ISS_OK")"; ca "Inno DefaultDirName ngoài TsuMIND" truot "DefaultDirName={userpf}\\TsuMau"
iss "$(sed 's/{userpf}\\TsuMIND/{autopf}\\TsuMINDX/' <<< "$ISS_OK")"; ca "Inno tiền tố TsuMINDX không được tính" truot "DefaultDirName"
iss "$(sed 's/{autoprograms}\\TsuMIND\\{#Sp}/{autoprograms}\\{#Sp}/' <<< "$ISS_OK")"; ca "Inno lối tắt gốc Start Menu" truot "lối tắt {autoprograms}\\TsuMau"
iss "$(sed 's/^DefaultGroupName=TsuMIND/DefaultGroupName=TsuMau/' <<< "$ISS_OK")"; ca "Inno {group} khác TsuMIND" truot "DefaultGroupName=TsuMau"
iss "$(sed 's/{autodesktop}/{commondesktop}/' <<< "$ISS_OK")"; ca "Inno lối tắt mọi người dùng" truot "vùng mọi người dùng"

# ---- NSIS ----
NSI_OK='!define COMPANY "TsuMIND"
!define PRODUCT "TsuMau"
RequestExecutionLevel user ; theo người dùng
InstallDir "$LOCALAPPDATA\Programs\${COMPANY}\${PRODUCT}"
Section
  CreateDirectory "$SMPROGRAMS\${COMPANY}"
  CreateShortCut "$SMPROGRAMS\${COMPANY}\${PRODUCT}.lnk" "$INSTDIR\a.exe"
SectionEnd'
nsi() { moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"; printf '%s\n' "$1" > "$R/a.nsi"; }
nsi "$NSI_OK"; ca "NSIS đúng chuẩn (macro)" dat "a.nsi: cài theo người dùng"
nsi "$(sed 's/^RequestExecutionLevel user.*/RequestExecutionLevel admin/' <<< "$NSI_OK")"; ca "NSIS admin" truot "RequestExecutionLevel"
nsi "$(sed '/^RequestExecutionLevel/d' <<< "$NSI_OK")"; ca "NSIS không khai mức quyền" truot "phải khai tường minh"
nsi "$(sed 's/\$LOCALAPPDATA\\Programs/$PROGRAMFILES64/' <<< "$NSI_OK")"; ca "NSIS Program Files" truot "InstallDir"
nsi "$(printf '%s\nSetShellVarContext all' "$NSI_OK")"; ca "NSIS SetShellVarContext all" truot "SetShellVarContext all"
nsi "$(sed 's/CreateShortCut "\$SMPROGRAMS\\${COMPANY}\\/CreateShortCut "$SMPROGRAMS\\/' <<< "$NSI_OK")"; ca "NSIS lối tắt gốc Start Menu" truot "lối tắt"

# ---- WiX ----
moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"; printf '<Package Scope="perMachine"><StandardDirectory Id="ProgramFiles6432Folder"/></Package>\n' > "$R/a.wxs"
ca "WiX perMachine" truot "Scope=\"perUser\""

# ---- Tauri ----
TAURI_OK='{"bundle":{"targets":["nsis"],"windows":{"nsis":{"installMode":"currentUser","startMenuFolder":"TsuMIND"}}},"plugins":{"updater":{"windows":{"installMode":"quiet"}}}}'
tau() { moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"; mkdir -p "$R/src-tauri"; printf '%s\n' "$1" > "$R/src-tauri/tauri.conf.json"; }
tau "$TAURI_OK"; ca "Tauri đúng chuẩn" dat "Tauri cài theo người dùng"
tau "$(sed 's/"currentUser"/"perMachine"/' <<< "$TAURI_OK")"; ca "Tauri perMachine" truot "perMachine"
tau "$(sed 's/"targets":\["nsis"\]/"targets":["msi","nsis"]/' <<< "$TAURI_OK")"; ca "Tauri gói msi" truot "msi"
tau "$(sed 's/"targets":\["nsis"\],//' <<< "$TAURI_OK")"; ca "Tauri targets mặc định all" truot "all (gồm msi)"
tau "$(sed 's/"TsuMIND"/"tsudev"/' <<< "$TAURI_OK")"; ca "Tauri startMenuFolder sai" truot "startMenuFolder"
tau "$(sed 's/"quiet"/"passive"/' <<< "$TAURI_OK")"; ca "Tauri updater passive" truot "quiet"
tau '{"bundle":{"targets":["nsis"]'; ca "Tauri JSON hỏng" truot "không đọc được JSON"

# ---- Rà opus PR #364: ca báo nhầm / lọt ----
iss "$(sed 's/^#define Sp "TsuMau"/#define Sp = "TsuMau"/' <<< "$ISS_OK")"; ca "Inno #define có dấu =" dat ""
iss "$(sed 's/Name: "{autoprograms}\\TsuMIND\\{#Sp}"/Name: {autoprograms}\\{#Sp}/' <<< "$ISS_OK")"; ca "Inno Name không ngoặc kép vẫn bị kiểm" truot "lối tắt {autoprograms}\\TsuMau"
iss "$(sed 's/{autodesktop}/{userstartmenu}/' <<< "$ISS_OK")"; ca "Inno gốc Start Menu {userstartmenu}" truot "gốc Start Menu"
moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"; mkdir -p "$R/inc"
printf '[Setup]\nAppName=X\n#include "inc/chung.iss"\n' > "$R/main.iss"
printf 'DefaultDirName={userpf}\\TsuMIND\\X\nPrivilegesRequired=lowest\n' > "$R/inc/chung.iss"
ca "Inno #include mảnh ghép gộp vào tệp chính" dat "main.iss: cài theo người dùng"
printf 'PrivilegesRequiredOverridesAllowed=dialog\n' >> "$R/inc/chung.iss"; ca "Inno lỗi nằm trong tệp #include" truot "PrivilegesRequiredOverridesAllowed"

nsi "$(sed 's/^!define COMPANY "TsuMIND"/!define COMPANY TsuMIND/' <<< "$NSI_OK")"; ca "NSIS !define không ngoặc" dat ""
nsi "$(sed 's/^RequestExecutionLevel user ; theo người dùng/RequestExecutionLevel user # theo người dùng\n\/* SetShellVarContext all *\//' <<< "$NSI_OK")"; ca "NSIS chú thích # và \/* *\/ không tính" dat ""
nsi "$NSI_OK"; printf 'SetShellVarContext all\n' > "$R/hooks.nsh"; ca "NSIS .nsh có SetShellVarContext all" truot "hooks.nsh: SetShellVarContext all"

WXS4_OK='<Wix><Package Name="X" Scope="perUser"><StandardDirectory Id="LocalAppDataFolder"><Directory Id="P" Name="Programs"><Directory Id="T" Name="TsuMIND"/></Directory></StandardDirectory></Package></Wix>'
wxs() { moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"; printf '%s\n' "$1" > "$R/a.wxs"; }
wxs "$WXS4_OK"; ca "WiX v4 perUser + TsuMIND" dat "WiX cài theo người dùng"
wxs "$(sed 's/ Scope="perUser"//' <<< "$WXS4_OK")"; ca "WiX v4 không khai Scope (mặc định perMachine)" truot 'Scope="perUser"'
wxs "$(sed 's/LocalAppDataFolder/ProgramFiles6432Folder/' <<< "$WXS4_OK")"; ca "WiX ProgramFiles6432Folder" truot "ProgramFiles"
wxs "$(sed 's/Name="TsuMIND"/Name="TsuMau"/' <<< "$WXS4_OK")"; ca "WiX thiếu thư mục TsuMIND" truot 'Name="TsuMIND"'
wxs '<Wix><Product Id="*"><Package InstallerVersion="500" InstallPrivileges="elevated"/><Directory Id="T" Name="TsuMIND"/></Product></Wix>'; ca "WiX v3 không InstallScope + elevated" truot "InstallPrivileges"
printf '<Wix><Fragment><Directory Id="X"/></Fragment></Wix>\n' > "$R/frag.wxs"; ca "WiX mảnh Fragment không bị bắt khai Scope" truot "a.wxs"

tau "$(sed 's/"targets":\["nsis"\],//' <<< "$TAURI_OK")"; printf '{"bundle":{"targets":["nsis"]}}\n' > "$R/src-tauri/tauri.windows.conf.json"
ca "Tauri tệp windows đè targets thành nsis" dat "Tauri cài theo người dùng"
tau "$TAURI_OK"; printf '{"plugins":{"updater":{"windows":{"installMode":"passive"}}}}\n' > "$R/src-tauri/tauri.windows.conf.json"
ca "Tauri tệp windows đè updater passive" truot "quiet"
moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"; mkdir -p "$R/src-tauri"; printf '%s\n' "$TAURI_OK" > "$R/src-tauri/tauri.conf.json"; printf '{bundle:{targets:"msi"}}\n' > "$R/src-tauri/tauri.windows.conf.json5"
ca "Tauri JSON5 chưa đọc được thì TRƯỢT" truot "chưa được cổng đọc"
tau '{"bundle":{"targets":["nsis"],"windows":{"nsis":"x"}},"plugins":{"updater":{"windows":1}}}'; ca "Tauri kiểu lạ không traceback" truot "startMenuFolder"
moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"; ln -s /etc/hostname "$R/ngoai.nsi"; ca "symlink ra ngoài repo bị bỏ qua" dat ""

# ---- Ngoại lệ per-machine (INSTALL_LOCATIONS.md mục 1A, XD-0059) ----
MF_ADMIN='<assembly><trustInfo><security><requestedPrivileges><requestedExecutionLevel level="requireAdministrator" uiAccess="false"/></requestedPrivileges></security></trustInfo></assembly>'
AI_PM='{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"test":"t.dart","silent_test":"t.dart","badge":{"na":"CLI"}},"install_scope":"per-machine","admin_required":{"reason":"quét hệ thống cần quản trị","manifest":"app.manifest"},"silent_update":true}'
CSPROJ='<Project><PropertyGroup><ApplicationManifest>app.manifest</ApplicationManifest></PropertyGroup></Project>'
pm() { moi; printf '%s\n' "${2:-$AI_PM}" > "$R/app-integrity.json"; printf '%s\n' "${3:-$MF_ADMIN}" > "$R/app.manifest"; printf '%s\n' "$CSPROJ" > "$R/a.csproj"; printf '%s\n' "$1" > "$R/setup.iss"; }
ISS_PM='[Setup]
DefaultDirName={autopf}\TsuMIND\TsuMau
DefaultGroupName=TsuMIND
PrivilegesRequired=admin
[Icons]
Name: "{commonprograms}\TsuMIND\TsuMau"; Filename: "{app}\a.exe"'
pm "$ISS_PM"; ca "per-machine Inno admin + Program Files đúng" dat "setup.iss: cài theo máy"
pm "$(sed 's/=admin/=lowest/' <<< "$ISS_PM")"; ca "per-machine nhưng Inno lowest" truot "phải là admin"
pm "$(sed 's/{autopf}/{userpf}/' <<< "$ISS_PM")"; ca "per-machine nhưng thư mục theo người dùng" truot "Program Files"
pm "$ISS_PM" "$(sed 's/,"manifest":"app.manifest"//' <<< "$AI_PM")"; ca "per-machine thiếu manifest" truot "admin_required.manifest"
pm "$ISS_PM" "$(sed 's/"admin_required":{[^}]*},//' <<< "$AI_PM")"; ca "per-machine thiếu admin_required" truot "admin_required"
pm "$ISS_PM" "" '<assembly><requestedExecutionLevel level="asInvoker"/></assembly>'; ca "per-machine nhưng manifest không đòi quản trị" truot "requireAdministrator"
pm "$ISS_PM" "$(sed 's/"windows"/"windows","linux"/' <<< "$AI_PM")"; ca "per-machine có nền tảng ngoài Windows" truot "chỉ cho"
pm2() { moi; printf '%s\n' "$AI_PM" > "$R/app-integrity.json"; printf '%s\n' "$MF_ADMIN" > "$R/app.manifest"; printf '%s\n' "$CSPROJ" > "$R/a.csproj"; }
pm2
printf '!define SP "TsuMau"\nRequestExecutionLevel admin\nInstallDir "$PROGRAMFILES64\\TsuMIND\\${SP}"\nSetShellVarContext all\nCreateShortCut "$SMPROGRAMS\\TsuMIND\\${SP}.lnk" "$INSTDIR\\a.exe"\n' > "$R/s.nsi"
ca "per-machine NSIS admin + PROGRAMFILES64" dat "theo máy (Program Files)"
sed -i 's/admin$/user/' "$R/s.nsi"; ca "per-machine NSIS user" truot "RequestExecutionLevel admin"
pm2
printf '<Wix><Package Scope="perMachine"><StandardDirectory Id="ProgramFiles64Folder"><Directory Id="T" Name="TsuMIND"/></StandardDirectory></Package></Wix>\n' > "$R/a.wxs"
ca "per-machine WiX perMachine + ProgramFiles64Folder" dat "WiX cài theo máy"
mkdir -p "$R/src-tauri"; printf '{"bundle":{"targets":["nsis"]}}\n' > "$R/src-tauri/tauri.conf.json"; ca "per-machine Tauri currentUser bị từ chối" truot 'phải "perMachine"'

# ---- XD-0066: nâng quyền theo yêu cầu (runas) + Tauri cài theo máy ----
AI_RA='{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"test":"t.dart","silent_test":"t.dart","badge":{"na":"CLI"}},"install_scope":"per-machine","admin_required":{"reason":"gỡ phần mềm cho mọi người dùng","elevation":"runas-theo-yeu-cau","source":"src/lib.rs"},"silent_update":true}'
TAURI_PM='{"bundle":{"targets":["nsis"],"windows":{"nsis":{"installMode":"perMachine","startMenuFolder":"TsuMIND"}}},"plugins":{"updater":{"requireSignedVersion":true,"windows":{"installMode":"quiet"}}}}'
ra() { moi; mkdir -p "$R/src" "$R/src-tauri"; printf '%s\n' "${1:-$AI_RA}" > "$R/app-integrity.json"; printf '%s\n' "${2:-$TAURI_PM}" > "$R/src-tauri/tauri.conf.json"
  printf '%s\n' "${3:-unsafe { ShellExecuteW(None, w!(\"runas\"), exe, args, None, SW_SHOW) };}" > "$R/src/lib.rs"; }
ra; ca "runas theo yêu cầu + Tauri perMachine đủ mẫu 1A.5" dat "Tauri cài theo máy"
ra "" "" 'let verb = HSTRING::from("open");'; ca "source không có lời gọi runas" truot "không thấy lời gọi nâng quyền"
ra "" "" '// ShellExecuteW(None, w!("runas"), exe, args, None, SW_SHOW)'; ca "runas chỉ trong chú thích không tính" truot "không thấy lời gọi nâng quyền"
ra "$(sed 's/"src\/lib.rs"/"src\/khong-co.rs"/' <<< "$AI_RA")"; ca "source không có thật" truot "admin_required.source"
ra "$(sed 's/runas-theo-yeu-cau/tu-y/' <<< "$AI_RA")"; ca "elevation sai giá trị" truot "runas-theo-yeu-cau"
ra "$(sed 's/"source":"src\/lib.rs"/"source":"src\/lib.rs","manifest":"app.manifest"/' <<< "$AI_RA")"; ca "khai cả manifest lẫn elevation" truot "chọn MỘT dạng"
ra "$(sed 's/"windows"\]/"windows","android"]/' <<< "$AI_RA")"; ca "runas per-machine có Android" truot "chỉ cho"
ra "" "$(sed 's/"requireSignedVersion":true,//' <<< "$TAURI_PM")"; ca "Tauri perMachine thiếu requireSignedVersion" truot "requireSignedVersion"
ra; printf 'async fn f(u: Update) { u.download_and_install(|_, _| {}, || {}).await; }\n' > "$R/src/update.rs"; ca "Tauri perMachine gọi download_and_install" truot "TOCTOU"
ra; printf 'await update.downloadAndInstall();\n' > "$R/src/u.ts"; ca "Tauri perMachine gọi downloadAndInstall phía JS" truot "TOCTOU"
ra; printf '// update.install(bytes) - không dùng (1A.5)\nlet bytes = update.download(|_, _| {}, || {}).await?;\n' > "$R/src/update.rs"; ca "download() + install trong chú thích: đạt" dat "Tauri cài theo máy"
ra "" "" 'Process.Start(new ProcessStartInfo(exe) { UseShellExecute = true, Verb = "runas" });'; ca "runas kiểu .NET Verb=\"runas\"" dat ""
ra; printf 'import { check } from "@tauri-apps/plugin-updater";\nconst u = await check();\nawait u?.install();\n' > "$R/src/u.ts"; ca "Tauri perMachine: u?.install() trong tệp có import updater" truot "TOCTOU"
ra; printf 'use tauri_plugin_updater::UpdaterExt;\nfn f(n: Update, b: Vec<u8>) -> R { n.install(&b)?; Ok(()) }\n' > "$R/src/x.rs"; ca "Tauri perMachine: biến tên lạ .install(&b) trong tệp có import updater" truot "TOCTOU"
ra; printf 'fn g(p: &Pip) { p.install("x"); }\n' > "$R/src/khac.rs"; ca "Tệp không import updater: .install( không bị báo" dat "Tauri cài theo máy"
ra "" "" '    let v = ::windows::core::w!("runas"); unsafe { ShellExecuteW(None, v, exe, None, None, SW_SHOW) };'; ca "Rust :: đầu dòng không bị coi là chú thích bat" dat ""
moi; mkdir -p "$R/src" "$R/src-tauri"; printf '%s\n' "$(sed 's/src\/lib.rs/src\/a.bat/' <<< "$AI_RA")" > "$R/app-integrity.json"; printf '%s\n' "$TAURI_PM" > "$R/src-tauri/tauri.conf.json"; printf 'rem powershell Start-Process x -Verb RunAs\n' > "$R/src/a.bat"; ca "bat: rem viết thường là chú thích" truot "không thấy lời gọi nâng quyền"
mkdir -p "$R/src-tauri2"; ra; mkdir -p "$R/b"; printf '%s\n' "$TAURI_PM" > "$R/b/tauri.conf.json"; printf 'await update.downloadAndInstall();\n' > "$R/src/u.ts"
out="$(bash "$GATE" --root "$R" 2>&1 || true)"; n=$(grep -c "u.ts:1" <<< "$out"); N=$((N + 1)); if [[ $n == 1 ]]; then echo "  ĐÚNG nhiều thư mục Tauri: lỗi cấm chỉ in một lần"; else echo "  SAI   nhiều thư mục Tauri ($n lần)"; FAILED=1; fi
ra "" "" 'Start-Process -FilePath $exe -Verb RunAs'; ca "runas kiểu PowerShell -Verb RunAs" dat ""
moi; mkdir -p "$R/src-tauri"; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"; printf '%s\n' "$TAURI_PM" > "$R/src-tauri/tauri.conf.json"; ca "per-user mà Tauri perMachine vẫn bị từ chối" truot 'phải "currentUser"'

# ---- Rà độc lập opus (XD-0059): các ca lách ----
pm "$ISS_PM" "" '<assembly><!-- <requestedExecutionLevel level="requireAdministrator"/> --><requestedExecutionLevel level="asInvoker"/></assembly>'; ca "manifest: requireAdministrator chỉ trong chú thích" truot "requireAdministrator"
pm "$ISS_PM" "" '<assembly><requestedExecutionLevel level="requireAdministrator"/><requestedExecutionLevel level="asInvoker"/></assembly>'; ca "manifest: có thẻ asInvoker lẫn" truot "requireAdministrator"
pm "$ISS_PM" "$(sed 's/app.manifest/note.md/' <<< "$AI_PM")"; printf '%s\n' "$MF_ADMIN" > "$R/note.md"; ca "manifest không đuôi .manifest" truot "*.manifest"
pm "$ISS_PM" "$(sed 's/app.manifest/..\/x.manifest/' <<< "$AI_PM")"; ca "manifest ngoài repo" truot "admin_required.manifest"
pm "$ISS_PM"; rm -f "$R/a.csproj"; ca "manifest không được tệp dựng tham chiếu" truot "chưa chứng minh"
pm "$ISS_PM" "$(sed 's/"platforms":\["windows"\]/"platforms":[]/' <<< "$AI_PM")"; ca "per-machine platforms rỗng" truot "chỉ cho"
pm "$(printf '%s\n[Dirs]\nName: "{app}"; Permissions: users-modify\n' "$ISS_PM")"; ca "per-machine Inno nới ACL users-modify" truot "cấm Permissions"
pm "$(sed 's/PrivilegesRequired=admin/PrivilegesRequired=admin\nPrivilegesRequiredOverridesAllowed=dialog/' <<< "$ISS_PM")"; ca "per-machine Inno OverridesAllowed" truot "PrivilegesRequiredOverridesAllowed"
pm "$(sed 's/{commonprograms}\\TsuMIND/{commonprograms}\\Khac/' <<< "$ISS_PM")"; ca "per-machine Inno commonprograms ngoài TsuMIND" truot "{commonprograms}"
pm "$(printf '%s\nName: "{commondesktop}\\x"; Filename: "{app}\\a.exe"\n' "$ISS_PM")"; ca "per-machine Inno commondesktop" truot "vùng mọi người dùng"
pm "$(sed 's/{autopf}/{pf32}/' <<< "$ISS_PM")"; ca "per-machine Inno Program Files 32-bit" truot "Program Files"
pm2
printf '!define SP "TsuMau"\nRequestExecutionLevel admin\nInstallDir "$PROGRAMFILES64\\TsuMIND\\${SP}"\nAccessControl::GrantOnFile "$INSTDIR" "(BU)" "FullAccess"\n' > "$R/s.nsi"; ca "per-machine NSIS nới ACL" truot "cấm nới ACL"
printf '!define SP "TsuMau"\nRequestExecutionLevel admin\nInstallDir "$LOCALAPPDATA\\Programs\\TsuMIND\\${SP}"\n' > "$R/s.nsi"; ca "per-machine NSIS thư mục người dùng" truot "PROGRAMFILES64"
pm2
printf '<Wix><Package Scope="perUser"><StandardDirectory Id="ProgramFiles64Folder"><Directory Id="T" Name="TsuMIND"/></StandardDirectory></Package></Wix>\n' > "$R/a.wxs"; ca "per-machine WiX perUser" truot 'Scope="perMachine"'
printf '<Wix><Package Scope="perMachine"><StandardDirectory Id="LocalAppDataFolder"><Directory Id="T" Name="TsuMIND"/></StandardDirectory></Package></Wix>\n' > "$R/a.wxs"; ca "per-machine WiX LocalAppDataFolder" truot "ProgramFiles64Folder"
printf '<Wix><Package Scope="perMachine"><StandardDirectory Id="ProgramFiles64Folder"><Directory Id="T" Name="TsuMIND"><Component><File Source="a"><util:PermissionEx User="Users" GenericAll="yes"/></File></Component></Directory></StandardDirectory></Package></Wix>\n' > "$R/a.wxs"; ca "per-machine WiX nới ACL Users" truot "cấm cấp quyền ghi"

# ---- Rà độc lập opus lần 2 (XD-0059) ----
pm "$(printf '%s\n[Run]\nFilename: "{sys}\\icacls.exe"; Parameters: "{app} /grant *S-1-5-32-545:M"\n' "$ISS_PM")"; ca "per-machine Inno icacls trong [Run]" truot "lệnh đổi ACL"
pm "$(printf '#define P "users-modify"\n%s\n[Dirs]\nName: "{app}"; Permissions: {#P}\n' "$ISS_PM")"; ca "per-machine Inno Permissions qua macro" truot "cấm Permissions"
pm "$(printf '%s\n[Dirs]\nName: "{app}"; Permissions: powerusers-modify\n' "$ISS_PM")"; ca "per-machine Inno powerusers-modify" truot "cấm Permissions"
pm "$(printf '%s\n[Files]\nSource: "r.json"; DestDir: "{commonappdata}\\TsuMIND\\x"\n' "$ISS_PM")"; ca "per-machine Inno DestDir commonappdata" truot "thư mục người dùng ghi được"
pm "$(sed 's/{autopf}\\TsuMIND/{autopf}\\TsuMIND\\..\\..\\Users\\Public/' <<< "$ISS_PM")"; ca "per-machine Inno đường dẫn có .." truot "Program Files"
pm "$ISS_PM" "" '<assembly xmlns="urn:schemas-microsoft-com:asm.v1"><trustInfo xmlns="urn:schemas-microsoft-com:asm.v3"><security><requestedPrivileges><requestedExecutionLevel level='"'"'requireAdministrator'"'"' uiAccess="false"/></requestedPrivileges></security></trustInfo></assembly>'
ca "manifest nháy đơn + namespace hợp lệ" dat "setup.iss: cài theo máy"
pm "$ISS_PM" "" '<assembly><requestedExecutionLevel level="requireAdministrator"/></assembly>'; ca "manifest thẻ ngoài trustInfo/security" truot "requireAdministrator"
pm "$ISS_PM" "" '<assembly><trustInfo><security><requestedPrivileges><requestedExecutionLevel foo-level="requireAdministrator" level="asInvoker"/></requestedPrivileges></security></trustInfo></assembly>'; ca "manifest thuộc tính foo-level lừa" truot "requireAdministrator"
pm "$ISS_PM"; printf '<Project><!-- <ApplicationManifest>app.manifest</ApplicationManifest> --></Project>\n' > "$R/a.csproj"; ca "tệp dựng chỉ nhắc manifest trong chú thích" truot "chưa chứng minh"
pm "$ISS_PM"; mkdir -p "$R/decoy" "$R/src"; cp "$R/app.manifest" "$R/decoy/app.manifest"; printf '<Project><PropertyGroup><ApplicationManifest>src\\app.manifest</ApplicationManifest></PropertyGroup></Project>\n' > "$R/a.csproj"
sed -i 's/"app.manifest"/"decoy\/app.manifest"/' "$R/app-integrity.json"; ca "manifest khai decoy khác tệp dựng nhúng" truot "chưa chứng minh"
pm2
printf '<Wix><Package Scope="perMachine"><StandardDirectory Id="ProgramFiles64Folder"><Directory Id="T" Name="TsuMIND"><util:PermissionEx Sddl="D:(A;OICI;GA;;;BU)"/></Directory></StandardDirectory></Package></Wix>\n' > "$R/a.wxs"; ca "per-machine WiX SDDL" truot "cấm cấp quyền ghi"
printf '<Wix><Package Scope="perMachine"><StandardDirectory Id="ProgramFiles64Folder"><Directory Id="T" Name="TsuMIND"><util:PermissionEx User="S-1-5-32-545" GenericAll="yes"/></Directory></StandardDirectory></Package></Wix>\n' > "$R/a.wxs"; ca "per-machine WiX SID Users" truot "cấm cấp quyền ghi"
printf '<Wix><Package Scope="perMachine"><StandardDirectory Id="ProgramFiles64Folder"><Directory Id="T" Name="TsuMIND"><util:PermissionEx User="Users" Read="yes"/></Directory></StandardDirectory></Package></Wix>\n' > "$R/a.wxs"; ca "per-machine WiX Users chỉ đọc là hợp lệ" dat "WiX cài theo máy"
printf '<Wix><Package Scope="perMachine"><StandardDirectory Id="CommonAppDataFolder"><Directory Id="T" Name="TsuMIND"/></StandardDirectory><Property Value="ProgramFiles64Folder"/></Package></Wix>\n' > "$R/a.wxs"; ca "per-machine WiX CommonAppDataFolder" truot "CommonAppData"
printf '<Wix><Package Scope="perMachine"><StandardDirectory Id="ProgramFiles64Folder"><Directory Id="T" Name="TsuMIND"/></StandardDirectory><CustomAction ExeCommand="icacls x /grant Users:F"/></Package></Wix>\n' > "$R/a.wxs"; ca "per-machine WiX CustomAction icacls" truot "lệnh đổi ACL"
printf '!define SP "x"\nRequestExecutionLevel admin\nInstallDir "$PROGRAMFILES64\\TsuMIND\\..\\..\\Users"\n' > "$R/s.nsi"; ca "per-machine NSIS đường dẫn có .." truot "PROGRAMFILES64"
printf '!define SP "x"\nRequestExecutionLevel admin\nInstallDir "$PROGRAMFILES64\\TsuMIND\\x"\nnsExec::Exec "powershell -c Set-Acl x"\n' > "$R/s.nsi"; ca "per-machine NSIS Set-Acl" truot "cấm nới ACL"

# ---- HD-0211: cổng "đã nối" (F) + test modal không chính thức (G), LƯU Ý tới 31/01/2027 ----
AI_VR='{"v":1,"product":"x","channels":["github"],"platforms":["windows"],"update_gate":{"test":"t.dart","silent_test":"t.dart","unofficial_test":"t.dart","relaunch":{"na":"x"},"badge":{"na":"CLI"}},"install_scope":"per-user","silent_update":true,"version_raise":{"environment":"versions","workflow":".github/workflows/k.yml"}}'
relwf() { mkdir -p "$R/.github/workflows"; printf 'jobs:\n  r:\n    steps:\n      - run: .standards/scripts/check-install-update.sh\n%s      - run: gh release create v1\n' "$1" > "$R/.github/workflows/rel.yml"; }
moi; printf '%s\n' "$AI_VR" > "$R/app-integrity.json"; relwf ""
STANDARDS_TEST=1 STANDARDS_TODAY=20261215 ca "F thiếu --kiem-da-noi trước hạn: LƯU Ý, đạt" dat "LƯU Ý workflow phát hành"
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "F thiếu --kiem-da-noi từ 01/02/2027: TRƯỢT" truot "--kiem-da-noi"
STANDARDS_TODAY=20270201 ca "F không nhận STANDARDS_TODAY khi thiếu STANDARDS_TEST" dat "LƯU Ý"
moi; printf '%s\n' "$AI_VR" > "$R/app-integrity.json"; relwf '      # - run: python3 .standards/scripts/nang-ban-ke.py --kiem-da-noi --version 1
'
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "F lời gọi chỉ trong chú thích không tính" truot "--kiem-da-noi"
moi; printf '%s\n' "$AI_VR" > "$R/app-integrity.json"; relwf '      - run: python3 -I .standards/scripts/nang-ban-ke.py --kiem-da-noi --version "$V"
'
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "F có --kiem-da-noi: đạt" dat "install_scope + silent_update hợp lệ"
moi; printf '%s\n' "$AI_VR" > "$R/app-integrity.json"; relwf '      - run: |
          python3 -I .standards/scripts/nang-ban-ke.py \\
            --kiem-da-noi --version "$V"
'
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "F lời gọi nối dòng bằng \\ vẫn tính" dat "install_scope + silent_update hợp lệ"
moi; printf '%s\n' "$AI_VR" > "$R/app-integrity.json"; relwf '      - run: python3 -I .standards/scripts/nang-ban-ke.py --kiem-da-noi --version "$V" || true
'
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "F lời gọi kèm || true không tính" truot "--kiem-da-noi"
moi; printf '%s\n' "$AI_VR" | sed 's/"version_raise":{[^}]*}/"version_raise":{"na":"chỉ cửa hàng"}/' > "$R/app-integrity.json"; relwf ""
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "F version_raise na: không đòi --kiem-da-noi" dat ""
moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "G windows thiếu unofficial_test từ hạn: TRƯỢT" truot "unofficial_test"
STANDARDS_TEST=1 STANDARDS_TODAY=20261215 ca "G thiếu unofficial_test trước hạn: LƯU Ý" dat "LƯU Ý app-integrity.json: thiếu"
moi; printf '%s\n' "$AI_OK" | sed 's/"badge"/"unofficial_test":{"na":"bản Windows chưa ký Authenticode"},"relaunch":{"na":"x"},"badge"/' > "$R/app-integrity.json"
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "G unofficial_test na có lý do: đạt" dat ""
moi; printf '%s\n' "$AI_OK" | sed 's/"badge"/"unofficial_test":"khong-co.dart","badge"/' > "$R/app-integrity.json"; ca "G unofficial_test trỏ tệp không có: TRƯỢT ngay" truot "không tồn tại trong repo"
moi; printf '%s\n' "$AI_OK" | sed 's/"windows"/"web"/; s/"per-user"/"sandbox"/; s/"badge"/"relaunch":{"na":"x"},"badge"/' > "$R/app-integrity.json"
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "G chỉ web: không đòi unofficial_test" dat ""

# ---- ADR-0056: luật K dừng khi app đang bị can thiệp ----
tp() { moi; printf '%s\n' "$AI_OK" | sed 's/"badge"/'"$1"'"unofficial_test":{"na":"x"},"relaunch":{"na":"x"},"no_skip_test":{"na":"x"},"badge"/'"${2:-}" > "$R/app-integrity.json"; }
tp ''; STANDARDS_TEST=1 STANDARDS_TODAY=20290101 ca "K thiếu tamper_test: chỉ LƯU Ý, không có hạn" dat "update_gate.tamper_test"
tp '"tamper_test":"t.dart",'; STANDARDS_TEST=1 STANDARDS_TODAY=20270501 ca "K tamper_test có thật: đạt" dat ""
tp '"tamper_test":{"na":"CLI chạy một lượt"},'; STANDARDS_TEST=1 STANDARDS_TODAY=20270501 ca "K tamper_test na có lý do: đạt" dat ""
tp '"tamper_test":{"na":" "},'; ca "K na trống: TRƯỢT ngay" truot "update_gate.tamper_test"
tp '"tamper_test":"khong-co.dart",'; ca "K trỏ tệp không có: TRƯỢT ngay" truot "update_gate.tamper_test"
tp '"tamper_test":"..\/t.dart",'; ca "K trỏ ra ngoài repo: TRƯỢT ngay" truot "update_gate.tamper_test"
tp '"tamper_test":true,'; ca "K sai kiểu: TRƯỢT ngay" truot "update_gate.tamper_test"
tp '"tamper_test":"README.md",'; printf 'x\n' > "$R/README.md"; ca "K trỏ tệp không phải mã: TRƯỢT ngay" truot "update_gate.tamper_test"
tp '"tamper_test":"app-integrity.json",'; ca "K trỏ chính bản khai: TRƯỢT ngay" truot "update_gate.tamper_test"
tp '"tamper_test":"a\\u0000b.dart",'; ca "K có ký tự rỗng: TRƯỢT, không văng lỗi" truot "update_gate.tamper_test"
tp '"tamper_test":"\\ud800.dart",'; ca "K có ký tự hỏng: TRƯỢT, không văng lỗi" truot "update_gate.tamper_test"
tp '' '; s/"windows"/"web"/; s/"per-user"/"sandbox"/'; STANDARDS_TEST=1 STANDARDS_TODAY=20270501 ca "K chỉ web: không đòi" dat ""

# ---- HD-0214: luật H tự mở lại sau cập nhật ----
moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"
STANDARDS_TEST=1 STANDARDS_TODAY=20261215 ca "H thiếu relaunch trước hạn: LƯU Ý" dat "update_gate.relaunch"
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "H thiếu relaunch từ hạn: TRƯỢT" truot "update_gate.relaunch"
moi; printf '%s\n' "$AI_OK" | sed 's/"badge"/"relaunch":{"test":"t.dart","device_check":"15\/12\/2026 - Galaxy M32 Android 13"},"unofficial_test":{"na":"x"},"badge"/' > "$R/app-integrity.json"
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "H đủ test + device_check: đạt" dat "install_scope + silent_update hợp lệ"
moi; printf '%s\n' "$AI_OK" | sed 's/"badge"/"relaunch":{"test":"khong-co.dart","device_check":"15\/12\/2026 - M32"},"badge"/' > "$R/app-integrity.json"; ca "H relaunch.test không có: TRƯỢT ngay" truot "relaunch.test"
moi; printf '%s\n' "$AI_OK" | sed 's/"badge"/"relaunch":{"test":"t.dart","device_check":"sẽ thử"},"unofficial_test":{"na":"x"},"badge"/' > "$R/app-integrity.json"
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "H device_check không có ngày: TRƯỢT từ hạn" truot "device_check"
moi; printf '%s\n' "$AI_OK" | sed 's/"badge"/"relaunch":{"na":"CLI chạy một lượt"},"unofficial_test":{"na":"x"},"badge"/' > "$R/app-integrity.json"
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "H relaunch na có lý do: đạt" dat ""
moi; printf '%s\n' "$AI_OK" | sed 's/"silent_update":true/"silent_update":{"na":"chỉ App Store"}/; s/"badge"/"unofficial_test":{"na":"x"},"badge"/' > "$R/app-integrity.json"
STANDARDS_TEST=1 STANDARDS_TODAY=20270201 ca "H silent_update na: không đòi relaunch" dat ""

# ---- HD-0261: luật I có bản mới thì khoá, không có nút bỏ qua ----
ns() { moi; printf '%s\n' "$AI_OK" | sed 's/"badge"/'"$1"'"unofficial_test":{"na":"x"},"relaunch":{"na":"x"},"badge"/' > "$R/app-integrity.json"; }
ns ''
STANDARDS_TEST=1 STANDARDS_TODAY=20270228 ca "I thiếu no_skip_test trước hạn: LƯU Ý" dat "update_gate.no_skip_test"
STANDARDS_TEST=1 STANDARDS_TODAY=20270301 ca "I thiếu no_skip_test từ hạn: TRƯỢT" truot "update_gate.no_skip_test"
ns '"no_skip_test":{"test":"k.dart","case":"có bản mới: khoá, không có Để sau"},'
ca "I tệp test không có: TRƯỢT ngay" truot "no_skip_test.test"
printf "// test('có bản mới: khoá, không có Để sau')\n" > "$R/k.dart"; ca "I tên ca chỉ nằm trong chú thích: TRƯỢT" truot "không thấy ca"
printf "test('có bản mới: khoá, không có Để sau', () {});\n" > "$R/k.dart"
STANDARDS_TEST=1 STANDARDS_TODAY=20270301 ca "I đủ test và tên ca: đạt" dat "install_scope + silent_update hợp lệ"
ns '"no_skip_test":{"test":"t.dart","case":"x"},'; ca "I tên ca quá ngắn: TRƯỢT" truot "no_skip_test.case"
ns '"no_skip_test":"t.dart",'; ca "I khai chuỗi thay vì object: TRƯỢT" truot "no_skip_test"
ns '"no_skip_test":{"na":"CLI, không có giao diện để khoá"},'
STANDARDS_TEST=1 STANDARDS_TODAY=20270301 ca "I na có lý do: đạt" dat ""
ns '"no_skip_test":{"na":"  "},'; ca "I na rỗng: TRƯỢT" truot "no_skip_test.test"
# Tệp có thật mà ca sai: từng cách lọt phải TRƯỢT.
T='có bản mới: khoá, không có Để sau'
i_ca() { ns '"no_skip_test":{"test":"'"${4:-k.dart}"'","case":"'"${5:-$T}"'"},'; printf '%b' "$2" > "$R/${4:-k.dart}"; if [[ $3 == dat ]]; then ca "I $1" dat "install_scope + silent_update hợp lệ"; else ca "I $1" truot "$3"; fi; }
i_ca "tệp có thật nhưng không chứa tên ca" "test('ca khác hẳn', () {});\n" "không thấy ca"
i_ca "tên ca trong khối chú thích nhiều dòng" "/*\ntest('$T', () {});\n*/\n" "không thấy ca"
i_ca "tên ca trong chú thích cuối dòng" "foo(); // '$T'\n" "không thấy ca"
i_ca "tên ca không nằm trong nháy" "co $T day\n" "không thấy ca"
i_ca "chỉ khớp một phần tên" "test('$T hay khong', () {});\n" "không thấy ca"
i_ca "it.skip" "it.skip('$T', () => {});\n" "đang bị tắt" k.test.ts
i_ca "skip: true cùng dòng" "test('$T', () {}, skip: true);\n" "đang bị tắt"
i_ca "skip: false vẫn chạy" "test('$T', () {}, skip: false);\n" dat
i_ca "Fact(Skip) dòng trên" "[Fact(Skip = \"x\")]\npublic void CoBanMoi_KhoaNgay() {}\n" "đang bị tắt" K.cs CoBanMoi_KhoaNgay
i_ca "tên hàm C#" "[Fact]\npublic void CoBanMoi_KhoaNgay() {}\n" dat K.cs CoBanMoi_KhoaNgay
i_ca "tên hàm Rust ignore" "#[test]\n#[ignore]\nfn co_ban_moi_thi_khoa() {}\n" "đang bị tắt" k.rs co_ban_moi_thi_khoa
i_ca "tên hàm Kotlin trong nháy ngược" "@Test\nfun \`$T\`() {}\n" dat K.kt
i_ca "một ca tắt, một ca chạy" "it.skip('$T', f);\nit('$T', f);\n" dat k.test.ts
i_ca "tệp md không phải tệp test" "'$T'\n" "no_skip_test.test" k.md
ns '"no_skip_test":{"test":"app-integrity.json","case":"no_skip_test"},'; ca "I tệp khai tự chứng minh" truot "no_skip_test.test"
ns '"no_skip_test":{"test":"a\u0000.dart","case":"'"$T"'"},'; ca "I đường dẫn có ký tự NUL: báo gọn" truot "no_skip_test.test"

# ---- Luật J: chưa có cổng cập nhật thì thẻ phát hành bị chặn, PR chỉ nhắc ----
khong_cong() { moi; printf '%s\n' '{"v":1,"product":"x","platforms":["windows"],"install_scope":"per-user","silent_update":{"na":"chưa có cổng"},"update_gate":{'"$1"'}}' > "$R/app-integrity.json"; }
khong_cong ''
GITHUB_REF=refs/pull/1/merge ca "J thiếu test ở PR: LƯU Ý" dat "update_gate.test"
GITHUB_REF=refs/tags/v26.1.0101 ca "J thiếu test ở thẻ: TRƯỢT" truot "không phát hành"
GITHUB_REF=refs/heads/main THAM_SO=--phat-hanh ca "J chạy tay có xuất bản: TRƯỢT" truot "không phát hành"
khong_cong '"test":"khong-co.dart"'
GITHUB_REF=refs/tags/v26.1.0101 ca "J test trỏ tệp không có ở thẻ: TRƯỢT" truot "không phát hành"
khong_cong '"test":{"na":"chưa làm"}'
GITHUB_REF=refs/tags/v26.1.0101 ca "J khai na để lách ở thẻ: TRƯỢT" truot "không phát hành"
moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"
GITHUB_REF=refs/tags/v26.1.0101 ca "J có test thật ở thẻ: đạt" dat "install_scope + silent_update hợp lệ"

# ---- Máy Windows mặc định cp1252: python -I bỏ qua PYTHONUTF8 nên mọi cổng bash phải truyền -X utf8 (dò tĩnh, Linux không tái hiện được) ----
for f in "$(dirname "$GATE")"/check-*.sh; do
  if grep -nE '^exec python3 ' "$f" | grep -vq -- '-X utf8'; then echo "  SAI $(basename "$f"): exec python3 thiếu -X utf8"; FAILED=1; fi
done; N=$((N+1))

if [[ $FAILED == 0 ]]; then echo "test-check-install-update: mọi ca đúng ($N ca)"; else echo "test-check-install-update: CÓ CA SAI" >&2; exit 1; fi
