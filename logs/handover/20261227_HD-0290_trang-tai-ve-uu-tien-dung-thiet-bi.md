# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - trang Tải về hiện trước bản đúng thiết bị đang truy cập

- **Mã phiếu**: HD-0290
- **Từ**: tsumind-org/lotus-share - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 00:43 27/12/2026
- **Trạng thái**: XONG phần bộ quy ước
- **Ưu tiên / hạn**: cao
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu trực tiếp ngày 27/12/2026, áp cho mọi sản phẩm, lập trình viên và agent của hệ: khi người dùng mở trang Tải về, website phải ưu tiên
bản phù hợp với thiết bị, hệ điều hành và phần cứng đang truy cập, để người không rành công nghệ vẫn tải và cài được. Lý do: trang Tải về của các
dự án đang liệt kê quá nhiều tệp, người dùng không biết bấm nút nào.

Quy ước hiện chỉ yêu cầu chọn sẵn tab lệnh cài theo hệ điều hành (`PACKAGING.md` mục 8). Chưa có quy tắc cho nút tải tệp.

## 2. Việc / đề xuất cụ thể

- [ ] Thêm mục "Trang Tải về theo thiết bị" (`MUST`) vào `PRODUCT_POLICY.md` mục 5.1 hoặc `PACKAGING.md` mục 8, nội dung đề xuất:
  1. **Một nút chính.** Màn đầu chỉ có một nút tải lớn cho thiết bị đang truy cập, ghi tên hệ điều hành bằng lời thường ("Tải cho Windows"), kèm
     phiên bản, dung lượng và 2-4 bước cài ngay dưới nút.
  2. **Phần còn lại thu gọn.** Hệ điều hành khác, kiến trúc khác, bản di động, CLI, mã băm, lệnh cài và lệnh kiểm chứng nằm trong mục đóng sẵn "Thiết bị khác
     và tuỳ chọn nâng cao". Không xoá thông tin kiểm chứng.
  3. **Không dùng tên kỹ thuật làm nhãn chính** (x64, arm64-v8a, AppImage, SHA-256). Ghi "Phù hợp với hầu hết máy Windows".
  4. **Nhận diện trên máy người dùng**, bằng `navigator.userAgentData` rồi `userAgent`. Không gửi thông tin thiết bị đi đâu, không lưu, không SDK.
  5. **Không đoán liều.** Trình duyệt không cho biết chắc mọi phần cứng. Không chắc kiến trúc thì đưa bản chạy được trên mọi máy của hệ đó (Android: APK
     đa kiến trúc). Không chắc hệ điều hành thì hiện 2-3 thẻ chọn bằng biểu tượng.
  6. **Các ca phải xử lý**: iPad báo mình là máy Mac (kiểm thêm `maxTouchPoints`); trình duyệt trong Zalo/Facebook thường chặn tải tệp (hướng dẫn mở bằng trình
     duyệt chính); Windows ARM; Chromebook.
  7. **Thiết bị chưa có bản**: nói thẳng "Chưa có bản cho thiết bị này", đưa mã QR hoặc liên kết để mở trên thiết bị khác. Không đưa tệp không chạy được.
  8. **Mở trên máy tính** thì có thêm mã QR để tải cho điện thoại.
  9. **Luôn có lối đổi** "Không phải máy của bạn? Chọn thiết bị khác". Tắt JavaScript vẫn thấy đủ các thẻ hệ điều hành.
  10. Nút tải ở trang chủ theo cùng quy tắc, dùng chung một hàm nhận diện.
- [ ] Đưa hàm nhận diện và khối giao diện mẫu vào gói giao diện chung (ADR-0051) để các repo không viết lại.
- [ ] Cổng CI: kiểm trang Tải về bằng các `userAgent` mẫu (Windows, Windows ARM, Android, iPhone, iPad, Linux, macOS, Zalo, không JavaScript). Mỗi ca đúng một nút chính.
- [ ] Gửi phiếu con cho mọi repo có trang Tải về, và áp cho `tsumind.com/apps`.

## 3. Bằng chứng

Trang `lotus.tsumind.com/tai-ve/` (`website/src/pages/tai-ve.astro`): mục "Tải nhanh" hiện tới 4 nút chính ngang hàng, tiếp theo là lệnh cài của mọi hệ, rồi danh sách
đủ mọi gói kèm mã băm. Bản phát hành 26.12.2502 có 32 tệp. Không có đoạn mã nào nhận diện thiết bị.

## 4. Bài học rút ra

- Trang Tải về phải trả lời "tôi bấm vào đâu", không phải "chúng tôi phát hành những gì".
- Nhận diện sai mà không có lối đổi còn tệ hơn không nhận diện.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Nhận diện trong trình duyệt, trang vẫn tĩnh | Không gửi dữ liệu, 0 đồng, dùng chung được | Cần đường dự phòng khi tắt JavaScript | lotus-share (chọn) |
| B. Nhận diện ở máy chủ | Đúng ngay lần vẽ đầu | Mất bộ đệm trang tĩnh, máy chủ phải xử lý thông tin thiết bị | không |

lotus-share làm trước theo phương án A để lấy mẫu (Phase WEB1 của repo). Có thể dùng mẫu đó thay vì chờ viết mới.

Bổ sung 27/12/2026: mẫu đã gộp ở lotus-share PR #259 - nhận diện `website/public/theme.js`, khối giao diện `website/src/pages/tai-ve.astro`, cổng `website/scripts/check-thiet-bi.mjs` (16 loại máy).
Hai điều chỉnh so với mục 2: máy chưa có bản hoặc không chắc thì không có nút chính, chỉ có thẻ chọn; hỏi chip ARM bằng `userAgentData.getHighEntropyValues`, hệ điều hành đọc từ `userAgent`.

## 6. Tiêu chí xong

- Quy tắc đã vào `main` của bộ quy ước, có số phiên bản; có mẫu dùng chung và cổng kiểm.
- Đã gửi phiếu con cho mọi repo có trang Tải về.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `v13.177.0`, `PACKAGING.md` mục 8.2, mẫu `templates/trang-tai-ve/`. Repo có trang Tải về làm ở lần sửa website kế tiếp.
- **Ngày**: 28/12/2026
