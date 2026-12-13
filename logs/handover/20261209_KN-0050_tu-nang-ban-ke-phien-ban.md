# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bắt buộc tự nâng bản kê phiên bản chung trong CI phát hành (Environment `versions`)

> **Cập nhật 14/12/2026 (HD-0210, bộ quy ước v13.91.0)**: `TSU_VERSIONS_TOKEN` nay là bí mật RIÊNG từng sản phẩm do phiên website chính `tsumind` cấp bằng `scripts/bi-mat-nang-ban-ke.sh --dat <sp> <repo> <kênh,...>`; KHÔNG dùng `VERSIONS_RAISE_TOKEN` chung. Quy trình hiện hành: `APP_INTEGRITY.md` mục 2.1.3 điểm 1 + 5.

- **Mã phiếu**: KN-0050
- **Từ**: `tsumind-org/tsufiles` (phiên `tsufiles-c6`) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 09/12/2026
- **Trạng thái**: ĐÓNG (bộ quy ước 13.71.0)
- **Ưu tiên / hạn**: cao - trước bản phát hành kế của mọi repo có `app-integrity.json` (hạn chót cổng phiên bản, `APP_INTEGRITY.md` 7)
- **AKB**: LES-20261209-1722-69bb (tsufiles)
- **Chủ dự án**: ủy quyền 09/12/2026 cho agent chọn phương án tối ưu và đề xuất bổ sung bộ quy ước để MỌI repo cấu hình đầy đủ, đồng bộ.
- **Phiếu liên quan**: `HD-0065` (gửi `tsumind-org/tsumind` - bí mật nâng bản kê riêng từng sản phẩm), XD-0040 + WEB-0015 (tsufiles ↔ tsumind)

## 1. Bối cảnh

`APP_INTEGRITY.md` (v2.4.1, bộ quy ước 13.64.0) quy định app khoá khi `latest` bản kê `versions.json` cao hơn bản đang chạy, và
"chỉ nâng `latest` SAU KHI bản đó tải được thật" (2.1) - nhưng KHÔNG nói AI nâng, BẰNG GÌ. Không có dòng nào về
`POST /api/versions/raise/<sp>/<kênh>` (proxy tới `POST /api/pipeline/versions/...`), secret `TSU_VERSIONS_TOKEN`, hay Environment giữ nó.

Hậu quả đo được ở tsufiles 09/12/2026 (REL1 R2a, PR #246): repo phải tự mò qua phiếu WEB-0015 → XD-0040 mới biết (a) máy chủ chỉ có MỘT
`latest` mỗi kênh, chưa phát `platforms`; (b) URL kênh github/scoop PHẢI chứa số bản (`releases/latest` bị từ chối); (c) có API nâng tự động.
Trong khi đó chuẩn viết ví dụ `releases/latest` (mục 2.1) và gợi ý đặt khoá ở Environment `release` (2.7.1), dễ dẫn sai. Ngày 09/12 chỉ
tsudisk có job nâng (`environment: versions`); tsufiles vừa tạo Environment; repo khác có `app-integrity.json` chưa đồng nhất. Không có bước
tự động thì mỗi bản phát hành lại cần phiếu WEB hoặc chủ dự án nâng tay - tệ hơn: quên nâng ⇒ bản cũ không bao giờ bị khoá (I2 vô hiệu, không
cổng nào báo).

## 2. Đề xuất cụ thể (bộ quy ước)

- [x] **`APP_INTEGRITY.md` mục mới 2.1.2 "Nâng `latest` bằng CI"** (`MUST` mọi repo có `app-integrity.json`):
  - Environment GitHub riêng tên **`versions`**: chỉ chứa secret **`TSU_VERSIONS_TOKEN`**; chính sách triển khai = nhánh `main` + thẻ `v*`
    (không `release`, không `production`: cô lập với khoá ký updater 2.7.1 và token deploy - lộ một bí mật không kéo theo cái khác).
  - `release.yml`: job nâng sau job Publish, `environment: versions`, `permissions: contents: read, issues: write`, gọi
    `POST https://tsumind.com/api/versions/raise/<ma-san-pham>/github` body
    `{"latest":"<V>","url":"https://github.com/tsumind-org/<repo>/releases/tag/v<V>"}`; `continue-on-error` + mở Issue khi lỗi (không làm
    đỏ việc xuất bản); prerelease ⇒ bỏ qua.
  - Workflow bù **`kenh-phat-hanh.yml`** (cron 6 giờ + `workflow_dispatch`): nâng `github` nếu lượt trên lỗi; `scoop` CHỈ khi bucket có đúng
    bản (URL tệp `releases/download/v<V>/<tệp>`); `winget` CHỈ khi manifest đã gộp vào `microsoft/winget-pkgs`; cửa hàng khi đã duyệt.
    `409 version_not_newer` = đã nâng (chạy lại an toàn).
  - Mẫu gốc đã chạy thật: tsudisk `.github/workflows/release.yml` (job nâng ~dòng 260-300), `kenh-phat-hanh.yml`,
    `packaging/tools/raise-latest.mjs` ⇒ đề xuất đưa thành **`templates/versions-raise/`** (workflow tái dùng `workflow_call` + script), repo
    chỉ khai mã sản phẩm + kênh + cách nhận biết kênh đã có bản.
- [x] **Sửa ví dụ sai lệch trong `APP_INTEGRITY.md`**: 2.1 `url` dùng `releases/tag/v<V>` (không `releases/latest`); 2.1.1 ghi rõ máy chủ tsumind
      CHƯA phát `platforms` (khai cấp kênh; app vẫn phải đọc `platforms` nếu có) cho tới khi tsumind xong Phase cấp nền tảng.
- [x] **`app-integrity.json`**: thêm `"version_raise": {"environment": "versions", "workflow": ".github/workflows/kenh-phat-hanh.yml"}`
      (hoặc `{"na": "<lý do>"}` - vd. chỉ cửa hàng tự quản phiên bản).
- [x] **Cổng 5e** (`check-standards.sh`): có `app-integrity.json` ⇒ kiểm `version_raise` trỏ workflow có thật, workflow có
      `environment: versions` và chuỗi `/api/versions/raise/`; thiếu ⇒ LƯU Ý tới hạn chót (bản phát hành kế), sau đó LỖI. Thêm kiểm `url`
      trong workflow không dùng `releases/latest`.
- [x] **Thiết lập một lần / repo do phiên điều phối** (`SECURITY_BASELINE.md` 12.6 hoặc `scripts/kv/README.md`): script dùng chung
      `scripts/dat-versions-env.sh <repo>` - tạo Environment `versions` + hai chính sách (`main`, `v*`) qua API, đặt secret bằng
      `set -a; . <tệp>; set +a; printf '%s' "$X" | gh secret set TSU_VERSIONS_TOKEN --env versions -R <repo>` (không in giá trị, không qua
      chat, không dấu nhắc tương tác), kiểm lại CHỈ bằng tên. Chủ dự án duyệt một lần cho cả đợt thay vì gõ lệnh từng repo. Nguồn bí mật theo
      HD-0065 (riêng từng sản phẩm); trước khi HD-0065 xong là `~/.config/tsumind/versions-raise.env` của máy agent.
- [x] **Kiểm sau phát hành** (`APP_INTEGRITY.md` 8 + `PACKAGING`): GET `versions.json` (không bí mật) thấy `latest` kênh `github` = bản vừa Publish.
- [ ] Phiếu con tới mọi repo có `app-integrity.json` (đợt áp dụng) sau khi bộ quy ước có tag.

## 3. Bằng chứng

- Bộ quy ước 13.64.0: `grep -rn "TSU_VERSIONS_TOKEN\|versions/raise\|pipeline/versions" docs/` ⇒ 0 kết quả.
- tsumind `docs/release-signing.md` dòng 183-209 (API nâng, ví dụ curl), `services/content-service/src/index.ts` ~3524-3640 (một bí mật
  chung `VERSIONS_RAISE_TOKEN`, so SHA-256 thời gian hằng, thiếu ⇒ 503).
- tsufiles: `logs/handover/20261209_XD-0040_ban-ke-tsufiles-platforms-va-url-phien-ban.md`; PR #246 (cổng phiên bản), PR #248 (Environment
  `versions` + secret, chủ dự án đặt 09/12 - lần đầu tự chạy lệnh, vướng: biến `R`/`GH_TOKEN` chưa đặt ⇒ 404, `gh secret set` dừng ở dấu
  nhắc tương tác).
- tsudisk: `.github/workflows/release.yml`, `kenh-phat-hanh.yml` (409 khi đã nâng, 401 khi bí mật sai - XK-0001 08/12).

## 4. Bài học rút ra

- Chuẩn nói "nâng sau khi tải được" mà không nói "ai/bằng gì" ⇒ mỗi repo tự phát minh hoặc quên; bước tự động thiếu là lỗ hổng IM LẶNG (bản
  cũ không bao giờ bị khoá, không cổng nào đỏ). Mọi `MUST` về thao tác lặp mỗi bản phát hành nên kèm mẫu workflow + cổng kiểm.
- Ví dụ trong chuẩn phải khớp máy chủ thật (đọc mô hình dữ liệu, không chỉ bộ kiểm khuôn): `releases/latest` bị máy chủ từ chối.
- Thiết lập bí mật một lần/repo nên là script của phiên điều phối (không dấu nhắc, không in giá trị), không phải lệnh rời cho chủ dự án gõ.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Environment `versions` riêng + job nâng trong `release.yml` + workflow bù 6 giờ + cổng 5e + script thiết lập (chọn) | Tự động hoàn toàn, chạy lại an toàn, cô lập bí mật, đã chạy thật ở tsudisk, cổng bắt repo quên | Mỗi repo thêm workflow (giảm bằng `workflow_call` dùng chung) | tsufiles (theo mẫu tsudisk) |
| B. Đặt vào Environment `release` | Ít Environment | Trộn với khoá ký updater (2.7.1 khuyên tách) | - |
| C. Giữ phiếu WEB / nâng tay mỗi bản | Không cần bí mật ở repo | Chậm, phụ thuộc người, dễ quên ⇒ I2 vô hiệu im lặng | hiện trạng |
| D. tsumind tự dò GitHub Releases định kỳ | Repo không cần bí mật | Máy chủ phải biết mọi repo + kênh; scoop/winget/cửa hàng vẫn cần tín hiệu riêng | - |

## 6. Tiêu chí xong

- `APP_INTEGRITY.md` có mục nâng bằng CI + ví dụ URL đúng; `templates/versions-raise/` có workflow tái dùng + script; `app-integrity.json` có
  `version_raise`; cổng 5e kiểm; script thiết lập Environment chạy được; phiếu con gửi mọi repo có `app-integrity.json`; tag bộ quy ước.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (bộ quy ước `13.71.0`, nhánh `feat/kn-0050-nang-ban-ke-ci`): theo phương án A, có ba chỗ khác đề xuất:
  - Mục mới là **2.1.3** (2.1.2 đã dùng cho KN-0046). Job `nang-latest` chạy SAU job XUẤT BẢN (giữ 2.1.2 điểm 4), không chạy sau job tạo nháp.
  - Thay workflow tái dùng `workflow_call` bằng **script dùng chung `scripts/nang-ban-ke.py`** (đồng bộ `.standards/scripts/`, cấu hình đọc từ
    `app-integrity.json` `version_raise`). Viết bằng Python thư viện chuẩn vì `sync-standards.sh` cũ ở repo con chỉ chép `.sh`/`.py`
    (`.mjs` sẽ không xuống được); `--channel tu-dong`, `--version tu-release`, `--dry-run`; thoả 2.1.2 (không theo chuyển hướng, bỏ qua khi đã đủ).
  - Hạn cổng 5e: LƯU Ý tới hết 31/12/2026, TRƯỢT từ 01/01/2027 (cổng không biết "bản phát hành kế" ⇒ dùng ngày cố định).
- Mẫu `templates/versions-raise/` (`kenh-phat-hanh.yml` chép nguyên, `nang-latest.job.yml`, README); `scripts/dat-versions-env.sh` (+ `--kiem`) có test
  `gh` giả; DoD mục 8 thêm dòng. Thử thật `--dry-run` với cấu hình tsudisk: bỏ qua github/scoop (bản kê 26.11.2702), winget chưa gộp - đúng.
- Phiếu con: gửi sau khi có thẻ (xem STATE).
- **Ngày**: 09/12/2026
