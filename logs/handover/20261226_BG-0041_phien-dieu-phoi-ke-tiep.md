# PHIẾU BÀN GIAO - phiên điều phối kế tiếp

- **Mã phiếu**: BG-0041
- **Từ**: phiên điều phối 25-26/12/2026 (máy `vp`) - **Đến**: phiên điều phối kế tiếp của tsumind-standards
- **Thời điểm**: 03:17 26/12/2026
- **Trạng thái**: MỞ
- **Nhánh git**: không có việc dở; mọi PR của phiên này đã gộp

Uỷ quyền và rào chắn: xem `BG-0026` mục 0. Phiếu này thay hàng đợi ở mục 2 và 7 của `BG-0026`. Mục ghi (kiểm lại) là trạng thái từ 25/12, đo lại trước khi làm.

## 1. Việc đã làm xong

- `v13.160.0` tới `v13.162.0`: gửi liên kết khi cần chủ dự án thao tác, ADR-0057 ô bản đồ, ba khoá ký trên Google Play, hai tài khoản trong phiên nộp cửa hàng.
- La bàn: mã gói mới, máy chủ bản đồ riêng, bỏ giám sát thiết bị (#163 tới #166). Phần còn lại đã **chuyển cho máy `dell`** bằng `XD-0109` ở `app-la-ban`.

## 2. Việc còn lại, theo thứ tự

- [ ] **La bàn**: máy này không sửa repo đó. Chờ `dell` trả lời mục 7 của `XD-0109`; có việc cho bộ quy ước thì xử lý ở đây.
- [x] (`v13.163.0`, còn phần của chủ dự án ở phiếu) `HD-0286` (agent chỉ dùng kho Bitwarden), `KN-0082` (sao lưu cả thư mục nhà): đọc và làm phần của bộ quy ước.
- [x] (đã gộp; công cụ ở `v13.164.0`) PR #585 (`KN-0079`, do phiên khác mở): xem phiên đó còn làm không rồi mới rà, gộp.
- [x] (`v13.163.0`) `STORE_SUBMISSION.md`, hai góp ý của lượt rà #584: mục 2 "Công cụ" còn ghi thư mục `tsudev-edge-nop-duyet` cạnh hai tên mới, nói rõ dùng tên nào; mục 2.1 điểm 6 ghi thêm rằng
      việc thuộc dòng "Agent" thì điền và lưu nháp không phải hỏi từng lần, kể cả khi làm bằng tài khoản chủ sở hữu.
- [ ] (phạm vi tự gửi đã chốt ở `v13.165.0`) `HD-0269`: máy `dell` đưa công cụ `tsb` vào `scripts/`.
- [ ] Phase XK-DP (`XD-0096`): giai đoạn 5 tới 8, mỗi tin nhắn một bước, chỉ khi chủ dự án sẵn sàng.
- [ ] winget-pkgs #517278 (`tsumind.TsuContact`): đã qua kiểm tự động, chờ Microsoft gộp.
- [x] (rà 26/12: xong PRO1, NN1, XD-0105, HD-0248 trừ giấy phép làm ở bản phát hành kế; còn `LO-0053` chờ chủ dự án, `HD-0253`, `HD-0264`, `XD-0095`, UB1 tới UB4 của phiên UBND) `HD-0152`, NN1 và CN3 ở qulythuchi; `HD-0248` ở tsucontact, tsucwico; `LO-0053`, `XD-0098` ở tsucontact (trước 01/02/2027); PRO1 ở tsudisk; `WEB-0053`, `XD-0105` ở tsumind;
      `XD-0095`; `HD-0253`; `HD-0264`; `HD-0270`, `HD-0271` phần công cụ; UB1 tới UB4.
- [ ] Từ 31/12/2026: `theo-doi-ip.py xem` rồi `kiem`; ổn định thì đề xuất bật lọc IP. MTA1 giữ `testing` tới khi có báo cáo TLS.
- [ ] Hạn token gần nhất: 02/01, 04/01, 06/01/2027. Chỉ nhắc ở phiên điều phối, từ 3 ngày trước hạn.
- [ ] Pillow GHSA-rr9w-vmjp-9cg9: chưa có bản vá, đo lại định kỳ.

## 3. Chờ chủ dự án (khi nhắc phải kèm liên kết đã kiểm)

- (26/12: #52, #18 đã gộp) Duyệt ubnd-ttpvhcc-qr #96 bằng tài khoản `dieuhanhcongviecxanuicam`: ruleset đòi người duyệt có quyền ghi.
- `tsumind-infra` #46: chờ Actions có lại hạn mức rồi chạy lại CI, xanh mới gộp.
- Nhập lại bộ lọc Gmail bằng `templates/email/gmail-filters.xml`.
- sumy-wedding #47; đổi trang chủ của repo sumy-wedding (kiểm lại).
- Xoá biến `VERSIONS_RAISE_TOKEN` trên Render (kiểm lại).
- Máy `dell` xác nhận Render xong thì mới xoá khoá `r2-render-tsudev-20261129`.
- Sau khi La bàn phát hành bản mới: duyệt riêng việc dừng máy chủ giám sát cũ và xoá dữ liệu. CHƯA duyệt.

## 4. File liên quan / đang khóa

- Không khoá tệp nào.
- Worktree của phiên khác, không xoá: `feat/infra-*`, `fix/infra*`, `sync/sumy-wedding`, `docs/hd0281-*` trong `~/worktrees`.

## 5. Cảnh báo

- Không đụng app-la-ban, app-lich, lotus-share và repo UBND: máy hoặc phiên khác đang làm.
- PR làn C cần rà độc lập trước khi gộp. Agent rà của phiên cũ không dùng lại được sau `/clear`; tạo agent mới.
- `duyet-pr.py` chạy thành lệnh riêng, mỗi chuỗi lý do từ 40 ký tự.

## 6. Trạng thái cổng kiểm

- [x] `./scripts/check-standards.sh` đạt
- [x] `git status` sạch

## 7. Kết quả xử lý (agent nhận điền)

-
