# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Chạy agent Claude Code trên cloud + sao lưu GitHub 3 lớp

- **Mã phiếu**: HD-0172
- **Từ**: phiên máy `~` (thảo luận hạ tầng với chủ dự án) - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 10/12/2026
- **Trạng thái**: ĐANG XỬ LÝ (quy chuẩn xong ở `v13.80.0`; còn Phase CL3; CL5-CL6 dừng 18/12/2026, ADR-0034 mục 3.8)
- **Ưu tiên / hạn**: trung bình - chặn Phase CL3 (nền cloud); CL1-CL2 làm được trước
- **AKB**: chưa (ghi khi có kết quả thí điểm)
- **Kế hoạch đầy đủ**: `C:\Users\tsumind\Downloads\claude-code-cloud-plan.chuan-hoa.md` (bản 2.1)

## 1. Bối cảnh

Chủ dự án (10/12/2026) muốn chuyển việc nặng (sửa code, deps, build, test) của ~50 → 100+ repo lên phiên Claude Code cloud để
giảm tải laptop, laptop chỉ giữ bí mật + bản sao lưu. Chủ dự án đã chốt: gói **Pro**; mọi repo là của cá nhân chủ dự án ⇒ không
có ràng buộc pháp lý cấm xử lý trên cloud, chọn cloud khi tối ưu hơn; ủy quyền agent tự chọn phương án sao lưu và việc viết ADR.

## 2. Đo được (10/12/2026, chỉ đọc)

- `~/projects` 85 GB, ~57 GB là deps/build; 18 tiến trình `claude` local (~225 MB/tiến trình), Gradle ~2 GB; WSL `memory=9GB`.
- **C:, E:, G: là 3 phân vùng của CÙNG một SSD vật lý** (Disk 0, Lexar 512 GB) và VHDX của WSL cũng nằm trên C: ⇒ bản sao lưu ở
  E:/G: chỉ chống hỏng VHDX/xoá nhầm, KHÔNG chống hỏng SSD/mất máy. Hệ sao lưu hiện tại (`sao-luu-tuan` → G:, `.age` ở E:) cùng rủi ro này.
- Tài liệu chính thức (Claude Code 2.1.341): phiên cloud không thu phí VM nhưng trừ hạn mức gói chung với mọi dùng Claude; VM 4 vCPU,
  16 GB RAM, 30 GB đĩa, có Docker; mạng mặc định **Limited**; biến môi trường của môi trường cloud ai dùng cũng đọc được; network
  secret không vào VM; proxy GitHub chỉ cho repo gắn vào phiên; `/web-setup` gửi token `gh` của tài khoản active lên claude.ai.
- Hook `~/.claude` của máy (noleak-guard, quyen-guard, tiếng Việt, không ghi chữ ký AI) KHÔNG chạy trên cloud.

## 3. Việc / đề xuất cho bộ quy ước

- [ ] **ADR mới "Chạy agent trên cloud"** (phiên điều phối viết, chủ dự án đã ủy quyền chốt):
  - Cloud session chỉ: sửa code, test/lint/build Linux-web, mở PR nhánh `claude/*`. CẤM: token production, khoá ký, deploy, gộp PR,
    tạo/đổi tên/xoá repo. Build/ký Windows + Android phát hành giữ ở GitHub Actions tầng 0 (ADR-0003, ADR-0009).
  - Kết nối GitHub CHỈ bằng Claude GitHub App cài theo từng repo; CẤM `/web-setup` (lộ token quyền admin org - trái 12.4 tối thiểu quyền).
  - Môi trường cloud: mạng Limited; KHÔNG bí mật trong biến môi trường; network secret chỉ khi có ADR riêng cho từng khoá (hạn ngắn, phạm vi hẹp).
  - Quy tắc bắt buộc mang lên cloud bằng setup script ghi `/root/.claude/CLAUDE.md` + `.claude/settings.json` trong repo (tắt chữ
    ký AI ở commit/PR, quét bí mật). Gói Pro: tối đa 2 phiên cloud song song, mặc định Sonnet; tăng chỉ khi có số đo hạn mức.
  - Gộp vẫn qua `duyet-pr.py` (ADR-0005/0024); bài học từ phiên cloud ghi mục "Bài học" trong PR, phiên laptop đưa vào AKB.
- [ ] **`DISK_AND_WSL_SAFETY.md` / `SECURITY_BASELINE.md` mục sao lưu**: chuẩn 3-2-1 cho máy agent:
  1. mirror bare mọi repo (mọi tài khoản + org: `tsumind-org`, `TsuGameLabs`, `xanuicam`, `mieubathuong`, `TsuTmyLINK`) trong WSL
     `~/sao-luu/github` - cập nhật mỗi 6 giờ, không prune;
  2. `restic` (mã hoá phía máy) sang G: - hằng ngày, giữ 7 ngày / 4 tuần / 12 tháng;
  3. `restic` sang kho ngoài máy (đề xuất Cloudflare R2 bucket riêng, token tầng 2 chỉ ghi bucket đó, agent tự tạo theo ADR-0031)
     - hằng ngày. Kèm metadata GitHub (issues, PR, releases, rulesets JSON) + tệp release mới nhất của repo có updater - hằng tuần.
  Ghi rõ: E:/G: cùng SSD với C: không tính là "bản sao khác thiết bị". Thử khôi phục mỗi tháng 1 repo ngẫu nhiên.
- [ ] Đối chiếu XD-0048 (gộp tài khoản về `nguyentrangtinhsu`): script sao lưu liệt kê theo ORG + tài khoản, không phụ thuộc tài khoản active.

## 4. Bài học rút ra

- Kiểm phân vùng/đĩa vật lý trước khi coi một ổ là "bản sao lưu khác" (`Get-Partition` + `Get-Disk`).
- Quy tắc bảo vệ nằm ở `~/.claude` của máy không đi theo phiên cloud - phải mang theo repo/môi trường.

## 5. Kết quả (phiên nhận điền)

- 10/12/2026 (phiên bộ quy ước): xác nhận các phân vùng sao lưu cùng ổ vật lý với dữ liệu gốc. ADR-0034, `v13.80.0`; kế hoạch `docs/PLAN.md` Phase CL1-CL6.
- Khác đề xuất: dùng kho restic trên thiết bị thứ hai đã có thay vì thêm kho trên máy chính; repo chỉ được gắn cloud khi có ruleset cưỡng chế phía máy chủ
  và không secret ghi cấp repo (repo Private trên gói Free chưa gắn).
- Phát hiện kèm: XK-0008, LO-0034.
- 11/12/2026, CL2 (phiên "Kế hoạch Claude Code trên cloud"): `v13.81.0` (#389) đã phát hành; mirror lớp 1 + hai timer đã cài, 35/35
  repo, khôi phục thử `tsumind-standards` + `lotus-share` build đạt. Còn 👤 token chỉ đọc (`logs/STATE_LUU_TRU.md`, mục `13.81.0`).
- Còn thiếu so với mục 6: ADR-0034 chưa quy định cloud scheduled tasks và Auto-fix PR - đã ghi vào Phase CL5.

## 6. Bổ sung 10/12/2026 (chủ dự án duyệt) - mô hình chi phí 0 đồng

Gộp vào cùng ADR ở mục 3:
- [x] (17/12/2026, `13.108.0`: ADR-0034 mục 3.6-3.7) Agent tự chạy trên cloud (phiên cloud, cloud scheduled tasks, Auto-fix PR); chỉ build/ký Windows, thiết bị thật, deploy production
      ra GitHub Actions (tầng 0) hoặc laptop. Mục tiêu: 0 chi phí ngoài gói Pro.
- [ ] **Runner GitHub Actions tự host trên Windows của laptop** cho repo PRIVATE cần build Windows vượt hạn mức phút miễn phí:
      CẤM gắn cho repo public (PR từ fork chạy mã lạ trên máy); runner group riêng giới hạn repo; tài khoản Windows quyền thường;
      chỉ nhận job từ `main`/tag (`environment: production`); không giữ token ngoài Environment secret; tắt khi không dùng.
- [x] (ADR-0034 mục 3.3) Không dùng `claude-code-action` làm đường chính (tốn cả hạn mức Claude lẫn phút Actions).
- [x] (ADR-0034 mục 3.3, 3.7 điểm 5) Tự gộp PR của cloud khi CI xanh: NGOÀI phạm vi ADR này - chỉ xét bằng ADR riêng.
- Chi tiết: mục 8 của kế hoạch `C:\Users\tsumind\Downloads\claude-code-cloud-plan.chuan-hoa.md`.
