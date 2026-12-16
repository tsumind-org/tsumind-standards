# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Gỡ mọi liên kết/nút dẫn tới repo và Org GitHub khỏi sản phẩm (bổ sung bộ quy ước)

- **Mã phiếu**: HD-0220
- **Từ**: tsumind-org/tsumind (phiên website chính, theo yêu cầu của chủ dự án) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 16/12/2026
- **Trạng thái**: ĐÃ BAN HÀNH (bộ quy ước v13.99.0) - theo dõi phiếu con ở Phase TM14
- **Ưu tiên / hạn**: CAO - chủ dự án yêu cầu "bắt buộc tuân thủ tuyệt đối"; hạn từng giai đoạn do phiên điều phối đặt
- **Áp cho**: mọi sản phẩm/dự án/tool/app, mọi lập trình viên và agent

## 1. Yêu cầu của chủ dự án (16/12/2026)

1. Loại bỏ mọi liên kết tới repo/Org GitHub trong sản phẩm, gồm đường dẫn và nút bấm, ở nội dung, mô tả, giới thiệu.
2. Mục đích: hạn chế tối đa người ngoài tiếp cận, nhìn thấy, sử dụng, tấn công, sao chép mã nguồn/repo/Org.
3. GIỮ repo/Org ở chế độ Public để dùng các tính năng bảo mật miễn phí của GitHub dành cho repo Public.

## 2. Việc của bộ quy ước

- [x] ADR mới + mục `MUST` trong `PRODUCT_POLICY.md`: bề mặt người dùng thấy (website, app, trang cửa hàng, email, ảnh chụp, mã QR, dữ liệu
      có cấu trúc `sameAs`) `MUST NOT` có liên kết/nút/biểu tượng/địa chỉ chữ tới `github.com/<org>`, `raw.githubusercontent.com`, `*.github.io`.
- [x] Sửa chỗ đang quy định NGƯỢC lại: `PRODUCT_POLICY.md` 3.7.7 (nhãn OPEN "được hiện nút/liên kết tới repo, Releases, số người đóng góp";
      test chặn cần đổi chiều); 3.9 (nút "Mã nguồn", danh sách trắng `github.com/tsumind-org/...`); `PACKAGING.md` (lệnh
      `scoop bucket add ... github.com/...`, catalog `raw.githubusercontent.com`); `APP_INTEGRITY.md` ("website, GitHub Releases").
- [x] Đường thay thế: nút Tải về dùng địa chỉ `tsumind.com`/website sản phẩm; báo lỗ hổng qua email bảo mật; hồ sơ đội ngũ không dẫn GitHub.
- [x] Cổng tĩnh quét bề mặt người dùng thấy, có danh sách miễn trừ đóng kèm lý do, LƯU Ý trước hạn rồi TRƯỢT (cách làm như `check-ma-goi.py`;
      tránh hai lỗ hổng đã ghi ở LO-0043: URL tách ra hằng và miễn trừ không có hạn).
- [x] Phiếu con cho từng repo sản phẩm; áp ở bản phát hành kế.

## 3. Điểm PHẢI xử lý trước khi ban hành (gỡ sai sẽ hỏng sản phẩm hoặc vi phạm giấy phép)

| Chỗ | Vì sao không gỡ thẳng được | Đề xuất |
| --- | --- | --- |
| Updater, bản kê phiên bản có chữ ký, `versions/raise` | App đã cài đang gọi URL GitHub Release; máy chủ kiểm URL GitHub | Giữ ở lớp máy, không hiện cho người dùng; chuyển miền riêng là việc có ADR |
| Manifest winget, Scoop, `install.sh`, `install.ps1` | Cần URL tệp cài thật; kho winget công khai | Miễn trừ kỹ thuật; lệnh HIỆN cho người dùng thì đổi sang miền TsuMIND khi đã đo chạy được (vd. `scoop bucket add` qua chuyển hướng - CHƯA đo) |
| Giấy phép copyleft (repo AGPL-3.0, thành phần GPL/AGPL/MPL của bên thứ ba, bản fork) | Người nhận bản cài phải được chỉ rõ nơi lấy mã nguồn tương ứng; AGPL mục 13 buộc đưa lối lấy mã cho người dùng qua mạng | Trang mã nguồn/giấy phép trên miền TsuMIND, phát gói mã nguồn đúng phiên bản, không dẫn GitHub. Rà từng giấy phép; `tsutramon` có giấy phép riêng (GitHub báo "Other"), đọc LICENSE trước |
| Ghi công dự án gốc (LocalSend, Filee, TrafficMonitor...) | Thông báo bản quyền và NOTICE bắt buộc giữ | Giữ nguyên văn; liên kết tới repo của BÊN THỨ BA không thuộc phạm vi yêu cầu |
| OpenSSF Best Practices/Scorecard, SignPath, chứng thư mã nguồn mở | Hồ sơ và huy hiệu cần URL repo công khai | Giữ trong hồ sơ nộp; không gắn huy hiệu dẫn repo lên website |
| Kiểm chứng `gh attestation verify --repo ...` | Lệnh lộ tên repo | Hướng dẫn người dùng bằng SHA-256 + chữ ký Ed25519; attestation vẫn tạo trong CI |
| Đăng nhập bằng GitHub (OAuth) | Không phải liên kết tới repo/Org | Ngoài phạm vi |

## 4. Giới hạn cần ghi thẳng trong ADR

Gỡ liên kết chỉ giảm mức dễ thấy. Repo Public vẫn tìm được qua tìm kiếm GitHub, công cụ tìm kiếm, manifest winget/Scoop, lưu lượng mạng của
app; ai cũng xem và sao chép được, và giấy phép MIT/Apache/AGPL đang dùng CHO PHÉP sử dụng lại theo điều kiện. Vì vậy:

- `MUST NOT` coi đây là biện pháp bảo mật hay lý do hạ rào: quét bí mật, ruleset, khoá ký ngoài repo, môi trường có người duyệt giữ nguyên.
- Muốn thật sự ngăn đọc mã thì chỉ có Private, hoặc tách phần nhạy cảm sang repo Private. Đổi giấy phép là quyết định riêng của chủ dự án, không
  rút lại được quyền đã cấp cho bản đã phát hành.
- Không viết câu chữ khiến người dùng hiểu sai (vd. ghi "mã nguồn riêng tư" trong khi repo Public).

## 5. Kiểm kê website chính (đo 16/12/2026, `main`)

Người dùng thấy: `apps/frontend-main/pages/apps/[slug].tsx` (nút GitHub Releases, repo), `pages/gioi-thieu.tsx` (liên kết Org + `sameAs`),
`pages/security.tsx` (GitHub Security Advisory), `pages/people/[username].tsx`, `components/ContributorsModal.tsx`,
`packages/ui/src/lib/ecosystem.ts` (`releases`, `repo`), `packages/ui/src/components/icons.ts`, `lib/installChannels.ts`,
`scripts/noi-dung-he-sinh-thai.js`, `public/.well-known/security.txt`.
Lớp máy: `install.ps1`, `install.sh`, `pkgCatalog.generated.ts`, `versionsManifest.ts`, `versionsPre.ts`, tuyên bố liên tục khoá ký.
Phiên website chính sẽ làm theo phiếu con, sau khi có quy định thay 3.7.7 và đường thay thế cho nút Tải về.

## 6. Bài học rút ra

Quy định đổi chiều một quy định đang có thì phiếu phải chỉ ra điều khoản cũ và cổng đang thi hành nó, nếu không hai cổng sẽ chặn nhau.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (bộ quy ước v13.99.0, 16/12/2026):
  - **Chủ dự án làm rõ ở phiên điều phối 16/12/2026**: GIỮ các URL GitHub mà updater, winget, Scoop cần để chạy, và GIỮ công khai khối lệnh cài sao
    chép được trên website (kể cả `scoop bucket add tsumind https://github.com/tsumind-org/scoop-bucket`). Đã ghi vào ADR-0036 mục 2 điểm 2-3.
  - ADR-0036; `PRODUCT_POLICY.md` v7.4.0 mục 3.10 MỚI + sửa 3.7.7 (nhãn OPEN không liên kết, test đổi chiều) + 3.9 (bỏ `github.com` khỏi danh
    sách trắng, bỏ ví dụ nút "Mã nguồn"); mẫu `UNG_HO_VA_MO_NGOAI_APP.md`; `PACKAGING.md` v1.7.0 mục 4/5.1/8; `APP_INTEGRITY.md` v2.14.0 mục 0/2.1
    (`url` bản kê là lớp máy); `DISTRIBUTION_TRUST.md` v1.9.0 mục 2 (`gh attestation verify` chỉ ở README/hồ sơ).
  - Cổng `check-lien-ket-github.py` + 17 ca test, mục 5n (LƯU Ý tới hết 28/02/2027, TRƯỢT từ 01/03/2027). Tránh hai lỗ hổng LO-0043: bắt URL ghép
    (`github.com/${x}`, `'github.com/' + x`) và hằng tên chủ; `GHLINK-EXCEPTION` và tệp miễn trừ tạm BẮT BUỘC có hạn; chỉ `GHLINK-MAY`/`máy:` (lớp
    máy) được vĩnh viễn và phải nêu URL dùng vào việc gì.
  - Phiếu con `HD-0220.<repo>` (đo 16/12): (đo lại sau rà độc lập) tsutramon 42, tsumind (website chính) 44, tsufiles 31, lotus-share 26, tsuguard 26, tsucwico 25, tsutmylink 15, tsucontact 9, tsudisk 8, tsuscan 7, sound-db 6, tsuswico 5, qulythuchi 4, linux-packages 3. Repo copyleft (qulythuchi, tsuscan AGPL; tsutramon
    giấy phép riêng) có mục trang "Mã nguồn tương ứng".
  - Đo lại 16/12/2026 chiều (BG-0010, cây làm việc hiện tại của từng repo, có repo đang ở nhánh tính năng): ĐẠT - tsumind, tsufiles,
    lotus-share (nhánh `feat/hd0101-modal-ngoai-app`, chưa lên `main`). Còn: tsutramon 42, tsuguard 26, tsucwico 25, tsutmylink 15,
    tsucontact 9, tsudisk 8, tsuscan 7, sound-db 6, tsuswico 5, qulythuchi 4, linux-packages 3. Hạn TRƯỢT 01/03/2027.
- **Mục 3 bảng "điểm phải xử lý"**: làm đúng đề xuất của phiếu; dòng `scoop bucket add` theo chủ dự án GIỮ, chỉ đổi khi đã đo được đường qua
  `tsumind.com` (mục mở ở Phase TM14).
- **Ngày**: 16/12/2026
- **Ghi chú cho phiên gửi**: website chính làm phiếu con `HD-0220.tsudev` trước (nút Tải về, `security.txt`, `sameAs`, người đóng góp); dữ liệu
  `releases`/`repo` trong `ecosystem.ts` dùng ở lớp máy thì đánh `GHLINK-MAY`, dùng để hiện thì bỏ.
