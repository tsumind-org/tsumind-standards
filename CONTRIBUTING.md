# Đóng góp vào tsudev-standards

Repo này là **nguồn chân lý** của cả hệ sinh thái. Một dòng sai ở đây lan xuống
mọi project. Vì vậy quy trình chặt hơn repo thường - không phải để làm khó, mà
vì phạm vi ảnh hưởng lớn hơn.

## Ba đường đóng góp

| Bạn muốn gì | Làm gì |
| --- | --- |
| Đề xuất **thay đổi quy ước** (từ repo con) | Mở Issue theo mẫu `Đề xuất quy ước`, hoặc thêm file vào `proposals/` |
| Xin **ngoại lệ** cho một project cụ thể | Mở Issue theo mẫu `Xin ngoại lệ`; nếu được duyệt thì PR vào `exceptions/` |
| **Sửa lỗi** diễn đạt, liên kết hỏng | PR thẳng, không cần Issue |
| Báo **lỗ hổng bảo mật** | KHÔNG mở Issue. Theo [`SECURITY.md`](SECURITY.md) mục 3 |

## Một đề xuất tốt gồm những gì

Đề xuất bị từ chối nhiều nhất là loại chỉ nói "nên đổi X thành Y". Cần đủ bốn phần:

1. **Vấn đề cụ thể** - quy ước hiện tại làm hỏng việc gì, ở repo nào, khi nào.
2. **Số đo hoặc bằng chứng** - không phải cảm nhận. Với token màu thì là tỉ số
   tương phản; với hiệu năng thì là con số đo được; với cấu trúc thì là ví dụ
   thật đang lệch.
3. **Đề xuất cụ thể** - viết đúng câu chữ sẽ đưa vào quy ước, không mô tả chung.
4. **Ảnh hưởng tới repo con** - ai phải sửa gì, mất bao lâu.

Hai file trong `proposals/` là ví dụ mẫu về mức chi tiết mong đợi.

## Quy trình PR

1. Tách nhánh từ `main` theo [`docs/GIT_WORKFLOW.md`](docs/GIT_WORKFLOW.md) mục 1.
2. Sửa nội dung.
3. Nếu đụng `tokens/design-tokens.json`:
   ```bash
   node scripts/build-tokens.mjs
   node scripts/check-contrast.mjs
   ```
4. Không sửa `VERSION`, `CHANGELOG.md`, `MANIFEST.sha256`: ba tệp này chỉ đổi ở PR phát hành ([`docs/VERSIONING.md`](docs/VERSIONING.md) mục 1.1).
5. Ghi một mẩu thay đổi: `python3 scripts/thay-doi.py moi --muc patch|minor|major "..."`. Thay đổi phá vỡ **bắt buộc** có mục
   "Hướng dẫn nâng cấp" với các bước cụ thể, không mô tả chung chung.
6. **Kiểm thử (MUST)**: đổi hành vi của script/cổng (`scripts/`, `templates/`) phải kèm ca kiểm thử trong
   `scripts/test-*.sh` (hoặc `scripts/agent-hooks/test-*.py`, `*.test.mjs`) cùng PR; sửa lỗi kèm ca hồi quy trượt
   khi chưa sửa. CI chạy mọi bộ test ở `.github/workflows/standards.yml`.
7. Chạy cổng kiểm (gồm shellcheck 0 cảnh báo, mục 6e):
   ```bash
   ./scripts/check-standards.sh
   ```
8. Mở PR theo mẫu. Mọi PR vào `main` cần 1 lượt duyệt và mọi check xanh (ADR-0011).

## Quy tắc viết

- Tiếng Việt có dấu, cho cả tài liệu lẫn comment trong file cấu hình.
- **Chỉ dùng gạch ngang ngắn `-`**. Dòng nào phải trích chính ký tự em-dash để
  định nghĩa quy tắc thì ghi kèm mã điểm `U+2014` trên cùng dòng - cổng kiểm nhận
  diện theo dấu đó.
- Ngày dạng `DD/MM/YYYY`, ngày giờ `HH:mm DD/MM/YYYY`.
- Dùng ký hiệu RFC 2119 nhất quán: `MUST`, `MUST NOT`, `SHOULD`, `MAY`.
- Viết câu khẳng định, nói rõ **vì sao** một quy tắc tồn tại. Quy tắc không có lý
  do là quy tắc sẽ bị bỏ qua ở lần đầu tiên nó gây bất tiện.
- Mỗi quy tắc mới `SHOULD` đi kèm một cách kiểm tự động. Không có cổng canh thì
  quy tắc chỉ là lời khuyên.

## Điều gì KHÔNG thuộc repo này

- Quyết định kiến trúc của một project cụ thể - thuộc `docs/ARCHITECTURE.md` của
  repo đó.
- Token riêng của một repo - thuộc khối `extensions.*` ở repo đó.
- Bất kỳ secret, khóa, hay dữ liệu cá nhân nào.

## English

This repository is the single source of truth for the shared conventions of the TsuMIND ecosystem. Documents are
written in Vietnamese; issues and pull requests in English are welcome.

- **Bugs** in scripts, gates or documents: open an issue with the *Bug report* form. **Security vulnerabilities**: do
  NOT open an issue, use [private vulnerability reporting](https://github.com/tsumind-org/tsumind-standards/security/advisories/new)
  ([`SECURITY.md`](SECURITY.md)).
- **Pull requests**: branch from `main`, keep one topic per PR, use Conventional Commits (`type(scope): ...`).
- **Requirements for acceptance**: every change to the behaviour of a script or gate comes with a test case in
  `scripts/test-*.sh` (bug fixes come with a regression test); `./scripts/check-standards.sh` passes (including
  `shellcheck -S warning` with zero warnings); a change fragment is added under `changes/`
  (`python3 scripts/thay-doi.py moi`; `VERSION`, `CHANGELOG.md` and `MANIFEST.sha256` change only in release PRs); all CI checks are green and one reviewer approves.
