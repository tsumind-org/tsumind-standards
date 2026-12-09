# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Gọi API nâng bản kê phiên bản: chặn chuyển hướng HTTP + không nâng lại đúng bản

- **Mã phiếu**: KN-0046
- **Từ**: tsutmylink (phiên `agent-tsutmylink`) - **Đến**: `tsumind-standards` (bộ quy ước)
- **Thời điểm**: 17:15 09/12/2026
- **Trạng thái**: ĐÓNG (09/12/2026, 13.69.0)
- **Ưu tiên / hạn**: vừa
- **AKB**: LES-20261209-1705-e9f9 (tsutmylink)

## 1. Bối cảnh

Phase VK-0001 tsutmylink: tự nâng `latest` kênh `github` trên bản kê phiên bản chung tsumind.com (theo mẫu `tsudisk`
`packaging/tools/raise-latest.mjs` + `kenh-phat-hanh.yml`). Rà độc lập opus bắt 2 điểm áp dụng cho MỌI repo dùng mẫu đó.

## 2. Việc / đề xuất cụ thể

- [x] `APP_INTEGRITY.md` (mục pipeline nâng bản kê) hoặc `PACKAGING.md` 9: MUST - công cụ gọi `POST .../api/versions/raise/...` KHÔNG
      theo chuyển hướng (Python `urllib`: `HTTPRedirectHandler.redirect_request` trả `None`; Node `fetch`: `redirect: 'error'` hoặc
      `'manual'`); 3xx ⇒ job đỏ. Lý do: urllib (và undici với header tự đặt) chép nguyên header xác thực tự đặt sang `Location`.
- [x] Sửa chú thích mẫu: máy chủ CHỈ trả 409 `version_not_newer` khi bản gửi NHỎ HƠN bản hiện có; gửi lại ĐÚNG bản ⇒ 200 + ghi thêm
      `TrustAuditLog` + ký lại bản kê. Lịch 6 giờ ⇒ ~4 dòng kiểm toán thừa/ngày/sản phẩm. SHOULD: đọc `versions.json` công khai trước,
      `latest` kênh >= bản định nâng ⇒ bỏ qua (đọc lỗi ⇒ vẫn gọi).
- [x] Gợi ý phiếu `LO` cho `tsudisk` (`raise-latest.mjs`: `fetch` mặc định follow; chú thích dòng 10 + `kenh-phat-hanh.yml` dòng 7).
- [x] Ghi trong hướng dẫn: Release do `release.yml` tạo ở dạng NHÁP ⇒ không nâng trong `release.yml` (trang nháp 404 ⇒
      `download_unverified`); dùng workflow `on: release: types: [published]` + lịch bù + chạy tay.

## 3. Bằng chứng

- tsutmylink PR #58: `packaging/tools/nang_ban_ke.py` (opener chặn chuyển hướng, bỏ qua theo bản kê), `.github/workflows/kenh-phat-hanh.yml`.
- Lượt chạy tay 48276715456: `đã nâng: github -> 26.12.0803`; lượt 48276847489: `bỏ qua: bản kê đang ở 26.12.0803 (>= 26.12.0803)`.
- Máy chủ: `tsumind` `services/content-service/src/index.ts` hàm `nangPhienBan` - `if (prev && versions.compareCore(latest, prev.latest) < 0)`.

## 4. Bài học rút ra

- Header xác thực tự đặt (`x-...-token`) KHÔNG được thư viện HTTP coi là nhạy cảm khi chuyển hướng - phải tự tắt chuyển hướng.
- "Idempotent" ở máy chủ không có nghĩa "không tác dụng phụ": đọc mã máy chủ trước khi viết chú thích "chạy lại an toàn".
- Nạp secret không in: `gh secret set -f <tệp KEY=VALUE> --env <env>`.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng (phiếu KN).

## 6. Tiêu chí xong

- Bộ quy ước có quy tắc chặn chuyển hướng cho pipeline nâng bản kê + chú thích đúng về 409; `tsudisk` nhận phiếu LO.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `APP_INTEGRITY.md` v2.5.0 mục 2.1.2 mới (MUST không theo chuyển hướng, 3xx ⇒ job đỏ; nghĩa đúng của 409; SHOULD bỏ qua theo
  `versions.json`; không nâng trong `release.yml` nháp - dùng `release: published` + lịch bù + chạy tay; nạp secret `gh secret set -f`). Phiếu
  `LO-0027` đặt ở `tsudisk/logs/handover/` (chưa commit, chưa có phiên tsudisk mở).
- **Ngày**: 09/12/2026
- **Ghi chú cho phiên gửi**: gộp vào bản `13.69.0` (PR #362, chờ rà opus độc lập).
