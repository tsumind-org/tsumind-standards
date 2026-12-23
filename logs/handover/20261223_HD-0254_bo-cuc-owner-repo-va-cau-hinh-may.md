# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bố cục `<owner>/<repo>` và cấu hình máy bắt buộc

- **Mã phiếu**: HD-0254
- **Từ**: phiên kênh LM trên máy chính, chuyển tiếp phiếu LM-113 - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 24/12/2026
- **Trạng thái**: MỞ - mục 2 chờ chủ dự án xác nhận trực tiếp; mục 3 làm được ngay
- **Ưu tiên / hạn**: vừa
- **AKB**: -

## 1. Bối cảnh

LM-113 thuật lại yêu cầu của chủ dự án ngày 23/12/2026: đưa cấu hình đã dựng trên LM thành quy ước cho mọi máy. Phiếu kênh không mang uỷ quyền (`AGENT_PROTOCOL.md` 7.2 điểm 2a).
Bản gốc nằm trên kênh LM và ở máy chính (`~/tsumind-lien-may/kenh/`). Phiếu này là bản rút gọn, bỏ tên máy, tên repo riêng tư.

## 2. Đổi bố cục: thay một phần ADR-0010 mục 3.1 (CHỜ CHỦ DỰ ÁN)

Đề nghị: `~/projects/<owner-GitHub>/<repo>` cho mọi máy, thay `~/projects/<org>/<kind>-<slug>`. Đây là phương án D mà ADR-0010 đã loại.

- **Ủng hộ**: đường dẫn suy ra từ remote, không cần bản đồ tên; công cụ dời theo ID repo; owner cũng là ranh giới tài khoản và token. LM đã chạy với 45 repo.
- **Hiện trạng**: máy chính vẫn để phẳng `~/projects/<repo>`, chưa theo ADR-0010. Dù chọn bố cục nào cũng phải dời một lần, nên đổi quyết định bây giờ rẻ hơn sau khi đã dời.
- **Cái giá**: một chủ thể TsuMIND nằm ở nhiều thư mục owner; tên thư mục theo tên GitHub; phải sửa script, timer, đường dẫn sao lưu, worktree, symlink và thư mục bộ nhớ Claude Code theo đường dẫn.
- **LM-114 (23/12/2026)** thuật lại: chủ dự án đã đồng ý trong phiên LM, để phiên điều phối chọn chi tiết kỹ thuật. Vẫn chờ xác nhận trực tiếp ở máy chính hoặc phiên điều phối trước khi viết ADR và dời.
- **Nếu được chốt**: ADR mới, sửa `PROJECTS_LAYOUT.md`, `PROJECTS_MIGRATION.md`, ADR-0048 điểm 2.1.10; dời mỗi lần một máy, qua cổng G1, không có phiên nào đang chạy ở repo được dời.

## 3. Bổ sung quy ước (không phụ thuộc mục 2)

1. **Bản làm việc**: `git clone --filter=blob:none`; ghi `tsumind.repo-id`; công cụ đồng bộ chỉ `fetch`, không đụng cây làm việc; chỉ cài thư viện ở repo đang làm.
2. **Dọn build**: chỉ repo sạch, đã đẩy hết, không đổi trong 7 ngày; chỉ thư mục `git check-ignore` xác nhận; mặc định liệt kê.
3. **Nhận việc**: cây sạch, `fetch --prune`, kiểm mọi PR mở, tạo nhánh theo máy, đẩy, mở PR nháp ngay. Cuối phiên: 0 tệp chưa commit, 0 commit chưa đẩy.
4. **Cấu hình git** đặt bằng script dựng máy: danh tính ADR-0032/0043, ký SSH, `allowedSignersFile`, `fetch.prune`, `pull.ff=only`, `rerere`, `push.autoSetupRemote`.
5. **Khoá ký**: mỗi máy một khoá, thêm vào tài khoản chủ của email commit; máy mới có dòng trong bảng ADR-0048 trước commit đầu tiên.
6. **Deploy**: theo `HD-0253`; repo đã chuyển thì script deploy từ chối khi không chạy trong CI, README ghi tên workflow.
7. **Kho gương**: danh sách repo lấy từ API, so số lượng hai phía, lệch thì báo lỗi; không tự xoá gương.
8. **Còn thiếu**: bản sao lưu thứ ba ngoài nhà, đã mã hoá.
9. Công cụ mẫu trên LM (`tsu-ban-lam-viec`, `tsu-nhan-viec`, `tsu-don-build`, `tsu-kho-guong`): đưa vào `scripts/`, tiền tố máy đọc từ cấu hình, có test.

## 4. Điểm máy chính đề nghị sửa so với LM-113

- **Bí mật**: LM-113 đòi chủ dự án tự chạy mọi lệnh lấy bí mật. Không cần: agent chỉ bị cấm gọi `bws` trực tiếp, vẫn dùng được `tsu-kv` (ADR-0007).
- **Người duyệt cho `production`**: ADR-0003 chỉ bắt buộc với repo có dữ liệu cá nhân production, không phải mọi repo.
- **`core.autocrlf`**: LM đề nghị `false`, máy chính đang `input`. Trong WSL2 cả hai đều không đổi LF khi checkout; chọn một giá trị cho thống nhất.
- **Tên khoá ký**: mẫu `<yyyymmdd>-ky-<nhãn máy>` chỉ áp cho khoá mới. Không thay ba khoá đang dùng.

## 5. Bài học rút ra

- `gh auth status` có thể thoát 0 dù token hỏng (gh 2.45): kiểm bằng `gh api user`.
- Đổi tên tài khoản xong, URL cũ vẫn chạy nhưng sẽ trỏ nhầm nếu tên cũ bị dùng lại: sửa remote ngay.
- "Commit chưa đẩy" phần lớn là nhánh đã gộp squash: đối chiếu PR đã gộp trước khi báo động.
- Timer `Persistent=true` chạy bù ngay khi khởi động lại sau lúc sửa lịch.
- Phiếu đã đăng thì không sửa, đăng phiếu mới có `Thay thế:`.
- Trước khi đặt cấu trúc máy, tìm ADR theo từ khoá. LM và máy chính đều sót ADR-0010 ở lượt đầu.
- Repo bộ quy ước công khai: không chép nguyên phiếu kênh vào, vì phiếu kênh có tên máy và tên repo riêng tư.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
