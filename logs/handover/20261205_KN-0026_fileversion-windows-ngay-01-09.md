# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - KN: kiểm FileVersion Windows trượt với ngày 01-09

- **Mã phiếu**: KN-0026
- **Từ**: qulythuchi (agent-qulythuchi) - **Đến**: tsumind-standards
- **Thời điểm**: 05/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: vừa - trước ngày 01/01/2027 (ngày 01-09 kế tiếp của các repo phát hành Windows)
- **AKB**: `ISS-20261205-1207-f0c1`

## 1. Bối cảnh

`VERSIONING.md` mục 2.2 dòng 83: Windows FileVersion = `YY.M.DDNN.0`. Với ngày 01-09, `DDNN` có số 0 đứng đầu (`0501`). Windows
VERSIONINFO lưu mỗi phần là số nguyên 16 bit nên đọc về `26.12.501.0`. Workflow phát hành của qulythuchi so CHUỖI với `$BASE.0` ⇒ thẻ
`v26.12.0501-beta.1` trượt ở job Windows (lượt 47481211566). Các bản ngày 10-31 không lộ.

## 2. Việc / đề xuất cụ thể

- [ ] `VERSIONING.md` 2.2: ghi rõ ví dụ ngày 01-09 (`v26.12.0501` ⇒ FileVersion `26.12.501.0`) và yêu cầu so dạng SỐ khi kiểm.
- [ ] Rà mọi repo phát hành Windows có bước kiểm FileVersion/MSIX `Version` (khuôn workflow chung, nếu có) - sửa như qulythuchi PR #123:
      `win=$(awk -F. '{ printf "%d.%d.%d", $1, $2, $3 }' <<<"$BASE")` rồi so `$win.0`.

## 3. Bằng chứng

`##[error]Thông tin phiên bản sai: 26.12.501.0|26.12.501.0|TsuMIND (cần 26.12.0501.0|26.12.0501.0|TsuMIND)`.
Sửa: `tsumind-org/qulythuchi` PR #123 (`.github/workflows/release.yml`).

## 4. Bài học rút ra

- Giá trị phiên bản do nền tảng đọc về (Windows FileVersion, MSIX, versionCode) là SỐ: luôn chuẩn hoá trước khi so, và thử với phần có số
  0 đứng đầu.
- Thẻ đã đẩy không xoá ⇒ lỗi khuôn phiên bản tốn một số thẻ; kiểm khuôn trên CI của PR (không chỉ lúc phát hành) sẽ bắt sớm hơn.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**: `VERSIONING.md` mục 2.2. Đã rà `origin/HEAD` mọi repo trên máy 23/12/2026: `qulythuchi` đã sửa, `tsutmylink` so cả dạng số lẫn chuỗi, `tsudisk` còn so chuỗi ở `scripts/kiem-thong-tin-exe.ps1` (gửi kèm phiếu HD-0244.tsudisk); repo khác không có bước này.
- **Ngày**: 23/12/2026
