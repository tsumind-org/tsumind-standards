# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - cổng 5s bắt nhầm chính check-standards.sh ở repo con

> **Mã mới (ADR-0017)**: LO-0070 - thay mã trùng `LO-0066` (trên GitHub là phiếu `ci-cho.sh`). Phiếu nằm trên máy DELL, chưa commit tới 25/12/2026.

- **Mã phiếu**: LO-0070
- **Từ**: tsuguard - **Đến**: tsumind-standards
- **Thời điểm**: 00:25 24/12/2026
- **Trạng thái**: ĐÓNG (đã sửa ở `v13.132.1`, PR #522)
- **Ưu tiên / hạn**: cao - trước 01/02/2027 (sau ngày này cổng chặn gộp)
- **AKB**: không

## 1. Bối cảnh

Repo con chép `scripts/check-standards.sh` từ bộ quy ước 13.128.0. `check-ung-ho.py` quét cả tệp này và báo 8 VI PHẠM, đều là chú thích và
thông báo của chính cổng 5s. Repo con không được sửa tệp đó (bị `sync-standards.sh --check` đối chiếu), nên từ 01/02/2027 mọi repo con sẽ đỏ dù
đã gỡ hết lời kêu gọi.

## 2. Việc / đề xuất cụ thể

- [x] `check-ung-ho.py` bỏ qua đúng `scripts/check-standards.sh` và `scripts/sync-standards.sh` khi blob trùng bản trong bộ quy ước (không bỏ qua theo tên
      suông, để sửa lén vẫn bị bắt)
- [x] Thêm ca test: repo con sạch có `scripts/check-standards.sh` nguyên bản ⇒ thoát 0

## 3. Bằng chứng

```
VI PHẠM scripts/check-standards.sh:929: warn "$uh_n chỗ còn kêu gọi ủng hộ (hạn 01/02/2027, sau đó chặn merge; ...
VI PHẠM scripts/check-standards.sh:931: fail "$uh_n chỗ còn kêu gọi ủng hộ (ADR-0047): $uh_tom"
```

Lệnh: `python3 -I .standards/scripts/check-ung-ho.py --root .` ở tsuguard, nhánh đã gỡ hết phần ủng hộ của khay.

## 4. Bài học rút ra

- Cổng quét chữ phải thử trên một repo con mẫu đã chép đủ script, không chỉ ở repo trung tâm (nơi cổng tự tắt).

## 6. Tiêu chí xong

- Repo con sạch chạy `check-standards.sh` không còn lưu ý 5s.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: đối chiếu với `main` lúc chuyển phiếu: `check-ung-ho.py` so bản sao `check-standards.sh` với `.standards/`, bản bị sửa vẫn bị bắt; test có đủ ba ca (nguyên bản, sửa trộm, thiếu bản gốc). `sync-standards.sh` không nằm trong ngoại lệ vì không bị bắt nhầm ở bằng chứng.
- **Ngày**: 25/12/2026
