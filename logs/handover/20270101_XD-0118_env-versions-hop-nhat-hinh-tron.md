# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Tạo Environment `versions` cho Hợp Nhất Hình Tròn

- **Mã phiếu**: XD-0118
- **Từ**: TsuGameLabs/tsumind-hop-nhat-hinh-tron (máy `dell`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 01/01/2027
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: trước khi đăng bản 1.0.0

## 1. Bối cảnh

Repo đã có `.github/workflows/kenh-phat-hanh.yml` và `tools/nang-latest.sh` (đồng bộ từ game-kit, nâng bản kê bằng OIDC). Ngày 01/01/2027
API liệt kê Environment của repo trả về rỗng, trong khi `tsumind-lat-manh-ghep` đã có `versions`. Theo APP_INTEGRITY mục 2.1.3, chỉ phiên
điều phối chạy `dat-versions-env.sh`, nên repo game không tự tạo.

## 2. Việc cần làm

- [ ] Chạy `scripts/dat-versions-env.sh --oidc TsuGameLabs/tsumind-hop-nhat-hinh-tron`, rồi kiểm bằng `--kiem --oidc`.
- [ ] Báo nếu kênh của sản phẩm `hop-nhat-hinh-tron` ở máy chủ bản kê chưa được đăng ký cho đường OIDC.

## 3. Kết quả

(bên nhận điền)

## 4. Bài học rút ra

Sản phẩm đổi tên hoặc tách repo mới cần kiểm lại Environment `versions` trước lần phát hành đầu: thiếu thì CI mã nguồn vẫn xanh.
