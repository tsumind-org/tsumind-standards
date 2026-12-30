# PHIẾU HD-0318 - Rà soát báo nhầm antivirus toàn hệ và nộp đủ hồ sơ cho các hãng

- **Mã phiếu**: HD-0318
- **Từ**: lotus-share (phiên `lotus-share-cd`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 30/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - phần đang bị gắn cờ mà chưa nộp: trong 48 giờ (`DISTRIBUTION_TRUST.md` mục 3.1)
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu ngày 30/12/2026, gõ trực tiếp ở phiên lotus-share (trích nguyên văn): "gửi phiếu cho agent điều phối của hệ sinh thái TsuMIND để
agent tự rà soát/kiểm tra tất cả dự án/project nhằm thống kê những dự án đang bị báo nhầm antivirus hoặc các dự án thiếu biểu mẫu/đề nghị gửi đến các
nhà cung cấp để agent tự thực hiện cập nhật/bổ sung/gửi biểu mẫu/phiếu/mail tương ứng".

Phiếu này chuyển lại yêu cầu, không tự mang uỷ quyền. Phiên nhận cần chủ dự án xác nhận tại phiên của mình trước khi gửi thư hoặc biểu mẫu ra ngoài.

## 2. Hiện trạng (khảo sát chỉ đọc 30/12/2026)

Nguồn: ghi chú của bản phát hành mới nhất trên GitHub và `docs/store/antivirus.md`, `logs/store/antivirus.md` trên máy `dell`. Số cờ là kết quả lúc
phát hành, **chưa đo lại**; hãng có thể đã gỡ hoặc gắn thêm.

### 2.1. Đang có cờ

| Dự án | Tệp | Cờ | Hồ sơ đã nộp | Còn thiếu |
| --- | --- | --- | --- | --- |
| tsutramon | bộ cài 26.12.2403 (đang phát hành) | 4/74: Skyhigh, Trapmine, Cylance, APEX | cả bốn hãng 24/12, thư soạn cho 26.12.2402 | đo lại; nộp cho 2403 nếu còn cờ |
| tsuguard | bộ cài 26.12.2701 (đang phát hành) | 1/74, sổ ghi "chưa xác nhận tên hãng" | chưa nộp cho 2701 (Trapmine: đã gửi cho 2401) | đọc tên hãng, nộp |
| tsuswico | bộ cài 26.11.2201 (đang phát hành) | 2/74: APEX, DeepInstinct | DeepInstinct 23/11; APEX ghi "👤 chủ dự án tự nộp" | đo lại; nộp APEX |
| tsucwico | CLI và bộ cài 26.11.1002 (đang phát hành) | CLI 3/74: Bkav, Google, Ikarus; NSIS 3/74: CrowdStrike, APEX, Trapmine | APEX 19/11 cho bản nháp 26.11.1901 | nộp CrowdStrike, Trapmine; CLI bản 26.11.1901 đã 0/74 nên phát hành bản mới sẽ hết cờ CLI |
| lotus-share | bộ cài 26.12.2502 (đang phát hành) và 26.12.2701 (nháp) | 3/74: APEX, DeepInstinct, Cylance; 1/74: APEX | 2502: ba hãng 25/12; 2701: SecureAge 30/12 | phiên lotus-share tự theo dõi |

### 2.2. Chưa thấy kết quả quét

| Dự án | Bản phát hành | Thiếu |
| --- | --- | --- |
| tsutmylink | 26.12.2301: bộ cài + `.zip` Windows, 2 APK | không có bảng VirusTotal trong ghi chú, không thấy bước quét trong workflow, không có hồ sơ |
| tsumind-luyen-go-phim | 26.12.2601: bộ cài + `.zip` Windows, AppImage | như trên |
| bốn game Android (chu-chim-vo-canh, lat-manh-ghep, noi-hinh-giong-nhau, xin-chao-nui-cam) | 1.0.0: 2 APK mỗi game | như trên |
| app-la-ban | 0.1.0-beta.17: 2 APK | có tệp hồ sơ, chưa thấy bước quét trong workflow |

### 2.3. Bản mới nhất 0 cờ lúc phát hành

qulythuchi, sound-db, tsucontact, tsudisk, tsufiles, app-lich, tsuscan. Hai repo app-lich và tsuscan chưa có tệp hồ sơ (chưa bị cờ nên chưa cần hồ sơ gửi hãng).
Không phát hành tệp chạy ở bản mới nhất: tsulink, tsu2015.

## 3. Việc / đề xuất cụ thể

- [x] **Đo lại** mọi tệp ở mục 2.1. Dùng lại workflow `virustotal-do-lai.yml` của tsutramon (chỉ đọc theo SHA-256, có lựa chọn phân tích lại, in tên hãng).
      Đã đưa thành workflow dùng chung (`tsumind-org/.github` #25, `f212c03f972438a69f58081ec6ffa16956ce7ecd`).
- [ ] **Quét lần đầu** các bản ở mục 2.2, thêm bước VirusTotal vào workflow phát hành của các repo đó.
- [ ] **Nộp** cho hãng còn gắn cờ. Kênh theo https://docs.virustotal.com/docs/false-positive-contacts; các kênh hệ mình đã dùng nằm ở mục 4.
- [x] Mỗi repo có tệp phát hành có **một** sổ theo dõi. Đã chốt ở `docs/store/antivirus.md` (`v13.182.0`); từng repo dời sổ theo phiếu HD-0322.
- [x] Bổ sung `DISTRIBUTION_TRUST.md` mục 3: bảng kênh có địa chỉ cụ thể; **nộp lại khi ra bản mới** nếu hãng vẫn gắn cờ (cờ đi theo mã băm); lịch đo lại sau 3-7 ngày.
- [ ] Cân nhắc một sổ tổng toàn hệ (dự án, bản, hãng, ngày nộp, ngày gỡ) do phiên điều phối giữ.

## 4. Bằng chứng và cách nộp đã chạy được

- **SecureAge (APEX)**: `https://uav.secureage.com/falsepositive/index.php`, không cần đăng nhập, tệp tối đa 30 MB. Phiên lotus-share nộp tự động bằng Chromium
  ngày 30/12, trang trả "Report Submitted. Thank you for your submission." Không dùng dấu nháy trong mô tả, biểu mẫu xử lý sai.
- **Deep Instinct**: `vt-fps-requests@deepinstinct.com` · **Cylance (Arctic Wolf)**: `virustotal@arcticwolf.com` · **Trapmine**: `fp@trapmine.com` ·
  **Skyhigh**: `gatewayantimalwarefpsubmission@skyhighsecurity.com` · **Microsoft**: `https://www.microsoft.com/en-us/wdsi/filesubmission` (cần tài khoản).
- Gmail chặn đính kèm `.exe`: gửi liên kết tải. Bản nháp thì hãng không mở được liên kết, nên ưu tiên biểu mẫu nhận tệp trực tiếp.
- tsuswico từng gửi thư qua Resend từ địa chỉ `security@` của hệ, không cần đăng nhập Gmail. Nếu còn dùng được thì nên là kênh gửi chung.

## 5. Bài học rút ra

- Cylance đã gỡ cờ mọi tệp của lotus-share 26.11.1901 trong chưa tới 24 giờ sau khi nộp. Bản sau lại bị gắn cờ: gỡ theo mã băm, không theo sản phẩm.
- Bộ cài bị gắn cờ nhiều nhất, gói `.zip` cùng nội dung thường 0 cờ (tsutramon, tsuswico, lotus-share). Hồ sơ nên nêu đối chứng này.
- Các bộ cài này chưa ký Authenticode. Tsuswico đã ghi ký mã là hướng xử lý lâu dài; nộp báo nhầm chỉ gỡ từng bản.
- tsuswico: tắt `SolidCompression` của Inno không xoá hết cờ. Thay cách đóng gói phải có đối chứng, không đổi để né antivirus.

## 6. Tiêu chí xong

- Mọi bản đang phát hành có kết quả VirusTotal kèm ngày đo và tên hãng.
- Mọi cờ còn lại đều có hồ sơ đã nộp cho đúng mã băm, hoặc lý do không nộp.
- Mọi repo phát hành tệp chạy có bước quét và một sổ theo dõi ở nơi đã chốt.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (một phần, phiếu còn MỞ): phân tích lại các bản còn cờ, soạn hồ sơ ở `20261230_HD-0318.ho-so-gui-hang.md` (đã gửi 30/12/2026, Rising từ chối nhận);
  chốt một sổ và kênh nộp ở `v13.182.0`; sửa workflow quét chung (`.github` #23, #24); gửi phiếu HD-0322.

| Bản đang phát hành | Đo lại 30/12/2026 | Hồ sơ |
| --- | --- | --- |
| tsutramon 26.12.2403 setup | 4: APEX, Cylance, Skyhigh, Trapmine | đã gửi 30/12 |
| tsucwico 26.11.1002 setup | 4: APEX, CrowdStrike, Trapmine, VBA32 | đã gửi 30/12 |
| tsucwico 26.11.1002 CLI | 3: Bkav, Google, Ikarus | đã gửi 30/12; Ikarus trả lời cùng ngày là báo nhầm và đã gỡ (chờ đo lại) |
| tsuswico 26.11.2201 setup | 2: APEX, Deep Instinct | đã gửi 30/12 |
| tsuguard 26.12.2701 setup | 2: Rising, Trapmine | Rising từ chối thư từ cả hai hộp Gmail (`550 5.7.1`), còn cờ sau đo lại thì gửi từ `security@tsudev.com` qua Resend; Trapmine đã gửi 30/12 |
| lotus-share 26.12.2502 | 2: Cylance, Deep Instinct | đã nộp 25/12 |
| app-la-ban beta.17 arm64 và armv7 | 0 (trước: Huorong) | xong |

Đã đọc kết quả của 58 tệp đang phát hành (30/12/2026): 6 tệp ở bảng trên còn cờ (tsutramon, tsucwico hai tệp, tsuswico, tsuguard, lotus-share), 40 tệp 0 cờ,
12 tệp **chưa từng quét**. Trong 40 tệp 0 cờ, một phần là số cũ từ 22/11, chưa phân tích lại hết.

Chưa từng quét: chu-chim-vo-canh, lat-manh-ghep, noi-hinh-giong-nhau, xin-chao-nui-cam (mỗi game 2 APK), tsumind-luyen-go-phim (bộ cài, `.zip`, AppImage),
tsutmylink bộ cài 26.12.2301. Mỗi repo quét bằng `virustotal.yml` dùng chung, theo phiếu HD-0322.

- **Ngày**: 30/12/2026
- **Ghi chú cho phiên gửi**:
