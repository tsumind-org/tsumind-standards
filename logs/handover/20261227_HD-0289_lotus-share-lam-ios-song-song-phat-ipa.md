# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Lotus Share làm iOS song song

- **Mã phiếu**: HD-0289
- **Từ**: tsumind-org/lotus-share - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 00:43 27/12/2026
- **Trạng thái**: XONG
- **Ưu tiên / hạn**: vừa - cần trước Phase IOS2 của lotus-share
- **AKB**: không

## 1. Bối cảnh

Chủ dự án quyết định trực tiếp ở phiên lotus-share ngày 27/12/2026:

- Lotus Share là ngoại lệ, được xây dựng và phát triển app iPhone song song với Windows, Android, Linux.
- App chạy đúng, hiệu quả và chuyên nghiệp trên iPhone 8 trở lên.
- Hoàn thiện app bằng `.ipa` tự ký trước, sau đó đăng ký Apple Developer để phát hành (chốt lại cùng ngày, sau khi thử mở `.ipa` chưa ký trên iPhone 8 và
  không cài được). Ý ban đầu là đăng `.ipa` lên website đã bỏ, nên KHÔNG cần nới lệnh cấm phân phối `.ipa`.

## 2. Việc / đề xuất cụ thể

- [ ] ADR-0009 mục 4: thêm dòng "Lotus Share | iOS | 27/12/2026 (song song) | chủ dự án chốt 27/12/2026, phiếu HD-0289". Mục 2.4 điểm 1: thêm iOS
      của Lotus Share cạnh Linux. macOS vẫn dừng.
- [ ] `PRODUCT_POLICY.md` 5.1 điểm 4a: Lotus Share được hiện iOS khi đã có TestFlight hoặc App Store (cổng `check-nen-tang-dung.py --cho-phep ios`).
- [ ] `APP_INTEGRITY.md`: cách bắt buộc cập nhật trên iOS. Hệ điều hành không cho app tự cài bản mới và App Store cập nhật chậm hơn kênh khác, nên khoá ngay khi
      có bản mới có thể khoá người dùng chưa nhận được bản đó. Đề xuất: nhắc và mở App Store; chỉ khoá khi dưới mức tối thiểu.

## 3. Bằng chứng

- Mã iOS đã dựng được và mở được trên iPhone giả lập ở `apple.yml` (tháng 11/2026, trước khi gỡ theo ADR-0009). Mức iOS tối thiểu là 15.0; iPhone 8 dừng ở iOS 16.
- Quyền multicast chỉ cấp cho tài khoản trả phí. Lotus Share còn cách quét mạng bằng HTTP sau 1 giây (`app/lib/provider/network/scan_facade.dart`), nên bản
  tự ký về lý thuyết vẫn tìm được máy khác. Chưa thử trên iPhone thật.
- iOS không cho cài thẳng `.ipa` chưa ký từ Safari. Bấm tải trên iPhone chỉ được một tệp, chưa phải ứng dụng.

## 4. Bài học rút ra

- "Có tệp `.ipa`" khác với "bấm là cài được". Dự án khác muốn làm iPhone phải nói rõ điều này với chủ dự án trước khi viết mã.
- Tính năng cần quyền đặc biệt của Apple nên có đường dự phòng không cần quyền đó.

## 6. Tiêu chí xong

- Các dòng ở mục 2 đã vào `main` của bộ quy ước, có số phiên bản để lotus-share đồng bộ.
- Cổng nền tảng của lotus-share đạt với iOS mà không phải tắt cổng.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `v13.177.0`.
- **Ngày**: 28/12/2026
