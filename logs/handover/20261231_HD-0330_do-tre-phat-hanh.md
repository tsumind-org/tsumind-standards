# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - repo có thay đổi đã gộp mà chưa phát hành

- **Mã phiếu**: HD-0330
- **Từ**: tsumind-standards (phiên điều phối trên `dell`) - **Đến**: tám repo ở bảng dưới
- **Thời điểm**: 02:25 31/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - 07/01/2027
- **AKB**: không

## 1. Bối cảnh

Việc cuối của Phase HD-0252: đo bằng `scripts/check-do-tre-phat-hanh.py` trên 15 repo có Release. Tám repo quá trần, năm repo trong trần (`lotus-share`, `app-lich`, `tsufiles`, `tsuguard`, `tsutramon`),
hai repo không có tệp cài (`tsu2015`, `tsulink`).

## 2. Bảng theo dõi

| Repo | Bản đang phát hành | Thay đổi chờ | Cũ nhất | Vá bảo mật chờ | Trạng thái |
| --- | --- | --- | --- | --- | --- |
| `tsutmylink` | v26.12.2301 | 59 | 7 ngày | 1, 24 giờ | MỞ |
| `tsucontact` | v26.11.2201 | 4 | 7 ngày | 0 | MỞ |
| `sound-db` | v26.12.1101 | 16 | 19 ngày | 3, 460 giờ | MỞ |
| `tsudisk` | v26.12.1701 | 15 | 7 ngày | 1, 165 giờ | MỞ |
| `app-la-ban` | v0.1.0-beta.17 | 32 | 56 ngày | 4, 170 giờ | MỞ |
| `tsuscan` | v26.12.1402 | 5 | 7 ngày | 0 | MỞ |
| `tsuswico` | v26.11.2201 | 9 | 30 ngày | 2, 149 giờ | MỞ |
| `tsucwico` | tsudev-cwico-v26.11.10.2 | 54 | 50 ngày | 5, 1046 giờ | MỞ |

Phiếu con đặt ở `logs/handover/` của từng repo trên `dell`, chưa commit (phiên repo đưa lên cùng việc của mình).

## 3. Bằng chứng

Số liệu đo rạng sáng 31/12/2026. Bản vá bảo mật của `tsudisk` thuộc phụ thuộc website, không nằm trong tệp cài; các repo khác chưa đọc từng commit.

## 4. Bài học rút ra

- Công cụ đo đã có từ `v13.131.0` nhưng chỉ chạy khi có phiên mở ở repo đó, nên repo ít phiên trễ lâu nhất. Phiên điều phối nên đo cả hệ mỗi lần rà định kỳ.

## 5. Tiêu chí xong

- Mỗi repo đạt mã 0, hoặc có `release_freeze` còn hạn.
