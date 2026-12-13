# PHIẾU TRAO ĐỔI - Bắt buộc tương phản biểu tượng/menu với nền, thống nhất thứ tự "Sáng / Tối / Hệ thống", cấp lại màu xanh dương cho TsuScan

- **Mã phiếu**: XD-0061
- **Loại**: XD (yêu cầu của chủ dự án cần bộ quy ước xử lý; có xung đột phân vùng màu)
- **Từ**: `tsumind-org/tsuscan` (phiên agent-scan) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 22:50 13/12/2026
- **Trạng thái**: HOÀN THÀNH (bộ quy ước 13.90.0)
- **Liên quan**: BG-0008 (tsuscan: sửa thanh điều hướng + nhận màu mới), `DESIGN_SYSTEM.md` mục "Biểu tượng trên nền trạng thái (từ v4.1.0)", ADR-0016

## 1. Bối cảnh

Chủ dự án (13/12/2026), khi dùng TsuScan trên điện thoại ở chế độ Sáng: thanh điều hướng dưới "Tài liệu / Quét / Tìm kiếm / Cài đặt" vẽ biểu
tượng tab đang chọn màu **trắng** trên viên chỉ báo nhạt ⇒ khó nhận ra tab đang chọn. Chủ dự án yêu cầu bộ quy ước **bắt buộc tuyệt đối** mọi
lập trình viên/agent đặt màu biểu tượng/icon/menu tương phản ("đối xứng") với màu nền chứa nó, để biểu tượng không bị lẫn vào nền.

Quy tắc đã có (`DESIGN_SYSTEM.md`, từ v4.1.0, có nêu đúng lỗi này ở Sound Db, Quly Thu Chi 24/11/2026), nhưng **không có cổng tự động** ⇒
TsuScan (bộ quy ước 13.89.0) vẫn lọt: `NavigationBarThemeData` chỉ đặt `indicatorColor`, không đặt `iconTheme` ⇒ Material 3 lấy
`onSecondaryContainer` (trắng).

## 2. Đề nghị bộ quy ước

### 2.1. Tương phản biểu tượng/menu - nâng từ quy tắc lên cổng (MUST)

- Ghi rõ trong `DESIGN_SYSTEM.md` + `ACCESSIBILITY.md`: mọi biểu tượng, icon, mục menu, nhãn tab phải đạt >= 3:1 (biểu tượng) / >= 4.5:1 (chữ)
  so với **nền thật ngay sau nó** ở mọi trạng thái (thường, đang chọn, hover, nhấn, vô hiệu) và cả Sáng/Tối - cấm biểu tượng trùng/gần màu nền.
- Cổng tự động (gợi ý, phiên điều phối chọn):
  - Flutter: cổng tĩnh `check-*.sh` báo lỗi khi `NavigationBarThemeData`/`NavigationRailThemeData`/`TabBarTheme` có `indicatorColor` mà
    thiếu `iconTheme` (hoặc `labelTextStyle`); mẫu test widget dùng chung đo tương phản biểu tượng đang chọn/chưa chọn với viên chỉ báo ở
    `ThemeMode.light` + `dark`.
  - Web/desktop: mẫu kiểm (axe/Playwright) đo trạng thái đang chọn của thanh điều hướng/tab ở cả hai chế độ.
- Phiếu `HD` tới mọi repo có app để tự rà (thanh điều hướng, tab, chip, nút phân đoạn, menu).

### 2.2. Thứ tự + nhãn chọn chế độ giao diện (MUST, đồng bộ mọi sản phẩm)

- Bộ chọn giao diện hiển thị đúng thứ tự **"Sáng / Tối / Hệ thống"** (như TsuScan trên điện thoại), nhãn đúng chữ "Hệ thống"; mặc định vẫn
  là "Hệ thống" (`DESIGN_SYSTEM.md` mục 1, v3.8.0).
- Hiện lệch: Tsu Tmy Link dùng thứ tự "Theo hệ thống / Sáng / Tối" (`apps/tmylink/lib/l10n/app_vi.arb` khoá `themeSystem` = "Theo hệ thống");
  chính `templates/mau-giao-dien/khung.html` của bộ quy ước ghi "sáng/tối/theo hệ thống" (`AGENT_PROTOCOL.md` dòng ~607) ⇒ sửa mẫu + cổng
  kiểm (khoá chuỗi/thứ tự) + phiếu `HD` cho các app lệch.

### 2.3. Cấp lại màu chủ đạo TsuScan thành xanh dương tươi (xung đột phân vùng màu)

- Chủ dự án yêu cầu màu chủ đạo TsuScan là **xanh dương trẻ trung, hiện đại, năng động**. Hiện `tokens/products/scan.json` = xanh thép
  (`primary` Sáng `#506C7A`, Tối `#8CAAB9`; hue 230, chroma 0.04) vì vùng xanh đậm đã có TsuMIND 249, TsuDEV 233, TsuCwico 212 (ADR-0016 bổ
  sung 08/12/2026, khi đó chủ dự án chọn mẫu A). Seed logo là `#2F8BFF`.
- Cần phiên điều phối: chọn hue/chroma xanh dương tươi cho `scan` mà vẫn phân biệt được với TsuMIND/TsuDEV/TsuCwico (hoặc trình chủ dự án mẫu
  nếu phải chen vùng), đạt mọi ngưỡng tương phản (`on-primary` >= 4.5:1...), cập nhật ADR-0016, phát hành bộ quy ước. TsuScan nhận qua
  `sync-standards.sh` (BG-0008); không tự ghi đè màu trong app.

## 3. Việc tsuscan đã/ sẽ làm

- Phiên sau (BG-0008) sửa ngay thanh điều hướng theo quy tắc hiện có, thêm test tương phản; nhận màu mới khi bộ quy ước phát hành.

## 4. Bài học rút ra

- Quy tắc giao diện không có cổng tự động sẽ lặp lại lỗi đã được mô tả trong chính quy tắc (Sound Db, Quly Thu Chi 24/11 → TsuScan 13/12).

## 5. Kết quả (phiên nhận điền)

- **Quyết định**:
  - 2.1: `DESIGN_SYSTEM.md` v5.2.0 mục 1.1 + `ACCESSIBILITY.md` v2.1.0; cổng mới `scripts/check-giao-dien-app.py` (A1-A5: Flutter
    NavigationBar/Rail/TabBar, Android BottomNavigationView; test 35 ca, đồng bộ xuống repo con); mẫu test đo thật Flutter + Playwright ở
    `templates/app-ui/`. Chạy thử: bắt đúng `tsuscan/apps/app/lib/src/ui/theme/app_theme.dart:189` (A1).
  - 2.2: thứ tự + nhãn "Sáng / Tối / Hệ thống" bắt buộc, cổng B1-B4; sửa `templates/mau-giao-dien/khung.html`, `AGENT_PROTOCOL.md`.
    Phiếu HD-0209 + phiếu con cho tsutmylink, tsuguard, tsudisk, app-la-ban.
  - 2.3: không còn xung đột - ADR-0033 (10/12) đã bỏ luật cách sắc độ của ADR-0016; chủ dự án 13/12 nói rõ thêm "màu bất kỳ, không tránh
    trùng" (ADR-0033 mục 5). TsuScan sang bảng dùng chung `xanh-tuoi` (gieo từ logo `#2F8BFF`: hue 256,5, C 0,19; nút Sáng `#0166D0`,
    Tối `#67A8FF`; gradient + bóng sinh tự động). tsuscan nhận qua `sync-standards.sh` lên `v13.90.0`.
- **Phiên bản bộ quy ước**: 13.90.0
- **Ngày**: 13/12/2026
