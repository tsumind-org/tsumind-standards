# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Dựng máy lập trình Windows + WSL mới: cấu hình đã chạy, bẫy đã gặp, chỗ lệch quy ước

- **Mã phiếu**: KN-0118
- **Từ**: phiên cấu hình máy `Máy dev WSL cho Claude` (không thuộc repo nào) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 17:25 01/01/2027
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: vừa
- **AKB**: không (máy này chưa cài `akb`)

Phiếu con cho UBND: `KN-T9G0Z.ubnd`. Mã tạm vì nhãn `asus` của máy chưa có trong `DU_MAY` (mục 5, việc cuối).
Repo này công khai nên phiếu không ghi tên máy, tên tài khoản hay phần mềm riêng của nơi làm việc.

## 1. Bối cảnh

Chủ dự án yêu cầu biến một laptop Windows 11 mới (6 nhân, 8 luồng, 16 GB RAM, NVMe 512 GB) thành máy chạy agent qua tmux, rồi cài PostgreSQL,
Redis và chia lại ổ. Phần lớn việc làm trước khi bộ quy ước được clone về máy, nên phiên chưa đọc `DISK_AND_WSL_SAFETY.md` và
`MACHINE_REBUILD.md`. Chủ dự án yêu cầu gửi phiếu để hai kho tri thức có đủ cách làm. Mục 3 ghi riêng những chỗ làm lệch quy ước.

## 2. Cấu hình đã áp dụng

| Phần | Đã làm | Kiểm chứng |
| --- | --- | --- |
| Nền | Ubuntu 26.04, WSL 3.0.5, systemd | `systemctl --failed` rỗng |
| `/etc/wsl.conf` | `appendWindowsPath=false`, automount `metadata,umask=22,fmask=11`; `env.sh` thêm lại 3 thư mục Windows cần dùng | Chưa: cần khởi động lại WSL |
| `.wslconfig` | `memory=9GB`, `processors=7`, `swap=8GB`, hai mốc idle `-1`, `autoMemoryReclaim=dropCache` | Chưa: cần khởi động lại WSL |
| sysctl | `max_user_watches=1048576`, `max_user_instances=1024`, `swappiness=10`, `overcommit_memory=1` (cho Redis) | `sysctl` đọc lại đúng `max_user_watches`; các giá trị khác không đọc lại |
| Runtime | `mise`: Node, pnpm, Bun, Python 3.14, uv, Go, Rust. Node cài bản LTS 26; sau đó cấu hình chung đã đổi sang 22, không phải do phiên này | `command -v` trong shell không tương tác ra đúng shim |
| Rust | `sccache` + `clang` + `mold` trong `~/.cargo/config.toml` | Build thử; `readelf -p .comment` có `mold` |
| C/C++ | `CMAKE_GENERATOR=Ninja`, launcher `ccache`, `MAKEFLAGS=-j$(nproc)` | Build thử; `ccache -s` có 2 lượt. Chưa đo mức nhanh hơn |
| Docker | `docker.io` trong WSL, bật `docker.socket`, tắt `docker.service` lúc khởi động | `docker run hello-world` đạt |
| PostgreSQL 18 | apt; `conf.d/10-dev.conf`: chỉ `localhost`, `shared_buffers=512MB`, `random_page_cost=1.1`, `synchronous_commit=off`; role theo tài khoản Linux có `CREATEDB`, không superuser | Tạo, ghi, đọc, xoá database thử |
| Redis 8 | apt; `include /etc/redis/conf.d/10-dev.conf`: chỉ loopback, `maxmemory 512mb` | `PING`, `SET` đạt |
| Ổ đĩa | Bố cục `C, D, E, Recovery`: xoá D, E trống, nới C 324 lên 434 GB, tạo lại D 30 GB, E 10 GB | `Get-Partition` đúng số, ổ báo `Healthy`, nhật ký kernel không có lỗi ext4 |
| Windows | Gỡ app theo tên chủ dự án duyệt, bật `LongPathsEnabled`, không ngủ khi cắm sạc | Truy vấn lại |

Lệnh mở phiên `agent <repo> [việc]` của phiên này trùng mục đích với `da` trong `scripts/terminal`. Phiên
`Cấu hình terminal/tmux theo tsumind-standards` đã nhận phần terminal, `.wslconfig` và linger (mục 3 điểm 3), đã cài `da`, `nang`; chủ dự án
đã chạy script áp dụng phần còn lại.

## 3. Chỗ lệch quy ước

1. **Nới phân vùng chứa `ext4.vhdx` khi distro đang chạy**, trái `DISK_AND_WSL_SAFETY.md` D2 điểm 1. Cũng không đủ D1: không kiểm dirty bit, không có
   bản sao lưu hay điểm khôi phục. Chưa thấy hỏng, nhưng đó không phải bằng chứng cách làm an toàn. `MUST NOT` lấy làm mẫu.
2. **Xoá tệp trong `%TEMP%`** (gói cài WSL, thư mục WinGet, `wct*.tmp`), trái mục 8 điểm 3.
3. **`.wslconfig` lúc đầu sai mục 5.3** (`memory=10GB`, thiếu `processors` và hai mốc idle, chưa bật linger). Đã sửa đúng chuẩn 01/01/2027:
   `memory=9GB`, `processors=7`, hai mốc `-1`, linger bật. Còn chờ `wsl --shutdown` để có hiệu lực.
4. **DNS**: `/etc/resolv.conf` vẫn do WSL sinh, chưa theo `MACHINE_REBUILD.md` mục 18 điểm 1.
5. **Git toàn cục** thiếu `pull.ff only` và ký commit (mục 18 điểm 6, mục 19).
6. **Quyền root qua `wsl.exe -u root`** vì agent không nhập được mật khẩu sudo. Chủ dự án đồng ý ở chính phiên đó, chỉ cho cài gói và cấu hình hệ thống.
   Cách này bỏ qua mật khẩu sudo, trong khi mục 18 điểm 7 để 👤 chạy script: cần quy ước nói rõ có được phép không.

## 4. Bẫy đã gặp và cách xử lý

| Triệu chứng | Nguyên nhân | Cách xử lý |
| --- | --- | --- |
| DISM `/StartComponentCleanup` như treo: `dism.log` đứng yên, CPU gần 0 | Việc thật do `TiWorker` làm | Xem `CBS.log` còn tăng không, đừng ngắt. Lần này mất 19 phút |
| Gỡ cài đặt kiểu NSIS trả về ngay nhưng app còn | Trình gỡ có thể chạy tiếp ở tiến trình con | Chờ khoá `Uninstall` trong registry biến mất, có hạn giờ |
| Trình gỡ trả mã khác 0 (gặp mã 19) dù đã gỡ | Mã thoát không đủ tin | Kiểm khoá registry và thư mục cài |
| Gỡ app xong ổ không trống thêm nhiều | Bộ cập nhật để lại 7 GB `package.7z` trong `ProgramData` | Kiểm thư mục dữ liệu mồ côi, đúng bước 1 của mục 8 |
| `winget` cài font báo `No applicable installer found` | Chạy với `--scope user` | Tải bản phát hành, đối chiếu SHA-256, đăng ký font ở HKCU |
| Terminal không nhận tên font | Windows đăng ký là `JetBrainsMono NF`, không phải `JetBrainsMono Nerd Font` | Đọc tên thật bằng `InstalledFontCollection` |
| Xoá rồi tạo lại phân vùng có BitLocker | Khoá cũ của ổ đó hết tác dụng. Windows tự mã hoá lại, nhưng ngay sau đó bảo vệ vẫn `Off` | Xem `manage-bde -status`, chờ `Protection On` mới cất dữ liệu; cất khoá khôi phục mới |
| `grep` không in dòng nào từ log do PowerShell ghi | `grep` coi tệp là nhị phân | Dùng `grep -a` |
| tmux thử nghiệm báo `File name too long` | Đường dẫn socket quá dài do `TMUX_TMPDIR` nằm sâu | Dùng thư mục ngắn |

## 5. Việc / đề xuất cụ thể

- [x] `MACHINE_REBUILD.md` mục 14: thêm bước 0 "clone và đọc bộ quy ước TRƯỚC khi cấu hình máy hay đụng ổ đĩa". Đây là nguyên nhân gốc của mục 3.
- [x] `DISK_AND_WSL_SAFETY.md`: thêm quy trình chia lại ổ (mục 6 phiếu này), chạy khi WSL đã tắt.
- [x] `DISK_AND_WSL_SAFETY.md` mục 3 hoặc 8: thêm các bẫy ở mục 4.
- [x] `MACHINE_REBUILD.md` mục 18: thêm PostgreSQL và Redis qua systemd, chỉ loopback, cấu hình ở tệp riêng trong `conf.d`; cân nhắc `mold`, `sccache`, `ccache`.
- [x] Phân xử: `mise` hay bản Node di động (mục 18 điểm 4); `wsl.exe -u root` có được phép; `MAKEFLAGS=-j$(nproc)` có hợp với hàng đợi `nang` khi chạy nhiều agent.
- [x] Thêm máy thứ tư, nhãn `asus` (chủ dự án đặt 01/01/2027). Các chỗ cần sửa, tìm bằng `git grep`, có thể chưa đủ:
  - `scripts/tsu-phieu.py:278` `DU_MAY`: số dư 0 đã để dành.
  - `scripts/tsu-kenh.py:40,45,77,379`: `MAY`, biểu thức `DAU`, câu báo lỗi, bộ lọc nhãn `tu:`/`den:`; rồi chạy `tsu-kenh cai`.
  - `scripts/agent-hooks/kiem-mot-may.py:19,198`, `scripts/agent-hooks/phase-context.py:439`, `scripts/kv/dat-khoa-may.sh:3,18`.
  - Tài liệu: `MACHINE_REBUILD.md:30,165`, `AGENT_PROTOCOL.md:918`, ADR-0055.
  - Tới khi xong: máy này không gửi được `tsu-kenh`, và `MUST NOT` chạy `tsu-phieu chinh-thuc` ở đây vì số cấp ra có thể trùng máy khác. Đổi mã ở máy có nhãn hợp lệ.
  - `dieuphoi.may` là khoá riêng của repo UBND, không đổi theo.

## 6. Quy trình chia ổ đề xuất

Rút từ script đã chạy, bổ sung phần còn thiếu ở mục 3. **Bản bổ sung này chưa được chạy thử.**

1. Chỉ đọc: bố cục, nội dung từng ổ kể cả thùng rác, BitLocker, pagefile, app hoặc dịch vụ trỏ tới ổ sắp xoá.
2. Đủ D1: dung lượng trống, sức khoẻ ổ, dirty bit, bản sao lưu. Cắm sạc; không có DISM hay cập nhật đang chạy.
3. 👤 xác nhận đã có khoá khôi phục BitLocker, rồi tắt WSL khi mọi phiên đã bàn giao. Agent trong WSL không tự chạy được từ bước này.
4. Ngay trước khi xoá, script kiểm lại đúng thứ tự phân vùng và ổ thật sự trống; khác thì dừng, không sửa gì.
5. Xoá, nới, tạo lại; ghi nhật ký trước và sau. Không đụng phân vùng Recovery.
6. Kiểm lại kích thước, sức khoẻ, `manage-bde -status`, rồi mở WSL và xem lỗi ext4.

## 7. Bài học rút ra

- Máy mới: lấy bộ quy ước về trước, cấu hình sau.
- Ổ "trống" theo lời kể vẫn phải kiểm lúc lập kế hoạch và ngay trước khi xoá.
- Tin trạng thái đọc lại, không tin mã thoát của trình gỡ.
- Ghi "chưa kiểm chứng" cho phần cần khởi động lại.

## 8. Tiêu chí xong

- Mỗi đề xuất ở mục 5 được đưa vào quy ước hoặc ghi lý do không đưa.

## 9. Kết quả (phiên nhận điền)

- **Đã làm**: cả sáu đề xuất đã vào `v13.194.0` (PR #675). `MACHINE_REBUILD.md` mục 14 bước 0, mục 18 điểm 9-12; `DISK_AND_WSL_SAFETY.md` D2 điểm 6 và mục 8; công cụ và hook nhận nhãn `asus`.
  Phân xử: `mise` dùng được nếu `node --version` đúng `toolchains.json`; agent không tự dùng `wsl.exe -u root`; không đặt `MAKEFLAGS` toàn cục.
- **Ngày**: 01/01/2027
- **Ghi chú cho phiên gửi**: cài lại `tsu-kenh`, `tsu-phieu`, `ten-phien` từ `v13.194.0`. Quy trình chia ổ ghép từ phiếu này chưa chạy thử trọn vẹn.
