# ADR-0068: Bắt buộc tmux trên máy chạy agent

- **Trạng thái**: CHẤP NHẬN - chủ dự án duyệt trực tiếp ngày 01/01/2027
- **Ngày**: 01/01/2027
- **Liên quan**: `DISK_AND_WSL_SAFETY.md` mục 5.2, 5.3, `MACHINE_REBUILD.md` mục 14, [ADR-0065](0065-ten-va-vai-cua-phien.md), [ADR-0066](0066-nhieu-may-cung-mot-repo.md)

## 1. Bối cảnh

Bộ quy ước đã có `tmux.conf`, `da` và cảnh báo "cần xem" nhưng chỉ ở mức khuyến nghị. Phiên mở thẳng trong cửa sổ terminal thì mất khi cửa sổ đóng.
Với nhiều máy cùng làm một repo, phiên chết giữa chừng còn giữ vùng tệp và thẻ gộp, máy khác phải chờ hết hạn.

## 2. Quyết định

1. Máy Linux/WSL chạy agent **phải** có tmux từ 3.3, `fzf`, linger và `tmux.conf` chuẩn. `cai-may.sh --kiem` báo THIẾU và thoát 1 khi chưa đủ.
2. Phiên `Điều phối`, và phiên trong terminal dự kiến chạy quá 30 phút hoặc chạy khi không có người ngồi máy, **phải** mở trong tmux.
3. Tiếng Việt **phải** hiện đúng: locale có đuôi UTF-8, font có đủ dấu.
4. **Dấu nhắc giống nhau ở mọi máy** (sửa lần hai 02/01/2027, chủ dự án chốt): dạng hai dòng kiểu Kali Linux, bằng `starship` với tệp `scripts/terminal/starship.toml`.
   Chỉ đổi ký tự của dấu nhắc; `MUST NOT` đặt màu, phông, cỡ chữ hay thiết lập khác của cửa sổ terminal. `cai-may.sh --kiem` và `giao-dien.py --kiem`
   mở thử một cửa sổ đăng nhập mới với PATH mặc định của hệ thống, chưa hiện dấu nhắc chung thì báo THIẾU. Chỉ thấy dòng nạp trong tệp thì chưa đủ.
   Máy đã bị bản trước đổi màu thì chạy `giao-dien.py --hoan-mau`.
5. Không áp cho phiên trên web, ứng dụng Claude, IDE và phiên hỏi đáp ngắn.

## 3. Lý do

Chủ dự án làm việc trên nhiều máy, nên nhìn cùng một giao diện thì đỡ nhầm máy, nhầm nhánh: dấu nhắc luôn hiện thư mục, nhánh và tệp chưa commit ở cùng một chỗ.
Bản đầu (31/12/2026) để màu và phông tuỳ chọn vì chúng không làm công việc an toàn hơn; bản sáng 02/01/2027 bắt buộc cả màu và phông.
Bản đó đổi nền mọi cửa sổ Windows Terminal, kể cả PowerShell và cmd, nên chủ dự án chốt lại trong ngày: chỉ ký tự giống Kali, cửa sổ giữ nguyên (phiếu LO-0134).
Phần giữ an toàn cho phiên (sống khi đóng cửa sổ, thanh báo cần xem, chặn ghi clipboard, chữ có dấu) vẫn nằm trong `tmux.conf` chuẩn và ba điểm đầu.

## 4. Hệ quả

- (+) Đóng nhầm cửa sổ không mất phiên; mở lại bằng `da`.
- (+) Máy thiếu tmux, fzf hoặc linger bị báo ngay lúc kiểm, kèm lệnh cần chạy; locale chỉ nhắc, không tính là thiếu.
- (-) Windows khởi động lại hoặc `wsl --shutdown` vẫn mất mọi phiên tmux. Vẫn phải chốt tiến độ vào tệp.
- (-) Điểm 2 chỉ được nhắc khi chạy `ten-phien dieu-phoi`, không có cổng chặn: chặn cứng sẽ hỏng phiên trên web và IDE.
