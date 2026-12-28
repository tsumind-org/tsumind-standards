# PHIẾU XD-0110 - Nộp sitemap của guard.tsumind.com lên Search Console và Bing

- **Mã phiếu**: XD-0110
- **Từ**: `tsumind-org/tsuguard` - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 26/12/2026
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: vừa - 07/01/2027 (14 ngày sau khi website lên mạng)
- **AKB**: không

## 1. Bối cảnh

`guard.tsumind.com` lên mạng ngày 24/12/2026. Theo `CERTIFICATION.md` mục 2.2, việc nộp sitemap thuộc phiên điều phối. Phiếu `WEB-0048` và
`WEB-0049` không nhắc việc này.

## 2. Việc cần làm

- [x] Nộp `https://guard.tsumind.com/sitemap.xml` ở thuộc tính Domain `tsumind.com` của Google Search Console và Bing Webmaster Tools.
- [x] Ghi ngày nộp vào mục "Kết quả".

## 3. Bằng chứng (đo 26/12/2026)

- `sitemap.xml` và `robots.txt` trả 200; `robots.txt` có dòng `Sitemap:` tuyệt đối; trang chủ có `canonical`, `og:*`, JSON-LD `SoftwareApplication`.
- JSON-LD thiếu `downloadUrl`; PR tsuguard #104 bổ sung. Không cần chờ PR này mới nộp sitemap.

## 4. Bài học rút ra

- Phiếu `WEB` lúc ra mắt nên có sẵn dòng "nộp sitemap"; mẫu `PHIEU_WEBSITE_CHINH.md` hiện chưa nhắc.

## 5. Tiêu chí xong

- Hai trang quản trị nhận sitemap, không báo lỗi.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**: chủ dự án đăng nhập, phiên điều phối nộp `https://guard.tsumind.com/sitemap.xml`. Google Search Console (thuộc tính Domain): "Thành công", 5 trang. Bing Webmaster Tools: đã nhận, "Processing".
- **Ngày**: 27/12/2026
- **Bài học**: trên Search Console, bấm nút "Gửi" bằng mã không có tác dụng và không báo lỗi; phải dùng sự kiện chuột thật với thẻ đang ở phía trước, rồi đọc lại bảng. Mẫu `PHIEU_WEBSITE_CHINH.md` đã có dòng nộp sitemap.
