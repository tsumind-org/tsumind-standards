# Mẫu: modal "Ủng hộ tính năng mới" + modal xác nhận mở ra ngoài app

> Áp cho MỌI app TsuMIND (điện thoại, máy tính, web dạng app). Căn cứ: `PRODUCT_POLICY.md` v7.0.0 mục 3, 3.7, 3.9;
> [ADR-0030](../adr/0030-go-pro-chi-ung-ho-mo-ngoai-app-qua-modal.md). Chuỗi chỉ tiếng Việt (ADR-0021), đặt trong tệp chuỗi `vi` của app.
> `{ten}` = tên sản phẩm hiển thị (vd. `TsuFiles`), `{slug}` = mã sản phẩm trong `tokens/products/<id>.json`.

## 1. Lối vào

- Nút **"Ủng hộ"** (biểu tượng trái tim, không chấm đỏ, không đếm) chỉ ở **Cài đặt** và màn **Giới thiệu**. `MUST NOT` tự bật modal, đặt
  ở màn khởi động, luồng làm việc chính, thông báo (`PRODUCT_POLICY.md` 3.8).
- Bản phân phối qua **Google Play / App Store**: KHÔNG có nút này (ADR-0030 mục 3.3). Dựng theo kênh: cờ dựng `TSU_KENH=play|appstore`
  ⇒ bỏ hẳn nút và chuỗi, không chỉ ẩn bằng giao diện.

## 2. Modal "Ủng hộ tính năng mới" (nguyên văn)

| Phần | Chuỗi |
| --- | --- |
| Tiêu đề | Ủng hộ tính năng mới |
| Thân, đoạn 1 | {ten} được tác giả xây dựng từ nhu cầu thực tế hằng ngày và phát hành miễn phí, không quảng cáo, không thu thập dữ liệu. |
| Thân, đoạn 2 | Nếu {ten} có ích với bạn, khoản ủng hộ giúp tác giả có thêm thời gian phát triển tính năng mới cho {ten}. Ủng hộ là tự nguyện và không mở khoá gì thêm: mọi tính năng vẫn miễn phí cho tất cả mọi người. |
| Thân, đoạn 3 | Kênh ủng hộ được công bố duy nhất tại tsumind.com. |
| Nút chính | Mở trang ủng hộ |
| Nút phụ | Đóng |

- Nút chính mở **modal xác nhận** ở mục 3 với đích `https://tsumind.com/ung-ho?app={slug}` (không kèm tham số nào khác: không mã cài đặt,
  phiên bản, ngôn ngữ). Hai lớp modal là có chủ đích: modal 2 nói rõ app sắp rời sang trình duyệt.
- `MUST NOT` trong modal: số tài khoản, mã QR, số tiền gợi ý, đếm ngược, câu bêu riếu kiểu "Không, tôi không muốn ủng hộ", chọn sẵn.
- Không dùng chữ "phi lợi nhuận", "quyên góp được khấu trừ thuế" (`PRODUCT_POLICY.md` 3.7.4). Dự án nhãn PRIVATE: bỏ cụm "mã nguồn mở" nếu
  có thêm vào (3.7.7).

## 3. Modal xác nhận mở ra ngoài app (dùng cho MỌI liên kết ngoài)

| Phần | Chuỗi | Ví dụ |
| --- | --- | --- |
| Tiêu đề | Mở {dich} trên {mien}? | Mở trang ủng hộ trên tsumind.com? |
| Mô tả | {ten} sẽ mở trình duyệt của bạn tới địa chỉ dưới đây. Bạn có thể quay lại {ten} bất cứ lúc nào. | |
| Dòng địa chỉ | `{url}` (phông mono, chọn/sao chép được, tên miền in đậm) | `https://tsumind.com/ung-ho?app=tsufiles` |
| Nút chính | Mở {dich} | Mở trang ủng hộ |
| Nút phụ | Huỷ | |

`{dich}` theo từng lối ra: "trang chủ" (`tsumind.com`), "trang sản phẩm" (`<ten>.tsumind.com`), "ghi chú phát hành", "mã nguồn trên GitHub",
"trang ủng hộ", "trang cửa hàng". Đích là cửa hàng hay app khác (mở bằng intent/URI) ⇒ mô tả đổi "trình duyệt" thành tên đích.

Hành vi (`MUST`):

1. Focus mặc định ở **Huỷ**; Esc, nút quay lại của hệ điều hành, chạm ra ngoài modal = Huỷ. Enter khi focus ở Huỷ = Huỷ.
2. Không có "Đừng hỏi lại" cho trang ủng hộ. Các đích khác cũng không có, để giữ một hành vi duy nhất (chủ dự án yêu cầu chống bấm nhầm).
3. Trợ năng: vai trò `alertdialog`, nhãn = tiêu đề, mô tả = câu mô tả + địa chỉ; bẫy focus trong modal; trả focus về nút gốc khi đóng;
   vùng chạm ≥ 44×44 px (`ACCESSIBILITY.md`).
4. **Danh sách trắng ghim trong mã** (không đọc từ tệp/cấu hình/bản kê): URL phải là `https`, không có thông tin đăng nhập (`user@`), cổng
   mặc định, và máy chủ khớp đúng một trong: `tsumind.com`, `*.tsumind.com` (một nhãn con hoặc hơn, so khớp theo nhãn, KHÔNG so chuỗi con -
   `tsumind.com.evil.vn` và `eviltsumind.com` phải trượt), `github.com` với đường dẫn bắt đầu `/tsumind-org/`, trang cửa hàng của chính
   app (`play.google.com/store/apps/details?id=<applicationId của app>`, `apps.microsoft.com/detail/<mã Store của app>`). Phân tích URL
   bằng thư viện chuẩn của nền tảng, chuẩn hoá IDN/chữ hoa trước khi so. Không khớp ⇒ không mở, không hiện modal, ghi log cục bộ một dòng.
5. URL tới từ dữ liệu ngoài (bản kê phiên bản, tệp nhập, QR) vẫn phải qua bước 4 - chữ ký đúng không thay được danh sách trắng.
6. Test (`MUST`): (a) bấm lối ra ⇒ modal hiện, chưa gọi mở URL; (b) Huỷ/Esc/quay lại ⇒ không mở; (c) "Mở" ⇒ gọi mở đúng một lần với đúng
   URL; (d) bảng ca danh sách trắng: `https://tsumind.com/ung-ho?app=x` qua; `https://files.tsumind.com/` qua; `http://tsumind.com/` trượt;
   `https://tsumind.com.evil.vn/` trượt; `https://eviltsumind.com/` trượt; `https://user@tsumind.com/` trượt;
   `https://tsumind.com:8443/` trượt; `https://github.com/tsumind-org/tsufiles` qua; `https://github.com/khac/tsufiles` trượt;
   `javascript:alert(1)` trượt; `intent://...` không thuộc trang cửa hàng của app trượt; (e) bản dựng `play`/`appstore` không có nút Ủng hộ.

## 4. Thành phần dùng chung

| Nền tảng | Thành phần | Ghi chú |
| --- | --- | --- |
| Flutter | `tsumind_ui`: `TsuSupportDialog`, `showTsuOpenExternal(context, uri, dich:)`, `TsuLinkPolicy.isAllowed(uri)` | Mở bằng `url_launcher` `LaunchMode.externalApplication`; không WebView trong app |
| Tauri | lệnh Rust `mo_ngoai(url)` kiểm danh sách trắng ở phía Rust rồi gọi plugin `opener`; giao diện chỉ gọi lệnh này | Gỡ quyền `opener:allow-open-url` rộng khỏi capability, chỉ cho lệnh riêng |
| C# (WinUI/WPF) | `TsuLinkPolicy.IsAllowed(Uri)` + `ContentDialog`/`Window` modal, mở bằng `Process.Start(new ProcessStartInfo(url) { UseShellExecute = true })` sau khi kiểm | `Uri.TryCreate(..., UriKind.Absolute)`, `uri.IdnHost` |
| Web (app dạng PWA) | `<dialog>` + `URL` | Liên kết ngoài trong website thường (không phải app) không cần modal |

Repo chưa có thành phần dùng chung ⇒ tự viết đúng hành vi trên, khi `tsumind_ui` có thì chuyển sang dùng.
