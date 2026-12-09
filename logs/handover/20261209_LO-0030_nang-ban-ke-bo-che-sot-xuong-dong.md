# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bộ che của `nang-ban-ke.py` sót giá trị có ký tự xuống dòng

- **Mã phiếu**: LO-0030
- **Từ**: `TsuTmyLINK/tsutmylink` (phiên `agent-tsutmylink`) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 23:33 09/12/2026
- **Trạng thái**: ĐÓNG (13.72.1)
- **Ưu tiên / hạn**: vừa
- **AKB**: không
- **Phiếu liên quan**: HD-0088, KN-0050

## 1. Bối cảnh

Rà độc lập PR tsutmylink#63 (script trùng thẻ `v13.71.0`). Tái hiện bằng giá trị giả; không thấy giá trị thật nào bị lộ.

## 2. Việc / đề xuất cụ thể

- [x] `main`: từ chối (không in) hoặc `.strip()` `TSU_VERSIONS_TOKEN` có ký tự điều khiển trước khi gọi HTTP; thêm test.
- [x] `VERSION_RE.match` với `$` nhận cả số bản kèm xuống dòng ở cuối ⇒ dùng `fullmatch`.
- [x] Cân nhắc: chạy tay với số bản không có Release đang trả mã 0 (bỏ qua) ⇒ gõ nhầm số vẫn xanh.

## 3. Bằng chứng

- Giá trị kết thúc bằng xuống dòng ⇒ `http.client` ném `Invalid header value b'...\n'` (dạng repr); `che_bang` thay chuỗi gốc nên không khớp, giá trị ra stderr.

## 4. Bài học rút ra

- Che bằng thay chuỗi không bắt được dạng đã thoát ký tự (repr, JSON): kiểm khuôn ở đầu vào trước khi dùng.

## 5. Phương án và lý do

Từ chối giá trị sai khuôn ngay đầu `main`: đơn giản, không phụ thuộc nơi nào in lỗi.

## 6. Tiêu chí xong

- Test giá trị có xuống dòng: output không chứa giá trị đó.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: 13.72.1 - `token_sach` (bỏ khoảng trắng hai đầu, từ chối ký tự không in được mà không in giá trị), `che_bang` che cả dạng repr/
  JSON/bytes, `VERSION_RE.fullmatch`, số bản chỉ định mà thiếu Release ⇒ thử lại 2 lần rồi thoát 1; che cả `GH_TOKEN`. Test với giá trị giả: output không chứa token.
- **Ngày**: 10/12/2026
- **Ghi chú cho phiên gửi**: đồng bộ `.standards/` lên `v13.72.1`; secret có xuống dòng cuối nay vẫn chạy (được cắt), không cần đặt lại.
