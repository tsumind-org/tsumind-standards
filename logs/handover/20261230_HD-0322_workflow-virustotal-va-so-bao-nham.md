# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Workflow VirusTotal đã sửa lỗi báo sạch nhầm

- **Mã phiếu**: HD-0322
- **Từ**: tsumind-standards (phiên điều phối, máy `dell`) - **Đến**: 16 repo: app-lich, lotus-share, qulythuchi, sound-db, tsucontact, tsucwico, tsudisk, tsufiles, tsuguard, tsuscan, tsuswico, tsutramon, app-la-ban, tsutmylink, tsumind-luyen-go-phim, tsumind-game-kit
- **Thời điểm**: 07:00 30/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - trước lần phát hành kế tiếp
- **AKB**: LES-20261230-0657-9696

## 1. Bối cảnh

Workflow dùng chung `tsumind-org/.github/.github/workflows/virustotal.yml` ở bản cũ có lỗi: khi VirusTotal báo quá tải (429) rồi thử lại được, tệp **đang bị gắn cờ có thể bị ghi là sạch**. Bản mới sửa lỗi này, ghi tên hãng gắn cờ, và đưa release về nháp ngay khi thấy cờ đầu tiên.

## 2. Việc / đề xuất cụ thể

- [x] Gửi 16 phiếu con (30/12/2026).
- [ ] Đối chiếu kết quả các phiếu con sau 7 ngày.

## 3. Bằng chứng

- `tsumind-org/.github` PR #23, commit `99e6a3df187eaa453a6ff888755240a72d66387f`. Ca lỗi tái hiện được bằng máy chủ giả: trả 429 rồi 200 thì bản cũ ghi tệp có cờ thành sạch.
- PR #24, commit `4c8e4229eb95f0adbb9f0a510e1e2733ed30b97a` (**SHA cần ghim**): tệp có dưới 30 engine kết luận không còn được ghi sạch; tệp quá 650 MB trả `skipped`
  thay vì `false`. Do phiên tsufiles nêu khi rà. tsufiles, tsuguard, tsutmylink đã ghim SHA của #23, nâng ở lần sửa kế.
- PR #25, commit `f212c03f972438a69f58081ec6ffa16956ce7ecd`: thêm `virustotal-do-lai.yml`, đo lại mọi tệp của một Release đã phát hành. SHA này chứa cả bản `virustotal.yml` của #24,
  nên ghim một SHA này cho cả hai. Repo chỉ quét một phần tệp thì tệp còn lại hiện đỏ "chưa từng quét". Chưa chạy với Release thật: lần đầu so bảng với trang VirusTotal.
- Đã thử bằng `curl` thật và máy chủ giả; chưa chạy với VirusTotal thật và tệp trên 32 MB. Lần phát hành đầu nên đọc kỹ log.

## 4. Bài học rút ra

- `curl --retry` không có `--fail` thì nội dung lỗi của các lần thử trước lẫn vào kết quả. Script đọc JSON phải có `--fail`.
- VirusTotal trả 404 là chưa quét, không phải sạch. Số đếm không đọc được thì dừng đỏ, không coi là 0.
- `timeout`, `failure`, `type-unsupported` không phải kết luận; cộng chúng vào mẫu số làm tệp chưa quét trông như sạch.
- Cờ đi theo mã băm: bản mới phải quét và nộp lại từ đầu.

## 6. Tiêu chí xong

- Các việc ở mục 2 đã gộp vào `main`, hoặc ghi lý do không làm.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
