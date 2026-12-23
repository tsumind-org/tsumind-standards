# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Rà quét và loại bỏ hoàn toàn liên kết tới GitHub của hệ, hạn chế tối đa việc tiếp cận mã nguồn

- **Mã phiếu**: HD-0248

- **Từ**: tsumind (`tsumind-org/tsumind`) - **Đến**: tsumind-standards (phiên điều phối hệ TsuMIND)
- **Thời điểm**: 23/12/2026
- **Trạng thái**: MỞ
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

## 5. Cần chủ dự án chốt

"Loại bỏ hoàn toàn" đụng hai ngoại lệ chủ dự án đã cho giữ ngày 16/12/2026. Phiên điều phối hỏi lại, `MUST NOT` tự suy:

1. **Lệnh cài Scoop** có URL GitHub dạng chữ, đang hiện ở `tsumind.com/apps` và `files.tsumind.com`. Hướng thay: cho `git` chạy qua địa chỉ
   `tsumind.com` (ADR-0036 mục 2.3, CHƯA đo). Đề xuất: đo trước, chạy được thì đổi; không thì ẩn lệnh Scoop hoặc giữ, tuỳ chủ dự án.
2. **Liên kết GitHub Sponsors** ở `tsumind.com/ung-ho` (ADR-0038 mục 2.3): gỡ hay giữ.

## 6. Giới hạn cần ghi thẳng

Gỡ liên kết chỉ giảm mức dễ thấy: repo Public vẫn tìm được qua GitHub, công cụ tìm kiếm và manifest gói (ADR-0036 mục 3). Muốn chặn hẳn thì phải chuyển
repo sang Private; việc đó mất tính năng miễn phí của repo Public và làm gãy đường tải Release, ngoài phạm vi phiếu.

## 7. Tiêu chí xong

- Mọi repo sản phẩm ĐẠT cổng ở mức TRƯỢT; trang đang chạy của từng website không còn liên kết GitHub của hệ ngoài ngoại lệ được chốt ở mục 5.
- Updater, winget, Scoop, Homebrew vẫn cài và cập nhật được sau khi sửa.

## 8. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
