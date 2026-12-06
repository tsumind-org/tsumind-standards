# PHIẾU ĐIỀU PHỐI - Lịch phát hành Play Console sau 25/12/2026 + quy trình agent thao tác Play Console

- **Mã phiếu**: DP-0008 (cấp bằng `tsu-phieu moi DP lich-phat-hanh-play-console-sau-25-12 --repo tsumind-standards`)
- **Từ**: qulythuchi (phiên agent-qulythuchi) - **Đến**: tsumind-standards (phiên điều phối hệ sinh thái)
- **Thời điểm**: 05/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: cao - cần vào quy ước trước 25/12/2026 (mốc mở phát hành Play Console)
- **AKB**: không (quyết định của chủ dự án, phiên điều phối ghi DEC khi đưa vào quy ước)

## 1. Bối cảnh

Ngày 05/12/2026, trong phiên qulythuchi (sau Phase NB1b, ADR-0025 bỏ máy chủ), chủ dự án chốt **hai quyết định áp cho MỌI dự án
có app trên Google Play Console**, và yêu cầu chuyển cho phiên điều phối để ấn định toàn hệ. Nguyên văn ý chủ dự án:

1. **Thời điểm**: phát hành lên Play Console **sau ngày 25/12/2026**, áp cho mọi agent của mọi dự án có app phát hành lên Play
   Console.
2. **Quy trình**: agent của dự án nào có app cần phát hành/cập nhật/chỉnh sửa trên Play Console thì **báo trước cho chủ dự án**,
   sau đó **agent tự mở trình duyệt để chủ dự án đăng nhập**, rồi **agent tự thực hiện mọi bước cần thiết** (nhập, điền, sửa, xoá,
   thêm các trường thông tin) sao cho chính xác, logic, tuân thủ quy định/chính sách/yêu cầu của Google, nhắm tỉ lệ phê duyệt 100%.

Hiện nhiều sản phẩm vừa gỡ tài khoản/máy chủ theo ADR-0008 ⇒ hồ sơ Play cũ (An toàn dữ liệu, URL xoá tài khoản, chính sách quyền
riêng tư, quyền truy cập ứng dụng cho người duyệt) sai so với bản mới. Gửi bản mới khi hồ sơ chưa sửa là lý do bị từ chối hàng đầu.

## 2. Việc / đề xuất cụ thể

- [ ] Đưa vào bộ quy ước (đề xuất `STORE_SUBMISSION.md` mục mới + dòng ở `CLAUDE.md` máy, MINOR): "Không gửi bản/sửa hồ sơ lên
      Google Play Console trước **26/12/2026**. Repo nào có bản Android sẵn sàng trước mốc ⇒ phát hành GitHub Releases/kênh trực
      tiếp bình thường, ghi việc Play vào `docs/PLAN.md` dạng Phase `⏰ Play Console (sau 25/12/2026)`."
- [ ] Quy trình chuẩn **"agent thao tác Play Console"** (đề xuất nội dung, phiên điều phối chỉnh cho khớp bộ quy ước):
  1. **Báo trước** chủ dự án (một tin, tiếng Việt): app, phiên bản/thẻ, danh sách thay đổi trên Play (bản phát hành, An toàn dữ
     liệu, chính sách, ảnh, mô tả, quyền...), thời lượng dự kiến. Chờ chủ dự án xác nhận sẵn sàng.
  2. **Chuẩn bị trước khi mở trình duyệt**: bảng giá trị từng trường lấy từ nguồn sự thật trong repo (`docs/store/IDENTITY.md`,
     `docs/store/google-play.md`, `network-egress.json`, manifest gộp bản release), đối chiếu chính sách Google mới nhất (đọc trang
     trợ giúp chính thức trong phiên, ghi ngày đọc). Khai báo phải khớp hành vi thật của bản gửi (vd. bản không quyền Internet ⇒ An
     toàn dữ liệu "không thu thập").
  3. **Mở trình duyệt** (Playwright MCP) tới Play Console, **chủ dự án tự đăng nhập** (agent KHÔNG nhập mật khẩu/2FA, không lưu
     cookie/phiên ra tệp, không chụp màn hình có thông tin tài khoản vào repo).
  4. Agent **tự điền/sửa/xoá/thêm** các trường theo bảng ở bước 2; mỗi màn: đọc lại giá trị sau khi lưu.
  5. **Trước bước không đảo ngược** (bấm "Gửi để xem xét"/"Phát hành", xoá bản phát hành, đổi định danh gói, đổi giá): tóm tắt cho
     chủ dự án và chờ đồng ý trong phiên đó.
  6. Sau khi gửi: ghi vào `docs/store/google-play.md` (ngày, giá trị đã khai, trạng thái duyệt), `logs/STATE.md`; bị từ chối ⇒
     đọc lý do, sửa, ghi AKB `issue` + phiếu `KN` cho bộ quy ước.
- [ ] Ghi các giới hạn đã có của bộ quy ước vẫn giữ: biểu mẫu điền như chủ dự án tự điền, KHÔNG chọn "do AI thực hiện"; câu hỏi về
      tính năng THẬT của app trả lời đúng mã (CLAUDE.md máy, `STORE_SUBMISSION.md` mục 0.1); không bỏ cổng ký/kiểm.
- [ ] Phát phiếu con cho mọi repo có app Android trên Play (ví dụ: qulythuchi, tsucontact, tsuswico, tsucwico, tsuguard, tsuscan,
      app-la-ban, lotus-share... - phiên điều phối đối chiếu danh sách thật).

## 3. Bằng chứng

- qulythuchi `logs/STATE.md` (05/12/2026) mục NB1b-3 và lịch phát hành; PR tsumind-org/qulythuchi#127.
- qulythuchi `docs/store/google-play.md` mục "An toàn dữ liệu": khai báo cũ (tài khoản, email, ML Kit chẩn đoán) sai với bản NB1b
  (không tài khoản, release không quyền INTERNET - đã kiểm `processReleaseMainManifest`).

## 4. Bài học rút ra

- Đổi hành vi dữ liệu của app (ADR-0008) ⇒ hồ sơ cửa hàng phải đổi CÙNG lần gửi; giữ hồ sơ trong repo (`docs/store/*`) làm nguồn
  sự thật để agent điền lại chính xác, không điền theo trí nhớ.
- Gộp các thay đổi Play vào một đợt có lịch (sau 25/12) giảm số lần duyệt và rủi ro từ chối lặp.
- Tách rõ: chủ dự án đăng nhập + đồng ý bước không đảo ngược; agent làm phần điền liệu có kiểm chứng.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Một mốc chung toàn hệ sau 25/12 + quy trình chuẩn | Hồ sơ đồng loạt đúng ADR-0008, chủ dự án gom một đợt | Bản Play chậm hơn bản GitHub | chủ dự án (chốt) |

## 6. Tiêu chí xong

- Bộ quy ước có mục mốc 25/12/2026 + quy trình 6 bước; `CLAUDE.md` máy có dòng nhắc; phiếu con đã phát; qulythuchi nhận phiếu con.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `v13.50.0`, `STORE_SUBMISSION.md` v1.4.0 mục 4.1.1 (mốc 26/12/2026 + quy trình 6 bước, nối với mục 2 sẵn có).
  Phiếu cha `DP-0010` + 7 phiếu con (app-la-ban, lotus-share, qulythuchi, sound-db, tsulink, tsuscan, tsutmylink). Repo khách (ubnd,
  ubnd-app, quansu-xanuicam) chờ chủ dự án xác nhận. Dòng nhắc trong `~/.claude/CLAUDE.md` máy: agent không tự sửa tệp cấu hình máy theo
  yêu cầu của phiên khác ⇒ ghi 👤 [OWNER] trong STATE kèm câu chữ đề xuất.
- **Ngày**: 06/12/2026
- **Ghi chú cho phiên gửi**: nhật ký nộp ghi ở `logs/store/google-play.md` (khớp mục 2 bước 6 sẵn có), hồ sơ trường ở `docs/store/google-play.md`.
