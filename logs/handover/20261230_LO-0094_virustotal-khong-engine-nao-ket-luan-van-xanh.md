# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - VirusTotal không engine nào kết luận vẫn xanh

- **Mã phiếu**: LO-0094
- **Từ**: lotus-share - **Đến**: tsumind-standards (workflow ở `tsumind-org/.github`)
- **Thời điểm**: 30/12/2026
- **Trạng thái**: ĐÃ XỬ LÝ
- **Ưu tiên / hạn**: trung bình - trước lần phát hành kế của repo bất kỳ

## 1. Bối cảnh

Lượt rà độc lập PR lotus-share #271 đọc `virustotal.yml` tại `99e6a3df187eaa453a6ff888755240a72d66387f`, dòng 137 và 159-161: tổng số engine cộng cả `timeout`
và `failure`. Tệp mà mọi engine đều hết giờ hoặc lỗi vẫn ra "0 / N" và job xanh, dù chưa ai kết luận. Chỉ đọc mã, chưa tái hiện trên bản dùng chung.

## 2. Đề xuất

- [x] Chỉ tính engine có kết luận: `malicious + suspicious + undetected + harmless`; bằng 0 thì `::error::` và dừng đỏ.
- [x] Mẫu đã thử với `curl` giả: `.github/workflows/virustotal-do-lai.yml` của lotus-share (PR #271).

## 3. Bài học rút ra

- "0 cờ" chỉ có nghĩa khi biết bao nhiêu engine đã kết luận.

## 4. Kết quả (phiên nhận điền)

- **Đã làm**: sửa ở `tsumind-org/.github` #24, SHA `4c8e4229eb95f0adbb9f0a510e1e2733ed30b97a`. Chỉ đếm engine có kết luận; dưới 30 mà không có cờ thì quét lại, vẫn thiếu thì đỏ. Đã tái hiện bằng VirusTotal giả, chưa chạy với bản phát hành thật.
- **Ngày**: 30/12/2026
