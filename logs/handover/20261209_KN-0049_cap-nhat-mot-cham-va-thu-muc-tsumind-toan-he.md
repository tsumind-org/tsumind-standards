# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Cập nhật một chạm + thư mục `TsuMIND` thống nhất: chỉ đạo chủ dự án 09/12 và khoảng trống thi hành

- **Mã phiếu**: KN-0049
- **Từ**: `tsumind-org/lotus-share` (phiên Lotus Share, Phase TM7b) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 19:40 09/12/2026
- **Trạng thái**: HOÀN THÀNH (13.70.0 đã phát hành; phiếu con HD-0066..HD-0077 đã gửi)
- **Ưu tiên / hạn**: cao - trước đợt phát hành kế tiếp của các repo có app cài trên máy
- **AKB**: `LES-20261209-1912-9adf` (lotus-share)

## 1. Bối cảnh

Chủ dự án chỉ đạo 09/12/2026 (nguyên ý, rút gọn): mọi phần mềm/app/công cụ của hệ TsuMIND khi có bản mới phát hành (kho ứng dụng,
website, repo) thì bản đã cài phải **hiện thông báo yêu cầu cập nhật**; người dùng **bấm cập nhật thì thiết bị tự tải và tự cài đúng bản
cho thiết bị/hệ điều hành/kiến trúc**, không thao tác thủ công; **ngăn can thiệp** vào app; mọi sản phẩm **cài/lưu/cập nhật ở chỗ thống
nhất mang tên `TsuMIND`** (ví dụ lối tắt `...\Start Menu\Programs\TsuMIND`) để không xung đột với phần mềm khác. Yêu cầu phiên điều phối
đưa vào bộ quy ước để mọi lập trình viên/agent tuân thủ tuyệt đối.

Đối chiếu bản quy ước v13.62.0: phần lớn **đã có** - `INSTALL_LOCATIONS.md` v1.1.1 (cài theo người dùng, `%LOCALAPPDATA%\Programs\TsuMIND\<Sp>`,
dữ liệu `%APPDATA%\TsuMIND\<Sp>`, Start Menu `...\Programs\TsuMIND\<Sp>.lnk`), `APP_INTEGRITY.md` mục 2.2 (modal bắt buộc cập nhật), 2.7
(cập nhật một chạm theo kênh), 2.7.1 (mô tả gói có chữ ký), mục 0 + 5 (giới hạn chống can thiệp, gia cố). Vấn đề là **thi hành**: ít nhất
Lotus Share chưa đạt (xem mục 3) mà không cổng nào báo đỏ.

## 2. Việc / đề xuất cụ thể

- [x] Ghi nhận chỉ đạo 09/12 vào `INSTALL_LOCATIONS.md` + `APP_INTEGRITY.md` (dòng quyết định chủ dự án), nâng 2.7 và bảng vị trí từ
      "LƯU Ý" lên **cổng chặn phát hành**: workflow phát hành fail khi `app-integrity.json` thiếu `install_scope`/`silent_update` hoặc
      bộ cài Windows còn `{autopf}`/`PrivilegesRequired` khác `lowest`, Start Menu không nằm trong nhóm `TsuMIND`.
- [x] Mục "chống can thiệp" ghi rõ cho người không chuyên (giữ mục 0): không có chặn tuyệt đối trên máy người dùng; điều hệ thống bảo
      đảm là (1) bản bị sửa KHÔNG nhận cập nhật trong app (kiểm chữ ký mô tả gói + khoá updater ghim), (2) Android: cài cập nhật chỉ khi
      chứng thư APK trùng vân tay ghim, (3) chống hạ cấp. Tránh để chỉ đạo "tuyệt đối" bị hiểu thành DRM/anti-debug vi phạm ADR-0008.
- [x] Bổ sung `TSUMIND_MIGRATION.md` B8 (bảng Flutter Windows): "MUST kèm bước chép" chỉ khi app thật sự dùng `%APPDATA%\<CompanyName>`
      - Lotus Share tự dựng đường dẫn nên đổi `CompanyName` không mất dữ liệu (phiếu DL1 mục 3), nhưng vẫn phải chép sang
      `%APPDATA%\TsuMIND\<Sp>` theo `INSTALL_LOCATIONS.md` mục 6.
- [x] Bổ sung `APP_INTEGRITY.md` 2.7 (hàng Android APK) trường hợp **đổi `applicationId`**: bản cầu nối ID cũ dùng `PackageInstaller`
      cài app ID mới (một xác nhận hệ điều hành), hướng dẫn xuất/nhập sao lưu, rồi mở Cài đặt ứng dụng để gỡ bản cũ (Lotus Share làm mẫu,
      PLAN TM7b Android A/B).
- [x] Phiên điều phối quét toàn hệ (repo có app cài trên máy) bảng đạt/chưa đạt 2.7 + `INSTALL_LOCATIONS.md`, lập phiếu con từng repo.

## 3. Bằng chứng

- Lotus Share (main `0efcdc8e`): cập nhật mở trình duyệt (`app/lib/widget/dialogs/update_dialog.dart:116,147`
  `launchUrl(... LaunchMode.externalApplication)`) - vi phạm 2.7 "MUST NOT mở trình duyệt"; bộ cài Inno `DefaultDirName={autopf}\...`,
  `;PrivilegesRequired=lowest` bị chú thích, `PrivilegesRequiredOverridesAllowed=dialog`; dữ liệu Windows ở `%APPDATA%\Lotus Share` (không
  có `TsuMIND\`); không có `app-integrity.json`. Lotus Share đã lập Phase `CN2` trong `docs/PLAN.md` để sửa.
- PR lotus-share #160 (đổi `CompanyName`, giữ ID Linux/macOS), phiếu `logs/handover/20261201-DL1_*.md` mục 3.

## 4. Bài học rút ra

- Chuẩn có `MUST` nhưng cổng chỉ "LƯU Ý" ⇒ repo trôi khỏi chuẩn nhiều tuần mà không ai biết; luật cài/cập nhật ảnh hưởng mọi người dùng
  nên cần cổng chặn ở workflow phát hành.
- Đổi định danh cài đặt: đọc mã xem dữ liệu thật sự nằm đâu trước khi viết bước chép; nhưng "không mất dữ liệu" chưa đủ - còn phải đúng
  vị trí chuẩn.

## 6. Tiêu chí xong

- Chuẩn ghi quyết định 09/12, cổng chặn phát hành cho 2.7 + vị trí cài; bảng đạt/chưa đạt toàn hệ; phiếu con đã gửi.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.70.0` (nhánh `kn-0049-cong-cai-dat-cap-nhat`): cổng chặn phát hành `scripts/check-install-update.sh` (đồng
  bộ xuống repo con, test 48 ca), `check-standards.sh` 5e gọi cổng (LƯU Ý tới hết 22/12/2026, từ 23/12/2026 TRƯỢT); `APP_INTEGRITY.md` v2.6.0
  (quyết định 09/12, mục 0.1, 2.7 đúng kiến trúc + Android đổi `applicationId`, 8.1 + `update_gate.silent_test`); `INSTALL_LOCATIONS.md` v1.2.0
  (luật 5 thống nhất `TsuMIND`, chương trình + Start Menu `MUST` khi công cụ đặt được, bảng Inno/NSIS/WiX/Tauri); `TSUMIND_MIGRATION.md` 1.5 (0.5.1).
- **Bảng toàn hệ** (cổng 13.70.0 chạy trên bản sao máy 09/12/2026):

| Repo | Kết quả | Lỗi chính |
| --- | --- | --- |
| lotus-share | TRƯỢT | thiếu `app-integrity.json`; Inno không `lowest`, `PrivilegesRequiredOverridesAllowed=dialog`, `{autopf}\Lotus Share`, lối tắt gốc Start Menu (Phase CN2 đã lập) |
| tsucontact | TRƯỢT | thiếu `app-integrity.json`; Inno `Overrides=dialog`, `{autopf}\TsuContact`, lối tắt gốc |
| tsuswico | TRƯỢT | thiếu `app-integrity.json`; Inno `PrivilegesRequired=admin`, `{autopf}`, `DefaultGroupName=TsuSwico` |
| tsucwico | TRƯỢT | thiếu `app-integrity.json`; Tauri gói `msi`, `perMachine`, thiếu `startMenuFolder`, updater `passive` |
| tsuguard | TRƯỢT | `silent_test`; Tauri `targets` mặc định `all` (có MSI), thiếu `startMenuFolder` |
| tsutmylink | TRƯỢT | chỉ thiếu `update_gate.silent_test` (NSIS đạt) |
| tsufiles | TRƯỢT | chỉ thiếu `update_gate.silent_test` |
| TsuGameLabs luyen-go-phim | TRƯỢT | thiếu `app-integrity.json`; `startMenuFolder: "tsudev"` |
| qulythuchi, sound-db, tsudisk, tsutramon | TRƯỢT | thiếu `app-integrity.json` (bộ cài ngoài phạm vi đọc của cổng - tự rà) |
| tsuscan, tsusync, tsulink, ... | không áp dụng | chưa có workflow phát hành/bộ cài |
| ubnd*, b4djl1h-cmdb | ngoài phạm vi | dự án khách/ngoài hệ TsuMIND |

- **Ngày**: 09/12/2026
- **Ghi chú cho phiên gửi**: lotus-share làm theo Phase CN2 + phiếu con; cổng mới bắt đủ các lỗi mục 3 của phiếu này. Bản sao `tsudev-lotus`
  trên máy cũng trỏ `lotus-share` (trùng), nên dọn.
