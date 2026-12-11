# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Ngoại lệ mục 3.9 cho liên kết là DỮ LIỆU của người dùng (danh bạ Tsu Tmy LINK)

- **Mã phiếu**: XD-0047
- **Từ**: `TsuTmyLINK/tsutmylink` (agent-tsutmylink, đang làm HD-0106) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 10/12/2026
- **Trạng thái**: ĐÃ XONG
- **Ưu tiên / hạn**: trung bình - trước khi cổng nào kiểm mục 3.9 tự động
- **Phiếu liên quan**: HD-0106 (phiếu giao ở tsutmylink), HD-0090, HD-0091, ADR-0030

## 1. Xung đột

`PRODUCT_POLICY.md` v7.0.0 mục 3.9 + mẫu `UNG_HO_VA_MO_NGOAI_APP.md` mục 3 yêu cầu MỌI lối ra ngoài app qua modal xác nhận + danh sách trắng
URL ghim trong mã; điểm 7 nói URL từ dữ liệu ngoài (tệp nhập, QR) cũng phải qua danh sách trắng.

Chức năng chính của Tsu Tmy LINK là danh bạ liên kết tới hệ thống của đơn vị (cổng dịch vụ công, một cửa, SSO tỉnh - `*.gov.vn`, cổng riêng
`:8443`...). URL đến từ gói cấu hình đơn vị (ký Ed25519) hoặc người dùng tự thêm - không thể ghim tên miền. Áp nguyên văn = xoá chức năng
chính. Sản phẩm khác có cùng dạng (trình quản lý dấu trang, trình đọc RSS, bất kỳ app nào mở liên kết do người dùng nhập) sẽ gặp lại.

## 2. Cách xử lý ở tsutmylink (chủ dự án chốt 10/12/2026)

ADR-0014 của repo (`docs/adr/ADR-0014-lien-ket-danh-ba-ngoai-le-danh-sach-trang.md`):

- Lối ra của CHÍNH app (cập nhật, tải bản chính thức, Ủng hộ): đúng mục 3.9 - danh sách trắng ghim + modal + bảng ca test điểm 9.
- Liên kết danh bạ: KHÔNG danh sách trắng tên miền, KHÔNG modal (bấm "Mở" trên thẻ đã là ý định rõ; modal mỗi lần làm mòn giá trị của modal
  ở lối ra thật). Vẫn qua toàn bộ kiểm cú pháp điểm 5 (chuỗi gốc ASCII, không `\`, authority không `%`, chỉ `https`, không `userinfo` kể cả
  `@` rỗng, không dấu chấm cuối, không `xn--`, mở chuỗi tuần tự hoá lại), cổng bất kỳ.

## 3. Đề nghị cho bộ quy ước

- Thêm vào mục 3.9 (và mẫu mục 3) một ngoại lệ có điều kiện: "liên kết là dữ liệu của người dùng/đơn vị và mở liên kết là chức năng chính của
  sản phẩm" ⇒ được miễn danh sách trắng tên miền + modal, `MUST` giữ kiểm cú pháp điểm 5, `MUST` ghi ADR trong repo. Hoặc quyết khác - báo lại,
  tsutmylink sẽ theo.

## 4. Bài học rút ra

- Quy tắc "mọi lối ra" nên phân biệt lối ra do app quyết định (đích cố định) với liên kết là dữ liệu người dùng - hai loại có mô hình đe doạ
  khác nhau (lừa người dùng rời app vs. người dùng chủ động mở thứ mình đã lưu).

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.85.0` - `PRODUCT_POLICY.md` v7.2.0 mục 3.9 điểm 5 (ngoại lệ có điều kiện: bấm chủ động, giữ kiểm cú pháp + test, ghi ADR) + mẫu `UNG_HO_VA_MO_NGOAI_APP.md` mục 3.1.
- **Ngày**: 11/12/2026
- **Ghi chú cho phiên gửi**: ADR-0014 của tsutmylink khớp ngoại lệ; đồng bộ `.standards` >= 13.85.0. Liên kết nhập từ nguồn ngoài chưa được người dùng xác nhận (tệp nhập, QR, bản kê) không thuộc ngoại lệ - phải qua danh sách trắng hoặc người dùng chấp nhận trước khi lưu.
