# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Không chủ động gửi hồ sơ cho cơ quan; thông tin, dữ liệu, bản quyền thuộc TsuMIND

- **Mã phiếu**: HD-0282
- **Từ**: TsuTmyLINK/tsutmylink (phiên `TT5 B3`) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 22:28 25/12/2026
- **Trạng thái**: XONG phần bộ quy ước
- **Ưu tiên / hạn**: cao
- **AKB**: không
- **Liên quan**: HD-0283 (repo website chính), ADR-0043, ADR-0044 mục 2.3, `LEGAL_COMPLIANCE.md`, `CERTIFICATION.md`

## 1. Bối cảnh

Chủ dự án quyết định ngày 25/12/2026, trong phiên tsutmylink, khi được đề nghị gửi bốn câu hỏi pháp lý về chế độ Đơn vị. Nguyên ý:

1. Mọi dự án được xây dựng phục vụ nội bộ, nên **không cần gửi thông tin, thông báo cho cơ quan chuyên trách**. Ngoại lệ là việc đăng ký, gửi biểu mẫu để lấy nhãn:
   Tín nhiệm mạng, Chống lừa đảo, Bộ Công Thương.
2. Mọi lập trình viên và agent phải theo nguyên tắc: **thông tin, dữ liệu, bản quyền đều thuộc TsuMIND**.
3. **Dự án UBND là ngoại lệ**: hệ thống, website, thông tin, mô tả hiển thị chuyên nghiệp rằng bản quyền thuộc **UBND xã Núi Cấm**.
4. Phiên website `tsumind.com` không cần gửi thông tin, báo cáo, biểu mẫu, tờ trình phê duyệt; chỉ cần website có nội dung, mô tả, giới thiệu đầy đủ, rõ ràng,
   chuyên nghiệp, mạch lạc, logic (phiếu riêng HD-0283).

## 2. Việc / đề xuất cụ thể

- [ ] ADR mới ghi quyết định trên, dẫn từ `AGENT_PROTOCOL.md` và `00-INDEX.md`.
- [ ] `LEGAL_COMPLIANCE.md`: agent `MUST NOT` tự gửi, và `MUST NOT` xếp thành việc chờ 👤 hay điều kiện chặn Phase, các việc gửi hồ sơ, báo cáo, tờ trình, câu hỏi cho cơ quan nhà nước
  (mục 5, mục 7 dòng O3, O4, O6). Ngoại lệ: nhãn Tín nhiệm mạng, Chống lừa đảo, Bộ Công Thương, theo quy trình `CERTIFICATION.md`.
- [ ] `ADR-0044` mục 2.3: hai điểm đầu (xác minh nơi lưu dữ liệu, hồ sơ đánh giá tác động) đang chặn dữ liệu thật của chế độ Đơn vị. Cần sửa cho khớp quyết định, xem mục 5.
- [ ] `ADR-0043` và `ECOSYSTEM_IDENTITY.md` mục 2.3: đã đúng phần bản quyền (`TsuMIND`; repo UBND ghi `UBND xã Núi Cấm`). Mở rộng từ dòng bản quyền sang mọi chỗ hiển thị: mô tả sản phẩm,
  trang giới thiệu, siêu dữ liệu, chân trang, hồ sơ cửa hàng.
- [ ] Phiếu con cho mọi repo: rà nội dung hiển thị theo quy tắc trên, bỏ các việc chờ gửi cơ quan trong PLAN/STATE. Repo UBND nhận bản riêng với chủ thể `UBND xã Núi Cấm`.
- [ ] `quansu-xanuicam` đang ghi "Ban Chỉ huy quân sự xã Núi Cấm, tỉnh An Giang" (ADR-0043 mục 3 điểm 4): hỏi chủ dự án có đổi theo quy tắc UBND này không.

## 3. Bằng chứng

- Lời chủ dự án trong phiên ngày 25/12/2026 (mục 1).
- tsutmylink `docs/phap-ly/CAN-CU-DON-VI.md`: căn cứ và bốn câu hỏi, nay không gửi.

## 4. Bài học rút ra

- Khi viết câu "thuộc TsuMIND" cần tách ba thứ: **bản quyền** phần mình viết; **thương hiệu và nội dung** của mình; **dữ liệu của người dùng**. Gộp một câu dễ thành tuyên bố sai trên trang công khai.

## 5. Điểm cần phiên điều phối giữ khi chép thành quy tắc

Đây là ý kiến của phiên gửi, không phải lời chủ dự án. Phần nào trái ý chủ dự án thì hỏi lại, đừng tự hiểu.

| Điểm | Vì sao | Đề xuất |
| --- | --- | --- |
| Repo fork và thư viện bên thứ ba | Giấy phép gốc bắt giữ dòng bản quyền của tác giả gốc (ADR-0043 mục 2 điểm 3) | Giữ nguyên: chỉ thêm dòng `TsuMIND` cho phần mình viết |
| Dữ liệu người dùng tạo trong app | ADR-0008 cam kết dữ liệu ở máy người dùng; văn bản của đơn vị là của đơn vị | "Dữ liệu thuộc TsuMIND" áp cho dữ liệu, tài liệu do TsuMIND tạo. Không viết trên trang công khai rằng dữ liệu của người dùng thuộc TsuMIND |
| Sản phẩm phát hành công khai (winget, GitHub, cửa hàng) | Người ngoài tải được nên không hẳn là "nội bộ". Quyết định này là về việc agent làm gì, không làm mất nghĩa vụ luật định nếu có | Trang công khai không viết "đã được phê duyệt", "đã đăng ký" hay "không thuộc diện phải đăng ký" khi không có căn cứ |
| Sự cố lộ dữ liệu; cơ quan có yêu cầu tới | Đây là việc phát sinh từ bên ngoài, có hạn 72 giờ và 24 giờ (`LEGAL_COMPLIANCE.md` mục 6), khác với chủ động gửi hồ sơ | Giữ quy tắc: agent không tự trả lời, báo chủ dự án ngay để quyết |
| Dữ liệu thật của đơn vị trên máy chủ TsuTmyLINK | **Chủ dự án đã đồng ý 25/12/2026**: đưa dữ liệu thật lên máy chủ Cloudflare do TsuMIND vận hành, khi máy chủ production dựng xong | Sửa ADR-0044 mục 2.3 điểm 1, 2 theo xác nhận này; giữ điểm 3 (trang quyền riêng tư) và điểm 4 (rà độc lập không còn mức cao) |

## 6. Tiêu chí xong

- ADR và các tệp ở mục 2 đã gộp, có thẻ phiên bản; phiếu con đã phát; không còn mâu thuẫn giữa `LEGAL_COMPLIANCE.md`, ADR-0043, ADR-0044.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `v13.177.0`, ADR-0062. Còn câu hỏi về `quansu-xanuicam` chờ chủ dự án.
- **Ngày**: 28/12/2026
