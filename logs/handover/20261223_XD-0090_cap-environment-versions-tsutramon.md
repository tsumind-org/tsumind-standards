# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - tsutramon chờ Environment `versions`, bí mật nâng bản kê và mục trên `versions.json`

- **Mã phiếu**: XD-0090 (`XD` bị chặn bởi việc của repo khác, AGENT_PROTOCOL 7.2 điểm 8)
- **Từ**: tsutramon (phiên CN1) - **Đến**: tsumind-standards (phiên điều phối), rồi tsumind (website chính)
- **Thời điểm**: 23/12/2026
- **Trạng thái**: ĐÃ XỬ LÝ 24/12/2026: `dat-versions-env.sh --kiem tsumind-org/tsutramon` ĐẠT. Chưa thử nâng bản kê thật, xem ở bản phát hành kế
- **Ưu tiên / hạn**: cao - `version_raise` chặn gộp từ 01/01/2027
- **AKB**: không

## 1. Bối cảnh

Phiếu HD-0083 đã có mã ở PR nháp `tsumind-org/tsutramon#173`: khối `version_raise`, `kenh-phat-hanh.yml`, job `nang-latest`, cổng `--kiem-da-noi`.
PR chưa gộp được vì repo chỉ có Environment `production` và `release`. Gộp trước thì lịch 6 giờ chạy đỏ và GitHub tự tạo Environment `versions` không có bảo vệ.

## 2. Việc cụ thể

- [x] Phiên điều phối: `scripts/dat-versions-env.sh --chi-moi-truong tsumind-org/tsutramon`.
- [x] Phiên tsumind: thêm sản phẩm `tsutramon`, kênh `github` và `scoop`, vào bản kê; cấp bí mật bằng
      `scripts/bi-mat-nang-ban-ke.sh --dat tsutramon tsumind-org/tsutramon github,scoop`.
- [x] Phiên điều phối: `scripts/dat-versions-env.sh --kiem tsumind-org/tsutramon` ĐẠT, rồi nhắn phiên tsutramon.
- [x] Trả lời một câu hỏi: ứng dụng C++ hiện khoá theo `version_signed.xml` của chính repo (ECDSA P-256), vì CNG của Windows không kiểm được Ed25519 nếu không
      thêm thư viện. Điểm lệch ghi ở ADR-0004 của repo (PR #171). Chấp nhận lệch hay yêu cầu chuyển sang bản kê chung?

## 3. Bằng chứng

- `nang-ban-ke.py --channel tu-dong --version tu-release --dry-run`: đạt cho `github` và `scoop`, bản 26.12.0101.
- `nang-ban-ke.py --kiem-da-noi --version 26.12.2401`: TRƯỢT, bản kê công khai chưa có `products.tsutramon.channels.github.latest`.
- Ruleset thẻ `release-tags` và `release-tags-admin-only` đang bật.

## 4. Bài học rút ra

- Phiếu giao "thêm CI nâng bản kê" nên kèm bước tạo mục sản phẩm trên bản kê; thiếu nó thì cổng `--kiem-da-noi` chặn bản phát hành kế.

## 5. Tiêu chí xong

- `dat-versions-env.sh --kiem` ĐẠT và `--kiem-da-noi` thoát 0.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**: Environment `versions` đã có, chỉ cho nhánh `main` và thẻ `v*`, chưa có bí mật (bước của tsumind).
- **Ngày**: 23/12/2026
- **Ghi chú cho phiên gửi**: giữ `version_signed.xml` ký ECDSA P-256. Lý do: P-256 qua CNG đủ an toàn, đổi sang Ed25519 phải thêm thư viện mật mã vào app và đụng khoá updater.
  Lệch chỉ áp cho tsutramon, với điều kiện app vẫn kiểm chữ ký trước khi đọc nội dung, kiểm SHA-256 và từ chối bản thấp hơn. Bản kê chung vẫn phải nâng `latest` để hệ theo dõi.
