# PHIẾU DP (cha) - Lịch Play Console sau 25/12/2026 + quy trình agent thao tác Play Console

- **Mã phiếu**: DP-0010
- **Loại**: DP - điều phối: quy ước mới cho nhiều repo (phiếu cha + phiếu con)
- **Từ**: tsumind-standards (phiên điều phối) - **Đến**: các repo có app Android trong bảng mục 2
- **Thời điểm**: 06/12/2026
- **Trạng thái**: MỞ (đóng khi mọi phiếu con có Kết quả)
- **Ưu tiên / hạn**: cao - mỗi repo ghi Phase `⏰` trước 25/12/2026
- **AKB**: không

## 1. Bối cảnh

Phiếu DP-0008 (qulythuchi, 05/12/2026): chủ dự án chốt (1) chỉ gửi/sửa trên Google Play Console **sau 25/12/2026**, (2) quy trình
agent báo trước, mở trình duyệt cho chủ dự án đăng nhập, rồi tự điền chính xác. Bộ quy ước `v13.50.0`: `STORE_SUBMISSION.md` v1.4.0
mục 4.1.1.

## 2. Phiếu con (quét 06/12/2026: repo TsuMIND có `AndroidManifest.xml`/`android/app/build.gradle*`)

| Repo | Phiếu |
| --- | --- |
| app-la-ban | `DP-0010.app-la-ban` |
| lotus-share | `DP-0010.lotus-share` |
| qulythuchi | `DP-0010.qulythuchi` |
| sound-db | `DP-0010.sound-db` |
| tsulink | `DP-0010.tsulink` |
| tsuscan | `DP-0010.tsuscan` |
| tsutmylink | `DP-0010.tsutmylink` |

Repo khách (`ubnd`, `ubnd-app`, `quansu-xanuicam`, tài khoản khác) chưa phát phiếu: chờ chủ dự án xác nhận mốc có áp cho app khách không.

## 3. Việc mỗi repo (nội dung phiếu con)

- [ ] Đồng bộ bộ quy ước `v13.50.0` (đã có thẻ).
- [ ] Không gửi bản/sửa hồ sơ Play Console trước 26/12/2026; bản Android sẵn sàng sớm ⇒ GitHub Releases/kênh trực tiếp.
- [ ] Thêm Phase `⏰ Play Console (sau 25/12/2026)` vào `docs/PLAN.md` theo `STORE_SUBMISSION.md` mục 4.1.1 (chưa có app trên Play
      thì ghi Phase cho lần nộp đầu, hoặc ghi "không phát hành Play" kèm lý do).
- [ ] Cập nhật `docs/store/google-play.md` khớp hành vi thật của bản sẽ gửi (ADR-0008: không tài khoản, An toàn dữ liệu, URL xoá tài
      khoản, chính sách quyền riêng tư, quyền truy cập cho người duyệt).
- [ ] Điền "Kết quả" phiếu con.

## 4. Bài học rút ra

- Đổi hành vi dữ liệu của app ⇒ hồ sơ cửa hàng đổi CÙNG lần gửi; hồ sơ trong repo là nguồn sự thật để điền lại chính xác.

## 5. Kết quả

- **Đã làm**:
  - tsulink (06/12): XONG - thư viện, không có app trên Play ⇒ Phase ghi "không áp dụng"; sync `v13.50.0` ở PR tsulink #59.
  - qulythuchi (06/12): XONG - Phase PC1 ⏰, `docs/store/google-play.md` theo khuôn mục 2 cho `com.tsumind.qulythuchi`, sync ở PR #142.
  - tsutmylink (06/12): XONG - PR #35 (`c992282`), Phase ⏰ cho lần nộp đầu, `docs/store/google-play.md` mới, gỡ `READ_EXTERNAL_STORAGE`
    do camerax tự gộp. Chốt ngày gửi: log định danh khi app tải bản kê từ `tsumind.com` (sẽ phiếu hỏi phiên tsumind), ca HEAD tới địa chỉ người dùng nhập.
  - tsuscan (06/12): đã nhận, làm cùng HD-0048 sau khi gộp PR #29.
- **Ngày**:
