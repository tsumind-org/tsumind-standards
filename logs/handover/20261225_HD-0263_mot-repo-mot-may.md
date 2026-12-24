# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Mỗi repo chỉ một máy có phiên ghi, và kiểm bản cũ khi mở phiên

- **Mã phiếu**: HD-0263
- **Từ**: phiên máy chính DELL (thư mục home, ngoài repo) - **Đến**: `tsumind-standards` (phiên điều phối, đang chạy trên `TSUMIND-DEV`)
- **Thời điểm**: 25/12/2026
- **Trạng thái**: ĐÓNG 25/12/2026 - quy tắc, công cụ, test ở `v13.150.0`; máy DELL xong đủ 6 bước mục 7
- **Ưu tiên / hạn**: cao
- **AKB**: không

## 1. Bối cảnh

Ngày 25/12/2026 chủ dự án yêu cầu đưa vào bộ quy ước: agent không mở cùng một phiên (cùng repo) trên nhiều máy, và phải xử lý bản trên máy chậm hơn GitHub trước khi làm.
ADR-0048 mục 2.1 mới cấm hai máy làm cùng một **phạm vi việc** (điểm 4) và yêu cầu `git fetch` (điểm 5). Còn thiếu: cấm mở phiên ghi cùng **repo**, bước kiểm bản cũ có kết luận rõ, và cách chuyển phiên giữa hai máy.

## 2. Việc / đề xuất cụ thể

Phiên nhận quyết câu chữ và số phiên bản. Nội dung đề xuất:

- [ ] **Sửa ADR-0048 mục 2.1** (hoặc ADR mới thay điểm 4), thêm vào `AGENT_PROTOCOL.md` mục 2 "Mở phiên" và mục 7:
  1. Mỗi repo, tại một thời điểm, chỉ **một máy** có phiên ghi. Nhiều phiên trên cùng máy vẫn theo mục 3 và mục 7.
  2. Máy khác chỉ được đọc, hoặc gửi phiếu qua một nhánh riêng chỉ thêm tệp trong `logs/handover/`. `MUST NOT` sửa mã, tài liệu chuẩn, `STATE.md`, số phiên bản hay ADR của repo đó.
  3. Mở phiên: chạy bước kiểm ở dưới **trước khi sửa tệp đầu tiên**. Thấy dấu hiệu máy khác đang làm thì dừng, hỏi chủ dự án; không tự đoán là phiên kia đã nghỉ.
  4. Chuyển máy: máy cũ commit, đẩy nhánh, ghi `STATE.md`, đóng phiên; máy mới `fetch`, kiểm rồi mới mở. Việc chưa đẩy ở máy cũ thì chưa được chuyển.
- [ ] **Bước kiểm bản cũ** khi mở phiên, sau `git fetch --prune`:

  | Tình trạng | Cách làm |
  | --- | --- |
  | `main` chậm, không có commit riêng | `git merge --ff-only origin/main` |
  | Có tệp chưa commit | Không `reset`, không `stash` hộ, không xoá. Tệp trùng đường dẫn với commit mới thì dừng và đối chiếu; không trùng thì `--ff-only` vẫn giữ nguyên chúng |
  | `main` có commit riêng | Dừng, đưa commit đó sang nhánh riêng; không ép đẩy |
  | Nhánh đang làm chậm so với `origin/main` | Theo ADR-0048 điểm 5 |

- [ ] **Công cụ**: thêm script chỉ đọc (gợi ý `scripts/kiem-mot-may.sh`) cho hook `SessionStart` in một dòng: số commit chậm/riêng, tệp chưa commit, và nhánh hoặc PR mở mang tiền tố máy khác vừa có commit gần đây. Có test.
  Script không thấy được phiên chưa đẩy gì, nên cần thêm dấu giữ repo mà máy khác đọc được (ví dụ PR nháp mở ngay đầu phiên như điểm 4, ghi rõ máy).
- [ ] **Số phiếu trùng giữa hai máy**: `tsu-phieu moi` có quét mọi ref (`so_lon_nhat_git`) nhưng không tự `fetch`, nên chỉ thấy phiếu tính tới lần `fetch` gần nhất; phiếu máy kia chưa đẩy thì không thấy.
  Đề xuất: `fetch` ngay trước khi cấp, mất mạng thì cấp mã tạm; và đẩy phiếu lên GitHub ngay sau khi tạo.
- [ ] **Xử lý ba mã đã trùng** (mục 3): đổi số bản chưa lên GitHub. Các bản này nằm trên máy DELL, chưa commit, phiên này không đụng vào.
- [ ] Gửi phiếu con cho các repo sau khi phát hành bản mới, và cập nhật khối quy tắc chung trong `CLAUDE.md` của từng máy.

## 3. Bằng chứng

- 24/12/2026: phiên `tsumind-standards` chạy trên `TSUMIND-DEV` trong khi bản trên máy DELL chậm 7 rồi 8 commit và có 11 phiếu chưa commit.
- Đã xử lý bản DELL bằng `git merge --ff-only origin/main`: từ `fc4e2af` tới `6ac3f9b`, không mất tệp nào vì không tệp chưa commit nào trùng đường dẫn.
- Mã trùng, khác nội dung:

  | Mã | Trên GitHub | Chưa commit trên máy DELL |
  | --- | --- | --- |
  | `HD-0251` | `go-github-ung-ho-ten-cu` | `doi-tai-khoan-agent-tsumind-tsudev-thanh-tsumind-dev` |
  | `LO-0064` | `mau-node-va-script-dong-bo` | `sync-thieu-don-ban-build-trang-thai-sao-luu` |
  | `LO-0066` | `ci-cho-con-bao-xanh-nham` | `cong-loi-keu-goi-bat-nham-script-cua-no` |

  `LO-0064` bản DELL có vẻ cùng nội dung với `LO-0065` trên GitHub: đối chiếu trước khi đổi số.

## 4. Bài học rút ra

- Hai máy có hai bản mã nên không ghi đè tệp của nhau; hỏng ở các thứ dùng chung: số phiên bản, số ADR, mã phiếu, `STATE.md`.
- `git status` chỉ đúng sau khi `fetch`: chưa `fetch` thì bản chậm vẫn báo khớp.
- Danh sách phiên trên một máy không cho thấy phiên ở máy khác. Phiên gửi từng khuyên chủ dự án mở phiên điều phối trên máy DELL vì tưởng không có phiên nào đang chạy.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

- **Chọn: một repo một máy ghi**. Đơn giản, chủ dự án tự kiểm được, chặn được cả phần dùng chung.
- Không chọn chia phạm vi việc giữa hai máy trong cùng repo: vẫn đụng số phiên bản, ADR và `STATE.md`.
- Không chọn đồng bộ thư mục giữa các máy: ADR-0048 điểm 1 đã cấm.

## 6. Tiêu chí xong

- Quy tắc nằm trong ADR và `AGENT_PROTOCOL.md`; hook báo đúng ở bốn tình trạng trong bảng, có test.
- `tsu-phieu` không cấp mã đã có trên GitHub, có test. Ba mã trùng đã xử lý.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
  - Quy tắc: ADR-0055 (thay ADR-0048 mục 2.1 điểm 4), `AGENT_PROTOCOL.md` mục 2 và 7.6, `AGENTS.md` mục 3.
  - Công cụ: `scripts/agent-hooks/kiem-mot-may.py`, hook `SessionStart` gọi và in một dòng `[ADR-0055]`. Test 41 ca, gồm đủ bốn tình trạng trong bảng, mất mạng, công cụ treo.
  - Dấu giữ repo: commit khoá `logs/LOCKS.md` đầu tiên, đẩy nhánh, mở PR nháp ngay. Chuyển máy bằng dòng cuối commit `Giao-may: <nhãn>`.
  - `tsu-phieu` `fetch` mọi repo trên máy trước khi cấp mã; repo nhận không `fetch` được thì cấp mã tạm; nhắc đẩy phiếu ngay. Có test mã máy khác vừa đẩy.
- **Ngày**: 25/12/2026
- **Đóng phiếu**: PR #555 đã gộp; ba mã trùng đã xử lý (`LO-0064` bỏ bản DELL, `HD-0251` thành `HD-0264`, `LO-0066` thành `LO-0070`). Chủ dự án xác nhận 25/12/2026: máy DELL đã cài hook.
- **Ghi chú cho phiên gửi**: các bước dưới chỉ làm được trên máy DELL (đã xong).
  1. `git merge --ff-only origin/main` ở `tsumind-standards`, rồi khai nhãn: `git config --global tsumind.may dell`.
  2. Chủ dự án chạy một lần: `/usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi` (cài hook mới). Laptop LM và `TSUMIND-DEV` cũng vậy.
  3. `LO-0064` bản DELL có cùng chủ đề với `LO-0065` trên GitHub (`sync-thieu-don-ban-build-trang-thai-sao-luu`): so bằng `diff`. Giống nhau thì bỏ bản DELL, khác thì đổi mã như bước 4.
  4. `HD-0251` và `LO-0066` bản DELL: `python3 scripts/tsu-phieu.py bi-danh <mã> --repo . --sua <tệp bản DELL>`. Bản đã có trên GitHub giữ mã.
  5. Đẩy mọi phiếu chưa commit bằng một nhánh chỉ gồm `logs/handover/`, rồi nhắn hoặc gửi phiếu để phiên này đóng HD-0263.
  6. Khối quy tắc trong `CLAUDE.md` chung của máy DELL: thêm một dòng trỏ tới ADR-0055. `TSUMIND-DEV` không có tệp này.
  - Không gửi phiếu con cho từng repo: quy tắc tới các repo qua lần đồng bộ quy ước, còn hook chạy cho mọi repo ngay khi cài trên máy.
