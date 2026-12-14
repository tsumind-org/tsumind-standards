# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - XD: Tauri + nâng quyền theo yêu cầu (`runas`) không lọt mục 1A, cài theo người dùng = leo thang quyền

- **Mã phiếu**: XD-0066
- **Từ**: `tsumind-org/tsucwico` (Phase HD-0073) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 14/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: cao - `check-install-update.sh` (5e) TRƯỢT từ 23/12/2026 ⇒ tsucwico bị chặn merge + phát hành
- **AKB**: không

## 1. Xung đột

`INSTALL_LOCATIONS.md` mục 1 luật 1 + cổng `check-install-update.sh` mục E đòi Tauri `nsis.installMode: "currentUser"` (chương trình ở
`%LOCALAPPDATA%\Programs`). Ngoại lệ mục 1A (XD-0059) chỉ nhận tệp có manifest `requireAdministrator` và ghi "Tauri chưa hỗ trợ (cổng TRƯỢT)".

Tsu Cwico (Tauri 2, gỡ phần mềm/dịch vụ/AppX cho mọi người dùng, ghi HKLM, điểm khôi phục) **chạy quyền thường, khi người dùng bấm gỡ thì
tự mở lại chính tệp chạy bằng quyền quản trị** (`ShellExecute` động từ `runas`, `app/src-tauri/src/lib.rs` hàm `relaunch_as_admin`). Cài
theo người dùng ⇒ tệp được nâng quyền nằm trong thư mục người dùng ghi được ⇒ đúng lỗ hổng XD-0059 mục 1 (mã độc quyền thường thay
`cwico.exe`/WebView2 loader rồi chờ lần UAC kế = leo thang quyền). Lượt rà toàn hệ ở XD-0059 mục 5 chỉ tìm `requireAdministrator` nên bỏ sót
kiểu nâng quyền theo yêu cầu này.

Chủ dự án chốt 14/12/2026 (phiên tsucwico): **giữ cài theo máy (Program Files)**, không làm yếu bảo mật để đạt cổng; gửi phiếu này.

## 2. Đề nghị

1. Mở rộng mục 1A cho **tiến trình tự nâng quyền theo yêu cầu** (không manifest): `admin_required` khai thay `manifest` bằng
   `{"elevation": "runas-theo-yeu-cau", "source": "<tệp mã gọi runas>"}`; cổng kiểm `source` có thật và chứa lời gọi `runas`
   (`ShellExecute`/`open_path(..., Some("runas"))`/`Start-Process -Verb RunAs`).
2. Nhận Tauri NSIS trong ngoại lệ: `nsis.installMode: "perMachine"` + `startMenuFolder: "TsuMIND"` + không `msi` + updater `"quiet"`
   (updater chạy bộ cài bằng `ShellExecuteW("open")` ⇒ một UAC khi app chưa nâng quyền, không UAC khi đã nâng quyền - đúng 1A.5 "không UAC
   thứ hai"). Thư mục chương trình do Tauri đặt (`$PROGRAMFILES64\<productName>`), không đặt được `TsuMIND\<Sp>` mà không vá mẫu NSIS -
   đề nghị ghi vào cột "Ngoại lệ" mục 3 như Velopack.
3. **TOCTOU 1A.5**: `tauri-plugin-updater` kiểm chữ ký trên bộ nhớ rồi mới ghi gói ra `%TEMP%` và chạy - có cửa sổ thay tệp. Đề nghị bộ quy
   ước chốt cách chấp nhận cho Tauri (vd. ghi chú rủi ro + điều kiện: tệp tạm trong thư mục `tempfile` tên ngẫu nhiên, chạy ngay) hoặc
   yêu cầu cụ thể; tsucwico sẽ làm theo trong mục luồng 2.7 của Phase HD-0073.
4. Rà lại toàn hệ tìm `runas`/`-Verb RunAs`/`ShellExecute.*runas` (không chỉ `requireAdministrator`).

## 3. Bằng chứng

- `bash .standards/scripts/check-install-update.sh --root .` trên nhánh `feat/hd-0073-bo-msi-cai-dat` (bộ quy ước v13.92.0): còn
  `admin_required.manifest = None`, `nsis.installMode = "perMachine"`, `silent_update` (mục 2.7 đang làm). Đã đạt: không `msi`,
  `startMenuFolder: "TsuMIND"`, updater `quiet`, hook NSIS chỉ tạo lối tắt dưới `$SMPROGRAMS\TsuMIND\`.
- tsucwico `docs/adr/0004-bo-msi-mot-bo-cai.md`, `app-integrity.json` (`install_scope: "per-machine"`, `admin_required` khai trung thực).

## 4. Bài học rút ra

- "Đòi quyền quản trị" có hai dạng: manifest `requireAdministrator` và tự mở lại bằng `runas`. Luật/cổng chỉ nhận một dạng ⇒ rà toàn hệ bỏ
  sót dạng kia; cả hai cùng lỗ hổng khi tệp nằm ở thư mục người dùng ghi được.

## 5. Kết quả (phiên nhận điền)

- **Đã làm** (bộ quy ước v13.95.0, `INSTALL_LOCATIONS.md` v1.4.0): (1) mục 1A.1 dạng (a2) `admin_required: {"reason", "elevation": "runas-theo-yeu-cau", "source"}` - cổng kiểm `source` do git theo dõi và chứa lời gọi runas thật (ShellExecute/`w!("runas")`/`Verb = "runas"`/`-Verb RunAs`, bỏ chú thích); (2) Tauri NSIS `perMachine` được nhận trong 1A (`startMenuFolder` TsuMIND, không msi, thư mục do Tauri đặt = ngoại lệ luật 5 ghi ARCHITECTURE); (3) TOCTOU: theo BS1, không "chấp nhận rủi ro" - mẫu bắt buộc 1A.5; cổng TRƯỢT khi Tauri theo máy thiếu `requireSignedVersion: true` hoặc mã gọi `Update::install()`/`download_and_install()`/`downloadAndInstall()`; (4) rà toàn hệ `runas`: tsucwico đúng 1A; 3 chỗ vi phạm mục 1B MỚI ⇒ phiếu LO-0038 (tsudisk tự runas lại tệp ở thư mục người dùng), LO-0039 (tsuswico runas bộ cài ở %TEMP%), LO-0040 (tsufiles runas trình gỡ chép ra %TEMP%). `APP_INTEGRITY.md` 2.7 thêm dòng "Tauri cài theo máy" (một UAC khi app chưa nâng quyền). Test cổng 111 ca.
- **Ngày**: 15/12/2026
- **Ghi chú cho phiên gửi**: chạy thử cổng trên tsucwico (bản làm việc hiện tại): ĐẠT "Tauri cài theo máy (Program Files, mẫu cập nhật 1A.5)". Đổi `admin_required` sang dạng (a2) và đồng bộ v13.95.0 trước 23/12.
