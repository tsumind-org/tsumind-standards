# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - duyet-pr.py nuốt lý do "ngoài máy", báo nhầm khi email commit không gắn tài khoản

- **Mã phiếu**: LO-0020
- **Từ**: `xanuicam/ubnd` (phiên agent KG2b) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 10:45 06/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: vừa
- **AKB**: lesson trong `~/agent-kb/ubnd` (duyet-pr và email commit)

## 1. Bối cảnh

`duyet-pr.py --repo xanuicam/ubnd --pr 1381 --da-ra "..." --gop` thoát 4:

```
NGOÀI-MÁY: PR của tài khoản ngoài máy (kiem-tai-khoan-may.sh --pr thoát khác 0) - KHÔNG Approve, BÁO NGAY chủ dự án (AGENT_PROTOCOL 6.3.1 điểm 5)
```

PR do chính `tsumind-tsudev` (vai trò `agent`) tạo. Nguyên nhân thật: repo đặt `user.email` cục bộ là một email KHÔNG gắn tài khoản
GitHub, nên `pulls/<n>/commits` trả `author.login`/`committer.login` rỗng. `kiem-tai-khoan-may.sh --pr` in
`NGOÀI MÁY: commit <sha> tác giả '(email không gắn tài khoản GitHub)' (ngoai) ...` ra STDOUT rồi thoát 1. `duyet-pr.py`
(hàm `duyet()`, khoảng dòng 372) gọi script đó nhưng BỎ stdout, nên thông báo chỉ nói "tài khoản ngoài máy". Agent và chủ dự án
tưởng có người lạ đẩy commit, và phải đọc mã của cả hai công cụ mới tìm ra lý do.

Hành vi chặn (fail-closed khi không xác minh được danh tính commit) là ĐÚNG. Phiếu này KHÔNG đề nghị nới rào chắn.

## 2. Việc / đề xuất cụ thể

- [x] `duyet-pr.py`: khi `kiem-tai-khoan-may.sh --pr` thoát 1, đưa các dòng `NGOÀI MÁY: ...` của stdout vào thông điệp lỗi và vào
      nhật ký `duyet-pr.log`, không chỉ in câu chung.
- [x] `kiem-tai-khoan-may.sh --pr`: commit có login rỗng ở cả tác giả lẫn committer thì in thêm một dòng gợi ý: "email commit không
      gắn tài khoản GitHub - đặt `git config user.email <id>+<login>@users.noreply.github.com` của tài khoản agent".
- [x] Ghi bẫy này vào ADR-0004/ADR-0005 (mục danh tính commit): repo nào đặt `user.email` riêng phải dùng email gắn tài khoản máy
      (noreply), nếu không thì MỌI PR đều bị coi là ngoài máy.

## 3. Bằng chứng

- PR `xanuicam/ubnd#1381`: 3 commit. `gh api repos/xanuicam/ubnd/pulls/1381/commits --jq '.[] | "\(.author.login // "-") \(.committer.login // "-")"'`
  trả `- -` cho cả ba; tác giả PR là `tsumind-tsudev`.
- Phía ubnd đã sửa gốc ngày 06/12/2026: `git config --local user.email 291851597+tsumind-tsudev@users.noreply.github.com`.

## 4. Bài học rút ra

- Công cụ rào chắn chặn đúng nhưng nói sai lý do thì tốn công chẳng kém chặn sai. Lớp nào gọi công cụ con cũng phải chuyển tiếp lý do
  chi tiết, không thay bằng một câu tóm tắt.
- Danh tính commit (email) là một mắt xích của chuỗi kiểm tài khoản máy. Email "đẹp" của dự án mà không gắn tài khoản GitHub thì mất
  khả năng xác minh tác giả.

## 5. Phương án và lý do (bắt buộc với phiếu XD)

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Chuyển tiếp stdout + gợi ý cách sửa (đề xuất) | Không nới rào chắn, chẩn đoán được ngay | Sửa 2 tệp hook, chủ dự án cài lại | ubnd |
| Coi login rỗng là của máy khi tác giả PR là agent | Hết báo nhầm | NỚI rào chắn - ai cũng đặt được email | (loại) |

## 6. Tiêu chí xong

- Chạy `duyet-pr.py --thu` trên một PR có commit dùng email không gắn tài khoản: thông điệp nêu rõ sha và "email không gắn tài khoản GitHub".

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `13.50.2` - `duyet-pr.py` chuyển tiếp dòng `NGOÀI MÁY:`/`GỢI Ý:` vào thông điệp + nhật ký; `kiem-tai-khoan-may.sh
  --pr` in `GỢI Ý:` khi email không gắn tài khoản; bẫy ghi vào `AGENT_PROTOCOL.md` mục 6.3.1 điểm 2 (ADR giữ nguyên - quyết định không đổi,
  quy trình nằm ở AGENT_PROTOCOL). Test thêm ca LO-0020 (92/92) + `pr-email-goi-y`. Rào chắn không nới.
- **Ngày**: 06/12/2026
- **Ghi chú cho phiên gửi**: hiệu lực trên máy sau khi chủ dự án cài lại hook (`scripts/agent-hooks/README.md`).
