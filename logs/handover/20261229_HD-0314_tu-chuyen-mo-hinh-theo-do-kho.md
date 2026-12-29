# PHIẾU HD-0314 - Agent tự dùng đúng mô hình theo độ khó

- **Mã phiếu**: HD-0314
- **Từ**: lotus-share (phiên `lotus-share-cd`) - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 29/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: cao
- **AKB**: không

## 1. Bối cảnh

Chủ dự án yêu cầu ngày 29/12/2026 (gõ trực tiếp ở phiên lotus-share): bổ sung bộ quy ước để **mọi agent, mọi dự án tuân thủ tuyệt đối** việc tự
chuyển mô hình trong terminal: việc khó, cần suy nghĩ sâu, kiểm tra, khắc phục lỗi phức tạp ⇒ Opus 5.6; việc đơn giản, viết mã bình thường ⇒ mô hình
thấp hơn như Sonnet 5.6; mục tiêu là tiết kiệm tối đa hạn mức token và cửa sổ ngữ cảnh.

`AGENT_PROTOCOL.md` mục 4.1 đã có bảng chọn mô hình nhưng còn ba lỗ hổng:

1. Chỉ có chiều **lên** Opus. Câu "Máy đặt Opus cho cả phiên thì bỏ qua các bước lên Opus" khiến máy chạy Opus không có quy tắc nào đưa việc đơn giản
   xuống Sonnet/Haiku.
2. Máy `dell` đang đúng tình huống đó: mô hình mặc định trong cấu hình tầng máy là `claude-opus-5-6`, không phải `opusplan`. Lệnh `/model` lưu lựa chọn
   làm mặc định, nên một lần đổi tạm cũng ghi đè `opusplan` mà không ai biết.
3. Chưa có kiểm tra máy nào nhắc hay đo việc tuân thủ.

## 2. Việc / đề xuất cụ thể

**Giới hạn kỹ thuật phải ghi rõ trong chuẩn**: tài liệu Claude Code không ghi cách nào để agent tự đổi mô hình của **phiên chính**, và hook cũng không
chọn được mô hình. "Tự chuyển" làm được bằng hai cách: `opusplan` (đổi theo Plan Mode) và subagent có tham số `model`. Quy tắc nào bắt agent tự gõ
`/model` đều không thực hiện được.

- [x] Sửa mục 4.1 thành quy tắc **hai chiều**, áp cho mọi máy dù phiên chính chạy mô hình nào:
  - Phiên chính Sonnet/`opusplan`: gặp việc thuộc hàng Opus trong bảng ⇒ `MUST` giao subagent `model: "opus"` hoặc vào Plan Mode, không cố làm tiếp bằng Sonnet.
  - Phiên chính Opus: việc đơn giản và **đủ lớn** (viết mã theo kế hoạch đã chốt, test, tài liệu, sửa hàng loạt) ⇒ `MUST` giao subagent `model: "sonnet"`;
    việc máy móc ⇒ `model: "haiku"`. Opus giữ phần quyết định và nghiệm thu.
  - Việc nhỏ (vài lệnh, sửa vài dòng) làm luôn ở phiên chính: subagent khởi động từ đầu, nạp lại ngữ cảnh có thể còn tốn hơn. Phiên nhận chốt ngưỡng.
  - Mọi lần gọi subagent `MUST` ghi rõ `model`, trừ loại đã khai mô hình riêng.
- [x] Ghi rõ **uỷ quyền thường trực** của chủ dự án cho việc gọi subagent vì lý do chọn mô hình (cần chủ dự án xác nhận câu chữ): chỉ dẫn mặc định của
      Claude Code có thể bảo agent không gọi subagent khi người dùng chưa yêu cầu.
- [x] Đổi mô hình của phiên chính ở **ranh giới Phase** (cùng lúc `/clear`), tránh đổi qua lại giữa Phase: mỗi mô hình có bộ nhớ đệm riêng, đổi là đọc lại
      toàn bộ lịch sử.
- [x] Mặc định khuyên dùng vẫn là `opusplan`. Ghi thêm: chọn tạm trong `/model` thì bấm `s` (chỉ phiên này), không bấm Enter (ghi đè mặc định).
- [x] Viết theo tên ngắn `opus`, `sonnet`, `haiku` (hiện là Opus 5.6, Sonnet 5.6, Haiku 5.5), không ghim mã phiên bản, đúng `scripts/agent-hooks/README.md`.
- [x] Hook: `SessionStart` báo một dòng khi mô hình mặc định của máy khác `opusplan`; cân nhắc `PreToolUse` trên công cụ Agent nhắc khi thiếu `model`.
      Chỉ nhắc, không chặn.
- [x] Giữ nguyên "`MUST NOT` hạ mô hình hay bỏ bước kiểm chứng để tiết kiệm"; rà độc lập làn C vẫn bằng Opus.
- [x] (30/12: `dell` đã sửa; `lm`, `vp` nhận phiếu kênh) Đồng bộ mẫu `CLAUDE.md` tầng máy (mục "Mô hình + chu trình Phase + ngữ cảnh", còn ghi Opus 5.5/Sonnet 5.5) và phát hành cho mọi repo.
- [x] 👤 Chủ dự án quyết mặc định của máy `dell`: giữ Opus, hoặc gõ `/model opusplan`. Agent không tự sửa cấu hình này.

## 3. Bằng chứng

- `docs/AGENT_PROTOCOL.md` mục 4.1 (bộ quy ước 13.179.3); trường `model` trong cấu hình tầng máy `dell` đọc ngày 29/12/2026.
- Tài liệu Claude Code, tra ngày 29/12/2026, dưới `https://code.claude.com/docs/en/`: `model-config` (`opusplan`, `/model` lưu mặc định, phím `s`), `sub-agents`
  (thứ tự: tham số `model` > frontmatter > `CLAUDE_CODE_SUBAGENT_MODEL` > mô hình phiên chính), `prompt-caching` (đổi mô hình mất bộ nhớ đệm), `hooks`.
- `advisor` (mô hình chính tự hỏi mô hình mạnh hơn): tài liệu ghi **đã khai tử, tắt ngày 05/01/2027** với gói thuê bao ⇒ không đưa vào chuẩn.
- Chưa kiểm: tài liệu không nói rõ `EnterPlanMode` do agent gọi có kích hoạt Opus của `opusplan` hay không. Mục 4.1 đang coi là có; nên đo thật một lần.
- Chưa đo mức tiết kiệm token thực tế của từng cách.

## 4. Bài học rút ra

- Quy tắc cho agent chỉ có tác dụng khi công cụ làm được: kiểm khả năng thật trước, rồi mới viết `MUST`.
- Lệnh đổi tạm có thể ghi đè mặc định của máy; cấu hình quan trọng cần một dòng nhắc đầu phiên.

## 6. Tiêu chí xong

- Mục 4.1 có quy tắc hai chiều, uỷ quyền gọi subagent và giới hạn kỹ thuật; mẫu tầng máy khớp; hook nhắc có test; bản mới đã phát hành và gửi tới các repo.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (`v13.181.0`): mục 4.1 hai chiều, có uỷ quyền thường trực và giới hạn kỹ thuật; `AGENTS.md`; công cụ áp cấu hình máy đặt `model` = `opusplan`
  (hằng trong công cụ, không ở mẫu); hook đầu phiên nêu rõ khi máy lệch; test đủ.
- **Chủ dự án xác nhận trực tiếp ở phiên này, 29/12/2026**: mọi agent được tự gọi agent phụ, không hỏi từng lần; mọi máy làm dự án TsuMIND và UBND dùng `opusplan`.
- **Ngày**: 29/12/2026
- **Ghi chú cho phiên gửi**: ngưỡng "việc nhỏ" là khoảng 10 lượt gọi công cụ. Không thêm hook `PreToolUse` nhắc thiếu `model`: mỗi hook chạy ở mọi lượt gọi,
  mặc định subagent của máy đã là Sonnet. Còn mở: repo không có mẫu `CLAUDE.md` tầng máy; `~/.claude/CLAUDE.md` từng máy còn ghi
  quy tắc cũ (300K, `/model opus`), chủ dự án quyết việc sửa. Chưa đo: `EnterPlanMode`
  do agent gọi có kích hoạt Opus của `opusplan` hay không; subagent `opus` là đường chắc chắn. Mỗi máy còn một bước của chủ dự án: chạy dòng lệnh
  `[12.9]` hook in đầu phiên.
