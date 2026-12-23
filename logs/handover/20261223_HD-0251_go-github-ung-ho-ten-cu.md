# PHIẾU HD-0251 - Tên tài khoản `tsumind-dev`, gỡ GitHub và gỡ mọi hình thức ủng hộ khỏi sản phẩm

- **Mã phiếu**: HD-0251
- **Từ**: tsumind - **Đến**: tsumind-standards (rồi mọi repo con)
- **Thời điểm**: 23/12/2026
- **Trạng thái**: ĐÃ XỬ LÝ phần bộ quy ước (`v13.128.0`); còn phiếu con cho repo sản phẩm
- **Ưu tiên / hạn**: cao - đưa vào bộ quy ước ở bản kế tiếp
- **AKB**: không

## Yêu cầu của chủ dự án (23/12/2026, yêu cầu trực tiếp ở phiên tsumind)

Đưa vào bộ quy ước để mọi lập trình viên và agent tuân thủ tuyệt đối, trong suốt quá trình làm website, phần mềm, tool, app:

1. Rà tên tài khoản cũ `tsumind-tsudev` và chuẩn hoá thành `tsumind-dev`.
2. Gỡ TẤT CẢ cấu hình, liên kết, mô tả, nội dung, giới thiệu liên quan tới GitHub khỏi website, phần mềm, tool, app.
3. Gỡ TẤT CẢ cấu hình, liên kết, mô tả, nội dung, giới thiệu liên quan tới donate, ủng hộ, đồng hành khỏi website, phần mềm, tool, app.

## Việc cho bộ quy ước

- [x] **ADR mới, bãi bỏ ADR-0038 và phần "Ủng hộ" của ADR-0030.** Hệ không bán gì và không nhận tiền ủng hộ dưới bất kỳ hình thức nào.
- [x] **`PRODUCT_POLICY.md`**: bỏ mục 3.7 (mọi modal, trang `/ung-ho`, VietQR, PayPal, Sponsors), thay bằng một điều MUST NOT; sửa câu ở `LEGAL_COMPLIANCE.md` (dòng
      93), `DISTRIBUTION_TRUST.md` (dòng 294), `STORE_SUBMISSION.md`, `00-INDEX.md`; xoá mẫu `docs/templates/UNG_HO_VA_MO_NGOAI_APP.md` phần ủng hộ, GIỮ phần "xác nhận trước khi mở ngoài app".
- [x] **Mẫu cổng bản quyền** (`templates/ban-quyen/`: `bao-ve-ban-quyen.mjs`, workflow, `AGENTS-B1b.md`, `ban-quyen.example.json`): bỏ "kênh ủng hộ", `FUNDING.yml`. Bản chép ở
      `tsumind` còn nguyên chữ của mẫu, chờ mẫu đổi rồi đồng bộ.
- [x] **ADR-0046 mục 2.1**: thêm chữ giới thiệu và mô tả (không chỉ liên kết). Vd. "mã nguồn trên GitHub", tên GitHub trong danh sách công nghệ.
- [x] **Cổng tự động** (nên có, để không phụ thuộc trí nhớ):
      - ủng hộ: quét mã giao diện, chuỗi dịch, `FUNDING.yml`; mẫu ở `tsumind` `apps/frontend-main/test/noPro.test.ts`;
      - tên cũ: `tsumind-tsudev` ở tệp mới hoặc dòng mới, trừ danh sách miễn bên dưới.
- [ ] **Giao việc cho repo con** sau khi bộ quy ước ra bản mới.

## Ngoại lệ cần ghi rõ (sửa máy móc sẽ làm hỏng)

| Chỗ | Vì sao giữ |
| --- | --- |
| `gh auth token --user tsumind-tsudev` | Nhãn cục bộ trên máy, chưa đổi. Đổi chữ trong script là lệnh ghi hỏng |
| Danh sách "tài khoản của hệ" (vd. `ECO_GITHUB_OWNERS`) | Giữ CẢ hai tên để nhận ra và ẩn liên kết cũ |
| Lịch sử: `logs/`, phiếu đã đóng, ADR cũ, migration, tuyên bố khoá đã ký | Bất biến |
| Tổ chức giữ chỗ `tsumind-tsudev`, `tsudev-org` | KHÔNG xoá, KHÔNG tạo repo trong đó |
| Lớp máy: updater, đích chuyển hướng `/git/<kho>`, URL tệp trong manifest winget/Scoop, `.github/workflows` | Người dùng không thấy; gỡ là app đã cài ngừng cập nhật (ADR-0036 mục 2 điểm 2) |
| Thông báo bản quyền, giấy phép, chỉ nguồn của dự án gốc (kể cả có URL GitHub) | Giấy phép bắt buộc. Repo fork: chỉ gỡ lời kêu gọi ủng hộ ở giao diện, không gỡ thông báo bản quyền |
| Mô tả ở trang quyền riêng tư về kết nối đang có thật | Phải khai đúng chừng nào kết nối còn |

## Số tệp cần lọc ở repo con

Đo bằng `git grep` trên nhánh mặc định của bản sao ở máy, chưa lọc ngoại lệ. Không tính `.standards/`, `logs/`; cột ủng hộ không tính cả `docs/`. Số liệu để xếp thứ tự, KHÔNG phải số lỗi.

| Repo | Tên cũ | Ủng hộ |
| --- | --- | --- |
| lotus-share | 8 | 146 |
| qulythuchi | 0 | 28 |
| tsutramon | 1 | 21 |
| tsufiles | 7 | 15 |
| sound-db | 0 | 14 |
| tsucwico | 2 | 12 |
| tsudisk | 0 | 10 |
| tsuguard | 1 | 10 |
| tsucontact | 0 | 9 |
| tsuswico | 1 | 9 |
| app-la-ban | 0 | 8 |
| tsutmylink | 7 | 5 |
| tsuscan | 3 | 5 |
| tsumind-ui-flutter | 0 | 4 |
| homebrew-tap, linux-packages, scoop-bucket, tsusync | 0 | 3 mỗi repo |
| app-lich | 4 | 2 |
| tsumind-dotgithub | 1 | 2 |

`qlld` còn 4 tệp mang tên cũ, trong đó có `CODEOWNERS`.

## Phía tsumind

- `/ung-ho` chuyển về trang chủ, giữ vô thời hạn vì app đã cài còn mở địa chỉ này. Nút trong app gỡ ở bản phát hành kế của từng app.
- Sản phẩm nào cần lối liên hệ thì dẫn `https://tsumind.com/hop-tac/<id>`, `<id>` như ở `/apps/<id>`.
- Trạng thái và số PR ghi ở `docs/PLAN.md` của `tsumind`, Phase HT1.

## Chờ chủ dự án quyết

Nút "Đăng nhập bằng GitHub" ở `id.tsumind.com`: CHƯA gỡ. Gỡ ngay sẽ khoá người chỉ có cách đăng nhập đó. Các bước an toàn ở `docs/PLAN.md` của `tsumind`, Phase HT1.

## Kết quả xử lý (agent nhận điền sau khi thực hiện)

- 23/12/2026, `v13.128.0`: ADR-0047, `PRODUCT_POLICY.md` v8.0.0, mẫu `MO_NGOAI_APP.md` (tên cũ `UNG_HO_VA_MO_NGOAI_APP.md`), mẫu bản quyền giữ `FUNDING.yml` trong danh sách bảo vệ (khác đề nghị của phiếu: bỏ ra thì người khác thêm lại được mà không cần duyệt), cổng 5s `check-ung-ho.py`
  (LƯU Ý tới hết 31/01/2027, TRƯỢT từ 01/02/2027).
- Tên cũ `tsumind-tsudev` ở dòng mới: không thêm cổng riêng. Lệnh và mẫu của bộ quy ước đã đổi ở `v13.127.0`; chỗ còn lại là lịch sử, danh sách nhận diện và dữ liệu kiểm thử.
- Đo bằng cổng mới (dòng và tệp người dùng thấy, chưa trừ miễn trừ): lotus-share 228, qulythuchi 48, tsutramon 40, tsufiles 35, sound-db 23, tsucwico 22, tsucontact 14,
  app-la-ban 14, tsudisk 11, tsuswico 10, tsuguard 8, tsusync 2, tsumind 2 (chuyển hướng `/ung-ho` cần `UNGHO-MAY`; mô tả gói ở `scripts/he-sinh-thai/metadata.json`), tsutmylink 1,
  tsuscan 1; tsulink, tsu2015 sạch. Dòng ở tsutmylink, tsuscan là câu phủ định trong
  `docs/store/IDENTITY.md` ("không có nút Ủng hộ"): chỉ sửa chữ, không có nút nào phải gỡ. `"funding"` trong `package.json` cổng chưa bắt: tự xem khi gỡ.
