# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - `nang-ban-ke.py` đỏ khi repo chưa có Release chính thức

- **Mã phiếu**: LO-0037
- **Từ**: tsuscan (phiên agent-scan) - **Đến**: tsumind-standards
- **Thời điểm**: 14/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: vừa - mọi repo mới bật `PHAT_HANH_SAN_SANG` khi mới có bản thử nghiệm sẽ đỏ định kỳ mỗi 6 giờ
- **AKB**: không

## 1. Bối cảnh

tsuscan bật `PHAT_HANH_SAN_SANG=true` (chủ dự án 14/12/2026). Repo mới có bản `-beta` (pre-release), chưa có Release chính thức ⇒ `--version tu-release`
gọi `GET releases/latest` ⇒ 404 ⇒ `Loi` ⇒ workflow `Kenh phat hanh` (mẫu `templates/versions-raise/kenh-phat-hanh.yml`, có `schedule` 6 giờ) đỏ.

## 2. Việc / đề xuất cụ thể

- [ ] `nang-ban-ke.py` `latest_release()`: 404 ⇒ trả "bỏ qua: chưa có Release chính thức" (mã 0), như nhánh pre-release ở dòng ~337.
- [ ] Sau khi phát hành: tsuscan gỡ bước chặn tạm trong `.github/workflows/kenh-phat-hanh.yml` (đánh dấu "phiếu LO gửi tsumind-standards").

## 3. Bằng chứng

```
[nang-ban-ke] GET releases/latest tsumind-org/tsuscan -> 404
##[error]Process completed with exit code 1.
```
Run: https://github.com/tsumind-org/tsuscan/actions/runs/49258035759 (`.standards/scripts/nang-ban-ke.py:188-190`, v13.92.0).

## 4. Bài học rút ra

- Script chạy định kỳ phải coi "chưa có gì để làm" là bỏ qua, không phải lỗi - nếu không, cổng rà quét bắt workflow đỏ và người ta tắt biến đi.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Sửa script: 404 ⇒ bỏ qua | Một chỗ, mọi repo hưởng | Cần phát hành bộ quy ước | tsuscan |
| B. Mỗi repo tự chặn trong workflow (tsuscan đang làm tạm) | Nhanh | Lệch mẫu, lặp ở mọi repo | - |

## 6. Tiêu chí xong

- Repo chỉ có pre-release chạy `nang-ban-ke.py --channel tu-dong --version tu-release` ⇒ in "bỏ qua", mã 0.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: phương án A. `nang-ban-ke.py` `latest_release()` 404 ⇒ `None`; `--version tu-release` in "bỏ qua: repo chưa có Release chính thức", mã 0, không gọi API ghi; lỗi khác 404 vẫn là lỗi. Test `test_lo0037_chua_co_release_chinh_thuc`.
- **Ngày**: 15/12/2026 (bộ quy ước v13.94.0)
- **Ghi chú cho phiên gửi**: sau khi đồng bộ v13.94.0, gỡ bước chặn tạm trong `kenh-phat-hanh.yml` (ghi trong phiếu con HD-0211.tsuscan).
