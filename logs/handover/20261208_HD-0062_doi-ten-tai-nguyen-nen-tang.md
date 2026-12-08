# PHIẾU HD-0062 - Đổi tên tài nguyên nền tảng `tsudev-*` → `tsumind-*` (phiếu mẹ, ADR-0029)

- **Mã phiếu**: HD-0062
- **Trạng thái**: MỞ (theo dõi 10 phiếu con)
- **Gửi từ**: phiên điều phối
- **Gửi tới**: 10 repo sở hữu tài nguyên (bảng dưới)
- **Ngày**: 08/12/2026
- **Loại**: HD - ADR-0029 (bộ quy ước `v13.65.0`), xuất phát từ `XD-0032`

## 1. Phiếu con

| Phiếu con | Repo (thư mục máy) | Trạng thái |
| --- | --- | --- |
| `HD-0062.tsumind` | `~/projects/tsudev` | MỞ |
| `HD-0062.tsumind-nuicam3d` | `~/projects/tsugamelabs/tsudev-nuicam3d` | MỞ |
| `HD-0062.tsumind-chu-chim-vo-canh` | `~/projects/tsugamelabs/tsudev-chu-chim-vo-canh` | MỞ |
| `HD-0062.tsumind-lat-manh-ghep` | `~/projects/tsugamelabs/tsudev-lat-manh-ghep` | MỞ |
| `HD-0062.tsumind-luyen-go-phim` | `~/projects/tsugamelabs/tsudev-luyen-go-phim` | MỞ |
| `HD-0062.tsumind-noi-hinh-giong-nhau` | `~/projects/tsugamelabs/tsudev-noi-hinh-giong-nhau` | MỞ |
| `HD-0062.tsumind-xin-chao-nui-cam` | `~/projects/tsugamelabs/tsudev-xin-chao-nui-cam` | MỞ |
| `HD-0062.tsutramon` | `~/projects/tsutramon` | MỞ |
| `HD-0062.linux-packages` | `~/projects/linux-packages` | MỞ |
| `HD-0062.tsusync` | `~/projects/tsusync` | MỞ |

Phần DNS (`tsumind-infra/dns/*.zone`, CNAME trỏ `tsudev-*.pages.dev`, `tsudev-sso-2pvu.onrender.com`): phiên điều phối sửa khi repo con mở
phiếu `XD` báo dự án mới sẵn sàng.

## 2. Kết quả

_(phiên điều phối cập nhật bảng khi phiếu con đóng; đóng phiếu mẹ khi cả 10 xong)_

## 3. Bài học rút ra

- Token Cloudflare chỉ đọc (DNS/Analytics) không thấy Worker/Pages/R2/D1: kiểm kê phải dựa vào cấu hình repo + zone DNS; mỗi repo đối chiếu dashboard.
