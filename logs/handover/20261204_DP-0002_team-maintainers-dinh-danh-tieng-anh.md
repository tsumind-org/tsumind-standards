# PHIẾU ĐIỀU PHỐI - Định danh kỹ thuật tiếng Anh, team `maintainers` (Phase TEN1)

- **Mã phiếu**: DP-0002
- **Từ**: tsumind-standards (phiên điều phối, Phase TEN1, hàng đợi Q6) - **Đến**: 7 repo `tsumind-org` (phiếu con `DP-0002.<repo>`)
- **Thời điểm**: 04/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa - sync `13.20.0` trong 7 ngày (11/12/2026)
- **AKB**: không

## 1. Bối cảnh

Phiếu `20261202-TEN1` (tsutmylink, yêu cầu chủ dự án): tên kỹ thuật chuyên nghiệp, thay `chu-so-huu`. Bộ quy ước `13.20.0`:
`NAMING_CONVENTION.md` mục 20, cổng 5c + cổng bản quyền + hàng đợi phê duyệt nhận cả hai tên team.

## 2. Đo 04/12/2026

- Team `chu-so-huu` (id 20671609): 1 thành viên `nguyentrangtinhsu`, quyền `write` trên 12 repo (tsumind, tsuswico, tsucwico, tsucontact,
  tsumind-standards, tsutramon, tsufiles, lotus-share, scoop-bucket, homebrew-tap, linux-packages, .github).
- CODEOWNERS trỏ team: tsumind-standards, tsufiles, tsumind, lotus-share, tsutramon (`codeowners/errors` = 0 cả 5). Code owner review bắt
  buộc: tsufiles, tsumind.
- Không ruleset nào bypass bằng team (bypass chỉ `RepositoryRole:5`/`DeployKey`) ⇒ đổi team không đụng ruleset.
- Chọn **tạo team mới** thay đổi slug: đổi slug làm CODEOWNERS trỏ tên cũ thành `Unknown owner` ngay, không chờ được repo con.
- Ruleset tên tiếng Việt: mọi repo trên (`Bảo vệ main`, `Bao ve main - bat buoc PR`, `Tag phát hành ...`).

## 3. Việc của chủ dự án (hook `quyen-guard` chặn agent ghi team/quyền - ADR-0014 2.3 điểm 4)

Tạo team `maintainers`, thêm người duyệt, gỡ tài khoản agent (API tự thêm người tạo làm maintainer của team), cấp `push` như team cũ:
xem dòng `!` trong STATE 04/12/2026 (TEN1).

## 4. Theo dõi

| Repo | CODEOWNERS | ban-quyen.json | Ruleset đổi tên | Kết quả |
| --- | --- | --- | --- | --- |
| tsumind-standards | XONG (#250 gộp 04/12) | - | ⇒ `main-protection` (chủ dự án chạy 04/12) | team `maintainers` đã tạo 04/12/2026 |
| tsufiles | cần | - | cần | |
| tsumind | XONG (#486 `12ed629`, `codeowners/errors`=0 trên main) | sync 13.20.0 + HD9R ở #485 `1a5eb1e` | ruleset 27323681 ⇒ `main-protection` (luật không đổi) | HOÀN THÀNH 04/12 (PR ghi phiếu #487) |
| lotus-share | cần | - | cần (3) | |
| tsutramon | cần | - | cần (3) | |
| tsuswico | - | - | cần | |
| tsucwico | - | - | cần | |
| tsucontact | - | - | cần | |

Gỡ team `chu-so-huu` + bỏ tên chuyển tiếp khỏi cổng khi cả bảng xong (bản MINOR kế).

## 5. Bài học rút ra

- Đổi tên định danh dùng chung: tạo mới trước, cổng nhận cả hai tên, gỡ cũ sau cùng.
- Tạo team bằng API tự thêm người tạo làm maintainer - team người duyệt phải gỡ tài khoản agent ra ngay.

Đo 31/12/2026: CODEOWNERS của tsumind-standards, tsumind, tsufiles, tsutramon đã dùng `maintainers`; `lotus-share` còn team cũ, nên chưa gỡ được team cũ.
