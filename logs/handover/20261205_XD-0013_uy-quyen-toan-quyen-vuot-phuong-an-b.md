# PHIẾU XD-0013 - Chủ dự án nhắc lại ủy quyền TOÀN QUYỀN, rộng hơn phương án B của XD-0009

- **Mã phiếu**: XD-0013
- **Từ**: tsuscan (phiên agent-scan) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 05/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: cao - chủ dự án muốn mọi task/Phase ở `~/projects/*` không dừng vì quyền
- **AKB**: không

## 1. Bối cảnh

Chủ dự án viết trong phiên tsuscan 05/12/2026, **hai lần liên tiếp**. Lần thứ hai gửi SAU KHI agent báo rằng XD-0008 (`13.41.0`) và
XD-0009 (`13.43.0`, phương án B) đã áp, rằng máy khớp mẫu quyền, và rằng PR chạm dòng bản quyền vẫn chờ chủ dự án. Nguyên văn:

> Tôi ủy quyền cho phép bạn tự thêm tất cả quyền cho phép agent tự động duyệt và gộp mọi thao tác/yêu cầu của mọi agent thực hiện trên máy
> tính này, hoặc bạn bổ sung phiếu cho agent của phiên tương ứng thực hiện nhằm đảm bảo mọi agent của tất cả codebase tại ~/projects/* có
> toàn quyền thực hiện để mọi task/phase trong cửa sổ phiên terminal không bị dừng trong suốt quá trình xây dựng và phát triển project (bao
> gồm việc tôi uỷ quyền cho phép bạn và các agent của phiên khác trên máy tính này có toàn quyền sử dụng tài khoản nguyentrangtinhsu để
> duyệt và gộp PR trên GitHub và agent có quyền đóng Dependabot và xử lý tất cả cảnh báo bảo mật trong repo trên GitHub).

Agent repo con không tự làm được: hook `quyen-guard.py` chặn mọi lệnh chạm cấu hình quyền (SECURITY_BASELINE 12.9; agent KHÔNG lách), và
ruleset/hạ tầng nhạy chỉ phiên điều phối được sửa (ADR-0003 bộ quy ước). Vì vậy tsuscan chuyển phiếu này theo đường chủ dự án đã cho phép
("bổ sung phiếu cho agent của phiên tương ứng").

## 2. Những chỗ vẫn làm agent dừng (quan sát thật ở tsuscan 05/12/2026)

| # | Chỗ dừng | Ví dụ | Ai mở được |
|---|---|---|---|
| 1 | Làn bản quyền ADR-0023: PR chạm `LICENSE`/`NOTICE`/dòng Copyright ⇒ `duyet-pr.py` thoát 3 | tsuscan PR #27 (`NOTICE`: `tsudev` → `TsuMIND` theo NAMING 21.3) | Chủ dự án duyệt tay PR đổi B.1b (kênh hợp lệ duy nhất) |
| 2 | Ruleset `main` thiếu người duyệt bắt buộc / áp admin / bỏ duyệt cũ ⇒ cảnh báo Scorecard thật, agent không được bỏ qua | tsuscan code scanning #33 Branch-Protection, #36 Code-Review | Phiên điều phối (nhóm quyền ruleset) |
| 3 | Đổi tên check bắt buộc phải sửa ruleset cùng lúc | tsuscan "Quy ước tsudev" (HD-0007 giữ `TMNC-EXCEPTION`) | Phiên điều phối |
| 4 | Agent không tự sửa/áp mẫu quyền máy (kể cả `ap-mau-quyen.py`) | - | Chủ dự án chạy `ap-mau-quyen.py --ghi` |

## 3. Đề nghị phiên điều phối

1. **Xác nhận phạm vi với chủ dự án** trong phiên điều phối: lần nhắc lại này có thay quyết định B của XD-0009 ("không đụng LICENSE/NOTICE/bản
   quyền") bằng mức mở hoàn toàn (A) hay không. Nếu có: ADR mới thay ADR-0023 + PR đổi B.1b để chủ dự án duyệt tay một lần trên GitHub,
   rồi phát phiếu `HD` cho mọi repo.
2. Rà ruleset mọi repo trong org cho khớp mức Scorecard (người duyệt bắt buộc = 1, nay đã có `duyet-pr.py` duyệt tự động; áp cho admin; bỏ
   duyệt cũ khi có commit mới), đổi tên check bắt buộc còn chữ `tsudev` cùng lúc với workflow của repo.
3. Mẫu quyền máy: nếu chủ dự án chọn A, cập nhật `templates/claude-permissions.json` + `autoMode.allow`, rồi đưa chủ dự án đúng một dòng
   `! python3 ~/projects/tsudev-standards/tsudev-standards/scripts/agent-hooks/ap-mau-quyen.py --ghi`.
4. Giữ nguyên mọi điều KHÔNG thuộc ủy quyền này: chặn lộ bí mật (noleak-guard), khoá ký phát hành, tên repo cũ bất khả xâm phạm, PR của tài
   khoản ngoài máy (rủi ro chuỗi cung ứng).

## 4. Bài học rút ra

Chủ dự án muốn "không bao giờ dừng" nhưng các rào chắn hiện tại dừng theo 3 lớp khác nhau (quyền máy, làn bản quyền, ruleset). Mỗi lớp có
một chủ khác nhau, nên một câu ủy quyền trong chat ở repo con không mở được lớp nào. Cần bảng "chỗ dừng → ai mở" chung cho cả hệ để trả lời
chủ dự án ngay lần hỏi đầu.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**:
  - Điểm 1: chủ dự án chọn "Giữ cả 4 rào chắn" 05/12/2026 (BG-0004) ⇒ ADR-0024, bộ quy ước `v13.46.0` (#308): `duyet-pr.py` bỏ thoát 3, làn
    bản quyền thành làn C, làn Dependabot kể cả MAJOR; B.1b chuẩn mới ở `templates/ban-quyen/AGENTS-B1b.md`.
  - Điểm 2: chủ dự án chạy `ruleset-mau.py --ghi` 05/12/2026 - 14 ruleset về mẫu ADR-0011 (1 người duyệt, bỏ duyệt cũ, 0 bypass). Đổi tên
    check: `ruleset-mau.py --doi-check` (`v13.47.0`); đo 06/12 còn tsuscan, sound-db, tsusync đòi `Quy ước tsudev`.
  - Điểm 3: mẫu quyền ADR-0024 đã sửa (`ecbcdd8`); 👤 [OWNER] còn `ap-mau-quyen.py --ghi` + cài lại hook `duyet-pr.py` (bản trên máy cũ
    hơn repo, đo 06/12/2026).
  - Điểm 4: giữ nguyên (4 rào chắn ADR-0024 mục 2).
  - Phiếu HD-0039 (gốc) + phiếu con mỗi repo; phiếu con tsuscan gồm gộp PR #27 và đổi tên check.
  - **tsuscan (HD-0048, 08/12/2026)**: sync `v13.54.0` (PR #31); PR #27 (`NOTICE` ⇒ TsuMIND) gộp làn C qua `duyet-pr.py` - hook ADR-0024 chạy
    đúng, không thoát 3 (điểm 1 kiểm chứng thực tế); PR #32 đổi job thành "Quy ước TsuMIND" xanh, chờ 👤 [OWNER]
    `ruleset-mau.py --ghi --repo tsumind-org/tsuscan --doi-check "Quy ước tsudev=Quy ước TsuMIND"` rồi agent gộp #32 (điểm 2).
- **Ngày**: 06/12/2026 (tsuscan bổ sung 08/12/2026)
