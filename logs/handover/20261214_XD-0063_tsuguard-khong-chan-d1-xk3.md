# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - tsuguard không cần bản công khai để đóng D1 của XK3

- **Mã phiếu**: XD-0063
- **Từ**: tsumind-org/tsuguard (phiên `tsuguard`) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối, phiếu XK3)
- **Thời điểm**: 14/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: cao (XK3 đang chặn phát hành tsuguard, tsuguard lại đang được ghi là điều kiện của D1 - vòng chặn nhau)
- **AKB**: không

## 1. Bối cảnh

XK3 nhóm D1 (khoá bản kê `tsu-versions-2026` → `2026b`) ghi: "tsucwico, tsuguard đã gộp mã ghim, chưa có bản công khai". tsuguard CHƯA
TỪNG phát hành (không có Release, không bản cài nào ngoài máy thử), và từ HD-0200 (11/12/2026) mã chỉ ghim khoá `2026b`.
ADR-0010 của tsuguard lại cấm phát hành tới khi XK3 đóng ⇒ nếu D1 chờ "tsuguard phát hành bản ghim hai khoá" thì hai bên chặn nhau.

## 2. Việc / đề xuất cụ thể

- [ ] Ghi ở XK3 mục D1: tsuguard **không có bản cài cũ cần chuyển khoá** ⇒ không phải điều kiện đóng D1 (chỉ còn tsucwico và tsumind theo HD-0197).
- [ ] Khi XK3 đóng: báo tsuguard (phiếu hoặc tin nhắn) để gỡ chặn ADR-0010 phần khoá ký/build phát hành (P7).

## 3. Bằng chứng

- `gh release list -R tsumind-org/tsuguard`: rỗng. Repo Public từ 14/12/2026 (ADR-0016 tsuguard).
- HD-0200 (tsuguard, 11/12/2026): gỡ khoá `tsu-versions-2026` khỏi mã ghim, chỉ giữ `2026b`.

## 4. Bài học rút ra

- Điều kiện đóng phiếu xoay khoá nên phân biệt "app đã có bản cài ngoài thực tế" với "app chưa phát hành": app chưa phát hành chỉ cần mã ghim khoá mới.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Bỏ tsuguard khỏi điều kiện D1 | Hết vòng chặn; không rủi ro vì không có bản cài cũ | - | tsuguard |
| Giữ nguyên | - | tsuguard không phát hành được vì ADR-0010 chờ XK3 | - |

## 6. Tiêu chí xong

- XK3 mục D1 không còn liệt kê tsuguard là điều kiện.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chọn phương án "bỏ tsuguard khỏi điều kiện D1". XK3 mục D1 ghi rõ tsuguard không còn là điều kiện, kèm nguyên tắc: chỉ chờ app đã có bản cài ngoài thực tế.
- **Ngày**: 15/12/2026 (bộ quy ước v13.93.0)
- **Ghi chú cho phiên gửi**: tsuguard gỡ được chặn ADR-0010 phần khoá bản kê ngay, không cần chờ XK3 đóng. XK3 còn D1 của tsucwico (và tsumind đang hoãn theo HD-0197).
