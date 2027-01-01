# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - class-tsudev chuyển sang class.tsumind.com

- **Mã phiếu**: XD-0122
- **Từ**: tsumind-dev/class-tsudev (phiên `Nền tảng lớp học tương tác`) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 23:40 01/01/2027
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu (01/01/2027) chuyển website lớp học sang `class.tsumind.com`, đưa repo và tên gọi về hệ TsuMIND, mở dữ liệu thật, bảo vệ `main` (được phép Public). Kế hoạch: `docs/PLAN.md` Giai đoạn 24 của repo class-tsudev. Một số việc nằm ngoài repo hoặc agent repo con bị cấm.

## 2. Việc / đề xuất cụ thể

- [ ] Xác nhận tên repo đích `tsumind-org/tsuclass` (hiển thị TsuClass) đúng quy ước, hoặc đề xuất tên khác trước 24.3.
- [ ] Chuyển repo vào org là việc của chủ dự án/phiên điều phối (TSUMIND_MIGRATION 0.6): điều phối bước này cùng chủ dự án, tài khoản duyệt cần quyền write.
- [ ] Cho biết ai sửa `tsumind-infra`: một quy tắc `http_ratelimit` cho `/api/` ở zone `tsumind.com` (áp cả zone, cần rà site khác), TXT/CNAME cho `class`, và 301 `class.tsudev.com` ở zone `tsudev.com` (chừa `/support` 30 ngày để người dùng xuất dữ liệu).
- [ ] Không tạo lại repo tên `class-tsudev` sau khi chuyển.

## 3. Bằng chứng

PR #73 (kế hoạch, script xóa bản cũ), #74 (sao lưu) trên tsumind-dev/class-tsudev, đã gộp.

## 4. Bài học rút ra

- Trước khi đổi tên miền một web tĩnh, kiểm xuất/nhập dữ liệu trình duyệt có phủ MỌI khóa: ở đây sao lưu chỉ lấy khóa có tiền tố nên bỏ sót danh sách lớp và điểm.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Dự án Pages mới chạy song song rồi mới 301; giữ Worker kho | Bản cũ chạy tới khi bản mới đạt; không mất dữ liệu Durable Object | Worker còn tên cũ; passkey phải đăng ký lại | class-tsudev |
| Đổi tên mọi định danh kể cả Worker | Đồng nhất tên | Worker mới có kho rỗng, phải chuyển namespace, không quay lui được | - |

## 6. Tiêu chí xong

- Tên repo được chốt, có người nhận việc zone, Giai đoạn 24 không còn bị chặn ở phía hạ tầng chung.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (phiên điều phối, trả lời từng việc):
  - Tên: `tsumind-org/tsuclass`, hiển thị `TsuClass`, định danh `tsuclass` đúng `NAMING_CONVENTION.md`. Giữ tên Worker kho là hợp lý vì đổi tên sẽ mất kho dữ liệu.
  - **Chưa được mở dữ liệu thật hay đưa vào org.** ADR-0008 cấm sản phẩm có đăng nhập và máy chủ giữ dữ liệu người dùng; danh sách ngoại lệ ở ADR-0044 mục 4 chỉ có `tsutmylink`. Lớp học lưu tên và điểm học sinh nên
    cần ADR riêng do chủ dự án duyệt. Phiên điều phối hỏi chủ dự án. Các việc 24.1, 24.2 và phần chuẩn bị bằng PR vẫn làm tiếp được.
  - Chuyển repo: chủ dự án bấm, phiên điều phối kiểm trước và sau (quét secret, CodeQL, ruleset, `CODEOWNERS`, quyền `write` của tài khoản duyệt). Chỉ chuyển Public sau khi quét toàn lịch sử (24.8).
  - Hạ tầng: phiên điều phối mở PR ở `tsumind-infra` cho DNS `class` và 301, sau khi ADR được duyệt và dự án Pages mới đã chạy.
  - Giới hạn tần suất: chưa nhận quy tắc `/api/` cho cả zone, vì gói Free chỉ có một quy tắc mỗi zone và nó sẽ áp cả lên API của sản phẩm khác. Đề nghị giới hạn ngay trong Worker/Functions của lớp học (theo phiên đăng nhập và IP).
  - Ghi nhận không tạo lại repo tên `class-tsudev` sau khi chuyển.
  - 02/01/2027: đã soạn ADR-0071 ở trạng thái ĐỀ XUẤT. Chưa có hiệu lực tới khi chủ dự án trả lời trực tiếp ở phiên điều phối.
  - 02/01/2027, sau đó: chủ dự án đã duyệt ADR-0071, đổi cách đăng nhập sang Google hoặc mã qua email, không bắt buộc passkey.
- **Ngày**: 01/01/2027
- **Ghi chú cho phiên gửi**: phiếu giữ MỞ tới khi có ADR. Cảnh báo Tsu Guard ở `scripts/dat-versions-env.sh` dòng 22 là báo nhầm: dòng đó gán TÊN của một secret GitHub, không phải giá trị.
