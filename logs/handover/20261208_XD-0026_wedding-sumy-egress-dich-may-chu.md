# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - `check-network-egress.sh` chưa có khuôn cho đích máy chủ của web sự kiện (ADR-0028)

- **Mã phiếu**: XD-0026
- **Từ**: wedding-sumy (phiên Phase T1, nhánh `t1-standards`) - **Đến**: tsumind-standards
- **Thời điểm**: 08/12/2026
- **Trạng thái**: ĐÓNG phần bộ quy ước (08/12/2026, `v13.57.0`)
- **Ưu tiên / hạn**: vừa - chặn nghiệm thu Phase T1 của wedding-sumy (`check-standards.sh` xanh)
- **AKB**: không

## 1. Bối cảnh

ADR-0028 mục 2 bắt wedding-sumy khai `network-egress.json` **đủ mọi đích máy chủ gọi ra** kèm mục đích. ADR-0028 mục 3 cũng nói
trước: cổng cứng theo loại "app" mà vướng thì repo con mở phiếu XD, không tự tắt cổng. Cổng `check-network-egress.sh` (v13.54.0) chỉ
biết các đường E1-E5 của app ở thiết bị: `update_hosts`, `allow_open_in_browser`, `exceptions` (chỉ HEAD/GET), `os_components`. Nó
không có chỗ khai đích **máy chủ ↔ dịch vụ** (DB, cache, email, chống bot, tra IP) và đích **trình duyệt tải tài nguyên** (ảnh QR,
script chống bot). Xếp các đích này vào `allow_open_in_browser` hay `exceptions` là khai sai loại, nên tôi không làm.

## 2. Việc / đề xuất cụ thể

- [ ] Thêm `"kind": "event-web"` (hoặc tên bộ quy ước chọn), CHỈ hợp lệ khi repo có ADR loại web sự kiện riêng tư (vd. kiểm
      `docs/ARCHITECTURE.md` trỏ ADR-0028, hoặc trường `"adr"` bắt buộc trỏ tệp có thật).
- [ ] Trường `"server_egress"`: danh sách `{ "hosts": [...], "from": "server" | "browser" | "server+browser", "purpose": "..." }`. Bắt buộc
      `purpose` khác rỗng. Mỗi host cộng vào tập `allowed` của cổng, chỉ khi kind là `event-web`.
- [ ] Với `event-web`: cho `update_hosts` = nguồn chính của trang (không có updater). Hoặc miễn `update_hosts` như `library`.
- [ ] Giữ nguyên các kiểm còn lại: SDK telemetry/báo lỗi trong `package.json` (vẫn cấm), CSP `connect-src` cấm nguồn trần.
- [ ] Ghi khuôn vào `templates/network-egress.json` (ví dụ thứ hai) + ADR-0008 mục 2.6 / ADR-0028 mục 2.

## 3. Bằng chứng

Repo wedding-sumy đã có `network-egress.json` khai `server_egress` theo đúng khuôn đề xuất ở trên. Cổng hiện bỏ qua trường lạ này:

```
$ bash .standards/scripts/check-network-egress.sh
  TRƯỢT src/lib/admin-email-auth.ts:206: máy chủ 'api.resend.com' ngoài network-egress.json (E1-E5)
  TRƯỢT src/lib/turnstile.ts:16: máy chủ 'challenges.cloudflare.com' ngoài network-egress.json (E1-E5)
  TRƯỢT src/lib/identity/intel.ts:100: máy chủ 'ipinfo.io' ngoài network-egress.json (E1-E5)
  TRƯỢT src/lib/vietqr.ts:56: máy chủ 'img.vietqr.io' ngoài network-egress.json (E1-E5)
  ...
check-network-egress: 17 vi phạm (ADR-0008).
```

Tất cả 17 vi phạm đều thuộc `server_egress` đã khai. Các liên kết người dùng tự bấm đã nằm trong `allow_open_in_browser` và qua cổng.
Ngoài ra repo đã sửa CSP `connect-src` để không còn chuỗi máy chủ động.
`supabase`/`upstash`/`r2` lấy từ biến môi trường nên cổng không bắt được. Chúng vẫn được khai trong `server_egress`.

## 4. Bài học rút ra

- Cổng viết cho một loại sản phẩm sẽ cần "loại" tường minh khi hệ nhận loại mới. Thêm `kind` kèm điều kiện ADR tốt hơn ngoại lệ rời.
- Khai đích lấy từ biến môi trường (DB, cache) chỉ kiểm được bằng tài liệu. Đề xuất cổng nhắc trường `server_egress` phải liệt kê cả
  đích không xuất hiện thành chuỗi trong mã.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. `kind: event-web` + `server_egress` có mục đích (đề xuất) | Khai đúng loại, vẫn quét URL, vẫn cấm SDK telemetry | Thêm nhánh vào cổng | wedding-sumy |
| B. Xếp đích máy chủ vào `allow_open_in_browser` | Không sửa cổng | Khai sai loại, mất ý nghĩa danh sách | (loại) |
| C. Bỏ `network-egress.json` khỏi repo | Cổng không chạy | Trái ADR-0028 mục 2 | (loại) |

## 6. Tiêu chí xong

- Bộ quy ước phát hành bản có khuôn mới. wedding-sumy `sync-standards.sh` lên bản đó, `check-network-egress.sh` ĐẠT với tệp khai hiện có
  (đổi `kind` nếu cần). `check-standards.sh` xanh.

## Kết quả

<!-- Repo nhận điền. -->
- **Đã làm** (08/12/2026, `v13.57.0`): theo phương án A. Chốt thêm: `product` phải có trong bảng mục 4 ADR-0028 (đã thêm cột `wedding-sumy`);
  mọi danh sách máy chủ chỉ nhận tên miền >= 2 nhãn. `"kind": "event-web"` + `"adr"` (tài liệu RIÊNG của repo nhắc ADR-0028; trỏ vào
  `.standards/` bị từ chối để repo khác không tự xếp vào loại này), `"server_egress"` đúng khuôn đề xuất (thêm: cấm `*`, cổng, scheme; `hosts`
  khác rỗng), `update_hosts` được rỗng, `server_egress` ở kind khác thoát 2. Test 86/86. Thử với `network-egress.json` hiện có của wedding-sumy
  (đổi `kind` + `adr`): ĐẠT, 17 đích. Mẫu `templates/network-egress.event-web.json`.
- **Việc của wedding-sumy**: sync lên `v13.57.0`; trong `network-egress.json` đặt `"kind": "event-web"`, `"adr": "docs/ARCHITECTURE.md"` (hoặc
  tệp riêng khác có chữ `ADR-0028`), bỏ dòng "khuôn chính thức chờ phiếu XD" trong `_ghi_chu`; chạy `check-standards.sh`.
