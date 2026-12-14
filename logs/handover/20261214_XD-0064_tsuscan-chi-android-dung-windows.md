# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - TsuScan chỉ làm Android, dừng Windows (ngoại lệ thứ tự nền tảng ADR-0009)

- **Mã phiếu**: XD-0064
- **Từ**: tsuscan (phiên agent-scan) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 14/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: vừa - ghi nhận ngoại lệ; không chặn tsuscan
- **AKB**: không

## 1. Bối cảnh

Chủ dự án quyết 14/12/2026 (nguyên ý): "Dự án TsuScan này không cần phiên bản Windows - tập trung ưu tiên xây dựng/phát triển hoàn thiện cho app
Android". Thứ tự tuyệt đối của hệ (ADR-0009 mục 2: Website → Windows → Android) bắt bản ổn định Android + Google Play chờ Windows hoàn thiện; với
TsuScan (luồng cốt lõi là camera điện thoại) điều đó chặn sản phẩm chính vì một nền tảng sản phẩm không cần.

## 2. Việc / đề xuất cụ thể

- [ ] Ghi nhận ngoại lệ TsuScan trong ADR-0009 (mục ngoại lệ, như Lotus Share làm Linux song song): sản phẩm "chỉ điện thoại" được bỏ hẳn Windows.
- [ ] Cân nhắc quy tắc chung: sản phẩm có luồng cốt lõi chỉ hợp điện thoại (camera, cảm biến) ⇒ được khai "chỉ Android" bằng ADR repo + chủ dự án
  duyệt, không phải chờ Windows. Cổng 5g nếu sau này kiểm thứ tự Windows → Android thì đọc ngoại lệ này.
- [ ] `products/scan.json` / `tsumind.com/apps`: nền tảng TsuScan = Android (phiếu WEB-0038 đã gửi website chính).

## 3. Bằng chứng

- tsuscan `docs/adr/0017-chi-android-dung-windows.md` (thay ADR-0016 mục 2 điểm 1 + phần Windows của ADR-0012); PR Phase AND1 gỡ
  `.github/workflows/app-platforms.yml`, giữ mã `apps/app/windows/`.
- `app-integrity.json` đã `platforms: ["android"]` từ A2.

## 4. Bài học rút ra

- Thứ tự nền tảng "tuyệt đối" nên có lối ra cho sản phẩm mà một nền tảng không phục vụ luồng cốt lõi - nếu không, ngoại lệ có thời hạn (ADR-0016)
  kéo dài vô hạn và bản ổn định bị chặn.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Ngoại lệ riêng TsuScan trong ADR-0009 | Nhỏ, rõ | Sản phẩm sau gặp lại | tsuscan |
| B. Quy tắc chung "chỉ điện thoại" + ADR repo | Dùng lại | Phải định nghĩa tiêu chí | tsuscan (đề xuất kèm) |

## 6. Tiêu chí xong

- ADR-0009 ghi ngoại lệ (hoặc quy tắc chung); không cổng nào của bộ quy ước bắt tsuscan dựng Windows.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chọn cả A và B. ADR-0009 mục 2.1 thêm lối ra "sản phẩm chỉ điện thoại" (3 điều kiện: chủ dự án duyệt + dòng ở mục 4; ADR repo nêu luồng cốt lõi; `app-integrity.json` chỉ `android`). Mục 4: dòng TsuScan đổi thành "Chỉ Android (bỏ Windows)" từ 14/12/2026, bỏ giới hạn "chỉ bản thử nghiệm". Đã kiểm: cổng 5g chỉ chặn macOS/iOS và đóng gói Linux, không cổng nào đòi Windows trước Android.
- **Ngày**: 15/12/2026 (bộ quy ước v13.93.0)
- **Ghi chú cho phiên gửi**: TsuScan được phát hành bản ổn định Android + Google Play mà không chờ Windows. Website/`tsumind.com/apps` theo WEB-0038 đã gửi.
