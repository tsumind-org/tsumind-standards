# PHIẾU KN-0018 - Kho gói chỉ cho nền tảng đang dừng (tap Homebrew) và ngoại lệ tên trong tệp sinh ra

- **Mã phiếu**: KN-0018
- **Từ**: homebrew-tap (phiên `homebrew-tap-5f`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 04/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Liên quan**: HD-0007.homebrew-tap, ADR-0009 mục 2.4, NAMING_CONVENTION mục 21; PR tsumind-org/homebrew-tap#17, #18

## 1. Bối cảnh

`homebrew-tap` chỉ phục vụ macOS. Toàn bộ CI của repo (cài thử cask, kiểm đổi tên, cập nhật 6 giờ) chạy trên `macos-latest`, nên
cổng 5g của `check-standards.sh` trượt ngay khi sync `13.28.0`.

## 2. Kinh nghiệm dùng lại được

1. **Kho gói của nền tảng đang dừng**: giữ kho và bản đã phát hành, nhưng chuyển CI sang Ubuntu: kiểm cú pháp (`ruby -c` cho cask),
   catalog khớp nguồn, cổng tên và cổng quy ước. Workflow cập nhật tự động chỉ còn `workflow_dispatch`. Công cụ cập nhật phải **bỏ
   qua** (không dừng) khi Release mới không còn tệp của nền tảng đang dừng, nếu không một sản phẩm ngừng macOS sẽ chặn cập nhật mọi
   sản phẩm xử lý sau nó (đúng lỗi phiếu MAC0 đã báo).
2. **Ngoại lệ tên trong tệp sinh ra**: JSON (`catalog.json`) không gắn được `TMNC-EXCEPTION`. Khai trong `allowlist-legacy.txt` bằng mẫu
   khớp cả nội dung dòng (`^catalog.json:[0-9]*:.*sound\.tsudev\.com`), không khai cả tệp, để tên cũ mới phát sinh vẫn bị bắt.
3. **Ruby/cask**: `TMNC-EXCEPTION` đặt làm chú thích cuối dòng (`url "..." # TMNC-EXCEPTION`) vẫn hợp lệ với `ruby -c`.
4. **Thứ tự PR**: đổi tên cask trước khi gỡ job CI còn dùng tên cũ sẽ làm CI đỏ. Chia hai PR: PR của máy (cask, tài liệu) giữ cask cũ;
   PR cần chủ sở hữu duyệt (workflow, NOTICE) xoá cask cũ cùng lúc với việc gỡ job.

## 3. Đề xuất cho bộ quy ước

- [ ] `PACKAGING.md` hoặc ADR-0009 mục 2.4: thêm một đoạn "kho gói chỉ cho nền tảng đang dừng" theo điểm 1.
- [ ] `check-naming.sh` phần chú thích allowlist: thêm ví dụ điểm 2.

## 4. Việc cho repo khác (chưa có phiếu riêng)

- `sound.tsumind.com` và `pkg.tsumind.com` chưa phân giải DNS (đo 04/12/2026, trong khi `lotus.` và `files.tsumind.com` trả `200`).
  Cask `sound-db` và docstring `catalog.py` đang giữ tên cũ kèm `TMNC-EXCEPTION`. Phiên điều phối giao cho repo chủ host.

## 5. Bài học rút ra

- Kiểm cổng nền tảng (5g) ngay sau khi sync, trước khi lập kế hoạch đổi tên: thay đổi workflow cần chủ sở hữu duyệt, nên phải tách PR sớm.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**: `PACKAGING.md` mục 2.2 thêm quy tắc kho gói của nền tảng đang dừng.
- **Ngày**: 23/12/2026

**KHÔNG LÀM**: ví dụ allowlist cho `catalog.json`: chỉ một repo cần, đã ghi ở phiếu này.
