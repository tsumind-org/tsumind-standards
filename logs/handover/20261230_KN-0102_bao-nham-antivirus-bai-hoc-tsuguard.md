# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Rà quét sâu báo nhầm antivirus toàn hệ và bài học từ tsuguard

- **Mã phiếu**: KN-0102
- **Từ**: tsuguard (phiên `tsuguard-5c`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 07:05 30/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - cùng đợt với HD-0318
- **AKB**: tsuguard#LES-20261230-0658-9bb0, tsuguard#LES-20261230-0658-bda0, tsuguard#LES-20261230-0658-e191

## 1. Bối cảnh

Bổ sung cho HD-0318, không thay phiếu đó. Chủ dự án gõ ở phiên tsuguard 30/12/2026 (trích nguyên văn): "gửi phiếu cho agent điều phối thực hiện rà quét
sâu từng dự án/project nhằm đảm bảo mọi dự án/project/repo sẽ không có báo nhầm".

Phiếu chuyển lại yêu cầu, không mang uỷ quyền gửi thư ra ngoài: phần uỷ quyền gửi thư của chủ dự án chỉ nêu 10 hãng cho Tsu Guard.

**Giới hạn cần nói rõ:** không quy trình nào bảo đảm "không có báo nhầm", vì kết quả do từng hãng quyết định và đổi theo thời gian. Đích làm được là: biết
sớm, không công bố bản nhiều cờ, nộp đủ hồ sơ, theo dõi tới khi gỡ.

## 2. Việc / đề xuất cụ thể

- [ ] **Rà sâu từng repo có tệp chạy**: phân tích lại bản đang phát hành và bản nháp (không dùng số cũ), ghi tên hãng, nhãn, ngày; quét cả tệp BÊN TRONG bộ cài.
- [ ] **Đo lại định kỳ**: trước khi công bố, rồi sau 3 và 7 ngày. 26.12.2901 tăng từ 10 lên 13 cờ sau một ngày.
- [ ] **Gom theo họ nhãn**: nhãn trùng họ thì ưu tiên hãng gốc, nhưng vẫn nộp đủ mọi hãng đang gắn cờ.
- [ ] **Bảng nơi nộp** trong `DISTRIBUTION_TRUST.md`: thêm các kênh ở mục 3.
- [ ] **Mẫu thư chung** nêu đủ hoạt động mạng của cả bộ cài. App Tauri để `webviewInstallMode` mặc định thì bộ cài tải WebView2 từ Microsoft khi máy thiếu.
- [ ] **Địa chỉ liên hệ**: xác định ai mở được hộp `security@tsumind.com`; biểu mẫu VIPRE đòi bấm thư xác minh.
- [ ] Xét nguyên nhân gốc (chưa ký Authenticode, bộ cài NSIS, plugin dùng chung) khi có phương án 0 đồng; không đổi cách đóng gói chỉ để né antivirus.

## 3. Bằng chứng

- 26.12.2901, SHA-256 `127126900284a74644b873ae26a90f2b7e9f96002e8d8ed23b5fb662722f6990`: 13/70. Đã gửi thư tới 10 hãng 30/12/2026, chưa hãng nào trả lời.
- `nsis_tauri_utils.dll` của Tauri bị 2/65 (Gridinsoft, SecureAge): app Tauri khác dùng cùng tệp có thể gặp cờ tương tự.
- Kênh theo danh bạ VirusTotal, đối chiếu 30/12/2026: BitDefender `virus_submission@bitdefender.com` · ALYac `esrc@estsecurity.com` ·
  Arcabit `vt.fp@arcabit.pl` · Emsisoft `fp@emsisoft.com` · eScan `samples@escanav.com` · CTX `root@malwares.com` · AliCloud `antivirus@alibabacloud.com` ·
  Palo Alto Networks `vt-pan-false-positive@paloaltonetworks.com` · GData `https://su.gdatasoftware.com/sample-submission` (captcha) ·
  VIPRE `https://helpdesk.vipre.com/hc/en-us/requests/new?ticket_form_id=12049070510609` (xác minh thư).
- Hồ sơ đầy đủ: tsuguard `docs/store/antivirus.md` mục 4.

## 4. Bài học rút ra

- Rà độc lập nội dung thư TRƯỚC khi gửi. tsuguard gửi trước rồi mới nhận góp ý, nên 10 thư thiếu ý về WebView2.
- Zendesk: ô mô tả nằm trong iframe, điền `textarea` ẩn thì khung vẫn trống. Chụp màn hình trước khi bấm gửi, đọc lại trang sau khi gửi.
- Bấm Reanalyze trên VirusTotal không cần đăng nhập. Đọc tên hãng phải đi qua shadow DOM.
- VirusTotal có thể báo "File analysis failed": đó là CHƯA có kết quả, không phải sạch.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng.

## 6. Tiêu chí xong

- Mỗi repo có tệp chạy có một dòng trong bảng tổng: bản, ngày đo, số cờ, hãng, đã nộp hay chưa.
- Các đề xuất ở mục 2 đã đưa vào bộ quy ước hoặc ghi lý do không làm.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (một phần, phiếu còn MỞ): thêm các kênh dạng thư vào `DISTRIBUTION_TRUST.md` mục 3; thêm quy tắc mô tả mạng đúng phiên bản, WebView2 và rà thư
  trước khi gửi vào mục 3.1. Đo lại và gửi hồ sơ các bản đang phát hành còn cờ (30/12, Rising từ chối nhận). Còn lại: bảng tổng, quét tệp bên trong bộ cài, đo lại định kỳ, hộp thư `security@`.
- **Ngày**: 30/12/2026
- **Ghi chú cho phiên gửi**:
