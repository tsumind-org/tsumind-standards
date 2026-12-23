# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Mọi phiên phải kiểm hồ sơ bảo mật/chứng nhận của dự án và tự nộp OpenSSF khi chưa có

- **Mã phiếu**: HD-0014 (`HD` hợp đồng dùng chung - đổi quy ước áp mọi repo; yêu cầu trực tiếp của chủ dự án)
- **Từ**: `tsumind-org/scoop-bucket` (phiên `scoop-bucket`) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 04/12/2026
- **Trạng thái**: ĐÓNG (23/12/2026, `v13.124.0`)
- **Ưu tiên / hạn**: cao - chủ dự án yêu cầu đưa vào bộ quy ước
- **AKB**: `scoop-bucket#LES-20261204-2028-7ab4` (bẫy liên quan khi soạn hồ sơ)

## 1. Bối cảnh

Phiên `scoop-bucket` vừa làm xong phiếu HH1: soạn hồ sơ, tạo hồ sơ bestpractices.dev **17475**, nộp khi chủ dự án ủy quyền ⇒ **passing**
100%. Ngay sau đó chủ dự án (04/12/2026) yêu cầu nguyên văn ý:

> Bổ sung vào bộ quy ước/nguyên tắc của hệ sinh thái TsuMIND để mọi lập trình viên/agent khi xây dựng và phát triển dự án/project thì phải
> kiểm tra project đã có các chứng chỉ/chứng nhận/hồ sơ bảo mật và an toàn thông tin hay chưa (ví dụ khi agent thực hiện xây dựng/phát triển
> dự án thì sẽ kiểm tra dự án đã có hồ sơ OpenSSF được nộp và phê duyệt hay chưa, nếu hồ sơ OpenSSF chưa từng nộp/phê duyệt thì agent phải tự
> thực hiện nộp hồ sơ).

Hiện ADR-0012 mục 2.5 (a) chỉ cho agent bấm nộp khi chủ dự án **ủy quyền cho từng repo/kênh**; yêu cầu mới là ủy quyền chung cho C1.

## 2. Việc / đề xuất cụ thể

- [ ] ADR (mới hoặc sửa ADR-0012 mục 2.5): **chủ dự án ủy quyền chung** - với C1 OpenSSF Best Practices (miễn phí, tự chứng nhận, sửa lại
      được) agent ĐƯỢC tự tạo + điền + nộp ở mọi repo Public, không cần ủy quyền từng repo. Giữ nguyên rào chắn: chỉ khai đúng sự thật có
      bằng chứng trên `main`, MUST chưa đạt ⇒ làm cho đạt trước (PR riêng), 👤 vẫn tự đăng nhập/2FA; tuyên bố pháp lý, có phí, danh tính,
      nhãn hiệu/bản quyền ⇒ vẫn 👤 bấm.
- [ ] `CERTIFICATION.md` + `AGENT_PROTOCOL.md` (bước mở phiên/đầu Phase): **MUST kiểm hiện trạng hồ sơ** của repo khi xây dựng/phát triển:
      `## Kế hoạch huy hiệu` có chưa; C1 tra `https://www.bestpractices.dev/projects.json?url=<repo_url>` (rỗng ⇒ chưa có hồ sơ; có ⇒ xem mức
      `badge_level`); C2 Scorecard; các mục khác theo loại sản phẩm. Chưa có / chưa đạt passing ⇒ agent tự làm trọn quy trình mục 4 tới khi nộp.
- [ ] Cổng `check-standards.sh` (gợi ý): nhắc khi repo Public chưa có `docs/certification/openssf-best-practices.json` hoặc README chưa có
      huy hiệu `bestpractices.dev/projects/<id>/badge`.
- [ ] Sổ `CERTIFICATION.md` mục 6: thêm dòng `scoop-bucket | 17475 | passing (04/12/2026)`.
- [ ] Phát hành phiên bản bộ quy ước + phiếu con tới các repo nếu cần; cập nhật khối quy tắc trong `~/.claude/CLAUDE.md` (phiên điều phối).

## 3. Bằng chứng

- Hồ sơ: https://www.bestpractices.dev/projects/17475 - passing 100%, silver 13%.
- scoop-bucket PR #54 (`2a58fd1`, tệp hồ sơ + CONTRIBUTING/SECURITY/mẫu Issue), PR #55 (`ae9496a`, ghi id), PR gắn huy hiệu (sau phiếu này).
- Kết quả nộp nguyên văn: `CONGRATULATIONS on earning a passing badge!`

## 4. Bài học rút ra

- Trên form, `version_semver` và `version_tags` KHÔNG có lựa chọn N/A ⇒ repo kiểu "rolling" (bucket, manifest) phải khai `Unmet` (SUGGESTED,
  không chặn passing). Công cụ `bp-wsl.cjs fill` báo `thiếu ô: [...:N/A]` khi gặp chuyện này - nên ghi vào mẫu/README công cụ.
- Văn xuôi trong hồ sơ có chữ "copyright"/"trademark" kích hoạt cổng `Bảo vệ bản quyền` (khớp không phân biệt hoa/thường); tên tài khoản
  chứa tên cũ (`tsumind-tsudev`) bị `check-naming` STRICT bắt - chạy kiểm tên trên máy đúng env CI.
- Hồ sơ trình duyệt BP chỉ một tiến trình một lúc (`exitCode=21`): nhiều phiên làm HH1 cùng lúc ⇒ đợi tiến trình kia kết thúc rồi chạy lại.
  Nếu áp yêu cầu "tự nộp" cho mọi repo, nên có khoá/hàng đợi cho công cụ.

## 6. Tiêu chí xong

ADR + `CERTIFICATION.md`/`AGENT_PROTOCOL.md` có quy tắc kiểm hồ sơ và ủy quyền nộp chung cho C1; sổ mục 6 có 17475; phiên bản bộ quy ước
phát hành; nhắn lại phiên `scoop-bucket`.

## 7. Kết quả (phiên nhận điền)

**Kết quả 23/12/2026**: ADR-0012 mục 2.5 có ủy quyền chung nộp OpenSSF cho repo Public; `AGENT_PROTOCOL.md` mục 2 bắt kiểm hồ sơ khi mở Phase; sổ `CERTIFICATION.md` mục 6 đã có 17475. KHÔNG LÀM: nhắc trong `check-standards.sh`, vì cổng chạy ngoại tuyến không biết repo Public hay hồ sơ đã đạt chưa.
