# ADR-0043: Danh tính chủ sở hữu - tên commit, dòng bản quyền, email liên hệ

- **Trạng thái**: ĐÃ CHẤP NHẬN - chủ dự án chốt 22/12/2026 (phiếu `HD-0243`, trước là HD-0242), ủy quyền thực hiện 23/12/2026; mục 3 sửa 23/12/2026 (`v13.124.0`)
- **Ngày**: 23/12/2026
- **Sửa**: [ADR-0032](0032-tac-gia-commit-la-chu-du-an.md) mục 2.1 (chỉ `user.name`), `ECOSYSTEM_IDENTITY.md` mục 2.3 và 3
- **Không thay**: email tác giả commit, vai trò tài khoản, khoá ký (ADR-0032), tên nhà phát hành trong gói đã phát hành

## 1. Bối cảnh

Rà 43 repo ngày 22/12/2026: hơn 20 biến thể tên tác giả trong lịch sử, dòng bản quyền mỗi repo một kiểu (`TsuMIND`, `tsudev`, `TsuDev`), nhiều tệp còn
`tsudev.com`. Repo đặt `user.*` riêng âm thầm đè cấu hình chung.

## 2. Quyết định

> **Tạm dừng áp dụng dòng bản quyền và trường tác giả** (23/12/2026): phiếu HD-0246 đề nghị chỉ ghi `TsuMIND`. Repo con chưa sửa hai mục này cho tới khi có bản quy ước chốt lại.

| Mục | Giá trị |
| --- | --- |
| Tác giả commit (`user.name`) | `TsuMIND` (thay `Tsu MIND`), đặt toàn cục |
| Email commit | giữ noreply của `nguyentrangtinhsu` (ADR-0032) |
| Dòng bản quyền trong `LICENSE`, `NOTICE`, siêu dữ liệu bản cài | `Copyright (c) <năm> Nguyễn Trang Tình Sử (TsuMIND)` |
| Dạng không dấu, khi công cụ chỉ nhận ASCII | `Copyright (c) <năm> Nguyen Trang Tinh Su (TsuMIND)` |
| Trường tác giả (`authors` Cargo, `author` npm, `<Authors>` .csproj) | `Nguyễn Trang Tình Sử (TsuMIND) <email liên hệ>` |
| `Company`, `Publisher` | giữ `TsuMIND` |
| Email liên hệ công khai | `info@tsumind.com` **sau khi** phiếu XD-0089 (`tsumind-infra`) báo nhận được thư; trước đó dùng `contact@tsumind.com` |
| Chân trang website | giữ `© {năm} TsuMIND` (tên thương hiệu) |

1. Repo `MUST NOT` đặt `user.name`/`user.email` riêng. Kiểm: `git config --local --get user.name` rỗng.
2. **`MUST NOT` đổi `Publisher` của gói đã phát hành** ngoài đợt chuyển đổi có kế hoạch: Windows và winget coi là ứng dụng khác.
3. **Mã của người khác giữ nguyên dòng bản quyền gốc.** Repo fork (LocalSend, Filee, TrafficMonitor...) chỉ **thêm** dòng của mình cho phần mình viết, không thay, không xoá.
4. Không đổi loại giấy phép. Không viết lại lịch sử commit cũ.
5. `MUST NOT` công bố `info@` ở bất cứ đâu trước khi địa chỉ nhận được thư (`EMAIL.md` mục 4).

## 3. Ngoại lệ: repo của UBND

**Chủ dự án chốt 23/12/2026** (xác nhận trong phiên bộ quy ước), thay cho câu trả lời ngày 22/12 trong phiếu HD-0243:

1. Repo của UBND (`xanuicam/*`, `dieuhanhcongviecxanuicam/*`) giữ dòng bản quyền `Copyright (c) <năm> UBND xã Núi Cấm`. `MUST NOT` thay bằng tên chủ dự án hay `TsuMIND`.
2. Trường tác giả trong tệp kê khai của các repo đó cũng ghi `UBND xã Núi Cấm`.
3. Tên và email commit vẫn theo mục 2: đó là danh tính người thực hiện, không phải chủ sở hữu bản quyền.
4. `quansu-xanuicam` đang ghi "Ban Chỉ huy quân sự xã Núi Cấm, tỉnh An Giang": giữ nguyên tới khi chủ dự án quyết riêng.
5. Hệ UBND tự quản quy tắc (ADR-0041 mục 2 điểm 9); cổng kiểm của bộ quy ước không ép.

## 4. Hệ quả

- (+) Một danh tính cho mọi repo của TsuMIND; dòng bản quyền nêu tên người, dùng được khi cần chứng minh quyền.
- (-) Tên thật của chủ dự án xuất hiện công khai trong các repo đó, đúng ý chủ dự án.
- (-) Repo con phải mở PR sửa `LICENSE`; PR này thuộc làn C (rà độc lập).

## 5. Phương án đã loại

- **Đổi luôn `Publisher`**: gãy đường nâng cấp của app đã cài.
- **Cổng kiểm chặn merge ngay**: repo fork và repo UBND sẽ báo nhầm; rà bằng phiếu trước, thêm cổng sau khi các repo đã sửa xong.
