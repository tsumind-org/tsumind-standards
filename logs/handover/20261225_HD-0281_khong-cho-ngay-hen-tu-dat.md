# PHIẾU HD - Không chờ ngày hẹn tự đặt: đủ điều kiện thì làm ngay

- **Mã phiếu**: HD-0281
- **Từ**: website chính `tsumind-org/tsumind` - **Đến**: phiên điều phối `tsumind-org/tsumind-standards`
- **Thời điểm**: 25/12/2026
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu trong phiên tsumind ngày 25/12/2026: các dự án phải được xây dựng liên tục, không dừng để chờ mốc ngày trong kế hoạch khi việc đã đủ
điều kiện; áp dụng cho mọi dự án của hệ, kể cả UBND. Phiếu không mang uỷ quyền: xác nhận với chủ dự án trước khi sửa quy ước.

## 2. Việc / đề xuất cụ thể

- [x] `AGENT_PROTOCOL.md`: dòng hẹn ngày trong PLAN/STATE `MUST` ghi **điều kiện** cần đạt và **lý do** phải là ngày đó. Gặp dòng hẹn thì đo điều kiện, đạt
      là làm ngay.
- [x] Chỉ giữ ngày khi: đã hứa công khai với người dùng; hạn pháp lý hoặc hết hạn thật; chờ bên ngoài (kho ứng dụng, winget, DNS); cần thời gian
      theo dõi để có số đo, nhất là trước khi xoá dữ liệu không lấy lại được.
- [x] Còn việc phải chờ thì làm Phase kế tiếp không phụ thuộc nó, không dừng phiên.
- [x] Không đổi: duyệt PR, xác nhận của chủ dự án trước việc không hoàn tác được, cổng kiểm.
- [x] Chuyển phiếu con cho các repo, gồm các dự án UBND.

## 3. Bằng chứng

- tsumind hẹn gỡ bí mật chung `VERSIONS_RAISE_TOKEN` ngày 15/01/2027. Đo 25/12/2026: không workflow nào ở 27 repo còn dùng, nên gỡ được ngay.
- Ngược lại, ngày 25/01/2027 của TsuDisk và Sound Db đã công bố ở `/privacy` và kèm xoá dữ liệu, nên giữ; máy chủ tự chạy nên không chặn việc nào.

## 4. Bài học rút ra

- Mốc ngày không ghi lý do thì phiên sau không biết được phép làm sớm hay không.

## 5. Phương án và lý do

Không áp dụng (phiếu HD).

## 6. Tiêu chí xong

- Quy ước có mục trên; các repo đã nhận phiếu con.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (`v13.159.0`): chủ dự án xác nhận trực tiếp trong phiên điều phối ngày 25/12/2026. `AGENT_PROTOCOL.md` mục 4.5; bỏ luật dừng chờ `/clear` sau mỗi Phase (mục 4.2, 4.3.1).
- **Phiếu con**: 21 repo hệ TsuMIND nhận qua PR đồng bộ `v13.159.0`; `tsumind` do phiên của repo đó tự đồng bộ; 6 repo UBND nhận phiếu qua PR riêng.
  `app-lich` nhận khi máy DELL xong việc ở repo đó.
- **Ngày**: 25/12/2026
