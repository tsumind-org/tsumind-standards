# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Agent chỉ dùng token và khoá lấy từ Bitwarden

- **Mã phiếu**: HD-0286
- **Từ**: tsumind-org/app-la-ban (máy `dell`, phiên XK3) - **Đến**: tsumind-org/tsumind-standards (phiên điều phối)
- **Thời điểm**: 02:38 26/12/2026
- **Trạng thái**: ĐANG XỬ LÝ - phần bộ quy ước xong ở `v13.163.0`
- **Ưu tiên / hạn**: cao
- **AKB**: ISS-20261226-0237-33b6

## 1. Bối cảnh

Chủ dự án giao 26/12/2026: cập nhật bộ quy ước để agent **chỉ được dùng token, khoá lưu trong Bitwarden**, chọn phương án chuyên nghiệp, mạnh và hiệu quả nhất, nhằm bảo vệ
thông tin và dữ liệu ở mức tối đa.

ADR-0007 và `SECURITY_BASELINE.md` 12.7 đã chọn Bitwarden làm nguồn gốc của token, nhưng còn cho tệp `.env` cũ "giữ nguyên tới lần xoay kế tiếp", và 12.6 điểm 2 vẫn bảo script
đọc thẳng tệp. Vì vậy phần lớn script không đi qua kho. Phiếu này xin đóng khoảng hở đó, không thay ADR-0007.

## 2. Việc / đề xuất cụ thể

**A. Sửa kho trước (điều kiện để làm B, C)**

- [ ] A1. Sửa các bó đang lệch hoặc thiếu biến trong kho, và bó nằm sai project so với ADR-0007 mục 3.2. Tên bó và tình trạng ở AKB (riêng tư). 👤 cập nhật giá trị.
- [ ] A2. Mỗi bó `MUST` đủ biến để tự kiểm được token (vd. mã tài khoản đi cùng token Cloudflare).
- [ ] A3. Ghi chú hạn trong kho `MUST` khớp hạn thật do API trả về.
- [x] A4. Thêm lệnh kiểm vào `tsu-kv`: gọi API xác minh của nền tảng cho từng bó, so hạn thật với ghi chú và sổ hạn, báo bó chết hoặc lệch. Chạy theo lịch, không in giá trị.
- [ ] A5. Kiểm kê tệp bí mật ở từng máy, chỉ tên và siêu dữ liệu; mỗi dòng ghi: đã có trong kho, cần đưa vào, thuộc ngoại lệ, hay xoá.

**B. Luật mới (đề xuất ADR mới, sửa 12.6 điểm 2 và 12.7)**

- [x] B1. Agent `MUST` lấy token, khoá API bằng `tsu-kv chay <bó> -- <lệnh>`. `MUST NOT` đọc thẳng `~/.config/tsumind/*.env` hay tệp bí mật tương tự, trừ ngoại lệ ở B3.
- [x] B2. `tsu-kv nap` (ghi ra tệp) chỉ khi công cụ không nhận biến môi trường; tệp phải tự xoá khi lệnh xong. Đề xuất thêm chế độ tệp tạm vào `tsu-kv`.
- [x] B3. Ngoại lệ, danh sách đóng. Thêm mục mới phải có ADR:

| Ngoại lệ | Vì sao không lấy từ kho |
| --- | --- |
| Access token của machine account (`bws-*.env`) | Là chìa mở kho, không thể nằm trong chính kho đó |
| Khoá ký phát hành và mật khẩu của nó (updater, keystore, code signing) | ADR-0007 mục 3.5 cấm đưa lên kho đám mây mà agent đọc được |
| Khoá riêng sao lưu, khoá ký cấu hình của app và passphrase của chúng | Cần quyết ở D1 |
| Secret của CI, Worker, Render, Vercel | Nằm ở kho của nền tảng, ưu tiên OIDC; máy agent không đọc lại |
| Phiên do công cụ tự quản (`gh`, Supabase CLI) | Công cụ tự giữ; chỉ dùng qua `GH_TOKEN=$(gh auth token --user ...)`, có lộ trình thay bằng GitHub App |
| Dự án của khách | Kho riêng của khách (ADR-0007 mục 3.9), không vào tổ chức TsuMIND |

- [x] B4. Token mới hoặc vừa xoay: cập nhật kho **trước**, chạy lệnh kiểm A4 đạt, rồi mới thu hồi token cũ. Thiếu bước này nên kho bị lệch.
- [x] B5. Kho không truy cập được thì **dừng và báo**, không tự lùi về tệp cũ. Riêng khôi phục sự cố theo quy trình có chủ dự án tham gia.

**C. Thi hành bằng máy và chuyển đổi**

- [ ] C1. Hook chặn nạp tệp bí mật ngoài danh sách ngoại lệ, kèm gợi ý lệnh `tsu-kv` đúng. Bật chế độ cảnh báo trước, chặn sau khi các repo đã chuyển.
- [x] C2. Cổng của bộ quy ước: script trong repo đọc thẳng tệp bí mật là lỗi, có danh sách miễn trừ kèm hạn.
- [ ] C3. Phiếu con cho các repo còn đọc thẳng tệp. Từng repo: đổi script, chạy thử chỉ đọc qua kho, chạy thật một lần, rồi mới xoá tệp `.env` cũ.
- [x] C4. Chỉ xoá tệp cũ khi `tsu-kv so-sanh` khớp **và** token trong kho xác minh còn sống. Kho lệch mà xoá tệp là mất token.
- [ ] C5. Machine account riêng cho mỗi máy (`dell`, `vp`, `lm`), hoặc ít nhất access token riêng, để thu hồi một máy không làm dừng máy khác. Gói Free chỉ có 3 tài khoản nên cần đo lại.

**D. Cần chủ dự án quyết (👤)**

- [x] (26/12/2026: Bitwarden cá nhân chỉ giữ khoá giải mã; khoá ký và passphrase nằm trong tệp `.age` ở nơi khác, ADR-0058 mục 5) D1. Bản khôi phục của khoá ký, khoá sao lưu và passphrase được để ở đâu. ADR-0007 mục 3.5 và 3.6 cần nói rõ kho của người có được giữ bản khôi phục không. Đề xuất: được, trong kho
  cá nhân của chủ dự án, không trong tổ chức; vẫn cấm đưa vào Secrets Manager.
- [x] (26/12/2026: Bitwarden) D2. Kho gốc duy nhất cho người là Bitwarden Password Manager hay KeePassXC. Để cả hai thì phải ghi rõ mục nào nằm ở đâu.

## 3. Bằng chứng

Đo ngày 26/12/2026, không in giá trị. Số liệu chi tiết theo bó và theo repo nằm ở AKB, vì repo này công khai.

- `tsu-kv so-sanh` báo có bó `KHÁC` tệp đang dùng, và API xác minh của nền tảng từ chối bản trong kho: token đã xoay nhưng kho chưa cập nhật.
- Tìm chuỗi `~/.config/tsumind|tsudev/*.env` trong script (không tính `.standards`), gồm cả chú thích: 42 tệp ở 14 repo; có nhắc `tsu-kv`: 3 repo.

Chưa đo: tệp bí mật cụ thể trên từng máy (luật quyền chặn liệt kê thư mục), máy `vp` và `lm`, repo ngoài ba owner TsuMIND, và thư mục riêng của từng sản phẩm.

## 4. Bài học rút ra

- Kho không được dùng hằng ngày thì sẽ cũ đi mà không ai biết. Dùng kho cho mọi lệnh là cách phát hiện sớm nhất.
- Cấm tệp trước khi sửa kho sẽ làm hỏng việc triển khai: với bó đang lệch, chỉ dùng kho thì không triển khai được.
- Không nên hứa "tuyệt đối". Agent chạy cùng người dùng hệ thống với tệp access token nên về kỹ thuật vẫn đọc được mọi bó mà token đó mở (ADR-0007 mục 4). Biện pháp ở đây thu hẹp chỗ
  lộ, thu hồi nhanh và để lại nhật ký. Muốn cô lập thật phải tách người dùng hệ thống hoặc có dịch vụ trung gian giữ token.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| 1. Chỉ dùng kho qua `tsu-kv`, ngoại lệ đóng, sửa kho trước rồi mới chặn | Không tốn tiền, dùng công cụ sẵn có, không gián đoạn | Phải sửa 14 repo; cần mạng khi chạy | **app-la-ban** |
| 2. Cấm mọi tệp ngay | Nhanh | Hỏng triển khai vì kho đang lệch; mắc ở chìa mở kho và khoá ký | - |
| 3. Phương án 1 và thêm dịch vụ trung gian chạy bằng người dùng hệ thống riêng | Agent không chạm được token | Phải xây và vận hành thêm | Xét sau khi xong 1 |

## 6. Tiêu chí xong

- ADR được chủ dự án duyệt; 12.6 và 12.7 không còn mâu thuẫn; `~/.claude/CLAUDE.md` mục 4b và phần token được cập nhật theo.
- Mọi bó trong kho xác minh còn sống, hạn khớp sổ; bó lệch có cảnh báo tự động.
- Hook và cổng có test cho cả trường hợp bị chặn lẫn trường hợp ngoại lệ.
- 14 repo chạy qua `tsu-kv`; tệp `.env` cũ ngoài danh sách ngoại lệ đã xoá ở cả ba máy.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: ADR-0058, `tsu-kv xac-minh`, `tsu-kv chay --tep`, cổng 5v kèm test. C5 đã có ở ADR-0052. `xac-minh` hiện chạy tay, chưa có timer.
- **Còn lại**: A1-A3 (👤 sửa bó lệch trong kho), A5 ở từng máy, C1 (hook, làm sau khi các repo chuyển xong), C3 (phiếu con), D1 và D2 (👤 quyết).
- **Ngày**: 26/12/2026
- **Ghi chú cho phiên gửi**:
