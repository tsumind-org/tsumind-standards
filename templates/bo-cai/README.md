# Bộ cài Windows TsuMIND - khuôn dùng ngay

Quy định: [`PACKAGING.md`](../../docs/PACKAGING.md) mục 3.3, [ADR-0074](../../docs/adr/0074-giao-dien-phang-cho-phan-mem.md): phẳng, tối đa 3 lần bấm,
cài xong thấy cửa sổ phần mềm. Cổng kiểm: `check-bo-cai.py` (cổng 5y của `check-standards.sh`).

| Phần mềm | Dùng khuôn | Việc phải làm |
| --- | --- | --- |
| Flutter, C++, C#, Python | `san-pham.iss` (Inno Setup 6) | Thay mọi chỗ `@...@`, đặt `Vietnamese.isl` cạnh tệp, sinh ảnh thuật sĩ từ logo |
| Tauri 2 | `tauri-nsis.json` (ghép vào `tauri.conf.json`), `tauri-hooks.nsh` | Chép `Vietnamese.nsh` của repo `tsuguard`, sinh hai ảnh BMP |
| Avalonia | Không có khuôn ở đây | Lấy dự án `src/TsuFiles.Setup` của repo `tsufiles` làm gốc |

## Ảnh

- Inno: ảnh dọc `wizard-large-*.bmp` (164x314, 202x386, 269x515, 336x643) và ảnh vuông `wizard-small-*.bmp` (58, 77, 97, 124), để ở `assets/brand/app/`.
  Ví dụ script sinh: `tools/brand/sinh_anh_bo_cai.py` của repo `tsutramon`.
- NSIS: `nsis-header.bmp` 150x57, `nsis-sidebar.bmp` 164x314, BMP 24 bit.
- Nền một màu theo token của sản phẩm, chỉ có logo, không chữ, không gradient.

## Sản phẩm buộc phải hiện giấy phép

Bỏ màn giấy phép để giữ 3 lần bấm; câu đồng ý điều khoản nằm ở màn đầu. Giấy phép của mã nguồn gốc buộc hiện nguyên văn thì giữ `LicenseFile`
và ghi lý do ở một dòng riêng phía trên: `; BOCAI-MAY: LicenseFile - <lý do>`. Chương trình dòng lệnh không có cửa sổ để mở thì khai
`; BOCAI-MAY: Run - <lý do>`. Tệp cấu hình Tauri là JSON, không có chú thích nên không miễn được.

## Số lần bấm của từng khuôn

- Inno: màn lối tắt ("Cài đặt"), màn cuối ("Hoàn tất"): 2 lần. Giữ đoạn `CurPageChanged` ở cuối tệp, thiếu nó thì nút vẫn ghi "Tiếp theo".
- Tauri: màn chào, màn nhóm Start ("Cài đặt"), màn cuối: 3 lần. `tauri-hooks.nsh` bỏ màn thư mục và tự sang màn cuối; thiếu hook là 5 lần.

## Nghiệm thu

Cài thử trên Windows thật: đếm số lần bấm, chụp từng màn, chụp cửa sổ hiện ra sau màn cuối. Cài im lặng trong CI không thay được bước này.
