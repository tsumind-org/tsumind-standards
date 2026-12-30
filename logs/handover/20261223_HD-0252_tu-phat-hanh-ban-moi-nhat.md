# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Tự phát hành bản mới nhất: không để `main` bỏ xa bản đã phát hành

- **Mã phiếu**: HD-0252 (mã cũ HD-0243 trùng phiếu danh tính chủ sở hữu, cấp lại 23/12/2026; hợp đồng dùng chung - áp mọi repo phát hành thành tệp cài/website)
- **Từ**: tsutmylink (phiên `agent-tsutmylink`) - **Đến**: tsumind-standards (phiên điều phối hệ sinh thái TsuMIND)
- **Thời điểm**: 16:45 23/12/2026
- **Trạng thái**: ĐÃ NHẬN, làm ở Phase HD-0252 (`docs/PLAN.md`)
- **Ưu tiên / hạn**: cao - chủ dự án yêu cầu trực tiếp 23/12/2026
- **AKB**: SES-20261223-1629-1af9 (tsutmylink)

## 1. Bối cảnh

Ngày 23/12/2026 chủ dự án hỏi vì sao Releases và website của Tsu Tmy LINK chưa có bản mới. Kết quả rà:

- Bản cuối `v26.12.1201` (12/12). Tới 23/12 `main` đã có **75 commit** chưa phát hành: tính năng (DK1b, VB1, QT3), sửa lỗi, vá phụ thuộc
  bảo mật (`domutils` high, PR #151). Người dùng đã cài vẫn chạy bản 11 ngày tuổi.
- Nguyên nhân gốc: phát hành CHỈ chạy khi có người nâng phiên bản bằng tay + đẩy thẻ `v*`. Sau khi Phase PH-KE (bản 1201) đóng, không Phase
  nào trong PLAN giữ việc "bản kế"; hướng làm chuyển sang TT0-TT8 nên không ai nhớ phát hành. Không cổng nào báo `main` đã bỏ xa bản phát hành.
- Website không sai, chỉ cũ theo: trang Tải về sinh từ bản chụp Release (`kenh:cai`), Release chưa có thì website cũng chưa có.
- Chủ dự án chốt: bộ quy ước phải bắt MỌI lập trình viên/agent cấu hình **tự đẩy phiên bản phát hành mới nhất**, để thay đổi về tính năng,
  sửa lỗi, xung đột, bảo mật/an toàn thông tin tới người dùng kịp thời và đồng bộ, thống nhất trên mọi kênh (Release, website, bản kê
  `versions.json`, winget/Scoop/cửa hàng).

## 2. Việc / đề xuất cụ thể

- [ ] **Quy tắc MUST mới** (đề xuất `VERSIONING.md` mục 2.x "Nhịp phát hành tự động" + `RELEASE`/`PACKAGING.md` trỏ tới): mỗi repo phát hành thành
      tệp cài hoặc website PHẢI có luồng tự phát hành, không dựa vào trí nhớ của người hay agent:
  1. **Tự cắt bản**: workflow chạy theo lịch (vd. mỗi ngày 02:00 giờ VN) và `workflow_dispatch`; khi `main` có commit thuộc loại người dùng thấy
     (`feat`, `fix`, `perf`, `security`, `deps` vá) kể từ thẻ cuối và CI `main` xanh ⇒ tự nâng `YY.M.DDNN` (tính `NN` theo thẻ trong ngày),
     mở PR nâng phiên bản (làn C, `duyet-pr.py`), gộp rồi tạo thẻ. Chỉ `docs`/`chore`/`ci`/`test` ⇒ không cắt.
  2. **Bản vá bảo mật/an toàn thông tin**: cảnh báo Dependabot/CodeQL/secret mức high/critical đã sửa trên `main` ⇒ cắt bản trong **24 giờ**,
     không chờ lịch.
  3. **Trần trễ**: `main` có thay đổi người dùng thấy mà chưa phát hành quá **7 ngày** ⇒ cổng `check-do-tre-phat-hanh.sh` (mới) báo đỏ ở rà quét
     định kỳ (`gh-ra-quet.sh`) + hook đầu phiên nhắc, ghi STATE.
  4. **Đồng bộ sau công bố (tự động, không bước tay)**: Release công bố ⇒ cùng chuỗi workflow nâng bản kê `versions.json`, chạy `kenh:cai`/sinh trang
     Tải về + deploy website, cập nhật manifest Scoop/winget (mở PR tới bucket/winget-pkgs). Kênh nào chưa tự động được ⇒ ghi lý do trong `AGENTS.md`.
  5. **Giữ nguyên rào chắn**: không bỏ cổng test, ký, attestation, SBOM, Environment `release` có người duyệt (ADR-0024 làn C), khoá ký/updater ngoài
     phạm vi agent. Tự động hoá chỉ bỏ bước *nhớ* và bước *gõ tay*, không bỏ bước *kiểm*.
  6. **Tính năng chưa xong không chặn phát hành**: phần dở dang phải nằm sau cờ dựng/cờ tính năng tắt mặc định (như `TMY_UNIT` của tsutmylink),
     để `main` luôn phát hành được.
  7. **Ngoại lệ**: repo cần đóng băng (sự cố, chờ pháp lý) ⇒ ghi `release_freeze: <lý do, hạn>` trong bản kê phát hành của repo; cổng trần trễ đọc cờ
     này; quá hạn ⇒ báo chủ dự án.
- [ ] Mẫu workflow dùng chung `templates/workflows/tu-phat-hanh.yml` (hoặc reusable workflow) + script tính `YY.M.DDNN` kế từ thẻ, test 4 ca
      (ngày mới, cùng ngày `NN+1`, đổi tháng, không có thay đổi người dùng thấy).
- [ ] Thêm mục "tự phát hành" vào checklist dựng repo mới và phiếu con cho mọi repo phát hành (tsufiles, tsucwico, tsuswico, tsucontact,
      tsutramon, lotus-share, tsutmylink...), ghi trạng thái từng repo.
- [ ] Tăng phiên bản bộ quy ước (MINOR), ghi CHANGELOG, báo các repo sync.

## 3. Bằng chứng

- tsutmylink: `gh release list` ⇒ Latest `v26.12.1201` (12/12/2026); `git log --oneline v26.12.1201..main | wc -l` ⇒ `75` (23/12/2026).
- `.github/workflows/release.yml:24` - `on: push: { tags: ['v*'] }`: chỉ chạy khi có thẻ; thẻ chỉ có sau commit nâng phiên bản tay
  (`docs/vi/PHAT-HANH.md` mục 3 bước 1-2).
- `site/src/data/kenh-cai.generated.json` - `"phienBan": "26.12.1201"`: website khớp Release, chỉ cập nhật khi chạy `kenh:cai` sau Release.
- Đang khắc phục ở tsutmylink: PR #155 (nâng `26.12.2301`, PH-KE2).

## 4. Bài học rút ra

- Việc phát hành dựa vào trí nhớ sẽ bị bỏ quên ngay khi ưu tiên đổi. Phải có lịch + cổng báo trễ, không chỉ một Phase trong PLAN.
- Bản vá bảo mật đã gộp mà chưa phát hành thì người dùng vẫn chưa được bảo vệ: thời gian từ gộp tới phát hành phải có trần.
- Tính năng dài hơi để sau cờ tắt mặc định thì `main` luôn phát hành được, không phải giữ nhánh dài.
- Các kênh phái sinh (website, bản kê, Scoop/winget) phải nối vào sự kiện công bố Release, không làm bằng PR tay riêng.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Lịch + cổng trần trễ + bản vá bảo mật 24 giờ (đề xuất) | Không phụ thuộc trí nhớ; giữ người duyệt Environment; bản ít thay đổi không bị cắt thừa | Thêm một workflow + một cổng mỗi repo | tsutmylink |
| B. Phát hành mỗi lần gộp `main` | Nhanh nhất | Quá nhiều bản/ngày (khuôn `NN` 2 chữ số, người duyệt Environment bị gọi liên tục, cửa hàng/winget không kịp) | - |
| C. Chỉ thêm nhắc trong STATE/PLAN | Rẻ | Chính là cách đã hỏng lần này | - |

## 6. Tiêu chí xong

- Quy tắc MUST có trong bộ quy ước (bản mới), có mẫu workflow + cổng trần trễ có test, phiếu con đã gửi tới mọi repo phát hành.
- Rà quét định kỳ báo đỏ được một repo `main` có thay đổi người dùng thấy chưa phát hành quá 7 ngày.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: nhận phương án A. Chia hai bước để không tự động hoá thứ chưa đo được: (1) cổng đo độ trễ phát hành + quy tắc trần trễ; (2) mẫu workflow tự cắt bản,
  thử ở tsutmylink trước rồi mới bắt buộc.
- **Ngày**: 23/12/2026
- **Ghi chú cho phiên gửi**: workflow tự cắt bản chỉ dừng ở PR nâng phiên bản. Gắn thẻ `v*` chạy job ký nên vẫn qua Environment có người duyệt; agent không giữ khoá ký.

- 31/12/2026: đo 15 repo, 8 repo quá trần, phiếu con `HD-0330`. `tsudisk` đã khai `version_files` (PR #174). Còn chờ `tsutmylink` khai và dùng thử để nâng mục 2.8 thành `MUST`.
