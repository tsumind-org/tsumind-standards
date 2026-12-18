# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bắt buộc dọn bản build ngay khi xong (DISK_AND_WSL_SAFETY mục 6) và có cơ chế thi hành

- **Mã phiếu**: HD-0237
- **Từ**: tsudisk (phiên `BG-0019`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 18/12/2026
- **Trạng thái**: ĐANG XỬ LÝ (bộ quy ước `v13.111.0`; còn 2 việc 👤 ở mục 6)
- **Ưu tiên / hạn**: cao - ổ C còn 31 GB / 389 GB (93%)
- **AKB**: không (điền sau khi phiên điều phối xử lý)

## 1. Bối cảnh

Chủ dự án yêu cầu: MỌI lập trình viên/agent, trong suốt quá trình xây dựng và phát triển mọi sản phẩm/dự án trên máy này, PHẢI dọn bản build
ngay khi xong theo `DISK_AND_WSL_SAFETY.md` mục 6. Mục 6 đã có (v1.2.0, 04/12/2026) nhưng chỉ là văn bản; chưa có cơ chế thi hành nên ổ C vẫn đầy.

Cơ chế gây đầy: `ext4.vhdx` của WSL2 là đĩa ảo giãn nở, chỉ phình ra và KHÔNG tự co lại khi xoá tệp bên trong. Dọn trong WSL chỉ giữ cho VHDX
khỏi phình thêm; để ổ C lấy lại dung lượng phải nén VHDX (việc 👤, D2). Vì vậy dọn đúng lúc là cách duy nhất giữ "mực nước" thấp, và mỗi lần
nén mới lấy lại được nhiều.

## 2. Việc / đề xuất cụ thể

- [ ] Nâng mục 6 từ "nên làm khi xong" thành điều kiện ĐÓNG PHASE: đánh `[x]` Phase và báo `✅ Phase ... xong` chỉ SAU khi chạy bước dọn 6.1
      cho repo mình (bản build, `target/<triple>`, tệp tạm do phiên tạo) và ghi một dòng STATE `Dọn build: <đã giải phóng ~X GB>`. Đưa vào
      `AGENT_PROTOCOL.md` mục chu trình Phase + `docs/templates` (mẫu STATE/PLAN) + khối "Quy tắc chung" của `~/.claude/CLAUDE.md`.
- [ ] Script chỉ-đọc `scripts/don-ban-build.sh --kiem` (không xoá): liệt kê theo repo thư mục build tạo lại được (`bin/ obj/ target/ node_modules/
      dist/ build/ .dart_tool/ artifacts/`), dung lượng, tuổi; in lệnh xoá CỤ THỂ từng đường dẫn. KHÔNG `git clean -x`/`-X` (mục 6.2).
      Chạy với `--ap-dung` chỉ cho repo hiện tại, từ chối khi repo đó có build đang chạy.
- [ ] Hook `SessionStart` + hook đóng phiên: đo `df -h /mnt/c` và kích thước `ext4.vhdx` (đọc `stat`, không chạm tệp); ổ C trống < 15% ⇒ nhắc đầu
      phiên, CẤM bắt đầu build lớn mới (mục 6.4.2), báo chủ dự án kèm số đo + 10 thư mục nặng nhất của repo mình.
- [ ] Cổng CI/`kiem-quy-uoc`: mẫu `.gitignore`/`AGENTS.md` mỗi repo khai thư mục build của stack mình (để `--kiem` biết) - repo thiếu khai ⇒ cảnh báo.
- [ ] Thêm vào `DISK_AND_WSL_SAFETY.md` mục 6.4: (a) dòng "dọn trong WSL KHÔNG trả dung lượng về ổ C; nén VHDX là việc 👤" đã có - thêm
      CHU KỲ nén (đề xuất: khi ổ C trống < 15% hoặc mỗi quý), người làm (chủ dự án), và sổ ghi ngày nén + kích thước trước/sau; (b) phiếu mẫu
      hướng dẫn nén (xem phiếu `XD-0080`).
- [ ] Đề xuất ADR ngắn: có bật sparse VHD (`wsl --manage <distro> --set-sparse true`) hay không. Hiện D2/phiếu WR1-DISK CẤM vì sự cố VHDX hỏng
      27-28/11; chỉ xét lại khi có bản sao lưu đầy đủ đã kiểm chứng và chủ dự án duyệt. Phương án khác cần cân nhắc: chuyển VHDX sang ổ rộng hơn,
      hoặc chuyển phát triển sang máy Linux thật (chỉ giữ Windows cho việc cần Windows như E2E ổ ảo của tsudisk).
- [ ] Phổ biến tới mọi repo qua phiếu con `HD` (đồng bộ bộ quy ước), kèm số đo mẫu để mỗi repo tự đo.

## 3. Bằng chứng

- 18/12/2026: `df -h / /mnt/c` ⇒ ổ WSL dùng 117 GB / 1007 GB (13%); ổ C dùng 358 GB / 389 GB, trống 31 GB (93%). `STATE.md` tsudisk ghi VHDX
  khoảng 262 GB (số cũ, CHƯA đo lại 18/12) ⇒ ước còn ~145 GB là chỗ đã xoá mà ổ C chưa lấy lại.
- Chỉ riêng repo tsudisk: dọn `artifacts/`, `bin/`, `obj/`, `website/node_modules` được khoảng 1,3 GB (repo còn 33 MB). Phiếu `KN-0016` (04/12): 188 GB
  trong `~/projects` là bản build và thư viện tạo lại được.
- `DISK_AND_WSL_SAFETY.md` mục 6.4 điểm 3: dọn trong WSL giúp VHDX không phình thêm nhưng không trả dung lượng về ổ C.
- `~/.wslconfig`: `memory=9GB`, `swap=8GB`, `vmIdleTimeout=-1`; chưa bật sparse.

## 4. Bài học rút ra

- Quy tắc chỉ bằng văn bản không giữ được đĩa: cần số đo tự động ở đầu/cuối phiên và điều kiện đóng Phase.
- Xoá trong WSL ≠ trả dung lượng ổ C. Phải nói rõ điều này trong mọi hướng dẫn dọn để không ai tưởng dọn xong là ổ C đã rộng.
- Dọn chỉ trong repo của mình (6.2) vẫn đủ nếu CẢ hệ cùng làm; repo của phiên khác ⇒ phiếu.

## 5. Tiêu chí xong

- `AGENT_PROTOCOL.md` + mẫu STATE có điều kiện "Dọn build" khi đóng Phase; `scripts/don-ban-build.sh` có test; hook đo ổ + nhắc đã bật.
- Bộ quy ước phát hành bản mới; phiếu con gửi mọi repo; sổ nén VHDX có dòng đầu tiên.

## 6. Kết quả (phiên nhận điền)

- **Đã làm** (`v13.111.0`): `AGENT_PROTOCOL.md` v2.44.0 mục 4.2 điểm 2b (điều kiện đóng Phase + dòng STATE `Dọn build`); `AGENTS.md` mục 2; `scripts/don-ban-build.sh`
  (`--kiem` chỉ đọc, `--do-o`, `--ap-dung --yes` với 5 rào chắn) + `scripts/test-don-ban-build.sh` đạt; `DISK_AND_WSL_SAFETY.md` v1.7.0 mục 6.4 sửa, 6.6 chu kỳ nén,
  6.7 sổ nén; `logs/SO_NEN_VHDX.md`; ADR-0039 (đề xuất, giữ cấm sparse). Phổ biến tới repo con: đồng bộ bộ quy ước mang theo `AGENTS.md` và script.
- **Ngày**: 18/12/2026
- **Ghi chú cho phiên gửi**: chưa làm vì agent không được sửa thư mục hook của máy: (1) hook `SessionStart`/đóng phiên gọi `don-ban-build.sh --do-o` và nhắc khi ổ C
  trống dưới 15%; (2) một câu trong quy tắc chung của máy (CLAUDE.md toàn cục) trỏ tới điều kiện đóng Phase. Cổng CI "repo khai thư mục build" chưa làm (cần thiết kế
  khai báo trong `AGENTS.md`; mở Phase riêng nếu chủ dự án muốn).
