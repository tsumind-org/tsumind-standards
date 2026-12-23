# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Rà quét và loại bỏ hoàn toàn liên kết tới GitHub của hệ, hạn chế tối đa việc tiếp cận mã nguồn

- **Mã phiếu**: HD-0248

- **Từ**: tsumind (`tsumind-org/tsumind`) - **Đến**: tsumind-standards (phiên điều phối hệ TsuMIND)
- **Thời điểm**: 23/12/2026
- **Trạng thái**: ĐÃ LÀM phần bộ quy ước (ADR-0046, ADR-0047); còn phiếu con từng repo
- **Ưu tiên / hạn**: cao
- **AKB**: không
- **Bổ sung cho**: `HD-0220`, ADR-0036, `PRODUCT_POLICY.md` 3.10

## 1. Bối cảnh

Chủ dự án yêu cầu ngày 23/12/2026: mọi lập trình viên/agent "phải rà quét kỹ từng repo/project/sản phẩm/phần mềm/tool/app/website để loại bỏ hoàn
toàn tất cả link/liên kết đến GitHub"; dự án là mã nguồn mở Public nhưng "phải tuân thủ tuyệt đối tiêu chí hạn chế tối đa việc công khai/phổ
biến/tiếp cận mã nguồn".

ADR-0036 (16/12/2026) đã cấm liên kết trên bề mặt người dùng, nhưng cổng mới ở mức LƯU Ý tới 28/02/2027 và nhiều repo chưa làm. Phiếu này đẩy nhanh việc
đó và mở rộng phạm vi.

## 2. Hiện trạng (đo 23/12/2026)

Chạy `check-lien-ket-github.py` trên 18 bản sao ở máy này (cây làm việc, có thể khác `main`):

- **ĐẠT (7)**: `tsumind`, `lotus-share`, `tsufiles`, `tsulink`, `tsusync`, `app-la-ban`, `tsumind-ui-flutter`.
- **Còn vi phạm (11)**: `tsu2015`, `tsucontact`, `tsucwico`, `tsudisk`, `tsuswico`, `tsutramon`, `sound-db`, `qulythuchi`, `app-lich`, `tsuscan`, `tsuguard`.
  Có liên kết bấm được thật, vd. `tsu2015` `ChanTrang.astro:83` (nút "Mã nguồn"), `tsucontact` `huong-dan/index.astro:76` ("Mở issue trên GitHub"),
  `sound-db` `i18n/vi.ts:152`. Một phần là lớp máy hoặc chuỗi thử chưa khai `GHLINK-MAY`, vd. `RELEASE_BASE` ở `app-lich`, `tsuscan`; `tsuguard` `update/mod.rs:537`.
- Chưa đo: repo `tsugamelabs/*`, repo không có bản sao ở máy này, và nội dung động lấy từ cơ sở dữ liệu.

Chỗ quảng bá mã nguồn mà cổng KHÔNG quét:

- Trang hồ sơ Org (`tsumind-org/.github`, `profile/README.md`): bảng dự án có liên kết thẳng tới repo.
- Siêu dữ liệu gói (`homepage`, `repository`, `PublisherUrl`...) còn trỏ GitHub của hệ ở 17 repo, theo mẫu tìm chữ.
- Repo Public có tới 15 topic (`tsucwico`); Discussions đang bật ở `tsufiles`, `lotus-share`; Wiki bật ở 7 repo.

## 3. Việc cụ thể

- [ ] ADR sửa/bổ sung ADR-0036 và `PRODUCT_POLICY.md` 3.10 theo yêu cầu ở mục 1; ghi thành quy tắc bắt buộc cho người và agent ở `AGENTS.md`.
- [ ] Kéo sớm ngày cổng chuyển từ LƯU Ý sang TRƯỢT (đang là 01/03/2027), sau khi 11 repo trên đã sửa để không chặn CI hàng loạt.
- [ ] Phiếu con cho từng repo còn vi phạm: thay bằng trang trên miền TsuMIND (tải về, ghi chú phát hành) hoặc email báo lỗi, khai `GHLINK-MAY` cho lớp máy.
- [ ] Mở rộng phạm vi rà: siêu dữ liệu gói hiển thị cho người dùng (winget, Scoop, npm, Cargo, pubspec) trỏ website; hồ sơ Org dẫn tới website sản phẩm
  thay vì repo; README trỏ website cho tải về và hướng dẫn.
- [ ] Giảm mức dễ tìm trên GitHub: rút gọn topic và mô tả, tắt Discussions/Wiki không dùng. Đổi cài đặt repo cần chủ dự án duyệt danh sách trước.
- [ ] Quy tắc cho việc mới: không đăng ký repo vào danh mục, danh sách "awesome", bài giới thiệu; bài viết và hồ sơ cửa hàng chỉ dẫn website.
- [ ] Mỗi repo rà lại ở mỗi bản phát hành, cả trang đang chạy (tải HTML thật) chứ không chỉ mã nguồn.

## 4. Không được gỡ

1. **URL lớp máy**: updater, `url` của bản kê phiên bản, tệp cài trong winget/Scoop/Homebrew. Gỡ là app đã cài không cập nhật được.
2. **Chỗ giấy phép bắt buộc**: repo AGPL (`qulythuchi`, `tsuscan`, `tsusync`, `tsumind-ui-flutter`) phải chỉ nơi lấy mã nguồn khi giấy phép đòi; ghi công dự án
   gốc ở bản fork giữ nguyên văn. Dùng trang "Mã nguồn tương ứng" trên miền TsuMIND (3.10 điểm 5).
3. `MUST NOT` viết khiến người đọc hiểu là mã nguồn riêng tư (3.10 điểm 7).

## 5. Chủ dự án đã chốt (23/12/2026)

> Bản ghi lúc chốt. Lệnh cài đang có hiệu lực theo ADR-0046 và `PACKAGING.md` mục 8; chỗ nào khác mục này thì theo hai tài liệu đó.

Chủ dự án uỷ quyền cho phiên `tsumind` tự chọn phương án phù hợp nhất với việc loại bỏ GitHub, "bao gồm việc chọn các cấu hình lệnh/gói cài qua terminal
cho toàn bộ dự án", và quyết "loại bỏ hoàn toàn GitHub Sponsors khỏi tất cả dự án/project". Phương án đã chọn:

1. **GitHub Sponsors: gỡ ở mọi nơi.** Bãi bỏ ngoại lệ ADR-0038 mục 2.3 và `PRODUCT_POLICY.md` 3.10 điểm 6a; bỏ nhánh tự miễn URL Sponsors trong
   `check-lien-ket-github.py` và ca kiểm tương ứng. Đo trên các repo ở máy: chỉ website chính có liên kết này, gỡ ở `tsumind` PR #763. Đóng hồ sơ
   Sponsors trên GitHub là việc của chủ dự án.
2. **Lệnh cài không còn địa chỉ GitHub.** Thay `PRODUCT_POLICY.md` 3.10 điểm 3 và đoạn "Lệnh có URL GitHub được giữ công khai" ở `PACKAGING.md` mục 8:

| Hệ điều hành | Lệnh chuẩn, theo thứ tự hiện |
| --- | --- |
| Windows | `winget install --id <mã> -e`; rồi `scoop bucket add tsumind https://tsumind.com/git/scoop-bucket` + `scoop install tsumind/<gói>` |
| Linux | apt/dnf qua `pkg.tsumind.com` (không đổi) |
| macOS | `brew tap tsumind-org/tap https://tsumind.com/git/homebrew-tap` + `brew install --cask tsumind-org/tap/<gói>` |
| Mọi hệ | lệnh một dòng `tsumind.com/install.ps1`, `tsumind.com/install.sh` |

   - `MUST NOT` đặt tên tap là `tsumind/tap`: tài khoản GitHub `Tsumind` thuộc người khác, và `brew install tsumind/tap/<gói>` trên máy chưa thêm nguồn sẽ tự
     lấy tap từ tài khoản đó. Giữ `tsumind-org/tap` dù tên Org hiện dạng chữ; đây là ngoại lệ bắt buộc vì an toàn.
   - Lệnh kiểm `gh attestation verify` và lệnh `cosign` có URL GitHub: chuyển khỏi website sang README; website chỉ công bố SHA-256 và chữ ký.
   - Repo con `MUST NOT` đổi sang `tsumind.com/git/...` trước khi phiên `tsumind` báo đường này đã chạy trên production.
3. **Đã đo** (máy chủ Next ở máy, `git` 2.43): `ls-remote`, `clone`, `pull` qua chuyển hướng 307 đều đạt với cả hai kho. Scoop đòi URL có đủ hai đoạn
   sau tên miền (`Convert-RepositoryUri`), nên đường dẫn là `/git/<kho>`. Chưa đo bằng Scoop trên Windows và Homebrew trên macOS thật.
4. **Giới hạn**: `git` in dòng `warning: redirecting to https://github.com/...` khi thêm nguồn, nên người cài vẫn có thể thấy địa chỉ. Muốn hết hẳn phải
   phục vụ kho từ hạ tầng TsuMIND; chưa làm vì thêm một điểm hỏng cho việc cập nhật.

Mục 3 (việc cụ thể) làm theo các quyết định trên, không cần hỏi lại phần này. Riêng đổi cài đặt repo trên GitHub (topic, mô tả, Discussions, Wiki) vẫn
soạn danh sách trước rồi mới áp.

## 6. Giới hạn cần ghi thẳng

Gỡ liên kết chỉ giảm mức dễ thấy: repo Public vẫn tìm được qua GitHub, công cụ tìm kiếm và manifest gói (ADR-0036 mục 3). Muốn chặn hẳn thì phải chuyển
repo sang Private; việc đó mất tính năng miễn phí của repo Public và làm gãy đường tải Release, ngoài phạm vi phiếu.

## 7. Tiêu chí xong

- Mọi repo sản phẩm ĐẠT cổng ở mức TRƯỢT; trang đang chạy của từng website không còn liên kết GitHub của hệ ngoài ngoại lệ được chốt ở mục 5.
- Updater, winget, Scoop, Homebrew vẫn cài và cập nhật được sau khi sửa.

## 8. Kết quả (phiên nhận điền)

- **Đã làm**: ADR-0046 (`v13.126.0`), lệnh cài qua `tsumind.com` và cổng 5r (`v13.127.0`), bỏ GitHub Sponsors và mọi hình thức ủng hộ (ADR-0047, `v13.128.0`).
  Cổng liên kết GitHub TRƯỢT từ 01/02/2027.
- **Ngày**: 23/12/2026
- **Ghi chú cho phiên gửi**: repo con được đổi lệnh cài từ `v13.127.0`. Việc còn lại theo từng repo ở BG-0026 mục 2.0 và 2.0a. Đổi topic, mô tả, Discussions, Wiki chưa làm.
