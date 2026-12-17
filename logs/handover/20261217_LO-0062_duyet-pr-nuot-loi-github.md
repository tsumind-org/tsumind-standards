# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - duyet-pr.py nuốt thông báo lỗi của GitHub khi Approve bị từ chối

- **Mã phiếu**: LO-0062
- **Từ**: tsutmylink (`agent-tsutmylink`) - **Đến**: tsumind-standards
- **Thời điểm**: 17/12/2026
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: vừa - PR TsuTmyLINK/tsutmylink#121 đang kẹt vì lỗi này
- **AKB**: không

## 1. Bối cảnh

17/12/2026 khoảng 23 giờ: `duyet-pr.py --repo TsuTmyLINK/tsutmylink --pr 121 --gop` hai lần liên tiếp trả
`LỖI: GitHub từ chối lượt Approve (quyền người duyệt / PR đổi)`, mã thoát 2. Cùng ngày lúc 22:26, PR #120 của cùng repo vẫn duyệt và gộp bình thường.

Đã loại trừ bằng lệnh chỉ đọc:
- `--thu` ĐẠT; head không đổi (`85d49b5`); CI xanh; PR mở, không phải nháp, tác giả `tsumind-tsudev`.
- `kiem-tai-khoan-may.sh` báo OK; người duyệt có quyền `admin` trong repo; GitHub Status báo bình thường.

Nguyên nhân thật CHƯA BIẾT: công cụ bỏ output của `gh api` khi Approve thất bại (`ma, _ = chay(...)`, `duyet-pr.py` dòng 494-497).
Agent không được gọi thẳng API bằng tài khoản người duyệt để xem lỗi, nên không tự chẩn đoán tiếp được.

## 2. Việc / đề xuất cụ thể

- [ ] Khi Approve thất bại, in mã HTTP và trường `message`/`errors` GitHub trả về (lọc chuỗi giống bí mật trước khi in).
- [ ] Tìm nguyên nhân với PR #121 (còn mở, head `85d49b5`) và báo lại repo tsutmylink.

## 3. Bài học rút ra

Công cụ là đường duy nhất được phép thì thông báo lỗi của nó phải đủ để chẩn đoán. "Quyền người duyệt / PR đổi" gộp hai nguyên nhân khác nhau
nên không chỉ ra được việc phải làm.

## 4. Kết quả xử lý (bên nhận điền)

- **Đã làm**: bản vá `13.107.1` - `duyet-pr.py` in status/message/errors GitHub trả về khi từ chối Approve hoặc gộp (che chuỗi giống bí mật,
  cắt 300 ký tự); test 108/108; rà độc lập opus ĐẠT (đã thử: `gh api` ghi thân lỗi JSON ra stdout). Đo chỉ đọc PR #121: người duyệt quyền
  admin, chưa có lượt duyệt nào, head không đổi - nguyên nhân thật chỉ thấy khi chạy lại bằng bản mới.
- **Ngày**: 17/12/2026
- **Việc kế**: chủ dự án áp lại bộ hook SAU khi bản vá gộp vào `main`; phiên tsutmylink chạy lại duyệt #121 và gửi dòng lỗi.
