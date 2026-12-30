# PHIẾU ĐIỀU PHỐI - Đổi hết TsuDEV/tsudev.com sang TsuMIND/tsumind.com (phiếu cha)

- **Mã phiếu**: HD-0007
- **Từ**: tsumind-standards (phiên điều phối) - **Đến**: các repo ở bảng mục 2
- **Thời điểm**: 04/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - làm trước tính năng mới
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu 04/12/2026 (phiếu HD-0006): mọi dự án dùng tên TsuMIND và `https://tsumind.com`. Chưa có người dùng thật nên đổi thẳng.
Quy tắc: `docs/NAMING_CONVENTION.md` mục 21.

## 2. Theo dõi

Số đo ở bản sao trên máy ngày 04/12/2026, bỏ `.standards`, `logs`, CHANGELOG.

| Phiếu con `HD-0007.<repo>` | Tệp còn tên cũ | Dòng `tsudev.com` | Trạng thái |
|---|---|---|---|
| `tsumind` | 304 | 519 | MỞ |
| `tsufiles` | 67 | 54 | MỞ |
| `tsudisk` | 111 | 229 | MỞ |
| `tsucwico` | 132 | 234 | MỞ |
| `tsuswico` | 76 | 164 | MỞ |
| `tsutramon` | 63 | 150 | MỞ |
| `tsucontact` | 44 | 51 | MỞ |
| `sound-db` | 116 | 219 | MỞ |
| `tsuscan` | 30 | 8 | MỞ |
| `tsuguard` | 33 | 10 | MỞ |
| `tsulink` | 7 | 1 | MỞ |
| `tsutmylink` | 14 | 3 | MỞ |
| `lotus-share` | 52 | 29 | MỞ |
| `qulythuchi` | 159 | 322 | MỞ |
| `app-la-ban` | 197 | 384 | MỞ |
| `linux-packages` | 23 | 70 | MỞ |
| `homebrew-tap` | 16 | 16 | MỞ |
| `scoop-bucket` | 21 | 35 | MỞ |
| `dotgithub` | 11 | 14 | MỞ |
| `tsumind-ui-flutter` | 20 | 9 | MỞ |
| `tsumind-game-kit` | 11 | 5 | MỞ |
| `tsumind-nuicam3d` | 93 | 125 | MỞ |
| `tsumind-luyen-go-phim` | 17 | 18 | MỞ |
| `tsumind-lat-manh-ghep` | 10 | 5 | MỞ |
| `tsumind-noi-hinh-giong-nhau` | 10 | 5 | MỞ |
| `tsumind-chu-chim-vo-canh` | 10 | 5 | MỞ |
| `tsumind-xin-chao-nui-cam` | 10 | 5 | MỞ |

`tsumind-infra` do phiên điều phối tự làm, theo Phase TM10.

Mã thuê bao Google Play `tsudev_pro` và tiền tố `tsudev-pro|` nằm ở cả máy chủ lẫn app: phiên `tsumind` đề xuất thời điểm đổi chung, các app theo sau.

## 3. Tiêu chí xong

- Mọi phiếu con ĐÓNG; `scripts/gh-ra-quet.sh` không còn báo tên cũ trong mô tả, trang chủ, nhãn repo.

## 4. Kết quả

- **Đã làm**:
- **Ngày**:

Đo 31/12/2026 (số dòng `tsudev.com` ngoài `.standards`, `logs`, `docs`, CHANGELOG, tệp khoá; gồm cả chuyển hướng và danh sách trắng hợp lệ):

- 0 dòng: tsutmylink, app-lich, homebrew-tap, scoop-bucket, tsuguard, tsulink, tsumind-ui-flutter, tsureclip, tsumind-game-kit, giai-do-nui-cam.
- Còn: app-la-ban 156, tsumind-infra 134, tsumind 110, qulythuchi 76, tsusync 42 (đã lưu trữ), tsutramon 32, tsufiles 29, tsuswico 24, tsumind-nuicam3d 23, tsucwico 13, tsudisk 12, sound-db 11, tsucontact 10, linux-packages 8, lotus-share 8, các game 3 mỗi repo, tsuscan 1, tsu2015 1.
