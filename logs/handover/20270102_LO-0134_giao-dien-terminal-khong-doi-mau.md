# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Giao diện terminal chỉ đổi ký tự, không đổi màu và chức năng cửa sổ

- **Mã phiếu**: LO-0134
- **Từ**: xanuicam/ubnd (phiên `Thi công UBND DELL`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 13:05 02/01/2027
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - chủ dự án yêu cầu
- **AKB**: không

## 1. Bối cảnh

Chủ dự án thấy các cửa sổ terminal WSL/Ubuntu trên DELL (và ASUS) chuyển sang nền xám. Nguyên nhân: `scripts/terminal/giao-dien.py --ghi` ghi `colorScheme: One Half Dark` (nền `#282C34`) cùng phông và cỡ chữ vào `profiles.defaults` của Windows Terminal, tức đổi cả mọi hồ sơ (PowerShell, cmd).

Ý chủ dự án (02/01/2027), nguyên văn: "Mục đích của bộ quy ước nhằm đảm bảo mọi máy tính sẽ cài đặt và cấu hình các cửa sổ dòng lệnh terminal có giao diện ký tự giống Kali Linux chứ không phải thay đổi toàn bộ cửa sổ" và "chỉ cài đặt/cấu hình ký tự mà không làm ảnh hưởng/thay đổi màu sắc và các chức năng khác của cửa sổ terminal".

## 2. Việc / đề xuất cụ thể

- [x] Sửa ADR-0068 mục 2 điểm 4, `scripts/terminal/README.md` mục 1.1 và `giao-dien.py`: chỉ cấu hình phần ký tự; không đặt `colorScheme`, nền, theme hay thiết lập khác của cửa sổ terminal. `--kiem` không báo thiếu vì màu.
- [x] Dấu nhắc phải giống Kali Linux. `starship.toml` hiện cho dạng `thư-mục on nhánh` + `❯`, chưa phải dạng hai dòng của Kali (`┌──(người㉿máy)-[thư mục]` / `└─$`).
- [x] Phông và cỡ chữ: chủ dự án không nhắc riêng. Đề xuất không đặt cỡ chữ; chỉ đặt phông nếu dấu nhắc cần ký tự mà phông sẵn có không hiển thị. Chưa rõ thì hỏi chủ dự án.
- [x] Hoàn lại `profiles.defaults.colorScheme` trên các máy đã chạy `--ghi` (DELL, ASUS, máy khác nếu có). Có bản sao lưu `settings.json.bak-*` cạnh tệp cấu hình; đừng chép đè cả tệp vì có thể mất thay đổi làm sau đó.

## 3. Bằng chứng

- `scripts/terminal/giao-dien.py:18` (`MUON`) và hàm `ghi_wt`; commit `c6daddf`.
- DELL: `settings.json.bak-20270102-013733` có `profiles.defaults` trống; tệp hiện tại có `colorScheme: One Half Dark`.
- Ảnh chủ dự án gửi: cửa sổ trên DELL và ASUS đều nền xám.

## 4. Bài học rút ra

- Yêu cầu "giao diện giống máy kia" không được suy ra thành đổi thiết lập chung của ứng dụng người dùng đang dùng. Chỉ đổi đúng thứ được yêu cầu, và nói rõ trước những gì sẽ đổi.

## 6. Tiêu chí xong

- Máy mới chạy bộ cài: dấu nhắc kiểu Kali, màu và thiết lập cửa sổ terminal giữ nguyên như trước khi cài (có bài thử).
- DELL và ASUS đã trở lại màu cũ.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: dấu nhắc hai dòng kiểu Kali; bỏ hẳn phần ghi Windows Terminal; thêm `giao-dien.py --hoan-mau` trả lại màu, phông, cỡ chữ theo bản sao lưu. DELL đã hoàn lại.
- **Ngày**: 02/01/2027
- **Ghi chú cho phiên gửi**: giữ MỞ tới khi ASUS (và máy khác đã chạy `--ghi`) hoàn lại; báo qua kênh phiếu #81. Phông và cỡ chữ cũng trả về như cũ vì dấu nhắc Kali không cần phông riêng.
