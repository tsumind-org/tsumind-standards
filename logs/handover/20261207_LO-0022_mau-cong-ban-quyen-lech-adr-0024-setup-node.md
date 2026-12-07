# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Mẫu cổng bản quyền: câu chữ lệch ADR-0024 + setup-node cũ hơn Dependabot

- **Mã phiếu**: LO-0022
- **Từ**: scoop-bucket (phiên `scoop-bucket-42`) - **Đến**: tsumind-standards
- **Thời điểm**: 22:40 07/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: thấp
- **AKB**: không

## 1. Bối cảnh

scoop-bucket nâng cổng bản quyền theo `templates/ban-quyen/` (v13.51.0) ở PR #60 (gộp làn C). Rà độc lập opus và Dependabot phát hiện hai
điểm lệch ở chính bản mẫu.

## 2. Việc / đề xuất cụ thể

- [x] `templates/ban-quyen/bao-ve-ban-quyen.mjs`: chú thích đầu tệp và câu báo KHÔNG ĐẠT vẫn nói làn bản quyền "không bao giờ cho qua
      giấy phép, dòng bản quyền, chính cổng, kênh ủng hộ" và "thoát 3 ⇒ hàng đợi", trái ADR-0024 (các PR đó đi làn C). Sửa câu chữ cho khớp
      `AGENTS-B1b.md`.
- [x] `templates/ban-quyen/bao-ve-ban-quyen{,-tu-kiem}.yml` ghim `actions/setup-node` v7.1.0 (`949feb2…`); Dependabot các repo con mở PR
      lên v7.2.0 (`8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce`, đã đối chiếu thẻ). Gộp PR Dependabot làm cổng 5d `check-standards.sh` báo
      "lệch bản chuẩn". Đề xuất: nâng mẫu lên v7.2.0, và cho 5d bỏ qua khác biệt chỉ ở SHA/phiên bản dòng `uses:` (hoặc chuẩn hoá trước khi so).

## 3. Bằng chứng

- tsumind-org/scoop-bucket PR #60 (cổng bản chuẩn), PR #58 (Dependabot setup-node 7.1.0 → 7.2.0).

## 4. Bài học rút ra

- Bản mẫu ghim SHA action mà cổng so nguyên văn sẽ đánh nhau với Dependabot: cổng so mẫu nên chuẩn hoá dòng `uses:` hoặc mẫu phải được
  Dependabot của chính bộ quy ước nâng kịp.

## 6. Tiêu chí xong

- Mẫu nâng setup-node + sửa câu chữ; 5d không báo lệch chỉ vì Dependabot nâng action.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.53.1` - câu chữ `bao-ve-ban-quyen.mjs` + `ban-quyen.example.json` theo ADR-0024 (làn C, không còn thoát 3);
  `setup-node` v7.2.0 (`8fccf151...`, đối chiếu thẻ) ở mẫu bản quyền, `lien-tuc-khoa`, CI trung tâm; cổng 5d chuẩn hoá dòng `uses:` (chỉ ghim
  `@ref # phiên bản`, giữ tên action) trước khi so tệp `.yml` - khác ghim in GHI CHÚ, không còn LƯU Ý lệch; test `scripts/test-ban-quyen-5d.sh` 5/5.
  Repo con: nâng theo `templates/ban-quyen/README.md` sau khi sync `13.53.1` (PR làn C); PR Dependabot setup-node gộp được, 5d không báo lệch.
- **Ngày**: 07/12/2026
