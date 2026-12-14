# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - XD-0065-BS1: `tsumind-org/tsucwico` chưa có ruleset bảo vệ thẻ `v*`

- **Mã phiếu**: 20261214_XD-0065-BS1 (`XD` - bổ sung XD-0065; repo con không tự sửa ruleset, ADR-0011 mục 2.4)
- **Từ**: `tsumind-org/tsucwico` (`~/projects/tsucwico`) - **Đến**: phiên điều phối `tsumind-standards`
- **Thời điểm**: 14/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: vừa - trước lần Publish đầu của `v26.11.1901` (REL-TSU-1); Phase HD-0073 (hạn 23/12/2026) yêu cầu "ruleset thẻ `v*`
  có bảo vệ, thiếu ⇒ phiếu `XD`"

## 1. Bối cảnh

`gh api repos/tsumind-org/tsucwico/rulesets` (14/12/2026) chỉ có `27450972 Bao ve main - bat buoc PR` (branch, active). Không có ruleset
`target: tag`. Environment `versions` (giữ `TSU_VERSIONS_TOKEN`, dùng bởi `kenh-phat-hanh.yml` + `release.yml` khi đẩy thẻ `v*`) cho phép
ref `tag v*` ⇒ bất kỳ ai có quyền ghi tạo được thẻ `v*` là chạy được job dùng token nâng bản kê (ghi chú rà độc lập #155).

## 2. Việc / đề xuất cụ thể

- [ ] Ruleset `target: tag`, `include: ["refs/tags/v*"]`, luật `creation` + `update` + `deletion` + `non_fast_forward`; bypass CHỈ vai trò
      admin repo (hoặc tài khoản phát hành `tsumind-tsudev`), giống mẫu ruleset thẻ của repo khác trong hệ nếu đã có.
- [ ] Không đụng thẻ đã có (`v26.11.1901` nháp, các thẻ `tsudev-cwico-v*` cũ) - chỉ chặn tạo/sửa/xoá mới.

## 3. Bằng chứng

- `python3 -I .standards/scripts/nang-ban-ke.py --channel tu-dong --version tu-release --dry-run` (GITHUB_REPOSITORY=tsumind-org/tsucwico):
  cấu hình `app-integrity.json` hợp lệ; dừng đúng vì Release mới nhất `tsudev-cwico-v26.11.10.2` không phải `vYY.M.DDNN`. Với
  `--version 26.11.1901`: `github` chưa xuất bản (nháp), `scoop` bucket còn 26.11.1002 ⇒ mã 1, không gọi API ghi. Chốt chặn hoạt động đúng.

## 4. Bài học rút ra

- `--version tu-release` thất bại có chủ đích khi Release mới nhất còn khuôn thẻ cũ - repo đổi khuôn thẻ (v3) chỉ dry-run "đạt" được sau lần
  Publish đầu theo khuôn mới; ghi rõ điều này trong PLAN thay vì coi là lỗi script.

## 5. Kết quả (phiên nhận điền)
- **Đã làm**: soạn 2 ruleset thẻ giống tsutramon/tsuscan: `release-tags` (chặn deletion/update/non_fast_forward, không bypass) + `release-tags-admin-only` (creation, bypass vai trò admin repo). Chỉ chặn thao tác mới, thẻ cũ giữ nguyên. Tệp `~/.local/share/tsumind/ruleset-sao-luu/tsucwico-release-tags{,-admin-only}.json`; chủ dự án chạy `gh api -X POST repos/tsumind-org/tsucwico/rulesets --input <tệp>`.
- **Ngày**: 15/12/2026
- **Ghi chú cho phiên gửi**: sau khi có ruleset, chạy `.standards/scripts/dat-versions-env.sh --kiem tsumind-org/tsucwico`.
