# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Nhắc tạo lại token mỗi ngày một lần, chỉ ở phiên điều phối, trong 3 ngày trước hạn

- **Mã phiếu**: HD-0257 (bổ sung và thay một phần `HD-0247`; nên làm chung một Phase)
- **Từ**: tsu2015 (`tsumind-org/tsu2015`) - **Đến**: tsumind-standards (phiên điều phối hệ TsuMIND)
- **Thời điểm**: 24/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: cao - xong trước hạn gần nhất đang biết: 31/12/2026 (mục 3 điểm 5)
- **AKB**: không

## 1. Quyết định của chủ dự án (24/12/2026)

Chuẩn hoá bộ quy ước để việc nhắc tạo lại token:

1. chỉ diễn ra trong **phiên điều phối `tsumind-standards`**;
2. chỉ bắt đầu trong vòng **3 ngày** trước khi token hết hạn;
3. **mỗi ngày một lần**.

Lý do: nhắc sớm và nhắc ở nhiều nơi làm loãng thông tin, dẫn tới quên thao tác.

Ví dụ của chủ dự án, token Cloudflare hết hạn 24/03/2027:

| Ngày | Phiên điều phối | Phiên khác |
| --- | --- | --- |
| tới hết 20/03/2027 (còn từ 4 ngày) | im lặng | im lặng |
| 21/03, 22/03, 23/03 (còn 3, 2, 1 ngày) | nhắc một lần mỗi ngày | im lặng |

## 2. Khác gì `HD-0247`

| Điểm | `HD-0247` | Phiếu này |
| --- | --- | --- |
| Mốc bắt đầu | 3 ngày | giữ nguyên |
| Tần suất (mục 2 điểm 2) | một lần mỗi phiên | **một lần mỗi ngày**, tính chung mọi lượt mở phiên |
| Nơi nhắc | mọi repo | **chỉ phiên điều phối** |
| Nguy cơ lộ khoá; lỗi 401/403 đang chặn việc | báo ngay ở phiên phát hiện | giữ nguyên: đây là báo sự cố, không phải nhắc hạn |

## 3. Bằng chứng (đo ngày 24/12/2026, `v13.138.0`)

1. `scripts/agent-hooks/so-han.py` dòng 28: `NHAC_TRUOC = 14`.
2. `phase-context.py`, hàm `token_expiry()`: chạy ở **mọi repo, mọi lần mở phiên**, không nhớ hôm nay đã nhắc chưa.
3. `so-han.py`, hàm `can_nhac()`: vẫn nhắc khi `hom_nay >= nhac_tao_lai`. Cột này được ghi sẵn lúc `them`, nên dòng cũ vẫn nhắc trước 14 ngày dù đã đổi hằng số.
4. **Sổ hạn không có trên máy**: `~/.local/share/tsumind/so-han.tsv` không tồn tại, hàm đọc sổ trả danh sách rỗng mà không báo. Hiện không token nào được nhắc.
5. `logs/TK1_TOKEN_INVENTORY.md` ghi `cloudflare-tsumind-pages.env` hết hạn 31/12/2026. Chưa kiểm lại qua API.

## 4. Việc cần làm

- [x] **Dựng lại sổ hạn trước tiên.** Chỉ siêu dữ liệu, không giá trị. Gồm dòng của Tsu 2015 (mục 5).
- [x] Sổ bị thiếu thì phiên điều phối báo một dòng, không im lặng.
- [x] `so-han.py`: đổi mốc thành 3; bỏ ảnh hưởng của `nhac_tao_lai` cũ (tính lại từ ngày hết hạn); bỏ nhắc "không có hạn"; sửa lịch `.ics` theo cùng mốc (hiện báo thêm trước 7 và
  1 ngày).
- [x] `phase-context.py`: chỉ gọi `token_expiry()` khi repo là `tsumind-standards`, nhận theo remote chứ không theo tên thư mục (repo có worktree).
- [x] Nhớ lần nhắc: ghi ngày theo giờ Việt Nam vào một tệp trạng thái ngoài repo. Đã nhắc hôm nay thì im, kể cả sau `/clear`, nén ngữ cảnh hay mở phiên thứ hai.
- [x] **Phiên mở qua nhiều ngày**: hook `SessionStart` không chạy lại khi sang ngày mới. Cần thêm điểm kiểm theo lượt người dùng nhắn (`UserPromptSubmit`) hoặc cách tương đương, dùng chung tệp trạng thái.
- [x] Nhiều token cùng tới hạn: gom vào một lần nhắc. Mỗi token một dòng: tên trên dashboard, ngày hết hạn, trang tạo lại, nơi thay, tài liệu hướng dẫn.
- [x] Quy ước: `SECURITY_BASELINE.md` 12.6 điểm 4, `API_ACCESS.md` mục 1 điểm 3, `AGENT_PROTOCOL.md` (thêm mục cùng khuôn với 7.4 "Nhắc sao lưu"; sửa đoạn "sổ hạn nhắc" của
  token gốc), ADR-0031 mục 2.1 và 2.4, một dòng ở `AGENTS.md` để phiên khác `MUST NOT` nhắc hạn, kể cả ở phần tổng kết.
- [x] Cập nhật `test-so-han.py` và `test-phase-context.py` theo mục 6.
- [x] Hook trên máy: agent không tự sửa (12.9). Soạn sẵn một lệnh, chủ dự án tự áp.

**Đề nghị thêm, chủ dự án chưa quyết**: từ ngày hết hạn trở đi mà token chưa được thay thì vẫn nhắc mỗi ngày một lần ở phiên điều phối. Nếu dừng hẳn sau 23/03 thì người lỡ ba ngày đó
sẽ không còn được nhắc. Hỏi chủ dự án một câu trước khi làm.

## 5. Dòng sổ hạn của Tsu 2015

| Trường | Giá trị |
| --- | --- |
| Tên trên dashboard | `tsu2015-ci` (User API token, Cloudflare) |
| Nơi cất | Environment `production` của repo `tsumind-org/tsu2015`, secret `CLOUDFLARE_API_TOKEN` |
| Quyền | Workers Scripts, Workers Routes, DNS: Edit; Account Settings, Zone: Read |
| Ngày tạo / hết hạn | 24/12/2026 / 24/03/2027, tính theo hạn 90 ngày; chưa đối chiếu trên dashboard |
| Trang tạo lại | <https://dash.cloudflare.com/profile/api-tokens> |
| Hướng dẫn | `docs/HA_TANG.md` mục 1 của `tsu2015` |
| Khi quá hạn | website vẫn chạy, nhưng CI không triển khai được bản mới |

Token hiện tại có thể còn quyền R2, Turnstile, D1 từ lúc tạo. Các quyền đó không còn cần; bỏ khi tạo lại.

## 6. Tiêu chí xong

- Với hạn thử 24/03/2027 ở phiên điều phối: 20/03 im; 21, 22, 23/03 mỗi ngày đúng một lần dù mở phiên nhiều lần hoặc để phiên chạy qua đêm.
- Cùng những ngày đó, phiên ở repo khác không nhắc.
- Dòng sổ cũ có `nhac_tao_lai` = hạn trừ 14 ngày cũng theo mốc 3 ngày.
- Sổ hạn có lại trên máy, có dòng Tsu 2015; mất sổ thì có báo.
- Bộ quy ước đã phát hành, không còn chỗ nào ghi mốc 14 ngày; `HD-0247` đóng cùng.

## 7. Bài học rút ra

- Nhắc nhiều nơi không làm việc chắc hơn: một nơi, một lần mỗi ngày, sát hạn thì mới được để ý.
- Cơ chế nhắc đọc từ một tệp thì phải báo khi tệp đó mất. Im lặng vì mất dữ liệu trông giống hệt im lặng vì chưa tới hạn.

## 8. Kết quả (phiên nhận điền)

- **Đã làm** (`v13.140.0`): hook mới `nhac-han.py` chạy ở `UserPromptSubmit`, nên mở phiên mới, `/clear`, nén ngữ cảnh hay để phiên qua đêm đều dùng chung một tệp trạng thái;
  `phase-context.py` bỏ hẳn phần nhắc hạn. Khác đề xuất ở chỗ không giữ `token_expiry()` cho riêng repo điều phối: một điểm kiểm là đủ. `test-nhac-han.py` thử đúng các ngày 20-23/03/2027 ở mục 6.
- Quá hạn mà chưa thay: vẫn nhắc mỗi ngày một lần. Agent tự chọn theo uỷ quyền 24/12/2026, vì dừng hẳn thì người lỡ ba ngày sẽ không được nhắc nữa; chủ dự án đổi ý thì sửa một dòng.
- Sổ hạn dựng lại 15 dòng từ tài liệu các repo, có dòng `tsu2015-ci`. Mọi ngày hạn lấy theo tài liệu, chưa kiểm qua API sau khi cài lại máy 22/12.
- Mục 3 điểm 5: `cloudflare-tsumind-pages` hết hạn 02/03/2027 (đo API 02/12/2026, ghi ở STATE), không phải 31/12/2026. Hạn gần nhất trong sổ là 04/01/2027.
- **Còn 👤**: chủ dự án chạy lại lệnh áp mẫu một lần để cài và đăng ký hook; trước lúc đó bản hook cũ còn trên máy vẫn nhắc theo mốc 14 ngày ở mọi repo. Lịch `.ics` đã nhập trước đây cũng theo mốc cũ: xoá rồi nhập bản mới.
- **Ngày**: 24/12/2026
- **Ghi chú cho phiên gửi**: sổ hạn đã có dòng Tsu 2015; `tsu2015` gỡ được dòng hạn token khỏi `logs/STATE.md`.
