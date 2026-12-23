# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Quy ước đặt tên URL (thanh địa chỉ) và thuật ngữ giao diện thống nhất toàn hệ

- **Mã phiếu**: HD-0019 (`HD` hợp đồng dùng chung - mọi repo có website/giao diện phải theo)
- **Từ**: tsumind-org/tsudisk (phiên `agent-tsudisk`, phiên 29) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối hệ sinh thái)
- **Thời điểm**: 21:49 04/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.124.0`)
- **Ưu tiên / hạn**: vừa - nên chốt TRƯỚC đợt website kế tiếp của các sản phẩm (mỗi lần đổi URL sau khi công bố đều phải giữ 301 mãi)
- **AKB**: không
- **Nguồn yêu cầu**: chủ dự án yêu cầu trực tiếp trong phiên tsudisk 04/12/2026: bổ sung bộ quy ước để MỌI lập trình viên/agent đặt tên
  link/thanh địa chỉ theo chuẩn chuyên nghiệp, hiện đại, dùng đúng thuật ngữ chuyên ngành lập trình; mọi tên gọi menu, bố cục, modal, nút bấm
  cũng phải thống nhất, đồng bộ, nhất quán giữa các sản phẩm.

## 1. Bối cảnh

Bộ quy ước hiện có `NAMING_CONVENTION.md` mục 20 (định danh kỹ thuật hiển thị ra ngoài dùng tiếng Anh `kebab-case`) nhưng mục này **không
nhắc tới đường dẫn URL**, và chưa có tài liệu nào chốt **thuật ngữ giao diện** (tên thành phần + nhãn menu/nút/modal). Hệ quả: mỗi website
sản phẩm tự đặt, cùng một khái niệm mang nhiều đường dẫn khác nhau, có site mang cả hai dạng cùng lúc.

Đối chiếu `src/pages` của 6 website sản phẩm (04/12/2026):

| Khái niệm | tsudisk | tsufiles | tsucontact | tsuswico | tsutramon | tsucwico |
| --- | --- | --- | --- | --- | --- | --- |
| Chính sách quyền riêng tư | `/quyen-rieng-tu` | `/privacy` | - | `/quyen-rieng-tu` | `/quyen-rieng-tu` | - |
| Điều khoản | `/dieu-khoan` | `/terms` | - | `/dieu-khoan` | - | - |
| Bảo mật | `/an-toan` + `/security` | `/bao-mat` + `/security` | `/bao-mat` + `/security` | - | `/bao-mat` + `/security` | `/an-toan` + `/bao-mat` + `/security` |
| Tải về | `/tai-ve` | `/tai-ve` | `/tai-ve` | `/tai-ve` | `/tai-ve` | `/tai-ve` |
| Nhật ký thay đổi | `/nhat-ky` | `/nhat-ky` | `/nhat-ky` | `/nhat-ky` | `/nhat-ky` | `/nhat-ky` |
| Hướng dẫn | `/huong-dan` | `/huong-dan` | `/huong-dan` | `/huong-dan` | `/huong-dan/[trang]` | - |
| Chính sách ký mã | - | `/code-signing-policy` | `/code-signing-policy` | - | - | - |

Ba vấn đề: (1) trộn tiếng Việt bỏ dấu với tiếng Anh ngay trong một site (`/bao-mat` cạnh `/security`, `/ban-quyen` cạnh `/privacy`);
(2) cùng khái niệm khác tên giữa các site (`an-toan`/`bao-mat`, `quyen-rieng-tu`/`privacy`); (3) `nhat-ky` mơ hồ (nhật ký thay đổi hay
nhật ký hoạt động/log?). Giao diện app cũng vậy: "Hộp thoại"/"Cửa sổ"/"Modal", "Huỷ"/"Hủy"/"Bỏ qua", "Thiết lập"/"Cài đặt" dùng lẫn.

## 2. Việc / đề xuất cụ thể

Đề xuất bộ quy ước thêm một tài liệu mới `docs/URL_AND_UI_TERMS.md` (hoặc mục 22 của `NAMING_CONVENTION.md`, phiên điều phối chọn) gồm
ba phần, kèm cổng kiểm tự động, rồi phát phiếu con cho từng repo.

### 2.1. Quy tắc URL (thanh địa chỉ)

- [ ] Chốt **ngôn ngữ của đường dẫn** - cần chủ dự án quyết (mục 5). Đề xuất của phiên gửi: **phương án A - tiếng Anh, thuật ngữ chuẩn
      ngành**, khớp nguyên tắc `NAMING_CONVENTION.md` mục 20 (định danh kỹ thuật hiển thị ra ngoài = tiếng Anh) và thói quen của
      người làm phần mềm; nội dung + nhãn giao diện vẫn tiếng Việt (ADR-0021 không đổi).
- [ ] Khuôn chung (áp mọi phương án):
  - chữ thường ASCII, `kebab-case`, không dấu, không `_`, không chữ hoa, không đuôi `.html`/`.php`, không khoảng trắng mã hoá;
  - danh từ, số nhiều cho danh sách (`/docs`, `/releases`), số ít cho trang đơn (`/download`, `/pricing`); động từ chỉ cho hành động
    (`/download`), không nhét động từ vào tài nguyên (`/get-app` ✗);
  - sâu tối đa 3 cấp cho trang nội dung (`/docs/<chu-de>/<trang>`); slug nội dung ngắn, mô tả, ổn định, không ngày tháng/phiên bản trừ khi
    nội dung gắn phiên bản (`/releases/26.11.2702`);
  - MỘT dạng dấu `/` cuối cho toàn hệ (đề xuất: có `/` cuối cho trang, khớp build `format: 'directory'` của Astro mà các site đang dùng;
    dạng còn lại 301), MỘT host chuẩn (`<sp>.tsumind.com`, không `www`), HTTPS;
  - tham số truy vấn tiếng Anh, ngắn, thống nhất với `DATA_TABLE.md`/`SEARCH_AND_FILTER.md` (`q`, `page`, `per_page`, `sort`, `order`,
    `filter[...]` - phiên điều phối đối chiếu tên đang dùng trước khi chốt); không đưa nội dung chính vào query;
  - mảnh `#anchor` sinh từ tiêu đề theo cùng một hàm slug (bỏ dấu tiếng Việt: `đ→d`), ổn định khi sửa chữ hoa/thường;
  - đường dẫn đã công bố là **hợp đồng**: đổi thì 301 vĩnh viễn + test, cập nhật sitemap/canonical; không bao giờ tái dùng một đường dẫn cũ
    cho nội dung khác (cùng tinh thần quy tắc "tên repo cũ bất khả xâm phạm");
  - đường dẫn đặc biệt theo chuẩn: `/.well-known/security.txt` (RFC 9116), `/robots.txt`, `/sitemap.xml`, `/favicon.ico`, `/404`;
  - API (nếu có, Workers): `/api/v1/<tai-nguyen-so-nhieu>/<id>`, danh từ, phiên bản ở đầu đường dẫn.

### 2.2. Bảng đường dẫn chuẩn cho website sản phẩm (phương án A)

| Trang | Đường dẫn chuẩn | Nhãn menu (tiếng Việt) | Thay cho (301) |
| --- | --- | --- | --- |
| Trang chủ | `/` | Trang chủ | - |
| Tải về | `/download/` | Tải về | `/tai-ve/` |
| Tài liệu / hướng dẫn | `/docs/`, `/docs/<trang>/` | Hướng dẫn | `/huong-dan/...` |
| Nhật ký thay đổi | `/changelog/` | Nhật ký thay đổi | `/nhat-ky/` |
| Bảo mật (trang người đọc) | `/security/` | Bảo mật | `/bao-mat/`, `/an-toan/` |
| Kiến trúc bảo mật | `/security/architecture/` | Kiến trúc bảo mật | `/bao-mat/kien-truc/` |
| Quyền riêng tư | `/privacy/` | Quyền riêng tư | `/quyen-rieng-tu/` |
| Điều khoản sử dụng | `/terms/` | Điều khoản | `/dieu-khoan/` |
| Giấy phép / bản quyền | `/license/` | Giấy phép | `/ban-quyen/` (⚠ xem 2.4) |
| Chính sách ký mã | `/code-signing-policy/` | Chính sách ký mã | - |
| Ủng hộ | `/support/` hoặc `/donate/` (chốt một) | Ủng hộ | `/ung-ho/` |
| Câu hỏi thường gặp | `/faq/` hoặc `#faq` trên trang chủ | Câu hỏi thường gặp | - |

Trang chủ hệ `tsumind.com` theo cùng bảng (`/apps/` thay vì `/ung-dung/` nếu có).

### 2.3. Thuật ngữ giao diện (menu, bố cục, modal, nút)

- [ ] **Tên thành phần trong mã + tài liệu thiết kế** (tiếng Anh, theo thuật ngữ WAI-ARIA/Material/Fluent): `Header`, `Footer`, `NavBar`,
      `Sidebar`, `Breadcrumb`, `Tabs`, `Menu`/`ContextMenu`, `Dialog` (modal) / `AlertDialog` (xác nhận phá huỷ), `Drawer`, `Toast`,
      `Banner`, `Tooltip`, `Popover`, `Card`, `DataTable`, `EmptyState`, `Skeleton`, `Stepper`. Một khái niệm - một tên trong mọi stack
      (WPF/Flutter/Astro/React); cấm tự chế (`Popup` thay `Dialog`, `Notice` thay `Toast`...). Bổ sung vào `DESIGN_SYSTEM.md`.
- [ ] **Bảng thuật ngữ nhãn tiếng Việt** (một từ chuẩn cho mỗi hành động/khái niệm, viết hoa chữ đầu, chính tả `ủy`/`hủy` chốt một kiểu):
      Lưu · Hủy (đóng không lưu) · Đóng · Xác nhận · Áp dụng · Tiếp tục · Quay lại · Xóa (phá huỷ, kèm `AlertDialog`) · Thêm · Sửa ·
      Tìm kiếm · Lọc · Sắp xếp · Làm mới · Tải về · Tải lên · Sao chép · Xuất · Nhập · Cài đặt (thay "Thiết lập"/"Tùy chọn") · Trợ giúp ·
      Giới thiệu · Thử lại · Cập nhật. Nút chính đặt bên phải, nút phá huỷ màu `danger` và KHÔNG là nút mặc định; tiêu đề modal = động từ +
      đối tượng ("Xóa phân vùng?"), nút modal lặp lại động từ ("Xóa", không "OK"/"Có").
- [ ] **Một nguồn sự thật máy đọc được**: `templates/ui-terms.vi.json` (khoá tiếng Anh → nhãn tiếng Việt, kèm từ cấm), dùng làm tệp chuỗi
      `vi` gốc cho mọi app/website (khớp ADR-0021 "một tệp chuỗi `vi`").
- [ ] **Bố cục**: thứ tự menu website chuẩn (Trang chủ · Tải về · Hướng dẫn · Nhật ký thay đổi · Bảo mật; chân trang: Quyền riêng tư ·
      Điều khoản · Giấy phép · Mã nguồn), không phá quy tắc "bố cục trang chủ riêng" (`PRODUCT_POLICY.md` 5.1) - chỉ thống nhất TÊN và
      THỨ TỰ, không thống nhất hình thức trang chủ.

### 2.4. Cổng kiểm + chuyển đổi

- [ ] `scripts/check-url-terms.sh` (hoặc thêm vào `check-naming.sh`): quét `dist/` + sitemap ⇒ đường dẫn ngoài bảng 2.2 / sai khuôn 2.1 /
      trộn ngôn ngữ = lỗi; quét tệp chuỗi `vi` ⇒ từ cấm ("OK", "Thiết lập", "Huỷ" nếu chốt "Hủy", "Popup"...) = lỗi; có danh sách miễn trừ
      (`URL-EXCEPTION: <lý do>`).
- [ ] Bản MINOR bộ quy ước + phiếu con mỗi repo website/app: thêm đường dẫn mới, 301 đường dẫn cũ (test worker), đổi canonical/sitemap/
      JSON-LD, đổi liên kết trong exe/app ở lần phát hành kế; **đường dẫn đã in trong bản đã cài** (vd. tsudisk `disk.tsudev.com/ban-quyen/`
      trong manifest winget cũ, liên kết trợ giúp trong exe - phiếu TMD1 mục 5) giữ 301 vĩnh viễn.
- [ ] Ghi ADR (đổi hợp đồng công khai của mọi website) + mục lịch sử `NAMING_CONVENTION.md`.

## 3. Bằng chứng

- Bảng mục 1: `find <repo>/website/src/pages -name '*.astro'` ở `tsudisk`, `tsufiles`, `tsucontact`, `tsuswico`, `tsutramon`, `tsucwico`
  (bản làm việc trên máy, 04/12/2026).
- `NAMING_CONVENTION.md` mục 20 (TEN1): chỉ liệt kê team, ruleset, Environment, nhãn, job, tài nguyên đám mây, định danh gói - không có URL.
- tsudisk WEB1 (PR #119, 04/12/2026) vừa 301 `/download` → `/tai-ve/`, `/privacy` → `/quyen-rieng-tu/`, `/terms` → `/dieu-khoan/`
  (`website/worker/chuan-hoa-url.mjs`, 16 test). Nếu chốt phương án A, tsudisk sẽ ĐẢO chiều các 301 này - càng chốt sớm càng ít lần đảo.

## 4. Bài học rút ra

- Đường dẫn URL là định danh kỹ thuật công khai, cần quy ước ngang hàng với tên repo/gói: thiếu quy ước thì mỗi site tự đặt và sau đó mỗi
  lần thống nhất đều phải giữ 301 vĩnh viễn.
- Thuật ngữ giao diện cần MỘT tệp nguồn máy đọc được + cổng kiểm; tài liệu văn xuôi một mình không giữ được nhất quán giữa nhiều agent.
- Tách bạch: **định danh** (URL, tên thành phần, khoá chuỗi) theo thuật ngữ ngành - tiếng Anh; **nội dung hiển thị** (nhãn, tiêu đề,
  văn bản) tiếng Việt (ADR-0021). Hai lớp này không mâu thuẫn.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| **A. URL tiếng Anh thuật ngữ ngành** (`/download/`, `/docs/`, `/changelog/`, `/privacy/`) | Đúng chuẩn ngành, khớp mục 20, ngắn, quen với lập trình viên + công cụ (security.txt, cửa hàng, winget `PrivacyUrl`); hết trộn ngôn ngữ | Phải 301 gần như mọi trang của 6 site; người dùng phổ thông đọc URL kém hơn một chút | tsudisk (khuyến nghị) |
| B. URL tiếng Việt bỏ dấu chuẩn hoá (`/tai-ve/`, `/huong-dan/`, `/nhat-ky-thay-doi/`, `/quyen-rieng-tu/`) | Khớp nội dung tiếng Việt, ít đổi hơn (đa số site đã dùng) | Trái tinh thần mục 20; vẫn phải gỡ `/privacy`, `/terms`, `/security` song song; khó ghép chuẩn quốc tế | - |
| C. Giữ nguyên, chỉ cấm thêm biến thể mới | Không tốn công | Không đạt yêu cầu chủ dự án (thống nhất + đồng bộ) | - |

Chủ dự án/phiên điều phối chốt A hoặc B; phần 2.1 (khuôn), 2.3 (thuật ngữ giao diện), 2.4 (cổng) áp dụng cho cả hai.

## 6. Tiêu chí xong

- Tài liệu quy ước mới (hoặc mục mới) + ADR được gộp, bản MINOR bộ quy ước; `templates/ui-terms.vi.json` + cổng kiểm có test.
- Phiếu con gửi mọi repo có website/giao diện; tsudisk nhận phiếu con thì làm trong một PR riêng (không lẫn Phase NB1).
- Cổng kiểm chạy trong CI mẫu và đạt ở ít nhất một repo thử (tsudisk sẵn sàng làm repo thử).

## 7. Kết quả (phiên nhận điền)



## Quyết định chủ dự án (04/12/2026, phiên điều phối)

- Chọn **A - URL tiếng Anh thuật ngữ ngành** (AskUserQuestion); nội dung trang vẫn chỉ tiếng Việt (ADR-0021). Thực hiện sau Phase AD22.

**Kết quả 23/12/2026**: phương án A: ADR-0045, `docs/URL_AND_UI_TERMS.md`, `templates/ui-terms.vi.json`, cổng `check-url-terms.py` có test. Phiếu con `HD-0245` gửi bảy website sản phẩm. Khác đề xuất: `/ung-ho` của `tsumind.com` giữ nguyên theo ADR-0038; cổng đứng riêng, repo bật sau khi đổi xong.
