# ADR-0074: Phần mềm và bộ cài Windows dùng kiểu phẳng hoàn toàn

- **Trạng thái**: Chấp nhận (02/01/2027)
- **Người quyết định**: chủ dự án (trả lời trực tiếp 02/01/2027, chọn qua tệp mẫu ba phương án)
- **Thay**: [ADR-0033](0033-mau-duoc-trung-chuan-app-chung.md) mục 2 điểm 3, phần kiểu "Kính nhẹ, nút gradient dịu". Phần còn lại của ADR-0033 giữ nguyên
- **Bổ sung**: `DESIGN_SYSTEM.md` v5.6.0 mục 5.1; `PACKAGING.md` v1.13.0 mục 3.3; `templates/app-ui/`
- **Nguồn**: phiếu HD-0339 (kiểm định bảy phần mềm Windows)

## 1. Bối cảnh

Lần kiểm định bảy phần mềm Windows cho thấy người mới gặp khó ngay từ đầu: bộ cài nhiều màn, còn ảnh mặc định của công cụ; có phần mềm cài xong
không hiện cửa sổ nào; màn đầu nhiều nút, hai nút làm cùng một việc. Chuẩn kính và gradient cũng khó làm giống nhau giữa web, Flutter, Avalonia, C++ và
khung bộ cài, nên mỗi nơi ra một kiểu.

## 2. Quyết định

1. **Phẳng hoàn toàn** cho mọi phần mềm (máy tính, di động, tool) và bộ cài Windows: nền một màu, nút một màu, không bóng, không kính mờ, không
   gradient. Phân tách bằng đường kẻ mảnh và khoảng trống. Nút và ô nhập bo 6px, thẻ và hộp thoại bo 8px.
2. **Màn đầu tiên** theo một khung: cột trái 4-6 mục, một câu trạng thái, một nút chính; chi tiết nằm sau một lần bấm.
3. **Bộ cài** trông như phần mềm, tối đa 3 lần bấm tới khi thấy cửa sổ phần mềm, màn cuối mở ra cửa sổ dùng được.
4. **Website không đổi.** Lựa chọn của chủ dự án chỉ nói về phần mềm và bộ cài.
5. **Chuyển dần**: phần mềm đã phát hành đổi ở lần phát hành kế có sửa giao diện; màn mới làm phẳng ngay. Repo fork chỉ áp cho màn của mình.
6. Trường token của kiểu cũ được giữ để website và bản cũ không gãy; app không dùng. Tên lớp trong `app-ui.css` giữ nguyên nên repo con dùng mẫu
   chỉ cần đồng bộ là đổi kiểu.

## 3. Phương án đã cân nhắc

| Phương án | Kết luận |
| --- | --- |
| A - Phẳng hoàn toàn | **Chọn.** Làm giống nhau ở mọi công nghệ, chạy nhẹ trên máy yếu, đo tương phản đơn giản |
| B, C - giữ một phần bóng, kính hoặc gradient | Loại: khung bộ cài Inno, NSIS không vẽ được, máy yếu chậm hơn |
| Đổi cả website | Không làm: ngoài phạm vi chủ dự án chọn |

## 4. Hệ quả

- Gói `tsumind_ui` (Flutter) và các app tự vẽ kiểu cũ phải sửa ở lần phát hành kế. Trong lúc chuyển, hai app có thể khác kiểu.
- Không còn bóng nên menu và hộp thoại dùng viền đậm hơn (`border-control`, đạt 3:1) để tách khỏi nền.
- Mẫu cũ ở loạt phiếu HD-0141 đến HD-0150 hết hiệu lực về kiểu dáng.
