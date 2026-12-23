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

- [ ] `scripts/agent-hooks/duyet-pr.py:57`, `duyet-moi-truong.py:46`: `TAI_KHOAN_AGENT` là một chuỗi, vừa dùng để lấy token
      (`gh auth token --user`) vừa để so với `login` GitHub trả về. Đổi thành danh sách theo thứ tự ưu tiên `tsumind-dev`, `tsumind-tsudev`: lấy token
      bằng tên đầu tiên có trong `gh`; so `login` với cả hai. So theo ID tài khoản (`291851597`) thì bền hơn tên.
- [ ] Bảng vai trò mà `duyet-moi-truong.py --vai-tro` gọi, cùng test của hai hook.
- [ ] Quy ước, mẫu `CODEOWNERS`, tài liệu đang ghi `tsumind-tsudev` (khoảng 190 dòng ở bộ quy ước; nhật ký và phiếu cũ GIỮ nguyên).
- [ ] Repo con có dòng chức năng: `app-lich`, `tsuscan`, `tsutmylink`, `lotus-share` (`scripts/tao-khoa-updater.sh`, `tao-keystore-android.sh`), `qlld`
      (`CODEOWNERS`, 4 dòng script), danh sách "tài khoản của hệ" ở `tsufiles`, `lotus-share`, `tsutmylink`, `tsutramon` (THÊM tên mới, giữ tên cũ).

Không cần sửa: quyền Org/repo, người duyệt Environment (theo ID), chữ ký commit (danh tính commit là `nguyentrangtinhsu`).

### 2.2. Quy tắc tên

- [ ] Giữ chỗ tên cũ bằng Org TRỐNG: `tsudev-org` ngay, `tsumind-tsudev` sau khi đổi tên. Không tạo repo nào trong đó - repo trùng tên cũ chặn
      chuyển hướng. Cập nhật `TSUMIND_MIGRATION.md` 0.6 bước 5.
- [ ] Cổng kiểm: cấm `tsumind/` làm CHỦ trên GitHub ở lệnh cài và workflow (`github.com/tsumind/`, `tsumind/tap`, `uses: tsumind/`). Không bắt nhầm
      `scoop install tsumind/<gói>` (nhãn cục bộ), `@tsumind/*` (npm nội bộ), `tsumind-org/tsumind`.

### 2.3. Lệnh cài chuẩn (`PACKAGING.md` mục 1, 1.1, 6, 8)

| Hệ | Lệnh chính | Thêm nguồn tay |
| --- | --- | --- |
| Windows | `irm https://tsumind.com/win/<gói> \| iex` | `scoop bucket add tsumind https://tsumind.com/git/scoop-bucket` |
| Linux | `curl -fsSL https://tsumind.com/linux/<gói> \| sh` | kho APT/DNF `pkg.tsumind.com` như cũ |
| winget | `winget install --id tsumind.<Ten> -e` | không cần |
| macOS | `brew install --cask tsumind-org/tap/<gói>` | không cần, `brew` tự thêm |

- Nhiều gói nối bằng `+`; `win/list`, `linux/list` liệt kê. Địa chỉ ngắn chỉ gọi `install.ps1`/`install.sh` đã công bố SHA-256.
- [ ] Repo con CHƯA đổi cho tới khi `tsumind` báo đã đo bằng Scoop thật trên Windows.
- [ ] KHÔNG dùng `tsumind.com/git/homebrew-tap` trong lệnh cài: Homebrew đọc chuyển hướng rồi tự đổi `origin` về GitHub, chạy lại lệnh kèm URL thì
      báo "remote mismatch".

## 3. Bằng chứng (đo 23/12/2026)

- `GET /users/tsudev-org` và `/users/tsumind-dev`: 404 (chưa ai giữ). `tsudev-org/scoop-bucket` vẫn chuyển hướng về `tsumind-org`.
- Người duyệt Environment là `tsumind-tsudev`: `tsumind` production, `tsutramon` release, `linux-packages` packages, `sound-db` production + release,
  `tsutmylink` release.
- `config/ban-quyen.json`, `_meta.json`, `Cargo.toml`, `pubspec.yaml` ở vài repo còn chữ `tsudev-org/` (tsusync, tsumind-infra, agent-kb, linux-packages).

## 4. Tiêu chí xong

- `duyet-pr.py` duyệt được một PR thật trước VÀ sau khi đổi tên; hai mục 2.2, 2.3 vào bộ quy ước; phiếu con gửi các repo ở 2.1.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
