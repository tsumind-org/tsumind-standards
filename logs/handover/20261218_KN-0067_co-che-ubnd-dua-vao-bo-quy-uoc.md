# PHIẾU KN-0067 - Cơ chế của bộ quy tắc UBND nên đưa vào bộ quy ước TsuMIND

- **Mã phiếu**: KN-0067
- **Loại**: KN
- **Từ**: phiên điều phối bộ quy ước (rà repo `xanuicam/ubnd`, chỉ đọc) - **Đến**: bộ quy ước (việc tồn đọng)
- **Thời điểm**: 23:50 18/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Căn cứ**: chủ dự án 18/12/2026: cơ chế tốt của UBND áp ngược cho TsuMIND (ADR-0041 mục 2 điểm 9). Chiều xuôi: `ubnd` phiếu `KN-0066`.

## 1. Ứng viên (đo 18/12/2026, `~/projects/ubnd`, 105 script)

| # | Cơ chế UBND | Giá trị cho TsuMIND | Ưu tiên |
| --- | --- | --- | --- |
| 1 | `agents.sh dp` - điều phối **nhiều máy** qua bảng chung trên GitHub: `dp bat-dau` (fetch, kéo `main`, in pha đang nhận), `dp nhan <pha> --lan` từ chối vùng tệp máy khác đang giữ | Máy chính + laptop LM nay cùng phát triển (TsuLich chuyển từ LM về 18/12); `logs/LOCKS.md` chỉ chống giẫm trong một máy | Cao |
| 2 | `dp so-migration` - cấp số migration nguyên tử | Cùng ý tưởng `tsu-phieu` (ADR-0017), mở rộng cho migration CSDL | Trung bình |
| 3 | `brief` - bảng "Lưu ý đang hiệu lực" giới hạn 6 dòng x 300 ký tự + `find` quét cả lưu trữ | Tiết kiệm token đầu phiên hơn đọc cả `STATE.md` dài | Cao |
| 4 | `sbom-osv.mjs` - sinh SBOM rồi quét OSV | Bổ sung Dependabot bằng quét toàn bộ cây phụ thuộc, hợp với mức tối thiểu bảo mật ADR-0041 | Cao |
| 5 | `quet-lich-su-bi-mat.mjs` + `lich-su-bi-mat-da-biet.json` | Quét bí mật cả lịch sử git, có danh sách đã biết để không báo lại | Trung bình (đã có gitleaks) |
| 6 | `check-lockfile-libc.mjs`, `check-peer-deps.mjs` | Bắt lockfile khoá nhị phân theo nền tảng (glibc/musl) và peer lệch - lỗi hay gặp khi đổi máy/CI | Trung bình |
| 7 | `verify-pages-deploy.mjs` + bài học "200/uptime không chứng minh phiên bản" | Kiểm deploy theo hành vi mới/cũ, không theo mã trạng thái | Cao cho repo website |
| 8 | `with-test-db-lock.sh` | Khoá CSDL test khi nhiều agent chạy test song song | Thấp (ít repo có CSDL) |
| 9 | `check-source-encoding`, `fix-mojibake.js` | Bắt lỗi mã hoá tiếng Việt | Trung bình |
| 10 | `backup-postgres.sh` (pg_dump + nhắc bản sao ngoài máy) | Khuôn cho sao lưu CSDL cục bộ mà sao lưu LM theo tệp không phủ | Trung bình |

## 2. Việc tiếp theo

- Mỗi ứng viên Cao: một Phase riêng trong `docs/PLAN.md` của bộ quy ước, có thử trên 1 repo trước (ADR-0041 mục 2 điểm 5).
- Chép cơ chế thì ghi nguồn (`xanuicam/ubnd` + đường dẫn) và viết lại theo khuôn bộ quy ước, không chép nguyên mã có định danh UBND.

## 3. Kết quả xử lý

- 19/12/2026 (BG-0024 việc 6): 4 ứng viên Cao thành Phase `UB1` (điều phối nhiều máy), `UB2` (bảng lưu ý ngắn), `UB3` (SBOM + OSV),
  `UB4` (kiểm deploy theo hành vi) trong `docs/PLAN.md`, mỗi Phase thử trên 1 repo trước. Ứng viên Trung bình/Thấp chưa lập Phase - xét lại khi
  xong UB1-UB4. Phiếu giữ MỞ tới khi UB1-UB4 xong.

## Bài học rút ra

- Bộ quy tắc của dự án khách đã tự phát triển nhiều cổng tốt mà bộ quy ước chung chưa có; nên rà chéo định kỳ (mỗi quý) thay vì chỉ đẩy một chiều.

**Kết quả 23/12/2026**: ứng viên Cao đã thành Phase UB1-UB4 trong `docs/PLAN.md`; theo dõi ở đó.
