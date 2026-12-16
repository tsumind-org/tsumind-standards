# PHIẾU HD-0225 - Ngoại lệ ADR-0036 cho liên kết GitHub Sponsors

- **Mã phiếu**: HD-0225
- **Từ**: tsumind-org/tsumind (website chính) - **Đến**: tsumind-standards
- **Thời điểm**: 16/12/2026 (buổi tối)
- **Trạng thái**: ĐÓNG (16/12/2026, `v13.102.0`, gộp vào HD-0227)
- **Ưu tiên / hạn**: vừa - trước 13/06/2027 (hạn miễn trừ tạm)
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu trực tiếp ngày 16/12/2026: dùng PayPal.me + GitHub Sponsors cho `tsumind.com/ung-ho`, mở ngoại lệ ADR-0036, kèm nút
có biểu tượng GitHub. ADR-0036 / `PRODUCT_POLICY.md` 3.10 cấm mọi liên kết `github.com/<chủ>` và không cho miễn trừ vĩnh viễn với liên
kết bấm được (chỉ `GHLINK-EXCEPTION` có hạn <= 180 ngày).

## 2. Việc / đề xuất cụ thể

- [x] Sửa ADR-0036 + `PRODUCT_POLICY.md` 3.10: ngoại lệ vĩnh viễn cho ĐÚNG MỘT URL `https://github.com/sponsors/nguyentrangtinhsu`, chỉ
      ở trang ủng hộ `tsumind.com/ung-ho` (nút kèm biểu tượng GitHub). App và website sản phẩm vẫn không dẫn tới GitHub.
- [x] Cổng `check-lien-ket-github.py` nhận ngoại lệ đó, rồi báo repo website bỏ dòng `GHLINK-EXCEPTION`.

## 3. Bằng chứng

`apps/frontend-main/lib/ungHo.ts` (`KENH_QUOC_TE`, dòng `GHLINK-EXCEPTION` hạn 13/06/2027). Nút đang tắt vì trang Sponsors chưa được duyệt.

## 4. Bài học rút ra

- Quy tắc cấm liên kết theo tên miền cần tính trước kênh ủng hộ nằm trên chính tên miền đó.

## 5. Kết quả (phiên nhận điền)

Chủ dự án xác nhận trực tiếp ở phiên bộ quy ước 16/12/2026 (yêu cầu HD-0227 liệt kê GitHub Sponsors trên trang `tsumind.com/ung-ho`).
ADR-0038 mục 2.3 + `PRODUCT_POLICY.md` 3.10 điểm 6a: ngoại lệ vĩnh viễn cho đúng `https://github.com/sponsors/nguyentrangtinhsu`, chỉ ở trang
đồng hành của website chính. Cổng `check-lien-ket-github.py` tự miễn URL này khi repo là `tsumind-org/tsumind` (`GITHUB_REPOSITORY` hoặc `origin`);
repo khác vẫn là vi phạm. **Phiên website**: đồng bộ >= `13.102.0` rồi gỡ dòng `GHLINK-EXCEPTION` ở `lib/ungHo.ts` (phiếu con HD-0227.tsudev).
