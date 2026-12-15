# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Cổng `check-ma-goi.py` không canh hạn của `TMNC-EXCEPTION`, không thấy mã gói nằm trong hằng

- **Mã phiếu**: LO-0043
- **Từ**: tsumind-org/tsumind (phiên website chính) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 15/12/2026
- **Trạng thái**: ĐÓNG 15/12/2026 (bộ quy ước `v13.98.1`)
- **Ưu tiên / hạn**: trung bình - trước 01/02/2027 (ngày cổng 5m chuyển sang TRƯỢT)
- **Liên quan**: HD-0217, PR tsumind-org/tsumind #681 (phát hiện khi rà độc lập)

## 1. Bối cảnh

Đồng bộ v13.98.0 ở repo website. Mã `tsudev` còn thật (kênh mới chưa có) được gom về hằng/trường dữ liệu có nhãn
`TMNC-EXCEPTION ... hạn 31/01/2027`. Cổng ĐẠT, nhưng không phải nhờ nhãn.

## 2. Việc / đề xuất cụ thể

- [x] Luật E chỉ xét dòng có cả lệnh cài lẫn `tsudev`: mã tách ra hằng (`const WINGET_CWICO = 'tsudev.cwico'`) hoặc trường
      (`winget: 'tsudev.cwico'`) thì không bị bắt, dù trang vẫn hiện `winget install tsudev.cwico`. Đề xuất thêm mẫu giá trị dạng mã gói
      (`'tsudev.<Ten>'`, `'tsudev-<ten>'` ở trường/hằng `winget`/`pkg`/`apt`/`scoop`), giữ ngoại lệ tên repo cũ và id nội bộ.
- [x] `TMNC-EXCEPTION` miễn trừ vô thời hạn: cổng không đọc ngày. Đề xuất đọc `hạn DD/MM/YYYY`, quá hạn thì tính là vi phạm.

## 3. Bằng chứng

Trong bản sao của PR #681, đổi tên mọi nhãn `TMNC-EXCEPTION` (trừ `.standards`, `logs`) rồi chạy lại cổng: vẫn ĐẠT. Các chỗ:
`packages/ui/src/lib/ecosystem.ts:293,313`, `scripts/noi-dung-he-sinh-thai.js` (ba hằng `WINGET_*`, `APT_*`),
`apps/frontend-main/public/install.ps1:29-30`.

## 4. Bài học rút ra

Cổng xanh sau khi gom mã về hằng chưa chứng minh nhãn miễn trừ có tác dụng: thử gỡ nhãn, cổng phải đỏ.

## 5. Kết quả (phiên nhận điền)

- **Đã làm** (`v13.98.1`): `check-ma-goi.py` bắt hằng/trường tên có winget/scoop/apt/rpm/dnf/brew/choco/pkg mang giá trị `tsudev.<Ten>`/`tsudev-<ten>`
  (có `/` là tên repo, không tính); `hạn DD/MM/YYYY` sau `TMNC-EXCEPTION` hoặc trong `.standards-ma-goi-bo-qua` quá ngày ⇒ vi phạm.
- **Ngày**: 15/12/2026
