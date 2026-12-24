# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Cấu hình trình duyệt khi dựng máy mới

- **Mã phiếu**: HD-0260
- **Từ**: phiên máy phát triển chính (thư mục home, ngoài repo) - **Đến**: `tsumind-standards` (phiên điều phối)
- **Thời điểm**: 21:23 24/12/2026
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: vừa - trước lần dựng máy kế tiếp
- **AKB**: LES-20261224-2017-32c8, LES-20261224-2017-6172 (`_global`)

## 1. Bối cảnh

Chủ dự án muốn agent điều phối trên máy mới tự cấu hình trình duyệt giống máy hiện tại, chủ dự án chỉ còn đăng nhập. `MACHINE_REBUILD.md` chưa có phần này.
Script và danh sách đã có ở `agent-kb`, thư mục `_global/trinh-duyet/`.

## 2. Việc / đề xuất cụ thể

- [x] Rà soát `trinh-duyet-may.ps1`, chép vào `scripts/` (giữ UTF-8 có BOM), thêm test cho phần kiểm danh sách.
- [x] Thêm mục "Trình duyệt theo tài khoản" vào `MACHINE_REBUILD.md` và một dòng ở bảng thứ tự, sau bước cài hook và quyền. Dùng các bước trong README của thư mục trên.
- [x] `MUST NOT` chép `danh-sach.json` hay email, tên hồ sơ cá nhân vào repo này vì repo công khai; chỉ trỏ tới `agent-kb`.
- [x] Máy khác (laptop, máy nơi làm việc): hỏi chủ dự án cần hồ sơ nào trước khi thêm vào danh sách.
- [x] Xử lý cùng KN-0075, KN-0076.

## 3. Bằng chứng

- Máy hiện tại: `-Cai` rồi kiểm đều ra `KET QUA: du`, 9 hồ sơ, không đổi gì thêm khi chạy lại.
- Hồ sơ Firefox thử: tạo mới, đọc mã taskbar, gắn shortcut, chạy lại không tạo trùng; đã dọn.
- Ghi lại `Local State` của Edge trên bản sao: 0 khác biệt.
- **Chưa thử**: tạo hồ sơ Edge trên máy chưa từng có hồ sơ.

## 4. Bài học rút ra

- Tách phần công khai (script) khỏi phần riêng tư (danh sách tài khoản) ngay từ đầu.
- Mã taskbar của Firefox phụ thuộc đường dẫn hồ sơ: đọc trên từng máy, không chép.
- Edge tự viết lại tham số trong shortcut: so tên hồ sơ, không so cả chuỗi.
- Chính sách `RestoreOnStartup` của Edge chỉ chạy trên máy do tổ chức quản lý; `--restore-last-session` thử không có tác dụng. Phải chọn tay một lần.
- Không chép cookie hay mật khẩu giữa các máy; chủ dự án đăng nhập lại.
- Gỡ phần mềm không tự động hoá: chỉ liệt kê để chủ dự án duyệt.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng.

## 6. Tiêu chí xong

- Agent điều phối trên máy mới làm được theo `MACHINE_REBUILD.md` mà không cần đọc lại phiên này; script báo `KET QUA: du` sau khi chủ dự án đăng nhập.
- Không có email hay danh sách tài khoản trong repo công khai.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `scripts/trinh-duyet-may.ps1` (UTF-8 có BOM) và `scripts/test-trinh-duyet-may.py` (21 ca); `MACHINE_REBUILD.md` mục 20 và bước 10b, sau bước cài hook và quyền. Repo này không
  có danh sách, ảnh hay email. Bản ở đây siết thêm: báo rõ trường sai, chặn hồ sơ trùng tên, màu, chữ, thư mục, và thêm `-ChiKiemDanhSach`. Danh sách thật (9 hồ sơ) qua được phần kiểm này.
- **Ngày**: 25/12/2026, `v13.150.0`
- **Ghi chú cho phiên gửi**: từ nay sửa script ở `tsumind-standards`; đề nghị xoá bản `.ps1` trong `agent-kb` và sửa README ở đó trỏ sang đây để không có hai bản. Chưa chạy `-Cai` với bản mới,
  và việc tạo hồ sơ Edge trên máy mới hoàn toàn vẫn chưa thử. Laptop LM và máy nơi làm việc: hỏi chủ dự án cần hồ sơ nào khi tới lượt cài.
