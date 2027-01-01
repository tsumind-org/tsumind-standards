# changes/ - mẩu thay đổi chờ phát hành

Mỗi PR thêm một tệp ở đây thay vì sửa `VERSION`, `CHANGELOG.md`, `MANIFEST.sha256`. Hai PR mở cùng lúc không còn xung đột ở ba tệp đó.

```bash
python3 scripts/thay-doi.py moi --muc minor "Mô tả một dòng cho người đọc bản phát hành"
python3 scripts/thay-doi.py kiem --goc origin/main
```

- Mức: `patch` sửa câu chữ hay lỗi, `minor` thêm quy tắc hay công cụ, `major` phá vỡ (phải có mục `### Hướng dẫn nâng cấp`).
- Người phát hành chạy `gom --ghi`: mẩu được ghép vào `CHANGELOG.md` rồi xoá. Không tự xoá mẩu của PR khác.
- PR chỉ đổi `logs/`, `.github/`, `proposals/`, `exceptions/` thì không cần mẩu. Mẩu đã gộp thì không sửa, cần nói thêm thì thêm mẩu mới.

Quy trình đầy đủ: [`docs/VERSIONING.md`](../docs/VERSIONING.md) mục 1.1.
