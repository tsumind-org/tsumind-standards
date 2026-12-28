# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - thống nhất tên GitHub Environment phát hành

- **Mã phiếu**: HD-0278
- **Từ**: tsumind-org/lotus-share (máy `dell`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 25/12/2026
- **Trạng thái**: XONG phần bộ quy ước
- **Ưu tiên / hạn**: vừa, không chặn bản phát hành nào đang làm
- **AKB**: không

## 1. Bối cảnh

Chủ dự án hỏi ngày 25/12/2026 vì sao mỗi repo hiện một tên khác nhau khi phê duyệt, rồi giao chọn phương án và gửi phiên điều phối. Nguyên văn:
"Tôi ủy quyền cho phép bạn tự chọn các phương án/giải pháp chuyên nghiệp/hiện đại/tối ưu và hiệu quả nhất, mục tiêu đảm bảo tên gọi/cấu hình phải
thống nhất/tối ưu [...] và bạn có thể gửi agent điều phối để cập nhật/bổ sung vào bộ quy ước về việc thực hiện theo kế hoạch nhằm đảm bảo không bị
lỗi/xung đột/vấn đề trong quá trình xây dựng và phát triển sản phẩm".

Đo 25/12/2026 trên 35 repo của ba owner, các Environment có người duyệt:

| Tên | Repo | Dùng để | Lệch |
| --- | --- | --- | --- |
| `release` | 12 repo | ký, phát hành | không |
| `production` | tsumind (`ky-tuyen-bo.yml`) | ký tuyên bố khoá | là việc ký nhưng mang tên triển khai |
| `production` | sound-db (`deploy.yml`) | triển khai | có người duyệt, 12 repo khác cùng tên thì không |
| `packages` | linux-packages | ký kho gói VÀ triển khai Worker | hai mục đích chung một nơi |
| `ky-android` | lotus-share | ký APK | tên tiếng Việt, tạo theo LO-0051 |
| `ky-updater` | tsucwico | ký bản cập nhật Tauri | tên tiếng Việt, theo LO-0052 |

`versions` (14 repo) và `production` ở các repo còn lại không có người duyệt, chạy tự động.

Quy ước chưa nhất quán: `NAMING_CONVENTION.md` 20.1 chỉ liệt kê `production`, `staging`, `preview`; `APP_INTEGRITY.md` ghi Environment giữ khoá "mặc định
`production`"; `check-standards.sh` bắt `versions`; `cau-hinh-phat-hanh.py` nhận `release`, `packages`, `ky-*` và mọi tên chứa `sign`/`updater`.

## 2. Việc / đề xuất cụ thể

### 2.1. Bộ tên chuẩn

| Tên | Mục đích | Người duyệt | Ref được phép |
| --- | --- | --- | --- |
| `release` | mọi việc ký và phát hành | luôn có, chỉ chủ dự án (ADR-0022 2.2.1) | thẻ `v*`; `main` khi repo ký theo lượt chạy trên `main` |
| `release-<mục đích>` | chỉ khi BUỘC tách khoá (điều kiện ở 2.2) | như `release` | như `release` |
| `production` | triển khai website, máy chủ; không giữ khoá ký | không; có khi repo giữ dữ liệu cá nhân production (ADR-0003) | `main` |
| `versions` | nâng bản kê phiên bản | không | `main` |
| `staging`, `preview` | môi trường thử | không | tuỳ repo |

Tên do nền tảng tự tạo (`github-pages`, Environment của Render) và `bot` ở hai kho gói cộng đồng: giữ nguyên, ghi vào danh sách ngoại lệ.

### 2.2. Tách bước dựng khỏi bước ký

Chỉ đổi tên là chưa đủ. `ky-android` và `ky-updater` có riêng vì khoá đang nằm trong job dựng, nơi Gradle, pub, npm và cargo cũng chạy. Gộp thẳng vào
`release` thì mã phụ thuộc ở job dựng với tới được cả khoá updater. Khuôn đề xuất:

1. Job dựng KHÔNG khai Environment, không thấy khoá, xuất gói chưa ký.
2. MỘT job ký khai `environment: release`, chạy sau mọi job dựng; chỉ tải gói và chạy công cụ ký đã ghim, không cài phụ thuộc của dự án.
   Mỗi secret chỉ đưa vào đúng bước cần nó.
3. Chỉ dùng `release-<mục đích>` khi công cụ không ký tách rời được, ghi lý do trong ADR của repo.

Lợi ích: khoá không còn ở cùng máy với mã phụ thuộc, mỗi bản duyệt một lần, dựng hỏng thì chạy lại không phải duyệt lại.

### 2.3. Việc của phiên điều phối

- [ ] ADR cho 2.1 và 2.2, rồi sửa `NAMING_CONVENTION.md` 20.1, `APP_INTEGRITY.md` (bỏ "mặc định `production`" cho khoá), `DISTRIBUTION_TRUST.md` (dòng
      ký tuyên bố ở `production`) và khuôn `templates/lien-tuc-khoa/`.
- [ ] Cổng: `cau-hinh-phat-hanh.py --kiem` và `check-standards.sh` CẢNH BÁO tên ngoài bộ chuẩn, chỉ chuyển thành lỗi khi mọi repo đã đổi. Giữ nhận dạng
      tên cũ (`ky-*`, `updater`, `sign`) trong `duyet-moi-truong.py` cho tới lúc đó, nếu không nơi ký cũ sẽ mất lớp chặn.
- [ ] Đổi khuôn người duyệt của `release` thì không nới; giữ "quản trị không vượt được bước duyệt".
- [ ] linux-packages: tách triển khai Worker sang `production`; quyết riêng cho bước ký kho gói. `xuat-ban.yml` có lịch hằng giờ nhưng `packages` đòi
      duyệt tay, nên lượt chờ chặn các lượt sau (run 51717039104 chờ từ 10:27 25/12/2026, giờ Việt Nam).
- [ ] sound-db: xác nhận người duyệt ở `production` là chủ ý (có dữ liệu cá nhân) hay sót lại.
- [ ] Gửi phiếu con cho lotus-share, tsucwico, tsumind, linux-packages, sound-db.

### 2.4. Thứ tự đổi ở từng repo (để không gãy phát hành)

Chỉ đổi khi repo KHÔNG có lượt phát hành đang chạy hoặc bản nháp chờ Publish.

1. Agent: `cau-hinh-phat-hanh.py --kiem`; chưa có `release` thì `--ghi`.
2. Chủ dự án: nạp khoá vào `release` từ bản gốc, một dòng lệnh do agent chuẩn bị. KHÔNG xoay khoá.
3. Agent: PR sửa workflow, rà opus độc lập.
4. Phát hành một bản thật bằng `release`, kiểm chứng thư và chữ ký khớp bản cũ.
5. Sau đó chủ dự án mới xoá Environment cũ. Xoá trước là mất đường lùi.

Lotus Share làm trước, ở bản phát hành SAU 26.12.2502, làm mẫu cho tsucwico.

## 3. Bằng chứng

- Đo bằng `GET /repos/<repo>/environments` và nội dung `.github/workflows/` trên nhánh mặc định, chỉ đọc.
- lotus-share, run 51728709645: job Android hỏng vì Maven trả HTTP 429 TRƯỚC khi dựng xong; vì job dựng khai `ky-android` nên chạy lại phải duyệt lại.
- lotus-share `release-lotus.yml`: job `android` và job `ky-mo-ta-goi` khai hai Environment, nên mỗi bản phải duyệt hai lần.

## 4. Bài học rút ra

- Tên Environment là ranh giới khoá, không chỉ là nhãn. Thống nhất theo mục đích, đừng gộp mọi thứ vào một tên.
- Khoá ký nằm trong job dựng là nguyên nhân sinh ra tên riêng. Sửa chỗ đó thì tên tự gọn lại.
- GitHub không cho đổi tên Environment và không cho đọc lại secret, nên mỗi lần đổi đều cần chủ dự án nạp khoá.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Kết luận |
| --- | --- | --- | --- |
| Giữ như hiện tại | không tốn công | khó biết mình đang duyệt gì; job dựng thấy khoá | loại |
| Một tên cho mọi việc | dễ nhớ nhất | deploy website phải duyệt tay, hoặc chạm được khoá ký | loại |
| Bộ tên theo mục đích + tách dựng/ký | tên thống nhất, duyệt một lần, khoá cách ly tốt hơn | nạp lại khoá một lần ở mỗi repo lệch | **đề xuất** |

## 6. Tiêu chí xong

- Mọi Environment có người duyệt ở ba owner mang tên `release` hoặc `release-<mục đích>`, trừ `production` có lý do dữ liệu cá nhân và ngoại lệ ghi trong ADR.
- Không job nào vừa cài phụ thuộc dự án vừa thấy khoá ký, trừ ngoại lệ có ADR.
- Cổng tự báo khi có tên mới ngoài bộ chuẩn.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `v13.178.0`, ADR-0063, cổng 5x. Phiếu con: `HD-0294`, `HD-0298`, `HD-0302`, `HD-0306`, `HD-0310`.
- **Ngày**: 28/12/2026
