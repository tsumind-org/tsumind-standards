# PHIẾU HD - Mọi repo phát hành phải có ruleset bảo vệ thẻ `v*`

- **Mã phiếu**: HD-0277
- **Từ**: website chính `tsumind-org/tsumind` - **Đến**: phiên điều phối `tsumind-org/tsumind-standards`
- **Thời điểm**: 25/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: cao
- **AKB**: không

## 1. Bối cảnh

Khi đăng ký bản kê phiên bản (HD-0266), `tsucontact` TRƯỢT `dat-versions-env.sh --kiem` vì chưa có ruleset thẻ, dù đã phát hành 5 thẻ `v*`.
Chủ dự án yêu cầu trong phiên tsumind ngày 25/12/2026: đưa vào bộ quy ước điều bắt buộc mọi lập trình viên và agent, khi xây dựng một dự án,
phần mềm, tool, app hay repo, tự tạo quy tắc bảo vệ thẻ `v*` cho repo đó. Phiếu không mang uỷ quyền: xin xác nhận với chủ dự án trước khi sửa quyền.

## 2. Việc / đề xuất cụ thể

- [x] **Quy ước**: `MUST` có hai ruleset thẻ trước thẻ `v*` đầu tiên; ghi ở `SECURITY_BASELINE.md` và danh sách việc khi tạo repo mới. Hiện chỉ
      `APP_INTEGRITY.md` 2.1.3 nhắc tới, nên repo không có `app-integrity.json` bị bỏ sót.
- [x] **Cổng**: `gh-ra-quet.sh --cong` TRƯỢT khi repo có thẻ `v*` mà không có ruleset thẻ đang bật. Hiện script chỉ đọc ruleset nhánh.
- [x] **Quyền**: chọn A hoặc B ở mục 5. "Agent tự tạo" đang trái với ADR-0011 mục 2.7 và XD-0092 (agent không ghi ruleset, hook chặn).
- [x] **Áp cho repo còn thiếu** ở mục 3. Kiểm quy trình phát hành trước: thẻ do `GITHUB_TOKEN` tạo sẽ bị `release-tags-admin-only` chặn.

Mẫu, lấy từ `app-la-ban` (ruleset 30440117 và 30440118), áp cho `refs/tags/v*` và `refs/tags/V*`:

| Tên                       | Luật                                       | Bypass               |
| ------------------------- | ------------------------------------------ | -------------------- |
| `release-tags`            | `deletion`, `update`, `non_fast_forward`   | không                |
| `release-tags-admin-only` | `creation`                                 | vai trò admin của repo |

## 3. Bằng chứng

Đo qua API ngày 25/12/2026. Repo có thẻ `v*` nhưng không có ruleset thẻ đang bật:

| Repo                 | Số thẻ `v*`       |
| -------------------- | ----------------- |
| `tsucontact`         | 5                 |
| `tsulink`            | 14                |
| `tsu2015`            | 5                 |
| `tsumind`            | 13 (thẻ deploy cũ) |
| `tsumind-ui-flutter` | 26                |
| `tsumind-standards`  | từ 100            |

`lotus-share` có hai ruleset thẻ nhưng tên khác `NAMING_CONVENTION.md`. `agent-kb`, `tsureclip`, `tsumind-infra` là repo Private, API không trả ruleset.

## 4. Bài học rút ra

- Quy tắc chỉ nằm trong tài liệu của một tính năng thì repo không dùng tính năng đó không ai kiểm.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược |
| --- | --- | --- |
| A. Agent chạy một công cụ chỉ TẠO MỚI hai ruleset theo mẫu, hook cho phép đúng công cụ đó (đề xuất) | Đúng yêu cầu của chủ dự án, chỉ siết được | Cần sửa hook và ADR, phải do chủ dự án duyệt |
| B. Agent phát hiện và soạn lệnh, chủ dự án chạy | Không đổi quyền | Mỗi repo mới cần một thao tác tay |

Công cụ mẫu đã dùng cho `tsucontact` ở chế độ chỉ đọc: từ chối khi repo đã có ruleset thẻ, không có đường sửa hay xoá.

```python
#!/usr/bin/env python3
"""Tạo hai ruleset thẻ `v*` theo mẫu app-la-ban. Chỉ TẠO MỚI khi repo chưa có ruleset thẻ nào; không sửa, không xoá.

  tao-ruleset-the.py --kiem <repo> [<repo> ...]   chỉ đọc
  tao-ruleset-the.py --ghi  <repo> [<repo> ...]   tạo (chủ dự án chạy)
"""
import json, os, subprocess, sys

ORG = 'tsumind-org'
DK = {'ref_name': {'include': ['refs/tags/v*', 'refs/tags/V*'], 'exclude': []}}
MAU = (
    {'name': 'release-tags', 'target': 'tag', 'enforcement': 'active', 'bypass_actors': [], 'conditions': DK,
     'rules': [{'type': 'deletion'}, {'type': 'update'}, {'type': 'non_fast_forward'}]},
    {'name': 'release-tags-admin-only', 'target': 'tag', 'enforcement': 'active',
     'bypass_actors': [{'actor_id': 5, 'actor_type': 'RepositoryRole', 'bypass_mode': 'always'}], 'conditions': DK,
     'rules': [{'type': 'creation'}]},
)


def gh(*a, vao=None):
    r = subprocess.run(['gh', 'api', *a], input=vao, capture_output=True, text=True, env=ENV)
    if r.returncode:
        raise SystemExit(f'✘ gh api {a[0]}: {r.stderr.strip()[:300]}')
    return json.loads(r.stdout)


if len(sys.argv) < 3 or sys.argv[1] not in ('--kiem', '--ghi'):
    raise SystemExit(__doc__)
tk = subprocess.run(['gh', 'auth', 'token', '--user', 'tsumind-dev'], capture_output=True, text=True).stdout.strip()
if not tk:
    raise SystemExit('✘ không có tài khoản tsumind-dev trong gh')
ENV = {**os.environ, 'GH_TOKEN': tk}
thieu = 0
for repo in sys.argv[2:]:
    p = f'repos/{ORG}/{repo}/rulesets'
    the = [r for r in gh(p) if r['target'] == 'tag']
    if the:
        print(f'{repo}: đã có {", ".join(r["name"] + " (" + r["enforcement"] + ")" for r in the)} - bỏ qua')
        continue
    if sys.argv[1] == '--kiem':
        print(f'{repo}: THIẾU ruleset thẻ')
        thieu = 1
        continue
    for m in MAU:
        d = gh('--method', 'POST', p, '--input', '-', vao=json.dumps(m))
        print(f'✓ {repo}: đã tạo {d["name"]} ({d["enforcement"]})')
sys.exit(thieu)
```

## 6. Tiêu chí xong

- Mọi repo có thẻ `v*` đạt cổng mới, hoặc có ngoại lệ ghi lý do.
- Có kiểm thử chứng minh công cụ từ chối sửa, hạ hay xoá ruleset đã có.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: chủ dự án đồng ý phương án A trong phiên điều phối. Bản `v13.156.0`: ADR-0050 mục 2.1.1, `SECURITY_BASELINE.md` 4.2, `gh-ra-quet.sh --cong` kiểm thẻ. Công cụ dùng lại
  `cau-hinh-phat-hanh.py` (thêm `--chi-the`) vì ADR-0050 đã cho agent tạo đúng hai ruleset này. Hook không đổi. `tsucontact`, `tsumind` đã có đủ. Bốn repo `tsulink`, `tsu2015`, `tsumind-ui-flutter`, `tsumind-standards`
  không có workflow nào tự tạo thẻ nên áp được mẫu.
- **Đã tạo** ngày 25/12/2026 cho cả bốn repo, công cụ kiểm lại đều ĐẠT.
- **Ngày**: 25/12/2026
