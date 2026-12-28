# PHIẾU KN-0099 - chuan-hoa-claude-md-agents-md

- **Mã phiếu**: KN-0099
- **Trạng thái**: ĐANG LÀM - phần mã và tài liệu xong ở `v13.175.0`, còn mục 6
- **Ngày**: 27/12/2026
- **Gửi từ**: phiên trên máy `lm`
- **Nhận**: phiên điều phối `tsumind-org/tsumind-standards`
- **Ưu tiên**: cao (mục 2 điểm 1 làm agent không nhận quy tắc của repo)

## 1. Bối cảnh

Chủ dự án hỏi nên dùng chung một `~/projects/CLAUDE.md`, đặt ở `~/projects/<owner>/`, hay mỗi repo một tệp, và yêu cầu gửi phiếu để chuẩn hoá.
Chủ dự án chốt ngày 27/12/2026 trong phiên trên máy `lm`: **bỏ tầng owner (L1b)**, và mở PR ngay cho các repo dễ sửa. Phần còn lại của mục 3 là đề xuất. Phiếu không mang uỷ quyền: phiên điều phối
xác nhận với chủ dự án trước khi sửa ADR-0010 và ADR-0049.

## 2. Đo trên `lm`, Claude Code 2.1.352

Thử bằng `claude -p` trong thư mục giả có mật hiệu riêng cho từng tầng, cấm công cụ đọc tệp. Đã thử thêm ở ba repo thật.

| Ca | Thư mục cha | Repo | Tệp repo được nạp | Tệp cha được nạp |
| --- | --- | --- | --- | --- |
| A | `CLAUDE.md` = `@AGENTS.md` | chỉ có `AGENTS.md` | **không** | không |
| B | không có gì | chỉ có `AGENTS.md` | có | - |
| C | `CLAUDE.md` = `@AGENTS.md` | `CLAUDE.md` = `@AGENTS.md` | có | không, khi chưa duyệt import ngoài |
| D | như C, thêm tầng owner nhập `@../<owner>/AGENTS.md` | như C | có | không, khi chưa duyệt import ngoài |
| E | không có gì | `CLAUDE.md` chỉ ghi link Markdown tới `AGENTS.md` | **không** | - |
| F | `CLAUDE.md` ghi thẳng nội dung | `CLAUDE.md` = `@AGENTS.md` | có | có |

1. **Lỗi đang xảy ra**: Claude Code từ 2.1.277 tự đọc `AGENTS.md`, nhưng chỉ khi không có `CLAUDE.md` nào ở thư mục đang làm hoặc phía trên. Máy có `~/projects/CLAUDE.md` thì mọi repo
   chỉ có `AGENTS.md` bị bỏ qua, không có cảnh báo (ca A, gặp lại ở repo thật). Câu "Claude Code KHÔNG tự đọc `AGENTS.md`" ở ADR-0010 mục 3.6 đã cũ.
2. Trong 40 repo của ba owner TsuMIND: 19 repo có `AGENTS.md` mà thiếu `CLAUDE.md`; 10 repo có `CLAUDE.md` nhưng không có dòng `@AGENTS.md`; 3 repo đúng; 8 repo không có tệp nào
   (repo phát hành, tài nguyên, kho dữ liệu, repo mới). Trong 10 repo trên có một repo `CLAUDE.md` là bản chép của `AGENTS.md`, một repo có hai tệp dài và khác nhau.
3. Import từ tệp cha ra ngoài thư mục đang làm phải được duyệt bằng hộp thoại ở phiên tương tác; chưa duyệt hoặc từ chối thì không nạp. Vì vậy mẫu `CLAUDE.md` = `@AGENTS.md`
   ở tầng L1 và L1b không chắc chắn.
4. Worktree nằm ở `~/worktrees/...`, không nằm dưới `~/projects`, nên không bao giờ nhận tệp ở `~/projects` và `~/projects/<owner>`. Đa số việc sửa mã lại làm trong worktree.
5. Tệp ở L0, L1, L1b nằm ngoài git nên không tự đồng bộ. Máy `lm` chưa có `~/.claude/CLAUDE.md` (L0) và chưa có tệp L1b nào.

Tài liệu gốc: <https://code.claude.com/docs/en/memory>. Trang này khuyên mỗi tệp dưới 200 dòng, và nêu import không giảm token.

## 3. Đề xuất

Nguyên tắc: quy tắc của repo phải đi cùng repo trong git; tệp ngoài git chỉ giữ thứ mất đi vẫn không làm sai việc.

| Tầng | Tệp | Đề xuất |
| --- | --- | --- |
| L0 máy | `~/.claude/CLAUDE.md` | Giữ. Nơi duy nhất cho quy tắc chung mọi owner, vì có hiệu lực cả trong worktree. Bộ quy ước giữ bản mẫu; 👤 chủ dự án cài |
| L1 | `~/projects/CLAUDE.md` | Giữ nhưng ghi thẳng nội dung bản đồ, bỏ import. Chỉ chứa bản đồ thư mục, không chứa quy tắc bắt buộc |
| L1b | `~/projects/<owner>/CLAUDE.md`, `AGENTS.md` | **Bỏ**. Chính sách của TsuMIND chuyển vào bộ quy ước để tới repo qua `.standards/`. Rà nội dung trước khi gỡ |
| L2 repo | `<repo>/AGENTS.md`, `<repo>/CLAUDE.md` | `AGENTS.md` là nguồn duy nhất, mọi công cụ agent đọc được. `CLAUDE.md` bắt buộc, dòng riêng `@AGENTS.md`, sau đó chỉ có `# Compact instructions` và phần riêng Claude Code |
| L3 vùng mã | `.claude/rules/*.md` có `paths:` | Dùng khi `AGENTS.md` quá 200 dòng |

Việc cần làm:

- [ ] Thêm `templates/CLAUDE.downstream.md` theo hàng L2; sửa `PROJECTS_LAYOUT.md` mục 0, 2, 6, 7.1, `AGENT_PROTOCOL.md` 4.3 và mẫu `templates/projects/`.
- [ ] ADR mới thay phần L1b và câu đã cũ ở ADR-0010 mục 3.6, điểm 6 mục 2 của ADR-0049 (bỏ L1b: chủ dự án đã chốt ngày 27/12/2026).
- [ ] `check-standards.sh`: có `AGENTS.md` mà thiếu `CLAUDE.md` tại gốc repo thì TRƯỢT; `CLAUDE.md` không có dòng đứng riêng `@AGENTS.md` thì TRƯỢT; hai tệp trùng nội dung thì TRƯỢT;
      `AGENTS.md` quá 200 dòng thì LƯU Ý. Ra `LƯU Ý` trước, chuyển `TRƯỢT` khi các repo đã sửa, để không làm đỏ CI hàng loạt.
- [ ] `sync-standards.sh`: tạo `CLAUDE.md` từ mẫu khi chưa có. Đã có thì không ghi đè, chỉ báo.
- [ ] `projects-inventory.sh`: thêm cột `CLAUDE.md` có nhập `AGENTS.md` hay không.
- [ ] Rút gọn `.standards/AGENTS.md`: bản trong repo hiện khoảng 35 KB và mẫu bắt agent đọc đầu mỗi phiên. Tách phần lõi ngắn, chi tiết để link. Không nhập tệp này bằng `@`.
- [ ] Áp dụng: máy `lm` đã mở PR ở 26 repo (18 repo tạo tệp, gồm repo này ở #614; 8 repo thêm một dòng), nhánh `lm/docs/claude-md-nhap-agents-md`. Một repo đã lưu trữ nên bỏ qua.
      Còn 2 repo phải so và gộp nội dung bằng tay.

Trong lúc chờ: phiên ở repo thiếu `CLAUDE.md` phải tự mở `AGENTS.md` trước khi làm.

## 4. Nghiệm thu

- Chạy lại sáu ca ở mục 2 trên phiên bản Claude Code đang dùng; ca L2 theo mẫu mới phải nạp được `AGENTS.md` ở `~/projects`, trong worktree và khi không có tệp cha.
- `/memory` trong phiên thật ở một repo mỗi owner liệt kê đủ `CLAUDE.md` và `AGENTS.md` của repo.

## 5. Bài học

- **Triệu chứng**: phép thử nạp tệp cho kết quả "không nạp" ở mọi ca, kể cả ca chắc chắn phải nạp. **Nguyên nhân**: Claude Code bỏ qua `CLAUDE.md` trong thư mục tạm của phiên.
  **Cách sửa**: đặt thư mục thử ở `~/.cache/tsumind/`. **Kiểm chứng**: `--debug-file` ghi rõ lý do `not loading`; luôn có ca đối chứng.

## 6. Kết quả (phiên điều phối, máy `dell`, 28/12/2026)

- Xong ở `v13.175.0`: ADR-0061, mẫu `CLAUDE.downstream.md`, cổng 5w (LƯU Ý tới hết 31/01/2027, TRƯỢT từ 01/02/2027), `sync-standards.sh` tạo tệp khi chưa có, cột `claude_nhap_agents`.
- Đo lại trên `dell`, Claude Code 2.1.358: ca A, B, C, E cho kết quả như mục 2. Bản đo dùng tệp cha ghi thẳng nội dung, nên ca C ở đây cũng là ca F.
- `dell` không có tệp L1b nào ở ba thư mục owner, không có gì phải chuyển.
- Còn lại: rút gọn `AGENTS.md` của bộ quy ước (391 dòng); đổi `~/projects/CLAUDE.md` ở từng máy; gộp tay hai repo có hai tệp khác nhau; kiểm `/memory` ở một repo mỗi owner.
