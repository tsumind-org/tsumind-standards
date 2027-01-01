## Vì sao cần thay đổi này

<!-- Nêu VẤN ĐỀ, chưa nêu giải pháp. Quy ước hiện tại làm hỏng việc gì, ở đâu? -->

## Làm gì

<!-- Tóm tắt cách tiếp cận. Không liệt kê từng file - người duyệt xem được diễn biến. -->

## Loại thay đổi

- [ ] `PATCH` - sửa diễn đạt, liên kết hỏng, làm rõ câu chữ mà không đổi nghĩa
- [ ] `MINOR` - bổ sung thuần: token mới, tài liệu mới, quy tắc mức `SHOULD`
- [ ] `MAJOR` - phá vỡ: bỏ hoặc đổi token, siết `SHOULD` lên `MUST`, đổi cấu trúc bắt buộc

## Ảnh hưởng tới repo con

<!-- Ai phải sửa gì, mất bao lâu? Ghi "không ảnh hưởng" nếu đúng vậy. -->

## Kiểm chứng

- [ ] `./scripts/check-standards.sh` đạt
- [ ] `node scripts/build-tokens.mjs --check` đạt (nếu đụng token)
- [ ] `node scripts/check-contrast.mjs` đạt (nếu đụng màu)
- [ ] `gitleaks detect --redact` sạch
- [ ] Có mẩu thay đổi trong `changes/` (`python3 scripts/thay-doi.py moi --muc ...`), không tự sửa `VERSION`, `CHANGELOG.md`, `MANIFEST.sha256`
- [ ] PR phát hành: `thay-doi.py gom --ghi`, `make-manifest.sh`, không kèm thay đổi nào khác ngoài `logs/`

## Rủi ro và đường lùi

<!-- Nếu thay đổi này sai, phát hiện bằng dấu hiệu gì, quay lại mất bao lâu? -->
