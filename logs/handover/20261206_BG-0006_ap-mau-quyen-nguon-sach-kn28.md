# PHIẾU BÀN GIAO BG-0006 - KN28: `ap-mau-quyen.py` lấy mọi đầu vào từ bản `main` tải sạch (rà opus #312 lần 2 CHẶN)

- **Mã phiếu**: BG-0006
- **Từ**: phiên điều phối tsumind-standards (dừng ở ngưỡng ngữ cảnh) - **Đến**: phiên điều phối kế
- **Thời điểm**: 06/12/2026
- **Trạng thái**: ĐÓNG (06/12/2026)

## 1. Trạng thái

- PR #312 (nhánh `feat/kn-0028-lenh-dung-rieng`, `13.48.0`, CI xanh ở commit trước): KN-0028 - `quyen-guard.py` nhóm D (65/65),
  `ap-mau-quyen.py --ghi` cài tệp hook, `phase-context.py` nhắc `[12.9]` (timeout 5 giây). Rà opus lần 1 CHẶN 4 điểm ⇒ commit `0ae5956`
  sửa; lần 2: (b) (c) (d) ĐẠT, **(a) CHƯA ĐẠT** ⇒ CHƯA GỘP.
- Nhánh `fix/lo-0019-tsu-phieu-trung-ma` (đã đẩy, CHƯA mở PR): LO-0019 - `cap_so` quét `git log --all` tên tệp `logs/handover` của repo
  nhận; `bi-danh <LOAI-NNNN> --sua <tệp đến sau>` đổi mã khuôn mới bị trùng (tên tệp + dòng **Mã phiếu** + ghi sổ). Test 59/59. Sau khi
  #312 gộp: rebase, VERSION/CHANGELOG (PATCH), MANIFEST, PR, gộp, thẻ; `install -m 755 scripts/tsu-phieu.py ~/.local/bin/tsu-phieu`; điền
  Kết quả LO-0019 + nhắn tsudev-5d: phiếu tsudisk (đến sau, MỞ) đổi mã bằng `tsu-phieu bi-danh XD-0005 --repo ~/projects/tsudev --sua
  <tệp 20261205_XD-0005_tsudisk-...>`.

## 2. Việc kế (điểm (a) lần 2 - lối vòng đã thực nghiệm)

`git replace <blob origin/main> <blob độc>` hoặc ghi đè object rời trong `.git/objects` làm `git show origin/main:...` trả mã chưa gộp
trong khi `kiem_origin_that()` vẫn cho qua (chỉ so SHA commit). Thêm: `nap_kiem()` và `templates/claude-permissions.json` vẫn đọc từ cây
làm việc (lỗ có từ trước, nay lời nhắc tự động làm nó dễ khai thác hơn). Thiết kế sửa:

- [x] `--ghi`: tạo repo trần tạm (`tempfile.mkdtemp`, 700), env sạch `GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1`, bỏ mọi `GIT_*`
      kế thừa; `git init --bare` + `git fetch --no-tags <URL chính thức> refs/heads/main` (index-pack kiểm băm); đọc tệp hook + MẪU quyền +
      `scripts/kiem-quyen-claude.py` từ `FETCH_HEAD` (nạp module từ tệp tạm); in SHA commit `main` đã dùng; xoá repo tạm.
- [x] `--kiem` (SessionStart, không mạng): giữ so với `origin/main` cục bộ chỉ để NHẮC (không cài gì) - ghi rõ trong docstring.
- [x] Lệnh cho chủ dự án: `! python3 ~/.claude/hooks/ap-mau-quyen.py --ghi` (bản cài, lớp A bảo vệ) thay cho bản repo; lần đầu (bản cài
      còn cũ) chạy bản repo MỘT lần sau khi kiểm `git -C <repo> status` sạch và đang ở `main` = GitHub. Sửa `LENH_DUNG`, chuỗi gợi ý
      `--kiem`, README, AGENT_PROTOCOL 4c, CHANGELOG.
- [x] Phụ: `quyen-guard.py` nhóm D - thay `$(...)` thành một từ (như `tu()`) trước shlex để giữ gợi ý cho ca `GH_TOKEN=$(...) python3 ...`.
- [x] Test (repo git giả có `main` + `git replace` ⇒ vẫn cài đúng bản fetch), rà opus lần 3, gộp #312, thẻ `v13.48.0`.

## 3. Hàng đợi sau đó

KN-0029 (check-naming in 50 dòng + allowlist theo nội dung), DP-0008 (Play Console, hạn trước 25/12), 👤 [OWNER] chạy dòng `!` khi #312 gộp.

## 4. Bài học rút ra

- Công cụ cài rào chắn chạy bằng tay chủ dự án KHÔNG được đọc bất kỳ đầu vào nào từ vùng agent ghi được (cây làm việc, `.git` cục bộ, ref,
  object, config) - kể cả qua `git show` của ref "đã gộp". Chỉ tin nội dung tải mới với cấu hình sạch, hoặc bản cài nằm trong vùng hook bảo vệ.

## 5. Kết quả (phiên nhận điền)

- 06/12/2026: làm đủ mục 2 (`770c2f7`, `da9887c`). Rà opus lần 3 CHẶN thêm 3 điểm (python3/curl theo PATH với `~/.local/bin` đứng đầu, thiếu `-I`, thiếu `curl -q`) ⇒ lệnh dùng `/usr/bin` + `-I` + `-q --proto =https`, `phase-context` chỉ nhắc 2 lệnh hằng. Lần 4 ĐẠT. #312 gộp (`bf20f8b`), thẻ + Release `v13.48.0`. LO-0019 lên `13.48.1`.
- Bài học thêm: lệnh đưa chủ dự án chạy cũng là đầu vào - gọi chương trình bằng đường dẫn tuyệt đối, tắt mọi tệp cấu hình người dùng (`python3 -I`, `curl -q`).
