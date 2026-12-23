# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Chuẩn danh tính chủ sở hữu toàn hệ: tên commit TsuMIND, bản quyền có tên pháp lý, email liên hệ info@tsumind.com

> **Mã mới (ADR-0017)**: HD-0243 - thay mã trùng `HD-0242` (sổ đã cấp HD-0242 cho phiếu kênh GitHub của TsuLich); phiếu XD-0089 ở
> `tsumind-infra` nhắc HD-0242 là nói phiếu này.

> **Đính chính 23/12/2026 (HD-0246)**: chủ dự án quyết dòng bản quyền chỉ ghi `TsuMIND`, bỏ tên thật. Điểm 2 và 3 mục 1 dưới đây HẾT hiệu lực.

- **Mã phiếu**: HD-0243
- **Từ**: ubnd (`xanuicam/ubnd`, phiên khôi phục sau cài lại máy 22/12) - **Đến**: tsumind-standards (rồi phiếu con `HD` tới mọi repo)
- **Thời điểm**: 18:30 22/12/2026
- **Trạng thái**: ĐANG LÀM (quy ước xong ở `v13.121.0`; chờ phiếu con của từng repo và XD-0089)
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu (22/12/2026) chuẩn hoá chuyên nghiệp, thống nhất danh tính chủ sở hữu trên máy và MỌI dự án (TsuMIND và UBND), và CHỐT:

1. Tên tác giả commit: **`TsuMIND`** (viết liền) - thay `Tsu MIND` của ADR-0032 mục 2.1. Email giữ noreply của `nguyentrangtinhsu`.
2. Dòng bản quyền: **`Copyright (c) <năm> Nguyễn Trang Tình Sử (TsuMIND)`** - thay `Copyright (c) {năm} TsuMIND` của `ECOSYSTEM_IDENTITY.md` 2.3.
3. Tên thật có dấu xác nhận: **Nguyễn Trang Tình Sử**; dạng không dấu (nơi chỉ nhận ASCII): `Nguyen Trang Tinh Su`. Biệt danh `TsuMIND` / `tsumind`.
4. **Mọi dự án kể cả UBND** (`xanuicam/*`, `dieuhanhcongviecxanuicam/*`) do một mình chủ dự án xây dựng: bản quyền thuộc chủ dự án (thay
   `Copyright (c) UBND xã Núi Cấm`, `"author": "UBND xã Núi Cấm"`).
5. Email liên hệ công khai chính thức: **`info@tsumind.com`** (hộp thư chưa tồn tại - phiếu XD-0089 gửi tsumind-infra dựng).

Kiểm kê chỉ đọc toàn máy (43 repo): `~/projects/BAO_CAO_DANH_TINH_CHU_SO_HUU.md`. Hơn 20 biến thể tên tác giả trong lịch sử, gmail cá nhân lộ ở repo
Public, còn `Publisher: tsudev/TsuDEV`, `PublisherUrl: https://tsudev.com`, `contact@tsudev.com` trong tệp kê khai.

## 2. Việc / đề xuất cụ thể

1. ADR mới (hoặc sửa ADR-0032 2.1): `user.name` = `TsuMIND`; giữ email noreply `nguyentrangtinhsu`; ghi rõ ký commit SSH bật TOÀN CỤC trên máy
   (khoá `~/.ssh/tsumind_ky_commit_ed25519`, đã đăng ký Signing Key trên `nguyentrangtinhsu` - đo 22/12); repo KHÔNG đặt `user.*` riêng.
   Cập nhật hook `phase-context.py` (`danh_tinh_git`) nếu nó so chuỗi tên.
2. `ECOSYSTEM_IDENTITY.md` 2.3 (và mọi mẫu `LICENSE`/`NOTICE`/metadata bản cài trong `docs/templates/`): dòng bản quyền mới; trường tác giả
   (`authors` Cargo, `author` npm, `<Authors>` .csproj) = `Nguyễn Trang Tình Sử (TsuMIND) <info@tsumind.com>` hoặc dạng ASCII khi công cụ đòi.
   `Company`/`Publisher` GIỮ `TsuMIND` (đổi Publisher của gói đã phát hành làm Windows/winget coi là ứng dụng khác - chỉ sửa ở đợt TM7 có kế hoạch).
3. `EMAIL.md` 3.1: thêm `info@tsumind.com` là địa chỉ liên hệ công khai chính (sau khi XD-0089 xong); `contact@` giữ nhận.
4. Cổng kiểm mới (gợi ý): quét tệp kê khai/giấy phép báo `tsudev.com`, `TsuDEV`, `Tsu MIND`, `UBND xã Núi Cấm` ở trường tác giả/bản quyền.
5. Sinh phiếu con `HD` cho từng repo (gồm 6 repo UBND) sửa `LICENSE`/`NOTICE`/metadata của repo mình trong PR riêng qua CI.
   KHÔNG viết lại lịch sử commit cũ (ADR-0032 2.1).
6. Riêng `b4djl1h-cmdb`: 230 commit cũ tác giả `Claude` - chỉ ghi nhận; viết lại lịch sử cần chủ dự án duyệt riêng (chưa duyệt).

## 3. Bằng chứng

- Đã áp ở máy (22/12, phiên ubnd): `git config --global user.name TsuMIND`, ký SSH toàn cục; gỡ `user.*` riêng ở `b4djl1h-cmdb` (đang là `Claude`),
  `tsusync`, `ubnd-ttpvhcc-qr` (`tsudev-tsudev`), `ubnd-ap-an-hoa` (`dieuhanhcongviecxanuicam`), `quansu-xanuicam` (`To cong nghe so`), `mieubathuong`
  (`lichsuhomnay`). Ký thử: `Good "git" signature for <noreply nguyentrangtinhsu> with ED25519 key SHA256:4GEzLLXg...`.
- Câu trả lời của chủ dự án: hộp hỏi trong phiên ubnd 22/12/2026.

## 4. Bài học rút ra

- Đặt `user.*` riêng trong repo âm thầm đè chuẩn toàn cục (một repo đã ghi tác giả `Claude` cho 230 commit). Chuẩn nên cấm cấu hình riêng và
  có cổng kiểm `git config --local --get user.name` rỗng.
- Sau cài lại máy, cấu hình git cục bộ của repo mất theo bản clone mới: cấu hình ký phải đặt TOÀN CỤC thì mới không bị rơi.

## 6. Tiêu chí xong

ADR/tài liệu đã sửa và phát hành bản bộ quy ước mới; phiếu con gửi đủ mọi repo; `EMAIL.md` có `info@tsumind.com` sau XD-0089.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: ADR-0043; sửa ADR-0032 mục 2.1, `ECOSYSTEM_IDENTITY.md`, `EMAIL.md`, `AGENT_PROTOCOL.md`, mẫu `templates/cloud/`, `LICENSE` repo này. Hook
  `phase-context.py` chỉ so email nên không phải sửa. Cổng kiểm (việc 4) chưa làm: thêm sau khi các repo sửa xong để khỏi báo nhầm repo fork.
- **Ngày**: 23/12/2026
- **Ghi chú cho phiên gửi**: repo UBND áp dụng qua phiếu của từng repo (ADR-0043 mục 3).
- **Phiếu con**: đã đặt 25 phiếu `HD-0243.<repo>` ở `logs/handover/` của các repo còn dòng cần sửa. Chưa đặt được ở `ubnd`, `ubnd-ap-an-hoa`, `quansu-xanuicam`,
  `tsumind-luyen-go-phim-releases` (không có thư mục phiếu); ba repo đầu nhắn phiên điều phối UBND. `ubnd-ttpvhcc-qr` đã đổi ở #92.
- **SỬA 23/12/2026 (chủ dự án)**: mục 1 điểm 4 của phiếu KHÔNG còn hiệu lực. Repo UBND là ngoại lệ, giữ `Copyright (c) <năm> UBND xã Núi Cấm` (ADR-0043 mục 3); phiên ubnd
  đưa `ubnd-ttpvhcc-qr` về tên đơn vị. Không repo UBND nào có phiếu con HD-0243.
- **HD-0246**: đính chính ở đầu phiếu do phiên tsumind ghi; phiên bộ quy ước đang chờ chủ dự án xác nhận nên ADR-0043 mục 2 chưa đổi. Phần bản quyền của 25 phiếu con đã tạm dừng.
