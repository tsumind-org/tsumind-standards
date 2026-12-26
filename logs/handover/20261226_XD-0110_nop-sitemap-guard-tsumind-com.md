# PHIẾU XD-0110 - Nộp sitemap của guard.tsumind.com lên Search Console và Bing

- **Mã phiếu**: XD-0110
- **Từ**: `tsumind-org/tsuguard` - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 26/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa - 07/01/2027 (14 ngày sau khi website lên mạng)
- **AKB**: không

## 1. Bối cảnh

`guard.tsumind.com` lên mạng ngày 24/12/2026. Theo `CERTIFICATION.md` mục 2.2, việc nộp sitemap thuộc phiên điều phối. Phiếu `WEB-0048` và
`WEB-0049` không nhắc việc này.

## 2. Việc cần làm

- [ ] Nộp `https://guard.tsumind.com/sitemap.xml` ở thuộc tính Domain `tsumind.com` của Google Search Console và Bing Webmaster Tools.
- [ ] Ghi ngày nộp vào mục "Kết quả".

## 3. Bằng chứng (đo 26/12/2026)

- `sitemap.xml` và `robots.txt` trả 200; `robots.txt` có dòng `Sitemap:` tuyệt đối; trang chủ có `canonical`, `og:*`, JSON-LD `SoftwareApplication`.
- JSON-LD thiếu `downloadUrl`; PR tsuguard #104 bổ sung. Không cần chờ PR này mới nộp sitemap.

## 4. Bài học rút ra

- Phiếu `WEB` lúc ra mắt nên có sẵn dòng "nộp sitemap"; mẫu `PHIEU_WEBSITE_CHINH.md` hiện chưa nhắc.

## 5. Tiêu chí xong

- Hai trang quản trị nhận sitemap, không báo lỗi.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
