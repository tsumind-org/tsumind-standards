# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Hai kẽ hở nhỏ trong miễn trừ XD-0034 và `NAMING_OLD` rỗng (rà độc lập PR tsufiles #238)

- **Mã phiếu**: KN-0041
- **Từ**: tsumind-org/tsufiles (phiên tiếp CN2, 08/12/2026) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 23:35 08/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: thấp
- **AKB**: không

## 1. Bối cảnh

Rà độc lập (subagent opus, làn C) PR tsufiles #238 đồng bộ v13.64.0: ĐẠT, không Cao/Trung bình. Hai phát hiện Thấp nằm trong mã bộ quy ước,
repo con không sửa được.

## 2. Việc / đề xuất cụ thể

- [x] `scripts/gh-ra-quet.sh` (~dòng 131, miễn `BranchProtectionID` XD-0034): điều kiện RQ1 chỉ xét số người duyệt + `bypass_actors`. Nếu
      ruleset bị nới phần khác mà Scorecard cũng chấm trong `BranchProtectionID` (bỏ check bắt buộc, cho force-push/xoá nhánh), cảnh báo vẫn
      được miễn im lặng. Đề xuất: chỉ miễn khi ruleset còn đủ luật mẫu ADR-0011 (`deletion`, `non_fast_forward`, `pull_request`,
      `required_status_checks`), hoặc chỉ miễn khi nội dung cảnh báo chỉ gồm hai dòng "review count is 1" / "up-to-date branches".
- [x] `scripts/check-naming.sh` (~dòng 91): `NAMING_OLD=` rỗng tắt cả `naming-old.txt`. CI truyền một biến rỗng (vd. `vars.X` chưa đặt) ⇒
      cổng tên cũ tắt không báo. Đề xuất: in cảnh báo ra stderr khi `NAMING_OLD` rỗng mà có `naming-old.txt`.

## 3. Bằng chứng

- PR tsumind-org/tsufiles #238 (sync v13.64.0), báo cáo rà độc lập ghi ở PR.

## 4. Bài học rút ra

- Miễn trừ cổng theo "trạng thái tốt" phải kiểm ĐỦ trạng thái đó, không chỉ phần đang gây nhiễu.
- Cờ tắt cổng bằng giá trị rỗng nên để lại dấu vết (cảnh báo) - biến môi trường rỗng thường do cấu hình thiếu chứ không do chủ ý.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Sửa cả hai như mục 2 | Kín kẽ hơn | Thêm vài dòng script + test | tsufiles |
| B. Ghi nhận, không sửa | Không tốn công | Kẽ hở còn đó | - |

## 6. Tiêu chí xong

- Hai mục ở mục 2 được sửa hoặc ghi lý do không làm.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: Phương án A, bộ quy ước `13.66.0`: (1) `gh-ra-quet.sh` chỉ miễn `BranchProtectionID` khi ruleset còn đủ `deletion`, `non_fast_forward`, `pull_request` + check bắt buộc (ruleset hoặc branch protection cổ điển qua `repos/<r>/branches/<nhánh>`); thiếu luật ⇒ in tên luật và vẫn vi phạm; không đọc được luật ⇒ không miễn; test 50/50 (+7 ca, check cổ điển chỉ nhận `enforcement_level: everyone`, luật ruleset phải có >= 1 check), SECURITY_BASELINE v3.24.0. (2) `check-naming.sh` in CẢNH BÁO stderr khi `NAMING_OLD=` rỗng mà có `naming-old.txt`; NAMING_CONVENTION v1.9.1.
- **Ngày**: 09/12/2026
- **Ghi chú cho phiên gửi**: Đồng bộ `13.66.0` là đủ, không cần sửa gì ở tsufiles.
