# KN - Token Cloudflare và sổ hạn (gửi từ tsumind-org/tsuguard, 29/12/2026)

Trạng thái: MỞ. Gửi: phiên điều phối `tsumind-standards`.

## Đã làm (chủ dự án ủy quyền trong phiên tsuguard)

- Gia hạn tới 28/01/2027, giá trị và quyền giữ nguyên: `ci-tsutmylink-pages-production` (tsutmylink), `cloudflare-tsumind-turnstile`.
- Vô hiệu hoá (status=disabled, khôi phục được) `tsumind-workers-deploy-20261202`, đã được thay bằng `-20261221`.
- Sổ hạn: ghi lại dòng của hai token trên và CI `lotus-share`, `tsufiles` (hạn thật 23/01, sổ cũ ghi 01/01).

## Còn lại

- Nhiều token account chưa có dòng trong `so-han.tsv`; dòng `tsuscan` CI (01/07) không thấy token account tương ứng.
- `cloudflare-tsumind-turnstile` chưa dùng từ 08/12: xem xét thu hồi.
- Xoá hẳn token đã vô hiệu sau khi không job nào báo 401/403 trong 7 ngày.

## Bài học rút ra

Đối chiếu `expires_on` qua API nền tảng trước khi báo hạn (AKB LES-20261229-2043-45b6).

## Kết quả

(phiên nhận điền)

- Phiên điều phối (`dell`, 29/12/2026): đã đối chiếu sổ hạn, hai dòng CI `lotus-share`, `tsufiles` là 23/01/2027. Việc "Còn lại" ghi vào `logs/STATE.md`; xoá hẳn token vô hiệu sau 05/01/2027 nếu không có lỗi 401/403.
