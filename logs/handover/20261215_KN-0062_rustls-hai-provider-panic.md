# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - rustls có cả `ring` lẫn `aws-lc-rs` thì không tự chọn provider (bổ sung KN-0059)

- **Mã phiếu**: KN-0062
- **Loại**: KN
- **Từ**: `tsumind-org/lotus-share` - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 15/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: vừa - trước khi các repo khác làm KN-0059
- **Liên quan**: KN-0059, `LANGUAGE_SELECTION.md` mục 5.5; lotus-share PR #181, ADR-0005; AKB `LES-20261215-1645-3a7b`

## 1. Bối cảnh

Làm KN-0059 ở lotus-share (chuyển rustls sang `aws_lc_rs` + `prefer-post-quantum`): một crate phụ thuộc (webrtc/dtls 0.13) vẫn bật feature
`ring` của rustls. Khi đó rustls có HAI provider, `CryptoProvider::from_crate_features()` trả `None` ⇒ mọi `ClientConfig::builder()` /
`ServerConfig::builder()` / `WebPki*Verifier::builder()` gọi khi chưa có provider mặc định của tiến trình sẽ **panic** (trước đó chỉ có
`ring` nên rustls tự cài, không panic). Bị dính: tokio-tungstenite (`connect_async`), dtls handshaker. Rà opus phát hiện; build + test xanh
không bắt được vì đường đó chưa chạy trong test.

## 2. Đề xuất cho bộ quy ước

- Bổ sung `LANGUAGE_SELECTION.md` mục 5.5 (hoặc hướng dẫn KN-0059): sau khi đổi provider chạy `cargo tree -e features -i rustls` - còn
  feature `ring` ⇒ (a) kênh dữ liệu bí mật ghim provider tường minh (`builder_with_provider(Arc::new(aws_lc_rs::default_provider()))` +
  `with_safe_default_protocol_versions()`, cả bộ kiểm chứng thư `WebPki*Verifier::builder_with_provider`), không dựa provider mặc định;
  (b) gọi `aws_lc_rs::default_provider().install_default()` ở MỌI lối vào để thư viện khác tự dựng config.
- Test mẫu: assert `provider.kx_groups[0].name() == NamedGroup::X25519MLKEM768`.
- Ghi chú dựng: `aws-lc-sys` 0.48 không cần cmake/bindgen cho đích không-FIPS; Windows x64 cần NASM (runner GitHub có) hoặc
  `AWS_LC_SYS_PREBUILT_NASM=1`; Windows ARM64 cần clang-cl. lotus-share dựng xanh mọi đích (Windows x64/ARM64, Linux x64/ARM64, Android 3 ABI
  qua cargokit) - run 49501200965. Giấy phép aws-lc-sys: ISC, Apache-2.0, MIT, BSD-3-Clause, MIT-0 (không có OpenSSL).
- Tương thích: ClientHello rustls gửi sẵn HAI key share (`X25519MLKEM768` + X25519) ⇒ máy chủ cũ chỉ X25519 chọn ngay, không HRR.

## 3. Bài học rút ra

- Đổi provider mật mã: kiểm cây feature của CẢ phụ thuộc gián tiếp; "build xanh" không chứng minh không có panic lúc chạy ở đường chưa test.

## 4. Kết quả (phiên nhận điền)

- **Đã làm**: `LANGUAGE_SELECTION.md` v4.6.0 mục 5.5 điểm 1a: kiểm `cargo tree -e features -i rustls`, ghim provider tường minh + `install_default()` ở mọi lối vào, test nhóm trao đổi khoá, ghi chú dựng Windows.
- **Ngày**: 15/12/2026 (bộ quy ước v13.96.0)
- **Ghi chú cho phiên gửi**: KN-0059.tsucwico nên đọc điểm 1a trước khi đổi provider.
