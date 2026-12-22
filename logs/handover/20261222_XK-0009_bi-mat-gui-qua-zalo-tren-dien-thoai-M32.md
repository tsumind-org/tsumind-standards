# PHIẾU XOAY KHOÁ - Bí mật nhiều dự án đã đi qua Zalo (điện thoại M32)

> Mẫu theo `SECURITY_BASELINE.md` mục 12.3. KHÔNG ghi giá trị bí mật, kể cả một phần, vào phiếu này.

- **Mã phiếu**: 20261222_XK-0009
- **Trạng thái**: MỞ
- **Người phát hiện**: phiên agent repo `qlld` (thử APK qua adb, chủ dự án ủy quyền quét + xoá mọi gói/khoá) - **Thời điểm**: 22/12/2026 tối
- **Mức độ**: Cao

## 1. Tổng hợp

Quét bộ nhớ dùng chung + thư mục dữ liệu app + thùng rác của điện thoại M32 (theo tên, theo nội dung bằng `grep -l`, theo danh sách
tệp trong zip). Mọi tệp dưới đây ĐÃ XOÁ khỏi điện thoại 22/12/2026 (`adb rm`; bản chép tạm để nhận diện đã `shred`); quét lại sạch.
Thư mục Zalo = tệp đã đi qua máy chủ Zalo ⇒ coi như ĐÃ LỘ.

| Tệp | Nơi | Nhận diện | Phiếu riêng |
|---|---|---|---|
| `quansu-phat-hanh.jks`, `mat-khau-kho-khoa.txt`, `quansu-bi-mat-20261104.zip`, `khoa-ung-dung.txt` | Download, Zalo | khoá ký Android + bí mật ứng dụng quansu | quansu `20261222-XK2` |
| `tsudev-cwico-updater-20261104.zip` | Zalo | `updater.key` + `.password` Tsu Cwico | tsucwico `20261222-XK3` |
| `cloudflare.env` (15/11/2026) | Zalo | `CLOUDFLARE_API_TOKEN` + account id (khác tài khoản UBND) | không cần: verify trả lỗi 1000 ở cả `/user/tokens/verify` và `/accounts/<id>/tokens/verify` ⇒ token đã chết |
| `cert.pem` (282 byte, 19/04/2026) | Zalo | HARD STOP (`noleak-inspect`: RAW_TOKEN) - không đọc; cỡ vừa khoá riêng EC | 👤 xác định |
| `SECRETS-MOI.md` (12,7 KB), `secrets-moi.env.gpg` (6,4 KB) | Zalo | HARD STOP (MIXED_RAW, có dòng "Passphrase"); bản .gpg + passphrase có thể cùng đi qua Zalo | 👤 xác định |
| `HUONG-DAN-THU-HOI-TOKEN.md` (15,6 KB), `CLAUDE.md` (16,6 KB) | Zalo | HARD STOP (chuỗi giống token; `CLAUDE.md` có mục GitHub/GCP/Cloudflare/Supabase/Render) | 👤 xác định |
| `tsudev-swico-*.zip` (2), `tsudev-conventions.zip` | Zalo | không có tệp bí mật theo tên | - |

## 2. Việc của chủ dự án

- [x] Xoá các tin nhắn/tệp trên trong Zalo ở mọi phía và trên mọi máy đăng nhập Zalo (chủ dự án, 22/12/2026)
- [ ] Cho biết `SECRETS-MOI.md`, `secrets-moi.env.gpg`, `HUONG-DAN-THU-HOI-TOKEN.md`, `CLAUDE.md`, `cert.pem` chứa bí mật nền tảng nào
      (chỉ TÊN) ⇒ agent kiểm còn hiệu lực không và tự xoay nhóm A/B (ADR-0019, ADR-0031); khoá ký phát hành/updater chỉ chủ dự án
- [ ] Không chắc ⇒ coi mọi token GitHub/GCP/Cloudflare/Supabase/Render tạo TRƯỚC 15/11/2026 còn hiệu lực là đã lộ: thu hồi
- [ ] Đóng phiếu khi các phiếu riêng (quansu XK2, tsucwico XK3) đóng

## 3. Kết quả

- 22/12/2026 - phiếu mở; điện thoại M32 đã sạch - phiên `qlld`
- 22/12/2026 (khuya) - chủ dự án báo đã xoá mọi tệp trong Zalo; agent quét lại M32 (tên, nội dung, thùng rác, thư mục Zalo): sạch.
  Agent KHÔNG kiểm được bản trên máy chủ Zalo/máy khác. Việc xoá khỏi Zalo coi như xong; bí mật vẫn coi là ĐÃ LỘ ⇒ phiếu chờ xoay.

## Bài học rút ra

Điện thoại cá nhân và app nhắn tin không phải kênh chuyển bí mật. Khi quét lộ khoá nên quét cả thiết bị di động nối adb: `find /sdcard/`
(có dấu `/` cuối - `/sdcard` là liên kết), gồm `Android/data` của app nhắn tin và thùng rác `Android/.Trash`; zip thì liệt kê tên tệp bên trong.
