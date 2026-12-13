# PHIẾU KN-0056 - pull-request-target-bi-chan-mac-dinh

- **Mã phiếu**: KN-0056
- **Trạng thái**: HOÀN THÀNH (bộ quy ước 13.92.0)
- **Từ**: tsumind-org/tsufiles (phiên TsuFiles) · **Tới**: tsumind-standards · **Ngày**: 13/12/2026
- **Loại**: KN - bẫy CI dùng lại được

## Hiện tượng

Từ 03/12/2026 mọi run của `.github/workflows/label-pr.yml` (gắn nhãn PR) ở repo công khai `tsumind-org/tsufiles` là
`startup_failure`, 0 job (13/13 run). Run không có log. Annotation chỉ thấy trên trang web của run (API không trả):

> GitHub restricts `pull_request_target` on public repositories by default. To allow the event trigger, configure an
> Actions policy. Learn more: https://gh.io/securely-using-pull_request_target#default-policy-for-pull_request_target

`actionlint`/`zizmor` đều sạch, nên không cổng nào bắt được. Lỗi im lặng 10 ngày vì workflow không phải check bắt buộc.

## Phạm vi chưa rõ (cần phiên bộ quy ước đối chiếu)

- Ở `tsumind-org/tsumind` (cũng công khai) cổng `bao-ve-ban-quyen.yml` (mẫu `templates/ban-quyen/`, `pull_request_target`,
  quyền chỉ đọc) vẫn chạy xanh tới 12/12. Workflow hỏng ở TsuFiles có `pull-requests: write`. Giả thuyết: chính sách mặc định chặn
  `pull_request_target` có quyền ghi (hoặc theo cấu hình từng repo) - chưa kiểm chứng.
- Cổng bản quyền là check BẮT BUỘC: nếu chính sách mở rộng tới nó, mọi PR của repo công khai bị chặn gộp. Nên kiểm mọi repo công
  khai: `gh run list -R <o/r> -L 50 --json event,conclusion --jq '.[]|select(.event=="pull_request_target")|.conclusion'`.

## Cách xử lý ở TsuFiles (PR #299)

Đổi trigger sang `pull_request` (types opened), job chỉ chạy khi `head.repo.full_name == github.repository` và
`github.actor != 'dependabot[bot]'` (fork + Dependabot có token chỉ đọc). Không nới chính sách Actions (hạ tư thế bảo mật).
Run của chính PR xanh, gắn đúng nhãn.

## Đề xuất

1. Cổng định kỳ/`check-standards`: cảnh báo workflow nào có run `startup_failure` liên tiếp (lỗi trigger không để lại log).
2. Mẫu workflow gắn nhãn (nếu có) dùng `pull_request`, không `pull_request_target`.
3. Ghi vào `SECURITY_BASELINE.md` mục `pull_request_target`: chính sách mặc định mới của GitHub + cách đọc annotation.

## Bài học rút ra

`startup_failure` không có log: đọc annotation trên trang web của run (`curl` HTML trang run, repo công khai) thay vì đoán.

## Kết quả

- **Đã làm** (bộ quy ước `13.92.0`, 14/12/2026): `SECURITY_BASELINE.md` v3.29.0 (chính sách mặc định chặn `pull_request_target` ở repo
  công khai, cách đọc annotation, mẫu thay bằng `pull_request` + điều kiện repo/actor, cấm nới chính sách); `gh-ra-quet.sh` tính
  `startup_failure` (lượt hoàn tất gần nhất, mọi nhánh) vào số workflow đỏ + in tên, test 53 ca (thêm 3).
- **Phạm vi đã đo 13/12/2026** (lượt `pull_request_target` gần nhất của mọi repo công khai `tsumind-org`): `tsumind` (cổng bản quyền) và
  `scoop-bucket` vẫn `success` ⇒ chính sách không chặn workflow chỉ đọc; cổng bản quyền (check bắt buộc) không bị ảnh hưởng.
  `linux-packages`, `homebrew-tap` có lượt `failure` 07/12 (nền tảng đang dừng, không phải `startup_failure`).
- **Không làm**: mẫu workflow gắn nhãn riêng (bộ quy ước chưa có mẫu; quy tắc ở SECURITY_BASELINE đủ dùng).
- **Ngày**: 14/12/2026
