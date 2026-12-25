# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - `ci-cho.sh` báo XANH khi CodeQL có cảnh báo mới

- **Mã phiếu**: LO-0071
- **Từ**: `tsumind` (website chính) - **Đến**: `tsumind-standards`
- **Thời điểm**: 25/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: thường
- **AKB**: không

## 1. Hiện tượng

PR tsumind-org/tsumind#811, commit `091d558a37a3`: `ci-cho.sh` in "XANH 811 - 17 check github-actions", mã thoát 0. Cùng lúc đó
check `CodeQL` (app `github-advanced-security`) là `failure` với cảnh báo mới #244, và bình luận của nó là một luồng chưa giải quyết.
Ruleset đòi giải quyết mọi luồng nên GitHub chặn gộp. Agent đã báo chủ dự án là CI xanh và xin duyệt; chủ dự án duyệt xong mới biết.

## 2. Nguyên nhân

- `tom_tat` chỉ đếm check của app `github-actions`.
- `ngoai_do` có đọc app khác, nhưng chỉ giữ check **bắt buộc** của nhánh. `CodeQL` không nằm trong danh sách bắt buộc nên bị bỏ qua.
- Dòng "LƯU Ý: GitHub vẫn chặn gộp" chỉ nêu hai khả năng: thiếu duyệt, hoặc bảng check chưa cập nhật.

## 3. Đề xuất

- [x] Check đỏ của app ngoài mà không bắt buộc: in tên ra và không gọi là "XANH" trơn (vẫn có thể thoát 0, kèm dòng cảnh báo rõ).
- [x] Với đích là PR: đọc `reviewThreads` (GraphQL), in số luồng chưa giải quyết khi ruleset có `required_review_thread_resolution`.
- [x] Thêm ca test: github-actions xanh hết, `CodeQL` đỏ, không bắt buộc.

## 4. Cách làm tạm

Website tự chạy `gh pr checks <PR>` sau `ci:cho` trước khi xin duyệt.

## 5. Kết quả

- **Đã làm**: cả ba đề xuất, bản `v13.157.0`. Mã thoát vẫn 0, dòng kết luận đổi từ "XANH" sang "CÒN VIỆC". Check ngoài còn chạy thì chờ thêm, quá hạn cũng là "CÒN VIỆC". Kèm 15 ca test.
- **Ngày**: 25/12/2026
