# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Ưu tiên ngay: đẩy repo còn dở, sao lưu ngoài git, rồi nén VHDX trả dung lượng ổ C (hướng dẫn từng bước cho chủ dự án)

- **Mã phiếu**: XD-0080
- **Từ**: tsudisk (phiên `BG-0019`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 18/12/2026
- **Trạng thái**: ĐANG XỬ LÝ (quét + đẩy xong 18/12/2026; còn việc 👤 nén VHDX)
- **Ưu tiên / hạn**: cao - làm NGAY, trước mọi build lớn mới
- **AKB**: không

## 1. Bối cảnh

Chủ dự án muốn lấy lại dung lượng thật cho ổ C (trống 31 GB / 389 GB) MÀ KHÔNG ảnh hưởng mã nguồn và dữ liệu của mọi dự án trong `~/projects`.
Không có ổ ngoài; ổ gắn sẵn `E:` trống 9,4 GB và `G:` trống 27 GB đều không đủ chứa bản sao ~117 GB. Có một máy Linux Mint (LM) có thể làm nơi sao lưu
qua mạng LAN (chưa biết dung lượng trống, chưa biết SSH được không).

Xung đột cần phiên điều phối quyết: quy tắc D2.3/D2.4 yêu cầu `wsl --export` đầy đủ + ổ chứa còn trống ≥ kích thước VHDX + 10% trước khi nén, mà máy
hiện KHÔNG đáp ứng (ổ C trống 31 GB, chưa có chỗ sao lưu đầy đủ). Cần một phương án có chủ dự án duyệt (mục 5).

Agent KHÔNG được tắt WSL, nén VHDX hay chạy `e2fsck` (D2/mục 2): toàn bộ mục 2.C là việc 👤 của chủ dự án, agent chỉ soạn lệnh và kiểm chỉ-đọc.

## 2. Việc / đề xuất cụ thể

### 2.A. Phiên điều phối làm NGAY (agent, chỉ-đọc + đẩy nhánh)

- [ ] Gửi tới MỌI phiên đang có repo (phiếu `HD`/`LO` + `SendMessage`): trước khi chủ dự án nén, mỗi repo tự `git status --short`, commit phần dang dở
      (hoặc `git stash` có chú thích), đẩy NHÁNH làm việc (không đẩy trực tiếp `main`; quy tắc repo có thể chặn) và mở PR nếu cần.
- [ ] Quét chỉ-đọc toàn `~/projects` và ghi bảng kết quả vào phiếu này (mục 3): repo nào còn tệp chưa commit, commit chưa đẩy, nhánh chưa có remote, stash.
      Lệnh mẫu (chỉ đọc, không đổi gì):
      ```bash
      for d in ~/projects/*/; do [ -d "$d/.git" ] || continue
        echo "== $d"; git -C "$d" status --short | head -5
        git -C "$d" log --branches --not --remotes --oneline | head -5   # commit CHƯA có trên remote
        git -C "$d" stash list | head -3
      done
      ```
- [ ] Danh sách thứ NGOÀI git (git push không cứu được): `~/.config/tsumind` (token/khoá, ~11 MB), `~/agent-kb` (~121 MB, bản gốc private
      `tsumind-org/agent-kb` - `akb sync` trước), tệp `.env`/`.dev.vars` bị gitignore trong từng repo, keystore/khoá ký, cơ sở dữ liệu cục bộ,
      `~/.local/share/tsumind`. Lập danh sách ĐƯỜNG DẪN (không in giá trị) cho chủ dự án.
- [ ] Chốt phương án sao lưu (mục 5) và hỏi chủ dự án: LM còn trống bao nhiêu GB, SSH được từ Windows không, tên distro (`wsl -l -v`).

### 2.B. Hướng dẫn chủ dự án - chuẩn bị (làm trước, mất ít thời gian, không rủi ro)

1. **Đóng mọi phiên** Claude/terminal/IDE đang dùng WSL; chờ phiên điều phối báo "đã đẩy xong".
2. **Kiểm đã đẩy hết**: chạy lại vòng lặp ở 2.A, mong đợi: không còn dòng `git log` (commit chưa đẩy) và `status` rỗng ở mọi repo.
3. **Sao chép phần ngoài git sang LM, mã hoá** (trong WSL):
   ```bash
   tar -C ~ -cf - .config/tsumind agent-kb .local/share/tsumind | age -p -o /tmp/ngoai-git.tar.age
   scp /tmp/ngoai-git.tar.age <user>@<LM>:~/sao-luu/ && sha256sum /tmp/ngoai-git.tar.age
   ```
   (so sha256 hai đầu; nhớ mật khẩu `age`; xoá `/tmp/ngoai-git.tar.age` sau khi kiểm.) Bí mật KHÔNG được in ra màn hình.
4. **Dọn bản build** theo mục 6.1 trong repo MÌNH sở hữu (mỗi phiên tự làm phần của mình): xem phiếu `HD-0237`.
   Đo trước/sau: `du -sh ~/projects/*/ | sort -h | tail`.

### 2.C. Hướng dẫn chủ dự án - nén VHDX (việc 👤, PowerShell trên Windows)

1. **Xác định VHDX và đo trống** (PowerShell thường):
   ```powershell
   Get-Item "$env:LOCALAPPDATA\wsl\*\ext4.vhdx","$env:LOCALAPPDATA\Packages\*\LocalState\ext4.vhdx" -ErrorAction SilentlyContinue |
     Select FullName,@{n='GB';e={[math]::Round($_.Length/1GB,1)}}
   Get-PSDrive C | Select @{n='FreeGB';e={[math]::Round($_.Free/1GB,1)}}
   wsl -l -v
   ```
   Ghi lại: đường dẫn VHDX, GB hiện tại, FreeGB, tên distro.
2. **Sao lưu đầy đủ** (D2.4) - chọn MỘT, theo quyết định ở mục 5:
   - Có chỗ ≥ ~130 GB trống trên LM: `wsl --export <distro> -` đẩy qua SSH nếu bản `wsl` hỗ trợ stdout (kiểm `wsl --export --help`), HOẶC tạo
     tệp `.tar` ở nơi có chỗ rồi chép. Tệp thiếu `.sha256` = chưa hoàn tất (mục 2 điểm 5).
   - KHÔNG sao lưu đầy đủ (rủi ro cao hơn, cần chủ dự án ghi nhận chấp nhận): chỉ dựa vào bước 2.B.3 + toàn bộ code đã trên GitHub.
3. **Tắt WSL đúng cách** (chủ dự án tự gõ; agent không được): `wsl --shutdown`, rồi chờ THEO ĐIỀU KIỆN (không `sleep` cố định):
   `wsl -l --running` rỗng VÀ không còn `vmmem`/`vmmemWSL` trong Task Manager.
4. **Nén** (PowerShell chạy Administrator) - chọn MỘT:
   - Có module Hyper-V: `Optimize-VHD -Path "<đường dẫn ext4.vhdx>" -Mode Full`
   - Không có: `diskpart` ⇒ `select vdisk file="<đường dẫn>"` ⇒ `attach vdisk readonly` ⇒ `compact vdisk` ⇒ `detach vdisk` ⇒ `exit`
   Nếu lệnh báo thiếu chỗ ⇒ DỪNG, không ép; quay lại phiên điều phối (mục 5).
5. **Kiểm sau nén**: `Get-Item` đo lại GB và `FreeGB` ổ C; mở WSL, chạy `git -C ~/projects/<repo> status --short` ở vài repo và `df -h /`.
   Không có tệp mất/lỗi ⇒ ghi dòng vào sổ nén (ngày, GB trước/sau).
6. Có dấu hiệu hỏng (`I/O error`, ổ gắn chỉ-đọc, `git fsck` lỗi) ⇒ DỪNG, không ghi thêm, báo phiên điều phối (xử lý theo phiếu `WR1-DISK`).

### 2.D. Ghi chú về rủi ro (cho chủ dự án đọc)

- Nén chỉ thu hồi khối ext4 đã báo trống; không đụng khối đang chứa mã, `.git`, `.env`. Rủi ro chủ yếu: tắt WSL giữa lúc còn ghi, ổ C hết chỗ giữa chừng,
  và VHDX đã có tiền sử hỏng (sự cố 27-28/11).
- Sau khi nén, kích thước VHDX vẫn sẽ phình lại nếu không thi hành `HD-0237`.

## 3. Bằng chứng

- 18/12/2026: `df -h /mnt/*` ⇒ C: 389 G, trống 31 G; E: 31 G, trống 9,4 G; G: 56 G, trống 27 G; ổ WSL dùng 117 G.
- `~/.config/tsumind` ≈ 11 MB, `~/agent-kb` ≈ 121 MB (đo `du -sh`).
- Bảng quét repo (18/12/2026, chỉ đọc, đối chiếu từng nhánh với PR đã gộp trên GitHub). Hầu hết "chưa commit" là phiếu `logs/handover` chưa commit (đúng thiết kế
  phiếu); 113/125 nhánh "chưa có trên remote" đã có PR gộp kiểu squash nên không mất gì.

  | Việc | Repo / nhánh | Kết quả |
  | --- | --- | --- |
  | ĐÃ ĐẨY (không ép), SHA khớp remote | `tsuscan` feat/p12-tu-mo-lai-sau-cap-nhat; `tsuguard` chore/sync-v13.78.0; `qulythuchi` chore/hd0007-site-tsumind; `app-la-ban` phase/m1a-app; `tsudev-nuicam3d` dot-9-q6, dot3-phase-5-16, u1-gon-ban-do; `tsulink` docs/state-truoc-khoi-dong-lai; `tsutmylink` qt3/worker-ky | KHỚP |
  | BỊ CHẶN bởi hook điều phối | `ubnd` feat/thuy-van-theo-tai-khoan (1 commit) | phiên `ubnd` tự đẩy sau khi bàn xong vùng; không dùng cờ bỏ qua |
  | PHÂN KỲ với remote (cần ép đẩy, cấm) | `app-la-ban` phase/a8b (đi trước 3, sau 1); `tsudev-nuicam3d` sec4-sua-cron (đi trước 3, sau 1) | phiên chủ repo rebase/gộp rồi đẩy |
  | Chưa có PR, cũ, chưa đẩy | `tsudev` chore/t2-thuong-hieu-tsudev, docs/cp4a-ket-qua-merge, feat/docs-search; `tsuscan` dbot14, dbot15; `ubnd` dependabot-1365 | cũ hoặc Dependabot tạo lại được; nằm trong bản xuất đầy đủ |
  | Cây làm việc có SỬA ĐỔI chưa commit (không phải phiếu) | `app-la-ban` (3 tệp `packages/`), `app-la-ban-a9` (3), `tsutramon-wt-tm9` (41, `.standards`), `tsuscan-thu-apk` (9, đã cất bản vá), `tsuscan-thu-1402` (2), `wedding-sumy` (1), `quansu-xanuicam` (1), `ubnd-ap-an-hoa` (2) | phiên chủ repo commit hoặc bỏ |
  | Tệp lớn chưa theo dõi | `wedding-sumy`: 3 tệp `.mp4`; `ubnd-ttpvhcc-qr`: 1 ảnh `.png` | chủ dự án quyết giữ hay bỏ |
  | Stash | `ubnd`: 6 stash cũ (agent-1, agent-2, agent-06...) | phiên `ubnd` xem lại |

  Chỉ phiên `tsudisk` đang mở; không còn phiên nào khác giữ các repo trên (ListAgents 18/12/2026).
- Ngoài git (đường dẫn, không giá trị): `~/.config/tsumind` (11 MB), `~/agent-kb` (121 MB, bản gốc private `tsumind-org/agent-kb`), `~/.local/share/tsumind` (118 MB),
  `~/.claude` (2,4 GB, gồm hook và lịch sử phiên), `~/sao-luu/don-dep-20261218` (344 MB: APK phát hành, ký hiệu gỡ lỗi, bản vá clone thử), `.env`/`.dev.vars`/keystore
  bị gitignore trong từng repo, cơ sở dữ liệu cục bộ. `khung-bao-tri` đã xuất đầy đủ distro nên các thứ này nằm trong bản xuất; chỉ cần `age` riêng nếu chép thủ công.

## 4. Bài học rút ra

- Lấy lại dung lượng ổ C = nén VHDX, mà nén cần sao lưu + chỗ trống: nếu máy không có ổ ngoài thì quy tắc D2.3/D2.4 tự chặn người dùng ngay lúc cần nhất. Bộ quy ước nên có sẵn
  đường thoát được duyệt (ví dụ sao lưu qua LAN sang máy Linux, hoặc mục "ngoại lệ có ký nhận").
- `git push` chỉ bảo vệ mã đã theo dõi; bí mật, `.env`, khoá ký, AKB và tệp ngoài git cần danh sách và đường sao lưu riêng.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Sao lưu đầy đủ `wsl --export` sang LM qua LAN rồi nén | Đúng D2.4, an toàn nhất | Cần LM trống ≥ ~130 GB, mất thời gian; có thể cần tệp tạm trên ổ C | tsudisk (đề xuất, chờ số đo LM) |
| B. Chỉ đẩy git + sao lưu mã hoá phần ngoài git, rồi nén tại chỗ | Nhanh, rẻ; bảo vệ mã và bí mật | Trái chữ D2.4 (không có bản sao đầy đủ); cần chủ dự án ký nhận ngoại lệ | tsudisk (phương án dự phòng) |
| C. Chuyển VHDX sang ổ rộng hơn | Giải quyết lâu dài | Chưa có ổ phù hợp | - |
| D. Bật sparse VHD | Tự trả dung lượng | Đang bị cấm (WR1); cần ADR + sao lưu | - |

Đề xuất: A nếu LM đủ chỗ; không thì B kèm ghi nhận ngoại lệ có thời hạn của chủ dự án, rồi tiến tới C. Phiên điều phối quyết.

## 6. Tiêu chí xong

- Mọi repo trong `~/projects`: không còn commit/nhánh/stash chưa đẩy (hoặc có ghi chú lý do); danh sách ngoài-git đã sao lưu mã hoá và đã kiểm sha256.
- Chủ dự án nén xong, ổ C lấy lại dung lượng đo được; mọi repo `git status` bình thường; sổ nén có dòng mới.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: quét chỉ-đọc toàn `~/projects` (mục 3); đẩy 9 nhánh chưa có trên remote, đối chiếu từng SHA; không ép, không đụng `main`. Đo phần ngoài git. Phương án
  chốt: **A** (sao lưu đầy đủ sang LM rồi nén tại chỗ bằng khung bảo trì ADR-0025; đã có sẵn, lần trước 07/12 291,7 ⇒ 120,1 GB). Không chọn B (không có bản đầy đủ).
  Dọn build theo 6.1: Linux 243 ⇒ 118 GB (phiếu `HD-0237`, bộ quy ước `v13.111.0`).
- **Ngày**: 18/12/2026
- **Ghi chú cho phiên gửi**: còn việc 👤: bật laptop LM (sao lưu LM trượt liên tiếp từ 07/12), rồi chủ dự án chạy `khung-bao-tri.cmd` (hướng dẫn trong báo cáo cho chủ dự án).
  Hai nhánh phân kỳ và nhánh `ubnd` chờ phiên chủ repo.
