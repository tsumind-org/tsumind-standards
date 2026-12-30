# PHIẾU BÀN GIAO - BG-0004: toàn quyền cho agent mọi repo, giữ 4 rào chắn (gộp XD-0013)

- **Mã phiếu**: BG-0004
- **Từ**: phiên điều phối tsumind-standards (tsudev-standards-22) - **Đến**: phiên điều phối kế tiếp
- **Thời điểm**: 05/12/2026
- **Trạng thái**: XONG (`v13.46.0`, ADR-0024)
- **Lý do bàn giao**: ngưỡng ngữ cảnh (phiên đã làm XD-0011 `13.44.1`, XD-0012 `13.45.0`); việc này là bước lớn mới.

## 1. Quyết định của chủ dự án (05/12/2026, trong phiên này, chọn qua câu hỏi)

Chủ dự án ủy quyền (nguyên văn như XD-0013 mục 1): mọi agent mọi repo `~/projects/*` tự duyệt + gộp mọi thao tác để task/phase không dừng;
toàn quyền dùng tài khoản `nguyentrangtinhsu` để duyệt + gộp PR; agent được đóng Dependabot và xử lý mọi cảnh báo bảo mật.

Chủ dự án CHỌN **"Giữ cả 4 rào chắn"**, mở hết phần còn lại:

1. **Zero Secret Exposure** giữ nguyên (không in/đọc giá trị bí mật; hook `noleak-guard`).
2. **Khoá ký phát hành + khoá updater**: agent không tự xoay/thay.
3. Không `--admin`/vượt ruleset, không force-push `main`, không xoá repo / đổi tên thành tên cũ bất khả xâm phạm; **PR vẫn phải CI xanh**.
4. **Cảnh báo bảo mật**: agent sửa rồi đóng; chỉ đóng không sửa khi báo nhầm, có ghi lý do.

Ngoài 4 điều trên: tự duyệt + gộp MỌI PR của máy (kể cả tệp nhạy cảm, workflow, cổng, làn bản quyền LICENSE/NOTICE/Copyright, B.1b) bằng
`nguyentrangtinhsu`; tự gộp/đóng Dependabot kể cả MAJOR (vẫn qua CI); tự xử lý cảnh báo code scanning/Dependabot/secret scanning (theo điều 4).

## 2. Việc cần làm (Phase mới trong `docs/PLAN.md`, ví dụ `BQ24 - Toàn quyền agent`)

- [ ] ADR-0024 "Toàn quyền agent, giữ 4 rào chắn" (thay phần dừng của ADR-0014/0015/0020/0023; trích quyết định mục 1 làm căn cứ).
- [ ] `scripts/agent-hooks/duyet-pr.py`: bỏ thoát 3 làn bản quyền (ADR-0023) - làn bản quyền thành làn C (rà opus + `--da-ra`); giữ CI xanh,
      không `--admin`; thêm lệnh đóng/gộp Dependabot MAJOR + đóng cảnh báo (kèm lý do) nếu cần. Sửa test `test-duyet-pr.py`.
      Nên vá kèm: `duyet-pr.py` báo "thiếu kiem-tai-khoan-may.sh cạnh duyet-pr.py" thay vì "tài khoản active sai" (AKB LES-20261205-1832-9270).
- [ ] `templates/claude-permissions.json` (+ `autoMode.allow`): cho mọi lệnh duyệt/gộp/đóng Dependabot/đóng cảnh báo; KHÔNG đụng hook
      `noleak-guard`, khoá ký, `--admin`/force-push. Chủ dự án chạy `ap-mau-quyen.py --ghi` (agent không tự áp - hook `quyen-guard`).
- [ ] Ruleset `main` các repo (nhóm quyền ruleset - phiên điều phối): người duyệt bắt buộc = 1 (đáp ứng Scorecard Code-Review nhờ
      `nguyentrangtinhsu`), giữ check bắt buộc; đổi tên check bắt buộc cùng lúc với ruleset (XD-0013 mục 2 điểm 2-3).
- [ ] AGENT_PROTOCOL, SECURITY_BASELINE (12.5/12.9), AGENTS.md (dòng "Tự duyệt và tự gộp"), CLAUDE.md toàn máy: đề nghị chủ dự án sửa dòng
      ADR-0005 "tệp nhạy cảm ⇒ chờ chủ dự án" (agent không tự sửa `~/.claude/CLAUDE.md`).
- [ ] Phát phiếu `HD` tới mọi repo `~/projects/*` (sync bản mới, gỡ ghi chú "chờ chủ dự án" trong AGENTS/STATE, gộp các PR đang treo như
      tsuscan #27); điền "Kết quả" phiếu XD-0013 và nhắn tsuscan-4a.
- [ ] Rà opus độc lập trước khi gộp (làn C). Phát hành MINOR.

## 3. Trạng thái khi bàn giao

- `main` sạch ở `v13.45.0`; chưa có thay đổi nào cho việc này.
- Đã nhắn tsuscan-4a: chủ dự án đã chọn phạm vi, gộp vào BG-0004.
- Chưa theo dõi (không phải của phiên này): `logs/lanes/`, phiếu `DP-0008`.
- Phiếu XK3 vẫn MỞ (nhắc chủ dự án đầu phiên).

## 4. Kết quả

- 31/12/2026: ADR-0024 đã có hiệu lực từ `v13.46.0`, `duyet-pr.py` duyệt làn C theo ADR đó.
