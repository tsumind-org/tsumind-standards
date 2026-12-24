# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Mọi repo tự rà và hoàn thiện cấu hình phát hành, chủ dự án không phải bấm tay

- **Mã phiếu**: HD-0256
- **Từ**: tsuguard (phiên "Tiến độ PLAN.md và STATE.md") - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 10:48 24/12/2026
- **Trạng thái**: XONG phần bộ quy ước (`v13.139.0`); còn `VT_API_KEY` dùng chung
- **Ưu tiên / hạn**: cao
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu trực tiếp trong phiên tsuguard ngày 24/12/2026: đưa vào bộ quy ước việc **bắt buộc** agent của từng dự án rà và hoàn thiện
cấu hình phát hành, để chủ dự án không phải thao tác thủ công. Cùng tin đó, chủ dự án ủy quyền agent dùng token sẵn có trên máy để tự tạo và
điền cấu hình trên GitHub, thiếu quyền hay token thì chủ dự án cấp.

Tsuguard đã viết xong `release.yml` nhưng dừng ở cấu hình GitHub: chủ dự án phải tự dò từng ô trong Settings. Liên quan: HD-0255 (tự duyệt, gộp, deploy).

## 2. Việc / đề xuất cụ thể

- [ ] **Quy tắc MUST**: repo có sản phẩm cài được thì agent của repo chạy bộ kiểm dưới đây TRƯỚC khi báo "sẵn sàng phát hành" và khi đồng bộ bản
      quy ước mới; chỗ trượt thì tự sửa phần được phép, phần còn lại gom thành MỘT danh sách cho chủ dự án (không hỏi rải rác)
- [ ] **Script chỉ đọc** `kiem-cau-hinh-phat-hanh.py [owner/repo]`, gọi từ `gh-ra-quet.sh`, kiểm:
  1. Environment ký: có người duyệt, `can_admins_bypass=false`, chỉ nhận thẻ `v*`, tên theo NAMING_CONVENTION
  2. Ruleset `release-tags` (chặn sửa, xoá, đẩy ép `v*`, không ai vượt) và `release-tags-admin-only` (chỉ quản trị tạo thẻ)
  3. Đủ TÊN secret mà workflow phát hành tham chiếu, đúng cấp Environment hay repo; không bao giờ đọc giá trị
  4. Khoá công khai đã ghim trong mã khớp tệp JWKS của repo; danh sách rỗng thì báo "chưa có khoá"
  5. Workflow phát hành: action ghim SHA, chứng thực bản dựng, `SHA256SUMS`, Release nháp, quét VirusTotal
- [ ] **Công cụ ghi có khuôn cứng** (như `dat-versions-env.sh`): tạo hai ruleset thẻ và Environment ký theo đúng khuôn, chỉ TẠO MỚI hoặc SIẾT, từ chối
      nới, sửa hay xoá cái đang có, từ chối ruleset nhánh `main`, ghi nhật ký. Hook cho qua đúng công cụ này; `gh api` ghi ruleset trần vẫn chặn
- [ ] **ADR** ghi thay đổi quyền này: hiện ADR-0014 mục 2.3 điểm 4 và ADR-0022 ("sửa Environment" không thuộc ủy quyền) đang cấm, nên phải sửa
      bằng văn bản và để chủ dự án duyệt đúng câu chữ
- [ ] **VT_API_KEY dùng chung**: chủ dự án cất một lần vào kho `tsu-kv`, công cụ nạp sang repo mới qua stdin, không phải dán tay từng repo
- [ ] **Khoá ký**: xem mục 5, cần chủ dự án chọn. Phiếu này KHÔNG tự nới luật khoá ký

## 3. Bằng chứng

- Tsuguard 24/12/2026: chủ dự án tạo tay Environment `release`; agent gọi API tạo ruleset thẻ `release-tags` thì bị hook chặn, nguyên văn:

```
[Quyền agent] `gh api` ghi ruleset/bảo vệ nhánh/quyền người dùng - chờ chủ dự án (ADR-0014 2.3 điểm 4).
```

- Xem ba repo cùng ngày thấy ba kiểu khác nhau: `tsucwico` có đủ hai ruleset thẻ đúng tên; `lotus-share` có nhưng dùng tên cũ ("Tag phát hành bất biến");
  `tsufiles` chỉ thấy `main-protection`, không thấy ruleset thẻ nào ở cấp repo, trong khi Environment `versions` đòi có (APP_INTEGRITY 2.1.3).
- `VT_API_KEY` có ở cấp repo của tsufiles, tsucwico, lotus-share, tsutramon, tsucontact, tsuswico; tsuguard thiếu.

## 4. Bài học rút ra

- Cấu hình phát hành nằm ngoài mã nên CI và rà PR không thấy; chỉ lộ ra lúc sắp phát hành. Phải có script đọc trạng thái thật trên GitHub.
- Ủy quyền trong chat không mở được hook. Muốn agent tự làm thì cần công cụ hẹp được hook cho phép, không cần nới luật chung.

## 5. Phương án và lý do (khoá ký updater)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Giữ như nay: chủ dự án tạo khoá trên thiết bị sạch, mỗi sản phẩm một lần | Agent và máy agent không bao giờ chạm khoá; máy nhiễm mã độc không ký được bản cập nhật giả | Chủ dự án vẫn thao tác một lần mỗi sản phẩm | tsuguard đề xuất, kèm một script cho chủ dự án chạy: sinh khoá, nạp secret, sao lưu mã hoá, chỉ in khoá công khai |
| B. Agent sinh khoá trên máy agent | Không thao tác tay | Máy từng nhiễm Infatica; lộ khoá là ký được bản cập nhật giả cho mọi người dùng, xoay khoá rất khó | Không đề xuất |

## 6. Tiêu chí xong

- Chạy script kiểm trên mọi repo có sản phẩm cài được, có bảng ĐẠT/TRƯỢT; repo mới đi từ "chưa có gì" tới "chỉ còn khoá ký" không cần chủ dự án mở Settings.
- Test của hook: công cụ mới được qua, `gh api` ghi ruleset trần vẫn bị chặn.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: ADR-0050, `cau-hinh-phat-hanh.py`, `tao-khoa-cap-nhat.sh`, test. Khoá ký: phương án A.
- **Ngày**: 24/12/2026
- **Ghi chú cho phiên gửi**: tsuguard ĐẠT cả bốn mục. Chưa gọi từ `gh-ra-quet.sh`, chưa kiểm JWKS, ghim SHA và chứng thực bản dựng (mục 2 điểm 4, 5): cổng `check-app-integrity`, `check-action-pins` đã lo một phần.
