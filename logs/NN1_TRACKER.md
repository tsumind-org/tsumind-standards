# NN1_TRACKER.md - Theo dõi phiếu con NN1 (ngôn ngữ mạnh, nền tảng theo giai đoạn, website riêng)

> Nguồn: phiếu [`20261202-NN1`](handover/20261202-NN1_ngon-ngu-manh-nen-tang-theo-giai-doan-website-rieng.md); bộ quy ước `v11.0.0` + `v11.1.0`.
> Phiếu con: `logs/handover/20261202-NN1_ngon-ngu-manh-nen-tang-theo-giai-doan-website-rieng.md` **của từng repo** (đặt 02/12/2026, chưa
> commit ở repo đó - phiên repo commit). Phiên điều phối cập nhật bảng khi repo điền mục 7 phiếu hoặc nhắn. Cột "Website (máy)" và
> "ARCHITECTURE" đo bằng thư mục trên máy lúc phát phiếu - chưa phải kết luận về website đang chạy.

Không phát: `linux-packages`, `scoop-bucket`, `homebrew-tap`, `tsudev-org-dotgithub` (kho gói/cấu hình), `tsumind-infra` (hạ tầng),
`tsusync` (ngừng), repo UBND/khách (ngoài hệ).

## Bảng

| Repo | Loại | Website (máy) | ARCHITECTURE | GĐ1 → GĐ2 → GĐ3 / đang ở | Kiểu hero + bố cục | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- |
| `tsucwico` | sản phẩm | `website/` | chưa | - | - | MỞ - đã phát phiếu |
| `tsuswico` | sản phẩm | `website/` | có | - | - | MỞ - đã phát phiếu |
| `tsucontact` | sản phẩm | `website/` | có | - | - | MỞ - đã phát phiếu |
| `tsutramon` | sản phẩm | `website/` | có | - | - | MỞ - đã phát phiếu |
| `tsudisk` | sản phẩm | `website/` | có | - | - | MỞ - đã phát phiếu |
| `tsufiles` | sản phẩm | `website/` (Worker) | có | Windows (+ CLI Win/Linux) → Linux → macOS / GĐ1 (Linux đã phát hành giữ nguyên; macOS dừng ở 2.4.1 tới Q1/2027, không thêm CI macOS) | `files.tsumind.com`: hero "bảng thao tác" (chữ lớn trái + bảng tải về thao tác được, nền quy-dao); hero → ảnh app → Ba bước → Tính năng → định dạng → lưới ảnh → Riêng tư → Mã nguồn → ủng hộ | phiếu đã xử lý (PR tsufiles#174); website (báo 02/12, tsufiles-c8): đủ /privacy/, /terms/, FAQ, khối nền tảng, JSON-LD, hreflang vi (chưa en); check:perf chờ duyệt PR tsufiles#189; NN1-B (5.2) còn mở; từ v12.0.0 thêm UT1/NB1R |
| `tsuscan` | sản phẩm | chưa thấy thư mục | có | Android + Windows → Linux + Web/PWA → iOS + macOS / GĐ1 (giữ CI iOS có sẵn, 5.3 điểm 4) | hero thanh trượt trước/sau: ảnh chụp lệch ↔ ảnh nắn phẳng có lớp chữ OCR | phiếu đã nhận (PR tsuscan#17); khoảng trống 5.2 ⇒ Phase S1 |
| `tsuguard` | sản phẩm | chưa có (Phase PW) | có | Windows (+ CLI/daemon Linux/WSL) → Linux (khay) → macOS / trước GĐ1 | `guard.tsumind.com`: hero bản chạy thử tương tác (terminal mô phỏng `git push` bị chặn); tính năng = dòng thời gian vòng đời một secret | ĐÓNG 02/12 (commit cục bộ `408eda5`, repo chưa có remote); khoảng trống 5.2 ⇒ Phase PN |
| `lotus-share` | sản phẩm | `website/` | có (cổng GĐ2) | Windows + Android → Linux → macOS/iOS / GĐ1 (Linux AppImage/APT/RPM + macOS .dmg đã phát hành giữ nguyên; iOS .ipa thử, giữ `apple.yml`) | `lotus.tsumind.com`: hero ảnh chụp app lớn tràn phải (bố cục trinh-dien, cánh sen tĩnh, 0 JS); hero → Ba bước → Tính năng (lưới thẻ) → Riêng tư → Mã nguồn mở → hệ sinh thái | ĐÓNG 02/12 (PR lotus-share#138 `cf4cd826`); khoảng trống ⇒ Phase NN1b (5.2) + NN1c (5.1) |
| `sound-db` | sản phẩm | `apps/web/` | có | - | - | MỞ - đã phát phiếu |
| `qulythuchi` | sản phẩm | chưa thấy thư mục | có | - | - | MỞ - đã phát phiếu |
| `app-la-ban` | sản phẩm | `web/` | chưa | - | - | MỞ - đã phát phiếu |
| `tsu2015` | website bảo tàng số | cả repo là website | chưa | - | - | MỞ - đã phát phiếu |
| `tsugamelabs/tsudev-chu-chim-vo-canh` | trò chơi | `web/` | chưa | - | - | MỞ - đã phát phiếu |
| `tsugamelabs/tsudev-lat-manh-ghep` | trò chơi | `web/` | chưa | - | - | MỞ - đã phát phiếu |
| `tsugamelabs/tsudev-noi-hinh-giong-nhau` | trò chơi | `web/` | chưa | - | - | MỞ - đã phát phiếu |
| `tsugamelabs/tsudev-xin-chao-nui-cam` | trò chơi | `web/` | chưa | - | - | MỞ - đã phát phiếu |
| `tsugamelabs/tsudev-luyen-go-phim` | trò chơi | `web/` | chưa | - | - | MỞ - đã phát phiếu |
| `tsugamelabs/tsudev-nuicam3d` | trò chơi | chưa thấy thư mục | chưa | - | - | MỞ - đã phát phiếu |
| `tsulink` | thư viện | không áp dụng | chưa | - | - | MỞ - đã phát phiếu |
| `tsudev-ui-flutter` | thư viện | không áp dụng | chưa | - | - | MỞ - đã phát phiếu |
| `tsugamelabs/tsudev-game-kit` | thư viện trò chơi | không áp dụng | chưa | - | - | MỞ - đã phát phiếu |
| `tsudev` | website gốc (`tsumind.com`) | cả repo là website | chưa | - | - | PH3 + WEB1 ĐÓNG 03/12 (PR tsumind#455, `/apps` theo ADR-0009). Đối chiếu lượt đầu: website `*.tsumind.com` chạy - tramon, cwico, swico, qulythuchi, files (tên cũ 301); lotus cả hai tên 200 (chưa 301); sound, disk, contact chưa có `*.tsumind.com`; La bàn còn `/og.png` (phiếu `20261203-XD1` cho app-la-ban). Cổng `og-image.png`: KHÔNG LÀM ở `check-standards.sh` (03/12, phiếu KN1 - cổng chạy trước bản dựng, không biết thư mục dựng của từng repo) ⇒ phiên website chính kiểm `curl -I <web>/og-image.png` = 200 khi đối chiếu |

## Đối chiếu bố cục (không trùng lặp)

Điền khi repo khai: hai website cùng kiểu hero ⇒ kiểm bố cục khối tính năng; trùng cả hai ⇒ phiếu cho repo đến sau đổi bố cục
(`PRODUCT_POLICY.md` 5.1 điểm 3).

| Kiểu hero | Repo | Ghi chú |
| --- | --- | --- |
| bản chạy thử tương tác (terminal mô phỏng) | `tsuguard` | khối tính năng = dòng thời gian |
| thanh trượt trước/sau trên ảnh | `tsuscan` | khác kiểu tsuguard - không trùng |
| bảng thao tác (bảng tải về tương tác) | `tsufiles` | khác hai kiểu trên - không trùng |
| ảnh chụp app lớn tràn phải (trinh-dien) | `lotus-share` | khác ba kiểu trên; khối "Ba bước" trùng thứ tự với tsufiles nhưng hero khác ⇒ đạt 5.1 điểm 3 |
| trình diễn + hoạ tiết vòng đồng tâm, trang chủ mẫu C (`trinh-dien` / `vong-dong-tam`) | `app-lich` (TsuLich, `lich.tsumind.com`) | cặp bố cục + hoạ tiết chưa sản phẩm nào dùng (La bàn: `do-luong` + `vong-dong-tam`; lotus/cwico/tramon `trinh-dien` khác hoạ tiết); lớp `tsulich` ở `tokens/products/` từ 19/12/2026 (HD-TZ3MC) |
