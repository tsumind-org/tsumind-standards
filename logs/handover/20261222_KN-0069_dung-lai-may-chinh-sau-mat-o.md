# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Dựng lại máy chính sau mất ổ: bài học, mẹo, bẫy (đã đưa vào `docs/MACHINE_REBUILD.md`)

- **Mã phiếu**: KN-0069
- **Từ**: máy chính (phiên dựng lại máy, 22/12/2026) - **Đến**: tsumind-standards
- **Thời điểm**: 08:50 22/12/2026
- **Trạng thái**: ĐÃ XỬ LÝ (cùng PR thêm `docs/MACHINE_REBUILD.md`, v13.116.0)
- **Ưu tiên / hạn**: cao
- **AKB**: xem mục 4

## 1. Bối cảnh

21/12/2026 SSD máy chính hỏng (LM-078). 22/12 cài lại Windows, nối lại kênh LM, khôi phục từ snapshot restic `61a33ea7`, đối chiếu 38 repo / 1281 ref với kho gương LM,
cứu 15 nhánh `cuu/20261222-*`, sao lưu đầu `2ee60718`, gỡ đường vào cứu hộ. Trao đổi: PC-053..060, LM-080..094. Quy tắc rút ra: ADR-0042 (v13.115.0).

## 2. Bài học rút ra

1. Đối chiếu nhánh bằng PR đã gộp: 590/597 nhánh "mất" thực ra đã gộp - chỉ cứu phần còn lại, tránh rác `cuu/*`.
2. Hai mật khẩu sao lưu (kho 40 ký tự, htpasswd 17 ký tự) dễ dán nhầm: script nhập phải nêu tên + độ dài và phân biệt mã lỗi `401` với "wrong password".
3. `sftp put` giữ quyền tệp nguồn ⇒ tệp 600 lên kênh không đọc được: luôn `chmod 644` trên đích cho tệp không bí mật.
4. Tệp mốc của script trạng thái (`snapshot-moi-nhat`) phải ghi lại theo snapshot mới, nếu không timer báo trượt nhầm.
5. Việc cần admin Windows từ WSL: một script + một lần UAC + tệp kết quả; không gọi UAC lặp.
6. Phiếu "HOÀN TẤT" đối chiếu đủ bảng việc của phiếu giao (bỏ sót M1/M4/M5 lần đầu); "XONG" theo tiêu chí bên nhận kiểm được.
7. Clone về đường dẫn cũ + symlink tên mới: hook và công cụ tham chiếu đường dẫn tuyệt đối.
8. Hook quyền chặn Bash có hai dấu sao liền nhau (markdown đậm) như glob: ghi tệp bằng công cụ ghi tệp.

## 3. Đề xuất

- Đã làm: `docs/MACHINE_REBUILD.md` v1.0.0 (sổ tay 13 bước + bẫy), ADR-0042 mục 2.8 trỏ tới.
- Còn trong hàng đợi STATE (ADR-0042): mẫu sổ kiểm kê, script SMART dùng chung, cổng hạn chế việc nặng.

## 4. AKB

Bài học máy chính ghi vào AKB dự án `tsumind-standards` (lesson) cùng ngày.

## Kết quả

- Đã xử lý trong PR thêm `docs/MACHINE_REBUILD.md` (v13.116.0).
