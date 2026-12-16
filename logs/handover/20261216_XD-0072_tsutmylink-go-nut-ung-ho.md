# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - tsutmylink gỡ nút "Ủng hộ" (ngoại lệ ADR-0030)

- **Mã phiếu**: XD-0072
- **Từ**: TsuTmyLINK/tsutmylink (phiên `agent-tsutmylink`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 16/12/2026
- **Trạng thái**: ĐÓNG (16/12/2026, `v13.99.3`)
- **Ưu tiên / hạn**: vừa - trước bản phát hành kế của tsutmylink
- **AKB**: không

## 1. Bối cảnh

Chủ dự án 16/12/2026 yêu cầu gỡ nút "Ủng hộ" khỏi app Tsu Tmy LINK. `PRODUCT_POLICY.md` mục 3 (bảng nơi phân phối) ghi bản tải trực tiếp/winget/Scoop/APK ngoài Play
"Có" nút; ADR-0030 mục 3 điểm 2 chỉ quy định chỗ đặt và cách hiện, không có câu `MUST` buộc có nút. Repo đã ghi ngoại lệ ở ADR-0018 của repo.

## 2. Việc / đề xuất cụ thể

- [x] Ghi nhận ngoại lệ tsutmylink (ADR-0018 của repo), hoặc nới bảng `PRODUCT_POLICY.md` mục 3: cột "Nút Ủng hộ" ở các nơi phân phối
      không phải cửa hàng thành "MAY có (chủ dự án quyết theo app)", để cổng/rà soát sau này không coi việc thiếu nút là lệch chuẩn.
- [x] Nếu có cổng hoặc mẫu kiểm sự có mặt của nút (hiện chưa thấy trong `scripts/`), thêm cơ chế miễn trừ theo repo.

## 3. Bằng chứng

- Repo tsutmylink nhánh `uh1/go-nut-ung-ho`: gỡ `support-button`, `showSupportDialog`, `supportEnabled`, `supportUrl`, chuỗi `support*`;
  gỡ bước CI kênh Play kiểm nút; test hồi quy "Giới thiệu không có chữ ủng hộ". Modal xác nhận + danh sách trắng cho các lối ra còn lại
  GIỮ NGUYÊN.
- `docs/adr/ADR-0018-go-nut-ung-ho.md` của repo tsutmylink.

## 4. Bài học rút ra

- Quy định "có nút X" nên ghi rõ là `MUST` hay `MAY`; bảng "Có/Không" theo nơi phân phối dễ bị đọc thành bắt buộc.
- Gỡ một tính năng bị tách theo kênh dựng thì gỡ luôn bước CI/test theo kênh của nó, thay bằng test hồi quy "không còn" ở mọi kênh.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Ngoại lệ theo repo (ADR repo) | Không đổi chuẩn chung | Mỗi app muốn bỏ nút lại phải viết ADR | tsutmylink |
| B. Nới bảng thành `MAY` | Chủ dự án quyết theo app, khỏi ADR lẻ | Đổi chuẩn chung (minor) | tsutmylink |

## 6. Tiêu chí xong

- Bộ quy ước ghi nhận A hoặc B; không cổng nào trượt vì tsutmylink thiếu nút.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chọn A - `PRODUCT_POLICY.md` v7.4.2 mục 3 có danh sách ngoại lệ đích danh, hiện chỉ `tsutmylink`; ADR-0030 mục 4 trỏ tới. Không
  chọn B vì chủ dự án chỉ quyết cho một app. Đã tìm trong `scripts/`: không cổng nào kiểm sự có mặt của nút nên không cần cơ chế miễn trừ.
- **Ngày**: 16/12/2026
- **Ghi chú cho phiên gửi**: đồng bộ >= `13.99.3` khi tiện; không chặn bản phát hành kế. Giữ modal mục 3.9 và test hồi quy như ADR-0018.
