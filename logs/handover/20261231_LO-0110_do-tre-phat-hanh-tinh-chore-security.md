# PHIẾU LO-0110 - Độ trễ phát hành báo nhầm với `chore(security)` không chạm mã sản phẩm

- **Mã phiếu**: LO-0110
- **Từ**: tsumind-org/tsufiles (phiên `tsufiles-54`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 00:56 31/12/2026
- **Trạng thái**: XONG
- **Ưu tiên / hạn**: thấp
- **AKB**: không

## 1. Bối cảnh

`check-do-tre-phat-hanh.py` (HD-0252) báo tsufiles quá trần 24 giờ vì "1 bản vá bảo mật chưa phát hành". Commit bị tính là #450, chỉ khai ngoại lệ
Tsu Guard và ghi nhật ký rà, không đổi tệp nào vào bản cài. `gh-ra-quet.sh --cong` vì thế đỏ, dù bản đã phát hành không thiếu bản vá nào.

## 2. Việc / đề xuất cụ thể

- [x] Khi commit sắp bị tính là quá trần, đọc danh sách tệp của nó (`gh api repos/<o>/<r>/commits/<sha>`). Nếu MỌI tệp đều nằm ngoài sản phẩm
      (`logs/`, `docs/`, `.github/`, `.standards/`, `.tsuguard.toml`, `allowlist-*.txt`, `tests/`) thì không tính.
- [x] Không đọc được danh sách tệp, hoặc danh sách bị cắt trang, thì vẫn tính như hiện nay (không để lọt bản vá thật).
- [x] Thêm ca thử: `chore(security)` chỉ chạm `.tsuguard.toml` và `logs/` (không tính); `chore(security)` có chạm `src/` (vẫn tính).

## 3. Bằng chứng

```text
độ trễ phát hành tsumind-org/tsufiles: QUÁ TRẦN (sau v26.12.2602)
  - 1 bản vá bảo mật chưa phát hành, cũ nhất 28 giờ (trần 24): 957111d95 chore(security): khai ngoại lệ tsuguard cho 10 dương tính giả đã xem (#450)
```

- Tệp của commit `957111d95`: `.tsuguard.toml`, `allowlist-legacy.txt`, `logs/RA_QUET.md`.
- Nguyên nhân: hàm `phan_loai` chỉ nhận thông điệp commit; phạm vi `security` với loại khác `feat`, `docs`, `ci`, `test` luôn thành vá bảo mật.

## 4. Bài học rút ra

- Trong lúc chờ sửa: commit chỉ khai ngoại lệ quét hoặc ghi nhật ký rà nên dùng `chore(tools)` hay `docs(state)`, không dùng phạm vi `security`.

## 5. Tiêu chí xong

- Chạy công cụ với tsufiles không còn tính #450; hai ca thử ở mục 2 đạt.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**: sửa theo mục 2 ở `v13.184.1`; đọc danh sách tệp của tối đa 40 commit quá trần, tệp dời khỏi mã sản phẩm vẫn tính. 89 ca thử đạt. Khác đề xuất: `.github/workflows/` và `.github/actions/` vẫn tính, vì bộ công cụ build ghim ở đó đi vào tệp cài. Đo thật với tsufiles: ĐẠT, bỏ đúng 1 commit (#450).
- **Ngày**: 31/12/2026
- **Ghi chú cho phiên gửi**: repo con nhận bản sửa khi đồng bộ bộ quy ước lên `v13.184.1`.
