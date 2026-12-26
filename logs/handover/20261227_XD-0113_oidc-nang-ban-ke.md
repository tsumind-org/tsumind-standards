# PHIẾU XD-0113 - Nâng bản kê bằng token OIDC của GitHub Actions, bỏ dần bí mật dài hạn

- **Mã phiếu**: XD-0113
- **Từ**: tsumind-org/tsumind - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 27/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: thấp, không có hạn. Đường cũ `x-versions-token` vẫn chạy, không repo nào bị chặn
- **AKB**: không

## 1. Bối cảnh

Mỗi repo sản phẩm giữ một bí mật `TSU_VERSIONS_TOKEN` dài hạn, phải sinh, đặt ở hai nơi và xoay. GitHub Actions cấp được token OIDC sống vài phút, nên
bí mật này bỏ được. Mã máy chủ đã viết ở nhánh `feat/VR1-oidc-nang-ban-ke` của repo `tsumind`, CHƯA gộp, chưa chạy ở production.

## 2. Việc / đề xuất cụ thể

- [x] (duyệt 27/12/2026, `v13.167.1`) Chủ dự án duyệt thêm một dòng vào bảng mục 4 ADR-0054: `tsumind-org/tsumind`, `tsumind`, `token.actions.githubusercontent.com`, `server`,
      "khoá công khai để kiểm token nâng bản kê". Máy chủ chỉ tải khoá công khai, không gửi dữ liệu. Chưa duyệt thì không làm các bước sau.
- [ ] Repo `tsumind` đồng bộ, gộp và đo ở production rồi báo lại ở phiếu này.
- [ ] `scripts/nang-ban-ke.py`: khi có `ACTIONS_ID_TOKEN_REQUEST_URL` và `ACTIONS_ID_TOKEN_REQUEST_TOKEN` thì xin token với
      `audience=https://tsumind.com/api/versions/raise-oidc`, rồi `POST https://tsumind.com/api/versions/raise-oidc/<sản phẩm>/<kênh>` với header
      `x-versions-oidc`. Thân và mã trả về như đường cũ. Không có hai biến đó thì dùng `TSU_VERSIONS_TOKEN` như hiện nay.
- [ ] Xin token mới cho mỗi lượt gọi: token sống vài phút, trong khi các lượt thử lại cách nhau 120 giây. Che cả token này trong log (`che_bang`).
- [ ] Workflow nâng bản kê: thêm `permissions: id-token: write` kèm `contents: read` (khai `permissions` là tắt quyền mặc định); giữ `environment: versions`.
- [ ] Thử thật ở một repo, xác nhận nhật ký ghi `(oidc run <id>)`, rồi mới nhân ra các repo khác.
- [ ] Mọi repo chuyển xong thì repo `tsumind` gỡ `VERSIONS_RAISE_TOKENS`, sau đó mới xoá secret `TSU_VERSIONS_TOKEN`.

## 3. Bằng chứng

- Máy chủ chỉ nhận khi ID repo và ID chủ khớp bảng 14 sản phẩm, `environment` = `versions`, `ref` là `main` hoặc thẻ `v*`. Sai claim thì 401 có `reason`.
- Đã kiểm bằng test với token tự ký. CHƯA có lượt nâng thật nào từ GitHub Actions.

## 4. Bài học rút ra

- So ID số của repo, không so tên: tên repo đổi hoặc bị chiếm lại được.

## 6. Tiêu chí xong

- Không workflow nào còn dùng `TSU_VERSIONS_TOKEN`.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
