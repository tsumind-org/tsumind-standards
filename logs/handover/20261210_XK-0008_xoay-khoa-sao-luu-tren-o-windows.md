# PHIẾU XK-0008 - xoay-khoa-sao-luu-tren-o-windows

- **Mã phiếu**: XK-0008
- **Trạng thái**: MỞ
- **Người phát hiện**: phiên bộ quy ước (MH1, nhắc lại ở HD-0172) - **Thời điểm**: 10/12/2026
- **Mức độ**: Cao

## 1. Bí mật

Khoá `age` bản rõ đã ghi ở `logs/MH1_TRACKER.md`, mục 👤 1 (gồm cả bản trên thiết bị thứ hai). Phiếu này theo dõi việc xoay; vị trí và
chi tiết xem tại đó, không chép lại.

## 2. Việc

- [x] Khoá cũ (`tsudev-backup.key`) mở được đúng 3 tệp: `khoa-render-20261115.env.age`, `truoc-drop-20261105.dump.age`, `truoc-p1-20261114.dump.age` (11/12/2026).
- [ ] Xoá bản rõ: gốc ổ E: ĐÃ xoá (shred + rm); bản trên điện thoại `Download/age-key/` còn (đường Phone Link không cho xoá) - 👤 xoá tay trên điện thoại. Không cần cất khoá cũ nữa.
- [x] Xoay: 3 tệp giải mã bằng khoá cũ, mã hoá lại bằng `backup-age.env` (khoá mới), so sha256 bản rõ khớp, thay tệp cũ; khoá cũ không còn mở tệp `.age` nào dưới E:/tsudev-sao-luu, ~/sao-luu, ~/agent-kb.
- [ ] Ghi dòng kiểm toán ở mục 3, đóng phiếu và đánh dấu mục MH1.

## 3. Nhật ký

- 10/12/2026 - mở phiếu.
- 11/12/2026 - chủ dự án ủy quyền rõ (ngoại lệ HARD STOP 4a): agent chuyển khoá về KEY=VALUE tạm ngoài NTFS, xoay 3 tệp, huỷ bản tạm và bản gốc E:. Còn 👤 xoá bản trên điện thoại.
