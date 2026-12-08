# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - `gh-ra-quet.sh --cong` đếm mãi Scorecard Branch-Protection khi ruleset đã đúng ADR-0011

- **Mã phiếu**: XD-0034
- **Từ**: tsumind-org/tsufiles (phiên tiếp CN2, 08/12/2026) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 22:30 08/12/2026
- **Trạng thái**: ĐÓNG 08/12/2026 (bộ quy ước `13.63.0`)
- **Ưu tiên / hạn**: vừa - không chặn phát hành, nhưng hook `[RQ-dinh-ky]` nhắc mãi ở mọi repo
- **AKB**: không

## 1. Bối cảnh

Lần rà sâu đầu tiên theo HD-0061 (`gh-ra-quet.sh --sau --cong --ghi-nhat-ky`, bộ quy ước v13.62.0) ở tsufiles báo 2 vi phạm. Một là
workflow đỏ thật (đã sửa trong PR của repo). Hai là cảnh báo Scorecard `BranchProtectionID` (cao, mở từ 14/11/2026), nay điểm 5 với đúng
hai dòng còn lại:

```
Warn: required approving review count is 1 on branch 'main'
Warn: 'up-to-date branches' is disabled on branch 'main'
```

Ruleset `main-protection` của repo đã đúng mẫu ADR-0011 (1 người duyệt, `bypass_actors = 0` - chính `gh-ra-quet.sh` xác nhận). Hai dòng
trên là trần của thiết kế ADR-0011: muốn hết phải 2 người duyệt (hệ chỉ có một chủ dự án + một tài khoản duyệt) và bật
`strict_required_status_checks_policy`. Ruleset thuộc nhóm DỪNG (ADR-0014 2.3 điểm 4) nên repo con không tự đổi được; THREAT_MODEL 6.1
của tsufiles cấm dismiss Code-Review/Branch-Protection. Kết quả: `--cong` đếm 1 vi phạm ở MỌI lần rà, dòng `logs/RA_QUET.md` không bao giờ
về 0, hook nhắc mãi - nhiễu che vi phạm thật.

## 2. Việc / đề xuất cụ thể

- [ ] Phiên điều phối chọn một phương án ở mục 5 và ghi vào ADR-0011 hoặc `SECURITY_BASELINE.md` 4.5.1.
- [ ] Nếu chọn A: `gh-ra-quet.sh` không tính `BranchProtectionID` là vi phạm `--cong` khi ruleset nhánh mặc định đạt RQ1 (đã đọc được số
      người duyệt + `bypass_actors`), vẫn in dòng "chỉ báo".

## 3. Bằng chứng

- `logs/RA_QUET.md` của tsufiles, dòng 22:12 08/12/2026: `wf=1 cs=1 ...`.
- Cảnh báo `tsumind-org/tsufiles` code scanning #13, `.github/workflows/scorecard.yml`.
- Ruleset 26937532 `main-protection`: `deletion non_fast_forward pull_request required_status_checks`, 1 người duyệt, bypass 0.

## 4. Bài học rút ra

- Cổng tự động nên phân biệt "vi phạm sửa được ở repo" với "trần do quyết định toàn hệ": cái sau đếm như vi phạm thì cổng mất tín hiệu.
- Bật cổng mới (`--cong` cho code scanning) nên chạy thử trên vài repo trước để lọc cảnh báo cố hữu.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. `gh-ra-quet.sh` bỏ `BranchProtectionID`/`CodeReviewID` khỏi vi phạm khi ruleset đạt RQ1 | Một chỗ sửa cho cả hệ, cổng về 0 khi repo đúng chuẩn | Script phải đọc được ruleset (đã có) | tsufiles (đề xuất) |
| B. Cho dismiss "won't fix" kèm dòng THREAT_MODEL khi ruleset đạt RQ1 | Không sửa script | Cảnh báo mở lại khi Scorecard chạy, mỗi repo tự làm; trái quy định hiện tại | - |
| C. Bật `strict` (up-to-date) ở mẫu ruleset | Điểm Scorecard lên | Vẫn còn dòng "1 người duyệt"; mỗi PR phải cập nhật nhánh trước gộp, chậm khi nhiều PR | - |

## 6. Tiêu chí xong

- Repo có ruleset đúng ADR-0011 chạy `gh-ra-quet.sh --sau --cong` không còn vi phạm vì `BranchProtectionID`, hoặc có quyết định ghi rõ
  repo con phải làm gì.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: Chọn phương án A (thu hẹp): `gh-ra-quet.sh` không tính Scorecard `BranchProtectionID` là vi phạm `--cong` khi ruleset nhánh mặc định đạt RQ1 (>= 1 người duyệt, `bypass_actors` đọc được và = 0), in dòng "chỉ báo (XD-0034)". KHÔNG miễn `CodeReviewID` (đo lịch sử commit thật - vi phạm sửa được) và không miễn công cụ khác cùng mã luật. `SECURITY_BASELINE.md` v3.23.0 mục 4.5 điểm 4; vẫn cấm dismiss. Test 43/43.
- **Ngày**: 08/12/2026
- **Ghi chú cho phiên gửi**: nâng `.standards` lên 13.63.0 rồi chạy lại `gh-ra-quet.sh --sau --cong --ghi-nhat-ky`; giữ nguyên cảnh báo #13 (không dismiss).
