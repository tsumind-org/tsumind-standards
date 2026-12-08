# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - `NAMING_OLD` quét chuỗi con không phân biệt hoa/thường bắt nhầm định danh thường gặp

- **Mã phiếu**: KN-0039
- **Từ**: tsumind-org/tsufiles (phiên tiếp CN2, 08/12/2026) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 22:55 08/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: thấp
- **AKB**: không

## 1. Bối cảnh

Làm KN-0035 (chạy lại tiêu chí HD-0009 sau khi `check-naming.sh` có `NAMING_OLD`). `check-naming.sh` ghép mẫu thành `(?i:$NAMING_OLD)` và
quét chuỗi con, nên tên cũ trùng tiền tố một từ tiếng Anh phổ biến bắt nhầm định danh hợp lệ. Với `Filee`: `FileExists`, `fileExists`,
`AddFileEntry`, `MoveFileEx`, `SHCreateStreamOnFileEx`, `ZipFileExtensions`, `FileExplorerContextMenus`, `RebuildProfileEditor`,
`SEM_NOOPENFILEERRORBOX` - khoảng 30 trên 1199 dòng ở tsufiles. Cùng rủi ro với tên cũ khác ghép từ từ điển.

## 2. Việc / đề xuất cụ thể

- [x] `NAMING_CONVENTION.md` mục 21.3 + chú thích đầu `check-naming.sh`: nói rõ mẫu là PCRE không phân biệt hoa/thường theo chuỗi con, khuyên
      dùng lookahead/lookbehind khi tên cũ là tiền tố của từ thường (ví dụ `NAMING_OLD='filee(?!x|ntr|rr|dit)'`) và đo số dòng trước/sau.
- [x] (Tuỳ chọn) Cho phép `NAMING_OLD` đọc từ tệp `naming-old.txt` ở gốc repo để CI và người chạy tay dùng cùng một mẫu.

## 3. Bằng chứng

```
NAMING_OLD='Filee' NAMING_STRICT=1 .standards/scripts/check-naming.sh            -> 1199 dòng
NAMING_OLD='filee(?!x|ntr|rr|dit)' NAMING_STRICT=1 .standards/scripts/check-naming.sh -> 1169 dòng (hết dương tính giả)
```

Repo `tsumind-org/tsufiles`, `docs/PLAN.md` Phase DT2; phiếu `logs/handover/20261204_HD-0009.tsufiles_doi-ten-du-an-goc.md` mục 4.

## 4. Bài học rút ra

- Cổng tên cũ phải đo dương tính giả trước khi bật chế độ nghiêm; một dòng bắt nhầm khiến người sửa thêm allowlist rộng, che vi phạm thật.
- Thử cổng theo hai chiều: thêm một dòng sai ⇒ đỏ, và đếm các từ khớp (`grep -oiP '\w*<tên>\w*' | sort | uniq -c`) ⇒ thấy ngay từ bị bắt nhầm.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Ghi hướng dẫn mẫu lookahead trong tài liệu | Không đổi script, repo tự chọn mẫu | Mỗi repo tự đo | tsufiles |
| B. Script tự thêm ranh giới từ | Ít nhầm hơn mặc định | Bỏ sót tên cũ dính liền chữ khác (`fileeDir`, `CloseFilee`) - là vi phạm thật | - |

## 6. Tiêu chí xong

- Tài liệu `NAMING_OLD` có cảnh báo dương tính giả + ví dụ mẫu loại trừ.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: phương án A + tuỳ chọn, bộ quy ước `13.64.0`. `NAMING_CONVENTION.md` v1.9.0 mục 21.3 thêm khối "Dương tính giả" (đếm từ
  khớp bằng `git grep -ohiP '\w*filee\w*' | sort | uniq -c`, mẫu lookahead, cấm `\b` và allowlist rộng); chú thích đầu `check-naming.sh`;
  `check-naming.sh` đọc `naming-old.txt` ở gốc repo khi không đặt `NAMING_OLD` (biến thắng tệp, tệp không bị quét). Test thêm 5 ca, mọi ca đạt.
  Phương án B (tự thêm ranh giới từ) không làm - bỏ sót vi phạm thật như phiếu đã nêu.
- **Ngày**: 08/12/2026
- **Ghi chú cho phiên gửi**: sau khi đồng bộ `13.64.0`, tsufiles có thể ghi `filee(?!x|ntr|rr|dit)` vào `naming-old.txt` và gọi CI bằng
  `NAMING_STRICT=1 .standards/scripts/check-naming.sh` không cần biến.
