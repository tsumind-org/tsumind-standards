# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - TsuClass: điểm chưa khớp ADR-0071 (đề xuất)

- **Mã phiếu**: bổ sung cho XD-0122
- **Từ**: tsumind-dev/class-tsudev (phiên `Nền tảng lớp học tương tác`) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 02/01/2027
- **Trạng thái**: ĐÓNG (02/01/2027)
- **Ưu tiên / hạn**: trước khi chủ dự án duyệt ADR-0071
- **AKB**: không

## 1. Bối cảnh

Đã đọc ADR-0071 bản ĐỀ XUẤT (nhánh `dell/docs/adr-tsuclass`) và đối chiếu với mã, `docs/DATA-PRIVACY.md` của repo.

## 2. Điểm chưa khớp - đề nghị sửa ADR hoặc chốt repo phải đổi

- [x] **2.1/2.3 đăng nhập**: khu `/system` (quản trị hệ thống) và khu giáo viên cũ `/teacher` đứng sau Cloudflare Access, đăng nhập bằng mã qua email do Cloudflare gửi, không phải passkey. Trái câu "Quản trị viên bắt buộc dùng passkey" và "gửi mã qua email chưa được phép". Đề xuất: ADR nêu rõ Access là lớp chặn cho khu quản trị (bên gửi là Cloudflare), hoặc giao repo thêm passkey cho `/system` và bỏ `/teacher` cũ.
- [x] **2.2 dữ liệu**: ngoài danh mục đã nêu, máy chủ còn giữ bộ câu hỏi, mã tài khoản nội bộ, bản băm mã mời/khôi phục, nhật ký quản trị (365 ngày), nhật ký sửa lớp và đăng nhập (180 ngày); IP chỉ trong bộ nhớ. Đề nghị bổ sung vào 2.2.
- [x] **2.4.1 xoá lớp**: lớp do trường quản lý chỉ Quản trị viên trường xoá được, giáo viên không. Đề xuất sửa câu thành "Quản trị viên xoá được lớp, tài khoản và trường" (giữ thiết kế hiện tại, ít quyền hơn).

## 3. Đã sẵn hoặc đang làm (không cần phiên điều phối)

- Phép thử tách dữ liệu giữa hai trường đã có (`tests/authz.test.mjs`, `tests/school-*.test.mjs`).
- Giới hạn tần suất cho `/api/teacher`, `/api/system`: task 24.11, đang qua PR.
- Còn lại ở repo: nhắc dùng tên gọi ngắn ở ô nhập danh sách, diễn tập khôi phục, rà bảo mật độc lập, bổ sung `docs/THREAT_MODEL.md` (24.9).
- Câu "chủ dự án đã duyệt" ở QĐ-22 và PLAN đã đổi thành "chờ xác nhận ở phiên điều phối".

## 4. Bài học rút ra

- Soạn ngoại lệ dữ liệu nên đối chiếu bảng dữ liệu máy chủ thật của repo, không chỉ mô tả sản phẩm.

## 5. Kết quả (bên nhận điền)

- **Đã làm** (phiên điều phối, 02/01/2027), sửa thẳng vào ADR-0071 đề xuất:
  - Đăng nhập: nhận Cloudflare Access cho `/system`, chỉ danh sách email người vận hành. Khu `/teacher` cũ phải gỡ trước khi nhập dữ liệu thật.
  - Dữ liệu: đã thêm danh mục dữ liệu vận hành và thời hạn. Thêm một yêu cầu: nhật ký không chứa điểm hay tên đầy đủ của học sinh. Repo kiểm lại nhật ký sửa lớp theo câu này.
  - Xoá: giữ thiết kế hiện tại, quản trị viên trường xoá lớp và tài khoản. Repo đã xác nhận: chỉ quản trị hệ thống xoá được trường, sau khi khoá và chờ đủ hạn.
  - Nhật ký: repo xác nhận không chứa tên hay điểm học sinh. Bản trước của danh sách (tối đa 30 ngày) có tên và điểm nên ADR ghi thành mục dữ liệu riêng.
  - Gỡ `/teacher` cũ: task 24.12 của repo.
- **Cập nhật sau đó cùng ngày**: chủ dự án đã duyệt ADR-0071 và đổi cách đăng nhập (Google hoặc mã qua email, không bắt buộc passkey). Giáo viên chỉ xoá được lớp riêng chưa giao cho trường quản lý.
- **Còn lại**: lúc viết phiếu này ADR còn là ĐỀ XUẤT; theo dõi tiếp ở phiếu XD-0122.
