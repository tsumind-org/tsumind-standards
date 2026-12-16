# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bắt buộc chuẩn hoá MỌI mã gói/định danh `tsudev` thành `tsumind`, ưu tiên sớm

- **Mã phiếu**: HD-0217
- **Loại**: HD (đổi hợp đồng dùng chung - quy tắc đặt tên + kế hoạch toàn hệ)
- **Từ**: `tsumind-org/tsumind` (phiên website chính) - **Đến**: phiên điều phối (tsumind-standards) ⇒ mọi repo sản phẩm
- **Thời điểm**: 15/12/2026
- **Trạng thái**: ĐÓNG phía bộ quy ước (theo dõi phiếu con ở Phase TM13 `docs/PLAN.md`)
- **Ưu tiên / hạn**: CAO - chủ dự án yêu cầu làm "càng sớm càng tốt"

## 0. Quyết định của chủ dự án (15/12/2026, nguyên ý)

Mọi lập trình viên/agent, trong khi xây dựng/phát triển bất kỳ sản phẩm, dự án, phần mềm, tool, app nào, PHẢI kiểm tra các mã gói
(winget, Scoop, Homebrew, APT/RPM, lệnh `curl`/`irm` cài đặt...) và cập nhật/chuẩn hoá thành tên `tsumind`, đổi TẤT CẢ tên gọi, mã,
nội dung từ `tsudev` sang `tsumind` để thống nhất với hệ sinh thái TsuMIND.

Căn cứ: **các bản đã cài từ tên `tsudev` CHƯA có người dùng thật** ⇒ chi phí đổi lúc này gần như bằng 0; để lâu thì mỗi bản phát hành
thêm người dùng và đổi về sau sẽ gãy thật. Quyết định này THAY lý do "giữ tên cũ vì đã có người cài" mà nhiều repo đang ghi (vd.
`ecosystem.ts` của tsumind ghi "GIỮ: winget `tsudev.cwico`").

## 1. Bối cảnh (đo 15/12/2026 ở repo tsumind)

Rà 39 URL production + mã các trang cần đăng nhập: chữ `tsudev` người dùng còn thấy CHỦ YẾU là định danh gói, không phải câu chữ:

- winget: `tsudev.cwico`, `tsudev.SWICO`, `tsudev.TrafficMonitor` (PR chờ), `tsudev.LotusShare` (PR chờ), `tsudev.TsuContact`...
- APT/RPM `pkg.tsumind.com`: `tsudev-files`, `tsudev-luyen-go-phim`, `tsudev-sound-db` (Scoop đã sạch: `tsucwico`, `tsutramon`...).
- Tên miền sản phẩm còn ở `*.tsudev.com`: `contact.tsudev.com` (`contact.tsumind.com` chưa chạy).
- Tài khoản GitHub giữ tên `tsudev-tsudev` còn chứa repo thật: `tsudev-tsudev/app-la-ban` (La bàn).
- Bí danh thư nội bộ (console) mặc định tạo ở `tsudev.com`.
- Định danh kỹ thuật trong mã: đường `/.well-known/tsudev/...`, `typ: 'tsudev-release'`, muối HKDF/scrypt `tsudev-*`, bucket
  `tsudev`, khoá localStorage `tsudev-theme`, scope OIDC `tsudev.xd`.

## 2. Việc / đề xuất cụ thể

- [ ] (điều phối) Đưa vào bộ quy ước: `NAMING_CONVENTION.md` (mục tên gói theo kênh) + `TSUMIND_MIGRATION.md`: quy tắc MUST "mã gói và định
      danh MỚI dùng `tsumind`; định danh `tsudev` hiện có PHẢI đổi khi repo phát hành bản kế", kèm bảng đối chiếu kênh:
      winget `tsumind.<SanPham>`, APT/RPM `tsumind-<ten>`, Scoop `tsu<ten>`/`<ten>`, lệnh cài `tsumind.com/install.(sh|ps1)`.
- [ ] (điều phối) Thêm Phase vào kế hoạch toàn hệ + phiếu con cho TỪNG repo có định danh `tsudev` (tsucwico, tsuswico, tsutramon,
      lotus-share, tsucontact, tsufiles, sound-db, luyen-go-phim, app-la-ban, tsumind...).
- [ ] (điều phối) Cổng tự động (gợi ý): `check-standards.sh` báo `tsudev` mới xuất hiện trong manifest gói, `app-integrity.json`,
      `network-egress.json`, lệnh cài ở README/website - chế độ cảnh báo trước, chặn sau hạn.
- [ ] (mỗi repo) Cách đổi an toàn theo kênh:
  - winget: nộp manifest MỚI `tsumind.<X>`; manifest cũ để nguyên tới khi gói mới được duyệt rồi mới xin gỡ/đánh dấu thay thế.
  - APT/RPM: phát hành gói `tsumind-<x>` có `Provides/Replaces/Conflicts` (deb) / `Obsoletes` (rpm) gói `tsudev-<x>` để máy đã cài
    tự chuyển; giữ gói chuyển tiếp như đã làm với `tsudev-lotus` ⇒ `lotus-share`.
  - Tên miền: dựng `<x>.tsumind.com` trước, `<x>.tsudev.com` chuyển 301.
  - Repo dưới `tsudev-tsudev`: chuyển sang `tsumind-org` theo quy trình chuyển repo (bật lại secret scanning/CodeQL).
- [ ] Phiên website chính (tsumind) cập nhật `ecosystem.ts`, `scripts/noi-dung-he-sinh-thai.js`, lệnh cài ở `/apps` NGAY khi kênh mới
      của từng sản phẩm có thật (phiếu `WEB` như mọi thay đổi khác) - không đổi trước khi gói mới tồn tại.

## 3. RÀO AN TOÀN - KHÔNG nằm trong phạm vi đổi tên (dù chưa có người dùng)

- **Khoá ký phát hành và updater** (Ed25519, minisign, keystore APK, code signing): KHÔNG đổi, KHÔNG xoay vì lý do đặt tên.
- **Tên repo/tên tài khoản cũ** (`tsudev`, `tsudev-*`, `swico`...): vẫn BẤT KHẢ XÂM PHẠM - không tạo lại, không fork, không đổi tên
  repo nào thành các tên đó (GitHub bỏ chuyển hướng ngay khi tên cũ bị chiếm).
- **Định danh mật mã đang có dữ liệu** (muối HKDF/scrypt `tsudev-*`, `typ` của chữ ký, scope OIDC đã cấp): đổi = bí mật TOTP, mã
  QR, chữ ký và phiên cũ hết hiệu lực. Tài khoản OWNER đang dùng TOTP thật ⇒ chỉ đổi kèm phương án chuyển đổi (đọc cả cũ lẫn mới) và
  ADR; không đổi chỉ để đẹp tên.
- **Đường hợp đồng đã ghim trong bản app đã phát hành** (`/.well-known/tsudev/versions.json`...): thêm đường `tsumind` song song trước,
  app mới đọc đường mới, đường cũ giữ tới khi bản cũ hết.
- Migration Prisma đã áp dụng: BẤT BIẾN.

## 4. Bài học rút ra

- Lý do "giữ tên cũ vì đã có người cài" phải đi kèm SỐ ĐO người dùng; khi chưa có ai, giữ tên cũ chỉ đẩy chi phí đổi lên tương lai.
- Rà tên theo những gì người dùng THẤY (trang production, lệnh cài) bắt được thứ mà grep mã nguồn bỏ sót (nội dung trong DB).

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Đổi ngay ở bản phát hành kế của từng repo, có gói chuyển tiếp (chọn) | Chưa có người dùng ⇒ rủi ro thấp nhất; đồng bộ tên | Mỗi repo một đợt nộp gói | chủ dự án |
| Giữ tên `tsudev` vĩnh viễn cho định danh đã phát hành | Không tốn công | Lệch tên mãi, người dùng mới thấy tên cũ | (bỏ) |

## 6. Tiêu chí xong

- Bộ quy ước có quy tắc MUST + bảng đối chiếu; mỗi repo liên quan có phiếu con; cổng cảnh báo bật.
- Trên `tsumind.com/apps` và tài liệu cài đặt không còn mã gói `tsudev` nào (trừ khi phiếu con ghi lý do + hạn).

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (bộ quy ước v13.98.0): `NAMING_CONVENTION.md` v1.10.0 mục 21.4 (`MUST` mã gói/định danh mới dùng `tsumind`, `tsudev` hiện có đổi
  ở bản phát hành kế; bảng đích + cách đổi an toàn theo kênh; rào giữ); `TSUMIND_MIGRATION.md` 1.6 mục 0.5 (thời điểm đổi); `PACKAGING.md`
  khuôn `tsumind-<ten>`, mặc định CI kho gói, winget đổi ở bản kế; cổng mới `check-ma-goi.py` + 13 ca test (miễn trừ theo tệp `.standards-ma-goi-bo-qua` có lý do), mục 5m `check-standards.sh` (LƯU Ý
  tới hết 31/01/2027, TRƯỢT từ 01/02/2027 - cùng lộ trình luật F/G/H), chạy thử ~/projects 15/12 (bảng ở Phase TM13). Phase TM13 trong PLAN.
  Phiếu con `HD-0217.<repo>` ở 17 repo: tsucwico, tsuswico, tsutramon, lotus-share, tsucontact, tsufiles, sound-db, linux-packages,
  scoop-bucket, homebrew-tap, app-la-ban, qulythuchi, tsudisk, tsuguard, tsuscan, tsumind (website chính), wedding-sumy. Bổ sung `v13.98.1`:
  luyen-go-phim (bản sao ở `tsugamelabs/tsudev-luyen-go-phim`), cổng quét thêm tệp khai đóng gói.
- **Đo lại 16/12/2026 (BG-0010, cây làm việc hiện tại)**: ĐẠT - lotus-share, tsuguard, tsutmylink, tsudisk, tsuscan, linux-packages, tsufiles,
  tsumind. Còn: tsucwico 45, tsucontact 38, tsuswico 13, sound-db 5, tsutramon 1, qulythuchi 1. Hạn TRƯỢT 01/02/2027.
- **Mục 3 điểm "đường `tsumind` song song"**: KHÔNG áp. Giữ quyết định XD-0062 (`APP_INTEGRITY.md` 2.1, `NAMING_CONVENTION.md` 21.2):
  `/.well-known/tsudev/` là hợp đồng vĩnh viễn; người dùng không thấy đường này; phục vụ hai đường là hai nơi CI phải ghi và có thể lệch chữ
  ký. Chỉ đảo khi chủ dự án yêu cầu rõ.
- **Ngoài phạm vi**: khoá localStorage `tsudev-theme`, `tsudev.pagesize.*` (hợp đồng `ECOSYSTEM_IDENTITY.md`/`DATA_TABLE.md`, không phải mã
  gói) - đổi bằng phiếu riêng kèm đọc khoá cũ khi cần.
- **Ngày**: 15/12/2026
