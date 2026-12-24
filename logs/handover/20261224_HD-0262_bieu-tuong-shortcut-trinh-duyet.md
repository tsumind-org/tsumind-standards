# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Chuẩn biểu tượng shortcut trình duyệt

- **Mã phiếu**: HD-0262
- **Từ**: phiên máy phát triển chính (thư mục home, ngoài repo) - **Đến**: `tsumind-standards` (phiên điều phối)
- **Thời điểm**: 23:12 24/12/2026, cập nhật 25/12/2026
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: vừa - làm cùng HD-0260
- **AKB**: LES-20261224-2017-32c8 (`_global`)

## 1. Bối cảnh

Chủ dự án thấy khó phân biệt các shortcut vì ô nào cũng gắn logo Edge hoặc Firefox, và giao agent chọn cách tối ưu rồi đưa vào bộ quy ước. Phiếu này bổ sung HD-0260; script trong `agent-kb/_global/trinh-duyet/` đã đổi, dùng bản mới nhất.

## 2. Việc / đề xuất cụ thể

- [x] Khi làm HD-0260, thêm quy tắc biểu tượng vào mục "Trình duyệt theo tài khoản" của `MACHINE_REBUILD.md`:
  - Mỗi hồ sơ một hình riêng: ảnh đại diện của tài khoản, hoặc logo dự án; chưa có ảnh thì dùng một ký hiệu Segoe MDL2.
  - Kèm khung màu riêng và 2 chữ viết tắt; `MUST NOT` gắn logo trình duyệt vào biểu tượng.
  - Hai hồ sơ không dùng hình và màu gần giống nhau; xem thử ở cỡ 48 px và 24 px trước khi chốt.
- [x] `MUST NOT` chép thư mục `anh/` vào repo này: repo công khai, ảnh đại diện gắn với tài khoản cá nhân.
- [x] Test phần kiểm danh sách thêm hai trường: `chu` (2 ký tự), `bieu_tuong` (mã hex 4 ký tự, không bắt buộc).

## 3. Bằng chứng

- Máy hiện tại: đổi 20 shortcut của 9 hồ sơ (Desktop, Start Menu, taskbar), kiểm lại `KET QUA: du`; chạy `-Cai` lần hai không đổi gì.
- Ảnh chụp Desktop: cả 9 biểu tượng hiện đúng hình mới.
- Nút đã ghim trên taskbar ban đầu còn hiện hình cũ. Cập nhật lại thời gian sửa của shortcut rồi báo Windows vẽ lại (`SHChangeNotify`) thì hiện đúng, không cần đăng nhập lại.

## 4. Bài học rút ra

- Tên tệp biểu tượng kèm mã băm nội dung để tránh bộ đệm của Windows; script chỉ ghi lại shortcut khi biểu tượng lệch.
- Lưu lại shortcut có thể làm mất mã taskbar: đọc mã trước, kiểm và gắn lại sau khi lưu.
- Ở cỡ 24 px trở xuống chữ không đọc được bên cạnh hình: chỉ giữ hình và màu.

- Edge chỉ lưu sẵn ảnh hồ sơ của tài khoản Microsoft. Ảnh tài khoản Google nằm trong bộ nhớ đệm hình của trình duyệt, lẫn ảnh của tài khoản khác: phải đối chiếu đúng chủ trước khi dùng, chỉ đọc tệp ảnh, không đọc cookie hay phiên đăng nhập.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Đã so ba kiểu: chữ + logo trình duyệt (các ô giống nhau), chỉ ảnh đại diện (hai tài khoản có hình gần giống dễ nhầm), ảnh + khung màu + chữ (chọn).

## 6. Tiêu chí xong

- `MACHINE_REBUILD.md` có quy tắc trên; repo công khai không có ảnh đại diện, email hay danh sách tài khoản.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: quy tắc biểu tượng ở `MACHINE_REBUILD.md` mục 20; test kiểm `chu` và `bieu_tuong`, kèm ca trùng màu, trùng chữ; test chặn `danh-sach.json` và thư mục `anh/` lọt vào repo.
- **Ngày**: 25/12/2026, `v13.150.0`
- **Ghi chú cho phiên gửi**: hai hình gần giống nhau vẫn phải xem bằng mắt, script chỉ bắt được trùng hẳn.
