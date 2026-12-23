# PHIẾU LO-0066 - `ci-cho.sh` còn ca báo XANH nhầm và hai ca chưa xử lý

- **Mã phiếu**: LO-0066
- **Từ**: tsumind (tin nhắn 23/12/2026) - **Đến**: tsumind-standards
- **Thời điểm**: 23/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa - ngay sau khi phát hành v13.126.0
- **AKB**: không

## 1. Bối cảnh

tsumind chưa bỏ được `scripts/cho-ci.sh` riêng vì bản chung thiếu hai ca. Bản rà độc lập của tsumind (v13.123.0, `gh` giả) còn thấy bốn ca báo XANH nhầm.

## 2. Việc cụ thể

- [ ] Check kẹt ở `in_progress` dù đã có `conclusion`: tính theo `conclusion`, in lệnh chạy lại job.
- [ ] PR đã gộp hoặc đã đóng trong lúc chờ: dừng (commit mới thì script đã theo SHA mới, tsumind đính chính 23/12). Ca thật: tsumind #678 ngày 15/12 chờ 85 phút.
- [x] Đọc ruleset bị 403: đã in LƯU Ý ở v13.126.0.
- [ ] `conclusion` là `stale` phải không tính xanh.
- [ ] Check bắt buộc của ứng dụng ngoài `github-actions` bị đỏ phải báo ĐỎ.
- [ ] Workflow `startup_failure` không sinh check-run: đọc cả danh sách workflow run. v13.126.0 mới bắt được khi có check-run.

## 6. Tiêu chí xong

- Mỗi ca có test trong `scripts/test-ci-cho.sh`; tsumind bỏ được `scripts/cho-ci.sh`.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
