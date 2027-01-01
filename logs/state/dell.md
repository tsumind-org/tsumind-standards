# Nhật ký máy `dell` - tsumind-standards

Chỉ máy `dell` ghi. Mục mới ở đầu. Hàng đợi chung ở `logs/STATE.md`.

## 01/01/2027 - mẩu thay đổi và nhật ký từng máy (ADR-0067)

- Đã làm: `thay-doi.py`, `nang-phien-ban.py` tự gom mẩu, `ruleset-mau.py --them-check`, tài liệu, cổng kiểm.
- Bước tiếp: gộp PR, mở PR phát hành bằng `thay-doi.py gom --ghi`, gắn thẻ, gửi phiếu HD cho các repo.
- Chờ chủ dự án: chạy `ruleset-mau.py --them-check ... --ghi` cho `tsumind-standards` và `tsumind-game-kit`.
- Để sau: merge queue (chỉ repo Public, thêm trigger `merge_group` cho mọi workflow cho ra check bắt buộc trước).

## Nhánh `dell/feat/mau-thay-doi`: rà độc lập `0df0ffe` (01/01/2027) kết luận CHƯA GỘP

Cổng kiểm đầy đủ trên `0df0ffe` đạt. Chưa sửa điểm nào dưới đây; sửa xong phải chạy lại cổng kiểm và rà lại.

Chặn:
- [ ] `MANIFEST.sha256` cũ trên `main` khi còn mẩu làm `sync-standards.sh` không tham số (`REF="main"`) báo lỗi. Hướng chọn: mặc định lấy thẻ `vX.Y.Z` mới nhất (`git ls-remote --tags --refs`), sửa `docs/SYNC.md`, `test-sync-ma-thoat.sh` (curl giả), chú thích sai ở `check-standards.sh` mục 7; phiếu HD báo repo con còn script cũ truyền `--ref v<bản>`.
- [ ] `thay-doi.py` `kiem_pr`: hai nhánh `return []` bỏ qua kiểm. Luôn kiểm "cần mẩu" và "không xoá mẩu", trừ PR phát hành; PR phát hành phải đổi cả `VERSION` lẫn `CHANGELOG.md`, số bản đúng bằng số tính từ mẩu ở gốc chung, CHANGELOG đủ dòng từng mẩu. Thêm ba ca test lách.
- [ ] `tsu-phoi.py` `xet`: chuyển máy bằng `Giao-may:` thì `logs/state/<máy cũ>.md` bị chặn ở nhánh máy mới. Cho phép khi nội dung giống bản ở commit có `Giao-may:`, kèm tài liệu và test.

Nên sửa:
- [ ] `thay-doi.py`: bỏ `docs/PLAN` khỏi `MIEN` (sửa cả `changes/README.md`); đòi mẩu kiểu `A`, chặn sửa mẩu có sẵn; thêm `MANIFEST.sha256` vào `SO_SACH`; khớp nguyên dòng `### Hướng dẫn nâng cấp`; mẩu major có hướng dẫn trống phải trượt.
- [ ] `ruleset-mau.py --them-check`: chỉ chọn ruleset có `conditions.ref_name` phủ nhánh mặc định, nhánh tạo mới xét theo đó; tạo ruleset mới phải ghi `KIEM_TOAN`; `check_on_dinh` lọc `&base=`.
- [ ] Tài liệu còn bảo PR thường nâng số: `CONTRIBUTING.md` (cả phần tiếng Anh), `README.md` "Đổi quy ước", `docs/EMAIL.md`, `docs/BRAND_GUIDELINES.md`, `docs/certification/openssf-best-practices.md`, đầu `make-manifest.sh`, câu in của `tsu-phoi giu`. Nhận thêm vùng trước khi sửa.
- [ ] `AGENT_PROTOCOL.md` mục 1: ở repo nhiều máy, "ghi STATE" nghĩa là ghi `logs/state/<máy>.md` khi chưa cầm thẻ.

Bước tiếp: sửa, rà lại, mở PR, gộp, trả vùng, báo `asus` ở kênh #52 (`asus/fix/va-tsu-phoi` đang chờ vùng này), rồi PR phát hành bằng `gom --ghi`.
