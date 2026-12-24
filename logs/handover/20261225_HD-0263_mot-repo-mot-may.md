# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Mỗi repo chỉ một máy có phiên ghi, và kiểm bản cũ khi mở phiên

- **Mã phiếu**: HD-0263
- **Từ**: phiên máy chính DELL (thư mục home, ngoài repo) - **Đến**: `tsumind-standards` (phiên điều phối, đang chạy trên `TSUMIND-DEV`)
- **Thời điểm**: 25/12/2026
- **Trạng thái**: MỞ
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
- [ ] **Số phiếu trùng giữa hai máy**: `tsu-phieu moi` có quét mọi ref (`so_lon_nhat_git`) nhưng còn hai lỗ:
  - không tự `fetch`, nên chỉ thấy phiếu tính tới lần `fetch` gần nhất;
  - chỉ quét ref của **repo nhận**, còn repo khác chỉ xem tệp trong cây làm việc. Mã cấp toàn hệ nên vẫn trùng: ngày 25/12/2026 công cụ trên máy DELL định cấp `LO-0067`, trong khi `LO-0067`, `LO-0068`, `LO-0069`
    đã có trên GitHub ở `tsumind-nuicam3d`, `tsumind`, `tsudisk`.

  Đề xuất: `fetch` rồi quét ref của mọi repo trong `~/projects`; mất mạng thì cấp mã tạm; đẩy phiếu lên GitHub ngay sau khi tạo.
- [x] **Ba mã đã trùng** (mục 3): phiên gửi xử lý 25/12/2026 ở nhánh `dell/docs/phieu-ton-20261225`. `HD-0251` thành `HD-0264`, `LO-0066` thành `LO-0070`; `LO-0064` đã có trên GitHub là `LO-0065`.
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

  Hai phiếu khác trên máy DELL cũng là bản cũ của phiếu đã đổi số trên GitHub: `HD-0242` (nay `HD-0243`), `HD-0243` (nay `HD-0252`).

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
- **Ngày**:
- **Ghi chú cho phiên gửi**:
