# PHIẾU KN-0097 - Chuẩn hoá cấu hình Claude Code và tmux cho mọi máy, có ngưỡng nén 200K

- **Mã phiếu**: KN-0097
- **Từ**: `tsumind-org/tsumind` - **Đến**: `tsumind-org/tsumind-standards` (phiên điều phối)
- **Thời điểm**: 27/12/2026
- **Trạng thái**: ĐANG XỬ LÝ
- **Ưu tiên / hạn**: thường, không có hạn
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu ngày 27/12/2026: phiên điều phối cập nhật, chuẩn hoá bộ quy ước để cấu hình terminal và tmux hoàn chỉnh, gồm `autoCompactWindow`
với giới hạn 200K token, và muốn agent tự cập nhật cấu hình đó. Phiếu này chuyển lại yêu cầu, không mang uỷ quyền sửa quyền hay hook.

Đã xong ở #606 (`v13.170.0`): `AGENT_PROTOCOL.md` mục 4.3, mẫu trong README của bộ hook, mặc định của `statusline.py`.

Phần còn hở: không công cụ nào đặt hoặc kiểm khoá này. Máy `vp` thiếu `autoCompactWindow` từ trước tới nay mà status line vẫn hiện "300k", còn
`cai-may.sh --kiem` báo 22 đủ, 0 thiếu, 0 lệch.

## 2. Việc / đề xuất cụ thể

- [ ] Thêm nhóm khoá giao diện vào `templates/claude-permissions.json`: `autoCompactWindow` = 200000 và `statusLine`. Hiện mẫu chỉ có `attribution`,
      `autoMode`, `env`, `permissions`.
- [ ] `ap-mau-quyen.py`: gộp nhóm khoá đó khi `--ghi`, báo thiếu hoặc lệch khi `--kiem`. Chỉ nhận danh sách khoá cố định và kiểm kiểu, để mẫu không
      mang thêm được khoá khác vào máy. Cân nhắc gộp cả ba hook `can-xem` (nay phải thêm tay).
- [ ] `cai-may.sh --kiem`: báo THIẾU khi `autoCompactWindow` chưa đặt hoặc khác 200000 (chỉ đọc), kèm lệnh cho chủ dự án.
- [ ] Quyết định với chủ dự án: agent có được tự đặt các khoá giao diện không. Hiện `SECURITY_BASELINE.md` 12.9, `quyen-guard.py` và danh sách cấm của
      máy đều chặn agent sửa cấu hình này, vì cùng một tệp chứa quyền và hook. Đề xuất giữ nguyên chặn: chủ dự án chạy một lệnh `--ghi` mỗi máy là đủ
      mọi khoá. Muốn nới thì cần chủ dự án duyệt trực tiếp và một ADR.
- [ ] `statusline.py`: khi thiếu khoá thì không in "sắp tự nén", vì máy không nén ở mốc đó (góp ý mức thấp của lượt rà độc lập #606).
- [ ] `test-statusline.py`: thêm ca giá trị 0, âm, sai kiểu, tệp hỏng; cho mọi ca chạy với HOME giả.
- [ ] README của bộ hook: mẫu cấu hình còn ghi `claude-opus-5-5`, `claude-sonnet-5-5` và `"model": "opusplan"`; máy `vp` đang dùng `opus`. Chốt giá trị chuẩn.
- [ ] `tmux.conf`: rà lại một lượt. Bản đang cài ở `vp` khớp bản gốc và `test-tmux.sh` đạt 19/19, chưa thấy lỗi cần sửa.
- [ ] Phát hành xong thì gửi mỗi máy một lệnh áp, rồi đo lại bằng `--kiem` ở từng máy.

## 3. Bằng chứng

- `ap-mau-quyen.py` và `cai-may.sh` tại `v13.170.0`: 0 lần nhắc `autoCompactWindow`.
- Đọc cấu hình máy `vp` bằng `jq` ngày 27/12/2026: `autoCompactWindow` là `null`; `statusLine`, bốn hook chặn và ba hook `can-xem` đã có; linger đã bật.
- `ccx` dùng chung một tệp cấu hình cho mọi tài khoản, nên mỗi máy chỉ cần đặt một chỗ.
- Chưa kiểm: Claude Code có thật sự nén ở mốc 200K hay không. Kiểm ở máy đầu tiên sau khi đặt.

## 4. Bài học rút ra

- Công cụ hiển thị dùng giá trị mặc định thì phải nói rõ là mặc định, nếu không sẽ che mất việc máy chưa được cấu hình.

## 5. Kết quả (phiên nhận điền)

- **Đã làm** (`v13.175.0`): mẫu quyền có nhóm khoá giao diện (`autoCompactWindow` 200000 và `statusLine`), bộ áp mẫu gộp và kiểm theo danh sách khoá cố định;
  `cai-may.sh --kiem` báo khi thiếu hoặc lệch ngưỡng; status line nói rõ khi máy chưa đặt ngưỡng; thêm ca test. Agent vẫn không tự sửa cấu hình
  này: chủ dự án chạy một lệnh mỗi máy. Ba hook `can-xem` giữ cách thêm tay, vì chúng chỉ để báo hiệu và phụ thuộc terminal của từng máy.
- **Đo**: trên `dell` máy tự nén bốn lần ở 166.860-176.162 token, tức trước mốc 200K.
- **Còn lại**: chủ dự án áp ở từng máy, rồi đo lại bằng `--kiem`; đủ ba máy thì đóng phiếu.
- **Ngày**: 28/12/2026
