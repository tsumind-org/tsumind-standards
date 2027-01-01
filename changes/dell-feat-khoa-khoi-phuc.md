muc: minor

- ADR-0073 (chủ dự án 02/01/2027): khoá khôi phục của kho khoá để ở ngăn riêng trên Bitwarden (`tsumind-khoi-phuc`, tài khoản `may-khoi-phuc`), bản đã mã hoá trên OneDrive và bản giấy. Agent tự lấy khi khôi phục hoặc diễn tập, mỗi lần ghi nhật ký trước khi lấy.
- `tsu-kho` có bốn lệnh mới: `dien-tap`, `khoi-phuc`, `cat-khoi-phuc`, `doi-chu`. Bitwarden không vào được thì tự dùng bản mã hoá trong kho.
- `tsu-kv`: bỏ tài khoản `may-dieu-phoi`; nhóm token hạ tầng nhạy và danh sách IP chuyển sang `tsumind-ghi`, đọc bằng `may-agent-ghi`. Thêm `may-khoi-phuc`, chỉ dùng được để lấy khoá khôi phục qua `tsu-kho`.
- `tsu-kho them-may <tên> "<khoá cũ>" --khoa-cu`: máy hỏng ổ được dựng lại đúng tên cũ vẫn dùng được các bản nó từng ghi, từng bản theo mã băm. `cai-kv.sh` tự cập nhật lịch kiểm token hằng tuần.
