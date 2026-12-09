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
  local out rc=0; out="$(bash "$GATE" --root "$R" 2>&1)" || rc=$?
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
nsi "$(sed '/^RequestExecutionLevel/d' <<< "$NSI_OK")"; ca "NSIS không khai mức quyền" truot "không khai = admin"
nsi "$(sed 's/\$LOCALAPPDATA\\Programs/$PROGRAMFILES64/' <<< "$NSI_OK")"; ca "NSIS Program Files" truot "InstallDir"
nsi "$(printf '%s\nSetShellVarContext all' "$NSI_OK")"; ca "NSIS SetShellVarContext all" truot "SetShellVarContext all"
nsi "$(sed 's/CreateShortCut "\$SMPROGRAMS\\${COMPANY}\\/CreateShortCut "$SMPROGRAMS\\/' <<< "$NSI_OK")"; ca "NSIS lối tắt gốc Start Menu" truot "lối tắt"

# ---- WiX ----
moi; printf '%s\n' "$AI_OK" > "$R/app-integrity.json"; printf '<Package Scope="perMachine"><StandardDirectory Id="ProgramFiles6432Folder"/></Package>\n' > "$R/a.wxs"
ca "WiX perMachine" truot "perMachine"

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

if [[ $FAILED == 0 ]]; then echo "test-check-install-update: mọi ca đúng ($N ca)"; else echo "test-check-install-update: CÓ CA SAI" >&2; exit 1; fi
