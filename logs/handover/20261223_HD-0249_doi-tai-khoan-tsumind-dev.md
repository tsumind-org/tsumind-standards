# PHIẾU HD-0249 - Đổi tài khoản làm việc `tsumind-tsudev` thành `tsumind-dev`, cấm chủ GitHub `tsumind/`, chuẩn hoá lệnh cài

- **Mã phiếu**: HD-0249
- **Từ**: tsumind - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 23/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - phần 2.1 phải xong TRƯỚC khi chủ dự án đổi tên tài khoản
- **AKB**: không

## 1. Bối cảnh

Chủ dự án quyết 23/12/2026: giữ thương hiệu TsuMIND và Org `tsumind-org`; đổi tài khoản làm việc `tsumind-tsudev` thành `tsumind-dev` (tên còn
trống lúc đo). Tên người dùng `tsumind` trên GitHub thuộc người khác từ 11/2022. Kế hoạch đầy đủ: `docs/PLAN.md` Phase TK1 của repo `tsumind`.

## 2. Việc cụ thể

### 2.1. Trước khi đổi tên: mã nhận cả hai tên

- [x] `scripts/agent-hooks/duyet-pr.py:57`, `duyet-moi-truong.py:46`: `TAI_KHOAN_AGENT` là một chuỗi, vừa dùng để lấy token
      (`gh auth token --user`) vừa để so với `login` GitHub trả về. Đổi thành danh sách theo thứ tự ưu tiên `tsumind-dev`, `tsumind-tsudev`: lấy token
      bằng tên đầu tiên có trong `gh`; so `login` với cả hai. So theo ID tài khoản (`291851597`) thì bền hơn tên.
- [x] Bảng vai trò mà `duyet-moi-truong.py --vai-tro` gọi, cùng test của hai hook.
- [ ] Quy ước, mẫu `CODEOWNERS`, tài liệu đang ghi `tsumind-tsudev` (khoảng 190 dòng ở bộ quy ước; nhật ký và phiếu cũ GIỮ nguyên).
- [ ] Repo con có dòng chức năng: `app-lich`, `tsuscan`, `tsutmylink`, `lotus-share` (`scripts/tao-khoa-updater.sh`, `tao-keystore-android.sh`), `qlld`
      (`CODEOWNERS`, 4 dòng script), danh sách "tài khoản của hệ" ở `tsufiles`, `lotus-share`, `tsutmylink`, `tsutramon` (THÊM tên mới, giữ tên cũ).

Không cần sửa: quyền Org/repo, người duyệt Environment (theo ID), chữ ký commit (danh tính commit là `nguyentrangtinhsu`).

### 2.2. Quy tắc tên

- [x] Giữ chỗ tên cũ bằng Org TRỐNG: `tsudev-org` ngay, `tsumind-tsudev` sau khi đổi tên. Không tạo repo nào trong đó - repo trùng tên cũ chặn
      chuyển hướng. Cập nhật `TSUMIND_MIGRATION.md` 0.6 bước 5.
- [x] Cổng kiểm: cấm `tsumind/` làm CHỦ trên GitHub ở lệnh cài và workflow (`github.com/tsumind/`, `tsumind/tap`, `uses: tsumind/`). Không bắt nhầm
      `scoop install tsumind/<gói>` (nhãn cục bộ), `@tsumind/*` (npm nội bộ), `tsumind-org/tsumind`.

### 2.3. Lệnh cài chuẩn (`PACKAGING.md` mục 1, 1.1, 6, 8)

| Hệ | Lệnh chính | Thêm nguồn tay |
| --- | --- | --- |
| Windows | `irm https://tsumind.com/win/<gói> \| iex` | `scoop bucket add tsumind https://tsumind.com/git/scoop-bucket` |
| Linux | `curl -fsSL https://tsumind.com/linux/<gói> \| sh` | kho APT/DNF `pkg.tsumind.com` như cũ |
| winget | `winget install --id tsumind.<Ten> -e` | không cần |
| macOS | `brew install --cask tsumind-org/tap/<gói>` | không cần, `brew` tự thêm |

- Nhiều gói nối bằng `+`; `win/list`, `linux/list` liệt kê. Địa chỉ ngắn chỉ gọi `install.ps1`/`install.sh` đã công bố SHA-256.
- [x] (đã đo đạt 23/12/2026 sau khi sửa LO-0068, repo con được đổi) Repo con CHƯA đổi cho tới khi `tsumind` báo đã đo bằng Scoop thật trên Windows.
- [x] KHÔNG dùng `tsumind.com/git/homebrew-tap` trong lệnh cài: Homebrew đọc chuyển hướng rồi tự đổi `origin` về GitHub, chạy lại lệnh kèm URL thì
      báo "remote mismatch".

## 3. Bằng chứng (đo 23/12/2026)

- `GET /users/tsudev-org` và `/users/tsumind-dev`: 404 (chưa ai giữ). `tsudev-org/scoop-bucket` vẫn chuyển hướng về `tsumind-org`.
- Người duyệt Environment là `tsumind-tsudev`: `tsumind` production, `tsutramon` release, `linux-packages` packages, `sound-db` production + release,
  `tsutmylink` release.
- `config/ban-quyen.json`, `_meta.json`, `Cargo.toml`, `pubspec.yaml` ở vài repo còn chữ `tsudev-org/` (tsusync, tsumind-infra, agent-kb, linux-packages).

## 4. Tiêu chí xong

- `duyet-pr.py` duyệt được một PR thật trước VÀ sau khi đổi tên; hai mục 2.2, 2.3 vào bộ quy ước; phiếu con gửi các repo ở 2.1.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**: mục 2.1 điểm 1, 2 (`v13.126.1`: đọc danh sách máy, so ID, không chép cứng tên). Chủ dự án đổi tên xong 23/12/2026, API xác nhận ID `291851597` = `tsumind-dev`.
  Người duyệt Environment ở `tsumind`, `tsutmylink`, `tsutramon`, `linux-packages`, `sound-db` tự theo tên mới. `tsumind-tsudev/app-la-ban` và `/winget-pkgs` vẫn chuyển hướng.
- **Sai quy trình đã ghi nhận**: phiên bộ quy ước tự sửa cột login trong `~/.local/share/tsumind/tai-khoan-may.tsv`, trái mục 6.3 của `AGENT_PROTOCOL.md` (agent không tự sửa danh
  sách). Đã báo; chủ dự án đồng ý giữ và cho bỏ hẳn tên cũ nếu tối ưu (23/12/2026).
- Tên cũ `tsumind-tsudev` và `tsudev-org` đã được giữ bằng Org trống 23/12/2026; `MUST NOT` tạo repo trong đó.
- **Còn**: Repo con còn tên cũ ở phần chức năng: `xanuicam/qlld` (`CODEOWNERS`),
  `tsufiles` (`check-dist.mjs`, `tac-gia.mjs`, `noi-dung.ts`), `tsutramon` (`ban-quyen-github.mjs`), `tsutmylink` (`site/scripts/check-dist.mjs`), `tsumind` (`ecosystem.ts`,
  `eco-contributors.js`). Biến `TAI_KHOAN` trong `tao-khoa-updater.sh`, `tao-keystore-android.sh` (`app-lich`, `tsuscan`, `tsutmylink`, `lotus-share`): kiểm xem so với login
  hay chỉ dùng làm nhãn `gh`. Mục 2.2, 2.3 xong ở `v13.127.0`.
- **Nhãn `gh`**: bộ quy ước đổi sang `tsumind-dev` ở `v13.127.0`. Giữ nhãn cũ trên máy tới khi mọi repo hết lệnh dùng nhãn cũ, rồi mới `gh auth logout`.
- **Ngày**:
- **Ghi chú cho phiên gửi**:

**31/12/2026**: ở bộ quy ước, tên cũ chỉ còn trong phần lịch sử, danh sách nhận diện tên cũ và nhãn `gh` dự phòng; câu hiện hành ở `docs/PLAN.md` đã sửa. Repo con chưa đo lại.
