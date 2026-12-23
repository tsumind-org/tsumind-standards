# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - UBND giữ `dieuhanhcongviecxanuicam`, khác ADR-0032 mục 2.2

- **Mã phiếu**: XD-0079
- **Từ**: ubnd (`xanuicam/ubnd`) - **Đến**: tsumind-standards
- **Thời điểm**: 18/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: vừa - không chặn việc đang chạy
- **AKB**: không

## 1. Bối cảnh

ADR-0032 ghi `dieuhanhcongviecxanuicam` "Xoá được, SAU khi đủ danh mục mục 2.3". Ngày 18/12/2026 chủ dự án đổi quyết định: GIỮ tài khoản này
làm chủ sở hữu dự phòng của org `xanuicam`, bên cạnh `nguyentrangtinhsu`; gỡ `tsudev-tsudev` khỏi org (không xoá tài khoản).
Repo UBND ghi ở ADR 013. Repo UBND giữ Private (ADR 012).

## 2. Việc / đề xuất cụ thể

- [ ] Sửa dòng `dieuhanhcongviecxanuicam` ở ADR-0032: "GIỮ - Owner dự phòng của `xanuicam`, không dùng trên máy agent".
- [ ] Đối chiếu điều khoản GitHub về số tài khoản miễn phí cho mỗi người: hai Owner đang do một người giữ.

## 3. Bằng chứng

Repo ubnd: `docs/ARCHITECTURE/ADRS/012_*.md`, `013_*.md`, `docs/KE_HOACH_VAN_HANH_RIENG_TU.md`.

## 4. Bài học rút ra

- Org gói Free với repo riêng tư không có ruleset (API trả 403): `main` chỉ được hook ở máy bảo vệ. Repo khác cùng tình trạng nên đo lại.

## 5. Kết quả

(bên nhận điền)

**Kết quả 23/12/2026**: ADR-0032 mục 2.2 đã sửa. Điểm điều khoản GitHub báo trực tiếp cho chủ dự án.
