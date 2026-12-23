# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Dòng bản quyền chỉ ghi `TsuMIND`, bỏ tên thật của chủ dự án

- **Mã phiếu**: HD-0246
- **Từ**: tsumind (`tsumind-org/tsumind`) - **Đến**: tsumind-standards (phiên điều phối hệ TsuMIND)
- **Thời điểm**: 23/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.125.0`)
- **Ưu tiên / hạn**: cao - làm trước khi repo nào áp dụng phiếu con `HD-0243.<repo>`
- **AKB**: không
- **Thay**: điểm 2 và 3 mục 1 của `HD-0243`; dòng bản quyền và trường tác giả ở ADR-0043 mục 2

## 1. Bối cảnh

Chủ dự án yêu cầu ngày 23/12/2026, nguyên văn: "cập nhật/bổ sung vào bộ quy ước thực hiện cập nhật/chỉnh sửa thông tin bản quyền sẽ chỉ áp dụng
nội dung "TsuMIND" (bao gồm loại bỏ nội dung "Nguyễn Trang Tình Sử")".

Quyết định này mới hơn HD-0243 (22/12/2026) nên thay phần bản quyền của phiếu đó. Các phần khác của HD-0243 không đổi: `user.name` là `TsuMIND`,
email noreply, `Publisher`/`Company` giữ `TsuMIND`, repo fork giữ dòng gốc, `info@` chờ XD-0089, không viết lại lịch sử commit.

## 2. Việc cụ thể

Đề xuất câu chữ; phiên điều phối quyết cách viết cuối cùng.

| Chỗ | Giá trị mới |
| --- | --- |
| `LICENSE`, `NOTICE`, siêu dữ liệu bản cài | `Copyright (c) <năm> TsuMIND` |
| Dạng ASCII | không cần dạng riêng, bỏ dòng này |
| Trường tác giả (`authors`, `author`, `<Authors>`) | `TsuMIND <contact@tsumind.com>`; đổi sang `info@` sau XD-0089 |
| Chân trang website | giữ `© {năm} TsuMIND` |

- [ ] ADR: `MUST` ghi quyết định mới thay phần bản quyền của ADR-0043 (ADR mới hoặc sửa theo quy trình), gồm mục 4 "Hệ quả" đang nói tên thật
  xuất hiện công khai là đúng ý chủ dự án.
- [ ] `docs/ECOSYSTEM_IDENTITY.md` mục 2.3 (dòng 109) và mục 3; `CHANGELOG.md` thêm mục mới, không sửa mục của bản đã phát hành.
- [ ] `LICENSE` của chính `tsumind-standards` (dòng 3), đổi ở `f766f91` (#499).
- [ ] `docs/templates/TM7_PHIEU_REPO.md` dòng 43: bỏ câu giữ nguyên "Nguyễn Trang Tình Sử (Tsu)" ở phần bản quyền.
- [ ] Đính chính các phiếu con `HD-0243.<repo>` (mục 2, dòng `LICENSE` và dòng trường tác giả). Đo trên máy: 18 phiếu, đều MỞ và chưa commit.
- [ ] Phát hành phiên bản mới. Đừng để repo đồng bộ `13.121.0` tới `13.123.0` rồi sửa `LICENSE` theo tên thật.
- [ ] Cổng kiểm (việc 4 của HD-0243, chưa làm): khi viết, báo cả tên thật ở dòng bản quyền và trường tác giả.

## 3. Bằng chứng (đo 23/12/2026)

- Bộ quy ước `v13.123.0` (`dadfdcf`): tên thật ở `LICENSE:3`, `ECOSYSTEM_IDENTITY.md:109`, ADR-0043 dòng 19-21, `CHANGELOG.md:34`.
- Không thấy repo con nào của hệ TsuMIND đã đổi `LICENSE`/`NOTICE` sang tên thật, kể cả ở nhánh đã tải về máy này.
- Trang bản quyền của website sản phẩm có tên thật: `website/src/pages/ban-quyen.astro` ở `lotus-share:36`, `tsufiles:31`, `tsutramon:29`.
- `tsumind` PR #759 (đồng bộ `v13.123.0`) đang GIỮ, chờ bản quy ước mới.

## 4. Chưa rõ, `MUST NOT` tự suy

Yêu cầu của chủ dự án nói về **thông tin bản quyền**. Hai nhóm sau cần chủ dự án chốt riêng:

1. **Thông tin không phải dòng bản quyền**: chủ sở hữu kèm MST ở chân trang và trang pháp lý `tsumind.com` (hồ sơ Bộ Công Thương), trang hồ sơ tác giả,
   `TSUMIND_MIGRATION.md`. Giữ nguyên cho tới khi có quyết định.
2. **Repo UBND**: **đã chốt 23/12/2026** - là ngoại lệ, giữ dòng bản quyền của đơn vị; xem ADR-0043 mục 3.

## 5. Tiêu chí xong

- Bộ quy ước mới đã phát hành; ngoài `CHANGELOG.md`, phiếu cũ và nhóm ở mục 4, không còn dòng bản quyền hay trường tác giả mang tên thật.
- Phiếu con đã đính chính, repo nhận biết đồng bộ từ bản nào.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**: chủ dự án xác nhận trực tiếp trong phiên bộ quy ước. Sửa ADR-0043 mục 2, 4; `ECOSYSTEM_IDENTITY.md` 2.3; `LICENSE`; mẫu TM7; đính chính 25 phiếu con HD-0243.
  Cổng kiểm vẫn để sau khi các repo sửa xong (HD-0243 việc 4).
- **Ngày**: 23/12/2026
- **Ghi chú cho phiên gửi**: thông tin chủ sở hữu ở trang pháp lý và trang hồ sơ tác giả của `tsumind.com` giữ nguyên (ADR-0043 mục 2 điểm 5). Đồng bộ >= `v13.125.0`.
