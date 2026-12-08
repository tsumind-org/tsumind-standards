# PHIẾU KN-0035 - Ba điểm rút ra khi tsufiles sync v13.54.0 + áp HD-0009/HD-0046

- **Mã phiếu**: KN-0035
- **Loại**: KN - kinh nghiệm/bẫy dùng lại được
- **Từ**: tsufiles (phiên tsufiles-8f) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 08/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên**: thường

## 1. Mẫu quyền: `git push --force-with-lease origin *` không bị `deny` chặn với `origin main`

Subagent opus rà độc lập PR tsufiles#226 (sync v13.54.0) thấy: `templates/claude-permissions.json` có `allow`
`git push --force-with-lease origin *`, nhưng `deny` không có dòng tương ứng cho `--force-with-lease origin main` (và `master`,
nhánh mặc định khác). Ruleset phía máy chủ vẫn chặn, nhưng theo phòng thủ nhiều lớp (ADR-0024 rào 3) nên thêm `deny`:
`Bash(git push --force-with-lease origin main*)`, `Bash(git push -f origin main*)`, `Bash(git push --force origin main*)`
và `+main` (refspec `git push origin +main`).

## 2. `NAMING_CONVENTION.md` 21.3 nhắc `NAMING_OLD='Filee'`, nhưng `scripts/check-naming.sh` v13.54.0 chưa đọc biến này

Phiếu HD-0009 lấy `NAMING_OLD='Filee' NAMING_STRICT=1 .standards/scripts/check-naming.sh` làm tiêu chí nghiệm thu. Ở v13.54.0, lệnh
này luôn đạt vì `NAMING_OLD` bị bỏ qua (`grep -n NAMING_OLD check-naming.sh` không có kết quả) ⇒ nghiệm thu giả. Đề nghị: cài
`NAMING_OLD` (mẫu `(?i:\b<tên>\b)`, nhiều tên ngăn `|`, bỏ `LICENSE*`/`NOTICE*`/`THIRD-PARTY-NOTICES*` + dòng `Copyright` như mô tả)
hoặc sửa câu ở mục 21.3 cho tới khi có.

## 3. Công cụ sửa hàng loạt phải từ chối cờ lạ

`tools/xoa-ten-cu.py` của tsufiles chỉ dò `--kiem`; gọi `--help` rơi vào chế độ SỬA và đổi câu "dự án gốc Filee" thành "dự án gốc
TsuFiles" (sai sự thật + rủi ro pháp lý). Phát hiện bằng `git diff` trước commit, đã sửa (tsufiles#228: cờ lạ thoát 2, cả
`doi-ten-tsufiles.py` vốn còn `git mv` toàn repo). Đề nghị thêm vào `TESTING_QUALITY.md`/`NAMING_CONVENTION.md`: script đổi tên/sửa
hàng loạt `MUST` mặc định chỉ kiểm (dry-run), sửa thật cần cờ rõ (`--ghi`), cờ không biết ⇒ thoát khác 0; và câu nhắc tới dự án gốc
nên kèm `<chủ>/<repo>` (công cụ đổi tên bỏ qua dòng có tên tác giả gốc).

## 4. Bài học rút ra

- Tiêu chí nghiệm thu dựa trên cổng phải kiểm cổng THẬT bắt được lỗi (thử thêm một dòng sai, cổng phải đỏ) trước khi tin "đạt".
- Không chạy `--help` lên công cụ chưa đọc mã: đọc docstring bằng `sed -n 1,30p` trước.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
