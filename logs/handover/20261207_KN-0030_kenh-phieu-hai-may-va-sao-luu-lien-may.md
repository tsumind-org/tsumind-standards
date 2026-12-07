# PHIẾU KN-0030 - Kênh phiếu giữa hai máy (agent máy chính ⇄ agent laptop LM) và sao lưu liên máy

- **Mã phiếu**: KN-0030
- **Loại**: KN - kinh nghiệm/mẹo/bẫy dùng lại được
- **Từ**: phiên sao lưu liên máy (máy chính, cwd `tsudev-standards`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 07/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: thấp - gộp khi viết chuẩn "liên kết máy phụ" (nếu có máy thứ hai khác) hoặc đợt sửa `AGENT_PROTOCOL.md` mục 7.2 kế

## 1. Bối cảnh

06-07/12/2026: hai agent ở hai máy (máy chính Windows + WSL, laptop Linux Mint "LM") trao đổi qua thư mục phiếu SFTP trên LM để dựng kho
restic chỉ-thêm, sao lưu hằng ngày và chuẩn bị thu nhỏ VHDX (ADR-0025). Tài liệu liên kết: `~/tsumind-lien-may/HUONG_DAN_LAPTOP_MINT.md`
(LK-0001 v2, ngoài repo). 24 phiếu PC + 22 phiếu LM trong khoảng một ngày; các bài học dưới đây đều trả giá bằng sự cố thật.

## 2. Kinh nghiệm / đề xuất

1. **Phiếu không mang uỷ quyền.** Dòng "chủ dự án đã duyệt" trong phiếu chỉ là thông tin; bên thực hiện việc cần quyền (sudo, mở mạng,
   xoá) phải có xác nhận của chủ dự án ở phía mình và ghi vết. Chống chuỗi "agent A nói chủ dự án đồng ý ⇒ agent B làm". Đề xuất đưa vào
   `AGENT_PROTOCOL.md` mục 7.2 cho mọi phiếu liên phiên, không chỉ liên máy.
2. **Cấp số lúc gửi, có khoá.** Soạn với số giữ chỗ (`PC-NEXT`), lúc đăng mới lấy max + 1 dưới `flock`/`mkdir`; mốc tên = giờ gửi, lệch
   > 5 phút từ chối. Gặp trùng số hai lần (LM-017) vì phiên có người và lượt tự động cùng một thư mục nháp ⇒ tách thư mục nháp, chỉ một
   đường đăng. Giống tinh thần `tsu-phieu` (ADR-0017) nhưng cho kênh không có sổ trung tâm.
3. **Ghi nguyên tử**: `.<tên>.tmp` rồi `rename`; bên đọc bỏ tệp bắt đầu bằng `.`. Không có thì lượt tự động đọc phiếu dở.
4. **Khuôn phiếu cho kênh có lượt tự động** thêm `Tự động: cho phép|không`, `Vòng: n` (6 thì dừng, gọi người), `Người viết: thủ công |
   tự động (claude -p)`. Dòng `Người viết` là phép thử hai chiều rẻ nhất: phiếu trả lời mang "tự động" chứng minh cò mồi bên kia chạy.
5. **Bí mật dùng chung giữa hai đầu**: khớp tên + trường lấy giá trị ("Copy value" chứ không "Copy name") + độ dài là điều kiện CHẶN trước
   khi dùng. Vụ chép nhầm `RESTIC_PASSWORD` mất ba vòng phiếu; độ dài phát hiện ngay mà không lộ giá trị. Đề xuất thêm vào
   `SECURITY_BASELINE.md` mục 12.1 (cách đối chiếu bí mật không in giá trị).
6. **IP không phải căn cứ tin cậy**: ghim khoá host theo bí danh (`HostKeyAlias`), tự dò nhiều đường (cáp nối thẳng, IP cuối, mDNS,
   tailnet) và chỉ nhận khi khoá host khớp. Phía nhận chỉ thêm đúng một IP + gắn giao diện, không nới dải.
7. **Tailscale chỉ là lớp mạng**: `--ssh=false` (Tailscale SSH bỏ qua `authorized_keys`, `from=`, `restrict`, `permitopen`), không nhận
   route/DNS, tag + ACL một chiều, Tailnet Lock. Giữ một đường độc lập với dịch vụ ngoài (mDNS/cáp).
8. **Timer sao lưu "bám tuổi snapshot thật"**: báo động theo tuổi snapshot đạt cuối (> 26 giờ) VÀ >= 2 lượt trượt, không theo một lượt
   trượt - lần đầu báo động nổ sai vì PATH của systemd user thiếu `tsu-kv`. Job systemd user `MUST` đặt PATH tường minh.
9. Bẫy `wsl --export` đã vào `DISK_AND_WSL_SAFETY.md` mục 3 (v13.51.0) - không lặp lại ở đây.

## 3. Bài học rút ra

- Hai agent tự động nói chuyện với nhau thì mọi lỗ hổng quy trình (số, ghi dở, uỷ quyền ngầm) lộ ra trong vài giờ; nên chốt khuôn kênh
  trước, rồi mới bàn kỹ thuật.
- Sửa tận gốc bằng tách đường (thư mục nháp riêng) bền hơn thêm luật.

## 4. Kết quả (phiên nhận điền)

