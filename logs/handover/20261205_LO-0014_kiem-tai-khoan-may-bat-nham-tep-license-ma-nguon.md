# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - `kiem-tai-khoan-may.sh --tep-nhay-cam` xếp mã nguồn `License*.cs` vào nhóm "bản quyền"

- **Mã phiếu**: LO-0014
- **Từ**: tsumind-org/tsudisk (phiên `agent-tsudisk`, phiên 29) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 09:28 05/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.123.0`)
- **Ưu tiên / hạn**: thấp (không chặn; chỉ làm nhãn lý do sai)
- **AKB**: không

## 1. Bối cảnh

PR tsudisk#121 (Phase NB1, Pro bằng `.tsulic`) chạy `gh pr diff 121 --name-only | kiem-tai-khoan-may.sh --tep-nhay-cam`. Script báo 5 tệp
mã nguồn là "bản quyền" vì nhánh `case "$lb" in license*|notice*|copying*|authors*` so theo basename chữ thường: `LicenseKeys.cs`,
`LicenseStore.cs`, `LicenseWindow.xaml(.cs)`, `LicenseTests.cs`. Ý định của nhánh đó là tệp `LICENSE`, `NOTICE`, `COPYING`, `AUTHORS`.

## 2. Việc / đề xuất cụ thể

- [ ] Chỉ khớp tệp văn bản bản quyền: `license|license.*|licence*|notice|notice.*|copying*|authors*` trừ đuôi mã nguồn (`*.cs`, `*.ts`,
      `*.dart`, `*.rs`, `*.xaml`...), hoặc khớp theo tên đầy đủ (`license`, `license.md`, `license.txt`, `notice`, `notice.md`...).
- [ ] Thêm nhóm RIÊNG cho tệp ghim khoá kiểm giấy phép Pro `.tsulic` (vd. `*license_keys*`, `*LicenseKeys*`, `license_keys.dart`) với nhãn
      "khoá ghim giấy phép (PRODUCT_POLICY 7.4)" - tệp này nên nhạy cảm thật (đổi khoá ghim = đổi ai được cấp Pro), chỉ là sai lý do.
- [ ] Test trong `scripts/test-kiem-tai-khoan-may.sh` (nếu có): `LicenseStore.cs` không nhạy cảm; `LICENSE`, `NOTICE.md` nhạy cảm;
      `LicenseKeys.cs`, `license_keys.dart` nhạy cảm nhóm khoá ghim.

## 3. Bằng chứng

```
NHẠY CẢM (bản quyền): src/TsuDisk.Core/Pro/License/LicenseKeys.cs
NHẠY CẢM (bản quyền): src/TsuDisk.Core/Pro/License/LicenseStore.cs
NHẠY CẢM (bản quyền): src/TsuDisk.Gui/LicenseWindow.xaml
NHẠY CẢM (bản quyền): src/TsuDisk.Gui/LicenseWindow.xaml.cs
NHẠY CẢM (bản quyền): tests/TsuDisk.Core.Tests/LicenseTests.cs
kiem-tai-khoan-may: 6/72 tệp nhạy cảm - KHÔNG Approve thay, chờ chủ dự án (ADR-0005 2.3).
```

`scripts/kiem-tai-khoan-may.sh` dòng 53.

## 4. Bài học rút ra

- Phân loại theo tiền tố basename dễ bắt nhầm khi một từ vừa là tên tệp pháp lý vừa là thuật ngữ miền (license = giấy phép phần mềm và
  giấy phép Pro). Khớp tên đầy đủ hoặc loại đuôi mã nguồn.
- Nhãn lý do sai làm người duyệt đánh giá sai mức rủi ro dù kết luận "nhạy cảm" có thể vẫn đúng.

## 6. Tiêu chí xong

- Tệp mã nguồn `License*.cs` không còn bị gọi là "bản quyền"; tệp ghim khoá `.tsulic` có nhãn riêng; có test.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `kiem-tai-khoan-may.sh` bỏ qua mã nguồn `License*`, `Notice*`; ba ca test. Nhóm khoá `.tsulic` không làm vì Pro đã gỡ (ADR-0030).
- **Ngày**: 23/12/2026
- **Ghi chú cho phiên gửi**:
