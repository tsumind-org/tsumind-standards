# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - apksigner 37.0.0 đổi định dạng `verify --print-certs`, đối chiếu vân tay theo dòng `Signer #1` trả rỗng

- **Mã phiếu**: KN-0040
- **Từ**: tsutmylink (phiên `agent-tsutmylink`) - **Đến**: tsumind-standards
- **Thời điểm**: 08/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: vừa - mọi repo Android ký lại APK trong CI rồi đối chiếu vân tay
- **AKB**: ISS-20261208-2217-828d (tsutmylink)

## 1. Bối cảnh

tsutmylink phát hành Android lần đầu (P9 M7, ADR-0012). `release.yml` ký lại APK bằng `apksigner` rồi lấy SHA-256 chứng thư bằng
`sed -nE 's/^Signer #[0-9]+ certificate SHA-256 digest: //p'` để so với vân tay ghim. Hai lượt `v26.12.0801`, `v26.12.0802` dừng với
"ký ra chứng thư khác vân tay ghim" dù kho khoá đúng: runner `ubuntu-24.04` (image `20261129`) có build-tools **37.0.0** và chọn bản mới nhất.

## 2. Việc / đề xuất cụ thể

- [x] Ghi bẫy vào chuẩn phát hành Android (`APP_INTEGRITY.md` 2.7 / `PACKAGING.md`): không phân tích đầu ra apksigner theo một định dạng
      cố định; hoặc ghim phiên bản build-tools, hoặc dùng regex nhận cả hai định dạng + bắt buộc đúng một vân tay.
- [x] Hướng dẫn người dùng tự kiểm APK (trang Tải về các sản phẩm): không in dòng mẫu `Signer #1 ...` cố định.
- [x] Khuyến nghị kiểm vân tay kho khoá trước khi ký (`keytool -exportcert | sha256sum`, công khai) để tách lỗi "secret lệch ghim" khỏi lỗi đọc đầu ra.

## 3. Bằng chứng

- build-tools 36.0.0: `Signer #1 certificate SHA-256 digest: <hex>`
- build-tools 37.0.0: `V3.0 Signer: certificate SHA-256 digest: <hex>`
- Run 48095518813 (tsutmylink, chẩn đoán PR #49):

```
apksigner: 0.9 (/usr/local/lib/android/sdk/build-tools/37.0.0)
Vân tay chứng thư trong kho khoá: 94da3001…ef3c - ghim: 94da3001…ef3c
##[error]android/tsutmylink_26.12.0802_android-arm64.apk ký ra chứng thư [] khác vân tay ghim ...
```

- Sửa: PR tsutmylink #50 - `grep -vi stamp | sed -nE 's/^.*[Ss]igner.* certificate SHA-256 digest: ([0-9a-f]{64})[[:space:]]*$/\1/p' | sort -u`,
  bắt buộc đúng một dòng; thử cục bộ 36.0.0 + 37.0.0 ĐẠT.

## 4. Bài học rút ra

- Công cụ "mới nhất trên runner" (`sort -V | tail -1`) có thể đổi định dạng đầu ra âm thầm giữa hai lượt chạy; cổng an toàn phải in giá trị
  thực (công khai) khi lệch, nếu không mỗi lần chẩn đoán tốn một vòng phát hành.
- Cổng đóng an toàn (dừng khi rỗng) đã ngăn phát hành sai - giữ nguyên tắc này.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

Không áp dụng (phiếu KN).

## 6. Tiêu chí xong

- Chuẩn phát hành Android của bộ quy ước có ghi chú định dạng apksigner + cách đối chiếu bền vững.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `DISTRIBUTION_TRUST.md` v1.8.0 mục 1.3 điểm 3 (bộ quy ước `13.66.0`): CI ký APK `MUST` đối chiếu vân tay đóng an toàn; ghi rõ hai định dạng apksigner 36/37, cách bền vững (ghim build-tools hoặc mẫu nhận mọi định dạng + bỏ `stamp` + đúng một vân tay, kèm đoạn mã), in giá trị khi lệch, kiểm vân tay kho khoá trước khi ký, trang tải về không in dòng mẫu `Signer #1` cố định.
- **Ngày**: 09/12/2026
- **Ghi chú cho phiên gửi**: Repo Android khác nhận qua đồng bộ `13.66.0`; tsutmylink #50 đã đúng cách làm chuẩn.
