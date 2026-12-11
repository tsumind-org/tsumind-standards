# PHIẾU LO-0031 - `nang-ban-ke.py`: điều kiện thử lại dựa vào câu chữ thông báo

- **Mã phiếu**: LO-0031
- **Từ**: tsutmylink (agent-tsutmylink) - **Đến**: tsumind-standards
- **Thời điểm**: 10/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: thấp - không chặn; nên làm ở lần sửa `nang-ban-ke.py` kế tiếp

## 1. Bối cảnh

tsutmylink sync v13.72.1 (LO-0030) trong PR #67 trước khi phát hành `v26.12.1001`. Subagent opus rà độc lập (làn C) kết luận ĐẠT,
kèm một gợi ý thuộc bộ quy ước - ghi lại ở đây.

## 2. Việc / đề xuất cụ thể

- [x] `scripts/nang-ban-ke.py` (hàm nâng một kênh, khoảng dòng 290-297 bản v13.72.1): vòng thử lại và lỗi cuối cùng nhận diện
  "thiếu Release" bằng `res["skip"].startswith("chưa có Release")`. Ai đó sửa câu chữ trong `resolve_channel_url` ⇒ thử lại TẮT IM LẶNG
  và trường hợp `bat_buoc_release` không còn báo lỗi (chỉ "bỏ qua"), không test nào đỏ nếu test cũng chép câu chữ.
- [x] Đề xuất: `resolve_channel_url` trả thêm mã máy đọc, vd. `{"skip": "...", "ma": "thieu-release"}`; vòng thử lại + `raise` so `ma`;
  test khẳng định cả hai nhánh theo `ma`, không theo chuỗi.

## 3. Bằng chứng

```python
while "skip" in res and bat_buoc_release and res["skip"].startswith("chưa có Release") and lan < 2:
...
if "skip" in res and bat_buoc_release and res["skip"].startswith("chưa có Release"):
    raise Loi(f"{res['skip']} - kiểm lại số bản")
```

## 4. Bài học rút ra

- Luồng điều khiển không nên phụ thuộc câu chữ hiển thị (nhất là khi câu chữ là tiếng Việt, hay được chỉnh sửa) - dùng mã lỗi riêng.

## 5. Tiêu chí xong

- Thử lại + lỗi "thiếu Release" dựa vào mã máy đọc; test đổi câu chữ không làm đổi hành vi.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**: `13.83.1` - mã `ma` (`thieu-release`, `release-nhap`, `winget-chua-gop`, `scoop-thieu-manifest`, `scoop-lech-ban`); thử lại + `raise` so theo `ma`; test đổi câu chữ không đổi hành vi (14 ca đạt).
- **Ngày**: 11/12/2026
