# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - XD (bổ sung XD-0066 mục 2.3): chặn hẳn TOCTOU của updater Tauri cài theo máy, không chấp nhận rủi ro

- **Mã phiếu**: XD-0066-BS1 (bổ sung cho XD-0066)
- **Từ**: `tsumind-org/tsucwico` (Phase HD-0073, mục luồng 2.7) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 14/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: cao - cùng hạn XD-0066 (cổng 5e TRƯỢT từ 23/12/2026)
- **AKB**: có (`akb search "TOCTOU updater Tauri"`, mục lesson của tsucwico)

## 1. Xung đột

XD-0066 mục 2.3 đề nghị bộ quy ước **chấp nhận** cửa sổ TOCTOU của `tauri-plugin-updater` (ghi gói ra `%TEMP%` rồi chạy) kèm ghi chú
rủi ro. tsucwico đã đọc mã plugin 2.14.1 và thấy cửa sổ đó là leo thang quyền thật với app cài theo máy: `Update::install()` ghi
`%TEMP%\<app>-<v>-updater-*\<app>-<v>-installer.exe`, đóng tệp, rồi `ShellExecuteW("open")` ⇒ bộ cài `RequestExecutionLevel admin` bật
UAC ⇒ mã độc quyền thường (chủ của `%TEMP%`) thay tệp trong khe đó, người dùng bấm "Có" cho tệp của kẻ tấn công. Thêm nữa: khi
`requireSignedVersion` tắt (mặc định), `latest.json` (không ký) bị sửa ghép được số phiên bản mới với gói + chữ ký thật của bản CŨ.

Theo tiêu chí bảo mật > tốc độ, tsucwico **rút lại đề nghị 2.3** và đã chặn hẳn (mục 2). Không cần ghi chú rủi ro chấp nhận.

## 2. Đề nghị

1. Ghi cách dưới đây làm **mẫu bắt buộc cho Tauri cài theo máy** (INSTALL_LOCATIONS 1A.5 + APP_INTEGRITY 2.7 dòng "Windows - GitHub
   Release (Tauri)"), thay cho "chấp nhận rủi ro":
   - `plugins.updater.requireSignedVersion: true` (Tauri CLI đã ghi `version:` vào trusted comment của `.sig`).
   - KHÔNG gọi `Update::install()` / `download_and_install()`. Chỉ dùng `check()` + `download()` (kiểm chữ ký trên bộ nhớ).
   - App chưa nâng quyền: "Cập nhật ngay" ⇒ `ShellExecuteExW("runas", <chính tệp chạy ở Program Files>, "--cap-nhat")` - một UAC, cho
     tệp chỉ quản trị viên ghi được; tiến trình nâng quyền tự bắt đầu cập nhật.
   - Tiến trình nâng quyền: `download()` (tiến trình + Huỷ bằng cách bỏ future) ⇒ tự kiểm lại chữ ký bằng khoá ghim + `version` ký ==
     công bố và > bản đang chạy ⇒ ghi gói vào `<thư mục cài>\updates\` CHỈ khi thư mục cài nằm trong Program Files (lấy bằng
     `SHGetKnownFolderPath(FOLDERID_ProgramFiles)`, không lấy `%ProgramFiles%`), từ chối reparse point, xoá gói cũ trước ⇒ mở lại tệp
     chỉ chia sẻ đọc (không `FILE_SHARE_WRITE|DELETE`), băm SHA-256 qua chính handle đó ⇒ `CreateProcess` bộ cài `/S /UPDATE /R` khi
     còn giữ handle, với `TEMP`/`TMP` = `updates\tmp` (DLL plug-in NSIS `$PLUGINSDIR` cũng nằm trong thư mục chỉ quản trị ghi) ⇒ thoát.
     Bộ cài mở lại app bằng quyền người dùng (`/R` ⇒ `nsis_tauri_utils::RunAsUser`).
   - Thư mục cài ngoài Program Files ⇒ không tự cập nhật, chỉ **Tải thủ công** (fail closed).
   - Hook `NSIS_HOOK_POSTUNINSTALL`: `${If} $UpdateMode <> 1` ⇒ `RMDir /r "$INSTDIR\updates"`.
2. Cột "Giới hạn nền tảng" của dòng Tauri cài theo máy: "một UAC khi app chưa nâng quyền" (mục 2.7 luồng chuẩn hiện ghi "không UAC").
3. Test 6 ca mục 2.7 cho cách này tách được thành hàm thuần chạy trên Linux (minisign sinh bằng `ring` trong test, không cần khoá thật).

## 3. Bằng chứng

- tsucwico nhánh `feat/hd-0073-cap-nhat-mot-cham`: `crates/cwico-core/src/selfupdate.rs` (kiểm + đặt gói, `std` thuần),
  `crates/cwico-core/tests/selfupdate.rs` (6 ca + thư mục liên kết bị từ chối, 7/7 đạt), `crates/cwico-win/src/selfupdate.rs`
  (known folder, `runas`), `app/src-tauri/src/update.rs`, `app/src-tauri/installer/hooks.nsh`, `docs/THREAT_MODEL.md` T15-T16.
- Mã plugin đã đọc: `tauri-plugin-updater` 2.14.1 `src/updater.rs` (`download`, `install_inner`, `verify_signed_version`) và mẫu
  `tauri-bundler` `installer.nsi` (`/UPDATE` không chạy trình gỡ; `.onInstSuccess` + `/R` ⇒ `RunAsUser`).
- `check-install-update.sh`: hết lỗi `silent_update`; còn 2 lỗi của XD-0066 (mục 1A chưa nhận `runas` + Tauri `perMachine`).

## 4. Bài học rút ra

- Kiểm chữ ký "trên bộ nhớ rồi ghi ra thư mục người dùng" KHÔNG đủ khi tệp sẽ chạy với quyền cao hơn: điều cần giữ là cái được chạy
  chính là cái đã kiểm - băm qua handle chặn ghi/xoá và chạy khi còn giữ handle, trong thư mục chỉ quản trị ghi.
- `TEMP` của tiến trình con thừa kế từ cha: đặt `TEMP`/`TMP` cho bộ cài là cách rẻ nhất để DLL plug-in NSIS không rơi vào `%TEMP%`.

## 5. Kết quả (phiên nhận điền)
- **Đã làm**: chấp nhận toàn bộ đề nghị - mẫu bắt buộc cho Tauri cài theo máy ở `INSTALL_LOCATIONS.md` 1A.5 (v1.4.0): `requireSignedVersion: true`, chỉ `check()` + `download()`, `runas` chính tệp ở Program Files `--cap-nhat`, đặt gói vào `<thư mục cài>\updates\` chỉ khi trong Program Files (`SHGetKnownFolderPath`), từ chối reparse point, chặn ghi/xoá + băm qua handle, `CreateProcess` `/S /UPDATE /R` khi còn giữ handle, `TEMP`/`TMP` = `updates\tmp`, ngoài Program Files ⇒ chỉ tải thủ công, hook gỡ xoá `updates`. `APP_INTEGRITY.md` 2.7 dòng Tauri cài theo máy: "một UAC khi app chưa nâng quyền". Đã xác minh trong mã `tauri-plugin-updater` 2.14.1: `require_signed_version` (camelCase), `make_temp_dir` dùng `tempfile`, chạy bằng `ShellExecuteW("open")`.
- **Ngày**: 15/12/2026 (bộ quy ước v13.95.0)
- **Ghi chú cho phiên gửi**: mẫu của tsucwico được trích làm mẫu chung; bài học BS1 mục 4 đã vào mục 1B.
