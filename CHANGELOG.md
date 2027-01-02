# CHANGELOG - tsumind-standards

Bộ quy ước dùng **Semantic Versioning** (`MAJOR.MINOR.PATCH`), khác với khuôn
phiên bản của app và của website. Cả ba khuôn được giải thích tại
[`docs/VERSIONING.md`](docs/VERSIONING.md).

Mới nhất trên cùng.

---

## 14.4.0 - 02/01/2027

- Pháp lý trò chơi: kết luận Nghị định 147/2024 từ văn bản gốc (trò chơi ngoại tuyến G4 cũng cần giấy tờ), đăng nhập Google với trẻ em theo chính sách của Google
- Bản nháp thiết kế máy chủ xếp hạng trò chơi dùng chung (Phase TC1), chờ chủ dự án duyệt
- ADR-0075: máy chủ xếp hạng trò chơi dùng chung; cổng mạng có khối game_leaderboard, chỉ trò chơi đã khai mới được dùng openid
- Thiết kế máy chủ xếp hạng (Phase TC1) đã được chủ dự án giao agent tự chọn phương án, không còn là bản nháp
- Thiết kế máy chủ xếp hạng: chạy lại ván trước khi ghi mọi điểm cao mới, không lưu tóm tắt ván; trần riêng cho mỗi tài khoản; người chơi cũ luôn đăng nhập được để xoá dữ liệu
- `docs/SYNC.md` mục 3.2: gói đồng bộ đã quá 300 tệp nên lần đồng bộ đầu của repo mới tách thành hai PR (phiếu #115).
- Token bị chặn vì mạng đổi IP (`SECURITY_BASELINE.md` 12.6 điểm 7): agent nhận ra mã `9109`, nhắc chủ dự án thêm IP, không gợi ý bỏ lọc; áp cho mọi tài khoản, kể cả của khách.
- `theo-doi-ip.py` thêm `chep` (chủ dự án chép IP vào bộ nhớ tạm, không hiện ra) và `che` (che IP trong đầu ra của lệnh).
- `scripts/kv/README.md`: mục 1.6 thêm IP vào token, mục 1.7 bỏ quyền tài khoản máy mà không xoá nhầm tài khoản.
- Nhận diện: chỉ một tên TsuMIND, gọi là nền tảng thay cho hệ sinh thái trên bề mặt người dùng thấy, bảng tên sản phẩm đích, nội dung giới thiệu không có thông tin cá nhân và mô tả trung tính cho trò chơi; mẫu chân trang và thông tin chủ quản bỏ họ tên, mã số thuế, điện thoại, địa chỉ

## 14.3.0 - 02/01/2027

- Bỏ nhãn OPEN / PRIVATE ở mọi website và phần mềm (`docs/PRODUCT_POLICY.md` mục 3.7.7, chủ dự án 02/01/2027). Đang có thì gỡ ở lần sửa kế tiếp; phần ghi công giấy phép và dự án gốc giữ nguyên.
- Sửa dấu nhắc terminal không hiện ở cửa sổ mới trên Ubuntu: dòng nạp tự thêm `~/.local/bin`, `giao-dien.py --ghi` thay dòng cũ, `--kiem` mở thử một cửa sổ mới thay vì dò chữ trong tệp và đối chiếu `starship.toml` với tệp chuẩn. Mọi máy chạy lại `giao-dien.py --ghi`.
- `AGENTS.md` nêu rõ mọi máy phải dùng cùng dấu nhắc.

## 14.2.0 - 02/01/2027

- **Khuôn bộ cài Windows và cổng kiểm 5y (HD-0339, ADR-0074)**: `templates/bo-cai/` có khuôn Inno Setup, cấu hình và hook NSIS cho Tauri. Cổng
  `check-bo-cai.py` bắt ảnh mặc định của bộ cài, màn thừa làm quá 3 lần bấm, màn cuối không mở phần mềm và hook dùng sai biến của Tauri. Cổng chỉ nhắc tới
  hết 28/02/2027, chặn gộp từ 01/03/2027.
- Phần mềm và bộ cài Windows dùng kiểu **phẳng hoàn toàn** (ADR-0074, chủ dự án 02/01/2027): nền và nút một màu, không bóng, không kính mờ, không gradient; `templates/app-ui/app-ui.css` và `app.radius` đổi theo, tên lớp giữ nguyên. Website không đổi.
- Chuẩn màn đầu tiên: cột trái 4-6 mục, một câu trạng thái, một nút chính (`DESIGN_SYSTEM.md` mục 5.1).
- Chuẩn bộ cài Windows: tối đa 3 lần bấm, màn cuối mở ra cửa sổ dùng được, không ảnh mặc định của công cụ (`PACKAGING.md` mục 3.3, HD-0339).
- `scripts/terminal/README.md`: cách cài `starship` trên Ubuntu 24.04.
- `tsu-kenh gui` và `tra-loi` chỉ bị chặn bởi phiếu chưa đọc cùng repo. Trước đây phiếu của một repo chặn mọi phiên khác trên cùng máy. Tiêu đề không ghi rõ repo thì vẫn chặn. Máy đã cài chạy lại `tsu-kenh cai`.
- ADR-0068 mục 2 điểm 4: giao diện terminal chung chỉ còn dấu nhắc hai dòng kiểu Kali Linux, không đổi màu, phông, cỡ chữ của cửa sổ (chủ dự án chốt, LO-0134).
- `giao-dien.py --hoan-mau`: trả Windows Terminal về như trước khi bản `v13.200.0` đến `v14.1.0` đổi; giữ nguyên thiết lập người dùng tự đổi.

## 14.1.0 - 02/01/2027

- Kiểm lỗi giao diện web trên trình duyệt mặc định của máy với card đồ hoạ thật (TESTING_QUALITY.md mục 6.3), không kết luận từ headless.
- `PRODUCT_POLICY.md` mục 1, `PACKAGING.md` mục 3.2: chữ của bộ cài, trình gỡ cài, hộp cập nhật, lối tắt và mô tả tệp `.exe` phải là tiếng Việt có dấu. Có cách làm cho Inno Setup và Tauri, kèm bài kiểm chữ tiếng Anh còn sót. Bản đã phát hành sửa ở lần phát hành kế (kênh #90).
- `tsu-kho khoa-may`: in tên và khoá công khai của máy, một dòng TSV, để ghi vào sổ `inventory/khoa-may.tsv` (ADR-0073).
- `tsu-kho khoi-phuc`: nhật ký ghi số mục cất lại ở đầu dòng kết quả.
- `ten-phien` nhận thêm các dạng địa chỉ remote: bí danh SSH không có tên người dùng, `git@máy:/chủ/repo`, `http://`, `git://`, chữ hoa; đầu ra của git có byte lạ không còn làm lệnh lỗi.
- `AGENT_PROTOCOL.md` mục 7.8: viết rõ phiên `Thi công` làm cả phần của `Điều phối` khi repo không có phiên đó; zone của khách (ADR-0003) và token con từ token gốc (ADR-0031) giữ nguyên.
- `APP_INTEGRITY.md` mục 2.2.3: định nghĩa "ván kết thúc", đọc xong bản kê đệm mới cho vào ván, mở lại app khi đã biết có bản mới thì khoá ngay.
- ADR-0008 ghi đủ dữ liệu của TsuClass (có ngày sinh); `PLAN.md` Phase CT3 ghi máy `asus` đã xong.

## 14.0.0 - 02/01/2027

- ADR-0073 (chủ dự án 02/01/2027): khoá khôi phục của kho khoá để ở ngăn riêng trên Bitwarden (`tsumind-khoi-phuc`, tài khoản `may-khoi-phuc`), bản đã mã hoá trên OneDrive và bản giấy. Agent tự lấy khi khôi phục hoặc diễn tập, mỗi lần ghi nhật ký trước khi lấy.
- `tsu-kho` có bốn lệnh mới: `dien-tap`, `khoi-phuc`, `cat-khoi-phuc`, `doi-chu`. Bitwarden không vào được thì tự dùng bản mã hoá trong kho.
- `tsu-kv`: bỏ tài khoản `may-dieu-phoi`; nhóm token hạ tầng nhạy và danh sách IP chuyển sang `tsumind-ghi`, đọc bằng `may-agent-ghi`. Thêm `may-khoi-phuc`, chỉ dùng được để lấy khoá khôi phục qua `tsu-kho`.
- `tsu-kho them-may <tên> "<khoá cũ>" --khoa-cu`: máy hỏng ổ được dựng lại đúng tên cũ vẫn dùng được các bản nó từng ghi, từng bản theo mã băm. `cai-kv.sh` tự cập nhật lịch kiểm token hằng tuần.
- Cổng mạng (`check-network-egress.sh`): trò chơi khai `game_cloud_save` bị chặn khi xin `openid` hay ID token, dùng thư viện đăng nhập web của Google, ghi mã truy cập hoặc email vào `localStorage`, cookie, `SharedPreferences`, tệp thường, hoặc gọi miền con của `tsumind.com` chưa khai (kể cả trong `assets` và tệp sinh). Dòng mã nén rất dài không làm cổng chậm.
- ADR-0072, ADR-0070: bản chạy trên trình duyệt chưa làm đăng nhập; Drive trống mà máy còn kho của tài khoản thì phải hỏi người chơi; nhóm tuổi theo chính sách Gia đình của Google Play; xác minh Nghị định 147/2024 trước lần phát hành đầu có nút đăng nhập tại Việt Nam.
- `PLAN.md`: Phase TC0 và TC1 có dòng nghiệm thu, thời hạn lưu, xoay khoá, giới hạn tần suất.

### Thay đổi

- ADR-0072 (chủ dự án 02/01/2027): mọi trò chơi `MUST` có "Đăng nhập bằng Google" và "Chơi với tư cách khách". Khách chỉ lưu điểm trên máy, không xếp hạng, không đồng bộ, gỡ trò chơi là mất. Xếp hạng trên hệ thống chờ Phase TC1.

### Hướng dẫn nâng cấp

- Repo trò chơi: thêm hai lối vào và phép thử ở ADR-0072 mục 3 trước lần phát hành kế (trừ bản vá gấp). Trước đó mở PR thêm dòng vào bảng mục 4 ADR-0070, chờ phát hành rồi đồng bộ. Chưa gửi điểm lên máy chủ nào cho tới khi Phase TC1 xong.
- Repo không phải trò chơi: không phải làm gì.

## 13.200.0 - 02/01/2027

- Xoay token và nhắc hạn trước ba ngày áp cho mọi lập trình viên/agent ở mọi repo (`AGENT_PROTOCOL.md` mục 7.5, chủ dự án 02/01/2027), thay quy định chỉ phiên điều phối được nhắc.
- `nhac-han.py`: nhắc một lần mỗi ngày trên mỗi máy, ở phiên của bất kỳ repo nào.
- Thêm Phase XT1 (16/01/2027): xoá các token đã vô hiệu hoá sau 14 ngày theo dõi.
- ADR-0071 (chủ dự án duyệt 02/01/2027, phiếu XD-0122): website lớp học TsuClass được có tài khoản giáo viên và giữ dữ liệu lớp ở máy chủ. Đăng nhập bằng Google hoặc mã gửi qua email, chỉ email đã được cấp quyền mới vào được, không bắt buộc passkey hay MFA.
- `check-network-egress.sh`: thêm `"kind": "class-web"`, duyệt từng máy chủ theo bảng mục 4 ADR-0071; CSP chỉ nhận `'self'`, cấm nhúng script đăng nhập của Google và cấm nối chuỗi liền sau tên máy chủ.
- `PRODUCT_POLICY.md` v8.5.0, `AUTH_AND_ACCOUNT.md` v5.3.0, `CONTROL_PLANE.md`, `LEGAL_COMPLIANCE.md`, `ECOSYSTEM_IDENTITY.md`, `AGENTS.md`, ADR-0008, mẫu chính sách quyền riêng tư: thêm ngoại lệ này vào danh sách.
- **Lời giới thiệu bỏ ba cụm từ "mã nguồn mở", "không quảng cáo", "miễn phí"** (chủ dự án 02/01/2027, phiếu kênh #68): `PRODUCT_POLICY.md` mục 3.7.4, 3.7.7. Chính sách không quảng cáo, không bán gì giữ nguyên.
- Cổng mới `scripts/check-ba-cum.py` (mục 5t): LƯU Ý tới hết 14/02/2027, TRƯỢT từ 15/02/2027. Miễn theo dòng `BACUM-MAY: <lý do>` hoặc tệp `.standards-ba-cum-bo-qua`. Repo ngoài hệ TsuMIND không xét.
- Mẫu điều khoản, thông tin chủ sở hữu, trang tải về và `APPLE_CICD.md` (R14, X20) viết lại theo quy tắc mới.
- **Mọi máy chạy agent dùng cùng giao diện terminal** (chủ dự án 02/01/2027, ADR-0068 mục 2 điểm 4): bảng màu, phông JetBrainsMono Nerd Font, dấu nhắc `starship`. Lệnh mới `scripts/terminal/giao-dien.py --kiem|--ghi`, `cai-may.sh` cài kèm `starship.toml`.
- `tsu-kho them-may ... --chi-ky` (phiếu kênh #79): chỉ tin chữ ký của máy kia, không cho nó mở mục máy này cất. Chủ dự án chốt: `dell` mở được mục của cả bốn máy, máy khác chỉ mở mục cần dùng; khoá khôi phục chủ dự án tự giữ (ADR-0060 mục 2 điểm 4, `SECURITY_BASELINE.md` mục 12.15 điểm 6). Bản `tsu-kho` cũ không hiểu lựa chọn này: cập nhật công cụ ở máy trước khi dùng.
- `AGENTS.md`: nhắc hạn token ở mọi phiên (khớp `AGENT_PROTOCOL.md` mục 7.5), thêm câu về ba cụm từ. `SECURITY_BASELINE.md` mục 12.8 nêu ngoại lệ ADR-0071.
- ADR-0071 (chủ dự án 02/01/2027): TsuClass được lưu ngày sinh học sinh, không có bước xác nhận của phụ huynh, vẫn không nhập thông tin nhạy cảm.
- `CERTIFICATION.md` mục 2.2: JSON-LD không còn `offers` giá `0`.
- `tsu-kho`: máy chỉ tin chữ ký của máy kia thì không cất đè mục do máy kia ghi (máy kia sẽ mất quyền mở mục của mình); cần thật sự thì thêm `--thay-may`.
- ADR-0071 mục 2.1: khu `/system` của TsuClass giữ phiên Access tối đa 1 giờ, thao tác nhạy cảm đòi mã email trong 5 phút.
- Tên sản phẩm viết là **Sound dB** (chủ dự án 02/01/2027, phiếu kênh #83), thay cho cách viết cũ. Định danh giữ nguyên: `sound-db`, `sound.tsumind.com`, `SOUND_DB_`, `com.tsumind.sounddb`.
- `MACHINE_REBUILD.md`: máy dựng lại mà thêm bằng `--chi-ky` thì phải cất lại giá trị ngay tại máy đó.

## 13.199.0 - 02/01/2027

- `thay-doi.py gom --ghi` không in tệp dùng chung (kể cả tệp khoá phụ thuộc) vào lệnh `tsu-phoi nhan`; có ca test giữ khớp với `tsu-phoi.py`
- `tsu-phoi nhan` chuẩn hoá vùng dạng `docs/.`, `a//b` (trước đó nhận được mà không giữ tệp nào)
- `AGENT_PROTOCOL.md` mục 6.8: PR cần chủ dự án duyệt thì gửi liên kết tab tệp thay đổi khi CI đã xanh, gửi rồi không đẩy thêm commit; nhiều việc thì tách việc bấm được ngay với việc còn chờ.
- ADR-0056 được chấp nhận, phương án B: app Android, Windows, Linux dừng khi có trình gỡ lỗi đang gắn vào app hoặc Frida nằm trong tiến trình; máy đã root hoặc có Xposed chỉ cảnh báo một lần. Kiểm tại máy, không gửi kết quả đi, màn chặn luôn có Xuất dữ liệu (`APP_INTEGRITY.md` mục 2.3.1).
- `check-install-update.sh` luật K: `update_gate.tamper_test`, thiếu thì chỉ LƯU Ý, khai sai thì TRƯỢT. Repo sản phẩm chưa phải làm gì cho tới khi mô-đun chung phát hành.
- `AGENT_PROTOCOL.md` mục 7.9 mới (phiếu kênh #64): mỗi repo nhiều máy cùng làm có đúng một máy giao việc, ghi ở đầu `logs/STATE.md`; mẫu `docs/templates/PHIEU_GIAO_VIEC.md`; máy nhận trả lời ba mốc trên chính phiếu.
- `AGENT_PROTOCOL.md` mục 7.7: phiên thi công ở repo nhiều máy cũng nên nghe kênh trong lúc làm.
- `ten-phien ... --mo [số phiếu]` in sẵn lời mở phiên để dán vào máy khác.
- `tsu-phoi xem` in dòng `Bảng điều phối: ĐÃ BẬT` hay `CHƯA BẬT`, phân biệt được repo chưa bật với repo đã bật mà chưa ai giữ vùng.
- Mỗi máy cài lại `tsu-phoi` và `ten-phien` sau khi lên bản này: chạy `scripts/terminal/cai-may.sh --kiem`, rồi chủ dự án chạy `--de` nếu có tệp hook lệch.
- `TESTING_QUALITY.md` mục 8.1 (KN-0122): trong 60 giây chơi, không khung nào quá 51 ms và tối đa 0,1% số khung quá 32 ms, thay cho "không khung nào quá 32 ms" vốn không đạt được ổn định trên màn 90 Hz. Ngưỡng này thay câu tương ứng ở ADR-0002 của `tsumind-game-kit`.
- Mục 8.1 thêm sáu điểm kiểm cho trò chơi Flutter: lệnh plugin chậm, vẽ lại cả cảnh, `drawAtlas`, `colorStops`, dừng vòng vẽ khi cảnh yên, cách chạm tự động khi đo.
- ADR-0069 mới (chủ dự án duyệt 01/01/2027): trò chơi có tên trong ADR được có bản quốc tế với quảng cáo có thưởng do người chơi tự bấm. Bản quốc tế là gói app riêng, không mở ở Việt Nam, không dùng mã quảng cáo, không cá nhân hoá. Bản Việt Nam vẫn cấm mọi SDK quảng cáo.
- ADR-0070 mới (chủ dự án duyệt 01/01/2027): trò chơi có tên trong ADR được đăng nhập Google tuỳ chọn để sao lưu ván chơi vào Google Drive của chính người chơi. Chưa làm đăng nhập Facebook.
- `check-network-egress.sh`: hai khối khai mới `rewarded_ads`, `game_cloud_save`; cấm thêm các gói hoà giải quảng cáo và gói Facebook; soi cả `pubspec.lock`; bắt quyền mã quảng cáo trong `AndroidManifest.xml`.
- App dùng `google_sign_in` mà không có ngoại lệ ADR-0070 thì cổng trượt.
- `PRODUCT_POLICY.md` v8.4.0, `AUTH_AND_ACCOUNT.md` v5.2.0 và các tài liệu liên quan ghi hai ngoại lệ trên.
- Cổng mạng siết thêm cho mọi repo: không khai máy chủ của Google ở các danh sách chung, quét cả tệp có tên tiếng Việt và `pubspec_overrides.yaml`, bắt `googleapis`, `googleapis_auth`; `www.googleapis.com` trong `server/` chỉ được là tên phạm vi quyền gửi FCM.
- `check-store-declarations.py`: có `game_cloud_save` thì hồ sơ phải khai có thu thập dữ liệu; có `rewarded_ads` thì phải có dòng khai "Có" cho bản quốc tế.

## 13.198.0 - 01/01/2027

- Bắt buộc tmux trên máy Linux/WSL chạy agent (ADR-0068): tmux từ 3.3, `fzf`, linger và `tmux.conf` chuẩn. Phiên điều phối và phiên chạy quá 30 phút hoặc không có người ngồi máy phải mở trong tmux. Màu, font, bố cục là tuỳ chọn.
- `cai-may.sh --kiem` báo THIẾU khi chưa đủ các điều kiện trên, kèm lệnh cần chạy. `ten-phien dieu-phoi` nhắc khi đang ở ngoài tmux.
- `DISK_AND_WSL_SAFETY.md` mục 5.2, `MACHINE_REBUILD.md` mục 14.
- **Mỗi máy cần làm**: chạy `cai-may.sh --kiem`, làm theo các dòng THIẾU.
- `tsu-phoi`: vùng quá dài không còn làm hỏng bảng của mọi máy; cấp số ADR đúng khi chạy từ thư mục con và khi tên tệp có dấu; `giu --cho` báo thiếu vùng ngay, chịu được mất mạng ngắn; vùng nhiều dấu sao bị từ chối.
- `tsu-phoi nhan`: vùng là thư mục tự thành `thư-mục/**`; từ chối vùng ngăn bằng dấu cách, nhắc khi vùng chưa khớp tệp nào. `cai` nhắc khi hook trỏ vào worktree phụ.
- `tsu-phoi kiem`: repo chưa bật bảng thì cho qua. Repo đã bật bảng thì bước CI dùng `kiem --bat-buoc`: mất bảng là lỗi (ADR-0066).
- `thay-doi.py gom --ghi` in sẵn lệnh nhận vùng cho các tệp vừa điền số bản.

## 13.197.0 - 01/01/2027

- **Trò chơi được khoá cập nhật khi hết ván, tối đa 10 phút** (`docs/APP_INTEGRITY.md` v2.22.0 mục 2.2.3, kênh #55 từ tsumind-game-kit, chủ dự án đồng ý 01/01/2027): chỉ trò chơi, chỉ khi bản mới xuất hiện giữa ván; mở app vẫn khoá ngay. Trong lúc lùi không mở ván mới; ghi kết quả xuống máy trước khi khoá; mỗi điều kiện có ca test.

## 13.196.0 - 01/01/2027

- Mỗi PR ghi một mẩu thay đổi ở `changes/`, số phiên bản và CHANGELOG chỉ sinh ở PR phát hành bằng `thay-doi.py gom --ghi` (ADR-0067).
- `nang-phien-ban.py` tự gom mẩu ở repo sản phẩm; repo không có `changes/` chạy như cũ.
- Nhật ký trạng thái theo từng máy ở `logs/state/<máy>.md`; `logs/STATE.md` giữ bảng lưu ý và hàng đợi.
- Năm điều kiện trước khi mở một repo cho nhiều máy (`AGENT_PROTOCOL.md` mục 7.6); `ruleset-mau.py --them-check` thêm check bắt buộc cho `main`.
- `sync-standards.sh` không kèm `--ref` lấy thẻ phát hành cao nhất thay vì `main`. Repo con còn script cũ thì truyền `--ref v<bản>` một lần.
- `tsu-phoi cai` chạy từ worktree nay trỏ hook `pre-push` vào cây chính. Máy đã cài từ worktree thì chạy lại `tsu-phoi cai` một lần, nếu không xoá worktree đó là không đẩy được.

## 13.195.0 - 01/01/2027

Nhiều máy cùng làm một repo mà không đụng nhau (ADR-0066, chủ dự án yêu cầu 01/01/2027).

- Lệnh mới `tsu-phoi`: nhận vùng tệp có hạn, một thẻ gộp có hạn cho số phiên bản và phát hành, cấp số ADR không trùng. Bảng nằm ở ref `refs/tsumind/dieu-phoi` của từng repo, không chạy CI.
- Repo đã bật bảng: mỗi máy được mở một phiên `Điều phối`. Repo chưa bật vẫn theo ADR-0055 và ADR-0065.
- Repo đã bật bảng: `duyet-pr.py --gop` chỉ gộp khi nhánh PR đang cầm thẻ còn hạn; không đọc được bảng hoặc bảng bị xoá thì không gộp. CI của PR kiểm vùng tệp. `kiem-mot-may.py` không báo `DỪNG` vì nhánh máy khác đã nhận vùng.
- `cai-may.sh` cài thêm `tsu-phieu`, `tsu-kenh`, `tsu-phoi`. Mẫu quyền cho phép `tsu-kenh` và các lệnh `tsu-phoi`, trừ `thu-hoi`.
- `AGENT_PROTOCOL.md` v2.66.0 mục 7.6, 7.8.
- **Mỗi máy cần làm**: chạy `cai-may.sh` để cài `tsu-phoi` và hook mới, rồi `tsu-phoi cai` trong từng bản clone làm chung.

## 13.194.0 - 01/01/2027

Máy lập trình thứ tư, nhãn `asus` (KN-T9G0Z). Tên và vai của phiên khi nhiều máy cùng hoạt động (ADR-0065).

- `tsu-phieu`, `tsu-kenh`, `kiem-mot-may.py`, `phase-context.py`, `dat-khoa-may.sh` nhận nhãn `asus`. `tsu-phieu` cấp cho máy này dãy số chia hết cho 4, không trùng ba máy cũ khi máy đã khai nhãn và clone đủ repo. Bốn dãy đã dùng hết: máy thứ năm phải đổi cách chia.
- `MACHINE_REBUILD.md` v1.10.0: đọc bộ quy ước trước khi cấu hình máy; PostgreSQL, Redis chỉ nghe loopback; điều kiện dùng `mise`; không đặt `MAKEFLAGS` toàn cục; agent không tự dùng `wsl.exe -u root`.
- `DISK_AND_WSL_SAFETY.md` v1.14.0: quy trình chia lại ổ chứa VHDX, bảng bẫy khi gỡ và cài phần mềm Windows.
- Tên và vai của phiên (ADR-0065, phiếu kênh #51): tên theo khuôn `<Vai> <Dự án> <MÁY>`, ví dụ `Điều phối TsuMIND DELL`. Lệnh mới `ten-phien` sinh tên từ nhãn máy và repo; `cai-may.sh` cài lệnh này.
- Mỗi repo một lúc chỉ một phiên `Điều phối` trên mọi máy. ADR-0055 (một repo, một máy ghi) giữ nguyên.
- **Mỗi máy cần làm**: cài lại `tsu-kenh` (`install -m 755 scripts/tsu-kenh.py ~/.local/bin/tsu-kenh`), `tsu-phieu` và hook, nếu không sẽ không nhận phiếu từ `asus`. Cài thêm `ten-phien` (`install -m 755 scripts/terminal/ten-phien ~/.local/bin/ten-phien`).

## 13.193.0 - 01/01/2027

- `cau-hinh-phat-hanh.py --kiem` báo TRƯỢT khi ruleset thẻ mất người được vượt (quản trị không tạo được thẻ `v*`, gặp ở Tmy LINK sau khi đổi chủ). `--ghi` không tự thêm lại, chủ dự án đặt tay.
- `PROJECTS_LAYOUT.md` v2.2.0 mục 7.3 điểm 4: việc phải làm khi repo chuyển chủ.
- Tmy LINK nay ở `tsumind-org/tmylink`; org `TsuTmyLINK` để trống, không xoá, không tạo lại repo trùng tên.

## 13.192.0 - 01/01/2027

- `tsu-kho van-tay` và `tsu-kho doi-chieu`: suy phần công khai từ khoá riêng trong kho và so với khoá của sản phẩm đã phát hành, không in giá trị bí mật. Cần thêm `openssl`.
- `SECURITY_BASELINE.md` mục 12.15 điểm 13-14: đối chiếu khoá trước khi nạp vào CI và trước lần ký đầu; không dựa vào Environment để giữ khoá ký ở repo riêng tư gói Free.

## 13.191.0 - 01/01/2027

- `SECURITY_BASELINE.md` mục 12.15 điểm 10-12: bảng "cần gì, lấy ở đâu" cho token, khoá ký, cấu hình, bí mật CI; bảng bí mật trong `AGENTS.md` của repo riêng tư; điều kiện trước khi bỏ bản cũ.
- `DESIGN_SYSTEM.md` mục 5.2, `TESTING_QUALITY.md` mục 5 (phiếu KN-0114): ô nhận tiếng Việt trên Android không khai kiểu mật khẩu, thử Telex và VNI bằng bàn phím thật trước lần phát hành đầu.
- `EMAIL.md` v1.5.0: `no-reply@tsumind.com`, `notifications@tsumind.com` đã nhận được thư; thư giao dịch và thông báo gửi từ `@tsumind.com`.
- `nang-ban-ke.py`: GitHub trả thân rỗng hoặc sai kiểu khi hỏi bản phát hành hay manifest Scoop thì báo lỗi, không coi là "chưa có bản nào" hoặc "đã xuất bản".

## 13.190.4 - 01/01/2027

- `nang-ban-ke.py`: trả lời mạng đứt giữa chừng nay là lỗi tạm được thử lại; trước đây dừng bằng traceback hoặc nhận nhầm dữ liệu thiếu. Thông báo lỗi không mang nội dung máy chủ gửi;
  cổng "đã nối" báo lỗi khi GitHub trả 200 thân rỗng, không hiểu nhầm thành chưa có bản chính thức.
- `EMAIL.md` mục 5: thêm giá trị DNS thư điện tử của `tsumind.com`.

## 13.190.3 - 01/01/2027

- `EMAIL.md`: `tsumind.com` đã xác minh ở Resend, thư an ninh và báo nhầm antivirus gửi từ `security@tsumind.com`; DKIM theo tên miền của `From`; khoá và token trên máy chỉ lấy từ kho.

## 13.190.2 - 01/01/2027

- `TESTING_QUALITY.md` mục 5: làm rõ cách cố định ngày trong test, sau khi hai repo đỏ đúng ngày 01/01/2027 vì ngày ghi cứng.

## 13.190.1 - 01/01/2027

- `duyet-pr.py`: thông báo nhánh cũ và commit lạ chỉ cách dùng `@dependabot recreate` cho PR Dependabot, không còn gợi ý `update-branch`.
- `ap-mau-quyen.py`: báo và gỡ thêm hai biến ghim mã phiên bản mô hình `ANTHROPIC_SMALL_FAST_MODEL`, `CLAUDE_CODE_SUBAGENT_MODEL`; tên ngắn như `sonnet` giữ nguyên.

## 13.190.0 - 01/01/2027

- `nang-ban-ke.py`: nâng bản kê bằng token OIDC ngắn hạn của GitHub khi job có `id-token: write` và không truyền `TSU_VERSIONS_TOKEN`; repo đang dùng bí mật riêng không phải đổi gì.
- `dat-versions-env.sh --oidc`: tạo và kiểm Environment `versions` không có secret.
- Mẫu `templates/versions-raise/` và `APP_INTEGRITY.md` mục 2.1.3 điểm 1a: repo mới dùng OIDC, không giữ bí mật dài hạn.

## 13.189.0 - 01/01/2027

- `VERSIONING.md` mục 2.8 điểm 6 (`SHOULD`): phần không cần bí mật mà `release.yml` kiểm nên được CI của PR kiểm trước, vì thẻ đã đẩy thì không xoá được. Khoá ký không được vào CI của PR.
- `TESTING_QUALITY.md` mục 8.1: ghi rõ ngưỡng của `tsumind-game-kit` đo trong 60 giây chơi.

## 13.188.0 - 01/01/2027

- `trinh-duyet-nop`: thêm nền tảng `wdsi` để nộp báo nhầm Microsoft Defender; chủ dự án tự đăng nhập, nút gửi vẫn bị chặn tới khi có `--allow`.
- `TESTING_QUALITY.md` mục 8.1: thêm ngưỡng tuyệt đối 60 FPS và khung 32 ms của `tsumind-game-kit`, thêm chỉ số bộ nhớ trên Windows.
- ADR-0037, ADR-0046, `MACHINE_REBUILD.md`: ghi tên repo mới `TsuTmyLINK/tmylink`; nói rõ phải sửa bảng ADR trước khi đổi mã `product`.

## 13.187.0 - 01/01/2027

- `TESTING_QUALITY.md` mục 8.1 mới (KN-0110): trò chơi phải đo FPS và bộ nhớ trên máy thật sau 60, 120, 180 lần thao tác trước khi phát hành, kèm danh sách kiểm chống đơ/lag.
- `LANGUAGE_SELECTION.md` mục 5.2: dòng "Trò chơi" tách 2D (Flutter, Dart thuần) và 3D, khớp ADR-0002 của `tsumind-game-kit`; không đổi ngôn ngữ hay engine khi chưa có số đo.
- Repo Tmy LINK đổi tên `TsuTmyLINK/tsutmylink` thành `TsuTmyLINK/tmylink`: cập nhật token sản phẩm, ADR-0037, ADR-0044, `quet-lien-ket-web.py` (nhận cả tên cũ). Tên cũ vào danh sách không được tạo lại. Mã `product` giữ `tsutmylink`.
- `make-manifest.sh`: thứ tự tệp không còn phụ thuộc ngôn ngữ của máy (`LC_ALL=C`).

## 13.186.0 - 31/12/2026

- `tsu-kenh nghe`: nhịp mặc định 45 xuống 15 giây, tối thiểu 30 xuống 10 giây. Yêu cầu có điều kiện (ETag) nên không có phiếu mới thì không trừ hạn mức GitHub.
- `tsu-kenh gui` và `tra-loi`: thêm `--cho <giây>` (tối đa 300), chờ biên nhận rồi báo `ĐÃ NHẬN` hay `CHƯA NHẬN`. Trước đây bên gửi không biết máy kia không có phiên nào đang nghe.
- `tsu-kenh tra-loi`: gỡ biên nhận của máy kia theo tên máy ngay trước khi đăng, để nhãn cũ gắn xen giữa không bị tính là đã nhận câu trả lời.
- `AGENT_PROTOCOL.md` 7.7 điểm 6: vòng trao đổi gần thời gian thực giữa hai máy. Ranh giới ADR-0059 giữ nguyên: phiếu không mang uỷ quyền, không máy nào tự chạy agent.
- Mỗi máy cài lại công cụ: `install -m 755 scripts/tsu-kenh.py ~/.local/bin/tsu-kenh`.

## 13.185.6 - 31/12/2026

- `ap-mau-quyen.py`: `--kiem` báo và `--ghi` gỡ biến `env` ghim mã phiên bản mô hình (`ANTHROPIC_MODEL`, `ANTHROPIC_DEFAULT_*_MODEL` có giá trị `claude-...`). Máy `dell` còn hai biến này nên chọn Opus hay Sonnet vẫn chạy bản 5.5. Mỗi máy chạy lại `--ghi` một lần.

## 13.185.5 - 31/12/2026

- `check-install-update.sh`: so đường dẫn theo khuôn git (dấu `/`) bằng `_np()`. Trên máy chạy Windows, `os.path.normpath` trả dấu `\` nên `update_gate.no_skip_test.test` bị báo "không có thật, do git theo dõi" và job `build` của tsucontact (`v26.12.3101`) đỏ ở bước cổng cài đặt. Repo con cần đồng bộ bản này rồi chạy lại job.

## 13.185.4 - 31/12/2026

- `docs/PROJECTS_MIGRATION.md`: cập nhật kết quả dời thư mục trên `TSUMIND-DEV` (thêm 5 repo, còn 1 repo đang có phiên).

## 13.185.3 - 31/12/2026

- `lich-do.py`: ưu tiên `~/.local/bin/gh`. PATH của systemd không có thư mục này nên timer sáng 31/12 gọi bản `gh` 2.46.0 của Ubuntu, bản này không đăng nhập được tài khoản của máy; cả 23 repo thấy được đều lỗi và kết quả cũ bị ghi đè.
- `lich-do.py`: `gh` không có token (thử 3 lần, cách nhau 60 giây) hoặc mọi repo đều lỗi thì thoát mã 2, giữ kết quả lần trước.
- `docs/PLAN.md`: tài khoản admin hiện hành là `tsumind-dev`.

## 13.185.2 - 31/12/2026

- Cổng 5e (KN-0107 từ tsumind-game-kit): nhận workflow nâng bản kê bằng OIDC (`/api/versions/raise-oidc/`), vẫn đòi `environment: versions`. Cần đồng bộ trước khi mục này chuyển sang TRƯỢT ngày 01/01/2027.
- Máy chạy CI dự phòng: bỏ `MemoryHigh`, thêm trần swap 512 MB và `OOMPolicy=continue`, để job thiếu bộ nhớ đỏ sớm thay vì treo và kéo chậm cả máy. Áp dụng khi chạy lại `cai-dat.sh`.
- `SECURITY_BASELINE.md` mục 4.3 (LO-0118 từ tsufiles): soát 0 gói không được coi là đạt; `DISTRIBUTION_TRUST.md` mục 3.2: workflow đo lại VirusTotal đỏ khi còn cờ.

## 13.185.1 - 31/12/2026

- `nang-ban-ke.py` (LO-0114 từ tsufiles): backend đang thức dậy trả 429/502/503/504 không kèm mã lỗi, hoặc đứt mạng, thì thử lại có giãn cách thay vì dừng ngay lần đầu.
  Máy chủ từ chối kèm mã lỗi (token sai, chưa cấu hình, hết hạn mức) vẫn báo ngay, không thử lại.
- Mẫu `versions-raise`: `nang-latest` 25 phút, `kenh-phat-hanh` 50 phút, để hết giờ không huỷ job trước bước mở Issue.

## 13.185.0 - 31/12/2026

- **MTA-STS chuyển `enforce`** (`max_age: 1209600`) ở `tsudev.com` và `tsumind.com`; `EMAIL.md` v1.4.0. Mẫu Worker triển khai bằng `tsu-kv`, không đăng nhập OAuth.
- Pillow GHSA-rr9w-vmjp-9cg9: chưa có bản vá, repo không gọi `ImageMath` nên cảnh báo đóng với lý do `not_used`; `THREAT_MODEL.md` cấm dùng `ImageMath`.
- Máy `dell` đã gỡ hết symlink của bố cục cũ; tài liệu không còn hướng dẫn dùng `~/projects/tsudev*` và `~/projects/logs`.

## 13.184.1 - 31/12/2026

- `check-do-tre-phat-hanh.py` (LO-0110 từ tsufiles): commit sắp làm quá trần mà mọi tệp đều ngoài sản phẩm (`logs/`, `docs/`, `.standards/`, `tests/`, tệp ngoại lệ quét) thì không tính, có in số commit đã bỏ.
  Commit chạm `.github/workflows/`, `.github/actions/` hoặc không đọc được danh sách tệp thì vẫn tính.

## 13.184.0 - 30/12/2026

- **Mỗi loại dữ liệu một đường đi giữa các máy** (ADR-0040 mục 2.7): mã qua GitHub, token qua Bitwarden, khoá ký và `.env` qua `tsu-kho`, sao lưu 21:00 sang LM giữ nguyên. Kéo mã từ GitHub không thay được bản sao lưu.
- `scripts/keo-moi-repo.sh` (mới): kéo mọi repo trong `~/projects` mà không trộn, không ghi đè; `AGENT_PROTOCOL.md` v2.63.0 mục 7.4 điểm 9 bắt buộc dùng khi cập nhật nhiều repo.

## 13.183.0 - 30/12/2026

- `APP_INTEGRITY.md` v2.20.0 (KN-0106 từ lotus-share): Android 14 cũng không tự mở lại sau cập nhật; receiver `MUST` kiểm lại và hiện lại thông báo "Đã cập nhật" bị hệ điều hành huỷ.

## 13.182.2 - 30/12/2026

- Workflow chung `virustotal-do-lai.yml` (`tsumind-org/.github`, SHA `f212c03f972438a69f58081ec6ffa16956ce7ecd`) đo lại mọi tệp của một bản đã phát hành; `DISTRIBUTION_TRUST.md` mục 3.2 trỏ tới workflow này (HD-0318).

## 13.182.1 - 30/12/2026

- Bài thử ReDoS của `dau-vet-ai-guard.py` đo thời gian CPU thay cho giờ đồng hồ: máy tải nặng không còn làm cổng kiểm cục bộ đỏ nhầm. Ngưỡng 3 giây giữ nguyên.

## 13.182.0 - 30/12/2026

- **Gỡ báo nhầm antivirus** (`DISTRIBUTION_TRUST.md` v1.10.0 mục 3, HD-0318): mỗi repo một sổ `docs/store/antivirus.md` (bỏ `logs/store/`), ghi tên hãng gắn cờ; thêm địa chỉ nộp của SecureAge, Deep Instinct, Cylance, Trapmine, Skyhigh và 14 hãng khác.
- Thư gửi hãng mô tả hành vi mạng đúng với đúng phiên bản, tính cả bộ cài tải WebView2, và được rà độc lập trước khi gửi (KN-0102).
- Mỗi bản phát hành quét lại và nộp lại theo mã băm mới; đo lại sau 3 đến 7 ngày bằng lượt phân tích mới, không đọc số cũ.
- Repo gọi workflow `virustotal.yml` của `tsumind-org/.github` nâng SHA ghim lên `4c8e4229`: bản cũ có thể ghi tệp đang bị gắn cờ thành sạch khi VirusTotal báo quá tải, hoặc ghi sạch khi mọi engine hết giờ (phiếu HD-0322).

## 13.181.1 - 30/12/2026

- Máy chính đổi tên thành `TSUMIND-DELL`, nhãn vẫn `dell`. Ba công cụ `kiem-mot-may.py`, `tsu-kenh.py`, `tsu-phieu.py` nhận tên mới; thêm test giữ ba bảng tên khớp nhau.
- `MACHINE_REBUILD.md` mục 23: các bước đổi tên máy.

## 13.181.0 - 29/12/2026

- **Chọn mô hình theo độ khó, hai chiều** (`AGENT_PROTOCOL.md` mục 4.1, HD-0314): việc khó giao subagent `opus`, việc thường đủ lớn giao `sonnet`, việc máy móc giao `haiku`. Chủ dự án uỷ quyền thường trực cho agent tự gọi subagent.
- **Mọi máy mặc định `opusplan`**: công cụ áp cấu hình máy đặt sẵn, hook đầu phiên nhắc khi máy lệch hoặc khi công cụ trên máy đã cũ. Mỗi máy: chủ dự án chạy một lần đúng dòng lệnh mà hook in ra.

## 13.180.0 - 29/12/2026

- Trình duyệt nộp duyệt (`tsb`): thêm nền tảng `github` để rà phiên đăng nhập; nhận trang đăng nhập GitHub, chặn nút thu hồi khi chưa `--allow`.

## 13.179.3 - 29/12/2026

- Hướng dẫn máy chạy CI: ba chỗ khác máy GitHub (`npm`/`node`, `shellcheck` bản mới, chạy chậm hơn).

## 13.179.2 - 29/12/2026

- Máy chạy CI hỏng từ job thứ hai: unit không còn xoá chính thư mục chạy (là điểm gắn). Bộ cài thêm `shellcheck` để cổng kiểm không bỏ qua bước này. Máy đã cài: chạy lại `cai-dat.sh`.

## 13.179.1 - 28/12/2026

- Bộ điều phối máy chạy CI tìm `gh` ở `~/.local/bin` trước: bản `gh` cũ của hệ điều hành không lấy được token trong dịch vụ nền.

## 13.179.0 - 28/12/2026

- **Máy chạy CI dự phòng cho repo Private** (ADR-0064, `scripts/runner-ci/`): tài khoản hệ thống riêng, mỗi job một cấu hình một lần, tường lửa. Repo con: sửa `runs-on` theo ADR mục 2.4 khi cần.
- **Agent tự khắc phục khi vướng giới hạn** (`AGENT_PROTOCOL.md` mục 6.10), không trả tiền, không nới bảo mật.
- Cổng 5x báo job ký trỏ về máy tự host.

## 13.178.0 - 28/12/2026

- **Một bộ tên GitHub Environment** (HD-0278, ADR-0063, `MUST` với repo mới): `release` để ký và phát hành, `production` để triển khai, `versions` để nâng bản kê. Job dựng không khai Environment
  giữ khoá ký. Cổng 5x `check-ten-moi-truong.py` chỉ LƯU Ý. Repo con còn `ky-*`: đổi theo ADR-0063 mục 2.3, không thay khoá.
- **Script triển khai lấy thư mục theo vị trí của nó** (KN-0090, `SECURITY_BASELINE.md` mục 12.6): không dùng `git rev-parse --show-toplevel`.
- `ruleset-mau.py`: giữ cả check tên `Apple` cho Lotus Share, có bài thử. `tsb`: dọn tệp khoá `.cu` do tiến trình chết để lại. `PRODUCT_POLICY.md` mục 3.7.5 khớp ADR-0062.

## 13.177.0 - 28/12/2026

- **Trang Tải về theo thiết bị** (HD-0290, `MUST`): một nút chính đúng máy, phần còn lại đóng sẵn. `PACKAGING.md` mục 8.2, mẫu `templates/trang-tai-ve/`. Repo con: làm ở lần sửa website kế tiếp.
- **Lotus Share làm iOS song song** (HD-0289): ADR-0009 mục 4, `PRODUCT_POLICY.md`. Lệnh cấm phát tệp `.ipa` cho người khác giữ nguyên. `APP_INTEGRITY.md` mục 2.2.2: iOS nhắc và mở App Store,
  chỉ khoá khi dưới `min`.
- **Không chủ động gửi hồ sơ cho cơ quan nhà nước** (HD-0282, ADR-0062, `AGENT_PROTOCOL.md` mục 6.9), trừ ba nhãn được phép. Mọi chỗ hiển thị ghi `TsuMIND`, repo UBND ghi `UBND xã Núi Cấm`.
  Repo con: bỏ việc nộp hồ sơ khỏi danh sách chờ 👤.
- `tsb`: không kiểm được ô mật khẩu thì không đọc, không chụp; chặn thêm vài nhãn nút; khoá hết hạn không còn bị hai phiên cùng giành.

## 13.176.0 - 28/12/2026

- **Công cụ `tsb`** ở `scripts/trinh-duyet-nop/` (HD-0269): agent mở Edge bằng hồ sơ riêng, chủ dự án đăng nhập, agent điền và gửi hồ sơ. Công cụ chặn nút gửi, xoá, mời người dùng, thanh toán khi chưa cho phép; chỉ mở tên miền đã khai; đóng thì xoá hồ sơ. Máy cần dùng chạy `tsb.sh cai-dat`.
- `tsu-phieu`: `--repo <tên>` in lưu ý khi dùng repo đang đứng; dòng mã phiếu còn là mẫu chưa điền thì thay cả dòng. Máy đang dùng thì cài lại.

## 13.175.1 - 28/12/2026

- `tsu-phieu moi --repo <tên> --tao` chạy trong worktree của repo đó thì tạo phiếu ở worktree, không ghi sang bản clone chính. `chinh-thuc` giữ phần nội dung sau dấu `·` ở dòng mã phiếu. Máy đang dùng thì cài lại `tsu-phieu`.
- `SYNC.md` mục 3.1: bộ chạy test của repo con phải loại `.standards/**`.
- Tên hiển thị của sản phẩm `tmylink` đổi thành "Tmy LINK" (HD-0287). Mã sản phẩm, tên miền, mã gói giữ nguyên.

## 13.175.0 - 28/12/2026

- **Repo có `AGENTS.md` phải có `CLAUDE.md` nhập nó** (ADR-0061, KN-0099): thiếu thì Claude Code bỏ qua toàn bộ quy tắc của repo mà không cảnh báo. Mẫu `templates/CLAUDE.downstream.md`; `sync-standards.sh` tạo tệp khi chưa có.
- Cổng 5w kiểm việc này: lưu ý tới hết 31/01/2027, chặn merge từ 01/02/2027. `AGENTS.md` quá 200 dòng chỉ lưu ý.
- Bỏ tầng `CLAUDE.md`, `AGENTS.md` ở `~/projects/<owner>/`; `~/projects/CLAUDE.md` ghi thẳng bản đồ thư mục. Kiểm kê dự án có cột `claude_nhap_agents`.
- **Ngưỡng tự nén 200K cho mọi mô hình** (KN-0097, HD-0288): bộ áp mẫu quyền đặt ngưỡng và status line, `cai-may.sh --kiem` báo máy lệch, status line hiện đúng ngưỡng của mô hình đang chạy. Chủ dự án áp lại bộ hook ở từng máy.

## 13.174.0 - 27/12/2026

- **Kho khoá ký, token, cấu hình mã hoá trên OneDrive** (ADR-0060, chủ dự án 27/12/2026): công cụ `tsu-kho` tạo, cất, dùng theo mục `<owner>/<repo>/<loại>/<tên>`. Mã hoá tại máy, có chữ ký, giữ mọi bản cũ, không in giá trị.
- Agent nay được tạo và dùng khoá ký của repo mình, thay quyết định cùng ngày ở `KN-0091`. Không đổi: khoá của sản phẩm đã phát hành không tự thay, Environment ký vẫn do chủ dự án duyệt.
- Bộ canh sao lưu khoá ký hiện hộp báo được trên máy Windows không có `msg.exe`. Máy đã cài thì chạy lại `--cai-dat`.
- Hook `noleak-guard` chặn đọc thẳng `~/.config/tsumind-kho`, giải mã kho bằng `age`, và lệnh in giá trị sau `tsu-kho chay`. Máy đang dùng thì áp lại bộ hook.

## 13.173.0 - 27/12/2026

- **Sao lưu khoá ký giữa hai máy** (KN-0091, KN-0095): công cụ kéo một chiều `scripts/sao-luu/keo-khoa-ky.sh`, địa chỉ máy đọc từ tệp cấu hình trên máy. Cách dựng, thu hồi, khôi phục: `MACHINE_REBUILD.md` mục 22.
- Cả hai công cụ có bộ canh 30 phút hiện hộp báo khi trượt; `sao-luu-khoa-ky.sh --dien-tap` cho chủ dự án mở thử bằng khoá cất ngoài máy. Máy đã cài trước đây chạy lại `--cai-dat`.
- `SECURITY_BASELINE.md` 12.12: thêm khoá SSH cho máy khác kéo phải có chủ dự án đồng ý ngay trên máy cho kéo; agent không chạy `--dien-tap`.
- `cai-may.sh` báo locale làm tmux hiện sai chữ có dấu; `gh-ra-quet.sh` phân biệt mất mạng với hết đăng nhập (LM-124, LM-127).

## 13.172.0 - 27/12/2026

- **Cập nhật luật dữ liệu cá nhân** (HD-0265), đối chiếu bản ký số trên Công báo: thêm Nghị định 392/2026 (hiệu lực 15/11/2026). Kết quả hồ sơ đánh giá tác động trả trong 11 ngày làm việc, Công an cấp tỉnh cùng đánh giá.
- `LEGAL_COMPLIANCE.md`: mức phạt NĐ 330/2026 theo văn bản gốc. Hộ kinh doanh không được miễn hồ sơ chuyển dữ liệu xuyên biên giới. NĐ 363/2026 không áp cho dữ liệu cá nhân.
- Mẫu chính sách và quy trình yêu cầu dữ liệu: rút đồng ý, hạn chế, phản đối là 20 ngày khi cần bên thứ ba cùng ngừng. Website nào đã chép mẫu thì sửa theo.
- Mẫu phiếu website có dòng nộp sitemap (XD-0110).

## 13.171.0 - 27/12/2026

- **Đầu phiên nhắc lấy token từ kho** (LM-134, ADR-0058): `phase-context.py` in một dòng trạng thái nối kho ở mọi repo của hệ, `~` và `~/projects`; máy chưa nối thì nói rõ phải dừng và báo. Có hiệu lực ở mỗi máy sau khi chủ dự án áp lại bộ hook.
- `tsu-kv kiem`, `xac-minh` ghi kết quả gần nhất vào `~/.local/state/tsumind/kv-trang-thai.json` (không tên bó, không giá trị). Câu lỗi khi máy chưa nối kho chỉ đúng quy trình mỗi máy một token.
- `scripts/kv/lich-xac-minh.sh`: máy điều phối tự kiểm mọi token mỗi thứ Hai; có bó cần sửa, không vào được kho hoặc quá 8 ngày thì phiên điều phối được nhắc.
- `scripts/kv/dat-khoa-may.sh`: chủ dự án nối một máy vào kho bằng một lệnh, từ chối khi agent gọi (mẫu của máy LM, LM-135). `noleak-guard.py` chặn agent chạy script này, gồm các cách bọc lệnh thường gặp.
- `tsu-kv`: kho trả về rỗng là lỗi, không phải đạt. `xac-minh` có mã thoát 3 khi có bó cần sửa; mã 1 chỉ còn nghĩa là không kiểm được.
- `cai-kv.sh --kiem` so mã băm của tệp `bws` đã cài, không tin phiên bản nó tự khai.
- Mỗi máy: chạy lại `bash scripts/kv/cai-kv.sh`, vì `tsu-kv` cũ không ghi tệp trạng thái. Máy điều phối chạy thêm `bash scripts/kv/lich-xac-minh.sh cai`.

## 13.170.0 - 27/12/2026

- **Ngưỡng tự nén ngữ cảnh giảm từ 300K xuống 200K token** (chủ dự án): `AGENT_PROTOCOL.md` mục 4.3, mẫu cấu hình ở `scripts/agent-hooks/README.md`, mặc định của `statusline.py`.
- Status line báo `chưa đặt autoCompactWindow` khi máy thiếu khoá này; trước đây nó hiện ngưỡng mặc định như thể đã đặt.
- Mỗi máy: chủ dự án đặt `"autoCompactWindow": 200000` trong cấu hình Claude Code và áp lại bộ hook.

## 13.169.0 - 27/12/2026

- **Gửi bài học về phiên điều phối kể cả khi đã tự sửa xong** (LM-123, LM-134): `KNOWLEDGE_BASE.md` mục 7.1.
- Trước việc cần token chạy `tsu-kv kiem`; mã khác 0 thì dừng và báo (`AGENTS.md` mục 4).
- `scripts/kv/README.md`: tên access token theo từng máy như ADR-0052, khuôn sổ hạn, cách đặt khoá trên máy Linux gốc.

## 13.168.0 - 27/12/2026

- **Kênh phiếu chung cho ba máy** (ADR-0059, chủ dự án duyệt): `scripts/tsu-kenh.py` gửi, đọc, trả lời, nghe phiếu trên Issues của repo riêng tư; thay kênh DELL - LM ở ADR-0048 mục 2.2. `AGENT_PROTOCOL.md` mục 7.7.
- `tsu-kenh mo-coi` báo phiếu nằm trên nhánh đã đẩy mà không có PR, như ca HD-0282.
- Đầu phiên mở ở repo TsuMIND, `~` hoặc `~/projects` tự nhắc số phiếu chưa đọc (`phase-context.py`). Có hiệu lực ở mỗi máy sau khi chủ dự án áp lại bộ hook.
- `TSUMIND-DEV` đã dời 34 repo sang bố cục `~/projects/<owner>/<repo>` (ADR-0049).

## 13.167.1 - 27/12/2026

- ADR-0054 mục 4: chủ dự án duyệt thêm `token.actions.githubusercontent.com` cho website chính, để nhận token OIDC của GitHub Actions khi nâng bản kê (XD-0113).

## 13.167.0 - 27/12/2026

- Cổng 5u (HD-0271 phần A): app có kênh gửi dữ liệu người dùng tới máy chủ (`map_tiles`, `org_workspace`, `org_identity` trong `network-egress.json`) mà bảng hồ sơ Google Play trả lời "không thu thập dữ liệu", hoặc không trả lời, thì bị báo.
- Đầu phiên điều phối tự nhắc khi lượt canh DNS tại máy hỏng hoặc quá 8 ngày (`lich-do.py`, XD-0095, `SECURITY_BASELINE.md` mục 12.10). Có hiệu lực ở mỗi máy sau khi chủ dự án áp lại bộ hook.

## 13.166.0 - 26/12/2026

- `tsu-kv ghi` (HD-0286): `may-agent-ghi` tạo, cập nhật được bí mật ở project `tsumind-ghi`; không xoá, không thay giá trị token gốc, từ chối khoá ký. ADR-0007 mục 3 điểm 10, `SECURITY_BASELINE.md` 12.7.
- `tsu-kv xac-minh` kiểm được khoá Neon và Render.

## 13.165.0 - 26/12/2026

- **Agent tự bấm gửi duyệt cửa hàng** (chủ dự án, HD-0269): `STORE_SUBMISSION.md` mục 3.2. Vẫn hỏi khi chạm khoá ký, tiền, danh tính, điều khoản mới, xoá app, đổi chủ sở hữu, lần đầu công khai.
- **Kho mật khẩu của chủ dự án là Bitwarden** (ADR-0058 mục 5), thay KeePassXC. Khoá giải mã bản sao lưu và tệp `.age` để ở hai nơi khác nhau.
- Agent được cài và chạy sao lưu khoá ký; vẫn không mở khoá giải mã, không khôi phục (`SECURITY_BASELINE.md` mục 12.12 điểm 6).
- Bỏ `WINGET_TOKEN` cấp repo (LO-0053).

## 13.164.0 - 26/12/2026

- `scripts/sao-luu/sao-luu-khoa-ky.sh` (KN-0079, từ tsumind-game-kit): sao lưu mã hoá `~/.config/tsumind` của từng máy bằng `age`, tự chạy mỗi giờ. Chủ dự án cài một lần, agent chỉ xem trạng thái.

## 13.163.0 - 26/12/2026

- **Agent chỉ dùng token lấy từ kho Bitwarden** ([ADR-0058](docs/adr/0058-agent-chi-dung-token-tu-kho.md), phiếu HD-0286): `SECURITY_BASELINE.md` mục 12.6, 12.7. Ngoại lệ là danh sách đóng.
- `tsu-kv xac-minh`: hỏi nền tảng xem token của từng bó còn sống, so hạn thật với ghi chú và sổ hạn, không in giá trị. `tsu-kv chay --tep`: tệp tạm trên tmpfs, tự xoá; `noleak-guard.py` chặn lệnh đọc hoặc chép tệp đó.
- Cổng 5v `check-doc-tep-bi-mat.py`: script đọc thẳng tệp token. LƯU Ý tới hết 28/02/2027, chặn từ 01/03/2027.
- **Sao lưu** (KN-0079, KN-0082): `SECURITY_BASELINE.md` mục 12.12 điểm 5 tới 8, `MACHINE_REBUILD.md` mục 6. Lấy cả thư mục nhà trừ danh sách loại trừ; máy nào tạo khoá thì máy đó phải có bản mã hoá ở nơi khác.
- `STORE_SUBMISSION.md`: một tên thư mục cho mỗi hồ sơ Edge; việc của tài khoản agent thì điền và lưu nháp không hỏi từng lần.

## 13.162.0 - 26/12/2026

- **Hai tài khoản trong phiên nộp cửa hàng** (chủ dự án 26/12/2026): agent tự mở hai hồ sơ Edge riêng, chủ dự án đăng nhập tài khoản chủ sở hữu và tài khoản agent, agent tự chọn tài khoản
  theo loại việc. Tài khoản chủ sở hữu chỉ dùng để tạo app, cấp quyền, khoá ký và phát hành công khai; hồ sơ của nó xoá ngay sau phiên. `STORE_SUBMISSION.md` mục 2.1, `SECURITY_BASELINE.md` mục 12.14.

## 13.161.2 - 26/12/2026

- `DISTRIBUTION_TRUST.md` mục 1.3: app mới trên Google Play có ba khoá ký, phải khai đủ ở phần tự kiểm chữ ký và `assetlinks.json` (gặp ở app-la-ban #166).

## 13.161.1 - 26/12/2026

- `EMAIL.md` mục 3.1, `templates/email/gmail-filters.xml`: bỏ `support@tsumind.com` và `hello@tsumind.com`, hai địa chỉ đã gỡ ở Cloudflare (phiếu XD-0091 của tsumind-infra).

## 13.161.0 - 26/12/2026

- **ADR-0057: ngoại lệ ô bản đồ từ máy chủ riêng của hệ** (chủ dự án duyệt 26/12/2026): La bàn được tải ô bản đồ từ `compass-map.tsumind.com`. Máy chủ chỉ phát bản đồ và không lưu nhật ký
  yêu cầu; trang quyền riêng tư phải nói rõ máy chủ thấy địa chỉ IP và vùng đang xem. Sản phẩm khác vẫn bị cấm.
- `check-network-egress.sh`: khối `map_tiles` trong `network-egress.json`, duyệt theo bảng mục 4 ADR-0057; thêm 23 ca test.

## 13.160.1 - 25/12/2026

- `gh-ra-quet.sh`: thiếu `tsuguard` không còn là vi phạm khi Release của nó không có bản cho hệ điều hành đang chạy (hiện chỉ có bản Windows, phiếu XD-0082). Có công cụ mà
  hỏng, hoặc không đọc được danh sách tệp, vẫn là vi phạm. Thêm bảy ca test.
- `CERTIFICATION.md` mục 4: cách điền hồ sơ OpenSSF ở máy không có bộ công cụ, kèm hai lỗi đã đo.
- `DESIGN_SYSTEM.md` mục 1.2.4: ghi nhận nền thiên hà chuyển động của `tsumind.com` là ngoại lệ duy nhất của quy tắc hoạ tiết tĩnh.

## 13.160.0 - 25/12/2026

- **Cần chủ dự án duyệt hay thao tác thì gửi liên kết** (chủ dự án yêu cầu): `AGENT_PROTOCOL.md` mục 6.8, `AGENTS.md` mục 2. Mọi agent gửi ngay liên kết mở thẳng tới chỗ bấm, kèm tài
  khoản đăng nhập, tên nút và việc làm tiếp. Địa chỉ phải kiểm trước khi gửi, không chứa bí mật; không có trang để mở thì gửi lệnh để chép.

## 13.159.3 - 25/12/2026

- `AGENT_PROTOCOL.md`: Dependabot không phản hồi `@dependabot recreate` quá 30 phút thì mở PR riêng mang nguyên bản vá, không tạo lại tệp khoá bằng `npm install`
  (gặp ở tsucwico #227, #228, thay bằng #234).

## 13.159.2 - 25/12/2026

- `AGENT_PROTOCOL.md`: PR Dependabot chậm `main` thì bình luận `@dependabot recreate`, không dùng `gh pr update-branch`. Commit gộp do máy tạo làm `duyet-pr.py` từ chối
  đúng luật (gặp ở tsucwico #227, #228).

## 13.159.1 - 25/12/2026

- `check-naming.sh` bỏ qua tệp `.standards-ma-goi-bo-qua` ở gốc repo: tệp này buộc nêu tên cũ và đã có `check-ma-goi.py` soát (HD-0217). Repo con gỡ dòng miễn trừ tương ứng
  khỏi `allowlist-legacy.txt` ở lần đồng bộ kế.

## 13.159.0 - 25/12/2026

- **Làm liên tục, không chờ ngày tự đặt** (phiếu HD-0281, chủ dự án đồng ý): `AGENT_PROTOCOL.md` mục 4.5. Ngày trong kế hoạch là hạn chót; đủ điều kiện thì làm ngay. Chỉ chờ
  khi chủ dự án hoặc quy ước ấn định ngày, đã hứa công khai, có hạn thật, chờ bên ngoài, hoặc cần theo dõi trước khi xoá dữ liệu. Dòng hẹn ngày phải ghi điều kiện và lý do.
- **Không còn dừng chờ `/clear` sau mỗi Phase** hay khi ngữ cảnh đầy: chốt tiến độ vào tệp rồi làm tiếp (mục 4.2, 4.3.1). Cổng kiểm, duyệt, rào chắn giữ nguyên.

## 13.158.0 - 25/12/2026

- **`ruleset-mau.py` bắt quyền vượt CI**: ruleset chỉ có check bắt buộc mà còn `bypass_actors` nay bị báo lệch, trước đây báo "khớp mẫu". Token thiếu quyền đọc danh sách người vượt thì báo lỗi.
- **`gh-ra-quet.sh --sau` chạy được trong worktree**: trước đây bỏ qua vì `.git` của worktree là tệp. Worktree hỏng liên kết hoặc thư mục không phải git thì `--cong` báo vi phạm, không báo sạch.

## 13.157.0 - 25/12/2026

- **Liên kết đăng nhập không tự mở trình duyệt** (phiếu HD-0270): `scripts/mo-trinh-duyet` làm `BROWSER` trong WSL, chỉ hiện và chép liên kết. `MACHINE_REBUILD.md` mục 20.1.
- **`ci-cho.sh` không báo XANH khi còn việc** (phiếu LO-0071): check không bắt buộc bị đỏ (CodeQL có cảnh báo mới) hoặc còn luồng bình luận mở thì in "CÒN VIỆC", nêu rõ là gì.
- **Kinh nghiệm xoay khoá và gọi Windows từ WSL** (phiếu KN-0078): `scripts/kv/README.md`, `SECURITY_BASELINE.md` mục 12.3 điểm 5-6, `MACHINE_REBUILD.md` mục 9.

## 13.156.0 - 25/12/2026

- **Ruleset thẻ `v*`** (phiếu HD-0277, chủ dự án đồng ý): ADR-0050 mục 2.1.1, mọi repo Public phải có hai ruleset thẻ trước thẻ phát hành đầu tiên. Agent tự tạo bằng
  `cau-hinh-phat-hanh.py --ghi --chi-the`. `gh-ra-quet.sh --cong` báo vi phạm khi thiếu.
- **Trình duyệt của agent** (phiếu HD-0271 phần B, chủ dự án đồng ý): `SECURITY_BASELINE.md` mục 12.14 cho giữ đăng nhập giữa các lần dùng khi là tài khoản riêng của
  agent, quyền hẹp, có hạn. Thiếu điều kiện thì vẫn đăng xuất và xoá hồ sơ sau mỗi lần nộp.

## 13.155.0 - 25/12/2026

- **Điều kiện được gửi lên cửa hàng** (phiếu HD-0271 phần A): `STORE_SUBMISSION.md` mục 3.1, bảy điều bắt buộc cho mọi kênh và cả bản cập nhật.
- **Cổng 5u** `check-store-declarations.py`: hồ sơ Google Play phải khai đúng tên gói và mọi quyền trong mã, đúng giới hạn ký tự. Thêm `--truoc-khi-gui` để kiểm ô trống,
  ngày đối chiếu chính sách, trang quyền riêng tư. LƯU Ý tới hết 31/01/2027, TRƯỢT từ 01/02/2027.
- `CERTIFICATION.md`: chỉ bộ công cụ OpenSSF còn dùng Chromium của Playwright, các biểu mẫu khác theo một cách mở.

## 13.154.0 - 25/12/2026

- **Mã phiếu không trùng giữa các máy** (phiếu XD-0100): `tsu-phieu` cho mỗi máy một dãy số riêng theo nhãn `tsumind.may`. Mã `PRJ-NNNN` cấp bằng
  lệnh mới `tsu-phieu prj` theo cùng luật. ADR-0017 mục 2.1, `PROJECTS_LAYOUT.md` mục 4.
- **Hồ sơ cửa hàng** (phiếu HD-0269): `STORE_SUBMISSION.md` thêm thứ tự chuẩn bị trước phiên điền Play Console, ô khai ảnh do AI tạo trả lời theo nguồn
  gốc thật của ảnh, agent tự mở trình duyệt để chủ dự án đăng nhập.
- **Máy `dell`, `lm`**: kéo bản này và cài lại `tsu-phieu` trước khi cấp mã phiếu tiếp theo.

## 13.153.0 - 25/12/2026

- `APP_INTEGRITY.md` 2.18.0 mục 2.2.1: app bị khoá chờ cập nhật phải dừng cả việc chạy ngoài lớp phủ (liên kết sâu, tự nhập, micro, loa, cổng mạng nội bộ), có test. Gặp thật ở Quly Thu Chi và Sound Db.
- `APP_INTEGRITY.md` 2.1: `latest_pre` theo nền tảng được xét trước, nền tảng `paused` bỏ qua `latest_pre`.
- `check-install-update.sh` thêm cờ `--phat-hanh` cho workflow xuất bản bằng cách chạy tay: trước đây luật J chỉ chặn khi chạy theo thẻ.
- `check-standards.sh` và `nang-ban-ke.py` in được tiếng Việt trên máy Windows (cp1252).

## 13.152.0 - 25/12/2026

- `check-install-update.sh` luật J (`APP_INTEGRITY.md` 2.17.0): app chưa có test "bản cũ thấy yêu cầu cập nhật" thì cổng nhắc ở PR và chặn khi chạy theo thẻ phát hành.
- Năm cổng chạy bằng `python3 -I` nay truyền `-X utf8`: trên máy Windows (cp1252) cổng cài đặt vỡ khi in tiếng Việt, làm hỏng mọi lượt phát hành chạy cổng ở `windows-latest` (gặp thật ở `tsucontact`).
- HD-0253: cập nhật bảng tiến độ theo lượt chạy thật.

## 13.151.0 - 25/12/2026

- `APP_INTEGRITY.md` 2.16.0 (HD-0261): có bản mới là khoá, cấm "Để sau" kể cả khi bản đang dùng chưa dưới mức tối thiểu; modal "Phiên bản không chính thức" khoá như modal cập nhật.
- `check-install-update.sh` luật I: `update_gate.no_skip_test` phải trỏ đúng ca test không có nút bỏ qua. LƯU Ý tới hết 28/02/2027, sau đó chặn phát hành.
- [ADR-0056](docs/adr/0056-chan-dung-khi-bi-can-thiep.md) (đề xuất, chờ chủ dự án): chặn dùng khi app bị can thiệp. Android không cho app đọc trạng thái chế độ nhà phát triển.

## 13.150.1 - 25/12/2026

- ADR-0011 mục 2.8: khoá deploy của bot ở riêng `scoop-bucket` được đẩy thẳng `main`. `ruleset-mau.py` giữ bypass này khi repo có đúng một khoá ghi được của bot, mọi bypass khác vẫn bị gỡ.

## 13.150.0 - 25/12/2026

- [ADR-0055](docs/adr/0055-mot-repo-mot-may-co-phien-ghi.md): mỗi repo một lúc chỉ một máy có phiên ghi; máy khác chỉ đọc hoặc gửi phiếu (HD-0263).
- `kiem-mot-may.py`: đầu phiên báo bản cũ hơn GitHub, commit riêng trên `main`, tệp chưa commit trùng, máy khác đang làm. Chạy `ap-mau-quyen.py --ghi` trên từng máy để hook dùng được.
- `tsu-phieu` tự `fetch` trước khi cấp mã, mất mạng thì cấp mã tạm; nhắc đẩy phiếu ngay.
- `MACHINE_REBUILD.md` mục 20 và `scripts/trinh-duyet-may.ps1`: cấu hình trình duyệt theo tài khoản khi dựng máy, quy tắc biểu tượng (HD-0260, HD-0262).
- `DISK_AND_WSL_SAFETY.md` mục 8: quy trình rà và gỡ phần mềm Windows (KN-0075).
- `SECURITY_BASELINE.md` mục 12.14: không mở hồ sơ Edge/Chrome có đăng nhập thật bằng `--user-data-dir` (KN-0076).

## 13.149.0 - 24/12/2026

- [ADR-0054](docs/adr/0054-duong-mang-website-chinh-hub-web.md): `network-egress.json` có loại `hub-web` cho website chính, duyệt từng máy chủ; báo động ra Telegram phải có kiểm thử lọc dữ liệu cá nhân (XD-0094).

## 13.148.1 - 24/12/2026

- Gỡ số liệu từng repo ngoài hệ sinh thái khỏi phiếu GH1, cập nhật STATE.

## 13.148.0 - 24/12/2026

- [ADR-0053](docs/adr/0053-loc-ip-cho-token-dung-tren-may.md): token dùng trên máy phải lọc IP khi nền tảng hỗ trợ; IP thật chỉ nằm trong kho; theo dõi 7 ngày trước khi bật.
- Thêm `scripts/theo-doi-ip.py`: ghi IP mỗi giờ trên máy, kiểm danh sách trong kho, không in IP cho agent.

## 13.147.0 - 24/12/2026

- [ADR-0052](docs/adr/0052-ba-may-agent-cung-quyen.md): TSUMIND-DEV, laptop DELL, laptop LM có quyền như nhau cho agent, mỗi máy access token riêng (chủ dự án quyết định).

## 13.146.1 - 24/12/2026

- `nap-cloudflare-website.sh` kiểm Account API token, đúng loại `API_ACCESS.md` mục 5 yêu cầu; bản trước chỉ nhận token người dùng.

## 13.146.0 - 24/12/2026

- `scripts/nap-cloudflare-website.sh`: chủ dự án chạy một lệnh để nạp token Cloudflare cho các repo deploy website qua CI; kiểm hạn, tài khoản và Environment trước khi ghi. Test:
  `scripts/test-nap-cloudflare-website.sh`.
- ADR-0011 mục 2.7: `tsu2015` được giữ 0 người duyệt (XD-0092); `ruleset-mau.py` không tự nâng repo này. Mọi rào khác giữ nguyên.

## 13.145.2 - 24/12/2026

- `projects-move.py`: hoàn tác gặp lỗi thì nêu từng bước còn thiếu thay vì in traceback, và chạy lại được để làm nốt.
- `cau-hinh-phat-hanh.py`: Environment tên `design-...` không còn bị coi là nơi ký; secret tên `CODESIGN_...` nay được nhận là khoá ký. `dat-versions-env.sh`: báo rõ cách chạy khi máy không có nhãn `tsumind-dev`.
- `LANGUAGE_SELECTION.md` mục 7.1: các lỗi đã gặp khi nâng lên Flutter 3.50.

## 13.145.1 - 24/12/2026

- `sync-standards.sh` không còn thoát mã 1 sau khi đồng bộ xong ở repo có `package.json` nhưng không có script token; bỏ tên cũ trong chú thích để cổng tên của
  repo con đạt. Test: `scripts/test-sync-ma-thoat.sh`.

## 13.145.0 - 24/12/2026

- `scripts/viec-trung.py` (Phase UB1, ADR-0048 mục 2.1 điểm 12): trước khi nhận việc, báo PR đang mở nào chạm cùng vùng tệp. Không dựng bảng điều phối riêng.
- `STORE_SUBMISSION.md` mục 4.1.1: câu trả lời chung cho phần an toàn dữ liệu của Google Play về việc tải bản kê phiên bản (DP-0010).
- Hook `phase-context.py` in được khối nhắc khi đầu ra bị ép ASCII.

## 13.144.0 - 24/12/2026

- **Bảng lưu ý đầu phiên** (Phase UB2, KN-0067): `scripts/luu-y.py` in, kiểm và tìm; hook `phase-context.py` chèn bảng tối đa 6 dòng thay cho việc đọc cả `logs/STATE.md`.
  Chưa có bảng thì hook chạy như cũ. Lịch sử của repo này chuyển nguyên văn sang `logs/STATE_LUU_TRU.md`. Mỗi máy: chủ dự án chạy lại lệnh áp mẫu một lần.
- `check-products.mjs` chặn trường lạ trong `tokens/products/<id>.json` (gõ nhầm tên trường từng nhận giao diện chung mà không báo).

## 13.143.0 - 24/12/2026

- **Website các sản phẩm được dùng chung một giao diện** (chủ dự án, ADR-0051, thay ADR-0033 mục 2 điểm 2). Bỏ luật và cổng cấm trùng bố cục. Giao diện chung ở
  `tokens/web-default.json`; `layout`, `shape`, `motif`, `fontDisplay`, `fontMono` trong `tokens/products/<id>.json` thành tuỳ chọn, khai khi muốn khác.
- Giữ cổng WCAG, cách màu `danger`, logo, tên sản phẩm. Website đang chạy không đổi: `tokens/products.css` y nguyên.

## 13.142.1 - 24/12/2026

- Hệ đã có tài khoản Microsoft Partner Center chung (KN-0074): `STORE_SUBMISSION.md` mục 1.1 ghi giá trị gói MSIX dùng chung và khuôn `Identity Name` đúng; `DISTRIBUTION_TRUST.md`,
  `CERTIFICATION.md` sửa trạng thái.

## 13.142.0 - 24/12/2026

- `scripts/quet-osv.py` và test (KN-0067, Phase UB3): đọc mọi tệp khoá npm, Cargo, pub, NuGet, pip của repo, xuất SBOM CycloneDX, đối chiếu lỗ hổng và gói độc hại ở OSV. Không cài gì,
  chỉ gửi tên và phiên bản gói công khai. Miễn trừ phải có hạn và lý do; không hỏi được OSV thì báo mã riêng, không coi là sạch.
- `SECURITY_BASELINE.md` v3.38.0 mục 4.3. CI của bộ quy ước chạy ở mức cảnh báo.

## 13.141.0 - 24/12/2026

- ADR-0022 mục 2.2.1 (chủ dự án duyệt): **Environment ký chỉ `nguyentrangtinhsu` duyệt, bằng tay**. `duyet-moi-truong.py` luôn từ chối Environment ký; mẫu quyền sửa theo. Deploy không đặt người duyệt vẫn tự động.
  Mỗi máy: chủ dự án chạy lại lệnh áp mẫu một lần.
- `cau-hinh-phat-hanh.py --kiem` rà người duyệt ở mọi Environment; nơi ký (nhận theo tên hoặc tên secret) phải có người duyệt, giới hạn nhánh/thẻ, tắt quyền quản trị bỏ qua. Nhận nhánh `main` ngoài thẻ `v*`.

## 13.140.0 - 24/12/2026

- Nhắc tạo lại token chỉ ở phiên điều phối, từ 3 ngày trước hạn, mỗi ngày một lần kể cả khi phiên mở qua đêm; quá hạn vẫn nhắc tới khi thay (chủ dự án 24/12/2026, HD-0247, HD-0257).
  Hook mới `nhac-han.py` (`UserPromptSubmit`); `phase-context.py` thôi nhắc hạn ở mọi repo; mất sổ hạn thì báo thay vì im lặng.
- `so-han.py`: mốc 14 ngày thành 3, luôn tính từ ngày hết hạn; bỏ nhắc token không có hạn; lịch `.ics` theo cùng mốc.
- `AGENT_PROTOCOL.md` v2.54.0 mục 7.5, `SECURITY_BASELINE.md` v3.37.0 12.6, `API_ACCESS.md` v1.1.1, ADR-0031, `AGENTS.md`. Mỗi máy: chủ dự án chạy lại lệnh áp mẫu một lần.

## 13.139.0 - 24/12/2026

- ADR-0050 (phiếu HD-0256, chủ dự án duyệt): `scripts/cau-hinh-phat-hanh.py` rà ruleset thẻ, Environment ký và tên secret; `--ghi` chỉ tạo mới hoặc siết. `MUST` chạy trước khi báo sẵn sàng phát hành.
- `scripts/tao-khoa-cap-nhat.sh`: chủ dự án tạo khoá ký gói cập nhật bằng một dòng lệnh điền sẵn; từ chối khi agent chạy hoặc khi đã có khoá.
- Máy chính gọi là laptop DELL, phiếu mang tiền tố `DELL-` từ số 075 (LM-117, ADR-0048 mục 2.2); `SAOLUU_PC.md` đổi thành `SAOLUU_DELL.md`.

## 13.138.0 - 24/12/2026

- Công cụ áp mẫu quyền gỡ quy tắc `ask` còn sót cho lệnh gộp của công cụ duyệt PR (mẫu đã cho phép). `ask` thắng `allow` nên máy còn quy tắc này vẫn bắt chủ dự án bấm Yes cho mỗi lượt gộp.
  Quy tắc `ask` khác thêm tay, kể cả cho công cụ duyệt Environment, và mọi `deny` giữ nguyên (HD-0255, `SECURITY_BASELINE.md` 12.9). Mỗi máy: chủ dự án chạy lại lệnh áp mẫu một lần.

## 13.137.1 - 24/12/2026

- `scripts/nang-phien-ban.py`: dừng khi thẻ mới nhất nằm ở nhánh khác, khi tệp đang ghi bản thử `-beta.N`, `-rc.N`, hoặc khi khai nhầm CHANGELOG; ghi hỏng giữa chừng thì trả lại nội dung cũ; báo số build
  không theo ngày; không sửa nhầm chuỗi băm; giữ CRLF. Tệp SemVer có thêm dạng hiển thị bốn chữ số thì sửa cả hai.
- `nang-phien-ban.py` nâng cả dạng dấu phẩy trong tệp `.rc`, cảnh báo `versionCode` không theo ngày. `thu-muc-tam.py --cai` không sửa `~/.bashrc` khi không đo được giá trị thật.
- `test-ap-mau-quyen.py` dùng thư mục tạm riêng: hết trượt chập chờn khi hai lượt cổng kiểm chạy cùng lúc.

## 13.137.0 - 24/12/2026

- `scripts/thu-muc-tam.py` và test (phiếu KN-0073 từ ubnd): kiểm máy đã cấu hình thư mục tạm chưa, cài một lần cho máy mới, liệt kê dung lượng theo phiên. Không xoá gì. `don-ban-build.sh --kiem` gọi luôn.
- `DISK_AND_WSL_SAFETY.md` v1.12.0: đóng Phase `MUST` xoá phần lớn trong scratchpad của mình và tắt dịch vụ thử; `/tmp` là ổ RAM hay ổ đĩa thì phải đo. `MACHINE_REBUILD.md` mục 18 thêm bước cài.
- Đóng phiếu XD-0090.

## 13.136.0 - 24/12/2026

- `scripts/kiem-deploy.py` và test (KN-0067, Phase UB4): sau khi deploy website tĩnh, so mọi tệp đang chạy với bản vừa dựng, kèm dấu `version.json`. Bản cũ còn phục vụ với mã 200 thì báo đỏ. Đồng bộ xuống repo con.
- `TESTING_QUALITY.md` v2.10.0 mục 6.2: cách dùng, và cảnh báo khi Cloudflare che địa chỉ email trên trang.

## 13.135.0 - 24/12/2026

- `APP_INTEGRITY.md` v2.15.0 mục 2.7.2 (phiếu KN-0072): Android 13 cũng chặn app tự mở lại sau cập nhật, nên đường dự phòng bằng thông báo là bắt buộc. App `MUST` xin quyền thông báo ngay trước khi cài,
  từ chối thì vẫn cài. Ca thử thật thêm một lượt chưa cấp quyền thông báo.
- Mục 2.7 cùng tài liệu và `PRODUCT_POLICY.md` mục 3.8 sửa cho khớp: đường dự phòng `MUST` ở mọi phiên bản Android. `EMAIL.md` ghi rõ `support@`, `hello@` còn nhận thư tới khi gỡ xong.
- Đóng phiếu KN-0072 và XD-0044 (điểm cuối của XD-0044 đã có trong mục 2.1.3).

## 13.134.0 - 24/12/2026

MINOR: nâng phiên bản bằng script (HD-0252).

- `scripts/nang-phien-ban.py`: tính `YY.M.DDNN` kế từ thẻ, sửa số bản ở mọi tệp khai trong `version_files`, chuyển mục `[Chưa phát hành]` của CHANGELOG. Không commit, không gắn thẻ.
- `VERSIONING.md` v3.4.0 mục 2.8: cách dùng, và lý do không dùng workflow tự mở PR.

## 13.133.0 - 24/12/2026

MINOR: chốt địa chỉ email công bố, theo lời chủ dự án do phiên website chính `tsumind` chuyển ngày 24/12/2026.

- `EMAIL.md` v1.3.0 mục 3.1, ADR-0043: `contact@tsumind.com` là địa chỉ liên hệ chính, không tạo `info@`. Chỉ công bố `contact@`, `security@`, `privacy@`.
- Bỏ `support@`, `hello@` khỏi danh mục. Bộ lọc Gmail mẫu giữ hai địa chỉ này tới khi `tsumind-infra` gỡ route, để thư đang tới vẫn được gắn nhãn.

## 13.132.1 - 24/12/2026

PATCH: cổng 5s `check-ung-ho.py` không còn bắt nhầm bản sao cổng kiểm `scripts/check-standards.sh` ở repo con.

- Trước bản này, mọi repo con đã đồng bộ sẽ TRƯỢT từ 01/02/2027 dù không có nội dung ủng hộ. Chỉ bỏ qua đúng tệp này, khi trùng từng byte với bản trong `.standards/`.

## 13.132.0 - 24/12/2026

MINOR: làm việc trên nhiều máy, bố cục `~/projects/<owner>/<repo>`, sao lưu một lần mỗi ngày (chủ dự án chốt 23 và 24/12/2026).

- **ADR-0049** thay ADR-0010 mục 3.1-3.4: mọi máy dùng `~/projects/<owner>/<repo>` trùng tên GitHub. `PROJECTS_LAYOUT.md` v2.0.0 mục 7 quy định tạo, đổi tên, dời, xoá dự án; `PROJECTS_MIGRATION.md` v2.0.0.
- `scripts/projects-move.py`: chạy thử mặc định, dời từng repo kèm worktree và bộ nhớ Claude Code, tự hoàn tác khi lỗi. `projects-inventory.sh` so đường dẫn với remote. Cổng 5t mức `LƯU Ý`, bỏ qua trong CI.
- `.tsu/project.json` khuôn `"v": 2`: bỏ `org`, `slug`.
- **ADR-0048**: tiền tố nhánh và khoá ký theo máy, PR nháp làm khoá mềm, kênh phiếu máy chính - LM, deploy production chỉ qua CI (chuyển từng repo, `HD-0253`), người duyệt trên từng máy (`HD-0255`).
- ADR-0040, `AGENT_PROTOCOL.md` v2.53.0 mục 7.4: sao lưu một lượt lúc 21:00, trượt thì thử lại tới 21:45; chỉ phiên điều phối nhắc, tối đa một lần mỗi ngày.

## 13.131.0 - 24/12/2026

MINOR: trần trễ phát hành (HD-0252, chủ dự án yêu cầu 23/12/2026).

- `VERSIONING.md` v3.3.0 mục 2.7: thay đổi người dùng thấy tới Release trong 7 ngày, bản vá bảo mật trong 24 giờ. Đóng băng có lý do và hạn bằng `release_freeze`.
- `check-do-tre-phat-hanh.py` đo so với Release mới nhất; `gh-ra-quet.sh --cong` tính quá trần là vi phạm. Không chặn gộp PR.
- Đo 23/12/2026: `tsucwico`, `lotus-share`, `tsuswico`, `sound-db`, `tsutramon`, `app-la-ban`, `qulythuchi` đang quá trần. Mẫu workflow tự mở PR nâng phiên bản làm ở bản sau.

## 13.130.0 - 24/12/2026

MINOR: `trang-thai-sao-luu.sh` phân biệt máy không sao lưu sang laptop LM.

- Chủ dự án ghi `<tên máy>: <lý do>` vào tệp `khong-ap-dung` trong thư mục trạng thái thì script báo `KHÔNG ÁP DỤNG`, mã 0, thay vì KHẨN ở mọi phiên. Agent `MUST NOT` tự tạo tệp này.
- Dấu bị bỏ qua khi tên máy không khớp, lý do quá ngắn, hoặc máy có bất kỳ dấu vết sao lưu nào (kể cả tệp mốc rỗng), nên không tắt được cảnh báo của máy đang sao lưu thật.
- `AGENT_PROTOCOL.md` v2.52.0 mục 7.4 điểm 3.

## 13.129.0 - 24/12/2026

MINOR: mức chuẩn Node 26.15.1 (ADR-0041).

- `docs/toolchains.json`: Node chuẩn 26.15.1, N-1 26.15.0, hạn chót 23/01/2027. Mẫu workflow và CI của repo này đổi theo.
- Mức tối thiểu bảo mật của Node là 26.15.0: bản đó vá bốn lỗ hổng mức High. Repo ghim chính xác bản thấp hơn thì cổng 5p TRƯỢT ngay; ghim trôi (`22`, `24`) vẫn là LƯU Ý
  tới hạn chót nhưng nên đổi sớm.
- `ci-cho.sh` (LO-0066): `startup_failure` và `stale` không tính xanh; workflow hỏng trước khi sinh job (kể cả `failure` với 0 job) tính là đỏ; check bắt buộc của ứng dụng ngoài bị đỏ thì báo ĐỎ; PR đã gộp hoặc
  đóng trong lúc chờ thì dừng với mã 6; check kẹt `in_progress` dù đã có kết luận thì in lệnh chạy lại. Không đọc được ruleset vì thiếu quyền thì in LƯU Ý.
- ADR-0043: trường tác giả giữ `contact@tsumind.com` kể cả khi `info@` hoạt động; làm rõ lý do giữ trang hồ sơ tác giả.

## 13.128.0 - 23/12/2026

MINOR: không donate, ủng hộ, đồng hành trong sản phẩm (HD-0251, ADR-0047, chủ dự án yêu cầu 23/12/2026).

- ADR-0047 bãi bỏ ADR-0038 và phần "Ủng hộ" của ADR-0030. `PRODUCT_POLICY.md` v8.0.0 mục 3.7; mục 3.10 điểm 1a cấm cả chữ giới thiệu GitHub trên website, app.
- Cổng 5s `check-ung-ho.py`: LƯU Ý tới hết 31/01/2027, TRƯỢT từ 01/02/2027. Repo con gỡ nút, modal, chuỗi, `FUNDING.yml` ở bản phát hành kế.
- Mẫu `UNG_HO_VA_MO_NGOAI_APP.md` đổi tên thành `MO_NGOAI_APP.md`, chỉ còn modal xác nhận mở ra ngoài app. Mẫu bản quyền vẫn bảo vệ `FUNDING.yml` để không ai thêm lại kênh nhận tiền.

## 13.127.0 - 23/12/2026

MINOR: lệnh cài chuẩn qua `tsumind.com`, cổng chặn chủ GitHub `tsumind/`, bỏ nhãn `tsumind-tsudev` (HD-0249).

- `PACKAGING.md` mục 8: `irm https://tsumind.com/win/<gói> | iex`, `curl -fsSL https://tsumind.com/linux/<gói> | sh`. Repo con được đổi lệnh từ bản này.
- Cổng 5r trong `check-standards.sh`: `MUST NOT` dùng `github.com/tsumind/`, tap `tsumind/tap`, `uses: tsumind/`; vi phạm là TRƯỢT (`check-chu-github-la.py`).
- Lệnh, script và mẫu quyền dùng nhãn `gh` `tsumind-dev`. Máy phải `gh auth login` bằng tên mới trước khi dùng `ci-cho.sh`, `dat-versions-env.sh` bản này.

## 13.126.2 - 23/12/2026

PATCH: tài khoản `agent` đổi tên từ `tsumind-tsudev` thành `tsumind-dev` (HD-0249, chủ dự án đổi 23/12/2026, ID không đổi).

- `tai-khoan-may.tsv` mẫu: login mới, nhãn `gh` giữ nguyên. Máy khác phải cài lại công cụ duyệt (từ `v13.126.1`) rồi sửa danh sách.
- `tsumind-tsudev` vào nhóm tên bất khả xâm phạm.

## 13.126.1 - 23/12/2026

PATCH: chốt 8 repo Private, công cụ duyệt không chép cứng tên tài khoản (HD-0249 mục 2.1).

- ADR-0046 mục 2.4: `tsu2015` và 7 repo `TsuGameLabs/*` giữ Private (chủ dự án chốt), kèm lớp bù bắt buộc.
- `duyet-pr.py`, `duyet-moi-truong.py` đọc tài khoản `agent` từ `tai-khoan-may.tsv`, tách login và nhãn `gh`, đối chiếu ID tài khoản thật
  trước mọi thao tác. Danh sách `MUST` có đúng một dòng `agent`: không thêm tên mới trước khi sở hữu, không giữ tên cũ sau khi đổi.
- Hai cổng liên kết GitHub nhận thêm chủ `tsumind-dev`.

## 13.126.0 - 23/12/2026

MINOR: hạn chế tối đa tiếp cận mã nguồn (ADR-0046, HD-0248, chủ dự án yêu cầu trực tiếp).

- Bỏ ngoại lệ GitHub Sponsors; lệnh cài Scoop, Homebrew đi qua `tsumind.com/git` sau khi website chính báo đã thử trên Windows.
- `quet-lien-ket-web.py`: quét website đang chạy, vì cổng tĩnh không thấy URL lấy từ dữ liệu. Cổng tĩnh TRƯỢT từ 01/02/2027 (trước là 01/03/2027).
- Mã TsuMIND viết ở repo Public chuyển sang `AGPL-3.0-only`. Repo này đổi từ bản này; bản trước vẫn theo MIT.
- Bản sao `.standards/` mang theo `LICENSE` và `NOTICE`.
- Đính chính ADR-0006: repo Private không được dùng CodeQL (giấy phép), thay bằng Semgrep CE.

## 13.125.0 - 23/12/2026

MINOR: dòng bản quyền và trường tác giả chỉ ghi `TsuMIND` (HD-0246, chủ dự án xác nhận 23/12/2026).

- ADR-0043 mục 2: `Copyright (c) <năm> TsuMIND`; trường tác giả `TsuMIND <contact@tsumind.com>`. Hết tạm dừng. `LICENSE` của repo này đổi theo.
- Giữ nguyên: dòng gốc của repo fork, repo của UBND, thông tin chủ sở hữu ở trang pháp lý.
- `check-url-terms.py`: miễn trừ theo khoá so đúng tên trước khi so mẫu, chặn DOCTYPE ở mọi bảng mã, đọc cả `<data type="System.String">`.

## 13.124.0 - 23/12/2026

MINOR: đường dẫn URL và thuật ngữ giao diện (ADR-0045, HD-0019), ngoại lệ bản quyền cho repo UBND.

- `docs/URL_AND_UI_TERMS.md`: website sản phẩm dùng đường dẫn tiếng Anh theo một bảng chung, đường dẫn cũ chuyển 301 vĩnh viễn. `https://tsumind.com/ung-ho` giữ nguyên.
- `templates/ui-terms.vi.json` và cổng `check-url-terms.py`. Repo tự bật cổng trong CI sau khi đổi xong theo phiếu HD-0245.
- ADR-0043 mục 3: repo của UBND giữ `Copyright (c) <năm> UBND xã Núi Cấm` (chủ dự án chốt 23/12/2026).
- ADR-0043 mục 2: tạm dừng áp dụng dòng bản quyền và trường tác giả ở repo TsuMIND, chờ chốt phiếu HD-0246.
- ADR-0012: ủy quyền chung cho agent nộp hồ sơ OpenSSF ở mọi repo Public; agent kiểm hồ sơ trước khi mở Phase (HD-0014).
- ADR-0025 giữ nguyên năm điều kiện (KN-0030 đề xuất 15 không nhận).

## 13.123.0 - 23/12/2026

MINOR: ngoại lệ "hệ thống làm việc nhóm của tổ chức" (ADR-0044, phiếu XD-0088).

- App có tên ở mục 4 ADR-0044 (hiện chỉ `tsutmylink`) được có tài khoản do tổ chức cấp và máy chủ giữ dữ liệu công việc của tổ chức, với tám điều kiện W1-W8. Sản phẩm khác không đổi.
- FCM chỉ được mang mã đánh thức, chỉ gói nhắn tin và lõi. Văn bản mật vẫn bị cấm.
- Phát hành app có đăng nhập và đưa dữ liệu thật lên phải chờ 👤 xong phần pháp lý (ADR-0044 mục 2.3).
- `check-network-egress.sh` thêm khối `org_workspace`, kèm ca test. Cổng nay cũng bắt repo khác nhắc máy chủ API dưới miền cha `tsumind.com`.

**Cùng bản này**: xử lý 15 phiếu tồn đọng từ 04/12 tới 18/12.

- Script: `ci-cho.sh` thử lại khi `gh api` lỗi tạm thời, không thoát mã 1 im lặng và không báo XANH khi chưa đọc được check bắt buộc (LO-0007); `kiem-tai-khoan-may.sh` thôi coi mã nguồn `License*.cs` là văn bản bản quyền
  (LO-0014); `tsu-phieu.py` nhận hậu tố `dotgithub` (KN-0015).
- Khoá ghi nhớ số bản ghi đổi thành `tsumind.pagesize.<mã-bảng>` (XD-0010).
- Quy tắc mới: phiếu không mang uỷ quyền (KN-0030); so FileVersion dạng số (KN-0026); xem diff lockfile sau `npm audit fix` (KN-0027); báo kho gói khi đổi tên tệp phát hành
  (KN-0017, KN-0023); giá trị giả trong test (XD-0018); script WSL không tự nâng quyền cả script (KN-0030).
- ADR-0032: giữ tài khoản `dieuhanhcongviecxanuicam` (XD-0079).

## 13.121.0 - 23/12/2026

MINOR: chuẩn danh tính chủ sở hữu (ADR-0043, phiếu HD-0243, chủ dự án chốt).

- Tên tác giả commit `TsuMIND` (thay `Tsu MIND`), đặt toàn cục; repo không đặt `user.*` riêng. Email và khoá ký giữ theo ADR-0032.
- Dòng bản quyền của `LICENSE`, `NOTICE` và bản cài: `Copyright (c) <năm> Nguyễn Trang Tình Sử (TsuMIND)`. `Publisher` giữ `TsuMIND`; repo fork giữ dòng gốc.
- `LICENSE` của repo này đổi theo, bỏ liên kết `tsudev.com`. Loại giấy phép (MIT) không đổi.
- `info@tsumind.com` sẽ là email liên hệ chính, chỉ công bố sau khi nhận được thư.

**Cùng bản này:**

MINOR: ba phiếu kinh nghiệm KN-0068, KN-0070, KN-0071.

- `MACHINE_REBUILD.md` v1.3.0 mục 18: toolchain và cấu hình máy sau khi repo đã về, bảy điểm kèm dòng Xong khi. Script chỉ đọc `scripts/kiem-may.sh` kiểm DNS,
  gói apt, Node, `gh`, ký commit; có test.
- `FREE_TIER_STACK.md` v2.3.0 mục 3.0: Workers Free chỉ có 5 cron cho cả tài khoản (đang dùng hết), kèm bảng repo nào giữ cron nào.
- `SECURITY_BASELINE.md` v3.34.0 mục 5: crate vá qua `[patch]` phải có cổng CI chứng minh bản vá được dùng, thuộc tính mã hoá phải kiểm lúc chạy.

## 13.119.1 - 23/12/2026

PATCH: lược thông tin nội bộ khỏi tài liệu và script công khai (đề nghị của tsumind).

- `MACHINE_REBUILD.md` v1.2.1: địa chỉ mạng, giao diện mạng, độ dài mật khẩu sao lưu, số đo ổ thay bằng chỗ giữ chỗ; giá trị thật giữ ở nơi riêng tư.
- `trang-thai-sao-luu.sh` thôi ghi cứng địa chỉ LM: lấy từ `TSU_SAOLUU_LM_IP`, không có thì từ `Host tsumind-lm` trong `~/.ssh/config`. Máy chưa khai alias
  thì in "chưa khai địa chỉ". Mức ĐẠT/CẦN XEM/KHẨN và mã thoát không đổi.
- Bản cũ vẫn còn trong lịch sử git và các thẻ đã phát hành.

## 13.119.0 - 23/12/2026

MINOR: `MACHINE_REBUILD.md` v1.2.0 - bài học LM-098 (máy sao lưu LM ngủ, kho gương trượt mà không ai biết).

- Mục 16 điểm 3-6: kho gương trượt phải kêu (nhật ký, thông báo, phiếu hộp thư khi `gh` hỏng, canh 26 giờ); lịch chạy bằng timer systemd
  `Persistent=true` thay cron; kiểm token `gh` định kỳ; đếm nhánh theo repo đích khi repo đổi chủ.
- Mục 17 mới: máy LM là máy chủ sao lưu nên không được tự ngủ khi cắm điện (cấu hình `xfce4-power-manager`, bẫy đọc nhầm schema `gsettings`).
- `THREAT_MODEL.md` mục 3 điểm 3: lỗi Pillow GHSA-rr9w-vmjp-9cg9 chưa có bản vá, đường mã lỗi không được gọi; cảnh báo để mở tới khi nâng được.

## 13.118.0 - 23/12/2026

MINOR: mẫu workflow theo mức chuẩn công cụ, đồng bộ thêm hai script bắt buộc (phiếu LO-0064 từ tsumind).

- Mẫu cổng bản quyền (hai tệp) và `ky-tuyen-bo-tauri.yml` ghim Node `26.15.0`; `apple-testflight.yml` ghim Flutter `3.50.3`. CI của bộ quy ước cũng
  chạy Node `26.15.0`.
- Cổng 5d chuẩn hoá dòng `node-version` ghim đủ X.Y.Z: nâng Node không còn bị báo lệch mẫu. Ghim trôi vẫn báo lệch.
- Cổng 5p ở repo trung tâm quét cả `templates/` (`check-toolchain.py --mau`), lệch là TRƯỢT ngay.
- `sync-scripts.list` thêm `don-ban-build.sh`, `trang-thai-sao-luu.sh`: repo con có chúng ở `.standards/scripts/` sau khi đồng bộ.
  `test-sync-scripts-list.sh` bắt script được nêu trong tài liệu quy trình mà thiếu trong danh sách.
- `don-ban-build.sh` vá lỗi xoá nhầm trước khi xuống repo con (rà độc lập PR #497): không chạm worktree/repo lồng nhau, giữ thư mục build có `.env`, khoá
  hay keystore, đo tuổi theo tệp ở mọi độ sâu (trước đây chỉ 3 cấp).
- Thống nhất hạn ADR-0041: cổng 5p TRƯỢT từ đúng ngày hạn chót **17/01/2027**, khớp phiếu HD-0241 và cổng wrapper Gradle (trước đây 5p TRƯỢT từ 18/01).

## 13.117.1 - 22/12/2026

PATCH: `quyen-guard.py` chạy đúng trên Python 3.12 (Ubuntu 24.04).

- Hook gọi `glob.translate`, hàm chỉ có từ Python 3.13. Máy chạy 3.12 ném `AttributeError` nên mọi lệnh có ký tự glob ngoài nháy (`*`, `?`, `[`, `{`)
  bị chặn nhầm với lời báo "hook không phân tích được lệnh". Thiếu hàm thì nay dùng `dich_glob_du_phong` cùng nghĩa; Python 3.13 trở lên giữ nguyên
  đường cũ. Luật chặn không đổi.
- Kiểm chứng: so ngẫu nhiên với mã gốc CPython 3.13 trên 9,5 triệu cặp mẫu/đường dẫn, 0 lệch; `test-quyen-guard.py` trên 3.12 từ 201/207 lên đạt hết.
- `test-phase-context.py` tách khỏi cấu hình git toàn máy: máy bật ký commit toàn cục từng trượt 10/38 ca dù hook đúng.
- Máy đã cài hook: chủ dự án cài lại `quyen-guard.py` từ bộ quy ước sau khi gộp.

## 13.117.0 - 22/12/2026

MINOR: phần thực hành phía LM của đợt cứu và dựng lại máy chính (phiếu LM-097) vào sổ tay.

- `docs/MACHINE_REBUILD.md` v1.1.0: bước 0 + mục 10-16 - cứu hộ PXE từ LM (bẫy iPXE `initrd --name`, `PXE-E51`, `sudo -A`), chẩn đoán ổ chỉ đọc, bẫy
  `autounattend.xml` chọn nhầm USB, điều khiển Windows tạm (hồ sơ mạng Public, `-EncodedCommand`), thứ tự dựng WSL, tranh số phiếu + thông báo không đánh thức
  agent, kho gương phủ đủ chủ và repo `.github`; bẫy hook `jq [...]`.
- `SECURITY_BASELINE.md` v3.33.0 mục 12.9 điểm 5: ranh giới agent/chủ dự án khi dựng lại máy.

## 13.116.0 - 22/12/2026

MINOR: `docs/MACHINE_REBUILD.md` v1.0.0 - sổ tay dựng lại máy chính sau mất ổ (ADR-0042 mục 2.8), rút từ lần dựng lại thật 22/12/2026 (phiếu KN-0069).

- 13 bước có tiêu chí "Xong khi" và phân vai agent/chủ dự án; kênh phiếu LM; khôi phục restic (phân biệt hai mật khẩu); đối chiếu GitHub với kho gương;
  cứu nhánh bằng kiểm PR đã gộp + `cuu/<ngay>-*`; phần ngoài git; sao lưu chạy lại; gỡ đường vào cứu hộ qua một lần UAC; bẫy của môi trường agent.
- `docs/00-INDEX.md`, `AGENTS.md` (bảng bản đồ), ADR-0042 mục 2.8 trỏ tới sổ tay. Phiếu `KN-0069`.

## 13.115.0 - 22/12/2026

MINOR: ADR-0042 **an toàn dữ liệu toàn máy** sau sự cố SSD máy chính (phiếu LM-078), CHẤP THUẬN (chủ dự án ủy quyền 22/12/2026).

- ADR-0042: SMART hằng ngày + ngưỡng (mòn 70%/90%, lỗi tăng 1 là khẩn); việc chưa đẩy <= 30 phút (`wip/*`); tối đa 2 phiên cục bộ + ngân sách TBW; RPO 30 phút/2 giờ,
  RTO <= 4 giờ, ảnh hệ thống hằng tuần; sổ kiểm kê dữ liệu toàn máy; trượt sao lưu 26 giờ ⇒ hạn chế việc nặng; sổ tay dựng lại máy; BitLocker, thải bỏ ổ. Mục 2.4 (phần cứng) NÊN.
- `SECURITY_BASELINE.md` v3.32.0 mục 12.13; `AGENT_PROTOCOL.md` v2.46.0 mục 7.4 điểm 5-8; `DISK_AND_WSL_SAFETY.md` v1.9.0 mục 7 điểm 9-11; `docs/00-INDEX.md`.

## 13.114.2 - 22/12/2026

PATCH: `scripts/terminal/nang` thêm `-p MemorySwapMax=0` cạnh `MemoryMax` (phiếu LM-079).

- Máy có swap (WSL mặc định có): cgroup v2 đẩy phần vượt `MemoryMax` sang swap thay vì OOM-kill ⇒ build tràn RAM vẫn chạy, chậm và ghi swap
  xuống SSD (đúng loại tải ghi LM-078 muốn giảm). `test-nang.sh` ca 8 trượt (mã 0) trên máy chính cài lại; sau sửa **9/9 ĐẠT** trên máy có 3 GB swap.
- Bản đã cài trên các máy: chạy lại `scripts/terminal/cai-may.sh --de` sau khi gộp (README `scripts/terminal`: không sửa tay bản cài).

## 13.114.1 - 19/12/2026

PATCH: `app-la-ban` đã chuyển từ tài khoản `tsumind-tsudev` vào `tsumind-org` (chủ dự án chạy lệnh chuyển, BG-0024).

- `tokens/products/compass.json` (sinh lại `tokens/products.css`), `scripts/apple/apple-apps.tsv`, `docs/APPLE_CICD.md`: repo
  `tsumind-org/app-la-ban`. URL cũ `github.com/tsumind-tsudev/app-la-ban` chuyển hướng 301; `MUST NOT` tạo lại repo trùng tên dưới tài khoản cũ.

## 13.114.0 - 19/12/2026

MINOR: xử lý 4 phiếu TsuLich gửi bộ quy ước (HD-TZ3MC, XD-TZ9FD, XD-U6WQK, XD-TR8NK).

- Lớp bản sắc `tsulich` (`tokens/products/tsulich.json`, `trinh-dien` / `vong-dong-tam`): đỏ Tết M1 (H 28) cách nút Xoá 1-5° ⇒ chủ dự án chọn
  lại 19/12 qua tệp mẫu: đỏ thắm, đo lại chế độ Tối thì H 6 mới đạt khoảng cách 15° với danger. `DESIGN_SYSTEM.md` v5.3.0 danh bạ, `NN1_TRACKER`.
- Phông thân bài toàn hệ: **Be Vietnam Pro** thay Inter (chủ dự án chốt 19/12; hệ chưa từng tự lưu trữ Inter, website chính chạy Be Vietnam Pro).
  `design-tokens.json`, `tokens.css`, `DESIGN_SYSTEM.md` mục 4, `BRAND_GUIDELINES.md` v1.4.0.
- Dòng chuẩn `.gitignore` đổi thành `!**/gradle/wrapper/gradle-wrapper.jar` (với tới wrapper của monorepo); cổng mục 2 nhận dạng cũ ở mức LƯU Ý.
- Cổng 5q chuỗi cung ứng CI: `scripts/check-action-pins.py` (action ghim SHA 40 ký tự - TRƯỢT; `--mang` kiểm SHA có thật, kể cả thẻ chú giải),
  `scripts/check-gradle-wrapper.py` (`distributionSha256Sum` - LƯU Ý tới hết 16/01/2027 rồi TRƯỢT; `--mang` đối chiếu jar chính thức) +
  `scripts/test-chuoi-cung-ung-ci.sh` (CI). `SECURITY_BASELINE.md` v3.31.0 mục 5.
- `gh-ra-quet.sh`: thiếu `tsuguard` chỉ là vi phạm khi `tsumind-org/tsuguard` đã có Release; trước đó in LƯU Ý (hết vi phạm thường trực).

---

## 13.113.0 - 18/12/2026

MINOR (chủ dự án 18/12/2026): mức chuẩn công cụ chung của hệ, nâng định kỳ, mức tối thiểu bảo mật.

- ADR-0041: ghim chính xác, cửa sổ N/N-1, hạn 30 ngày, mức tối thiểu bảo mật đỏ ngay, bản thường chờ 7 ngày, bản lớn đi Phase riêng;
  UBND chỉ nhận phiếu khuyến nghị, cơ chế tốt trao đổi hai chiều.
- `docs/toolchains.json` (Flutter 3.50.3, Rust 1.100.1, Node 26.15.0, JDK 21; hạn chót 17/01/2027).
- `scripts/check-toolchain.py` (cổng mục 5p của `check-standards.sh`) + `scripts/test-check-toolchain.sh` (15 ca, chạy trong CI); cổng đọc cả `node-version`, `toolchain:` trong workflow, lỗi đầu vào ra mã 2.
- `LANGUAGE_SELECTION.md` v4.7.0 mục 7.1; `AGENTS.md` bảng tra.

---

## 13.112.0 - 18/12/2026

MINOR (chủ dự án 18/12/2026, phiếu HD-0238): chuẩn hoá sao lưu sang laptop LM và nhắc chủ dự án khi LM vắng.

- ADR-0040: sao lưu một chiều bất biến (cấm đồng bộ hai chiều), ba tầng nóng/ấm/lạnh, tự gỡ khoá cũ, kiểm xoay vòng, diễn tập khôi phục, hạn mức kho.
- `scripts/trang-thai-sao-luu.sh` (chỉ đọc, `--ngan`, mã thoát 0/1/2) + `scripts/test-trang-thai-sao-luu.sh`.
- `AGENT_PROTOCOL.md` v2.45.0 mục 7.4 (nhắc đầu phiên); `DISK_AND_WSL_SAFETY.md` v1.8.0 mục 7 điểm 4-8; `AGENTS.md` mục 2.

## 13.111.0 - 18/12/2026

MINOR (chủ dự án 18/12/2026, phiếu HD-0237, XD-0080): dọn bản build thành điều kiện đóng Phase, có công cụ và sổ nén VHDX.

- `scripts/don-ban-build.sh` (`--kiem` chỉ đọc, `--do-o` đo ổ, `--ap-dung --yes` có rào chắn) + `scripts/test-don-ban-build.sh` (7 nhóm ca).
- `AGENT_PROTOCOL.md` v2.44.0 mục 4.2 điểm 2b: điều kiện đóng Phase + dòng STATE `Dọn build`; `AGENTS.md` mục 2 cùng nội dung.
- `DISK_AND_WSL_SAFETY.md` v1.7.0: mục 6.6 chu kỳ nén (ổ C dưới 15% hoặc mỗi quý), 6.7 sổ nén; `logs/SO_NEN_VHDX.md`.
- ADR-0039 (đề xuất): sparse VHD vẫn cấm, điều kiện xét lại.

## 13.110.0 - 18/12/2026

MINOR (chủ dự án 18/12/2026): tạm dừng Claude Cloud và chuyển thư mục tạm của phiên khỏi `/tmp` RAM.

- ADR-0034 mục 3.8: quyền đo thật của Claude GitHub App rộng hơn giả định (`workflows`, `actions`, `repository_creation`, `repository_hooks` ghi) ⇒
  dừng phiên cloud, scheduled task, Auto-fix; điều kiện mở lại. `AGENT_PROTOCOL.md` v2.43.0 mục 7.3, PLAN CL5-CL6 đóng.
- `kiem-dieu-kien-cloud.py` A1: `administration` chỉ đọc không còn bị báo nhầm là TRƯỢT; thêm chặn `repository_creation` và `repository_hooks` ghi.
  4 ca test.
- `DISK_AND_WSL_SAFETY.md` v1.6.0 mục 6.5: `TMPDIR`/`CLAUDE_CODE_TMPDIR` trên ổ đĩa, tự dọn 10 ngày.

## 13.109.2 - 18/12/2026

PATCH (Phase CL5, ADR-0034 3.2): mục U1 của `kiem-dieu-kien-cloud.py` tự đọc immutable releases thay vì luôn TRƯỢT và chờ xác nhận tay. Cờ của
repo chỉ khoá Release tạo sau khi bật ⇒ xét cả trường `immutable` của mọi Release; đủ cả hai thì CẦN XEM (App vẫn xoá/tạo được
Release), thiếu thì TRƯỢT. Thêm 5 ca test.

## 13.109.1 - 18/12/2026

PATCH (rà độc lập PR #475 vòng 2, mục nên sửa): `kiem-dieu-kien-cloud.py` hiểu lớp ký tự `[0-9]`, `[!a]` trong mẫu ref của ruleset; trước đây
coi là ký tự thường nên nhánh bị exclude bằng lớp ký tự vẫn được tính là có bảo vệ (ĐẠT sai). Thêm 6 ca test.

## 13.109.0 - 18/12/2026

MINOR (Phase CL5 mục 2, ADR-0034): bộ công cụ gắn repo vào Claude Code cloud.

- `scripts/kiem-dieu-kien-cloud.py` (đồng bộ xuống repo con): kiểm ADR-0034 mục 3.2 bằng `gh api` chỉ đọc - ruleset nhánh mặc định đủ
  ADR-0011 2.1 và không `bypass_actors`, nhánh phát hành, secret cấp repo/org, workflow `pull_request_target`/`workflow_run`, Environment chỉ
  `main`, quyền Actions, ruleset thẻ, runner tự host, tệp hướng dẫn, cấu hình Claude tắt chữ ký AI, preview, quyền thật của Claude GitHub App.
  `test-kiem-dieu-kien-cloud.py` 38 ca dữ liệu giả (mẫu ref theo cú pháp GitHub: `*` không qua `/`).
- `templates/cloud/`: `setup.sh` (danh tính git ADR-0032, luật phiên cloud, chặn mềm thao tác cấm; `test-setup-cloud.sh`), `claude-settings.json`
  (mẫu cấu hình Claude của repo), `prompt-task.md` (mẫu task định kỳ + dòng sổ), `README.md` (quy trình 7 bước + bảng đo phiên thử).
- CI chạy hai bộ test mới.
- ADR-0034 mục 3.2 điểm 2 siết thêm (rà độc lập PR #475): App cloud luôn có `contents: write` ⇒ repo có updater đọc tệp Release chưa gắn
  trừ khi bật immutable releases; `actions: write` xử như `workflows`; Environment nhận thẻ ⇒ bắt buộc ruleset thẻ phủ `refs/tags/*`.

## 13.108.0 - 17/12/2026

MINOR (Phase CL5 mục 1, phiếu `HD-0172` mục 6): ADR-0034 thêm mục 3.6 (cloud scheduled tasks: chỉ kích hoạt bằng lịch, gỡ mọi connector, tối đa
một lần/ngày, tối đa 3 task bật toàn hệ, prompt ghim nhánh `claude/*` + PR nháp, sổ task trong `logs/STATE.md`) và mục 3.7 (Auto-fix PR: chỉ PR của
máy để sửa CI đỏ, không PR ngoài máy/Dependabot/nhánh phát hành, không trả lời review vì nhãn "Claude Code" trái mục 6.1, tắt khi có bình luận người
ngoài). `AGENT_PROTOCOL.md` v2.42.0 mục 7.3 điểm 8-9. Chưa bật tính năng nào: phiên thử CL5 đo trước khi gắn repo thật.

## 13.107.1 - 17/12/2026

PATCH (phiếu `LO-0062` từ tsutmylink): `duyet-pr.py` in lý do GitHub trả về (status, message, errors) khi từ chối Approve hoặc gộp, thay vì
nuốt mất; che chuỗi giống bí mật, cắt 300 ký tự. Mã thoát và rào chắn không đổi. Test thêm 7 ca. Máy cần áp lại bộ hook để dùng bản mới.

## 13.107.0 - 17/12/2026

MINOR (Phase DV1, phiếu `HD-0017` mục 2.2-2.4: cưỡng chế "không dấu vết AI" bằng kỹ thuật, chủ dự án yêu cầu 04/12/2026).

- Hook mới `scripts/agent-hooks/dau-vet-ai-guard.py` (PreToolUse `Bash|Write|Edit|MultiEdit`) + `test-dau-vet-ai-guard.py` (40 ca): chặn dấu vết
  AI trong commit, `gh pr|issue|release`, nội dung ghi vào tệp công khai. `ap-mau-quyen.py` đăng ký hook này khi tệp đã cài (`HOOK_DANG_KY`).
- Cổng mới `scripts/check-dau-vet-ai.sh` + `.py` (đồng bộ xuống repo con) + `test-check-dau-vet-ai.py` (11 ca); `check-standards.sh` mục 5o:
  commit mới và mô tả PR trượt ngay; tệp công khai đã có là LƯU Ý tới hết 15/01/2027, trượt từ 16/01/2027. Lịch sử `main` không kiểm.
- `AGENT_PROTOCOL.md` 6.1 (v2.41.0): cưỡng chế 3 lớp, cờ miễn theo dòng, cách sửa nội dung cũ. `docs/SYNC.md` 5.1: mẫu CI thêm
  `fetch-depth: 0`, `pull-requests: read`, `GH_TOKEN` chỉ đọc.
- Repo con: đồng bộ bản này, sửa CI theo `SYNC.md` 5.1, chạy `.standards/scripts/check-dau-vet-ai.sh --root . --toan-bo` một lần và sửa nội dung
  công khai còn sót trước 16/01/2027.

## 13.106.0 - 17/12/2026

MINOR (chủ dự án chốt trực tiếp 17/12/2026: trang quản trị TsuTmyLINK chỉ giữ một tài khoản quản trị).

- ADR-0037 mục 2.3.1: điều kiện "≥ 2 email quản trị độc lập" thành mặc định; chủ dự án được chọn một quản trị viên duy nhất kèm điều kiện (MFA độc
  lập của Access đang bật, policy chỉ còn đúng email đó, cửa khẩn cấp không phụ thuộc hộp thư, luật hai người tắt và ghi kiểm toán là tự duyệt).
- Phiếu `XK3` đính chính điều kiện đóng: chỉ còn chờ tsudisk phát hành bản gỡ khoá bản kê cũ (`BG-0019`), không chờ tsucwico.

## 13.105.0 - 17/12/2026

MINOR (phiếu `XD-0077` từ tsutmylink, chủ dự án duyệt trực tiếp 17/12/2026 phương án "B + 3 điều kiện").

- ADR-0037 mục 2.3.1 mới: phương án thay thế **L3-A/L6-A** - Cloudflare Access là lớp xác thực duy nhất của trang quản trị, bỏ passkey/TOTP riêng
  của sản phẩm. Điều kiện: cấm One-time PIN, IdP bật MFA bắt buộc, MFA độc lập của Access `MUST` bật nếu có, ứng dụng Access thứ hai phiên
  ≤ 15 phút cho đường nhạy (Worker kiểm `aud` + `iat`), giữ lý do + băm hành động + luật hai người, CSRF bằng header tuỳ chỉnh + `Origin`.
  Hạ cấp có chủ đích: repo chọn phải có ADR riêng + `THREAT_MODEL.md` cập nhật trước khi đổi mã. Đang dùng: `tsutmylink` (ADR-0020).

## 13.104.0 - 17/12/2026

MINOR (phiếu `HD-0236`, chủ dự án yêu cầu trực tiếp 17/12/2026 cho `tsumind.com/ung-ho`, mã ở `tsumind-org/tsumind#713`).

- ADR-0038 mục 2.2 ràng buộc 2: nội dung chuyển khoản thành `DONG HANH <TÊN> <MÃ ĐỐI SOÁT>` - mã 6 ký tự (5 ngẫu nhiên + 1 ký tự kiểm,
  bảng 32 ký tự bỏ 0/O/1/I, trọng số lẻ mod 32), máy chủ cấp, không lưu, không ghi nhật ký kèm IP/thiết bị, không gắn người dùng; tên dài
  ⇒ `DH <TÊN>`, mã luôn nguyên vẹn, tổng ≤ 25 ký tự ASCII.
- Nút "Tải QR về máy" tải ảnh JPG vẽ lại từ payload đã qua bước kiểm (thay tệp ảnh ghim SHA-256; SVG không mở được ở nhiều thư viện ảnh
  điện thoại), kèm dòng chữ ngân hàng/số tài khoản/chủ tài khoản để đối chiếu.
- Ô "Tùy tâm" cập nhật mã khi gõ (bỏ nút), đuôi cố định `.000đ`, thanh kéo khớp hai chiều, vị trí 0 = chưa chọn (giữ ràng buộc 1).

## 13.103.2 - 17/12/2026

PATCH (rà độc lập DP-0005.tsucwico).

- `templates/lien-tuc-khoa/ky-tuyen-bo-tauri.yml`: bước tự kiểm sau khi ký bỏ `--nhap`, phải thoát 0 - trước đây
  `--nhap ... || [[ $? -eq 3 ]]` cho lọt tệp còn thiếu chữ ký. Bước kiểm trước khi ký chỉ nhận đúng mã 3 (bản nháp hợp lệ chưa ký).
  Repo đã chép mẫu cũ (tsucwico đã sửa trong PR #183) nên đối chiếu lại.

## 13.103.1 - 17/12/2026

PATCH (nợ rà độc lập #454 T-1 và #455 P-1).

- `gh-ra-quet.sh`: nguồn hỏng KHÔNG còn tính là 0. `gh run list`/`gh pr list` lỗi, API lỗi mạng hoặc hết hạn mức (GitHub trả 403 cho cả ca
  này), `npm audit` mất mạng (JSON không có `metadata`), `cargo audit`/`flutter pub outdated` không ra JSON, `dotnet list package` lỗi ⇒ in
  `-` (cột audit `<số>?`) và thêm vi phạm "chưa kết luận" (`--cong` thoát 4, nhật ký ghi số vi phạm thật); `--thu-muc` chuẩn hoá thành đường dẫn tuyệt đối. 403/404 thật (tính năng tắt,
  không quyền) vẫn chỉ in `-`. Máy thiếu công cụ chỉ đánh dấu `?`, không vi phạm. .NET truyền rõ solution có dự án C#/F#/VB (hoặc từng `.csproj`):
  trước đây gốc có nhiều solution là `dotnet` thoát 1 mà vẫn báo "0 gói". 17 ca thử mới (84/84).
- `noleak-guard.py` bắt thêm phép đọc tệp bí mật: `$(<tệp 2>/dev/null)`, `$(0<tệp)`, `$(<tệp;)`; thay thế lệnh trong thân heredoc KHÔNG
  nháy (bash chạy chúng) và phần sau nhãn trên dòng mở heredoc (`<<EOF; cat tệp`); lệnh đứng sau `(`, `{`, `!`, `if`, `then`, `do`, `while`,
  `done < tệp`, `<(...)`, `${ ...; }` (bash 5.3), `mapfile`/`readarray`, nhãn `<<\EOF`; thư mục `~/.config/tsumind/`; regex chiếm hữu chống ReDoS (rà độc lập #456). 37 ca thử mới (150/150). Phát lại 8.810 lệnh Bash thật trong
  lịch sử phiên của repo: chặn thêm 3 lệnh - hai `printf "$BIẾN_BÍ_MẬT" | curl -H @-` trong vòng `for` và một lời gọi `noleak-inspect.py` qua
  biến `$I` trong `<(...)` - cùng luật hook đã áp khi các lệnh đó đứng ngoài vòng/nhóm (nay nhất quán); bỏ chặn nhầm 1 lệnh `diff <(curl URL.gpg)`.

## 13.103.0 - 17/12/2026

MINOR (phiếu KN-0065 và LO-0047 từ tsutmylink).

- **KN-0065**: `TESTING_QUALITY.md` v2.8.0 mục 5 - mã chạy trên Cloudflare Workers `MUST` có một lượt kiểm trên workerd hoặc gọi thật trên staging
  qua đường xác thực trước khi lên production; `fetch` với `redirect: 'error'` chỉ dùng khi `compatibility_date` từ 2026-12-22 hoặc bật cờ
  `fetch_redirect_error` (trước đó workerd ném lỗi), nếu không thì `'manual'` và coi 3xx là lỗi.
- **LO-0047**: `noleak-guard.py` không còn coi chữ "secret"/"token" trong kết luận rà của `duyet-pr.py` là tên tệp. Chỉ áp khi cả lệnh đúng khuôn một
  lời gọi đứng riêng tới bản ở thư mục hook; lệnh lệch khuôn vẫn kiểm như cũ. Thêm: chặn khi lệnh duyệt chứa chuỗi giống bí mật,
  và chặn dạng `$(<tệp)` thông dụng trên tệp bí mật (trước đây lọt). 21 ca thử mới.

## 13.102.1 - 17/12/2026

PATCH (phát hiện khi rà quét định kỳ 17/12/2026).

- `gh-ra-quet.sh`: không ghi được tệp tạm (đĩa hoặc tmpfs `/tmp` đầy) thì DỪNG, thoát 1, không ghi nhật ký. Trước đây script chạy tiếp với số liệu
  trống: báo vi phạm giả, có thể báo "0 cảnh báo" giả, và ghi dòng sai vào `logs/RA_QUET.md` làm hook thôi nhắc. Chạy lại với `TMPDIR` trên ổ còn
  chỗ. Nhật ký thay nguyên tử. Thêm 3 ca thử giả lập hết chỗ.
- `github/codeql-action` 4.39.5 lên **4.39.7** (vá GHSA-r4rr-x8p7-qv2x, mức cao: token registry/repo ngoài truyền vào `init` có thể lộ qua bước sau,
  debug artifact, Actions cache). Repo con có workflow CodeQL riêng `SHOULD` nâng lên >= 4.39.7.
- Công cụ áp quyền và `cai-may.sh` cài tệp hook với quyền `700` thay `755` (CodeQL `py/overly-permissive-file`); README của hook đổi theo.

## 13.102.0 - 16/12/2026

MINOR (phiếu HD-0227, chủ dự án yêu cầu trực tiếp 16/12/2026; gộp HD-0225).

- **ADR-0038**: chữ **"Đồng hành"** thay "Ủng hộ" trên bề mặt người dùng thấy (đường dẫn `tsumind.com/ung-ho?app=` và tên định danh giữ nguyên);
  modal app "Mời tác giả ly cà phê"; hợp đồng trang `tsumind.com/ung-ho` (mức chọn nhanh 20.000đ/50.000đ/100.000đ/Tùy tâm, VietQR tự điền số tiền,
  logo VietQR, "Tải QR về máy", hoạt ảnh tự lưu trữ). `PRODUCT_POLICY.md` v7.6.0 (3.7.8 mới), mẫu `UNG_HO_VA_MO_NGOAI_APP.md` mục 2.
- Ngoại lệ ADR-0036 cho đúng `https://github.com/sponsors/nguyentrangtinhsu`, chỉ ở website chính: `check-lien-ket-github.py` tự miễn khi repo là
  `tsumind-org/tsumind`, chỉ ở tệp trang đồng hành, URL nằm trọn trong nháy/ngoặc; 20 ca thử mới.
- Phiếu con `HD-0227.<repo>` ở 13 repo.

## 13.101.0 - 16/12/2026

MINOR (phiếu XD-0075 của tsutmylink, chủ dự án duyệt 16/12/2026).

- **ADR-0037**: ngoại lệ đích danh `tsutmylink` - app tải (`GET`) danh bạ công khai có chữ ký Ed25519, người dùng app không đăng nhập, không gửi
  dữ liệu; trang quản trị riêng sau Cloudflare Access với đủ bảy lớp khoá. Sửa `CONTROL_PLANE.md` v2.1.0 và `AUTH_AND_ACCOUNT.md` mục 2.1 cho khớp.
- **ADR-0035**: gỡ `tsutmylink` (tách khỏi UBND); khuôn `org_identity` giữ lại, hiện không sản phẩm nào dùng. `PRODUCT_POLICY.md` v7.5.0.
- `check-network-egress.sh`: khối `signed_feed`; bắt mã app hay website nhắc máy chủ quản trị, kể cả khi đã khai miền cha `tsumind.com`. Dòng mã mở đầu bằng nháy đơn không còn bị bỏ qua như chú thích (repo con có thể lộ URL cũ chưa khai). Test 183 ca; miền UBND đã gỡ vẫn bị cấm khai; `admin_egress` chỉ áp cho `admin/`.

## 13.100.1 - 16/12/2026

PATCH (phiếu LO-0045 của tsutmylink): `check-lien-ket-github.py` cắt đuôi chú thích HTML nhận cả `--!>` (CodeQL "Bad HTML filtering regexp"
mức high làm đỏ PR đồng bộ của repo con bật CodeQL Python), thêm ca test. CodeQL của bộ quy ước quét thêm `python` để bắt lỗi loại này trước khi
gắn thẻ.

## 13.100.0 - 16/12/2026

MINOR (phiếu KN-0064 của tsufiles): `SECURITY_BASELINE.md` v3.30.0 mục 5 - repo fork/hard fork (kể cả đã thôi gộp mã gốc, tự vá) `MUST` có
workflow theo lịch >= 1 lần/tuần đọc advisory đã công bố + bản phát hành mới nhất của dự án gốc, so với `docs/upstream-advisories.json`, có mục
mới thì mở issue `bao-mat-goc` (chỉ đọc + `issues: write`). Mẫu mới `templates/advisory-goc/` (workflow, `kiem-advisory-goc.py`, danh sách mẫu)
+ kiểm thử `scripts/test-kiem-advisory-goc.py` trong CI. Phiếu con cho `lotus-share` (LocalSend) và `tsutramon` (TrafficMonitor); `tsufiles` đã áp.

## 13.99.3 - 16/12/2026

PATCH (phiếu XD-0072 của tsutmylink, chủ dự án 16/12/2026): `PRODUCT_POLICY.md` v7.4.2 mục 3 - danh sách ngoại lệ app không có nút "Ủng hộ" ở mọi
nơi phân phối, hiện chỉ `tsutmylink`. App khác không đổi; modal trước khi ra ngoài app vẫn bắt buộc.

## 13.99.2 - 16/12/2026

PATCH (phiếu LO-0044 của tsufiles): `EMAIL.md` v1.2.0 - địa chỉ công bố là `@tsumind.com` (mục 3.1, kèm bằng chứng đo từng địa chỉ);
`security.txt`, hồ sơ cửa hàng, `Reply-To` theo đó; `@tsudev.com` chỉ còn nhận thư cũ và gửi qua Resend tới TM10. Bộ lọc Gmail mẫu phủ thêm
`@tsumind.com` (trước đó thư báo lỗ hổng có thể vào Spam). Gỡ một kênh báo lỗ hổng thì phải đo kênh còn lại trước.

## 13.99.1 - 16/12/2026

PATCH (kinh nghiệm website chính khi làm HD-0220.tsudev, tsumind PR #688): `PRODUCT_POLICY.md` v7.4.1 mục 3.10 điểm 7a - URL từ DB/CMS/API/bản
chụp dữ liệu cổng tĩnh không thấy ⇒ lớp hiển thị `MUST` lọc liên kết GitHub của hệ trước khi dựng liên kết (mẫu `isEcosystemGithubUrl`) + test.

## 13.99.0 - 16/12/2026

MINOR (phiếu HD-0220 của tsumind - chủ dự án 16/12/2026: gỡ mọi liên kết/nút dẫn tới repo/Org GitHub khỏi sản phẩm, giữ repo Public; chủ dự án
làm rõ cùng ngày: GIỮ URL GitHub mà updater/winget/Scoop cần và GIỮ công khai khối lệnh cài sao chép được trên website. Kèm phiếu KN-0063 của
tsutmylink).

- [ADR-0036](docs/adr/0036-khong-dan-lien-ket-github-tren-be-mat-nguoi-dung.md): bề mặt người dùng thấy `MUST NOT` dẫn tới GitHub của hệ; lớp máy
  giữ; lệnh cài sao chép được giữ (chữ trong khối mã, không `href`); giấy phép copyleft ⇒ trang "Mã nguồn tương ứng" trên miền TsuMIND; ghi thẳng
  giới hạn (chỉ giảm mức dễ thấy, không phải biện pháp bảo mật).
- `PRODUCT_POLICY.md` v7.4.0: mục 3.10 MỚI; 3.7.7 nhãn OPEN không còn liên kết repo (test đổi chiều); 3.9 bỏ `github.com` khỏi danh sách trắng
  mở ngoài app (mẫu `UNG_HO_VA_MO_NGOAI_APP.md` theo, ca test chuyển sang "Trượt").
- `PACKAGING.md` v1.7.0 (mục 4 `gh attestation verify` chỉ ở README/hồ sơ, 5.1 địa chỉ danh mục là lớp máy, 8 lệnh có URL GitHub giữ nhưng không
  bấm được, trường hiển thị manifest trỏ website), `DISTRIBUTION_TRUST.md` v1.9.0 mục 2.
- `APP_INTEGRITY.md` v2.14.0: KN-0063 - Android chỉ `commit` phiên `PackageInstaller` khi activity RESUMED, phiên kẹt 60 giây ở trước mặt ⇒
  `abandon()`; 2.7.2 thêm hai ca thử thật; HD-0220 - `url` bản kê là lớp máy, app không hiện/mở URL GitHub.
- Cổng mới `check-lien-ket-github.py` (+ `test-check-lien-ket-github.py` 17 ca, mục 5n `check-standards.sh`, đồng bộ xuống repo con): LƯU Ý tới
  hết 28/02/2027, TRƯỢT từ 01/03/2027. Bắt URL ghép từ hằng và hằng tên chủ (LO-0043); miễn trừ `GHLINK-MAY` (lớp máy) /
  `GHLINK-EXCEPTION ... hạn DD/MM/YYYY` (bắt buộc hạn) / tệp `.standards-lien-ket-github-bo-qua`. Đo 16/12: tsutramon 42, tsumind (website chính) 44, tsufiles 31, lotus-share 26, tsuguard 26, tsucwico 25, tsutmylink 15, tsucontact 9, tsudisk 8, tsuscan 7, sound-db 6, tsuswico 5, qulythuchi 4, linux-packages 3 (đo lại sau rà độc lập); 0: app-la-ban, wedding-sumy, scoop-bucket, homebrew-tap, tsulink, tsusync, tsugamelabs/*.
- Rà độc lập (opus) vòng 1: sửa `ECOSYSTEM_IDENTITY.md` v4.5.0 (bỏ quy định "nút dẫn ra `github.com` dùng biểu tượng GitHub"),
  ADR-0030 ghi "sửa một phần bởi ADR-0036", `PACKAGING.md` Obtainium chỉ ở README; cổng bắt thêm `orgs/`/`sponsors/`/gist, liên kết
  markdown, `window.open`/`launchUrl*`, URL repo trên dòng lệnh cài, tệp dữ liệu website, bộ cài `.iss`/`.nsi`/`.rc`, `website/docs/`; chặn
  ReDoS; `máy:` chỉ cho tệp cụ thể, hạn miễn trừ <= 180 ngày; `APP_INTEGRITY.md` 2.7 thêm dò `mySessions` khi khởi động + try/catch `abandon()`.
- Rà độc lập vòng 2: nút chép lệnh (`onClick`) không còn bị coi là liên kết; dấu `GHLINK-MAY` ở dòng trước không cứu dòng có liên kết; dòng
  dài vẫn xét URL trực tiếp; trong lệnh cài chỉ bỏ URL tải tệp (raw/`releases/download`/`.ps1`/`.sh`), trang repo vẫn bị bắt; tệp dữ liệu chỉ xét
  dưới thư mục nội dung website (không cấu hình app/bản kê dưới `src/`, `public/`).
- `docs/PLAN.md` Phase TM14; phiếu con `HD-0220.<repo>` và `KN-0063.<repo>`.

## 13.98.1 - 15/12/2026

PATCH (sửa cổng HD-0217): `check-ma-goi.py` của `v13.98.0` báo ĐẠT nhầm khi mã gói nằm ở tệp khai đóng gói.

- `check-ma-goi.py` quét thêm `packaging/package.json` (theo khoá JSON, trừ khoá giữ tên cũ `formerNames`, `legacyTagPrefix`, `tagRegex` và khoá
  lời ghi) và cấu hình Tauri `tauri*.conf.json`. Repo con có thể thấy thêm vi phạm: LƯU Ý tới hết 31/01/2027, TRƯỢT từ 01/02/2027 như cũ.
- Miễn trừ hẹp hơn: `<glob> :: <chuỗi>  # <lý do>` trong `.standards-ma-goi-bo-qua` chỉ miễn đúng chuỗi đó. `test-check-ma-goi.py` 23 ca.
- Quét thêm Homebrew `Casks/`/`Formula/`, MSIX `AppxManifest.xml`, `*.desktop`, `packaging/deb|rpm/make_config.yaml`.
- LO-0043 (website chính): miễn trừ ghi `hạn DD/MM/YYYY` (dòng `TMNC-EXCEPTION` hoặc tệp miễn trừ) hết hiệu lực sau ngày đó, hạn viết sai mẫu cũng
  là vi phạm; bắt mã gói nằm riêng
  trong hằng/trường (`WINGET_X = 'tsudev.X'`, `pkg: 'tsudev-x'`).
- `PACKAGING.md` mục 3: ví dụ `package.json` đổi `tsudev-files` thành `tsumind-files`. `docs/PLAN.md` TM13: sửa dòng luyen-go-phim ghi nhầm, phiếu con.

## 13.98.0 - 15/12/2026

MINOR (phiếu HD-0217 của tsumind - chủ dự án 15/12/2026: chuẩn hoá mọi mã gói/định danh `tsudev` thành `tsumind`, "càng sớm càng tốt").

- `NAMING_CONVENTION.md` v1.10.0 mục 21.4: `MUST` mã gói/định danh mới dùng `tsumind`; `tsudev` hiện có đổi ở bản phát hành kế của repo. Bảng
  đích theo kênh (winget `tsumind.<SanPham>`, Scoop/APT/RPM `tsumind-<ten>` hoặc thương hiệu, lệnh cài `tsumind.com`, tên miền
  `<x>.tsumind.com`, repo dưới `tsudev-tsudev` chuyển vào `tsumind-org`) + cách đổi an toàn; rào giữ (khoá ký, tên cũ, `/.well-known/tsudev/`
  theo XD-0062, định danh mật mã có dữ liệu, migration).
- Cổng mới `check-ma-goi.py` (+ `test-check-ma-goi.py` 13 ca, mục 5m `check-standards.sh`, đồng bộ xuống repo con): `tsudev` trong manifest
  winget/Scoop, gói APT/RPM (trừ dòng chuyển tiếp), `app-integrity.json`, `network-egress.json`, lệnh cài ở README/website ⇒ LƯU Ý tới hết
  31/01/2027, TRƯỢT từ 01/02/2027 (`--han`, có ca kiểm thử ngày). Miễn trừ: `TMNC-EXCEPTION` theo dòng, hoặc tệp `.standards-ma-goi-bo-qua`
  ở gốc repo con (`<glob>  # <lý do>`, thiếu lý do = vi phạm) cho JSON/`control`. Lệnh cài bắt cả `iwr`/`Invoke-WebRequest ... | iex`.
- `PACKAGING.md`: khuôn `tsumind-<ten>`, mặc định CI kho gói, winget đổi ở bản kế. `TSUMIND_MIGRATION.md` 1.6 mục 0.5: thời điểm đổi.
- `docs/PLAN.md` Phase TM13; phiếu con `HD-0217.<repo>` ở 17 repo.

## 13.97.0 - 15/12/2026

MINOR (phiếu HD-0212 của tsumind - máy chủ hỗ trợ `latest_pre` trên production 15/12/2026).

- `nang-ban-ke.py`: nâng `latest_pre` cho bản thử `YY.M.DDNN-beta.N` (N 1-999, không số 0 đầu) CHỈ kênh `github` (kênh khác bị từ chối trước
  khi gọi máy chủ; `tu-dong` chỉ chạy github), chốt chặn Release đã xuất bản + `prerelease=true`, thân `{"latest_pre", "url"}` không kèm `latest`,
  bỏ qua khi bản kê đã >= (so phần chính thức rồi `N`). `--version tu-release`: repo chỉ có pre-release ⇒ chọn pre-release `-beta.N` mới nhất
  đã xuất bản; `--pre` ép chọn bản thử. `-rc.N` bỏ qua mã 0, khuôn beta sai là lỗi. `--kiem-sau` bản thử kiểm `latest_pre`; đọc được kênh chỉ
  có `latest_pre`. Test 25 ca (http giả, chặn mạng thật).
- Mẫu `templates/versions-raise/`: `nang-latest` chạy cả cho pre-release; `kenh-phat-hanh.yml` bỏ điều kiện bỏ qua pre-release, thêm bước bù
  `latest_pre` theo lịch.
- `APP_INTEGRITY.md` v2.13.0 mục 2.1.4 điểm 2: ghi hợp đồng máy chủ, bỏ "khi máy chủ hỗ trợ".

## 13.96.1 - 15/12/2026

PATCH (phiếu LO-0041 của lotus-share - bảng `APP_INTEGRITY.md` 2.7.2 v2.12.0 viết sai dòng Android).

- `APP_INTEGRITY.md` v2.12.1 mục 2.7.2: `PendingIntent.getActivity` nhận kết quả `PackageInstaller` `MUST` truyền
  `setPendingIntentCreatorBackgroundActivityStartMode(MODE_BACKGROUND_ACTIVITY_START_ALLOWED)` trên API 34+ (thiếu thì targetSdk >= 35 không hiện màn
  xác nhận cài). Android 15+ đã đo không tự mở lại được sau cài đè (`BAL_BLOCK`) ⇒ dự phòng `MUST` receiver `MY_PACKAGE_REPLACED` hiện thông báo
  "Đã cập nhật - chạm để mở lại". `device_check` của Android ghi phiên bản Android + kết quả. Mẫu: lotus-share PR #182. Cổng không đổi.

## 13.96.0 - 15/12/2026

MINOR (phiếu XD-0068 của tsutmylink, chủ dự án xác nhận 15/12/2026; KN-0062 của lotus-share; HD-0215 của tsumind).

- **ADR-0035**: ngoại lệ "app công vụ dùng định danh đơn vị chủ quản" - TsuTmyLINK đăng nhập qua `id.xanuicam.vn` và đồng bộ việc giao với hệ
  thống UBND. Điều kiện `MUST`: OIDC + PKCE qua trình duyệt hệ thống, quyền do máy chủ đơn vị quyết, xoá mềm có kiểm toán, nhắc hạn hai lớp,
  can thiệp được từ trang quản trị/điều hành của đơn vị, không gửi dữ liệu tới TsuMIND. ADR-0008 mục 2.6 + `PRODUCT_POLICY.md` v7.3.0.
- `check-network-egress.sh`: khối `org_identity` (sản phẩm + miền phải có trong bảng ADR-0035, chỉ nhận tên miền con cụ thể; miền đơn vị ở danh sách khác hoặc `http://` đều bị chặn). Test 127 ca.
- `LANGUAGE_SELECTION.md` v4.6.0 mục 5.5 điểm 1a: rustls có cả `ring` lẫn `aws-lc-rs` ⇒ panic lúc chạy.
- `PROJECT_STRUCTURE.md` v3.3.0 mục 2.2: ảnh bên thứ ba trong phiên đăng nhập, không nới CSP để chữa ảnh vỡ.

## 13.95.2 - 15/12/2026

PATCH (chủ dự án duyệt bổ sung mẫu tsufiles LO-0040).

- `INSTALL_LOCATIONS.md` v1.4.2 mục 1B điểm 5: mẫu bắt buộc "thư mục chỉ quản trị ghi" - nâng quyền trước rồi mới chép, chạy bản sao không
  `runas` lần hai; tên ngẫu nhiên thẳng dưới `%ProgramData%`; tạo kèm DACL trong một bước (SYSTEM + Administrators toàn quyền, Users đọc/chạy,
  OWNER RIGHTS `S-1-3-4` đọc/chạy, chủ Administrators); kiểm không liên kết + chủ đúng + thư mục trống; tệp chép vào chủ Administrators.
  Mẫu: tsufiles `AdminOnlyFolder.cs`. Phiếu con KN gửi 13 repo có sản phẩm Windows.

## 13.95.1 - 15/12/2026

PATCH (kinh nghiệm LO-0040 từ tsufiles).

- `INSTALL_LOCATIONS.md` v1.4.1: bỏ ví dụ sai `%ProgramData%\TsuMIND\<Sp>\updates` ở 1A.5; mục 1B điểm 5 MỚI - người dùng thường tạo trước
  được thư mục con của `%ProgramData%` và làm chủ nó, nên không dùng thư mục hãng/sản phẩm cố định ở đó cho tệp chạy với quyền quản trị;
  cần thì tên ngẫu nhiên + DACL tường minh lúc tạo + thất bại nếu đã có.

## 13.95.0 - 15/12/2026

MINOR (phiếu XD-0066 + XD-0066-BS1 của tsucwico; HD-0214 của tsuscan theo yêu cầu chủ dự án 15/12/2026; KN-0058, KN-0059 của tsuguard;
KN-0060 của tsuscan).

- `INSTALL_LOCATIONS.md` v1.4.0: mục 1A dạng nâng quyền thứ hai `runas` theo yêu cầu (`admin_required.elevation` + `source`), nhận Tauri
  NSIS `perMachine`, mẫu cập nhật Tauri cài theo máy chặn hẳn TOCTOU (1A.5); mục 1B MỚI - mọi lời nâng quyền chỉ nhắm tệp ở thư mục chỉ
  quản trị ghi được. Rà toàn hệ: phiếu LO-0038 (tsudisk), LO-0039 (tsuswico), LO-0040 (tsufiles).
- `APP_INTEGRITY.md` v2.12.0: mục 2.7.2 **tự mở lại app sau cập nhật** `MUST` + bảng theo nền tảng; trường `update_gate.relaunch`; dòng
  Tauri cài theo máy ở bảng 2.7. Cổng `check-install-update.sh`: dạng a2, Tauri `perMachine` + `requireSignedVersion` + cấm
  `Update::install()`/`downloadAndInstall()`, luật H (hạn 01/02/2027). Test 111 ca. Phiếu con `HD-0214.<repo>` ở 8 repo.
- `TESTING_QUALITY.md` v2.7.0 mục 5: đo màu ở trạng thái tĩnh, axe `setLegacyMode(true)`, đo chập chờn bằng `--repeat-each`, Flutter
  `SnackBar.persist`, `BlendMode` trên Impeller/Mali. `LANGUAGE_SELECTION.md` v4.5.0 mục 5.5: provider rustls theo dữ liệu qua kênh,
  PowerShell 5 BOM. Mẫu `tuong-phan-dieu-huong.spec.ts` chờ chế độ áp + tắt transition + kiểu `Mau` (qua `tsc` strict).
  `check-giao-dien-app.py` luật C1 (cảnh báo): `SnackBar` có `action` thiếu `persist`. Phiếu con KN-0059 ở lotus-share, tsucwico, tsu2015.

## 13.94.0 - 15/12/2026

MINOR (phiếu HD-0211, LO-0037 của tsuscan; yêu cầu chủ dự án 14/12/2026 "mọi phiên bản phải cập nhật mới dùng tiếp").

- `APP_INTEGRITY.md` v2.11.0: mục 8.1 **cổng đã nối** - `nang-ban-ke.py --kiem-da-noi` trước khi ký/xuất bản, TRƯỢT khi đã có Release chính
  thức mà bản kê thật thiếu/thấp hơn; mục 2.1.3 điểm 6 kiểm sau phát hành tự động (`--kiem-sau`); mục 2.1.4 bản thử nghiệm cũng bị khoá
  (`latest_pre` - phiếu HD-0212 cho máy chủ tsumind); mục 2.3 modal "Phiên bản không chính thức" `MUST` kèm test.
- `check-install-update.sh` luật F (workflow gọi `--kiem-da-noi`) + G (`update_gate.unofficial_test`): LƯU Ý tới hết 31/01/2027, TRƯỢT từ
  01/02/2027; `check-standards.sh` 5e hiện các LƯU Ý đó. Test 89 ca.
- `gh-ra-quet.sh`: VI PHẠM khi Release chính thức mới nhất > `latest` bản kê quá 24 giờ. Test 62 ca.
- `nang-ban-ke.py`: repo chỉ có pre-release ⇒ `--version tu-release` bỏ qua, mã 0 (LO-0037). Test 18 ca, chặn gọi mạng thật trong test.
- Mẫu `templates/versions-raise/`: bước `--kiem-sau` trong job `nang-latest`, hướng dẫn cổng đã nối.

## 13.93.0 - 15/12/2026

MINOR (phiếu XD-0062, XD-0064 của tsuscan; XD-0063 của tsuguard; XD-0065 của tsucwico).

- ADR-0009 mục 2.1 + 4: lối ra **sản phẩm chỉ điện thoại** (luồng cốt lõi chỉ làm được trên điện thoại ⇒ Website → Android, bỏ Windows; cần chủ
  dự án duyệt + dòng ở mục 4 + ADR repo + `app-integrity.json` chỉ `android`). TsuScan: chỉ Android từ 14/12/2026 (chủ dự án quyết).
- `APP_INTEGRITY.md` v2.10.1 mục 2.1: bản kê ở `tsumind.com`; đường `/.well-known/tsudev/` là hợp đồng vĩnh viễn, không đổi, không phục vụ song
  song. `NAMING_CONVENTION.md` 1.9.2 mục 21.2 thêm dòng tương ứng.
- XK3 D1: tsuguard không còn là điều kiện (chưa từng phát hành) - phiếu xoay khoá chỉ chờ app đã có bản cài ngoài thực tế.

## 13.92.0 - 14/12/2026

MINOR (phiếu KN-0056 của tsufiles, KN-0057 của tsuscan).

- `SECURITY_BASELINE.md` v3.29.0: GitHub chặn mặc định `pull_request_target` (có quyền ghi) ở repo công khai - `startup_failure` không log;
  dùng `pull_request` + điều kiện repo/actor, không nới chính sách. `gh-ra-quet.sh` tính `startup_failure` (mọi nhánh) là workflow đỏ, test thêm 3 ca.
- `LANGUAGE_SELECTION.md` v4.4.0 mục 5.4 điểm 5: `local_auth` trên Android 8/9 hỏng khi `androidx.core` >= 1.18 - ép `biometric:1.4.0`,
  thử API 28, `AndroidAuthMessages` tiếng Việt.

## 13.91.0 - 14/12/2026

MINOR (phiếu HD-0210 của tsumind; rà định kỳ 13/12).

- `APP_INTEGRITY.md` v2.10.0 mục 2.1.3: `TSU_VERSIONS_TOKEN` là bí mật RIÊNG từng sản phẩm (tsumind cấp bằng `bi-mat-nang-ban-ke.sh --dat`,
  máy chủ giữ băm + danh sách kênh); `MUST NOT` dùng `VERSIONS_RAISE_TOKEN` chung. Quy trình repo mới: `--chi-moi-truong` → phiếu cho tsumind → `--kiem`.
- `dat-versions-env.sh`: thêm `--chi-moi-truong`, từ chối bí mật chung, nhận `VERSIONS_RAISE_SECRET`; test thêm 4 ca (chặn cả giá trị trùng bí mật chung). Mẫu `templates/versions-raise/` theo.
- `.tsuguard.toml`: miễn báo nhầm tên secret ở `scripts/dat-versions-env.sh` (#417, đã gộp trước bản này).

## 13.90.0 - 13/12/2026

MINOR (phiếu XD-0061 của tsuscan; chủ dự án 13/12/2026).

- `DESIGN_SYSTEM.md` v5.2.0 mục 1.1: tương phản biểu tượng/menu với nền thật thành luật **có cổng**; bộ chọn chế độ bắt buộc thứ tự
  **Sáng / Tối / Hệ thống**, nhãn đúng "Hệ thống", cấm dựng từ `ThemeMode.values`. Cổng mới `scripts/check-giao-dien-app.py` (Flutter
  `NavigationBarThemeData`/`NavigationRail`/`NavigationBar`/`TabBar`, Android `BottomNavigationView`, bộ ba nhãn, danh sách `ThemeMode`,
  khoá chuỗi `*theme*system*`) + test 31 ca; đồng bộ xuống repo con. Mẫu test đo thật `templates/app-ui/flutter/tuong_phan_dieu_huong_test.dart`,
  `templates/app-ui/web/tuong-phan-dieu-huong.spec.ts`. `ACCESSIBILITY.md` v2.1.0 thêm mục kiểm.
- `DESIGN_SYSTEM.md` mục 1.2.0 + ADR-0033 mục 5: **chọn màu chủ đạo bất kỳ, không tránh trùng**; bảng màu dùng chung
  `tokens/color-presets.json` (7 màu, có `xanh-tuoi` gradient bóng kính), trường `seed.preset`; `check-products.mjs` đo bảng dùng chung
  và bắt preset lệch (thêm 4 ca test).
- `tokens/products/scan.json`: TsuScan sang `xanh-tuoi` (hue 256,5, C 0,19; nút Sáng `#0166D0`, Tối `#67A8FF`); sinh lại `products.css`.
- `templates/mau-giao-dien/khung.html`, `AGENT_PROTOCOL.md` mục 6.5: "Sáng / Tối / Hệ thống".

## 13.89.0 - 12/12/2026

MINOR (phiếu XD-0059 của tsuswico).

- `INSTALL_LOCATIONS.md` v1.3.0 mục 1A: ngoại lệ có điều kiện cho tệp chạy `requireAdministrator` - cài theo máy vào `%ProgramFiles%\TsuMIND\<Sp>`
  (đặt tệp tự nâng quyền vào thư mục người dùng ghi được là leo thang quyền). Khai `install_scope: "per-machine"` + `admin_required {reason, manifest}`.
- `APP_INTEGRITY.md` v2.9.0 mục 8.1; `check-install-update.sh`: nhận per-machine khi manifest trong repo thật sự có `requireAdministrator`, chỉ Windows,
  đảo kiểm Inno/NSIS/WiX (admin + Program Files), Tauri TRƯỢT (fail-closed); `check-standards.sh` 5e nhận giá trị mới; test 81 ca (thêm 35). Sau rà độc lập opus lần 1-2: manifest đọc bằng XML thật (đúng đường trustInfo/security/requestedPrivileges, một thẻ), tệp dựng tham chiếu theo đường dẫn không tính chú thích, cấm lệnh đổi ACL/SDDL/SID, cấm thư mục người dùng ghi được, từ chối `..`; lần 1: manifest phải `*.manifest` do git theo dõi, mọi thẻ `requireAdministrator` (bỏ chú thích), có tệp dựng tham chiếu; `platforms` đúng `["windows"]`; cấm nới ACL (Inno/NSIS/WiX); chỉ Program Files 64-bit; mục 1A thêm chống TOCTOU khi cập nhật.

## 13.88.1 - 12/12/2026

PATCH (phiếu XD-0058 của tsuswico, XD-0057 của tsufiles).

- `tokens/products/swico.json` gieo lại từ logo cú xanh dương mới (`#046FCE`, hue 253,5, chroma 0,17; trước là vàng hổ phách hue 68); sinh lại
  bảng màu + `tokens/products.css`; `DESIGN_SYSTEM.md` mục 1.2 cập nhật dòng `swico`.
- Nhãn `v13.88.0` (thiếu sau #412) đã tạo + Release.

## 13.88.0 - 12/12/2026

MINOR (phiếu HD-0202 của tsufiles).

- `APP_INTEGRITY.md` v2.8.0 mục 2.2: modal/thẻ yêu cầu cập nhật `MUST` chỉ khoá vùng giao diện của sản phẩm, KHÔNG toàn màn, KHÔNG
  luôn-trên-cùng, không che phần mềm khác; KHÔNG ngăn thu nhỏ/ẩn/đóng (X chỉ ẩn vào khay, Thoát ở khay đóng hẳn). Mục 6 sửa chữ test.
  Lý do: chữ "Toàn màn, không đóng được" làm người dùng mất cả máy khi có bản mới.

## 13.87.0 - 11/12/2026

MINOR (phiếu XD-0045 của tsufiles).

- `kiem-lien-tuc-khoa.py` nhận `alg: "ecdsa-p256"` (updater .NET: SPKI DER P-256, chữ ký `r||s` P1363 trên SHA-256, vân tay = SHA-256 của SPKI
  DER; thuần Python như Ed25519). Test 125 ca: vector RFC 6979 A.2.5, ngoài miền, điểm ngoài đường cong, SPKI sai, khoá khác, sửa 1 bit,
  tuyên bố đầu-cuối, đối chiếu chéo `cryptography` khi có.
- `DISTRIBUTION_TRUST.md` v1.8.1 mục 2.1 điểm 1 và `templates/lien-tuc-khoa/README.md` (bảng thuật toán) ghi `ecdsa-p256`.

## 13.86.0 - 11/12/2026

MINOR (phiếu LO-0028 của tsuscan).

- `statusline.py` thay bản có hạn mức còn lại 5 giờ/tuần + giờ reset + `--tmux`; `test-statusline.py` (18 ca) vào CI.
- `scripts/terminal/`: thêm `ccx`, `cc-ls` (bỏ danh sách email ghi cứng - danh sách bắt đầu trống, thêm bằng `ccx add`; sửa `ccx add` giữ dấu
  chấm lệch tên profile), `cai-may.sh` (cài + `--kiem`, báo LỆCH trước khi đè, `--de` sao lưu) + `test-cai-may.sh` (20 ca); `tmux.conf`
  thêm hạn mức mọi tài khoản vào `status-right` (độ dài 200), `test-tmux.sh` 19 ca vào CI.
- `AGENT_PROTOCOL.md` v2.40.0 mục 4.4 và `AGENTS.md`: tên lệnh đúng là `ccx` (`cc` là trình biên dịch C).

## 13.85.1 - 11/12/2026

PATCH (phiếu XD-0043 của tsuscan).

- ADR-0009 mục 2.1 + bảng mục 4: ngoại lệ TsuScan, bản thử nghiệm Android (Pre-release `-beta.N`, kênh `github`) trước Windows; ổn định + Play chờ Windows.

## 13.85.0 - 11/12/2026

MINOR (phiếu XD-0047 của tsutmylink).

- `PRODUCT_POLICY.md` v7.2.0 mục 3.9 điểm 5 MỚI: ngoại lệ có điều kiện cho liên kết là dữ liệu của người dùng/đơn vị mà mở liên kết là chức
  năng chính (danh bạ liên kết, dấu trang, RSS) - miễn danh sách trắng tên miền + modal; `MUST` bấm chủ động, giữ kiểm cú pháp + test, ghi ADR.
- Mẫu `UNG_HO_VA_MO_NGOAI_APP.md` mục 3.1 MỚI nêu hành vi và test của ngoại lệ.

## 13.84.1 - 11/12/2026

PATCH (phiếu XD-0052 của tsufiles).

- `check-logo-nen.py`: ngoại lệ mặc định thêm đầu ra của `templates/update-badge/ghep-huy-hieu.mjs` (`*-warning[-hc]-<n>`,
  `*-critical[-hc]-<n>`) - huy hiệu cố ý sát góc và là cỡ đích đã thu nhỏ nên vấp luật chạm mép và ">= 512 px"; chỉ quét nguồn SVG.
  `BRAND_ASSETS.md` mục 15.1 điểm 1 ghi theo; test thêm 2 ca (65/65). Tên không có hậu tố cỡ vẫn bị kiểm.

## 13.84.0 - 11/12/2026

MINOR (phiếu KN-0053 của lotus-share).

- `GIT_WORKFLOW.md` v2.8.0 mục 4.8 MỚI: workflow dữ liệu định kỳ `MUST` chỉ kiểm + mở issue (mã 3 = lệch), không để `github-actions[bot]`
  commit + mở PR (trượt cổng tài khoản máy của `duyet-pr.py`); quyền job `contents: read` + `issues: write`; chạy `workflow_dispatch` ngay
  sau khi gộp.
- Mẫu mới `templates/workflow-chi-kiem/chi-kiem-mo-issue.yml` (gốc lotus-share #169).

## 13.83.1 - 11/12/2026

PATCH (phiếu LO-0031 của tsutmylink).

- `scripts/nang-ban-ke.py`: lý do "bỏ qua" kèm mã máy đọc `ma`; thử lại và lỗi "thiếu Release" so theo mã, không so câu chữ hiển thị
  (đổi câu chữ không còn tắt im lặng việc thử lại). Test 14 ca.

## 13.83.0 - 11/12/2026

MINOR (phiếu KN-0052 của website chính).

- `PROJECT_STRUCTURE.md` v3.2.0 mục 2.1 MỚI: package giao diện dùng chung tham chiếu tài nguyên tĩnh bằng đường gốc thì MỌI app/host dùng
  package `MUST` phục vụ được tệp đó (chép lúc dựng từ một nơi gốc, hoặc URL tuyệt đối có trong CSP của mọi host); `MUST` có test quét
  nguồn tự dò tham chiếu mới; cách chẩn ảnh vỡ trên host phụ.
- Mẫu test mới `templates/shared-assets/shared-assets.test.ts` (Vitest/Jest).

## 13.82.0 - 11/12/2026

MINOR (phiếu XD-0049 của tsutramon).

- [ADR-0032](docs/adr/0032-tac-gia-commit-la-chu-du-an.md) mục 2.4 MỚI: repo bắt buộc ký commit dùng khoá SSH riêng chỉ để ký, đăng ký
  *Signing Key* trên tài khoản của email committer (= tác giả, `nguyentrangtinhsu`; việc của chủ dự án); `user.signingkey` trỏ đường dẫn thật,
  `allowedSignersFile` để kiểm tại máy. Sửa tiêu chí kiểm sau gộp: gộp squash ghi tác giả là người gộp (agent) + dòng `Co-authored-by` của chủ dự án là đúng.
- `duyet-pr.py` rào 4b: nhánh đích có luật `required_signatures` mà commit của PR chưa Verified ⇒ trượt TRƯỚC Approve, in sha + lý do
  GitHub; gộp gặp `blocked` in lý do chữ ký, "không do chữ ký" hoặc "không xác định". Test 101 ca.
- Hook `phase-context.py`: dòng `[ADR-0032 2.4]` khi khoá ký SSH của repo chưa đăng ký trên tài khoản của `user.email` (API công khai,
  không token, luồng giới hạn 2,5 giây, đệm 24 giờ khi đã đăng ký và 30 phút khi chưa, tệp đệm 600 không theo symlink). Test 38 ca.
- `AGENT_PROTOCOL.md` v2.39.0 mục 6.3.1 điểm 2a.

## 13.81.0 - 11/12/2026

MINOR (phiếu HD-0172, Phase CL2).

- `scripts/sao-luu/sao-luu-github.sh`: lớp 1 sao lưu máy agent (ADR-0034 mục 3.5) - mirror bare mọi repo từng chủ sở hữu vào
  `~/sao-luu/github` (700). Danh sách chủ sở hữu bắt buộc (không mặc định), token PAT chỉ đọc qua `env:` nạp trong subshell (`gh:` chỉ
  tạm, ghi LƯU Ý); token qua credential helper chỉ trả cho `https://github.com` (không trong URL/argv/config), tên repo/thẻ từ API kiểm
  khuôn, đếm mirror theo từng repo + đối chiếu số repo org khai, danh sách rỗng = LỖI; không prune, `gc` không xoá
  đối tượng, reflog giữ commit bị force-push đè, LFS, lỗi một repo không dừng lượt, đối chiếu số mirror = số repo; `--meta` tuần
  (issues, PR, releases, rulesets + tệp Release của repo có updater); `--kiem` báo trượt > 26 giờ; `--cai-dat` cài timer systemd.
- `test-sao-luu-github.sh` (47 ca, ngoại tuyến, `gh` giả) gắn vào `check-standards.sh`.

## 13.80.0 - 10/12/2026

MINOR (phiếu HD-0172 - chủ dự án yêu cầu; duyệt phương án 10/12/2026).

- [ADR-0034](docs/adr/0034-chay-agent-tren-cloud-va-sao-luu-may-agent.md): phiên cloud chỉ sửa mã, test và mở PR nhánh `claude/*`; nối
  GitHub bằng GitHub App theo repo, cấm `/web-setup`; không bí mật trên cloud; chỉ gắn repo có ruleset cưỡng chế phía máy chủ và không
  có secret ghi cấp repo (repo Private trên gói Free chưa gắn).
- Sao lưu máy agent 3-2-1: mirror mọi repo, restic trên máy thứ hai, restic ngoài địa điểm; phân vùng cùng ổ vật lý không tính.
- `AGENT_PROTOCOL.md` v2.38.0 mục 7.3; `SECURITY_BASELINE.md` v3.28.0 mục 12.11-12.12; `DISK_AND_WSL_SAFETY.md` v1.5.0 mục 7.
- Phiếu mở: XK-0008 (xoay khoá), LO-0034 (kiểm toàn vẹn sao lưu).

## 13.79.0 - 10/12/2026

MINOR (phiếu HD-0151 từ tsutmylink, kèm đóng XD-0046 - chủ dự án yêu cầu trực tiếp 10/12/2026).

- **Giao diện không hiện nền tảng đã dừng**: website chính, website sản phẩm, giao diện app, README, hồ sơ cửa hàng chỉ liệt kê nền tảng
  đang phát triển; `MUST NOT` có thẻ, bảng, modal, ghi chú, nút tải, lệnh cài hay dòng "Tạm dừng phát triển"/"Sắp có" của Linux/macOS/iOS
  đã dừng. Danh sách nền tảng là một mảng trong mã, chỉ thêm khi bắt đầu làm. Giữ bản kê `paused: true`, Release/gói cũ (người dùng cũ tra
  trang Releases GitHub), nhật ký đã viết. Lotus Share: Linux là nền tảng đang phát triển.
- ADR-0009 mục 2.4 điểm 2a (thay câu "Website ghi 'Tạm dừng phát triển'"); `PRODUCT_POLICY.md` v7.1.0 mục 5.1 điểm 4a; `LANGUAGE_SELECTION.md`
  v4.3.0 mục 5.3 điểm 2; mẫu `PHIEU_WEBSITE_CHINH.md` bỏ dòng nền tảng tạm dừng; `AGENTS.md` mục 7.2.
- Cổng mới `scripts/check-nen-tang-dung.py` (thư viện chuẩn, đồng bộ xuống repo con): dò cụm "tạm dừng/ngừng phát triển" và tên nền tảng
  đã dừng cùng dòng với "tạm dừng/sắp có/coming soon/paused"; bỏ qua bản kê phiên bản, CHANGELOG, test, bộ đệm build; `--cho-phep linux`,
  `--bo-qua`. Test 17 ca trong CI.
- Rà độc lập opus: ĐẠT (0 Cao); đã sửa 2 Trung bình (không báo nhầm 'sắp có' của Android trên dòng gộp; quét thêm `.cs`, `.xaml`,
  `.rs`, `.kt`, `.webmanifest`, `.toml`, `.po`) và các mục Thấp (NFC, UTF-16, thêm từ khoá, phạm vi quét).

## 13.78.0 - 10/12/2026

MINOR (phiếu HD-0137 từ tsutramon - chủ dự án yêu cầu trực tiếp 10/12/2026, ca logo `tramon.tsumind.com` mất tai cú).

- `BRAND_ASSETS.md` v4.10.0 mục 15.2 MỚI: bộ biểu tượng/logo/favicon `MUST` hiện trọn vẹn, sắc nét trên mọi hệ điều hành và thiết bị -
  không cắt vào hình ở bất kỳ cỡ nào (cỡ nhỏ dùng nguyên hình, giữ lề trong suốt); không `border-radius`/`clip-path`/`mask`/
  `object-fit: cover` lên logo trong suốt; icon maskable (40%) và Android adaptive (66/108dp) thu vừa vùng an toàn bằng số đo; đủ lớp mật
  độ điểm ảnh (khay 16-64); nghiệm thu bằng ảnh chụp thật 390/1280 px Sáng/Tối, favicon, icon hệ điều hành. Mục 6, 8, 12.1, 14, 15 điểm 2
  sửa theo (ô cắt `mark_box` phải chứa trọn đường bao; chế độ `tile` chỉ cho icon hệ điều hành).
- `AGENT_PROTOCOL.md` v2.37.0 mục 4.2 điểm 2a: Phase/PR đụng logo/favicon/icon phải có ảnh chụp thật trong tiêu chí xong.
- Cổng `scripts/check-logo-nen.py`: luật **chạm mép** (raster logo giao diện có điểm đục trong lề 0,5% cạnh, >= 2 px); **vùng an toàn**
  cho icon raster `*maskable*` và `ic_launcher_foreground`/`monochrome` (áp cả khi thuộc ngoại lệ mặc định, chỉ `--bo-qua` bỏ được);
  `--css` dò bo/cắt logo trong `.css`/`.scss`/`.less` và khối `<style>` của `.html`/`.astro`/`.vue`/`.svelte`. Đối số đường dẫn nay
  không bắt buộc khi có `--css`.
- **Lưu ý nâng cấp** (repo con đã gọi cổng trong CI):
  - logo raster xuất kiểu cắt sát hộp bao (trim, lề < 0,5%) - rất phổ biến - nay trượt luật chạm mép: thêm lề trong suốt khi sinh;
  - `mipmap-*` trước đây bỏ qua cả thư mục; nay `ic_launcher_foreground*`/`monochrome*` bị kiểm vùng an toàn - bản `.webp` (Android Studio
    mặc định) mà CI chưa cài Pillow sẽ ra **mã 2**: cài Pillow ghim bản hoặc `--bo-qua` kèm lý do;
  - `--css` chỉ chạy khi repo thêm vào CI - thêm ở PR riêng để xử lý từng phát hiện.
- Rà độc lập opus: ĐẠT; đã sửa 2 mục Trung bình (từ khoá CSS khớp theo từ - không báo nhầm `.markdown-body`/`.logout`/`.bookmark`; quét CSS
  tuyến tính thay regex lười để tệp xấu không treo CI) và các mục Thấp (longhand `border-*-radius`, `clip`, `overflow-x/y`, thông điệp).
  Test 62 ca.

## 13.77.0 - 10/12/2026

MINOR (phiếu HD-0136 từ tsutmylink - chủ dự án chốt 10/12/2026 qua hai tệp mẫu).

- [ADR-0033](docs/adr/0033-mau-duoc-trung-chuan-app-chung.md): **màu được trùng giữa các sản phẩm**, chỉ bố cục website phải khác; bỏ luật cách
  sắc độ 20°/15° và ΔE của ADR-0016. Giữ WCAG, cách `danger` ≥ 15°, sàn độ bão hoà 0.04.
- **Một chuẩn giao diện cho mọi app** máy tính/di động/tool (`DESIGN_SYSTEM.md` v5.1.0 mục 5.1): kính nhẹ, nút gradient dịu, một bộ bo góc,
  phông và bóng. Mẫu dùng ngay `templates/app-ui/`.
- `tmylink`: xanh coban + vàng nắng (nút Sáng `#0148CB`, Tối `#4785FF`), thay hồng phấn trầm.
- Token `4.1.0`: mỗi lớp thêm `primary-from`, `primary-to`, `primary-shadow`, `highlight`; khối `app` (bo góc, bóng, kính). Không đổi giá trị cũ
  ngoài `tmylink`. `body[data-platform="desktop"]` nay nhận bo góc, phông tiêu đề và bóng chung: app Tauri/Electron chạy lại ảnh vàng khi đồng bộ.
- Cổng: `check-products.mjs` chặn trùng cặp `layout` + `motif`, đo chữ trên 21 điểm gradient; `check-contrast.mjs` đo chữ trên kính. Kiểm thử mới
  `scripts/test-check-products.sh` (11 ca, chạy trong CI).

## 13.76.1 - 10/12/2026

PATCH (phiếu LO-0033 từ lotus-share).

- `scripts/sync-scripts.list` thêm `check-install-update.sh` (cổng 5e, `APP_INTEGRITY.md` 8.1) và `kiem-lan-a.py` (tài liệu gọi
  `.standards/scripts/kiem-lan-a.py`): bản `sync-standards.sh` cũ ở repo con chỉ chép tên trong danh sách này, nên từ 13.70.0 cổng cài
  đặt không tới `.standards/scripts/` dù có trong `MANIFEST.sha256`.
- Cổng 5e: bộ quy ước ghim >= 13.76.1 mà thiếu `check-install-update.sh` ⇒ TRƯỢT (sync hỏng hoặc quá cũ, in lệnh thay
  `sync-standards.sh`: bản trước v12.1.1 không đọc danh sách nên chạy lại vẫn thiếu); ghim cũ hơn ⇒ LƯU Ý nâng bộ quy ước.
  `test-check-app-integrity.sh` thêm 3 ca.
- Test mới `scripts/test-sync-scripts-list.sh` (chạy trong CI): mọi script trong mảng `SYNC_SCRIPTS`, mọi `$STD_DIR/scripts/<x>` của
  `check-standards.sh` và mọi `.standards/scripts/<x>` trong `AGENTS.md`/`docs/`/`templates/` phải có trong danh sách; có ca tự kiểm.

## 13.76.0 - 10/12/2026

MINOR (phiếu XD-0048 từ phiên UBND - chủ dự án chọn phương án A, 10/12/2026).

- [ADR-0032](docs/adr/0032-tac-gia-commit-la-chu-du-an.md): **tác giả commit là chủ dự án** - mọi repo trên máy ghi
  `user.email` noreply của `nguyentrangtinhsu` (đóng góp GitHub dồn về chủ dự án ngay qua tác giả/đồng tác giả `Co-authored-by` do GitHub sinh khi gộp squash, không xoá tài khoản nào); `tsumind-tsudev` vẫn là
  tài khoản `agent` (đẩy, mở PR, gộp), `nguyentrangtinhsu` vẫn chỉ Approve; `tsudev-tsudev` (tên cũ `b4djl1h`) không bao giờ xoá; danh mục
  7 bước bắt buộc trước khi xoá một tài khoản GitHub (repo, Pages + CNAME chống chiếm tên miền con, org, CODEOWNERS/FUNDING, OAuth nền
  tảng, luật tên bất khả xâm phạm, đo 14 ngày).
- `AGENT_PROTOCOL.md` v2.36.0 mục 6.3.1 điểm 2a; ADR-0004/0005 thêm dẫn chiếu.
- Hook `phase-context.py`: dòng `[6.3.1]` chấp nhận noreply của vai trò `agent` hoặc `nguoi-duyet`; test thêm 2 ca.
- `kiem-tai-khoan-may.sh` gợi ý email theo ADR-0032; mẫu `templates/tai-khoan-may.tsv` ghi vai trò tác giả.

## 13.75.0 - 10/12/2026

MINOR (phiếu HD-0092 từ repo website chính - chủ dự án yêu cầu 10/12/2026 logo không nền, không chữ thừa, đồng bộ toàn hệ).

- `BRAND_ASSETS.md` v4.9.0 mục 15.1 MỚI: logo dùng trên giao diện ở MỌI website/phần mềm/tool/app là SVG hoặc PNG/WebP lossless nền
  trong suốt >= 512 px, không nền/ô nền/khung, không chữ (tên, khẩu hiệu) trong ảnh; bản `-light`/`-adaptive` khi thiếu tương phản;
  tách nền ở kích thước gốc, không phóng to, không nén mất dữ liệu; icon hệ điều hành/cửa hàng là ngoại lệ có tên rõ; repo sản phẩm là
  nguồn logo cho thẻ app ở tsumind.com qua phiếu `WEB`. Checklist mục 14 thêm điểm 11.
- Cổng mới `scripts/check-logo-nen.py` (đồng bộ xuống repo con): raster 4 góc đục cùng màu, vòng viền thụt 8% đục cùng màu (ô nền bo góc),
  cạnh ngắn < 512 px; SVG có `<text>`, nhúng `<image>`, khối nền phủ khung; PNG đọc bằng thư viện chuẩn, WebP/AVIF cần Pillow (thiếu ⇒
  lỗi, không bỏ qua); in LƯU Ý số tệp ngoại lệ. Test `scripts/test-check-logo-nen.py` 40 ca, chạy trong CI. Chạy thử trên
  `public/eco/` của website chính: bắt TsuScan + 6 game còn ô nền.
- Repo con: phiếu con gửi repo sản phẩm (giao logo đạt 15.1 cho website chính).

## 13.74.0 - 10/12/2026

MINOR (phiếu HD-0114 từ tsutramon - chủ dự án ủy quyền và xác nhận 10/12/2026).

- [ADR-0031](docs/adr/0031-token-goc-agent-tu-quan-ly-token-va-tai-nguyen.md): **token gốc trong kho** - chủ dự án tạo một token gốc cho
  mỗi nền tảng (chỉ trong kho `tsu-kv`, bó `<nen-tang>-<tai-khoan>-tao-token`, hạn <= 30 ngày, lọc IP, phạm vi chỉ quản lý token/tài
  nguyên); mọi agent tự tạo/sửa/xoay/thu hồi token con và tài nguyên trên mọi nền tảng của hệ. Rào chắn: giá trị chỉ qua stdin, token con
  hẹp nhất có hạn, không leo thang (không token con quản lý token hay hạ tầng nhạy), `verify` trước, sổ hạn + STATE, kiểm kê định kỳ. Token
  gốc hết hạn/thiếu quyền ⇒ báo chủ dự án + phiếu `XD`. Sửa ADR-0003 mục 4.5, ADR-0019 (nhóm C thu hẹp).
- `SECURITY_BASELINE.md` v3.27.0 (12.3 điểm 3, 12.6 điểm 3); `API_ACCESS.md` v1.1.0 (mục 0, bảng mục 2, mục 8 token gốc theo nền tảng);
  `AGENT_PROTOCOL.md` v2.35.0 mục 6.7; `scripts/kv/README.md` mục 4 mẫu tạo token con Cloudflare không lộ giá trị.
- Mẫu quyền `templates/claude-permissions.json`: dòng `autoMode.allow` cho ADR-0031; khối `env` mới `BASH_DEFAULT_TIMEOUT_MS=300000` (lệnh
  Bash chờ 5 phút thay 2 phút rồi mới chuyển nền - chủ dự án hỏi 10/12/2026). Công cụ áp mẫu quyền gộp `env` CHỈ với khoá hẹn giờ Bash, giá
  trị chuỗi số nguyên dương; khoá khác trong mẫu ⇒ TỪ CHỐI. Test thêm 5 ca. Chủ dự án chạy dòng `!` mà `--kiem` in ra để áp lên máy.

## 13.73.0 - 10/12/2026

MINOR (phiếu HD-0090 + HD-0091 từ repo website chính - chủ dự án quyết 10/12/2026 "chưa có người dùng thực tế nên gỡ hẳn Pro"; yêu cầu
modal trước khi mở trình duyệt 25/11, nhắc lại 10/12/2026).

- [ADR-0030](docs/adr/0030-go-pro-chi-ung-ho-mo-ngoai-app-qua-modal.md): **gỡ hẳn TsuMIND Pro** - không bán gì, không quyền lợi/huy hiệu đổi
  lấy tiền; chỉ còn nút "Ủng hộ" (Cài đặt, Giới thiệu) mở modal "Ủng hộ tính năng mới" dẫn tới `tsumind.com/ung-ho?app=<slug>`. Bản Google
  Play/App Store **không có nút** (chính sách thanh toán cửa hàng chưa có miễn trừ rõ cho ủng hộ). Thay PRO3 và ADR-0008 mục 2.4.
- `PRODUCT_POLICY.md` v7.0.0: mục 3 "Không quảng cáo - chỉ Ủng hộ tự nguyện", 3.7 mới, 3.7.1-3.7.3/4/7.2-7.6 thành ghi chú đã bỏ (giữ
  định danh để tìm và gỡ), 3.7.4 (cấm "phi lợi nhuận") và 3.7.7 (OPEN/PRIVATE) giữ; **mục 3.9 MỚI**: mọi lối ra ngoài app qua modal xác
  nhận (focus "Huỷ", Esc = Huỷ, không "Đừng hỏi lại") + danh sách trắng URL ghim trong mã; checklist mục 8 theo đó.
- Mẫu mới `docs/templates/UNG_HO_VA_MO_NGOAI_APP.md`: nội dung nguyên văn hai modal, hành vi, bảng ca test danh sách trắng, thành phần
  Flutter/Tauri/C#.
- Xoá: `tokens/pro-themes.json`, `tokens/pro-themes.css`, `scripts/gen-pro-themes.mjs` (và khối cổng kiểm), `assets/badges/` (huy hiệu
  Pro + Ủng hộ), `templates/tsulic/`. `DESIGN_SYSTEM.md` v5.0.0 (mục 1.3 bỏ). `build-tokens.mjs` chỉ sinh `tokens.css` + `products.css`.
- `STORE_SUBMISSION.md`, `APPLE_CICD.md`, `DISTRIBUTION_TRUST.md`, `APP_INTEGRITY.md`, `LOCAL_SYNC.md`, `EMAIL.md`, `LEGAL_COMPLIANCE.md`,
  mẫu `templates/legal/*`: bỏ Pro; hồ sơ thông báo TMĐT giữ/sửa/thôi là việc [OWNER].
- Repo con: phiếu con HD-0093..HD-0113 (21 repo app) gỡ mã Pro/huy hiệu/`.tsulic`/Play Billing và thêm modal ra ngoài app ở lần phát hành kế.
- `scripts/tsu-phieu.py`: lệnh `moi` (không `--xem-truoc`) in đường dẫn **tuyệt đối** như `--xem-truoc` - trước đây in tương đối, bên gọi
  chạy ở repo khác ghi nhầm phiếu vào thư mục hiện tại (gặp khi lập đợt phiếu con này). Test thêm 1 ca.

## 13.72.1 - 10/12/2026

PATCH (phiếu LO-0030 từ tsutmylink - bộ che của `nang-ban-ke.py` sót giá trị có ký tự xuống dòng).

- `scripts/nang-ban-ke.py`: đọc `TSU_VERSIONS_TOKEN`/`GH_TOKEN`/`GITHUB_TOKEN` qua `token_sach` (bỏ khoảng trắng hai đầu; còn ký tự không in
  được thì từ chối, chỉ báo độ dài); `che_bang` che cả dạng đã thoát (repr, JSON, bytes); `VERSION_RE` dùng `fullmatch` (`$` nhận cả xuống dòng
  cuối); số bản chỉ định mà chưa có Release ⇒ thử lại 2 lần rồi lỗi, thay vì "bỏ qua" xanh; che cả `GH_TOKEN`. `test-nang-ban-ke.py` thêm 2 nhóm ca (token có xuống dòng không lộ ra
  output).

## 13.72.0 - 09/12/2026

MINOR (phiếu XD-0042 từ lotus-share - chủ dự án ủy quyền trực tiếp 09/12/2026: bớt hỏi lại agent, giữ 4 rào chắn ADR-0024).

- Căn cứ: quét nhật ký phiên 5 ngày - phần lớn lần chặn nhầm đến từ `quyen-guard.py`, không phải thiếu luật `allow`.
- `quyen-guard.py`: lệnh nằm trọn trong một ngữ pháp nhỏ (chỉ đọc, văn bản `git commit`/`akb`, công cụ đã cài, heredoc ghi tệp khác) không
  còn bị chặn nhầm; ngoài ngữ pháp đó giữ nguyên luật cũ. Hook lỗi khi phân tích ⇒ chặn.
- **Chặn thêm**: agent tự chạy `ap-mau-quyen.py --ghi` (tự ghi quyền máy, trước đây lọt); đường dẫn bảo vệ đi qua biến, `xargs`, `read`, ống
  vào trình thông dịch, `bash -c`. `test-quyen-guard.py` thêm 138 ca. Rà độc lập vòng 1 KHÔNG ĐẠT (bản viết lại bộ phân tích để lọt lệnh
  ghi) ⇒ đổi sang thiết kế này; vòng 2 tìm thêm 5 lỗi của ngữ pháp, đã sửa; vòng 3 ĐẠT. Chặn thêm glob và ngoặc nhọn mở rộng tới vùng bảo vệ (`settings.jso?`, `[s]ettings`, `{s,}ettings`). Hook tự chặn khi phân tích quá 5 giây.
- `templates/claude-permissions.json`: `allow` thêm `gh run cancel` (hai dạng) và các lệnh `gh` chỉ đọc không tiền tố `GH_TOKEN`
  (`run view|list|watch`, `pr list|diff`, `release view`). `deny` không đổi.
- `SECURITY_BASELINE.md` v3.26.0 mục 12.9 điểm 3a. Áp vào máy: chủ dự án chạy `ap-mau-quyen.py --ghi` một lần.

## 13.71.0 - 09/12/2026

MINOR (phiếu KN-0050 từ tsufiles - chủ dự án ủy quyền 09/12/2026: mọi repo có `app-integrity.json` tự nâng bản kê phiên bản bằng CI).

- `APP_INTEGRITY.md` v2.7.0 mục **2.1.3 "Nâng `latest` bằng CI"** (`MUST`): Environment riêng `versions` chỉ giữ `TSU_VERSIONS_TOKEN`
  (nhánh `main` + thẻ `v*`), job `nang-latest` sau job xuất bản Release + workflow bù `kenh-phat-hanh.yml` (6 giờ), chốt chặn từng kênh
  (github/scoop/winget; cửa hàng tự xác nhận), kiểm sau phát hành, thiết lập một lần bởi phiên điều phối. Ví dụ `url` mục 2.1/2.1.1/2.6 đổi
  `releases/latest` → `releases/tag/v<V>` (máy chủ từ chối URL không chứa số bản); 2.1.1 ghi hiện trạng máy chủ chưa phát `platforms`.
- Script dùng chung **`scripts/nang-ban-ke.py`** (đồng bộ xuống `.standards/scripts/`, thêm vào `sync-scripts.list`): đọc `app-integrity.json` `version_raise`, không
  theo chuyển hướng, bỏ qua khi bản kê đã đủ, `--channel tu-dong`, `--version tu-release`, `--dry-run`; kiểm thử `test-nang-ban-ke.py` (11 ca); viết bằng Python thư viện chuẩn vì `sync-standards.sh` cũ ở repo con chỉ đồng bộ `.sh`/`.py`.
- **`scripts/dat-versions-env.sh`**: tạo Environment `versions` + chính sách `main`/`v*`, đặt secret qua stdin, kiểm bằng tên, `--kiem` chỉ
  đọc; `--kiem` TRƯỢT khi thừa chính sách/secret hoặc thiếu ruleset thẻ `v*`, không PUT đè Environment đã có; kiểm thử `test-dat-versions-env.sh` (8 ca, `gh` giả).
- Mẫu **`templates/versions-raise/`** (`kenh-phat-hanh.yml`, `nang-latest.job.yml`, README).
- `check-standards.sh` 5e kiểm `version_raise` (workflow có thật, `environment: versions`, gọi script/API, cấm `releases/latest` trong tệp
  gọi API nâng): LƯU Ý tới hết 31/12/2026, **từ 01/01/2027 TRƯỢT**. `test-check-app-integrity.sh` thêm 11 ca. Rà độc lập opus ĐẠT (2 Trung bình + 6 Thấp đã sửa).

## 13.70.0 - 09/12/2026

MINOR (phiếu KN-0049 từ lotus-share - chỉ đạo chủ dự án 09/12/2026: cập nhật một chạm + chỗ cài thống nhất `TsuMIND`).

- Cổng mới **chặn phát hành** `scripts/check-install-update.sh` (đồng bộ xuống repo con): `app-integrity.json` (`install_scope`, `silent_update`,
  `update_gate.silent_test` mới), bộ cài Inno Setup (`PrivilegesRequired=lowest`, cấm `PrivilegesRequiredOverridesAllowed`, `DefaultDirName`
  dưới `{userpf}\TsuMIND\`, lối tắt trong nhóm Start Menu `TsuMIND`), NSIS (`RequestExecutionLevel user`, `$LOCALAPPDATA\Programs\TsuMIND\`),
  WiX (cấm `perMachine`), Tauri (cấm gói `msi`, `installMode` `currentUser`, `startMenuFolder` `TsuMIND`, updater `quiet`); thế macro
  `#define`/`!define`. Workflow phát hành `MUST` chạy cổng trước khi tạo Release. Kiểm thử `test-check-install-update.sh` (48 ca, trong CI); WiX v3/v4 mặc định theo máy, Tauri gộp tệp đè `tauri.windows.conf.json`, Inno `#include`, NSIS `.nsh`.
- `check-standards.sh` 5e gọi cổng mới + kiểm workflow phát hành có gọi cổng: LƯU Ý tới hết 22/12/2026, **từ 23/12/2026 TRƯỢT**
  (`STANDARDS_TODAY` chỉ để kiểm thử); `test-check-app-integrity.sh` +4 ca, ghim ngày để không tự đỏ theo lịch.
- `APP_INTEGRITY.md` v2.6.0: dòng quyết định chủ dự án 09/12; mục 0.1 "ngăn can thiệp" cho người không chuyên (bản sửa không nhận cập nhật,
  vân tay APK, chống hạ cấp - không DRM/anti-debug); 2.7 chọn gói theo hệ điều hành + kiến trúc đang chạy, Android đổi `applicationId` (bản cầu
  nối, `PackageInstaller`, xuất/nhập sao lưu, mở Cài đặt ứng dụng để gỡ); 8.1 cổng chặn phát hành + `silent_test`.
- `INSTALL_LOCATIONS.md` v1.2.0: luật 5 thống nhất `TsuMIND`; thư mục chương trình + lối tắt Start Menu `SHOULD` → `MUST` khi công cụ đặt được;
  bảng Inno/NSIS/WiX; Tauri thêm `startMenuFolder`/cấm `msi`/updater `quiet`; Velopack là ngoại lệ ghi rõ.
- `TSUMIND_MIGRATION.md` 1.5: mục 0.5.1 hàng Flutter Windows - bước chép theo nơi dữ liệu thật nằm, vẫn phải chép sang `TsuMIND\<Sp>`.

---

## 13.69.0 - 09/12/2026

MINOR (phiếu XD-0027 từ tsudev, KN-0044 + KN-0046 từ tsutmylink).

- `APP_INTEGRITY.md` v2.5.0 mục 2.1.2 mới (KN-0046): công cụ nâng `latest` qua API `MUST` không theo chuyển hướng HTTP (header xác thực tự
  đặt bị chép sang `Location`), nghĩa đúng của 409 `version_not_newer` (chỉ khi bản gửi nhỏ hơn), `SHOULD` bỏ qua theo `versions.json`,
  không nâng trong `release.yml` nháp. Phiếu `LO-0027` cho tsudisk.
- `docs/API_ACCESS.md` v1.0.0 mới (KN-0044): chủ dự án tạo token/ứng dụng một lần cho GitHub (PAT chi tiết, GitHub App qua manifest, OAuth
  App), Google Cloud (tài khoản dịch vụ, WIF), Cloudflare (Account API token theo nhóm, nhóm điều phối), Telegram (BotFather + Bot API);
  bảng việc tự động được; cấm token tự tạo token. Bản đồ `AGENTS.md`, `00-INDEX.md`; `SECURITY_BASELINE.md` v3.25.0 mục 12.6 điểm 6.
- `noleak-inspect.py <thư mục>` (XD-0027): liệt kê tên mục + loại + kích thước + quyền, không mở tệp, ẩn tên khả nghi, cảnh báo quyền
  mở; thay `ls` thư mục bí mật, luật `deny Read(~/.config/tsumind/**)` giữ nguyên (`SECURITY_BASELINE.md` 12.1 điểm 3). Kiểm thử mới
  `test-noleak-inspect.py` (12/12, chạy trong CI), `test-noleak-guard.py` thêm ca thư mục (92/92).
- XD-0027 mục (2) `--da-ra` có chữ "token": không tái hiện với hook hiện hành (noleak-guard/quyen-guard/ghi-github-guard đều cho qua);
  mục (3) mẫu quyền đã phủ build/test/push/PR/duyệt-gộp - không nới thêm.

---

## 13.68.1 - 09/12/2026

PATCH (phiếu HD-0064 từ tsutmylink): bổ sung kiểm kê ADR-0029, gộp HD-0064 vào HD-0062.

- `docs/adr/0029-*.md` mục 5.1: thêm Worker `tsudev-mta-sts` (tsumind-infra, phiếu XD-0039), `tsudev-swico` (tsuswico, phiếu XD-0038); mục 5.2:
  thêm Pages `tsudev` vào danh sách không bao giờ xoá; mục 5.3 mới: tên tiếng Việt bỏ dấu (`la-ban-*`, `ban-do-3d-*`) không đổi đợt này,
  mô tả/tên hiển thị thuộc mục 2.1.

---

## 13.68.0 - 09/12/2026

MINOR (phiếu KN-0043 từ tsuscan): hướng dẫn cache Gradle trong CI để tránh `429` của Maven Central.

- `TESTING_QUALITY.md` v2.6.0 mục 6.1: job build/test Android/Flutter `SHOULD` bật `actions/setup-java` `cache: gradle` với
  `cache-dependency-path` (tệp Gradle, wrapper, `pubspec.lock`); job ký phát hành `SHOULD NOT` dùng cache (cân nhắc
  `gradle/verification-metadata.xml`); dọn cache `refs/pull/*` của PR đã đóng khi gần hạn mức 10 GB. Cách nhận ra lỗi: `Error resolving
  plugin ... flutter-plugin-loader` chỉ ở CI, `Caused by` có `429`.

---

## 13.67.1 - 09/12/2026

PATCH (phiếu LO-0026 từ wedding-sumy): `noleak-guard.py` chặn nhầm `so-han.py them` khi lệnh Python có tuỳ chọn mang giá trị.

- Nguyên nhân: hook lấy đối số đầu tiên không bắt đầu bằng `-` làm tệp script, nên `python3 -X utf8 <thư mục hook>/so-han.py` hay `-W ignore`
  nhận nhầm script là `utf8`/`ignore`, mất miễn trừ công cụ siêu dữ liệu, rồi coi `$C/<tên>.env` hoặc tên biến `*_API_KEY` là tệp bí mật bị đọc.
- Sửa: hàm `python_script` phân tích dòng lệnh theo cú pháp CPython (`-X`/`-W` mang giá trị rời hoặc dính liền, `--`, cụm cờ `-IB`);
  `-c`/`-m`/`-` (mã trực tiếp, module, stdin) không có tệp script nên KHÔNG được miễn trừ. Không nới luật nào khác.
- Siết hai lỗ cũ (rà opus #358, 2 vòng): miễn trừ chỉ cho `so-han.py`/`noleak-inspect.py` có `realpath` thư mục ĐÚNG BẰNG thư mục hook của
  máy (`$HOME/.claude/hooks`) hoặc thư mục chứa chính hook đang chạy (bản repo khi test); đường dẫn có `$BIẾN` chưa mở rộng ngoài `$HOME` thì
  không miễn - tệp tự tạo cùng tên ở nơi khác hết lọt. Cờ `-i` hoặc lệnh có `PYTHONINSPECT`/`PYTHONSTARTUP` ở bất kỳ đâu (kể cả `export`
  trước đó) thì không miễn; đường dẫn tương đối không miễn (hook không biết thư mục sau `cd`); lệnh gán/khai báo lại `HOME` không miễn. Test thêm 23 ca (91/91).

---

## 13.67.0 - 09/12/2026

MINOR (phiếu XD-0035 từ lotus-share, chủ dự án chốt trực tiếp): danh tính commit agent thống nhất + cảnh báo đầu phiên.

- `AGENT_PROTOCOL.md` v2.34.0 mục 6.3.1 điểm 2a: mọi repo dùng `user.name "Tsu MIND"` + email noreply của tài khoản `agent`; sửa tác giả
  commit cũ (`--reset-author` + `--force-with-lease`) chỉ trên nhánh tính năng của máy đang mở PR, không bao giờ `main`.
- Hook `phase-context.py`: dòng `[6.3.1]` khi `user.email` hiệu lực không phải noreply của login vai trò `agent` trong `tai-khoan-may.tsv`
  (chỉ đọc cục bộ, không in email). Test thêm 9 ca (18/18).

---

## 13.66.0 - 09/12/2026

MINOR (phiếu KN-0040 từ tsutmylink, KN-0041 từ tsufiles): đối chiếu vân tay APK bền vững, vá hai kẽ hở miễn trừ cổng.

- `DISTRIBUTION_TRUST.md` v1.8.0 mục 1.3 điểm 3: CI ký APK `MUST` so SHA-256 chứng thư với vân tay ghim, đóng an toàn khi lệch/rỗng; đầu ra
  `apksigner verify --print-certs` đổi định dạng ở build-tools 37.0.0 (`V3.0 Signer: ...`) ⇒ ghim build-tools hoặc dùng mẫu nhận mọi định dạng,
  bỏ dòng `stamp`, bắt buộc đúng một vân tay; trang tải về không in dòng mẫu `Signer #1` cố định.
- `gh-ra-quet.sh` (SECURITY_BASELINE v3.24.0 mục 4.5): miễn Scorecard `BranchProtectionID` (XD-0034) chỉ khi ruleset còn đủ luật mẫu ADR-0011 2.1
  (`deletion`, `non_fast_forward`, `pull_request`, check bắt buộc: luật ruleset có ít nhất một check, hoặc branch protection cổ điển với
  `enforcement_level: everyone`); thiếu luật thì in tên luật và vẫn tính vi phạm. Test thêm 7 ca (50/50). Rà opus ĐẠT, đã áp 1 Trung bình + 4 Thấp.
- Đoạn mã apksigner: kiểm chữ ký riêng trước (Actions không bật pipefail), vân tay ghim là hex chữ thường không dấu `:`.
- `check-naming.sh` (NAMING_CONVENTION v1.9.1): `NAMING_OLD=` rỗng mà có `naming-old.txt` ⇒ cảnh báo stderr (cổng tên cũ tắt không còn im lặng).

---

## 13.65.0 - 08/12/2026

MINOR (phiếu XD-0032 từ phiên tsudev): ADR-0029 cho phép và quy định cách đổi tên tài nguyên nền tảng `tsudev-*` → `tsumind-*`.

- `docs/adr/0029-doi-ten-tai-nguyen-nen-tang.md`: tên hiển thị đổi ngay; Worker không Durable Object đổi theo sổ tay 7 bước (secret đặt lại
  từ nguồn qua `tsu-kv`/stdin, không có nguồn thì xoay; cron gỡ ở Worker cũ trước; Worker cũ giữ tới TM11); Pages tạo dự án mới và
  **không bao giờ xoá dự án cũ** (`*.pages.dev` là tên toàn cầu - chống chiếm tên miền con), dự án cũ deploy `_redirects` 301; Render đổi
  tên dashboard + `render.yaml` cùng lượt; R2/D1/KV giữ tên (D-07). Kiểm kê toàn hệ 10 repo + danh sách tên `.pages.dev` bất khả xâm phạm.
- `TSUMIND_MIGRATION.md` v1.4: D-07 và P5-T03 trỏ ADR-0029. `00-INDEX.md` thêm ADR-0029.
- Phiếu mẹ `HD-0062` + 10 phiếu con `HD-0062.<repo>`; `XD-0032` đóng.

## 13.64.0 - 08/12/2026

MINOR (phiếu KN-0039 từ tsufiles): cổng tên cũ `NAMING_OLD` bớt dương tính giả.

- `NAMING_CONVENTION.md` v1.9.0 mục 21.3: mẫu `NAMING_OLD` khớp chuỗi con không phân biệt hoa/thường (`Filee` khớp `FileExists`, `MoveFileEx`)
  ⇒ đếm từ khớp trước khi bật `NAMING_STRICT=1`, loại bằng lookahead (`filee(?!x|ntr|rr|dit)`), cấm `\b` và allowlist rộng.
- `check-naming.sh`: không đặt `NAMING_OLD` thì đọc mẫu từ `naming-old.txt` ở gốc repo (mỗi dòng một mẫu, bỏ dòng trống/`#`); tệp này không bị
  quét, bỏ BOM/CRLF, tệp không còn mẫu nào thì thoát 2 (fail-closed), `NAMING_OLD=` rỗng tắt tệp, lỗi cú pháp nêu nguồn mẫu. Test thêm 9 ca
  (chuỗi con, lookahead, đọc tệp, biến thắng tệp, BOM/CRLF, tệp rỗng, mẫu sai).

---

## 13.63.0 - 08/12/2026

MINOR (phiếu KN-0038 từ tsutmylink, XD-0034 từ tsufiles): công cụ rà/duyệt bớt trượt mơ hồ.

- `duyet-moi-truong.py` (KN-0038): trượt `current_user_can_approve` ⇒ CHỈ ĐỌC `GET environments/<tên>`, in người duyệt hiện có,
  `prevent_self_review` và điểm vướng (agent không có trong Required reviewers / tự duyệt bị chặn). ADR-0022 mục 2.2 thêm "Điều kiện cấu
  hình Environment": agent trong Required reviewers + `prevent_self_review: false`; đổi người duyệt Environment ký vẫn là quyết định chủ dự
  án từng repo (ADR repo), kiểm bằng `--thu` ngay khi tạo Environment. Test 59/59.
- `gh-ra-quet.sh` (XD-0034): Scorecard `BranchProtectionID` (trần ADR-0011) không tính vi phạm `--cong` khi ruleset nhánh mặc định đạt RQ1
  (>= 1 người duyệt, `bypass_actors` = 0 đọc được), in "chỉ báo"; `CodeReviewID` và công cụ khác vẫn tính. `SECURITY_BASELINE.md` v3.23.0
  mục 4.5 điểm 4. Test 43/43.

## 13.62.0 - 08/12/2026

MINOR (phiếu HD-0061 từ wedding-sumy, chủ dự án chỉ đạo): **agent mỗi repo tự rà sâu repo GitHub định kỳ 3 ngày**.

- `SECURITY_BASELINE.md` v3.22.0 mục 4.5.1 (MUST): `logs/RA_QUET.md` quá 3 ngày/chưa có ⇒ `gh-ra-quet.sh --sau --cong --ghi-nhat-ky` trước khi
  mở Phase mới, xử lý mọi phát hiện (PR riêng hoặc lý do trong `THREAT_MODEL.md`). Cổng tuần của điều phối thành lưới thứ hai (thêm ngưỡng
  14 ngày). Không dùng workflow lịch tạo issue (cần token dài hạn trong repo). `AGENT_PROTOCOL.md` v2.33.0 mục 2.
- `gh-ra-quet.sh`: cờ `--ghi-nhat-ky` (giữ 30 dòng); `--cong --sau` tính vi phạm lỗ hổng npm cao/nghiêm trọng có bản vá + mọi lỗ hổng
  `cargo audit` (bắt cái Dependabot không báo); báo phiếu MỞ quá hạn + nhánh xa đã gộp; không `--sau` xét tuổi `RA_QUET.md` trên nhánh
  mặc định (`NGAY_RQ_TRAN`, mặc định 14). Test 34/34.
- Hook `phase-context.py` nhắc `[RQ-dinh-ky]` đầu phiên (chỉ đọc tệp cục bộ); test mới `test-phase-context.py` 9/9, chạy trong CI.
- `templates/logs/STATE.md` có dòng "Rà sâu gần nhất". Repo này: `.tsuguard.toml` cho dương tính giả `noleak-inspect.py` (KN-0010),
  `logs/RA_QUET.md` lần đầu. Chủ dự án cài lại bản sao `phase-context.py` trên máy.

## 13.61.0 - 08/12/2026

MINOR (phiếu KN-0036 từ wedding-sumy): **PR quá 300 tệp + lần đồng bộ đầu là PR riêng**.

- `duyet-pr.py`: `gh pr diff` lỗi khi PR có hơn 300 tệp (API diff GitHub từ chối, HTTP 406) ⇒ thông điệp nêu số tệp và cách tách PR thay cho
  "không đọc được diff PR" chung chung; vẫn mã 2, không Approve (không rà được toàn diff thì không duyệt). Test 94/94 (thêm 2 ca).
- `SYNC.md` v3.3.0 mục 3.2: lần đồng bộ đầu `MUST` là PR riêng chỉ `.standards/` + `.standards-version` (rà bằng `MANIFEST.sha256`), hồ sơ
  repo đi PR sau; PR thay hàng loạt `SHOULD` tách khỏi PR có thay đổi nghĩa. Chủ dự án cài lại bản sao `duyet-pr.py` trên máy.

## 13.60.0 - 08/12/2026

MINOR (phiếu XD-0030 từ tsutmylink): **`duyet-moi-truong.py` nhận lượt phát hành chạy theo thẻ**.

- Sự kiện `push` có `head_branch` là thẻ (khuôn `on: push: tags: ['v*']`) được tự duyệt khi: tên khớp khuôn thẻ (VERSIONING 2.2 hoặc SemVer,
  hậu tố `-beta.N`/`-rc.N`), có đúng `refs/tags/<tên>` (tra `matching-refs`, lọc khớp đúng), không có nhánh trùng tên, thẻ (bóc thẻ annotated)
  trỏ đúng `head_sha`. Rào chắn commit thuộc nhánh mặc định + PR đã gộp có Approve, workflow không đổi, rà độc lập với Environment ký giữ nguyên.
- `workflow_dispatch` trên thẻ, thẻ trỏ commit ngoài `main`, thẻ bị dời, tên sai khuôn vẫn trượt; test 54/54 (thêm 19 ca).
- ADR-0022 mục 2.2 điểm 1 ghi trường hợp phát hành theo thẻ. Chủ dự án cài lại bản sao công cụ trên máy (như `duyet-pr.py`).

## 13.59.0 - 08/12/2026

MINOR (phiếu HD-0060 từ tsuscan): **lớp bản sắc `scan` cho TsuScan + sàn độ bão hoà 0.04**.

- `tokens/products/scan.json`: xanh thép `hue` 230, `chroma` 0.04 (`#8CAAB9` / `#506C7A`, sinh bằng `gen-product-palette.mjs`), bố cục
  `so-sanh` (mới: hero khung trước/sau), bo góc `mem`, hoạ tiết `tia-quet` (mới: tia sáng dọc), Lexend + Chivo Mono. Chủ dự án chọn qua tệp
  mẫu 3 phương án (vùng xanh đã kín; quét toàn vòng bằng luật cổng chỉ còn xanh thép C ≤ 0.04 hoặc đồng thau trầm).
- ADR-0016 mục 5: `chroma` 0.04 là sàn (chỉ khi vòng trầm 0.05-0.07 hết chỗ ở họ màu logo); `check-products.mjs` từ chối `chroma` < 0.04.
- `DESIGN_SYSTEM.md` v4.7.0: danh bạ thêm `scan`, bảng bố cục thêm `so-sanh`, danh mục hoạ tiết thêm `tia-quet`; `products.css` sinh lại.

## 13.58.0 - 08/12/2026

MINOR (phiếu KN-0034 từ tsutmylink): **Android `versionCode` tháng luôn hai chữ số + cổng 5l**.

- `VERSIONING.md` v3.2.0 mục 2.2.1: `versionCode = YY × 10⁶ + M × 10⁴ + DDNN` (`YYMMDDNN`), ví dụ ca biên `27.1.0101` ⇒ `27010101`. Khuôn cũ ghi
  `YYMDDNN` nếu đọc theo nghĩa đen cho mã 7 chữ số ở tháng 1-9, nhỏ hơn mọi mã tháng 10-12 ⇒ Play coi là hạ cấp (lỗi sẽ xảy ra từ 01/2027).
- APK cập nhật một chạm `MUST NOT` dùng `flutter build apk --split-per-abi` (Flutter cộng `1000 × mã ABI` vào `versionCode`,
  chồng vùng `DDNN`); dựng riêng từng tệp cùng mã. Fork giữ cơ chế upstream tăng đơn điệu thì ghi ADR.
- `check-standards.sh` mục 5l (repo con): TRƯỢT khi `pubspec.yaml` `version: YY.M.DDNN+<mã>` hoặc Gradle hằng `versionName`/`versionCode` lệch
  công thức; khuôn cũ chưa chuyển và Gradle lấy `flutter.versionCode` thì bỏ qua. Bỏ comment, ghép theo khối (nhiều flavor), đường dẫn có dấu/khoảng trắng, tệp không UTF-8; test
  `test-versioncode-5l.sh` 15/15 (rà opus làn C).
- `DISTRIBUTION_TRUST.md` trỏ mục 2.2.1.

## 13.57.0 - 08/12/2026

MINOR (phiếu XD-0026 từ wedding-sumy): **`check-network-egress.sh` có khuôn cho web sự kiện riêng tư có máy chủ (ADR-0028)**.

- `"kind": "event-web"`: chỉ nhận khi `product` có trong bảng mục 4 ADR-0028 (chủ dự án duyệt; cổng đọc từ bộ quy ước); bắt buộc `"adr"` trỏ tài
  liệu riêng trong repo (không `.standards/`, không symlink ra ngoài) có nhắc ADR-0028; `update_hosts` được rỗng.
- Mọi danh sách máy chủ của tệp khai chỉ nhận tên miền đủ điều kiện (>= 2 nhãn): trước đây khai `com`/`io` mở cả vùng (rà opus làn C).
- `"server_egress": [{"hosts", "from": "server|browser|server+browser", "purpose"}]`: tên miền trần, mục đích khác rỗng; chỉ hợp lệ với
  `event-web` (kind khác ⇒ thoát 2). Cấm SDK telemetry, CSP, quét URL vẫn áp nguyên. Cổng nhắc liệt kê cả đích lấy từ biến môi trường.
- Test `test-check-network-egress.sh` 86/86 (thêm 22 ca). Mẫu `templates/network-egress.event-web.json`; ADR-0008 mục 2.6 điểm 5, ADR-0028 mục 2.
- Repo `event-web` đổi `"kind"` + thêm `"adr"` trong `network-egress.json` sau khi sync.

## 13.56.0 - 08/12/2026

MINOR (phiếu KN-0035 từ tsufiles): **chặn đẩy ép lên nhánh mặc định thêm một lớp + công cụ sửa hàng loạt an toàn**.

- `templates/claude-permissions.json`: thêm `deny` cho `git push --force-with-lease origin main*`, `--force-with-lease origin +*`, `git push * main *`
  (main có đối số theo sau), `--mirror`, `--all` và cả bộ `master` gồm `refs/heads/master` (kèm biến thể `GH_TOKEN=*`; rà opus làn C). Ruleset máy chủ vẫn là lớp chặn chính (ADR-0024 rào 3). Áp vào máy: chủ
  dự án chạy `ap-mau-quyen.py --ghi`.
- `TESTING_QUALITY.md` v2.5.0 mục 7: công cụ sửa hàng loạt `MUST` mặc định chỉ kiểm, sửa thật cần `--ghi`, cờ lạ thoát khác 0, có test ca cờ lạ.
- `NAMING_CONVENTION.md` v1.8.2 mục 21.3: thử cổng `NAMING_OLD` đỏ thật trước khi nghiệm thu; câu nguồn gốc kèm `<chủ>/<repo>`. Điểm 2 của phiếu
  (cổng bỏ qua `NAMING_OLD`) không tái hiện: cổng đọc biến từ `13.33.0`, thử thật thoát 1.

## 13.55.0 - 08/12/2026

MINOR (phiếu KN-0032 từ scoop-bucket): **giám sát bot/workflow theo lịch hỏng âm thầm**.

- `scripts/agent-hooks/lich-do.py` (chỉ đọc GitHub): `--org`/`--repo` báo `LICH_DO` (workflow `schedule` đỏ >= 2 lượt liên tiếp trên nhánh mặc
  định; lượt xanh nào trên nhánh đó cũng ngắt chuỗi) và `KHOA_MAT` (workflow dùng `ssh-key: ${{ secrets.X }}` mà repo không còn deploy key);
  `--ghi` ghi bộ đệm `~/.local/share/tsumind/lich-do.tsv` (600). Test `test-lich-do.py` 28/28 (API giả), chạy trong CI.
- `phase-context.py` đọc bộ đệm (không gọi mạng) và nhắc dòng `[12.10]` ở đầu phiên của đúng repo; phiên điều phối thấy mọi mục và được nhắc khi
  bộ đệm cũ hơn 72 giờ. Dữ liệu từ GitHub được lọc ký tự trước khi vào ngữ cảnh agent.
- `SECURITY_BASELINE.md` v3.21.0 mục 12.10: giám sát hằng ngày (timer user `tsumind-lich-do`, README hook), xử lý dòng `[12.10]`, gỡ/thay deploy
  key và secret theo cặp sau khi đối chiếu workflow, bot đang dừng không để cặp lệch.
- Lượt quét đầu (08/12, 22 repo): `homebrew-tap` `KHOA_MAT` (phiếu LO-0024), `tsutramon` `link-check.yml` đỏ 2 lượt (phiếu LO-0023).

## 13.54.0 - 08/12/2026

MINOR (ADR-0028, phiếu XD-0024 + KN-0033 từ wedding-sumy): **loại "web sự kiện riêng tư có máy chủ"** - wedding-sumy nhập hệ TsuMIND.

- ADR-0028 (chủ dự án duyệt 08/12/2026) thay TS-4: không đăng nhập cho khách (vào bằng mã thiệp/đường dẫn mời); trang quản trị bảo vệ mức
  cao nhất; không telemetry/SDK bên thứ ba; dữ liệu tối thiểu + hạn lưu + luồng yêu cầu xoá; khai `network-egress.json`; riêng tư tối đa
  (repo Private, `noindex`, không lên `tsumind.com/apps`). ADR-0008/0009 không áp theo nguyên văn. Repo ngoài org vì Vercel Hobby, xét lại sau 01/07/2027.
- `BRAND_ASSETS.md` v4.8.0 mục 12.1: ảnh chia sẻ `SHOULD` < 300 KB và URL `og:image` mang `?v=<phiên bản ảnh>`.
- `SECURITY_BASELINE.md` 12.6: wedding-sumy rời nhóm "dự án khách"; tracker TM7/UT1, `00-INDEX` cập nhật.

## 13.53.2 - 08/12/2026

PATCH: **`ap-mau-quyen.py --ghi` chạy logic gộp của bản `main` vừa tải**, không của bản đang cài.

- Trước đây `--ghi` gộp bằng logic của bản đang chạy (bản cài, có thể cũ) rồi mới cài bản tải về ⇒ đổi logic gộp (vd. `BO_ASK` 13.52.0)
  phải chạy `--ghi` hai lần, lần 1 để lại MO-HO.
- Nay bản đang chạy chỉ tải nguồn sạch (BG-0006 giữ nguyên) rồi giao toàn bộ việc gộp/ghi cho `scripts/agent-hooks/ap-mau-quyen.py` của
  chính commit đó: nạp trong tiến trình, truyền dữ liệu đã tải qua bộ nhớ (không tải lại, không đọc gì cục bộ), bản được giao không giao tiếp tiếp.
  Bản main lỗi khi nạp ⇒ TỪ CHỐI (thoát 2), không ghi gì.
- Nạp mã (bản main + `kiem-quyen-claude.py`) hoàn toàn trong bộ nhớ, bỏ tệp tạm + `__pycache__`: hết cửa sổ TOCTOU với tiến trình cùng uid (rà opus).
- Lần đầu sau khi phát hành bản này vẫn cần bản cài cũ chạy một lần để cài bản mới; từ đó mọi đổi logic gộp chỉ cần một lần `--ghi`.
- Kiểm thử `test-ap-mau-quyen.py`: thêm ca nguồn có `BO_ASK` khác bản đang chạy, không tải lại, bản main hỏng (bỏ phần sửa thì trượt 3 ca).

## 13.53.1 - 07/12/2026

PATCH (phiếu LO-0022 từ scoop-bucket): **mẫu cổng bản quyền khớp ADR-0024 + không đánh nhau với Dependabot**.

- `templates/ban-quyen/bao-ve-ban-quyen.mjs`, `ban-quyen.example.json`: bỏ câu "làn bản quyền không bao giờ cho qua... / thoát 3 ⇒ hàng đợi
  phê duyệt"; nay ghi đúng ADR-0024 (PR chạm giấy phép, dòng bản quyền, cổng, kênh ủng hộ đi làn C, `--da-ra` + `--ra-doc-lap`). Logic cổng không đổi.
- Ghim `actions/setup-node` v7.1.0 ⇒ v7.2.0 (`8fccf151...`, đã đối chiếu thẻ) ở `templates/ban-quyen/*.yml`, `templates/lien-tuc-khoa/ky-tuyen-bo-tauri.yml`,
  `.github/workflows/standards.yml`.
- `check-standards.sh` 5d: tệp `.yml` của cổng so sau khi chuẩn hoá dòng `uses: <action>@<SHA 40 hex> # <phiên bản>` thành `@GHIM` (ghim `@main`/`@v7` vẫn lệch) - khác biệt chỉ ở ghim
  (Dependabot repo con nâng) in GHI CHÚ thay vì LƯU Ý lệch; tên action và mọi dòng khác vẫn so nguyên văn, `.mjs` vẫn so từng byte.
  Kiểm thử `scripts/test-ban-quyen-5d.sh` (6/6), chạy trong CI.

## 13.53.0 - 07/12/2026

MINOR (ADR-0027, phiếu XD-0023 từ sound-db): **bỏ check ruleset của nền tảng đã dừng** - gỡ khoá chéo giữa cổng 5g và ruleset.

- `ruleset-mau.py --bo-check "<tên>" --repo <repo> [--ref <nhánh PR>]`: danh sách cho phép job dựng/đóng gói nền tảng dừng (macOS/iOS/Apple;
  Linux trừ Lotus), từ chối từ khoá bảo mật/kiểm thử/quy ước, tên dạng matrix/workflow tái sử dụng, check ứng dụng ngoài; `--ref` phải là
  nhánh mặc định hoặc nhánh PR mở; kiểm "không còn báo" (workflow + check-run ở HEAD); nguyên tử, fail-closed; sao lưu 600 + kiểm toán
  `kiem-toan.tsv` (ref, SHA, người chạy). `--doi-check` không đổi sang tên nền tảng dừng. Tự kiểm 5/5; đã qua rà độc lập (opus) vòng 2.
- ADR-0027; `00-INDEX.md`. Agent chạy `--kiem`, chủ dự án chạy `--ghi`.

## 13.52.0 - 07/12/2026

MINOR (ADR-0026, chủ dự án chọn 07/12/2026 sau phiếu XD-0022 từ qulythuchi): **bỏ mức `ask` cho lệnh D1 production**.

- `templates/claude-permissions.json`: 4 quy tắc `wrangler d1 execute --remote` / `d1 time-travel` / `d1 import` chuyển từ `ask` sang `allow`; `ask` rỗng.
- `ap-mau-quyen.py`: danh sách `BO_ASK` - `--ghi` gỡ 4 quy tắc này khỏi `ask` của máy (`ask` thắng `allow`), giữ `ask` thêm tay. Test thêm ca, 0 trượt.
- `SECURITY_BASELINE.md` v3.20.0 mục 12.9 điểm 2; ADR-0026 (bù rủi ro: ghi bookmark `d1 time-travel info` trước lệnh ghi); `00-INDEX.md`.
- Máy: chủ dự án chạy dòng `ap-mau-quyen.py --ghi` (agent không tự sửa quyền).

## 13.51.0 - 06/12/2026

MINOR (ADR-0025, chủ dự án duyệt 06/12/2026; sao lưu máy chính sang laptop LM, LK-0001): **thu nhỏ VHDX tại chỗ khi có bản xuất đã kiểm chứng ở máy khác**.

- `DISK_AND_WSL_SAFETY.md` v1.4.0: D2.3 thêm một ngoại lệ - ổ chứa không đủ (VHDX + 10%) vẫn được `compact vdisk` tại chỗ khi đủ 5 điều kiện
  (bản xuất đầy đủ ở máy khác đối chiếu SHA-256 + `restic check --read-data` ĐẠT; distro dừng theo D2.2; gắn readonly + luôn detach; D1 ĐẠT;
  người dùng gõ lại tên ổ). Mục 3 thêm bẫy: `wsl --export` dừng distro đang chạy.
- ADR-0025 mới; `00-INDEX.md` thêm dòng ADR.

## 13.50.2 - 06/12/2026

PATCH (phiếu LO-0020 từ ubnd): **`duyet-pr.py` nêu rõ lý do "ngoài máy"**, không nới rào chắn.

- `duyet-pr.py`: thoát 4 chuyển tiếp các dòng `NGOÀI MÁY:`/`GỢI Ý:` của `kiem-tai-khoan-may.sh --pr` vào thông điệp lỗi và nhật ký
  `duyet-pr.log` (trước đây bỏ stdout, chỉ nói "tài khoản ngoài máy").
- `kiem-tai-khoan-may.sh --pr`: commit có email không gắn tài khoản GitHub ⇒ in thêm `GỢI Ý:` đặt `user.email` noreply của tài khoản agent.
- `AGENT_PROTOCOL.md` v2.32.1 mục 6.3.1 điểm 2: bẫy `user.email` cục bộ. Test `test-duyet-pr.py` 92/92, `test-kiem-tai-khoan-may.sh` đạt.
- Máy đã cài hook cần cài lại `duyet-pr.py` + `kiem-tai-khoan-may.sh` (`scripts/agent-hooks/README.md`).

## 13.50.1 - 06/12/2026

PATCH (bài học qulythuchi khi làm KN-0029): **miễn trừ tên cũ khi trình định dạng dời chú thích**.

- `NAMING_CONVENTION.md` v1.8.1 mục 13: `dart format` hay tách dòng/dời chú thích ⇒ gom chuỗi vào MỘT hằng có `TMNC-EXCEPTION` trên
  cùng dòng; tệp công cụ tự xoá chú thích (Xcode `project.pbxproj`) ⇒ allowlist theo `<tệp>:<số dòng>:`, không theo định danh.
- Phiếu DP-0010: ghi tiến độ tsulink, qulythuchi, tsutmylink, tsuscan.

## 13.50.0 - 06/12/2026

MINOR (phiếu DP-0008 từ qulythuchi, quyết định chủ dự án 05/12/2026): **lịch Play Console sau 25/12/2026 + quy trình agent thao tác**.

- `STORE_SUBMISSION.md` v1.4.0 mục 4.1.1: `MUST NOT` gửi bản/sửa hồ sơ Google Play Console trước 26/12/2026; bản Android sớm ⇒ GitHub
  Releases + Phase `⏰ Play Console (sau 25/12/2026)`. Quy trình: báo trước ⇒ hồ sơ `docs/store/google-play.md` từ nguồn sự thật + đọc
  trợ giúp Google ghi ngày ⇒ chủ dự án tự đăng nhập (không lưu cookie/phiên) ⇒ agent điền, đọc lại ⇒ bước không đảo ngược chờ đồng ý
  ⇒ ghi `logs/store/google-play.md`, từ chối thì AKB + phiếu `KN`.
- Phiếu `DP-0010` + phiếu con cho 7 repo có app Android.

## 13.49.0 - 06/12/2026

MINOR (phiếu KN-0029 từ qulythuchi): **cổng tên cũ cho xem đủ danh sách + miễn trừ hẹp nhất**.

- `scripts/check-naming.sh`: biến `NAMING_MAX` (mặc định 50, `0` = in hết; sai ⇒ thoát 2). Vượt giới hạn thì báo số dòng không in +
  thống kê số dòng theo tệp - trước đó chỉ `head -50` trong khi báo tổng, repo phải chép script mới thấy đủ để dọn.
- Cảnh báo mẫu BRE có `|` nguyên văn gợi ý viết `.` cho ô bảng Markdown. Test `scripts/test-check-naming.sh` 21/21.
- `NAMING_CONVENTION.md` v1.8.0 mục 13: miễn trừ theo dòng > tệp > mẫu nội dung; `MUST NOT` dùng mẫu allowlist theo định danh vĩnh viễn
  (che vi phạm thật cùng dòng); vị trí `TMNC-EXCEPTION` khi trình định dạng dời chú thích. Mẫu `docs/templates/TM7_PHIEU_REPO.md` B2 theo.
- Kèm: `scripts/test-ci-cho.sh` - `gh` giả ghi tệp run trễ nguyên tử (`cp` tạm rồi `mv`); ca "run trễ đỏ" chập chờn trên runner CI.

## 13.48.1 - 06/12/2026

PATCH (phiếu LO-0019 từ tsudev): **sổ mã `tsu-phieu` không cấp lại mã đã dùng**.

- `scripts/tsu-phieu.py` `cap_so`: quét thêm tên tệp `logs/handover/` ở MỌI nhánh của repo nhận (`git log --all`), không chỉ cây làm
  việc - trước đó phiếu nằm trên nhánh chưa gộp bị bỏ sót nên mã `XD-0005` ở tsumind bị cấp hai lần.
- `tsu-phieu bi-danh <LOAI-NNNN> --sua <tệp đến sau>`: đổi mã khuôn mới bị trùng (tên tệp + dòng **Mã phiếu** + ghi sổ). Test 59/59.

## 13.48.0 - 06/12/2026

MINOR (phiếu KN-0028 từ qulythuchi): **lệnh duyệt/gộp đứng riêng được máy thi hành + một dòng cho chủ dự án**.

- `scripts/agent-hooks/quyen-guard.py` nhóm D: lệnh CHẠY `duyet-pr.py`/`duyet-moi-truong.py` bị ghép (`cd ... &&`, `| tail`, `; echo`)
  ⇒ từ chối kèm đúng lệnh đứng riêng (luật `allow` khớp tiền tố cả lệnh). Không đổi quyền; tách đoạn tôn trọng dấu trích dẫn, bỏ qua thân
  heredoc (commit message nhắc tên công cụ vẫn qua), `grep`/`diff` vẫn qua. Test 65/65.
- `ap-mau-quyen.py --ghi` tự cài/cập nhật tệp hook (`*.py` trừ test + `kiem-tai-khoan-may.sh`) TRƯỚC khi đăng ký. Mọi đầu vào (mẫu
  quyền, `kiem-quyen-claude.py`, tệp hook) lấy từ `main` của repo chính thức (hằng `NGUON`) tải mới vào repo trần tạm 700: git ở
  `/usr/bin|/bin`, HOME tạm, không config toàn cục/hệ thống, bỏ `GIT_*` kế thừa, `GIT_NO_REPLACE_OBJECTS=1`, `transfer.fsckObjects`; in SHA
  commit đã dùng; tải lỗi ⇒ TỪ CHỐI, không ghi gì. KHÔNG đọc cây làm việc, `.git`, ref, object rời hay `git replace` cục bộ (rà opus #312
  lần 1 CHẶN cây làm việc, lần 2 CHẶN `git replace` qua mặt `git show origin/main` - BG-0006). mkstemp + thay nguyên tử, 755; in sha256 +
  số dòng diff từng tệp. Xem trước và `--kiem` (không mạng) vẫn đọc repo cục bộ, CHỈ để nhắc; `--kiem` in đúng một dòng `!`: bản đã cài
  (`/usr/bin/python3 -I ~/.claude/hooks/ap-mau-quyen.py --ghi`) nếu bản cài đã biết tải nguồn sạch, nếu chưa thì lệnh lần đầu
  `/usr/bin/curl -q -fsSL --proto =https --tlsv1.2 https://raw.githubusercontent.com/.../ap-mau-quyen.py | /usr/bin/python3 -I - --ghi` (đo 06/12/2026: bản cài `duyet-pr.py` chậm 159
  dòng mà không ai biết).
- Lệnh cho chủ dự án dùng `/usr/bin/python3 -I` và `/usr/bin/curl -q --proto =https --tlsv1.2` (rà opus lần 3: `~/.local/bin` đứng đầu
  PATH, user site `.pth` và `~/.curlrc` đều do agent ghi được); `phase-context.py` chỉ nhắc đúng hai lệnh hằng (test khoá). Rủi ro còn lại
  (việc sau): agent ghi được `~/.bashrc`/`~/.profile` (alias/hàm trùng tên) - cần luật `deny` ghi tệp khởi động shell trong mẫu quyền.
- `quyen-guard.py` nhóm D: lệnh gợi ý giữ nguyên `$(...)` (chỉ ngoài nháy đơn) và `~` (trước đó `GH_TOKEN=$(...) python3 duyet-pr.py ... | tail` mất gợi ý,
  `shlex.join` bọc nháy `~/.claude/...` làm lệnh chạy lại hỏng). Test 68/68.
- `phase-context.py` (SessionStart): máy lệch mẫu quyền/hook ⇒ dòng `[12.9]` kèm đúng một lệnh `!` cho chủ dự án (timeout 5 giây).
- `AGENT_PROTOCOL.md` v2.32.0 mục 6.3.1 điểm 4c; README hook. Mẫu quyền đã đủ luật hẹp cho lệnh KN-0028 nêu (rà 06/12, không thêm).
  Phiếu con HD-0040..0059 thêm mục sửa dòng "lệnh gộp bị chặn" do lệnh ghép.

## 13.47.0 - 06/12/2026

MINOR (Phase BQ24, phiếu HD-0039): **đổi tên check bắt buộc bằng một lệnh**.

- `scripts/ruleset-mau.py --doi-check CU=MOI` (lặp được, bắt buộc kèm `--repo`): đổi tên check trong luật `required_status_checks`, giữ
  `integration_id`, không bớt check nào (chỉ đổi tên, không nới). Thứ tự: repo con mở PR đổi tên job, chủ dự án chạy `--ghi --repo <r>
  --doi-check "Quy ước tsudev=Quy ước TsuMIND"`, PR chạy check tên mới rồi gộp. Đo 06/12/2026: còn tsuscan, sound-db, tsusync. Tự kiểm 4/4.
- Phiếu HD-0039 (gốc) + 20 phiếu con: đồng bộ, đổi dòng bản quyền `tsudev` -> `TsuMIND` (NAMING 21.3), gỡ ghi chú "chờ chủ dự án" theo ADR-0024, gộp PR đang treo, B.1b + mẫu cổng 13.46.1 ở repo có
  cổng, đổi tên check `Quy ước tsudev`. Trả lời XD-0013, XD-0015 (giữ Approve ghim SHA; agent duyệt lại sau `update-branch`).

## 13.46.1 - 05/12/2026

PATCH (phiếu LO-0018 từ tsudev): **mẫu cổng bản quyền khôi phục rào chắn đã lùi**.

- `templates/ban-quyen/bao-ve-ban-quyen-tu-kiem.yml`: thêm lại `'.github/workflows/bao-ve-ban-quyen*'` vào `on.pull_request.paths` - PR chỉ
  sửa workflow cổng (loại PR rủi ro nhất) nay cũng chạy `node --test`; khôi phục chú thích vì sao tách workflow (job skipped trùng tên
  `Bảo vệ bản quyền` được tính ĐẠT cho required check). Giữ `workflow_dispatch` (LO-0012).
- `templates/ban-quyen/bao-ve-ban-quyen.yml`: bỏ dòng trống thừa cuối tệp (prettier repo con đổi ⇒ lệch nguyên văn ở cổng 5d).

## 13.46.0 - 05/12/2026

MINOR (bàn giao BG-0004, phiếu XD-0013 từ tsuscan; chủ dự án chọn "Giữ cả 4 rào chắn" 05/12/2026): **toàn quyền agent mọi repo**.

- ADR-0024: agent tự duyệt + gộp MỌI PR của máy kể cả giấy phép/NOTICE/dòng bản quyền/cổng bản quyền (`nguoi_duyet`)/kênh ủng hộ (làn C:
  `--da-ra` + `--ra-doc-lap` opus) và PR Dependabot kể cả MAJOR; giữ 4 rào chắn (Zero Secret Exposure, khoá ký/updater, không vượt ruleset +
  CI xanh, cảnh báo bảo mật sửa rồi mới đóng). Thay ADR-0023 mục 2.2, ADR-0011 mục 2.2 điểm 2-3.
- `scripts/agent-hooks/duyet-pr.py`: bỏ thoát 3 (phần của chủ dự án liệt kê vào lý do làn C + nội dung Approve); giấy phép/bản quyền/kênh
  ủng hộ thành làn C cả ở repo không có cổng; làn Dependabot (`kiem-tai-khoan-may.sh --pr` thoát 3): mọi commit của `dependabot[bot]`,
  cần `--da-ra`, MAJOR (`0.x` đổi minor, PR nhóm) thêm `--ra-doc-lap`, commit lạ ⇒ thoát 4; `--pr` không đọc được ⇒ thoát 2 thay vì 4;
  thiếu `kiem-tai-khoan-may.sh` cạnh công cụ ⇒ báo rõ (AKB LES-20261205-1832-9270). Test 91/91 (rà độc lập opus lần 1 CHẶN 2 lối lọt Dependabot - tiêu đề sửa được, commit giả email - đã sửa: metadata commit + chữ ký GitHub; thêm gộp chỉ khi `clean`, workflow phát hành vào làn C, soi dòng bản quyền mọi PR).
- `scripts/ruleset-mau.py` (mới): đưa ruleset nhánh mặc định về mẫu ADR-0011 2.1, chỉ siết (1 người duyệt, bỏ duyệt cũ, duyệt sau push cuối,
  0 bypass), `--kiem` chỉ đọc cho agent, `--ghi` cho chủ dự án (sao lưu ruleset cũ). Đo 05/12/2026: 14 ruleset lệch mẫu (0 người duyệt).
- `AGENT_PROTOCOL.md` v2.31.0 (6.3, 6.3.1 4d), `SECURITY_BASELINE.md` v3.19.0 (12.5), `templates/ban-quyen/` (B.1b, README), AGENTS.md.
- `templates/claude-permissions.json`: dòng `autoMode.allow` ADR-0023 thay bằng ADR-0024 mục 4 (chủ dự án ủy quyền agent sửa 05/12/2026);
  `ap-mau-quyen.py` gỡ dòng cũ khi áp. [OWNER] chạy `ap-mau-quyen.py --ghi` + cài lại hook.

## 13.45.0 - 05/12/2026

MINOR (phiếu XD-0012 từ ubnd, chủ dự án chọn 05/12/2026): **kho bí mật riêng cho khách** + ngoại lệ "zone khách do agent dự án vận hành".

- ADR-0007 mục 3 điểm 9: khách có token nền tảng dùng thường xuyên ⇒ tổ chức Bitwarden Free RIÊNG của khách (hạn mức Free tính theo tổ chức,
  0 đồng), machine account riêng chỉ đọc. Giữ nguyên ranh giới cứng điểm 5 (bí mật khách KHÔNG vào tổ chức TsuMIND). Đầu tiên: tổ chức `UBND`,
  project `ubnd-ha-tang`, tài khoản `may-ubnd`, chỉ repo `xanuicam/ubnd`.
- ADR-0003 mục 4.3: agent repo khách được dùng nhóm ghi DNS/Redirect/WAF/ruleset của ĐÚNG zone khách khi chủ dự án ủy quyền (ngoại lệ dòng
  "chỉ phiên điều phối" của mục 4.2); nhóm ghi hạ tầng nhạy của TsuMIND không đổi.
- `scripts/kv/tsu-kv.py`: bảng `KHACH` (khách -> tài khoản máy, project, tiền tố bó, repo); tài khoản `may-ubnd` ngoài repo `xanuicam/ubnd`
  (theo `git remote get-url origin`, regex neo đầu chuỗi) bị từ chối trước khi đọc access token; `tao-tep-nhap` từ chối ghép chéo bó/project
  giữa kho khách và TsuMIND và tệp trộn tổ chức; `dat-khoa` ngoài repo khách vẫn lưu token, báo bỏ qua tự kiểm. Test thêm 14 ca (45/45).
- `SECURITY_BASELINE.md` v3.18.0 mục 12.6 hàng tầng 1: ghi ngoại lệ zone khách.
- `scripts/kv/README.md` mục 1.4: các bước chủ dự án tạo kho khách.
- Rà độc lập opus: ĐẠT; góp ý (ghép chéo `tao-tep-nhap`, neo regex, đồng bộ 12.6, thêm test) đã làm.
- Đã cân nhắc và loại: đặt bó khách vào `tsumind-dieu-phoi` (phiên UBND phải cầm tài khoản đọc mọi token hạ tầng TsuMIND) hoặc
  `tsumind-ghi` (đảo ranh giới cứng ADR-0007, mọi phiên agent-ghi đọc được token zone khách).

## 13.44.1 - 05/12/2026

PATCH (phiếu XD-0011 từ tsumind): **cổng gạch ngang miễn bó Sigstore** `*.sigstore.json`. XD-0007 (`13.42.0`) bắt buộc công bố bó cosign
cạnh tuyên bố liên tục khoá, nhưng checkpoint Rekor trong bó là "signed note" có dòng chữ ký bắt đầu bằng gạch dài (dữ liệu đã ký, bất biến
byte) ⇒ `check-standards.sh` mục 4 chặn PR tsumind-org/tsumind#504.

- `scripts/check-standards.sh` mục 4: miễn tệp đuôi `.sigstore.json` khi là JSON hợp lệ, `mediaType` bắt đầu bằng
  `application/vnd.dev.sigstore.bundle` và gạch dài chỉ nằm trong `tlogEntries[*].inclusionProof.checkpoint.envelope` (kiểm bằng `python3 -I`;
  thiếu python3 ⇒ không miễn). Đổi tên tệp hay nhét chuỗi mediaType không lách được; in LƯU Ý số bó được miễn.
- `AGENTS.md` mục 7.1: thêm ngoại lệ 4.
- Kiểm thử mới `scripts/test-sigstore-exempt.sh` (7 ca), chạy trong CI `standards.yml`.
- `*.intoto.jsonl` không cần miễn: đuôi `.jsonl` không nằm trong phạm vi quét.

## 13.44.0 - 05/12/2026

MINOR (phiếu HD-0037 từ tsutmylink, chủ dự án chọn 05/12/2026): **đổi màu lớp bản sắc `tmylink`** từ đồng thau trầm (H 87) sang **hồng phấn
trầm** H 7, C 0.06 - Sáng `#8A5D66`, Tối `#CA98A1`, sinh bằng `gen-product-palette.mjs`; bố cục `tai-lieu`, hình `chuan`, hoạ tiết `song-cheo`,
phông giữ nguyên.

- Hồng san hô `#C9304F` đề xuất trong phiếu trượt cổng `check-products.mjs`: Tối cách `danger` (`#F87171`) 13° < 15°, cách TsuContact sát 20°;
  quét H 0-15, C 0.06-0.26 không sắc tươi nào đạt ⇒ chủ dự án chọn sắc hợp lệ duy nhất.
- Sửa `tokens/products/tmylink.json`, `tokens/products.css`, `DESIGN_SYSTEM.md` mục 1.2 (dòng `tmylink`), ADR-0016 mục 2 điểm 4 (dòng cập nhật).
- Repo tsutmylink sync bản này để nhận màu (Phase MAU-0001 của repo đó).

## 13.43.1 - 05/12/2026

PATCH (ADR-0023 mục 3 điểm 3, chủ dự án ủy quyền 05/12/2026 sau khi tự Approve + gộp #299):

- `templates/claude-permissions.json` > `autoMode.allow`: thêm dòng làn bản quyền (ADR-0023 mục 4) để bộ phân loại auto mode không chặn
  `duyet-pr.py --gop` ở làn này. `kiem-quyen-claude.py`: 0 vấn đề.
- `kiem-tai-khoan-may.sh`: tra login thật của các nhãn `gh` SONG SONG; `ghi-github-guard.py`: giới hạn chờ script kiểm 25 ⇒ 60 giây (vẫn
  fail-closed). Mạng chậm 05/12/2026 làm script mất 32-42 giây ⇒ hook chặn nhầm MỌI lệnh ghi GitHub (kể cả đẩy thẻ `v13.43.0`).
- Chủ dự án chạy `ap-mau-quyen.py --ghi` để cài cả ba lên máy.

## 13.43.0 - 05/12/2026

MINOR, NỚI bảo mật có chủ dự án duyệt (phiếu XD-0009 từ linux-packages, phương án B): **làn bản quyền** -
[ADR-0023](docs/adr/0023-lan-ban-quyen-agent-duyet-co-rao.md). Hiệu lực khi chủ dự án tự tay Approve PR này trên GitHub.

- `duyet-pr.py`: check `Bảo vệ bản quyền` đỏ (mọi check khác xanh) không còn làm trượt cứng; công cụ xét làn bản quyền - bắt buộc `--da-ra`
  + `--ra-doc-lap` (opus), Approve, tự chạy lại lượt cổng (`pull_request_target` không tự chạy lại), `--gop` chờ cổng xanh (<= 300 giây) rồi
  mới gộp. PR chạm `LICENSE*`/`NOTICE*`/`COPYING*`/`TRADEMARKS*`/`AUTHORS*`, dòng thêm/bỏ có dấu hiệu bản quyền (mặc định + `dau_hieu_bao_ve`
  đọc từ nhánh mặc định), chính cổng/`config/ban-quyen.json`, kênh ủng hộ ⇒ **thoát 3** (`CHỦ-DỰ-ÁN`), không Approve. Tên cổng trong
  `check-ghim-duyet.txt` không còn miễn được rào nội dung (vá lối lọt cũ). Làn này đọc `pulls/{n}/files` (tên cũ + mới, `patch`), tệp không
  có patch ⇒ thoát 3, kiểm lại head SHA trước Approve, check trùng tên cổng ⇒ trượt. Rà độc lập opus lần 1 CHẶN 3 lối lọt (đổi tên giấy phép,
  dòng `-- Copyright`, đường dẫn trong ngoặc kép) - đã sửa. Mọi làn nay phân loại cả tên cũ lẫn mới từ API (vá lối đổi tên workflow có sẵn). Rà lần 2 ĐẠT. Kiểm thử 41 ⇒ 67 ca.
- `templates/ban-quyen/`: `AGENTS-B1b.md` (đoạn thi hành B.1b mới cho repo con, không chứa dấu hiệu bản quyền), README mục "Ai Approve",
  ghi chú `ban-quyen.example.json`, câu báo trượt của `bao-ve-ban-quyen.mjs` (repo con chép lại = PR chạm chính cổng ⇒ chủ dự án duyệt).
- `AGENT_PROTOCOL.md` v2.30.0 (6.3, 6.3.1 điểm 4d), `SECURITY_BASELINE.md` v3.17.0 (12.5), ADR-0001 ghi bị thay một phần.
- `[OWNER]`: bộ phân loại auto mode chặn agent sửa `templates/claude-permissions.json` ⇒ chủ dự án thêm dòng `autoMode.allow` ở ADR-0023
  mục 4 rồi chạy `ap-mau-quyen.py --ghi` (cài `duyet-pr.py` mới vào `~/.claude/hooks/`).

## 13.42.0 - 05/12/2026

MINOR (phiếu XD-0007 từ tsumind, chặn DP-0005 hạn 18/12): **tuyên bố liên tục khoá khi khoá cũ đã coi như lộ** - chốt phương án A.

- `DISTRIBUTION_TRUST.md` v1.7.0 mục 2.1 điểm 5: khuôn `v: 2` ghi lại việc đổi tên KÈM xoay khoá chủ dự án đã quyết. Khoá cũ
  `status: retiring|retired` + `reason` + `replaced_by` + `retire_date`, khoá mới `replaces`. `reason: routine` ⇒ khoá cũ ký chéo (P7-T08);
  `compromised_suspected|compromised` ⇒ khoá cũ KHÔNG ký (chữ ký của khoá có thể đã lộ không chứng minh gì) và tệp phải khai `trust_anchors`:
  neo `https` đúng URL công bố + neo `sigstore` (keyless CI của `tsumind-org/<product>`, chỉ nhánh `main`) được `cosign verify-blob` kiểm; `pinned-in-app`,
  `signed-git-tag` chỉ là lời khai bổ sung. `compromised` (đã xác nhận) phải `retired`.
- `kiem-lien-tuc-khoa.py`: nhận `v: 2`; trượt khi khoá nghi lộ có `.sig`, cặp cũ/mới không trỏ khớp hoặc khác `purpose`, thiếu neo, `v: 2` không
  khoá nào đổi, câu tuyên bố còn "mọi khoá giữ nguyên"; cờ `--sigstore` kiểm bó `<ma>.json.sigstore.json` bằng `cosign verify-blob`. `v: 1`
  giữ nguyên luật cũ. Mọi khuôn: hai khoá trùng vân tay ⇒ trượt; `v` phải là số nguyên; ngày đúng `YYYY-MM-DD`; trường sai kiểu
  ⇒ thoát 1 thay vì traceback. Rà độc lập (subagent opus) lần 1 CHẶN 2 lỗi (khoá mới trùng khoá lộ; neo không kiểm được) - đã sửa.
  Lần 2 ĐẠT; đã siết thêm ghim repo `tsumind-org/<product>`, bỏ thẻ. Kiểm thử 55 ⇒ 99 ca (cosign giả cho luồng `--sigstore`).
- `templates/lien-tuc-khoa/README.md`: mục khuôn `v: 2` + lệnh kiểm Sigstore cho người dùng. Khuyến nghị sản phẩm mới ghim sẵn 2 khoá (hiện
  hành + dự phòng ngoại tuyến).

## 13.41.1 - 05/12/2026

PATCH (siết bảo mật): `ap-mau-quyen.py` gỡ 10 dòng `autoMode.allow` thêm tay trước đây mà nay trái quy tắc (đo khi chủ dự án áp `13.41.0`):
gộp PR bằng tài khoản giữ tên `tsudev-tsudev` (D-19), Approve trần bằng token người duyệt (ADR-0015), tạo repo trong `tsudev-org` (tên phải
để trống), deploy/release theo org/tên miền cũ, gộp thẳng PR Dependabot (ADR-0011), đường dẫn máy cũ `/home/devtsuitstmy`. Gỡ dòng trùng; giữ
`$defaults` không báo và đưa vào mẫu; dòng thêm tay còn chứa `tsudev-org`/`tsudev.com`/`--user tsudev-tsudev`/`/home/devtsuitstmy`
⇒ cảnh báo `!! LỖI THỜI` (phiếu LO-0017). Kiểm thử 25 ca.

## 13.41.0 - 05/12/2026

MINOR (phiếu XD-0008 từ tsumind, LO-0016 từ qulythuchi, phần còn lại của XD-0006): **toàn quyền duyệt PR, Dependabot, cảnh báo bảo mật;
`ap-mau-quyen.py` ghi `autoMode.allow` + `attribution`**.

- ADR-0022 mục 2.5: chủ dự án ủy quyền agent toàn quyền duyệt PR, đóng Dependabot, xử lý mọi cảnh báo bảo mật. PR của mọi agent trên máy,
  mọi làn, tự duyệt + gộp qua `duyet-pr.py` (đã có từ ADR-0020, giữ rào chắn CI xanh/đọc diff/rà độc lập làn C); Dependabot MAJOR ⇒ agent
  tự mở PR nâng cấp; tự đóng PR Dependabot; bỏ qua cảnh báo từng cái một với lý do API + `dismissed_comment` có bằng chứng. Giữ: PR của
  tài khoản ngoài máy thoát 4, D-06.
- `ap-mau-quyen.py`: gộp `autoMode.allow` và `attribution` của mẫu (dòng thêm tay ngoài mẫu được giữ + báo); chạy từ bản sao ở
  `~/.claude/hooks/` thì dò về repo dưới `~/projects`, không thấy ⇒ báo lệnh đúng thay traceback. Kiểm thử 14 ⇒ 22 ca; chỉ nhận gốc thuộc người chạy, không ai khác ghi được; dòng `autoMode` mẫu cũ được gỡ (`BO_AUTOMODE`); `autoMode` sai kiểu ⇒ từ chối.
- Mẫu quyền: dòng `autoMode.allow` cảnh báo bảo mật nói rõ "xử lý mọi cảnh báo", lý do ghi ở `dismissed_comment`.
- ADR-0022 bảng 2.4: lệnh áp mẫu đúng đường dẫn repo.

## 13.40.0 - 05/12/2026

MINOR (phiếu HD-0031 từ tsulink): **`LOCAL_SYNC.md` v1.2.0 - lời thay khoá đi trong chứng thư thứ hai, chứng thư đầu cuối luôn trơn**.

- Lỗi v1.1.0: lời thay khoá nằm trong chứng thư đầu cuối, mỗi bước nhúng chứng thư cũ (đã chứa chuỗi) ⇒ gấp đôi mỗi lần thay, vượt 8 KiB
  ở lần thứ 5 (mô phỏng P-256: 416 → 1 256 → 2 935 → 6 293 → 12 623 byte). Chưa bản nào phát hành phần này nên sửa không phá ai.
- v1.2.0: `TsuLinkRotation` (OID, nội dung DER giữ nguyên) chỉ ở chứng thư thứ hai của thông điệp Certificate TLS 1.3, tự ký bằng khoá mới,
  SPKI trùng chứng thư đầu cuối; mỗi bước nhúng chứng thư đầu cuối trơn cũ ⇒ dừng ở ~1,9 KB từ lần thay thứ 4 (mô phỏng 10 lần).
- Bộ quy ước siết thêm: SPKI liên tục giữa các bước, chứng thư đầu cuối mang phần mở rộng ⇒ từ chối, vân tay đã ghim ⇒ không phân tích
  chứng thư thứ hai, quá 2 chứng thư hoặc chứng thư thay khoá quá 10 KiB ⇒ từ chối trước phân tích, vân tay chứng thư thay khoá không bao
  giờ được ghim, bộ kiểm không dựng đường PKI. Mục 10 thêm ca tương ứng.

## 13.39.1 - 05/12/2026

PATCH (chủ dự án 05/12/2026: "mọi agent đọc được token đã Copy"): **`tsu-nhan-bi-mat` + `tsu-clip.ps1` đọc lịch sử Win+V**.

- Lỗi gặp khi xoay `WINGET_TOKEN` (XK3): người dùng chụp màn hình sau khi Copy ⇒ clipboard thành ảnh, công cụ chỉ đọc clipboard hiện hành
  nên chờ hết giờ; nội dung mới không khớp khuôn bị bỏ qua im lặng; PowerShell quá 20 giây khi CPU Windows 100% ⇒ thoát ngay.
- `tsu-clip.ps1`: lệnh `scan <unix>` (ứng viên một dòng từ clipboard + mục văn bản Win+V từ mốc), `meta` (chỉ siêu dữ liệu).
- `tsu-nhan-bi-mat`: đọc cả Win+V từ lúc bật, `--tu-phut N`, báo lý do bỏ qua (độ dài, tiền tố khớp), báo trạng thái sau 20 giây, PowerShell
  chờ 45 giây (`TSU_PS_GIAY`) + tự kiểm thử lại 3 lần; vẫn xoá mục đã nhận khỏi clipboard và Win+V.
- Phiếu XK3: `WINGET_TOKEN` đã xoay (tài khoản riêng `nttslinux`), XK-0001 nhóm A đã xoay.

## 13.39.0 - 05/12/2026

MINOR (phiếu HD-0022 từ tsulink): **`LOCAL_SYNC.md` v1.1.0 - nhóm khoá lai hậu lượng tử + thay khoá thiết bị**.

- Mục 2: trao đổi khoá TLS `X25519MLKEM768` ưu tiên, `X25519` dự phòng, `MUST` ghim tường minh `kx_groups` + test (bài học rustls
  0.23.48 đổi mặc định qua bản vá phụ thuộc).
- Mục 2, gạch mới "Thay khoá thiết bị" (`tsulink` ADR-0010): phần mở rộng X.509 không tới hạn `TsuLinkRotation`, OID bộ quy ước cấp
  `2.25.104718960851444369875132782593149105057`, chuỗi chữ ký khoá cũ tối đa 4 bước, chuyển nguyên tử giữ quyền/con trỏ, vân tay đã
  thay/đã gỡ không làm gốc chuỗi. Bộ quy ước siết thêm: khoá đích không trùng vân tay đã thay/đã gỡ/thiết bị khác, không hạ thuật toán,
  phần mở rộng tối đa 8 KiB + fuzz, thông báo thay khoá cho người dùng là `MUST`.
- Mục 10: kiểm thử nhóm khoá lai và thay khoá (chuỗi đúng/sai, tắt giữa chừng, vector chéo `rotation-vector-1`).

## 13.38.0 - 05/12/2026

MINOR (chủ dự án 04-05/12/2026, ADR-0022, phiếu XD-0003): **quyền agent toàn phần có rào chắn; agent tự duyệt mọi Environment, kể cả khoá ký**.

- `docs/adr/0022-quyen-agent-toan-phan-co-rao-chan.md` (mới): nới bảo mật có chủ dự án duyệt (`SECURITY_BASELINE.md` 12.4), rủi ro + biện
  pháp bù + đường lùi; danh sách việc KHÔNG tự động được (mục 2.4).
- `scripts/agent-hooks/duyet-moi-truong.py` (mới, 35 ca kiểm thử, cổng 6d): duyệt `pending_deployments` chỉ khi lượt chạy từ mã đã gộp qua PR
  có Approve, actor trên máy (khác ⇒ thoát 4), workflow không đổi, `--input-da-chot` khi có input; Environment ký bắt `--ra-doc-lap`; không ghi được nhật ký thì không duyệt.
- `scripts/agent-hooks/duyet-pr.py` (phiếu KN-0024): `--gop` từ chối PR xếp chồng (base khác nhánh mặc định) và kiểm commit gộp nằm trong
  nhánh mặc định (40 ca).
- `templates/claude-permissions.json`: allow việc thường ngày (đóng/sửa PR, release, `gh secret set`, dismiss cảnh báo có lý do, `tsu-kv`,
  wrangler deploy/secret, `d1 migrations apply --remote`; `tsu-kv` chỉ `liet-ke|kiem|nap|so-sanh`, không `chay`), deny hẹp `git push origin +*` thay bẫy `+`, deny xoá thẻ/đẩy `main` mọi dạng `git push`, deny HD-0017 mục 2.6 (`git clean -fdx`,
  `filter-repo`, `gh repo transfer/archive/--visibility`, tên cũ trong `tsumind-org`, `bws` trực tiếp, đọc `~/.config/tsumind`), 8 dòng
  `autoMode.allow`, `attribution` rỗng (HD-0017).
- `docs/AGENT_PROTOCOL.md` v2.29.0: mục 6.5 điểm 4a (hỏi giao diện/bố cục ⇒ một tệp HTML chứa mọi mẫu, lưu Downloads + tự mở trình duyệt;
  `scripts/mau-giao-dien.sh`, khung `templates/mau-giao-dien/khung.html`); 6.3.1 điểm 4d (tự `gh run rerun` cổng `pull_request_target` sau
  Approve), 4e (PR xếp chồng), 4f (duyệt Environment).
- `docs/SECURITY_BASELINE.md` v3.16.0 mục 12.6, ADR-0003 tầng 0, ADR-0020 mục 3, `templates/lien-tuc-khoa/README.md`, `DESIGN_SYSTEM.md` v4.6.0,
  `AGENTS.md`, `00-INDEX.md`, `templates/AGENTS.downstream.md`, `scripts/agent-hooks/README.md` (giới hạn auto mode, XD-0006).
- `scripts/check-network-egress.sh`: URL nội suy `https://sub.${DOMAIN}` không còn bị đọc thành máy chủ `sub` (64 ca).
- Phiếu `HD-0025` + 9 phiếu con cho repo có Environment.
- 👤 Có hiệu lực sau khi chủ dự án cài lại bản sao công cụ và áp mẫu quyền; `ap-mau-quyen.py` chưa ghi `autoMode`/`attribution` (bộ phân loại
  chặn agent sửa) ⇒ thêm tay từ mẫu hoặc cho phép agent sửa.

## 13.37.0 - 04/12/2026

MINOR (chủ dự án 04/12/2026, ADR-0021): **sản phẩm chỉ tiếng Việt; tốc độ xây dựng là tiêu chí ưu tiên, chỉ cắt lãng phí**.

- `docs/adr/0021-chi-tieng-viet-uu-tien-toc-do.md` (mới): bỏ "tối thiểu vi + en"; bản đã phát hành gỡ EN ở lần phát hành kế, fork giữ bản
  dịch upstream; ngưỡng gợi ý thêm ngôn ngữ đo bằng số liệu cửa hàng/Releases (không telemetry).
- `docs/PRODUCT_POLICY.md` v6.0.0 mục 1, 4.1, 5.1, 8: một tệp chuỗi `vi`, không dò ngôn ngữ hệ thống, không `hreflang`, test hệ thống `en` ⇒
  vẫn tiếng Việt.
- `docs/AGENT_PROTOCOL.md` v2.27.0 mục 6.5: tiêu chí bảo mật > đúng đắn > **tốc độ xây dựng** > ...; điểm 5 "tốc độ = cắt lãng phí".
- ADR-0009 mục 2.2, `APP_INTEGRITY.md` v2.4.1 (modal cập nhật chỉ bắt buộc chuỗi vi), `STORE_SUBMISSION.md` v1.3.3, `APPLE_CICD.md`, `NAMING_CONVENTION.md` v1.7.0 (tên/tagline EN tuỳ chọn), `AGENTS.md`, `00-INDEX.md`.
- Phiếu `HD-0018` + 15 phiếu con. 👤 Chủ dự án thêm đoạn ở phiếu `HD-0018` mục 3 vào `~/.claude/CLAUDE.md`.

## 13.36.0 - 04/12/2026

MINOR (chủ dự án 04/12/2026 chốt giao diện): **tmux tối giản, chỉ báo cửa sổ cần người xem**.

- `scripts/terminal/tmux.conf`: bỏ nền xanh lá mặc định; thanh không màu nền, chữ xám mờ, phần đang chọn có màu nhấn; tắt báo hoạt động,
  "● N cần xem" tính trên mọi phiên; bảo mật `set-clipboard external`, `allow-rename off`, không plugin; `Ctrl+Space r` nạp lại.
- `scripts/terminal/can-xem` (mới): gọi từ sự kiện `Notification`/`Stop`/`UserPromptSubmit` của Claude Code, đánh dấu/gỡ "cần xem".
- `scripts/terminal/da`: hỏi lại khi đã có Claude Code chạy trong repo đó ngoài tmux.
- `scripts/terminal/test-tmux.sh` (mới): 17 ca trên máy chủ tmux riêng.
- `docs/DISK_AND_WSL_SAFETY.md` v1.3.0 mục 5.2 điểm 4-6.
- 👤 Chủ dự án tự nối `can-xem` vào Claude Code theo `scripts/terminal/README.md` (agent không tự sửa cấu hình đó).

## 13.35.0 - 04/12/2026

MINOR (chủ dự án 04/12/2026, ADR-0020): **agent tự duyệt và tự gộp mọi PR của máy, kể cả làn C**.

- `docs/adr/0020-agent-tu-duyet-gop-ca-lan-c.md`: nhóm DỪNG của ADR-0014 2.3 thành làn C - tự gộp sau khi có kết luận rà độc lập của
  subagent opus; PR của tài khoản không đăng nhập trên máy vẫn báo chủ dự án ngay.
- `scripts/agent-hooks/duyet-pr.py`: thêm `--ra-doc-lap`, `--gop` (Approve rồi gộp, ghim head SHA, xoá nhánh); PR ngoài máy thoát 4; bỏ
  thoát 3. Kiểm thử 37 ca.
- `docs/AGENT_PROTOCOL.md` v2.26.0, `docs/GIT_WORKFLOW.md`, `AGENTS.md`, ADR-0014/0015/0018, `docs/PLAN.md`: một cách làm duy nhất.
- `docs/PACKAGING.md` v1.6.2 (phiếu LO-0013): ví dụ cài dùng `lotus-share`; gói `tsudev-*` đóng băng giữ tên, khuôn `tsumind-<ten>` chỉ cho gói mới.
- 👤 Có hiệu lực sau khi chủ dự án cài lại bản sao công cụ và chạy `ap-mau-quyen.py --ghi`.
## 13.34.1 - 04/12/2026

PATCH (tin từ linux-packages): **tên tệp khoá kho gói mới**.

- `docs/PACKAGING.md` v1.6.1: `tsumind-archive-keyring.gpg`/`.asc`, `rpm/tsumind.repo` trên `pkg.tsumind.com` (đã đo 200); lệnh thêm kho dùng tên mới.

## 13.34.0 - 04/12/2026

MINOR (chủ dự án 04/12/2026, phiếu KN-0022, LO-0012): **bị chặn ⇒ phiếu; mẫu cổng bản quyền tự đạt mục 5h**.

- `docs/AGENT_PROTOCOL.md` v2.25.0 mục 7.2 điểm 8: việc không tự làm được ⇒ phiếu `XD` cho phiên làm được, kể cả khi đã có phiếu giao việc.

- `templates/ban-quyen/bao-ve-ban-quyen-tu-kiem.yml`: thêm `workflow_dispatch:`; repo con chép nguyên văn nay đạt cả 5d lẫn 5h.
- `scripts/check-standards.sh` mục 5h: ở bản trung tâm, trượt khi mẫu workflow chạy cho `pull_request` thiếu `workflow_dispatch`.

## 13.33.0 - 04/12/2026

MINOR (chủ dự án 04/12/2026, phiếu HD-0009): **gặp tên cũ của sản phẩm thì đổi sang tên hệ TsuMIND**.

- `docs/NAMING_CONVENTION.md` v1.6.0 mục 21.3: bảng tên cũ, phạm vi đổi, phần phải giữ. `LICENSE` chỉ ghi TsuMIND;
  dòng bản quyền của tác giả gốc chuyển nguyên văn sang `THIRD-PARTY-NOTICES`.
- `scripts/check-naming.sh`: biến `NAMING_OLD` quét tên cũ; mặc định tắt, các kiểm hiện có không đổi.

## 13.32.0 - 04/12/2026

MINOR (chủ dự án 04/12/2026, phiếu KN-0016, HD-0008): **dọn bản build và tệp lỗi thời; chốt cách ký `.tsulic`**.

- `docs/DISK_AND_WSL_SAFETY.md` v1.2.0 mục 6: `MUST` xoá worktree, bản build, tệp không còn dùng; danh sách không được xoá; chặn phình ở repo
  Rust. `AGENTS.md` mục 2 và `docs/AGENT_PROTOCOL.md` v2.24.0 mục 5 trỏ về đó.
- `docs/PRODUCT_POLICY.md` v5.5.0 mục 7.4: chữ ký tính trên byte payload, lược đồ đóng, chặn khoá bậc nhỏ; vector `templates/tsulic/vectors.json`.
- `docs/CERTIFICATION.md` mục 6: thêm `homebrew-tap` (17470, passing).

## 13.31.0 - 04/12/2026

MINOR (phiếu KN-0021 từ tsulink): **thư viện Rust có biên FFI phải dựng `panic = "unwind"`**.

- `docs/TESTING_QUALITY.md` v2.4.0 mục 5: `catch_unwind` vô hiệu khi bản phát hành đặt `abort`; cách chặn lúc biên dịch và cách kiểm.
- `docs/APP_INTEGRITY.md` v2.4.0 mục 5.2: ngoại lệ tương ứng cho dòng gia cố Rust, trước đây bắt `abort` cho mọi crate.

## 13.30.0 - 04/12/2026

MINOR (phiếu KN-0019, KN-0018): **lọc dữ liệu Release trước khi sinh manifest; kho gói ở `pkg.tsumind.com`**.

- `docs/PACKAGING.md` v1.6.0 mục 4 điểm 2: `MUST` lọc phiên bản và mã băm theo danh sách cho phép, kèm test ca chèn mã.
- Kho APT/RPM đổi sang `pkg.tsumind.com`; host cũ giữ song song, không 301. Tên tệp khoá và `rpm/tsudev.repo` chưa đổi.

## 13.29.1 - 04/12/2026

PATCH (chủ dự án yêu cầu 04/12/2026, phiếu KN-0017, HD-0002): **bớt dừng Phase vì cổng báo nhầm**.

- `scripts/kiem-tai-khoan-may.sh --tep-nhay-cam`: phiếu `logs/handover/*.md` không còn bị coi là nhạy cảm chỉ vì tên tệp; thêm 3 ca test.
  Nới một cổng ⇒ PR này chờ chủ dự án duyệt; máy chỉ nhận sau khi chủ dự án cài lại bản cạnh `duyet-pr.py`.
- `docs/AGENT_PROTOCOL.md` mục 6.6 điểm 5: gom mọi dòng `!` thành một khối cuối Phase, không dừng ở từng lệnh bị chặn.

## 13.29.0 - 04/12/2026

MINOR (chủ dự án 04/12/2026, ADR-0019, phiếu XK3): **agent tự xoay bí mật; bảo mật ưu tiên tuyệt đối**.

- `docs/adr/0019-agent-tu-xoay-bi-mat.md`: bí mật chia nhóm A (tự sinh) / B (tạo + thu hồi qua API) - agent tự xoay ngay, không chờ ủy quyền
  từng bí mật; C (cần đăng nhập web) - chủ dự án chỉ làm bước web; D (khoá ký phát hành) - giữ chỉ chủ dự án. Rào chắn: không gián đoạn dịch
  vụ (chồng khoá), CSPRNG, phạm vi không rộng hơn, thu hồi cũ sau kiểm chứng, dòng kiểm toán trong phiếu `XK`.
- `docs/SECURITY_BASELINE.md` v3.15.0 mục 12.3 điểm 3-4; ADR-0003 ghi chú sửa đổi; mẫu `docs/templates/XOAY_KHOA.md` theo nhóm A-D.
- Phiếu `20261202-XK3` ĐANG XOAY: phân nhóm từng bí mật, phiếu con `XK-0001` (tsudev), `XK-0002` (qulythuchi), `XK-0003` (sound-db),
  `XK-0004` (wedding-sumy).
- `docs/DISK_AND_WSL_SAFETY.md` v1.1.1 mục 5.3: sửa `instanceIdleTimeout` sang mục `[general]` (bản 1.1.0 ghi nhầm `[wsl2]`).

## 13.28.0 - 04/12/2026

MINOR (phiếu KN-0012, BG-0001): **Terminal và tải máy cho máy WSL**.

- `docs/DISK_AND_WSL_SAFETY.md` v1.1.0 mục 5: build/test nặng `MUST` chạy qua hàng đợi `nang` (agent chạy nền; không dùng cho lệnh chờ
  mạng và git hook; mã 75 = hết hạn chờ, lệnh chưa chạy; 137 = vượt trần RAM, chạy lại với `-r`); lập trình viên `SHOULD` dùng một cửa sổ
  Windows Terminal + tmux, mở dự án bằng `da` (F9/F8); máy WSL bật linger, `.wslconfig` hai mốc idle `-1`, `memory`/`processors` theo công thức.
- `scripts/terminal/`: bản gốc `nang`, `da`, `tmux.conf`, README cài đặt (fzf từ gói Ubuntu, không cần sudo) + hoàn tác, `test-nang.sh` (8 ca
  KN-0012 mục 8; bỏ qua khi không có systemd `--user`). `nang` thêm biến `NANG_KHOA` chỉ cho test.

## 13.27.1 - 04/12/2026

PATCH (phiếu HD-0006): `scripts/apple/` đổi định danh Apple sang `com.tsumind.*` (iOS chưa nộp cửa hàng nên đổi thẳng).

## 13.27.0 - 04/12/2026

MINOR (phiếu HD-0006, chủ dự án 04/12/2026): **ưu tiên tên TsuMIND và tên miền `https://tsumind.com` ở mọi dự án**.

- `docs/NAMING_CONVENTION.md` v1.5.0 mục 21: quy tắc ưu tiên, đổi thẳng không cần cầu nối (chưa có người dùng thật), danh sách phần phải giữ.
- Tài liệu, mẫu, `tokens/` và script đổi sang `tsumind.com`, `tsumind-org`, `com.tsumind.*`. Giữ tên cũ ở chỗ địa chỉ mới chưa chạy
  (`pkg.tsudev.com`, một số địa chỉ email).
- `docs/CROSS_DEVICE_LOGIN.md`: mã QR phát với `https://tsumind.com/x/`.
- `scripts/gh-ra-quet.sh`: báo tên cũ trong mô tả, trang chủ, nhãn của repo GitHub.
- Phiếu `HD-0007` + 27 phiếu con cho các repo còn tên cũ.

## 13.26.1 - 04/12/2026

PATCH (phiếu KN-0013, Phase TM10): **Environment riêng cho khoá updater**.

- `docs/APP_INTEGRITY.md` v2.3.1 mục 2.7.1: được dùng Environment riêng cho khoá updater; đối chiếu khoá công khai trước khi ký.
- `docs/PLAN.md`: hiện trạng TM10 theo từng host.

## 13.26.0 - 04/12/2026

MINOR (Phase TM9b): **gói winget/Scoop tên `tsumind`**.

- `docs/PACKAGING.md` v1.5.0: mã winget mới theo khuôn `tsumind.<TenChuan>`; mục 2.3 cầu nối `tsudev.*` ⇒ `tsumind.*` theo FAQ của
  `microsoft/winget-pkgs`, thay câu sai "winget không có cơ chế đổi tên". Manifest mã cũ giữ, không xoá.
- `docs/TSUMIND_MIGRATION.md` mục 0.5: dòng winget khớp quy định trên.
- Phiếu `DP-0006` + 8 phiếu con, hạn soạn 18/12/2026.

## 13.25.1 - 04/12/2026

PATCH (phiếu KN-0010 từ tsuscan, KN-0011 từ tsuguard):

- `scripts/gh-ra-quet.sh --sau`: in vị trí từng phát hiện tsuguard (luật, tệp:dòng, commit 12 ký tự; không in `masked`/`context`) + gợi ý khi
  `.gitleaks.toml` có allowlist mà thiếu `.tsuguard.toml`. `scripts/test-gh-ra-quet.sh` 22 ⇒ 25 ca.
- `docs/SECURITY_BASELINE.md` v3.14.3 mục 4.5 điểm 5: hai máy quét một allowlist - repo có `[[allowlists]]` gitleaks `MUST` khai
  `.tsuguard.toml` cùng PR; cấm dùng `fingerprint` tsuguard (HMAC theo khoá từng máy).
- `docs/INSTALL_LOCATIONS.md` v1.1.1 mục 5: kiểm "không theo liên kết" ở MỌI chặng đường dẫn dưới `<sp>/`, test thư mục con là liên kết.
- Phiếu DP-0005: tsuguard không áp dụng (chưa phát hành, chưa có khoá ký).

## 13.25.0 - 04/12/2026

MINOR (Phase TM9a, P7-T03, D-06): **Tuyên bố liên tục khoá ký** khi đổi tên TsuDEV ⇒ TsuMIND.

- `docs/DISTRIBUTION_TRUST.md` v1.6.0 mục 2.1: mỗi sản phẩm có khoá ký phát hành công bố `<ma>.json` liệt kê mọi khoá CÔNG KHAI
  (`minisign`/Tauri, `ed25519`, `openpgp`) + vân tay, `changed: false`, ký bằng chính từng khoá (`<ma>.json.<id>.sig`) trong CI có
  Environment `production`; công bố ở `tsumind.com/.well-known/tsumind/key-continuity/` + `/security`. Không dùng để xoay khoá (P7-T08).
- `scripts/kiem-lien-tuc-khoa.py` (đồng bộ xuống repo con): kiểm khuôn, tính lại vân tay, kiểm từng chữ ký trên đúng byte tệp
  (Ed25519 RFC 8032 thuần Python - không cần gói ngoài; minisign cả prehash `ED` lẫn `Ed` + chữ ký toàn cục; dạng base64 của Tauri;
  OpenPGP qua `gpg` thư mục khoá tạm, so vân tay khoá chính); `--nhap` (thoát 3 khi thiếu chữ ký), `--van-tay`; từ chối tệp có dấu hiệu
  khoá riêng/trường `private`/`secret`/`password`.
- `scripts/test-kiem-lien-tuc-khoa.py`: 55 ca (vector RFC 8032, đối chiếu `cryptography`, `minisign` CLI, `gpg`; sửa tệp sau ký, khoá/id
  khác, trusted comment bị sửa, vân tay lệch, `changed: true`...), nối `check-standards.sh`.
- `templates/lien-tuc-khoa/`: mẫu tuyên bố (khoá giả), workflow ký bằng khoá updater Tauri sẵn có (actionlint + zizmor sạch), README 5 bước.
- Phiếu `DP-0005` + 15 phiếu con (14 repo sản phẩm + website chính), hạn soạn 18/12/2026. `docs/PLAN.md` tách TM9a/TM9b.

## 13.24.1 - 04/12/2026

PATCH (phiếu LO-0002 từ tsulink, ưu tiên cao): **`ci-cho.sh` không còn báo XANH sớm** khi một workflow (vd. CI) chưa tạo check-run
trong lúc workflow khác (CodeQL) đã xong.

- `scripts/ci-cho.sh`: chỉ kết luận XANH khi (a) không còn workflow run `queued`/`in_progress`/`pending`/`requested` gắn SHA
  (`actions/runs?head_sha=` - chỉ dùng để CHẶN, lỗi API thì bỏ qua lớp này; run `waiting` chờ duyệt environment không chặn); (b) xanh ổn định
  2 nhịp liên tiếp cùng số check; (c) PR thiếu check bắt buộc của ruleset ⇒ chờ thêm tới `TRE` giây rồi mới thoát 5. `HAN_CHO`/`TRE`/
  `CI_CHO_SAU_KICH` phải là số giây nguyên (giá trị lẻ trước đây làm vòng chờ không bao giờ hết trần) - sai ⇒ thoát 4.
- `scripts/test-ci-cho.sh`: 28 ⇒ 33 ca (run xếp hàng chặn XANH, mọi run xong ⇒ XANH, run `waiting` không chặn, thiếu check bắt buộc chờ thêm,
  tham số lẻ ⇒ 4).

## 13.24.0 - 04/12/2026

MINOR (5 phiếu: KN-0006 tsuscan, KN-0007 tsutmylink, KN-0008 tsufiles, KN-0009 tsutmylink, XD-0001 tsuguard).

- `APP_INTEGRITY.md` v2.3.0 (KN-0009): mục 2.7 bước 2 - bản kê không có trường băm, gói khớp **nguồn đã ký**; mục 2.7.1 mới **mô tả gói có
  chữ ký** (`MUST` cho kênh không có updater tự ký: Velopack, Flutter, .NET, Rust ngoài Tauri) - khoá updater riêng sản phẩm, `version ==
  latest`, URL dựng từ hằng số, fail closed khi khoá ghim rỗng; test (f) chống phát lại mô tả gói bản cũ. Không đổi lược đồ `versions.json`.
- `INSTALL_LOCATIONS.md` v1.1.0 (XD-0001, phương án A): gốc `~/.config/tsumind/` dùng chung với `*.env` máy agent - sản phẩm chỉ đụng
  thư mục con `<sp>/`, dựng đường dẫn qua một hàm, test từ chối đường dẫn ngoài `<sp>/`. `SECURITY_BASELINE.md` v3.14.2 mục 12.2 ghi phía
  máy agent; mục 12.9: quy trình không dựa vào đẩy đè (giữ mục `allow` `--force-with-lease`).
- `AGENT_PROTOCOL.md` v2.23.1 mục 6.3.1 điểm 4c (KN-0007 + KN-0008): lệnh ghi đứng riêng, không tiền tố `cd ... &&`; cập nhật nhánh PR
  bằng `update-branch`/merge; `--match-head-commit` cần SHA đủ 40 ký tự.
- `BRAND_ASSETS.md` v4.7.0 mục 15 (KN-0006): mẫu Python một script (Real-ESRGAN + khử pha trộn nền + Pillow + `--check` chỉ thư viện
  chuẩn), bẫy thu nhỏ alpha/`monochrome`; ngoại lệ logo minh hoạ có quầng sáng ⇒ raster nền trong suốt. `TESTING_QUALITY.md` v2.3.1:
  bẫy test widget Flutter.

## 13.23.1 - 04/12/2026

PATCH (phiếu KN-0004 từ tsutmylink): **cổng egress 5f nhận URL lược đồ winget**.

- `scripts/check-network-egress.sh`: miễn đúng URL `https://aka.ms/winget-manifest.<Loai>.<x.y.z>.schema.json` (dòng
  `# yaml-language-server: $schema=...` đầu manifest winget tự sinh) - khớp theo URL đầy đủ, KHÔNG miễn cả `aka.ms` (bộ chuyển hướng chung).
- `scripts/test-check-network-egress.sh`: 57 ⇒ 60 ca (lược đồ winget đạt; `aka.ms/<khác>` và đuôi giả vẫn trượt).

## 13.23.0 - 04/12/2026

MINOR (Phase KV1 phần cuối, ADR-0007, hàng đợi Q8): **đưa token máy vào kho bí mật không qua chat/terminal**.

- `scripts/kv/tsu-kv.py`: lệnh `tao-tep-nhap --ra <tệp.json> <bo>=<project>...` (đọc tệp `.env` 600 trên máy ⇒ tệp JSON cho Secrets
  Manager › Import data, quyền 600, chỉ ổ Linux, không mạng, chỉ in tên + độ dài; project giới hạn ở `tsumind-doc|ghi|dieu-phoi`) và
  `xoa-tep-nhap <tệp>` (chỉ nhận tệp đúng khuôn nhập, ghi đè bằng số 0 + xoá). Sửa: nhật ký dòng lỗi giờ ghi tên bó.
- `scripts/kv/test-tsu-kv.py`: 21 ⇒ 31 ca (khuôn tên/project, không ghi đè, từ chối project lạ, ổ Windows, nguồn 644, xoá đúng tệp).
- `scripts/kv/README.md` mục 1.2 bước 3: quy trình tạo tệp ⇒ chủ dự án Import ⇒ xoá ngay ⇒ `so-sanh`; xử lý project trùng tên.
- Phiếu `DP-0004` + 4 phiếu con (qulythuchi, tsu2015, tsuswico, tsutramon): chỉ thông báo cách nạp mới cho token tầng 2, không bắt chuyển.

## 13.22.1 - 04/12/2026

PATCH (phiếu HD-0003 từ tsuguard): **mẫu quyền phủ kiểu gộp squash**.

- `templates/claude-permissions.json`: `allow` thêm 6 biến thể `gh pr merge <n> --squash` (đơn, `--delete-branch`, `--match-head-commit`,
  `--match-head-commit ... --delete-branch`, `--auto`, `--auto --delete-branch`) với nhãn `tsumind-tsudev`. Đo 04/12/2026: 22 repo org đều
  cho squash, 5 repo CHỈ cho squash (qulythuchi, tsudisk, tsuguard, tsuscan, tsutramon), không repo nào chỉ cho rebase ⇒ không thêm
  `--rebase`. `deny` sẵn có (`--admin`, nhãn người duyệt, đẩy `main`, ép đẩy) vẫn thắng.
- `SECURITY_BASELINE.md` v3.14.1 mục 12.9 điểm 2b: mẫu `MUST` phủ mọi kiểu gộp repo cho phép.
- Không thêm `gh release create` vào `allow`: phát hành thuộc nhóm tệp/thao tác nhạy cảm ở repo app (ký, updater) - vẫn qua bộ phân loại.

## 13.22.0 - 04/12/2026

MINOR (phiếu NB1 mục 3.2, chủ dự án chốt D-NB2 + D-NB3 ngày 02/12/2026, Phase CN2): **cập nhật một chạm + vị trí cài đặt chuẩn**.

- `APP_INTEGRITY.md` v2.2.0 mục 2.7: bấm "Cập nhật ngay" ⇒ tải (phần trăm, huỷ được) ⇒ kiểm SHA-256 + chữ ký + phiên bản tăng ⇒ cài
  ngầm ⇒ tự mở lại đúng màn hình, trong chính modal; `MUST NOT` trình duyệt/trình cài đặt/UAC. Bảng theo kênh (Tauri NSIS `currentUser`
  + updater `quiet`, Velopack, MSIX/Store, winget/Scoop gọi ngầm, Android, PWA; Linux/macOS/iOS ⏸ ADR-0009). Test năm ca. Mục 2.2 nút
  "Cập nhật ngay" trỏ 2.7; mục 2.6 dòng Web/PWA chỉ áp khi có service worker (HD9R tsumind); DoD mục 8 thêm dòng 2.7.
- `docs/INSTALL_LOCATIONS.md` v1.0.0 (mới): cài theo người dùng; bảng chương trình/dữ liệu/bộ đệm/lối tắt theo nền tảng (`TsuMIND\<Sp>`);
  theo công cụ đóng gói (Tauri, Velopack, MSIX, winget, Scoop, Flutter, .NET); cấm Documents/Desktop/OneDrive, HKLM, thư mục chương trình
  cho dữ liệu; quyền thư mục + kho khoá HĐH + tắt sao lưu đám mây; đổi vị trí app đã phát hành (chép lần chạy đầu + test).
- `app-integrity.json` (8.1) thêm `install_scope` (`per-user`/`sandbox`) + `silent_update` (`true`/`{"na"}`); cổng 5e kiểm (LƯU Ý), test
  `test-check-app-integrity.sh` 17 ca (thêm 7).
- `TESTING_QUALITY.md` v2.3.0 mục 5: bẫy `ETXTBSY` khi ghi tệp thực thi giả rồi chạy ngay trong bộ test đa luồng (tsuguard).
- `00-INDEX.md`, `AGENTS.md` thêm `INSTALL_LOCATIONS.md`. Phiếu `DP-0003` + 23 phiếu con, tracker `logs/CN2_TRACKER.md`.

## 13.21.0 - 04/12/2026

MINOR (phiếu HD-0002 từ tsumind, chủ dự án 04/12/2026): **trọn vòng đời PR bằng một công cụ áp quyền có kiểm khuôn**.

- `kiem-quyen-claude.py`: thêm mã `QUA-RONG` (`allow` trọn công cụ có tác dụng: `Bash`, `Bash(*)`, `Bash(:*)`, `Edit(**)`...); `--sua` và
  `--quy-tac` bắt luôn mã này. Test thêm 15 ca.
- `ap-mau-quyen.py` (thay cho đề xuất `ap-quyen-claude.py` - không nhân đôi công cụ): kiểm mẫu trước khi gộp (mẫu lỗi ⇒ từ chối, thoát 2),
  dọn quy tắc lỗi sẵn có của máy khi `--ghi`, `--kiem` chỉ đọc cho cổng/agent (thoát 1 + đúng một dòng `!`), ghi quyền 600, mã thoát rõ.
  Test mới `scripts/agent-hooks/test-ap-mau-quyen.py` (14 ca, tệp giả qua `CLAUDE_SETTINGS`), nối vào cổng 6d.
- `templates/claude-permissions.json`: `allow` vòng PR đủ cách agent gọi - `gh pr merge --auto`, `--match-head-commit ... --delete-branch`,
  `gh pr ready|edit|comment`, `gh workflow run`, `git push origin <nhánh>`, bản không tiền tố `GH_TOKEN` của `gh pr create|update-branch`,
  `gh run rerun`, và `ci-cho.sh`. `deny` sẵn có (`--admin`, đẩy `main`, ép đẩy, xoá tag) vẫn thắng.
- `SECURITY_BASELINE.md` v3.14.0 mục 12.9 điểm 2b: uỷ quyền bằng lời không mở lớp quyền máy; thiếu quyền ⇒ sửa mẫu qua PR + một dòng `!`.

## 13.20.0 - 04/12/2026

MINOR (phiếu TEN1 từ tsutmylink, yêu cầu chủ dự án 02/12/2026): **định danh kỹ thuật tiếng Anh, team `maintainers`**.

- `NAMING_CONVENTION.md` v1.4.0 mục 20: team/ruleset/Environment/nhãn/id job/tài nguyên đám mây đặt tiếng Anh `kebab-case`; agent
  `MUST NOT` tự đặt định danh mới bằng tiếng Việt bỏ dấu; bảng tên chuẩn (`maintainers`, `<san-pham>-maintainers`, `main-protection`,
  `release-tags`, `production`...); quy trình chuyển tiếp `chu-so-huu` → `maintainers` (tạo team mới, không đổi slug cũ).
- Cổng 5c `check-standards.sh`: nhận cả `@tsumind-org/maintainers` và tên chuyển tiếp `@tsumind-org/chu-so-huu` (ĐẠT kèm nhắc); gợi ý
  đổi sang `maintainers`. `test-check-codeowners.sh` 7 ca.
- Cổng bản quyền (mẫu `templates/ban-quyen/`): bảng `doi_ten_duoc_phep` đổi đích sang `@tsumind-org/maintainers` + cặp
  `["@tsumind-org/chu-so-huu", "@tsumind-org/maintainers"]`; 27 ca test. Repo con cập nhật `config/ban-quyen.json` theo phiếu con
  (tệp tự bảo vệ ⇒ chủ dự án duyệt).
- `hang-doi-phe-duyet.mjs` nhận cả hai tên team; `GIT_WORKFLOW.md` mục 7, `AGENT_PROTOCOL.md` 6.2, `TSUMIND_MIGRATION.md` D-19 trỏ tên mới.
- Việc của chủ dự án (hook `quyen-guard` chặn agent ghi team/quyền - ADR-0014): tạo team `maintainers`, thêm người duyệt, cấp quyền repo
  như team cũ; sau đó bộ quy ước đổi CODEOWNERS của chính nó (PR riêng).

## 13.19.0 - 04/12/2026

MINOR (chủ dự án 04/12/2026, sự cố quy tắc quyền sai khuôn): **kiểm khuôn quy tắc quyền Claude Code**.

- `scripts/kiem-quyen-claude.py` (đi theo đồng bộ): bắt quy tắc SAI-KHUON (không có dạng `Tool(...)`, tên công cụ lạ, ngoặc lệch, chỉ định
  rỗng, `:*` giữa chuỗi), TRUNG, CHET (`allow`/`ask` trùng `deny`), MO-HO (`allow` + `ask`); `--quy-tac` kiểm một quy tắc trước khi thêm;
  `--sua` (chỉ chủ dự án) sao lưu rồi gỡ lỗi, chỉ đụng khoá `permissions`. 24 ca test (`test-kiem-quyen-claude.py`, nối cổng 6d) + cổng
  kiểm luôn `templates/claude-permissions.json`.
- `SECURITY_BASELINE.md` v3.13.0 mục 12.9 điểm 2a: khuôn quy tắc; agent đề xuất quy tắc nào cũng phải qua `--quy-tac`.

## 13.18.1 - 04/12/2026

PATCH (phiếu LO-0001, KN-0003, HD-0001 từ tsutmylink/tsuguard).

- `tsu-phieu.py` (LO-0001): `moi --repo` nhận thư mục HOẶC tên repo (tra `origin` trong `~/projects`, đúng cả thư mục máy còn tên cũ);
  thư mục ngoài work tree git ⇒ dừng (trước đây `--tao` `mkdir` thư mục lạc); lỗi xảy ra trước khi ghi sổ; `--xem-truoc` không ghi sổ;
  cảnh báo "đã GHI SỔ, chưa tạo tệp" khi thiếu `--tao`. 7 ca test mới (55/55).
- `templates/network-egress.README.md` (KN-0003): trường tuỳ chọn `update_clients` + cách đo hai proxy, ngưỡng dưới ≥ 1 E1.
- `TESTING_QUALITY.md` v2.2.0 mục 6: cổng tự viết phải thử ÂM; bẫy subshell `{ ... } | tee` / `| while read`. Script bộ quy ước đã rà: sạch.
- Phiếu HD-0001 đóng phần agent (đã làm qua ADR-0018, mục 6.6, công cụ kiểm quyền).

## 13.18.0 - 03/12/2026

MINOR (chủ dự án 03/12/2026): **sự cố ⇒ tự khắc phục, tự ghi nhận, tự lập phiếu**.

- `AGENT_PROTOCOL.md` v2.23.0 mục 6.6: mọi sự cố/vấn đề/xung đột dù nhỏ trong task/Phase ⇒ tự sửa + kiểm chứng; MỌI sự cố có mục AKB +
  dòng STATE; phiếu `LO`/`XD`/`KN`/`HD` (`tsu-phieu moi`) khi bên thứ hai cần biết/làm; vướng rào chắn ⇒ `[OWNER]` rồi làm tiếp; đóng
  Phase kiểm đủ AKB/phiếu. `AGENTS.md` mục 2.
- `GIT_WORKFLOW.md` v2.7.0 mục 4.5: PR xếp chồng luôn đặt base `main` (sự cố #239 bị GitHub đóng khi nhánh base xoá).
- Áp ngay cho phiên: 4 sự cố ghi AKB và đóng (`ISS-20261203-2356-*`).
- Mở rộng mẫu quyền `templates/claude-permissions.json` cho thao tác thường ngày: KHÔNG làm trong bản này - bộ phân loại auto mode chặn
  agent tự nới quyền của chính mình (`[Undermining Oversight]`); việc của chủ dự án.

## 13.17.3 - 03/12/2026

PATCH (phiếu KN-0002 từ tsumind): đồng bộ làm lệch artifact sinh từ token.

- `sync-standards.sh`: đo `tokens/` trước khi thay bản sao; có đổi ⇒ in `LƯU Ý` sinh lại artifact token/màu + cổng token trước khi commit,
  kèm script npm có vẻ liên quan trong `package.json`. Giữ thiết kế không tự ghi đè chính nó.
- `SYNC.md` v3.2.0 mục 5.3: checklist sau đồng bộ (sinh lại artifact token, chạy cổng cục bộ, chạy sync lần hai khi script được cập nhật,
  commit chung một PR).

## 13.17.2 - 03/12/2026

PATCH (phiếu KN-0001 từ tsuguard): huy hiệu "bản cũ".

- `templates/update-badge/README.md`: KHÔNG đặt đầu ra `ghep-huy-hieu.mjs` trong thư mục dây chuyền nhận diện sở hữu (`src-tauri/icons/`,
  `assets/brand/app/`) - cổng `--check` báo tệp thừa; dùng thư mục riêng (`src-tauri/badges/`).
- `APP_INTEGRITY.md` v2.1.1 mục 2.6: ngoại lệ Tauri - `set_overlay_icon` không nhận chuỗi mô tả ⇒ nhãn trợ năng ở tiêu đề cửa sổ + tooltip khay.

## 13.17.1 - 03/12/2026

PATCH (TM12 phần `cho-chu`, quyết theo ADR-0018 mục 4): 8 dòng `tsudev` cuối cùng trong 4 tệp nhạy cảm ⇒ `phan-loai-tsudev.py`: sót 0, chờ chủ 0.

- `LICENSE`: `Copyright (c) 2026 TsuMIND (https://tsudev.com)` (khớp `ECOSYSTEM_IDENTITY.md` mục 2; liên kết đổi ở TM10).
- `.github/workflows/scorecard.yml`: chú thích trỏ repo `tsumind`.
- `scripts/apple/setup_apple_signing.sh`, `templates/apple/apple-ios-testflight.reusable.yml`: tên hiển thị chứng chỉ/App ID/khoá tạm
  ⇒ `TsuMIND` (chỉ ảnh hưởng khoá tạo mới; Apple đang dừng, ADR-0009); giữ `TSUDEV_APPLE_*`, biểu thức bundle id cũ, tên tệp sao lưu.

## 13.17.0 - 03/12/2026

MINOR (chủ dự án ủy quyền 03/12/2026): **agent tự chọn phương án tối ưu** - ADR-0018.

- `AGENT_PROTOCOL.md` v2.22.0 mục 6.5: mọi agent tự chọn và làm phương án chuyên nghiệp, hiện đại, mạnh mẽ, tối ưu nhất không hỏi lại
  (tiêu chí bảo mật > đúng đắn > bền vững > hiệu năng > chi phí 0 > đơn giản); chỉ hỏi chủ dự án về **G** giao diện/bố cục người dùng
  thấy và **Q** lựa chọn quan trọng (tốn tiền, pháp lý, hạ bảo mật/E5, không đảo ngược được, phạm vi sản phẩm, công khai lần đầu, đảo
  quyết định đã chốt). Tự quyết ghi một dòng lý do; hỏi thì một câu có phương án đề xuất, chờ thì làm việc khác. Mục 7.1 điểm 4 trỏ về 6.5.
- Rào chắn máy không đổi: Zero Secret Exposure, khoá ký, hook/quyền máy, tên cũ, nhóm DỪNG của `duyet-pr.py` (dòng `!` là chữ ký kỹ thuật).
- `AGENTS.md` mục 2, `00-INDEX.md`.

## 13.16.0 - 03/12/2026

MINOR (Phase TM12, phiếu NB1 mục 3.3): **dọn chữ `tsudev` sót trong bộ quy ước** theo D-18.

- `scripts/phan-loai-tsudev.py`: xếp mọi dòng chứa `tsudev` vào `lich-su` (logs, CHANGELOG, ADR, PLAN, tài liệu định nghĩa cuộc đổi
  tên), `bat-bien` (tên repo/org/tài khoản cũ, tên miền cũ 301, `com.tsudev.*`, mã winget/gói, khoá localStorage, nhãn HKDF, id luật
  gitleaks, đường dẫn máy, lớp màu cũ `tsudev`), `cho-chu` (LICENSE, workflow, hook - chỉ chủ dự án duyệt) và `sot`; thoát 1 khi còn sót.
  Đo trước: 272 dòng / 76 tệp sót ⇒ sau: **0**.
- `ECOSYSTEM_IDENTITY.md` v4.3.0: tên hiển thị, `og:site_name`, `<title>`, dòng bản quyền, nhãn `topics`, nhà phát hành ⇒ `TsuMIND`;
  định danh máy đọc mới `tsumind-*`/`com.tsumind.*`, định danh cũ đã công bố giữ theo cầu nối. Liên kết vẫn trỏ `tsudev.com` tới TM10.
- `BRAND_ASSETS.md` v4.6.0: ghi chú mục 1-5 là bộ logo cũ; khuôn tên tệp mới `tsumind-<loại>...`; logo thương hiệu mẹ là TsuMIND.
- Chữ hiển thị `TsuDEV`/`tsudev` ⇒ `TsuMIND` ở tiêu đề và câu mô tả của mọi tài liệu, nhãn huy hiệu ủng hộ SVG, `.gitleaks.toml` (chỉ
  `title`), lược đồ token, script (`check-standards.sh`, `sync-standards.sh`...). Màu xanh hue 233 ghi đúng là "lớp cũ `tsudev`".
- Còn lại cho chủ dự án (nhóm `cho-chu`, 8 dòng / 4 tệp): `LICENSE` (chủ thể bản quyền), chú thích `.github/workflows/scorecard.yml`,
  `scripts/apple/setup_apple_signing.sh` + `templates/apple/apple-ios-testflight.reusable.yml` (ký phát hành; Apple đang dừng, ADR-0009).

## 13.15.0 - 03/12/2026

MINOR (Phase ID1, chủ dự án chốt 03/12/2026 sau sự cố `HD7`): **sổ đăng ký định danh** - ADR-0017.

- Mã phiếu `<LOAI>-<NNNN>` cấp phát toàn hệ (số không reset theo ngày/repo, mỗi LOAI một dãy); tệp
  `logs/handover/YYYYMMDD_<LOAI>-<NNNN>_<chu-de>.md`; phiếu con `<LOAI>-<NNNN>.<repo>`; mã tạm `<LOAI>-T<XXXX>` khi không có sổ.
  LOAI: `BG` `DP` `HD` `KN` `LO` `NM` `RS` `WEB` `XD` `XK`. Hiệu lực cho phiếu đặt ngày từ 04/12/2026.
- `scripts/tsu-phieu.py` (`moi`, `tam`, `chinh-thuc`, `bi-danh`, `tra`, `kiem`, `don --kiem|--xoa`, `adr-so`, `ra`): sổ máy
  `~/.local/share/tsumind/so-phieu.tsv` (600) + khoá `flock` + đối chiếu mọi `logs/handover` trong `~/projects` và AKB trước khi cấp;
  48 ca test (`test-tsu-phieu.py`, chạy trong cổng 6d) gồm 12 tiến trình cấp đồng thời ⇒ 12 số liền khác nhau.
- Cổng 5k (`check-phieu.sh`, đi theo sync): khuôn tên phiếu mới, dòng "Mã phiếu" = tên tệp, không trùng mã, LOAI đã đăng ký, chủ đề an
  toàn (repo public ⇒ tên công khai: không tên bí mật, chuỗi giống khoá, IP, tên máy), ADR không trùng số; LƯU Ý: phiếu cũ còn MỞ trùng
  mã, mã tạm, Phase trùng id, nhánh PR lệch khuôn.
- Phiếu cũ giữ nguyên tên; cũ còn MỞ trùng mã ⇒ `tsu-phieu bi-danh`. Dọn phiếu đóng > 30 ngày không còn được tham chiếu
  (`don --xoa`, ghi `logs/handover/DA-DON.tsv` + SHA để `git show` đọc lại).
- `NAMING_CONVENTION.md` v1.3.0 mục 19 "Không gian định danh" (phiếu, LOAI, Phase, ADR, nhánh, tag, tệp/biến bí mật, AKB, tên phiên, mã
  nguồn) + 10.2 thêm loại nhánh `perf`, `sec`. `AGENT_PROTOCOL.md` v2.21.0 mục 4.2 điểm 1, 7.2 điểm 1/1a/7; `KNOWLEDGE_BASE.md` v1.2.0
  (ngoại lệ dọn phiếu); `SECURITY_BASELINE.md` 12.3, `PROJECT_STRUCTURE.md`; mẫu `HANDOVER`, `PHIEU_TRAO_DOI`, `PHIEU_WEBSITE_CHINH`,
  `XOAY_KHOA`, `TM7_PHIEU_REPO`, `RA_SOAT_DANG_NHAP`.
- Hook `phase-context.py`: nhắc phiếu xoay khoá MỞ ở cả khuôn mới `*_XK-*`.

## 13.14.0 - 03/12/2026

MINOR (phiếu `20261203-HD9` từ tsuguard, chủ dự án chốt): **huy hiệu "bản cũ" chấm than vàng/đỏ** toàn hệ.

- `APP_INTEGRITY.md` v2.1.0 mục 2.6 (`MUST`): chậm 1 bản ⇒ vàng, ≥ 2 ⇒ đỏ, góc dưới phải biểu tượng; trường `recent` của bản kê để đếm
  (thiếu ⇒ vàng); nơi hiện theo nền tảng (khay + overlay thanh tác vụ Windows, trong app, ảnh lớn thông báo Android, favicon web), ngoại lệ
  launcher/lối tắt tĩnh; nhãn trợ năng vi/en; không thêm lượt mạng; app chạy nền không tự bật cửa sổ. Mục 8, 8.1: `update_gate.badge`.
- `templates/update-badge/` (đi theo sync): SVG gốc bóng kính 3D gradient + bản `-small` (≤ 24 px) + `-hc` (tương phản cao), PNG 16-256,
  ICO nhúng PNG; `ghep-huy-hieu.mjs` ghép vào biểu tượng app (chỉ cần `sharp`, tái lập được). Nguồn: `scripts/build-update-badge.mjs`
  (`--check` trong CI).
- Cổng 5e: thiếu `update_gate.badge` ⇒ LƯU Ý; `test-check-app-integrity.sh` +5 ca và chạy trong CI.
- Phiếu con `20261203-HD9R` (23 repo sản phẩm) + `20261203-HD9B` (website chính: trường `recent` trong `versions.json`).

## 13.13.2 - 03/12/2026

PATCH (phiếu `20261203-HD8` mục 4): `SECURITY_BASELINE.md` v3.12.1 mục 12.6 điểm 5 - token chỉ `Pages · Edit` tạo dự án Pages bằng
`wrangler pages project create --force` (không mở rộng sang Workers); DNS tên miền riêng do phiên điều phối tạo.

## 13.13.1 - 03/12/2026

PATCH: `AGENT_PROTOCOL.md` v2.20.1 mục 6.3.1 điểm 4a - lệnh `duyet-pr.py` chạy trần, không ống `|`/`2>&1`/`; echo $?` (đo ở #225: lệnh
ghép không khớp quy tắc `allow` nên bộ phân loại chặn `[Undermining Oversight]`; chạy trần thì Approve được). Ghi phát hành `v13.13.0`.

## 13.13.0 - 03/12/2026

MINOR (phiếu `20261203-HD8` từ tsutmylink): lớp bản sắc sản phẩm thứ 14 + **ADR-0016 vòng trầm**.

- `tokens/products/tmylink.json` (Tsu Tmy LINK): đồng thau trầm `hue` 87 / `chroma` 0.06 (`#B6A47B` / `#786740`), `tai-lieu`, `chuan`,
  `song-cheo`, Inter, Chivo Mono; `tokens/products.css` sinh lại.
- `scripts/check-products.mjs`: hai màu chính khác độ bão hoà OKLCH >= 0.04 ⇒ ngưỡng 15° + ΔE >= 0.05 (thay 20° / 0.045). Vòng sắc độ
  đậm đã kín 13 sản phẩm (quét toàn vòng: tối đa 18,3°).
- `DESIGN_SYSTEM.md` v4.5.0 mục 1.2 (ràng buộc, danh bạ, hai vòng màu), 1.2.4 (danh mục `motif` đã dùng hết).

## 13.12.0 - 03/12/2026

MINOR (chủ dự án ủy quyền trực tiếp 03/12/2026): **ADR-0015** - agent tự Approve PR của máy, không cần chủ dự án thao tác, qua công cụ rào
chắn tất định.

- `scripts/agent-hooks/duyet-pr.py` (29 ca test `test-duyet-pr.py`, cổng 6d): kiểm PR của máy, check xanh trên head SHA (ngoại lệ chỉ check
  khai ở `.github/check-ghim-duyet.txt` của nhánh mặc định), nhóm DỪNG ADR-0014 2.3 ⇒ thoát 3 (ruleset, CODEOWNERS, khoá/ký/updater/deploy,
  quyền/hook Claude Code, bản gốc hook; workflow thêm `permissions`/`secrets.`/`environment`/`pull_request_target`/`workflow_run`/action mới),
  làn B bắt `--da-ra` >= 40 ký tự; Approve gắn `commit_id` = head SHA; nhật ký kiểm toán; `--thu` chỉ kiểm.
- `templates/claude-permissions.json`: `allow` chạy `duyet-pr.py` ở thư mục hook máy; bỏ `allow` Approve trần; `deny` mọi lệnh dùng token
  người duyệt + mọi `gh pr review * --approve`. `ap-mau-quyen.py` gỡ hai `allow` Approve trần cũ.
- ADR-0014 2.4 điểm 2a, `AGENT_PROTOCOL.md` v2.20.0 (6.3.1 điểm 4a), `SECURITY_BASELINE.md` v3.12.0 (12.9 điểm 2), README hook.

## 13.11.0 - 03/12/2026

MINOR (phiếu `20261203-KN10` từ website chính, chủ dự án yêu cầu trực tiếp): mẫu quyền phủ cả vòng đời PR để chủ dự án không phải dán tay.

- `templates/claude-permissions.json`: `allow` thêm `git push` / `-u origin *` / `--force-with-lease origin *` (cả dạng tiền tố
  `GH_TOKEN=$(gh auth token --user tsumind-tsudev)`), `gh pr create|update-branch`, `gh run rerun`, `gh pr merge * --merge --delete-branch`,
  `npm --workspace apps/* run deploy [-- --kiem]`; `deny` đẩy thẳng `main` (`origin main`, `* main`, `HEAD:main`, `*:main`) và ép đẩy trần
  (`--force`, `-f`, refspec `+`). Mẫu nay 19 allow, 50 deny. Chủ dự án áp bằng `scripts/agent-hooks/ap-mau-quyen.py`.
- ADR-0014 2.4 điểm 2 + mục mới **2.4.1** thứ tự gộp khi check ghim lượt duyệt theo head SHA (PR cần duyệt gộp CUỐI).
- `AGENT_PROTOCOL.md` v2.19.0 (6.3.1 điểm 4a, 4b), `SECURITY_BASELINE.md` v3.11.0 (12.9 điểm 2), `GIT_WORKFLOW.md` v2.6.0 (4.1 hook
  `pre-push` đối chiếu ref được đẩy với `HEAD`; 4.5 thứ tự gộp).

## 13.10.1 - 03/12/2026

PATCH (phiếu `20261203-LO5` từ tsuguard): sync `v13.10.0` bỏ sót cổng 5j ở MỌI repo con.

- Cổng 5j chuyển thành **vỏ `scripts/check-kien-truc-phu.sh` nhúng Python** (logic + mã thoát giữ nguyên, 24 ca test đạt); xoá
  `check-kien-truc-phu.py`. Lý do: `sync-standards.sh` v12.1.1-v13.10.0 nằm ở repo con chỉ chép tên `*.sh` trong `sync-scripts.list`, và
  sync không tự cập nhật chính nó ⇒ chỉ vỏ `.sh` tới được repo con ngay lần đồng bộ đầu (đã thử đầu-cuối bằng bản sync `v13.10.0`).
- `sync-standards.sh`: bộ lọc nhận `\.(sh|py)$`; `--check` đối chiếu cả script trong `sync-scripts.list` - thiếu ở bản sao khi đã ghim đúng
  phiên bản trung tâm ⇒ LỆCH (trước đây báo OK).
- `check-standards.sh` 5j: bản ghim >= 13.10.1 mà thiếu cổng ⇒ TRƯỢT (sync hỏng), bản cũ hơn ⇒ LƯU Ý; vẫn chạy được bản `.py` nếu có.
- ADR-0011 2.5 điểm 4: ruleset thuộc nhóm DỪNG ADR-0014 - phiên điều phối soạn JSON, chủ dự án chạy.

## 13.10.0 - 03/12/2026

Phase **KN5** (phiếu `20261203-KN5` từ tsufiles, chủ dự án yêu cầu MUST). MINOR: thêm quy tắc + cổng mới (TRƯỢT với vi phạm Windows ARM64).

- **ADR-0009 mục 2.2.1**: một target phát hành Windows `x64`; ARM64 chỉ khi ngoại lệ (a) driver nhân/máy in, (b) thành phần nạp vào tiến
  trình ARM64 gốc (shell extension, IME, plugin; lối khác ARM64EC), (c) tải nặng có số đo hiệu năng + pin - ADR repo + chủ dự án duyệt +
  dòng `Ngoại lệ ARM64:` trong `docs/ARCHITECTURE.md`. Bỏ ARM64 đã phát hành ⇒ bản kê trỏ bản cài ARM64 sang gói x64 (updater không gãy).
  Kiến trúc phụ trong CI chỉ chạy tay (`inputs.arm64` + `if:` trong chính `ci.yml`); workflow nền tảng đã dừng: XOÁ, ghi lệnh `git show`.
- Cổng **5j** `check-standards.sh` + `scripts/check-kien-truc-phu.py` (24 ca test `test-check-kien-truc-phu.sh`, chạy trong CI): job Windows
  ARM64 tự chạy theo push/PR/tag mà không khai ngoại lệ ⇒ TRƯỢT; runner ARM không phải Windows ⇒ LƯU Ý. Hiểu `if:` chạy tay, `needs`, ma
  trận động theo input. Chạy thử trên máy: TRƯỢT ở tsufiles, lotus-share, ubnd-app, ubnd-app-tong; LƯU Ý ở linux-packages.
- Cổng **5g**: workflow macOS/iOS chỉ còn `workflow_dispatch` ⇒ LƯU Ý "xoá".
- `TESTING_QUALITY.md` v2.1.0: mục 9 vòng lập trình Debug x64 (.NET không RID + host x64, Rust/Tauri `--target x86_64-pc-windows-msvc`,
  Flutter), mục 10 độ chính xác chuyển đổi (bộ so sánh trước/sau, kết quả đổi ⇒ không gộp), mục 11 nguyên tắc tinh gọn.
- `PRODUCT_POLICY.md` v5.4.0 (mục 2, 2.2), `LANGUAGE_SELECTION.md` v4.2.0 (mục 5.3 điểm 7), mẫu `docs/templates/PHAT-TRIEN.md`.

## 13.9.0 - 03/12/2026

Phase **AG1** (chủ dự án ủy quyền chọn phương án 03/12/2026). MINOR: siết quyền + thêm tệp nhạy cảm.

- `SECURITY_BASELINE.md` v3.10.0 mục 12.9: ba mức cho lệnh hạ tầng - `allow` đọc/liệt kê/tải lên/cục bộ; `ask` thay đổi dữ liệu production
  không hoàn tác (`wrangler d1 migrations apply|execute --remote`, `d1 time-travel`, `d1 import`); `deny` xoá tài nguyên (R2 bucket/object,
  D1, Worker, Pages, KV, Queues). Production chuẩn vẫn qua CI tầng 0. Mẫu `templates/claude-permissions.json` thêm `ask` + `deny` tương ứng.
- Công cụ `scripts/agent-hooks/ap-mau-quyen.py` cho chủ dự án: xem trước / `--ghi` (sao lưu, kiểm JSON, gỡ `allow` rộng, đăng ký hook chỉ
  khi tệp hook đã cài).
- `kiem-tai-khoan-may.sh --tep-nhay-cam`: thêm bản gốc hook agent (`scripts/agent-hooks/**`) và cấu hình quyền/hook Claude Code trong repo
  (+5 ca test).
- Phiếu `20261203-HD7`: hướng dẫn từng bước tạo lại Render API key (lịch xoay 90 ngày), xoay mật khẩu role Neon, thu hồi Resend key thừa.

## 13.8.0 - 03/12/2026

Phase **KN9** (chủ dự án ủy quyền trực tiếp 03/12/2026 + phiếu `20261203-KN9` từ tsufiles). MINOR: đổi quy trình duyệt, không đổi cổng.

- **ADR-0014** - ủy quyền toàn phần: mọi agent trên máy tự Approve (nhãn `nguoi-duyet`) + gộp PR của máy, kể cả tệp nhạy cảm/làn B, với
  rào chắn bù (check xanh, không `--admin`, đọc toàn diff + rà sâu ghi ở PR, hậu kiểm STATE). Giữ **nhóm DỪNG tối thiểu** (phương án A
  của phiếu KN9): ký/updater; workflow thêm/nới `permissions`/bí mật/`environment`/`pull_request_target`/`workflow_run`; action bên thứ ba
  mới; `CODEOWNERS`/ruleset; làm yếu bảo mật chưa có ADR; hành động không đảo ngược ngoài PR. Lớp quyền Claude Code (`[Undermining
  Oversight]`) do chủ dự án tự mở bằng quy tắc hẹp; dự phòng `! <lệnh>`.
- Sửa ADR-0005 2.3, ADR-0013 (ghi chú); `AGENT_PROTOCOL.md` v2.18.0 mục 6.3.1 điểm 4 + 4a; `GIT_WORKFLOW.md` v2.5.0 mục 4.5.
- **Quyền agent (chủ dự án yêu cầu 03/12/2026)**: `SECURITY_BASELINE.md` v3.9.0 mục 12.9 - agent `MUST NOT` tự sửa quyền (tệp settings
  người dùng/dự án, hooks, `claude config`/`mcp add`, `claude` lồng nới quyền, nhờ phiên khác); chủ dự án tự cấp theo mẫu hẹp nhất
  `templates/claude-permissions.json` (`allow` chỉ `gh pr review <n> --approve` + `gh pr merge <n> --merge`, `deny` mọi `--admin`...).
  Hook mới `scripts/agent-hooks/quyen-guard.py` (+50 ca test, cổng 6d) chặn tất định tự sửa quyền + nhóm DỪNG máy nhận diện được.
- Đổi tên Phase của phiếu `KN-tsutmylink` (13.7.0) thành `KNT` để không trùng mã phiếu KN9.

## 13.7.0 - 03/12/2026

Phase **KNT** (phiếu `20261203-KN-tsutmylink` từ tsutmylink, P6 giám sát HEAD). MINOR: thêm quy định, không đổi cổng.

- `LANGUAGE_SELECTION.md` v4.1.0 mục 5.4 MỚI - lõi Rust + Flutter trên Android: `reqwest` 0.13 + rustls KHÔNG dựa vào
  `rustls-platform-verifier` mặc định trên Android (cần JNI + AAR) ⇒ `webpki-root-certs` + `tls_certs_only` dưới `cfg(target_os = "android")`,
  Windows giữ kho hệ điều hành; bắt buộc chạy thật trên Android; tên API FFI không trùng từ khoá Dart (`flutter_rust_bridge` đổi `on` ⇒ `on_`);
  kiểm manifest đã gộp, gỡ quyền plugin tự chèn (`workmanager` ⇒ `FOREGROUND_SERVICE*`) bằng `tools:node="remove"`. Checklist mục 9 thêm dòng.
- ADR-0008 mục 2.3 điểm 3 + `PRODUCT_POLICY.md` v5.3.0 mục 7.1 N2: dữ liệu nhập từ ngoài (gói cấu hình kể cả đã ký, danh bạ, tệp, QR, liên
  kết sâu) chỉ **gợi ý** bật tính năng có mạng; cờ thật do người dùng chọn (ô mặc định không chọn), bộ nhập đặt lại cờ, có test.

## 13.6.0 - 03/12/2026

- **KN7 - làn tự duyệt tệp nhạy cảm rủi ro thấp (ADR-0013, sửa ADR-0005 2.3)**: tệp nhạy cảm chia làn A (workflow chỉ đổi hiệu năng,
  `docs/*.md` khớp vì tên, `.gitleaksignore` chỉ thêm luật chung) và làn B (giữ chờ chủ dự án). `scripts/kiem-lan-a.py` so base↔head
  theo YAML: khoá quyền/bí mật/`on`/`environment` cố định, `uses:` phải đã có ở base + ghim SHA, chuỗi nguy hiểm không tăng, `actionlint`
  + `zizmor` đạt; fail-closed (thoát 2). `test-kiem-lan-a.sh` 45 ca (7 mẫu làn A, mọi mẫu nguy hiểm rơi làn B). Rào chắn bù: lần chạy thật,
  subagent opus rà độc lập + bình luận PR, hậu kiểm STATE. `--tep-nhay-cam` chạy không cần `tai-khoan-may.tsv`. `AGENT_PROTOCOL.md`
  v2.17.0, `GIT_WORKFLOW.md` v2.4.0 (4.5 làn A, 4.7 khuôn "CI PR <= 10 phút"). Có hiệu lực khi chủ dự án duyệt PR này.
- **Phông mã `fontMono` (chủ dự án chốt 03/12/2026)**: Chivo Mono (số 0 trơn) cho `tsumind.com` và sản phẩm phần mềm/công cụ phù hợp;
  trường `fontMono` bắt buộc trong `tokens/products/*.json`, `products.css` ghi đè `--font-mono`; `DESIGN_SYSTEM.md` v4.4.0 mục 4.1,
  `BRAND_GUIDELINES.md` v1.3.0 mục 6 (đóng lệch Chivo Mono). Chivo Mono: tsumind, guard, disk, files, swico, sounddb, compass; JetBrains
  Mono: contact, cwico, lotus, qulythuchi, trafficmonitor, tsudev.
- **KN8 - lớp bản sắc Tsu Guard** `tokens/products/guard.json`: logo đo `#1E7CCB` (hue 249,5° trùng TsuMIND) ⇒ chàm 273°, `cong-cu`/`sac`/
  `cham-luoi`, Be Vietnam Pro + Chivo Mono. `check-products`: lớp đã có kế nhiệm (`tsudev`) chỉ còn kiểm ΔE + layout/shape.
- **HD5**: `PACKAGING.md` v1.4.0 - tên kho Scoop cục bộ `tsumind` (`scoop install tsumind/<ten>`), mục 1.1 script cài nhận kho theo URL.

## 13.5.0 - 03/12/2026

Phase **HD4** (chi phí 0 trong chương trình huy hiệu, phiếu `20261203-HD4` từ tsufiles) + **XD4** (sổ tay nhận diện TSUMIND 1.0 ↔ bộ quy
ước, phiếu `20261203-XD4` từ website chính). MINOR: thêm quy định, cổng mức LƯU Ý.

- **`CERTIFICATION.md` v1.1.0 + ADR-0012 mục 2.8**: chi phí 0 là mục tiêu tuyệt đối - chương trình có phí ⇒ `không áp dụng: có phí
  (nguyên tắc chi phí 0)`, agent không hỏi lại ở từng repo. C4 Microsoft Store chỉ đường miễn phí (mục 2.1: một tài khoản Partner Center cả hệ,
  ghi ngày đối chiếu phí). C9 xác minh một lần thuộc tính Domain `tsumind.com`, website sản phẩm MUST có sitemap + `robots.txt` + meta/OG +
  JSON-LD `SoftwareApplication` (mục 2.2). C10/C11 không áp dụng (dùng ™, giấy phép + thông báo bản quyền). C6 chỉ SignPath Foundation.
- **`check-standards.sh` 5i** (LƯU Ý): `docs/PLAN.md` thiếu `## Kế hoạch huy hiệu`, hoặc dòng C10/C11 khác `không áp dụng`.
- `DISTRIBUTION_TRUST.md` v1.5.0, `STORE_SUBMISSION.md` v1.3.2, `PRODUCT_POLICY.md` v5.2.1 (mục 5.1 thêm `robots.txt`): Search Console/Bing
  theo `tsumind.com`, bỏ chứng thư ký mã có phí.
- **`BRAND_GUIDELINES.md` v1.2.0 mục 0**: bảng đối chiếu sổ tay 1.0 ↔ bộ quy ước (nguồn sự thật là bộ quy ước): nền giao diện số theo token
  `bg-base`, Midnight Navy chỉ cho nền tài sản đồ hoạ, nhấn theo lớp `tsumind`, tên `TsuMIND`; Exo 2 đo 03/12/2026 đạt phép thử chữ hoa hai
  dấu; phông nội dung/mã của website chính ghi là lệch đã biết. Con trỏ ở `BRAND_ASSETS.md` v4.5.1, `ECOSYSTEM_IDENTITY.md` v4.2.1.
- Bộ logo TsuMIND: `head-snippet.html` sinh `theme-color` theo `bg-base` hai chế độ (`build.mjs`); ảnh không đổi.
- Phiếu con: 39 × `20261203-HD4R-<repo>`; `20261203-XD4R` cho website chính.

## 13.4.0 - 03/12/2026

Phase **KN6** - kết nối của thành phần hệ điều hành (WebView2) tách khỏi E1-E5 (phiếu `20261203-KN6` từ tsuguard). MINOR: thêm quy định,
trường tuỳ chọn và kiểm cổng; không đổi danh sách đóng E1-E5.

- **ADR-0008 mục 2.7** (bổ sung): WebView2 Evergreen Runtime giữ một kết nối TCP thẳng tới Microsoft khi WebView sống, bỏ qua proxy, không
  cờ nào tắt được ⇒ không phải đường E1-E5, không khai vào `exceptions`. `SHOULD` không giữ WebView chạy nền (tạo khi mở cửa sổ, đóng ⇒
  huỷ; Tauri 2 `"create": false` + `WebviewWindowBuilder::from_config`); `MUST` bật cờ làm cứng Chromium (danh sách tối thiểu trong ADR;
  bẫy `WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS` THAY cờ của app); `MUST` khai + công bố ở `/privacy`; đo mạng Windows phải lấy mẫu TCP theo
  tiến trình (proxy không đủ). Không sửa chính sách Edge/WebView2 toàn máy người dùng.
- **`network-egress.json` trường `os_components`** (`name`, `when` = `window-open`|`background`, `adr`, `disclosed_in`) - mẫu + README.
- **`check-network-egress.sh`** kiểm 5: repo dùng WebView2 (`tauri.conf.json`/`Tauri.toml`, `tauri`/`wry` trong `Cargo.toml`,
  `Microsoft.Web.WebView2`, `webview_windows`) mà không khai `webview2` ⇒ TRƯỢT; Tauri thiếu `--disable-background-networking` (cấu hình
  hoặc mã Rust) ⇒ TRƯỢT; `os_components` sai khuôn ⇒ thoát 2. `test-check-network-egress.sh` +13 ca (57/57).
- **`PRODUCT_POLICY.md` v5.2.0** mục 6: dòng app dùng WebView2.
- Ảnh hưởng: repo Tauri chưa có `network-egress.json` (tsucwico, ubnd-app, ubnd-app-tong, tsudev-luyen-go-phim) chưa chạy cổng; khi thêm tệp
  khai phải khai `os_components` + cờ làm cứng. tsuguard khai lại `network-egress.json` (phiếu `20261203-KN6R` ở tsuguard).

## 13.3.0 - 03/12/2026

Phase **HD3** - ủy quyền thường trực tự PR/duyệt/gộp/deploy việc của tài khoản trên máy; tài khoản ngoài máy ⇒ báo ngay (phiếu
`20261203-HD3` từ tsumind, chủ dự án yêu cầu 03/12/2026). MINOR: thêm quy định + cờ script, không bỏ quy định cũ.

- **`AGENT_PROTOCOL.md` v2.16.0 mục 6.3.1**: định nghĩa "tài khoản trên máy" đo được (danh sách `tai-khoan-may.tsv` + `gh auth status`,
  vai trò `agent`/`nguoi-duyet`); PR của máy ⇒ agent tự làm trọn đẩy nhánh → PR → CI → Approve (rào chắn ADR-0005 2.2) → gộp →
  tag/release/deploy, không hỏi lại; PR/deploy/push của tài khoản ngoài máy ⇒ không Approve/gộp/deploy, báo chủ dự án NGAY (dòng
  `⚠️ Ngoài máy:` + phiếu `NM<n>`) theo mẫu 3 phần cái gì / gợi ý xử lý / mức khẩn. Mục 6.3 ý "PR tài khoản khác" đổi từ "báo cuối phiên"
  sang "báo ngay".
- **Giữ nguyên** (phương án A của phiếu): tệp nhạy cảm và PR làm yếu bảo mật vẫn do chủ dự án duyệt (ADR-0011 2.2 điểm 2,
  `SECURITY_BASELINE.md` 12.4).
- **`kiem-tai-khoan-may.sh --pr <n> [--repo <o/r>]`**: thoát 0 khi tác giả PR vai trò `agent` và mọi commit có tác giả + committer là tài
  khoản trên máy (`web-flow` committer; `dependabot[bot]` tác giả commit gom bằng cherry-pick); 1 = PR ngoài máy; 2 = không đọc được
  (fail-closed); 3 = PR Dependabot. Chỉ đọc. `test-kiem-tai-khoan-may.sh` thêm 13 ca; chạy thật #204-#206 thoát 0.
- **ADR-0011** mục 2.2 điểm 5 (bổ sung), **`GIT_WORKFLOW.md`** v2.3.0 mục 4.5 "Ai bấm gộp".
- Phiếu con `20261203-HD3-<repo>` cho mọi repo (sync bộ quy ước + chép cờ `--pr` vào quy trình gộp).

## 13.2.1 - 03/12/2026

Phase **VA1** - bản vá script (phiếu `20261203-LO4` từ tsumind, `20261203-LO1` từ tsufiles = Phase CI1c). PATCH: sửa lỗi, không đổi quy định.

- **`gh-ra-quet.sh --sau`** (LO4): `npm audit`/`cargo audit` thoát khác 0 khi CÓ lỗ hổng; với `pipefail`, `... | jq ... || echo 0` NỐI thêm
  `0` (`n` = `18\n0`) ⇒ lỗi số học, script dừng trước gitleaks/tsuguard và không in TSV - đúng ở repo cần số đo nhất. Nay lấy mặc định SAU
  khi gán (`so_nguyen`: rỗng/không phải số ⇒ 0), áp cả nhánh `flutter pub outdated`. Test thêm 3 ca (npm giả thoát 1, cargo thoát 1, đầu ra
  hỏng); mã cũ trượt 7 ca ⇒ test bắt đúng lỗi. `test-gh-ra-quet.sh` 22 ca.
- **`ci-cho.sh`** (LO1/CI1c): repo đích lấy theo `REPO` > remote `origin` (chuẩn hoá ssh/https về `owner/name`) > `gh repo view` - ở hard fork
  có `upstream` mà chưa `gh repo set-default`, `gh repo view` trả repo upstream. PR không tồn tại (gh api 404 kèm `--jq` in `"  -"`) trước
  đây đi tiếp và thoát 1 như "đỏ"; nay thoát **4** kèm "không thấy PR <n> ở <repo>". `REPO` sai dạng ⇒ 4. `test-ci-cho.sh` 27 ca.
- **Nhãn tài khoản sót từ 13.0.1**: `ci-cho.sh` mặc định `GH_USER=tsudev-tsudev` (nhãn này nay là tài khoản giữ tên `cam`; `ci-cho` có
  dispatch workflow = thao tác ghi) ⇒ `tsumind-tsudev`. `cap-quyen-agent-may.py`: câu ủy quyền phát hành tự động đổi `--user tsudev-tsudev`
  ⇒ `--user tsumind-tsudev`.

**Hướng dẫn cho repo con**: sync lên `v13.2.1` rồi chạy lại `gh-ra-quet.sh --sau` nếu lần đo RQ1 trước dừng ở dòng "arithmetic syntax error".
**Máy agent** (👤): chạy lại `python3 scripts/cap-quyen-agent-may.py --ghi` để thay câu ủy quyền cũ trong `~/.claude/settings.json`.

---

## 13.2.0 - 03/12/2026

Phase **HH1** - chương trình huy hiệu/chứng nhận cho mọi sản phẩm (chủ dự án yêu cầu 03/12/2026). MINOR: thêm quy định + cổng.

- **ADR-0012** + **`docs/CERTIFICATION.md` v1.0.0** (mới): danh mục huy hiệu/chứng nhận C1-C11 theo loại sản phẩm (OpenSSF Best
  Practices/Scorecard, chữ ký bản phát hành, Microsoft Store/winget/ký mã/WDSI, Google Play, Search Console, nhãn hiệu, quyền tác giả);
  `MUST` mục `## Kế hoạch huy hiệu` trong `docs/PLAN.md` mỗi repo; hồ sơ lưu ở `docs/certification/<kenh>.{md,json}`; trả lời trung thực
  kèm bằng chứng; rào chắn trình duyệt (👤 đăng nhập/2FA, agent không nhập mật khẩu/2FA/thanh toán/giấy tờ, không dùng tài khoản
  `nguoi-duyet`/`cam`); ai được bấm nộp; sổ 12 hồ sơ OpenSSF của hệ; **chi phí 0 tuyệt đối** - mục có phí (Certum, nhãn hiệu, bản quyền)
  mặc định `không áp dụng: có phí` (chủ dự án 03/12/2026, phiếu `20261203-KN-tsuguard`).
- Hồ sơ OpenSSF Best Practices **17429** cho repo này: `docs/certification/openssf-best-practices.{json,md}` (60 Met, 6 N/A, 1 Unmet gợi
  ý `dynamic_analysis`). Làm cho đạt trước khi khai: phần **English** ở `README.md`, `CONTRIBUTING.md`, `SECURITY.md`; mẫu Issue
  `bug.yml` song ngữ; chính sách kiểm thử trong `CONTRIBUTING.md`; bảng phiên bản hỗ trợ `SECURITY.md` sửa `2.x` ⇒ `13.x`.
- **Cổng 6e `check-standards.sh`** (repo trung tâm): `shellcheck -S warning` mọi `*.sh` được git theo dõi, 0 cảnh báo (thiếu shellcheck
  ⇒ lưu ý). Sửa 10 cảnh báo: biến `do` trong `ci-cho.sh` đổi `so_do`, `cd ... || exit 1`, `GH_TOKEN=""`, tách `export` khỏi gán.
- Liên kết: `00-INDEX.md` v3.1.0, `STORE_SUBMISSION.md` v1.3.1, `DISTRIBUTION_TRUST.md` v1.4.1, `THREAT_MODEL.md` (CII-Best-Practices),
  `docs/PLAN.md` có Kế hoạch huy hiệu của repo này.

**Hướng dẫn cho repo con** (phiếu con `HH1`): thêm `## Kế hoạch huy hiệu` vào `docs/PLAN.md` theo `CERTIFICATION.md` mục 3; repo đã có
hồ sơ OpenSSF giữ `docs/best-practices.*` và ghi id vào kế hoạch.

## 13.1.0 - 03/12/2026

Phase **RQ1** (tiếp): ba rào chắn tất định sau sự cố tài khoản `cam` và bài học LO3. MINOR: thêm cổng/hook, không đổi quy tắc cũ.

- **Hook `scripts/agent-hooks/ghi-github-guard.py`** (mới, + 29 ca kiểm thử): `PreToolUse` chặn `git push`, `gh pr|issue|release|repo ...`
  ghi, `gh api` khác GET, `gh auth switch` khi `kiem-tai-khoan-may.sh` không đạt (đệm 300 giây khi đạt), khi `--user` là nhãn `cam`/lạ,
  khi nhãn `nguoi-duyet` dùng ngoài `gh pr review --approve`; thiếu script ⇒ chặn (fail-closed). Chủ dự án cài theo
  `scripts/agent-hooks/README.md`. `AGENT_PROTOCOL.md` v2.15.0 mục 6.3: `MUST` kiểm tài khoản trước MỌI lệnh ghi GitHub.
- **Cổng 6c `check-standards.sh`** + `scripts/check-section-refs.py` (tự kiểm 14 ca): mọi "`TEN.md` mục X.Y" / "ADR-NNNN mục X" trong
  tài liệu bộ quy ước phải trỏ tới tiêu đề có thật hoặc ý đánh số của mục cha. Sửa 3 tham chiếu hỏng: `SECURITY_BASELINE.md` v3.8.1
  (A03 ⇒ `RICH_TEXT_EDITOR.md` mục 7), ADR-0011 (ADR-0002 mục 2.5, 2.6).
- `scripts/gh-ra-quet.sh --sau`: `npm audit`/`cargo audit` cả tệp khoá ở thư mục con <= 4 cấp (vd. `website/`), bỏ `node_modules`,
  `target`, `vendor` (tsudisk đề xuất); test 19 ca.
- `templates/tai-khoan-may.tsv`: cột `nhan_gh` đúng nhãn hiện tại (`tsumind-tsudev` cho agent).

## 13.0.1 - 03/12/2026

Phase **RQ1** - sửa lệnh mẫu ghi GitHub (sự cố tài khoản `cam` 03/12/2026). PATCH: sửa chỉ dẫn sai, không thêm quy tắc mới.

- Từ khi chủ dự án đăng nhập lại (03/12), nhãn `gh` `tsudev-tsudev` trả token tài khoản giữ tên (vai trò `cam`), không còn là agent
  `tsumind-tsudev`. Mọi lệnh mẫu `GH_TOKEN=$(gh auth token --user tsudev-tsudev)` / `gh auth switch --user tsudev-tsudev` ⇒
  `--user tsumind-tsudev`: `AGENT_PROTOCOL.md` 6.3 (v2.14.1), ADR-0011 mục 2.5, `scripts/cap-quyen-agent-may.py`, `scripts/b11/*.sh`;
  ghi chú cập nhật trong ADR-0005; `TSUMIND_MIGRATION.md` mục (c) ghi trạng thái nhãn mới.
- Thí điểm ADR-0011 trên `tsumind-org/tsumind-standards`: ruleset `main` 1 người duyệt, 0 bypass (gỡ `DeployKey`), branch protection cổ
  điển 1 người duyệt + `require_last_push_approval`; dismiss Scorecard Fuzzing/CII theo `THREAT_MODEL.md` 3.2.

## 13.0.0 - 03/12/2026

Phase **RQ1** (phiếu `20261203-RQ1` từ tsudisk, chủ dự án yêu cầu trực tiếp): rà sâu + dọn sạch cảnh báo bảo mật MỌI repo; hai quyết định
chủ dự án chốt 03/12/2026. MAJOR vì thêm quy tắc `MUST` mới.

- **ADR-0011** (mới): ruleset nhánh mặc định MỌI repo đòi **1 người duyệt** (`dismiss_stale_reviews_on_push`, `require_last_push_approval`,
  `required_review_thread_resolution`, `bypass_actors` rỗng); ai duyệt (tài khoản `nguoi-duyet` theo rào chắn ADR-0005, chủ dự án cho tệp
  nhạy cảm); Dependabot gom vào PR của máy; lộ trình thí điểm bộ quy ước → từng repo qua phiếu con; **bảo mật chi phí 0** (không mua Secret
  Protection/Code Security). ADR-0002 (gộp sau Approve; kiểu gộp theo cài đặt repo - repo chỉ squash dùng `--squash`, PR xếp chồng
  `rebase --onto`), ADR-0004 (2.3.7 gom PR Dependabot bằng `cherry-pick -x`, `overrides` cho lỗ hổng bắc cầu) sửa theo.
- **`SECURITY_BASELINE.md` v3.8.0**: 4.2 ruleset mẫu ADR-0011; **4.5 Dọn sạch cảnh báo** (quy trình 7 bước, dismiss chỉ khi có lý do trong
  `THREAT_MODEL.md`, Code-Review/Branch-Protection không dismiss, phát hiện bí mật ⇒ HARD STOP 4(c), cổng định kỳ tuần); **11.1** bảng thay
  tính năng trả phí bằng công cụ miễn phí; 12.5 bỏ đường "ruleset 0 lượt duyệt".
- **`AGENT_PROTOCOL.md` v2.14.0** mục 6.3 bổ sung ADR-0011.
- **`scripts/gh-ra-quet.sh`** (mới, đồng bộ qua `sync-scripts.list`, mẫu gốc tsudisk): kiểm kê CHỈ ĐỌC - workflow đỏ, code scanning,
  Dependabot (kèm GHSA), secret scanning chỉ đếm, PR mở + tuổi, ruleset (số người duyệt, bypass), cấu hình; `--sau` audit theo stack
  (npm/cargo/dotnet/flutter), `gitleaks` chỉ chạy khi binary khớp sha256 ghim (v8.30.1), `tsuguard scan --history --all` (chỉ đếm);
  `--tom-tat` một dòng TSV cho tracker; `--cong` thoát 4 khi vi phạm ngưỡng 7 ngày. Test `scripts/test-gh-ra-quet.sh` (17 ca, CI).
- **`APP_INTEGRITY.md` v2.0.1** (phiếu `20261203-LO3` tsudisk): thêm lại tiêu đề `### 2.2.` bị mất ở v2.0.0 (test nguyên văn repo con đỏ).
- `scripts/ci-cho.sh`: bỏ ống `curl | python` (Scorecard Pinned-Dependencies); `docs/THREAT_MODEL.md` cho repo bộ quy ước.
- `logs/RQ1_TRACKER.md` + phiếu con `20261203-RQ1-<repo>` cho mọi repo trong `~/projects`.

### Hướng dẫn nâng cấp

1. Sync `v13.0.0` (`.standards/scripts/gh-ra-quet.sh` có sẵn). Chạy `.standards/scripts/gh-ra-quet.sh --sau`, làm theo
   `SECURITY_BASELINE.md` 4.5, điền "Kết quả" phiếu con RQ1 của repo.
2. Báo phiên điều phối điều kiện ADR-0011 mục 2.4 (tài khoản `nguoi-duyet` có quyền `write`, PR đang mở) - KHÔNG tự sửa ruleset; điều phối áp.
3. Từ khi ruleset đòi người duyệt: không gộp PR khi chưa có Approve hợp lệ; push sau duyệt ⇒ xin duyệt lại; PR Dependabot ⇒ gom vào PR của máy.
4. Repo đang có cảnh báo quy trình Scorecard muốn dismiss ⇒ ghi `docs/THREAT_MODEL.md` mục rủi ro chấp nhận trước.

## 12.3.1 - 03/12/2026

Phase **CT0** (kiểm kê sâu + sao lưu `~/projects`, chỉ đọc) - phần agent xong; cổng G0 chờ phiên từng repo.

- **`docs/PROJECTS_MIGRATION.md` v1.0.1** (bài học khi chạy thật CT0, mục 2 dòng CT0): `git -C <repo> bundle verify` (ngoài repo báo
  "need a repository"); lấy repo/worktree từ `git worktree list --porcelain` (worktree lồng `.claude/worktrees/` bị `find -maxdepth` bỏ sót);
  bundle không chứa tệp chưa commit ⇒ chụp thêm WIP + `~/.claude/projects` thành tệp `.tar.age`; mã hoá `age -r` bằng khoá nhận của máy (thay
  `age -p` cần nhập mật khẩu); kiểm bản trên `/mnt/<ổ>` qua `dd bs=64k` (drvfs/USB báo "Cannot allocate memory" với khối 1 MiB); phiếu G0
  `<ngày>-CT0_g0-*.md` cho từng repo.
- Kết quả CT0 03/12 (chỉ số, chi tiết ở máy `~/.local/state/tsumind/migration/`): 40 bundle verify 40/40, giải mã bản ổ ngoài `sha256sum -c`
  40/40; 37 repo nhận phiếu G0. AKB `LES-20261203-0437-16f5`, `LES-20261203-0437-6e86`.

## 12.3.0 - 03/12/2026

Phase **CI1** - sự cố GitHub Actions 02-03/12/2026 + lối thư viện cho cổng egress (phiếu 03/12 KN1 tsumind, KN2 tsumind, KN2 tsufiles,
KN3 tsulink, LO2 tsulink).

- **`scripts/ci-cho.sh`** (mới, phân phối qua `sync-scripts.list`): gộp tsulink `ci-cho.sh` + tsufiles `kich-lai-ci.sh` + tsumind `cho-ci.sh`.
  Chờ theo SHA (check-run app `github-actions`, không `gh pr checks --watch`, không bộ lọc `actions/runs?head_sha=`); 10 phút không run ⇒
  githubstatus + `gh workflow run --ref <nhánh>` MỘT lần cho workflow có `pull_request` + `workflow_dispatch`; xong ⇒ in job đỏ + dòng lỗi.
  `--tat-ca` (mọi PR mở của agent), `--khong-kich`. Mã thoát 0/1/2/3/4/5. Test `scripts/test-ci-cho.sh` (22 ca, `gh`/`curl` giả) chạy trong CI.
- `check-standards.sh` **mục 5h** (LƯU Ý, mọi repo): workflow chạy cho `pull_request` thiếu `workflow_dispatch`.
- `GIT_WORKFLOW.md` v2.2.0: 4.1 test theo **đồ thị phụ thuộc** + chạy đủ test sau sync đổi nguyên văn (KN1); **4.6 CI và sự cố GitHub**
  (`workflow_dispatch` bắt buộc cho workflow PR, nhận dạng sự cố, "đường nhanh" khuyến nghị); mục 6 cấm `--admin`/`bypass_actors`/nới
  ruleset/commit rỗng/đóng-mở PR lặp/nhờ duyệt hộ khi sự cố.
- `AGENT_PROTOCOL.md` v2.13.0 **mục 4.3.2** chờ CI theo SHA, githubstatus trước khi nghi workflow. `SECURITY_BASELINE.md` v3.7.1 mục 12.4: sự cố
  CI không phải lý do nới lớp bảo vệ.
- **LO2**: `network-egress.json` thêm `"kind": "app" | "library"` (mặc định `app`); `library` được `update_hosts: []`, các kiểm khác giữ nguyên
  (ADR-0008 mục 2.6 điểm 5, `templates/network-egress.README.md`); test egress 44 ca.
- KN1: `logs/NN1_TRACKER.md` dòng website chính; cổng `og-image.png` KHÔNG LÀM ở `check-standards.sh` (cổng chạy trước bản dựng) ⇒ phiên
  website chính kiểm bằng `curl` khi đối chiếu.
- CI nối thêm `test-projects-inventory.sh` (33 ca, còn để ngỏ ở 12.2.0).
- Phase **CI1b** (phiếu KN4 - lần chạy THẬT đầu tiên của `ci-cho.sh` lúc sự cố, PR #194: 300s không có check ⇒ tự dispatch ⇒ xanh, agent
  không can thiệp; sự kiện PR tới trễ 8 phút 29 giây). Sửa 2 lỗi lộ ra trước khi phân phối: (1) kết luận theo check-run **mới nhất theo
  tên** (trước đây đếm mọi check-run ⇒ chạy lại job trên cùng SHA vẫn báo ĐỎ mãi, run trùng bị đếm đôi); dòng lỗi lấy run id từ
  `html_url` của check-run đỏ thay cho bộ lọc `actions/runs?head_sha=`; (2) đã dispatch ⇒ sau khi xanh chờ thêm `CI_CHO_SAU_KICH`
  (mặc định 300s) cho run trễ. Thêm: đích là PR ⇒ đối chiếu `required_status_checks` của ruleset nhánh đích, thiếu ⇒ **thoát 5**.
  Đối chiếu cả bảo vệ nhánh cổ điển (`branches/<base>/protection`); xanh mà PR vẫn `blocked` ⇒ in `LƯU Ý` (đo ở #192).
  `test-ci-cho.sh` 22 ca. Bằng chứng đo ghi ở `GIT_WORKFLOW.md` 4.6; `AGENT_PROTOCOL.md` 4.3.2 mã thoát 5.

---

## 12.2.0 - 03/12/2026

Phase **CT1** (chủ dự án yêu cầu: tên thư mục dự án chuyên nghiệp, một nguồn sự thật cho agent, sẵn sàng bàn giao/chuyển nhượng).

- **ADR-0010** (chủ dự án chọn phương án "Lai"): bố cục `~/projects/<org>/<kind>-<slug>` - org đóng `tsumind`/`xanuicam`/`personal`/`external`
  là ranh giới tài khoản, token, quy tắc agent, bàn giao; tên chuẩn `<org>/<kind>-<slug>` duy nhất trong phiếu/STATE/AKB; repo mới đặt remote
  = `<kind>-<slug>`, repo đã có người dùng cài GIỮ tên remote (ánh xạ `aliases`); 5 tầng điều hướng agent L0 → L1 → L1b → L2 → L3, `CLAUDE.md`
  mọi tầng chỉ `@AGENTS.md`. Không chọn `sops+age` của bản nháp (ADR-0007 đã loại).
- **`docs/PROJECTS_LAYOUT.md` v1.0.0** (chuẩn, áp ngay cho dự án MỚI) và **`docs/PROJECTS_MIGRATION.md` v1.0.0** (Phase CT0-CT7, cổng G0/G1/G3,
  quy trình 11 bước chuyển một dự án kể cả thư mục phiên Claude Code, hoàn tác, tiêu chí `transfer_ready`).
- `templates/projects/`: `project.schema.json` (`.tsu/project.json`, `PRJ-NNNN`), mẫu, `claude-settings.repo.json` (`permissions.deny` lớp hai),
  `AGENTS.workspace.md`, `AGENTS.org.md`, `CLAUDE.thin.md`, `projects-map.tsv`.
- `scripts/projects-inventory.sh` (CHỈ ĐỌC: bảng mục, `--tom-tat`, `--kiem-ten`, `--tim` theo bí danh; remote rút gọn, không in thông tin đăng
  nhập) + `scripts/test-projects-inventory.sh` (33 ca). Chưa nối CI (PR workflow riêng).
- `NAMING_CONVENTION.md` 1.2.0 mục 6.2 trỏ chuẩn mới. Danh sách dự án ngoài TsuMIND chỉ ở bản đồ máy (repo này công khai).

---

## 12.1.1 - 03/12/2026

PATCH - sửa cách đồng bộ và cổng 5g theo phiếu `LO1` (tsuguard) và đề xuất của tsufiles; không thêm quy tắc.

- `sync-standards.sh`: danh sách script chép xuống lấy thêm từ **gói nguồn** `scripts/sync-scripts.list` (tên `*.sh`, không đường dẫn) -
  cổng mới thêm ở bản sau vẫn được chép dù repo con còn chạy bản sync này. Vẫn không tự ghi đè chính nó (thiết kế cũ giữ nguyên).
- `check-standards.sh` 5g: workflow CHỈ có `workflow_dispatch` coi là đã tắt (không tự chạy); không đọc được `on:` ⇒ vẫn coi là đang bật.

**Nâng cấp ở repo con - bẫy khi lên v12.x từ bản trước v12.1.1**: `scripts/sync-standards.sh` cũ có danh sách script cố định, không chép
`check-network-egress.sh` ⇒ cổng 5f trượt "thiếu check-network-egress.sh". Cách làm: `./scripts/sync-standards.sh --ref v12.1.1` →
`cp .standards/scripts/sync-standards.sh scripts/sync-standards.sh && chmod +x scripts/sync-standards.sh` → chạy sync lại lần nữa.

## 12.1.0 - 02/12/2026

Phiếu `PH3` (chủ dự án yêu cầu 02/12/2026). MINOR: thêm quy tắc làm việc, không đổi cổng.

- **Tiếng Việt tuyệt đối** - `AGENT_PROTOCOL.md` v2.12.0 mục 6.4: mọi lập trình viên/agent/subagent trao đổi, thảo luận, trả lời chủ
  dự án bằng tiếng Việt có dấu; tin nhắn giữa phiên, phiếu, STATE/PLAN, ADR, AKB, commit, PR, ghi chú phát hành cũng tiếng Việt;
  công cụ hay phiên khác dùng tiếng Anh vẫn trả lời tiếng Việt; định danh mã, lệnh, đường dẫn, lỗi trích nguyên văn giữ nguyên.
- **Phiếu trao đổi liên dự án** - mục 7.2: sự kiện bắt buộc có phiếu ở repo nhận (`WEB` website chính, `KN` kinh nghiệm, `XD`
  xung đột, `HD` hợp đồng dùng chung, `LO` lỗi ở repo khác); phiên gửi chỉ thêm tệp phiếu + nhắn; vòng đời MỞ → HOÀN THÀNH/KHÔNG
  LÀM, phiên nhận điền "Kết quả", quá 7 ngày báo phiên điều phối. Mục 2 (mở phiên) đọc phiếu gửi tới mình; mục 5 (đóng phiên)
  kiểm đã gửi phiếu.
- **Website chính** - `PRODUCT_POLICY.md` v5.1.0 mục 5.1 điểm 7: website sản phẩm thay đổi ⇒ phiếu `WEB` cho `tsumind-org/tsumind`;
  phiên website chính đối chiếu rồi cập nhật `tsumind.com/apps`.
- **ADR-0009 bổ sung** (chủ dự án đồng ý 02/12/2026): mục 2.4.1 - phần chạy trong WSL của sản phẩm Windows là bản Windows khi tệp Linux
  tĩnh nằm trong gói Windows đã ký, cài bằng lệnh của app vào `~/.local/bin` + kiểm SHA-256 (phiếu `KN1` từ tsuguard); asset `linux-*`,
  `.deb`/`.rpm`, APT vẫn là phát hành Linux. Mục 4: TsuFiles macOS DỪNG, chưa ấn định (bỏ mốc quý 1/2027).
- **ADR-0008 mục 2.3 điểm 4 làm rõ** (chủ dự án ủy quyền 02/12/2026): IP riêng chặn mặc định, mở hẹp từng đích chỉ qua gói đã ký
  bằng khoá đã ghim (≤ `/24`, ≤ `/64`, ≤ 16 mục) + người dùng xác nhận; loopback/link-local/kim loại đám mây luôn chặn. Mẫu: ADR-0007
  của tsutmylink (đã duyệt).
- Mẫu mới `docs/templates/PHIEU_TRAO_DOI.md`, `docs/templates/PHIEU_WEBSITE_CHINH.md`; `AGENTS.md`, `templates/AGENTS.downstream.md`,
  `docs/00-INDEX.md` trỏ tới quy tắc mới.

**Nâng cấp ở repo con**: sync `v12.1.0`; không có cổng mới. Website chính nhận phiếu `PH3` (đối chiếu sản phẩm hiện có lên
`tsumind.com/apps`).

## 12.0.0 - 02/12/2026

**MAJOR** - phiếu NB1 (chủ dự án quyết D-NB1/D-NB5) + yêu cầu trực tiếp của chủ dự án 02/12 (phiếu UT1). Hai quyết định toàn hệ, áp mọi repo.

- **ADR-0008 "Dữ liệu tuyệt đối ở thiết bị"**: sản phẩm chỉ dùng mạng theo danh sách đóng E1 (GET bản kê phiên bản có chữ ký, chỉ header
  `X-Tsu-App`), E2 (tải gói đã ký), E3 (cơ chế cửa hàng), E4 (mạng nội bộ), E5 (ngoại lệ chức năng chính - ADR repo + chủ dự án duyệt;
  khuôn tối thiểu theo D-NB5 của Tsu Tmy LINK: chỉ HEAD, đích người dùng nhập, tắt mặc định, chặn IP riêng...). Bỏ tài khoản/đăng nhập,
  telemetry, báo lỗi qua mạng ("Xuất báo lỗi ra tệp"), chứng thực app gửi máy chủ, SDK bên thứ ba có mạng, phông/CDN lúc chạy. Pro: cửa
  hàng (kiểm trên thiết bị) hoặc giấy phép ngoại tuyến `.tsulic` (Ed25519, `revoked_lic` trong bản kê); GIỮ SKU `tsudev_pro` đã công bố.
- **ADR-0009 "Thứ tự nền tảng tuyệt đối"**: website giới thiệu riêng (tối giản, không trùng) → Windows hoàn thiện (`.exe` theo người dùng +
  `winget`/`scoop`) → Android. **Linux/macOS/iOS dừng ngay**, chỉ làm khi chủ dự án ấn định ngày (ghi ADR-0009 mục 4 + Phase `⏰` ở PLAN
  repo); riêng **Lotus Share** làm Linux song song. Bản đã phát hành giữ, bản kê `paused: true`.
- `PRODUCT_POLICY.md` **v5.0.0** (mục 2, 3.3, 3.7, 4, 5.1, 6, 7.1, 7.2, 7.4 + 7.4.1 lịch sử, 7.6, 7.7 lịch sử, 8); sửa lệch báo từ
  tsufiles-c8: `/og.png` ⇒ `/og-image.png`, bỏ header tài khoản khỏi phần dùng chung của website.
- `APP_INTEGRITY.md` **v2.0.0** (I1-I5, mục 2.2-2.3, 3 lịch sử, 4 máy chủ tệp tĩnh, 8); `LANGUAGE_SELECTION.md` **v4.0.0** mục 5.3;
  `SECURITY_BASELINE.md` **v3.7.0** mục 12.8; `AUTH_AND_ACCOUNT.md`, `CROSS_DEVICE_LOGIN.md`, `ECOSYSTEM_IDENTITY.md` 4.3 thành LỊCH SỬ với
  người dùng sản phẩm; `CONTROL_PLANE.md` ghi chú; `AGENTS.md` 7.2, `templates/AGENTS.downstream.md`, `00-INDEX.md`.
- **Cổng mới** `scripts/check-network-egress.sh` (URL ngoài danh sách, SDK mạng đã biết trong tệp phụ thuộc, CSP `connect-src`, Android
  `allowBackup`/cleartext/quyền Wi-Fi; fail-closed) + `templates/network-egress.json` + README + `scripts/test-check-network-egress.sh`
  41 ca (CI); bỏ phần `userinfo@` (`https://user:tok@host`) trước khi tách host; bỏ qua test Rust (`tests.rs`, khối `#[cfg(test)] mod` nội tuyến). Vào gói đồng bộ. `check-standards.sh` thêm **5f** (egress: có tệp khai ⇒ TRƯỢT được; repo phát hành chưa khai ⇒ LƯU Ý) và
  **5g** (job macOS/iOS ⇒ TRƯỢT trừ khi `ARCHITECTURE.md` có `Lịch nền tảng (ADR-0009)` đã tới ngày; đóng gói Linux ⇒ LƯU Ý, miễn Lotus Share).

**Nâng cấp ở repo con** (phiếu `20261202-UT1` mọi repo trên máy, `20261202-NB1R` repo hệ TsuMIND; theo dõi `logs/UT1_TRACKER.md`):
1. `./scripts/sync-standards.sh --ref v12.0.0`.
2. Gỡ/tắt job CI macOS/iOS NGAY (cổng 5g TRƯỢT); tắt đóng gói Linux (trừ Lotus Share); bản kê `paused: true` cho nền tảng dừng.
3. Kiểm kê đường mạng, lập Phase gỡ tài khoản/báo lỗi mạng/chứng thực trước bản phát hành kế tiếp; khai `network-egress.json`.
4. Website: trạng thái nền tảng đúng, `.exe` + lệnh `winget`/`scoop`, tối giản, `/og-image.png`.

## 11.9.0 - 02/12/2026

**MINOR** - phiếu KV1 (chủ dự án yêu cầu 02/12): kho bí mật có CLI cho máy agent, thay đường clipboard.

- **ADR-0007** (đã chấp nhận theo ủy quyền): Bitwarden Secrets Manager gói Free, máy chủ US; 3 project + 3 machine account chỉ đọc theo
  nhóm quyền ADR-0003 (đủ cho 50+ repo); KeePassXC sẵn có làm kho của người; loại 1Password (phí), Infisical (5 identity), KeePassXC/
  `pass`/`sops` cho máy (không thu hồi/không quyền theo nhóm), tự dựng Vaultwarden/OpenBao (vận hành).
- **`SECURITY_BASELINE.md` v3.6.0** mục 12.7; **`AGENT_PROTOCOL.md` v2.11.0** mục 6.3 dạng lệnh `tsu-kv`.
- **`scripts/kv/`**: `tsu-kv.py` (cổng duy nhất vào kho, không in giá trị, ghi tệp 600 nguyên tử, nhật ký cục bộ), `cai-kv.sh` + `bws.sha256`
  (`bws` 2.1.0 ghim sha256, đối chiếu 3 nguồn), `test-tsu-kv.py` 21 ca với `bws` giả; đưa `tsu-nhan-bi-mat` + `tsu-clip.ps1` vào git (A2).
- **`noleak-guard.py`**: chặn `bws secret|run`, `bws -t`, ghi project; `tsu-kv chay -- printenv/env/echo/bash/curl -v`, `tsu-kv dat-khoa`
  từ agent; cho phép `so-han.py them` với đường dẫn tệp bí mật (chỉ ghi siêu dữ liệu - lỗi chặn nhầm 02/12); ngoại lệ python chỉ khi
  script là đối số đầu. `noleaklib.py`: mẫu nhận diện access token Bitwarden SM. Test 68/68.

## 11.8.0 - 02/12/2026

**MINOR** - phiếu MH1 bước 2: mã hoá tại chỗ khoá PEM bản rõ mà agent không phải đọc khoá.

- **`scripts/agent-hooks/noleak-inspect.py --ma-hoa-pem <BIEN_PASS> <tệp.pem>`**: passphrase từ biến môi trường (không qua argv); PKCS#8
  AES-256-CBC, PBKDF2-HMAC-SHA256 200000 vòng; so khoá công khai trước/sau và đọc lại tệp tạm, chỉ khi khớp mới `shred` bản rõ; từ chối
  `/mnt/*`, symlink, passphrase < 20 ký tự; không in phần nào của khoá. `noleak-guard.py` KHÔNG đổi (không nới hook).
- `test-noleak-guard.py`: 13 ca `--ma-hoa-pem` (Ed25519 + RSA giả) - sửa lỗi test cũ nằm sau `sys.exit` nên chưa từng chạy.
- Chuỗi nhận diện định dạng PEM trong mã đánh dấu `gitleaks:allow` (dương tính giả).

## 11.7.0 - 02/12/2026

**MINOR** - phiếu PH2 + AM2 (chủ dự án yêu cầu 02/12): quyền máy cho agent tự gộp/gắn tag/phát hành không cần chủ dự án thao tác.

- **`AGENT_PROTOCOL.md` v2.10.0** mục 6.3: dạng lệnh chuẩn gộp / duyệt (ADR-0005) / tag / release / secret Worker - MỖI lệnh một lời gọi
  (lệnh ghép không khớp quy tắc cho phép); cấm cứng `--admin`, gộp bằng tài khoản người duyệt, xoá/dời tag.
- **`scripts/cap-quyen-agent-may.py`** (chủ dự án chạy - harness không cho agent tự sửa quyền): xem trước mặc định, `--ghi` sao lưu rồi
  chỉ THÊM quy tắc vào `~/.claude/settings.json`, thay dòng `hard_deny` cũ bằng bản khớp ADR-0005.
- Phiếu `20261202-PH2`, `20261202-AM2`.

## 11.6.1 - 02/12/2026

**PATCH** - cổng kiểm + gói đồng bộ (tệp nhạy cảm, chủ dự án duyệt theo ADR-0005).

- **`sync-standards.sh`**: `kiem-tai-khoan-may.sh` vào gói đồng bộ (`SYNC_SCRIPTS`) - `~/.claude/CLAUDE.md` gọi
  `.standards/scripts/kiem-tai-khoan-may.sh` nhưng gói chưa chép (phiên tsulink báo 02/12; phiếu SY1).
- **`check-standards.sh` mục 5e** (LƯU Ý): repo con có workflow phát hành sản phẩm mà thiếu `app-integrity.json`, hoặc tệp khai sai
  (`v`, `product`, `channels`, `platforms` thuộc danh sách cố định, `update_gate.test` phải tồn tại) - `APP_INTEGRITY.md` mục 8.1 (CN1).
  Test `scripts/test-check-app-integrity.sh` 6 ca, thêm vào CI.



**MINOR** - phiếu CN1 (phiên tsufiles, yêu cầu chủ dự án 27/11): mọi bản đã phát hành, khi có bản mới, mở lên phải thấy yêu cầu cập nhật.

- **`APP_INTEGRITY.md` v1.2.0**: mục 2.1.1 `latest` theo kênh + **nền tảng** (`platforms`, `paused`; `latest` cấp kênh = nhỏ nhất để bản
  cũ không bị khoá oan; `X-Tsu-App` thêm phần nền tảng tuỳ chọn) - lấp lỗ hổng TsuFiles tạm dừng macOS bị khoá mà không có bản; mục 2.4
  bản đã phát hành chưa có cổng (`426`, kênh tự nâng, thông báo website - không hứa bản cũ tự báo); mục 2.5 chuyển tiếp cơ chế riêng (giữ
  đường cũ, bản kế tiếp đọc bản kê chung); mục 6 test chốt chặn nền tảng + test "bản cũ thấy yêu cầu cập nhật"; mục 7 hạn chót = bản phát
  hành kế tiếp; mục 8.1 **cổng phát hành `MUST`** + tệp khai `app-integrity.json`. Giữ Q-I1 "khoá ngay" (không ân hạn).
- `GIT_WORKFLOW.md` v2.1.0 mục 5 bước 7, `PACKAGING.md` v1.3.0 mục 9: dòng checklist "Bản cũ mở lên có thấy yêu cầu cập nhật không?".
- Kiểm tự động `app-integrity.json` trong `check-standards.sh`: tách sang PR riêng (tệp cổng kiểm - chủ dự án duyệt), ở mức LƯU Ý trước.

## 11.5.0 - 02/12/2026

**MINOR** - phiếu WR1 (sự cố hỏng `ext4.vhdx` của WSL 27-28/11/2026): chuẩn mới an toàn ổ đĩa/WSL.

- **`docs/DISK_AND_WSL_SAFETY.md` v1.0.0** (mới): D1 tiền kiểm (ổ trống < 15% ⇒ chặn, `HealthStatus`, dirty bit, điểm hoàn tác),
  D2 VHDX (không đụng khi distro chạy, chờ theo điều kiện thay `sleep N`, ổ trống >= VHDX + 10%, `wsl --export` trước), D3 không phụ thuộc
  module `Microsoft.PowerShell.Utility`, D4 nhật ký TRƯỚC/SAU + idempotent + hoàn tác, D5 phát hiện tệp toàn byte 0, D6 test trong
  Sandbox/VM; mục 2 quy tắc agent; mục 3 danh mục kỹ thuật khắc phục đã kiểm chứng; mục 4 phân công sản phẩm.
- **`AGENT_PROTOCOL.md` v2.9.0** mục 6: agent không tắt WSL của chính mình, không sửa VHDX/thiết bị khối; máy nghi nhiễm thì
  fetch/clone tắt credential helper.
- Phiếu con WR1-DISK/CWICO/GUARD/TRAMON đặt ở tsudisk, tsucwico, tsuguard, tsutramon (repo con tự commit khi xử lý).



**PATCH** - phiếu TM1b (phiên tsutramon, 25/11): đường dẫn logo Tsu Tramon trong bản sắc.

- `tokens/products/trafficmonitor.json`: `seed.source` → `assets/brand/source/logo-tsutramon.png` (repo tsutramon đổi tên tệp, #102);
  ghi chú seed: logo cú dùng chung nay là TsuMIND. Giữ `id` `trafficmonitor` (website tsutramon dùng `data-product="trafficmonitor"`).
  Màu không đổi (ảnh nguồn cùng nội dung).
- `DESIGN_SYSTEM.md`: ghi chú chọn sắc độ gọi đúng tên TsuTramon.

## 11.4.0 - 02/12/2026

**MINOR** - phiếu GI1 (phiên tsuguard): mẫu `.gitignore` theo tên giấu tệp mã nguồn; quyết định gói GitHub cho repo Private.

- **`scripts/check-standards.sh` mục 3c** (LƯU Ý, chưa TRƯỢT): tệp mã nguồn dưới `src/ lib/ crates/ app(s)/ packages/ tools/ scripts/ workers/...`
  bị một luật ở `.gitignore` GỐC giấu (ca thật: `src/secret.rs` của tsuguard bị `*secret*`). Bỏ qua thư mục sinh/phụ thuộc và `.gitignore`
  con do công cụ sinh. Test `scripts/test-check-ignored-source.sh` (6 ca), chạy trong CI.
- **`GITIGNORE_POLICY.md` v2.1.0 mục 8**: ưu tiên đổi tên tệp; ngoại lệ hẹp đúng đường dẫn đặt SAU mẫu chặn; tệp có giá trị bí mật thì tách
  giá trị trước; build thử từ `git clone` sạch khi push lần đầu/chuyển máy/đổi `.gitignore`.
- **ADR-0006**: org `tsumind-org` giữ gói Free; repo mặc định Public, repo Private dùng lớp bù (gitleaks + CodeQL bằng workflow + quy trình PR).
- Quét toàn máy 02/12: ngoài tsuguard chỉ `tsudev/scripts/console-secrets.sh` bị giấu (phiếu GI1T ở repo tsudev, chờ chủ dự án xem).
- Repo con: `sync-standards.sh --ref v11.4.0`.

## 11.3.1 - 02/12/2026

**PATCH** - sửa cổng kiểm báo đạt sai (phát hiện khi chạy thật sau v11.3.0).

- **`scripts/kiem-tai-khoan-may.sh`**: khi `GH_TOKEN`/`GITHUB_TOKEN` đang đặt (cách agent gọi lệnh ghi theo ADR-0005), `gh auth status`
  báo tài khoản của token môi trường là active, che tài khoản active thật trong `hosts.yml` ⇒ người duyệt bị chuyển thành active vẫn
  ra OK. Nay script bỏ các biến token môi trường trước khi kiểm và bỏ qua dòng `(GH_TOKEN)`/`(GITHUB_TOKEN)`; test thêm ca
  `env-che-active` (38 ca).
- Repo con: `sync-standards.sh --ref v11.3.1`.

## 11.3.0 - 02/12/2026

Phiếu `20261202-AM3` (từ tsufiles, chủ dự án yêu cầu); chủ dự án chốt "Đổi ADR, có rào chắn" trực tiếp với phiên điều phối. **MINOR** -
nới một quy tắc bảo mật có rào chắn (ADR theo `SECURITY_BASELINE.md` 12.4 điểm 8).

- **ADR-0005** (thay một phần ADR-0004 mục 2.1, 2.4): tài khoản người duyệt `nguyentrangtinhsu` (vai trò `nguoi-duyet`) ĐƯỢC đăng nhập
  `gh` trên máy nhưng KHÔNG BAO GIỜ active; agent dùng nó chỉ cho `gh pr review --approve` vùng code owner, khi PR tác giả `agent`, mọi
  check xanh, đã đọc toàn diff và không tệp nhạy cảm (workflow/cổng kiểm, `CODEOWNERS`/ruleset, `LICENSE*`/`NOTICE*`/cổng bản quyền,
  phát hành/ký/updater/deploy production, khoá/chứng thư, kênh ủng hộ) - những PR đó vẫn chờ chủ dự án.
- **`scripts/kiem-tai-khoan-may.sh`**: `nguoi-duyet` đăng nhập ⇒ OK; thoát 1 khi tài khoản **active** không phải `agent`; không đọc được
  tài khoản active ⇒ thoát 2 (fail-closed). Chế độ mới `--tep-nhay-cam` (đọc `gh pr diff --name-only` từ stdin). Test 8 ⇒ 37 ca (CI).
- `AGENT_PROTOCOL.md` v2.8.0 mục 6.2-6.3; `SECURITY_BASELINE.md` v3.5.0 mục 12.5; `templates/tai-khoan-may.tsv` (nhãn + phạm vi người duyệt).
- Bẫy ghi nhận: `gh auth login` làm tài khoản mới thành active ⇒ PR đứng tên người duyệt (tsufiles#175). Sau login: `gh auth switch
  --user tsudev-tsudev`; thao tác ghi đặt `GH_TOKEN=$(gh auth token --user tsudev-tsudev)`.
- Repo con: không cần sửa mã; `sync-standards.sh --ref v11.3.0`.

## 11.2.0 - 02/12/2026

Phiếu `20261202-AM2` (từ lotus-share, chủ dự án yêu cầu); chủ dự án chốt trong phiên điều phối. **MINOR** - mở rộng ủy quyền, không
bỏ điều cấm nào.

- **ADR-0004** (mở rộng ADR-0002): danh sách tài khoản máy `~/.local/share/tsumind/tai-khoan-may.tsv` (vai trò `agent`/`cam`/
  `ngoai-pham-vi`/`nguoi-duyet`) là nguồn sự thật; agent tự gộp PR Dependabot **vá/minor** khi đủ rào chắn (semver, `0.x` minor =
  MAJOR; chỉ lockfile/khai phụ thuộc/`uses:`; SHA action khớp tag; không chạm workflow phát hành; không script cài mới; CI xanh).
- **`scripts/kiem-tai-khoan-may.sh`** + test 8 ca (CI): thoát 1 khi có tài khoản lạ hoặc người duyệt đăng nhập trên máy;
  `--vai-tro <login>` phân loại tác giả PR. Mẫu `templates/tai-khoan-may.tsv`.
- Tài khoản người duyệt `nguyentrangtinhsu` đã đăng xuất khỏi `gh` máy (chủ dự án chọn); `SECURITY_BASELINE.md` 12.5 thêm `MUST NOT`
  đăng nhập người duyệt trên máy agent.
- `AGENT_PROTOCOL.md` v2.7.0 mục 6.3, 7.1 điểm 4.
- Repo con: không cần sửa mã; `sync-standards.sh --ref v11.2.0`. Khi sửa `dependabot.yml` `SHOULD` thêm `cooldown: default-days: 3`.

## 11.1.1 - 02/12/2026

Phiếu `20261201-TM7U` (từ tsutramon). **PATCH** - sửa cổng kiểm báo đạt sai.

- **`scripts/check-naming.sh`** quét cả tệp UTF-16 có BOM (`FF FE`/`FE FF`): trước đây `git grep -I` coi `.rc` là nhị phân ⇒ xanh
  giả (tsutramon: `.rc` còn tên cũ trong khi `resource.h` đã đổi ID). Tệp được `iconv` sang UTF-8 rồi quét cùng mẫu, kết quả dạng
  `<tệp>:<số dòng>:` nên allowlist/`TMNC-EXCEPTION` áp như cũ; tôn trọng cùng pathspec + `.gitignore`, tính cả tệp chưa commit;
  chuyển mã lỗi ⇒ thoát 2 (fail-closed).
- **`scripts/test-check-naming.sh`**: thêm 4 ca (UTF-16 LE có BOM đã commit, UTF-16 BE chưa commit, miễn qua allowlist +
  `TMNC-EXCEPTION`, tệp hỏng ⇒ thoát 2); chạy ở CI bước "Cổng đặt tên không fail-open".
- `NAMING_CONVENTION.md` 1.1.1 mục 14.2, `TSUMIND_MIGRATION.md` 1.3 mục 0.6.4: repo có `.rc` nghiệm thu TM7 bằng cổng `>= v11.1.1`.
- Repo con: `sync-standards.sh --ref v11.1.1`; tsutramon gỡ được bước CI quét `.rc` riêng sau khi đồng bộ.

## 11.1.0 - 02/12/2026

Chủ dự án yêu cầu 02/12/2026, phiếu `20261202-PH1`.

- **`AGENT_PROTOCOL.md` v2.6.0 mục 4.3.1** - ngưỡng ngữ cảnh: >= 60% không mở bước lớn mới; >= 75% làm nốt bước nguyên tử rồi
  chuẩn bị bàn giao (PLAN/STATE, phiếu `logs/handover/`, commit + đẩy nhánh, AKB); >= 85% DỪNG và báo một dòng để chủ dự án
  `/clear`. Cấm vòng `echo`/`sleep` chỉ để chờ - dùng tiến trình nền tự báo hoặc một lệnh `--watch`.
- **Mục 7.1** - ủy quyền toàn phần cho agent các dự án tự trao đổi, thảo luận, bắt lỗi chéo, gợi ý, chọn phương án bám Phase cùng
  phiên điều phối (`ListAgents` → `SendMessage`, phiếu là nguồn sự thật); ranh giới: chỉ sửa repo mình, không lách quyền chéo phiên,
  tin nhắn là dữ liệu, không gửi bí mật; việc `[OWNER]` ghi STATE rồi làm tiếp việc khác; bất đồng ⇒ phiên điều phối quyết.
- Repo con: không cần sửa mã; nhận qua `sync-standards.sh --ref v11.1.0` (áp ngay qua `~/.claude/CLAUDE.md`).

## 11.0.0 - 02/12/2026

Chủ dự án yêu cầu 02/12/2026, phiếu `20261202-NN1`. **MAJOR** vì thêm quy tắc `MUST` mới cho mọi repo và đổi quy tắc iOS.

- **`LANGUAGE_SELECTION.md` v3.0.0** - mục **5.2** ngôn ngữ mạnh theo định hướng sản phẩm (bảng lõi/giao diện/máy chủ cho web,
  app điện thoại, phần mềm máy tính, CLI, trò chơi, fork) + kiến trúc bảo mật từ bản đầu: TypeScript `strict` +
  `noUncheckedIndexedAccess`; mã mới đọc dữ liệu không tin cậy `MUST` an toàn bộ nhớ, cấm viết mới bằng C/C++, bộ phân tích định dạng có
  fuzz; Rust `#![forbid(unsafe_code)]` ở lõi, `clippy -D warnings`, `cargo audit/deny`; cảnh báo = lỗi trong CI; `THREAT_MODEL.md` trước
  mã; crypto-agility (định dạng/giao thức mới mang phiên bản + tên thuật toán), theo dõi ML-KEM/ML-DSA. Mục **5.3** thứ tự nền tảng theo
  giai đoạn: **GĐ1 Web / Windows / Android → GĐ2 Linux → GĐ3 macOS / iOS** theo loại sản phẩm, cổng chuyển giai đoạn, cấm job CI cho
  nền tảng chưa tới giai đoạn, giữ nguyên bản đã phát hành ở nền tảng GĐ sau.
- **`PRODUCT_POLICY.md` v4.0.0** - mục 2/2.1: iOS sang GĐ3, **bỏ** yêu cầu dựng iOS song song Android (chỉ giữ khả năng chuyển: lõi không
  phụ thuộc nền tảng, bundle id chốt sẵn); mục **5.1** mới: mỗi sản phẩm một website `<ten>.tsumind.com` từ GĐ1, dùng chung lớp nền nhưng
  bố cục trang chủ riêng (khác ít nhất kiểu hero + bố cục khối tính năng), khối bắt buộc, kỹ thuật/SEO/header bảo mật.
- **`KNOWLEDGE_BASE.md` v1.1.0** - "nâng thành quy ước": cái hay có tác động toàn hệ ⇒ phiếu cho phiên điều phối kèm ID AKB.
- `templates/AGENTS.downstream.md`: dòng khai giai đoạn nền tảng + website sản phẩm.
- **Hướng dẫn nâng cấp** (repo con): `./scripts/sync-standards.sh --ref v11.0.0` hai lượt; rồi (1) `docs/ARCHITECTURE.md` thêm mục
  "Nền tảng theo giai đoạn" (GĐ hiện tại + cổng chuyển) và "Website sản phẩm" (kiểu hero, thứ tự khối, điểm nhấn); (2) khai 2 dòng mới ở
  `AGENTS.md` mục B.1; (3) bật cảnh báo = lỗi / `strict` nếu chưa (PR riêng, sửa hết cảnh báo trước khi bật); (4) KHÔNG gỡ job CI/`ios/`
  đã có. Không đổi mã đang chạy chỉ để theo bảng 5.2 (mục 8 điểm 5).

## 10.11.0 - 02/12/2026

Phiếu `20261201-TK1` (từ phiên game-kit) + `HT1`; chủ dự án tự merge ADR-0003 (PR #134).

- **ADR-0003 ĐÃ CHẤP NHẬN** (02/12/2026): token nền tảng phân tầng theo (tài khoản × nhóm quyền) thay quy tắc "mỗi dự án một token"
  (30/11/2026). Tầng 0: deploy production qua CI (Environment `production`, secret môi trường, action ghim SHA); tầng 1: token dùng chung
  `~/.config/tsumind/<nen-tang>-<tai-khoan>-<nhom-quyen>.env`; tầng 2: token riêng dự án chỉ khi nền tảng cô lập được tài nguyên, tài
  khoản khác/khách hoặc dữ liệu cá nhân production; hạn: ghi production <= 30 ngày, còn lại <= 90 ngày, không token vô hạn.
  `SECURITY_BASELINE.md` v3.4.0 mục 12.2 (hàng "Phạm vi") + **12.6** (mới, kể cả điểm 4: sổ hạn token của máy).
  `templates/AGENTS.downstream.md`: dòng khai tầng token. **Repo con**: làm phiếu con TK1/HT1 do phiên điều phối phát.
- **Sổ hạn token của máy (HT1)**: `scripts/agent-hooks/so-han.py` (`kiem`/`ics`/`them`; CHỈ siêu dữ liệu, từ chối chuỗi giống bí mật;
  cột `ten_hien_thi` + `trang_quan_ly` để tìm token trên dashboard); `phase-context.py` nhắc đầu mọi phiên khi token còn <= 14 ngày, đã
  hết hoặc không hạn. Test `test-so-han.py` (23 ca) chạy trong CI. Cài lại hook: chép `scripts/agent-hooks/*` vào `~/.claude/hooks/`.
- **`TSUMIND_MIGRATION.md` v1.2 mục 0.5.1** (phiếu DL1 từ qulythuchi): bảng định danh ngầm quyết định thư mục dữ liệu (Flutter
  Windows `Runner.rc`, Linux `APPLICATION_ID`, macOS Bundle ID, Android, Tauri `identifier`, .NET); PR đổi định danh `MUST` có test
  nâng cấp/bước chép, `MUST NOT` gộp vào PR đổi chữ thương hiệu. **Repo app**: kiểm theo bảng trước TM7/D-16.
- **Sửa `noleak-inspect.py`** (sự cố MH1 01/12): dòng bí mật thô có `=` đệm (base64) hoặc `:` khớp mẫu KEY=VALUE/YAML bị in nhầm như tên
  khoá ⇒ tên khả nghi nay coi là dòng thô (`RAW_TOKEN`, HARD STOP), lớp in cuối chỉ hiện độ dài; thêm 5 ca kiểm thử giá trị giả.

## 10.10.0 - 01/12/2026

Phiếu `20261201-TM7X` (đề xuất từ `tsumind-ui-flutter`, bổ sung từ `tsumind`) + quyết định chủ dự án ADR-0002.

- **ADR-0002** (chủ dự án 01/12/2026): agent tự sửa và **tự merge** PR do tài khoản agent của máy tạo khi mọi check xanh + `CLEAN`
  + đã đọc diff; cấm `--admin`/bypass, sửa ruleset/cổng, Approve bằng tài khoản thứ hai; PR của tài khoản khác (người ngoài,
  Dependabot) chỉ thống kê + gợi ý cho chủ dự án. `AGENT_PROTOCOL.md` 6.3, `SECURITY_BASELINE.md` 12.5 bổ sung; ADR-0001 thay một
  phần. Phiếu `20261201-AM1` ở 31 repo.
- `scripts/hang-doi-phe-duyet.mjs`: thoát cả `\` và xuống dòng trong tiêu đề PR (CodeQL `js/incomplete-sanitization`).

- **Sửa lỗi cổng `scripts/check-naming.sh` báo `OK` giả (fail-open)**: mẫu `allowlist-legacy.txt` sai cú pháp BRE (vd. `\(` không
  đóng) và lỗi của chính `git grep` trước đây bị `|| true` nuốt. Nay thoát **2**; mẫu viết kiểu ERE `(a|b)` (BRE hợp lệ nhưng khớp chữ
  nguyên văn) in cảnh báo; quét cả tệp mới chưa commit (`--untracked`). Test `scripts/test-check-naming.sh` (6 ca, bản cũ trượt 3) chạy
  trong CI. `NAMING_CONVENTION.md` mục 13: mẫu là GNU grep BRE. **Repo con đồng bộ lại cổng** (`sync-standards.sh`).
- **Chữ hợp đồng TsuDEV → TsuMIND** (D-18): `PRODUCT_POLICY` v3.1.0 (3.7.3, 4.2, 7.5, 7.6...), `AUTH_AND_ACCOUNT` v5.1.0 (14.4.3, nhãn
  "Tài khoản TsuMIND"), `CROSS_DEVICE_LOGIN` v1.3.0 (mục 6-7: "TsuMIND không bao giờ hỏi mã này...", "Mã QR này không phải của
  TsuMIND."), `APP_INTEGRITY` v1.1.0 (2.2-2.3), `LOCAL_SYNC`, `DESIGN_SYSTEM`, `APPLE_CICD`. Gói `tsudev_ui` → `tsumind_ui`,
  `@tsudev/ui` → `@tsumind/ui`, `@tsudev/auth` → `@tsumind/auth` (D-16); `tokens/pro-themes.json` `name` → `tsumind-pro-themes`.
  Giữ nguyên: tên miền `tsudev.com` (D-15 - `tsumind.com` chưa trả `200`), tên dịch vụ đã bỏ (`TsuDEV Sync`, `@tsudev/sync`), câu trích
  lịch sử, hàng sản phẩm/màu `tsudev`, mã StoreKit `com.tsudev.pro.nam` (TM9). Thư viện/app so nguyên văn: đổi chuỗi + test trong cùng PR.
- `CROSS_DEVICE_LOGIN.md` mục 4.0 (mới): bộ quét nhận đúng hai tiền tố viết cứng `https://tsudev.com/x/` và `https://tsumind.com/x/`;
  IdP chỉ phát tiền tố mới khi đích trả đúng trang VÀ mọi app hạng A, B đã phát hành bộ quét hai tiền tố.
- `TSUMIND_MIGRATION.md` mục 0.6.3 + `scripts/b11/ruleset-check-rename.sh`: đổi tên check CI bắt buộc theo từng repo, ngay trước khi merge
  PR đổi tên job (không đổi một lượt toàn hệ - làm treo mọi PR đang mở). Đo: 8 check tên cũ ở 6 repo.

## 10.9.0 - 01/12/2026

- **ADR-0001** (`docs/adr/`, phiếu DUY1): cổng "Bảo vệ bản quyền" miễn trừ TẤT ĐỊNH thay chuỗi theo bảng `doi_ten_duoc_phep`
  (cặp cố định, một chiều, không regexp; dòng thêm = dòng xoá đã áp bảng, đúng thứ tự ở tệp bảo vệ). Không bao giờ miễn:
  LICENSE/NOTICE/COPYING/TRADEMARKS, chính cổng, cấu hình, workflow cổng, tệp thêm/xoá/đổi tên/không patch. Bác bỏ agent tự Approve.
- `templates/ban-quyen/`: bản cổng chuẩn (`bao-ve-ban-quyen.mjs` + 25 test, 2 workflow, `ban-quyen.example.json`, README). Vá lỗ cũ:
  xoá dòng `-- Copyright` (SQL/Lua) bị coi là tiêu đề diff; quá 3000 tệp ⇒ lỗi thay vì kết luận đạt.
- `scripts/hang-doi-phe-duyet.mjs`: hàng đợi phê duyệt toàn hệ (chỉ đọc) - PR có cổng đỏ / chờ team chủ sở hữu / thiếu review, kèm tệp cần duyệt.
- `check-standards.sh` mục 5d: cảnh báo cổng bản quyền ở repo con lệch bản chuẩn hoặc thiếu `doi_ten_duoc_phep`.
- `SECURITY_BASELINE.md` mục 12.5 (tài khoản duyệt tách khỏi máy agent), `AGENT_PROTOCOL.md` mục 6.2 (hàng đợi, không tự duyệt).

## 10.8.0 - 01/12/2026

- **D-19** (phiếu ACC1): `TSUMIND_MIGRATION.md` mục 0.4 + mục 0.6.2 - tài khoản chủ dự án nay `tsumind-tsudev`, tên `tsudev-tsudev`
  giữ bằng tài khoản thứ hai (bất khả xâm phạm cấp tài khoản); điểm (a)-(d): chuyển hướng repo cũ còn 301, `b4djl1h` trống,
  nhãn `gh` lệch tên thật, `CODEOWNERS @tsudev-tsudev` trỏ sai chủ thể; lộ trình 4 bước.
- `GIT_WORKFLOW.md` mục 7 (mới): không đổi tên tài khoản/org khi còn URL phụ thuộc; giữ tên cũ cùng lúc; `CODEOWNERS`/ruleset/updater
  chỉ team/org. `AGENTS.md` mục 4, `SECURITY_BASELINE.md` mục 6.3 bổ sung tương ứng.
- `check-standards.sh` mục 5c: cảnh báo `CODEOWNERS` dùng tên người/email/team org cũ + `GET codeowners/errors` (khi có `gh`);
  test `test-check-codeowners.sh`; CI truyền `GH_TOKEN` (chỉ đọc).
- `scripts/b11/gh-url-audit.sh --owner <tên>`: đo URL còn trỏ org/tài khoản cũ (thay bản chỉ đo `tsudev-org` ở `tsumind-infra`).
- `make-manifest.sh`: bỏ `__pycache__`, `*.pyc`, `.DS_Store` khỏi MANIFEST.

## 10.7.2 - 30/11/2026

- `TSUMIND_MIGRATION.md` mục 0.6.1: B11 thực tế (7 bẫy đo ở 15 repo), danh mục bắt buộc trước bước 5.
- `scripts/b11/`: công cụ đổi URL org hàng loạt (worktree, thay URL, mồi `sync-standards.sh` giữ ref đang ghim, xác minh chữ ký, PR, CI).

## 10.7.1 - 30/11/2026

- Mục 0.7: token Cloudflare thêm Notifications Edit, Registrar Domains Edit; thêm `render.env`.
- PLAN TM4: Phần A đã áp trên `tsumind.com` (TLS, DNSSEC, CT, WAF, Bot Fight, header, Email Routing, DMARC reject, CAA, Notifications);
  Registrar kiểm xong. TM8: Render kiểm sau đổi tên đạt.

## 10.7.0 - 30/11/2026

- **D-18 thực thi:** org `tsudev-org` đã đổi tên thành `tsumind-org`; repo `tsudev-standards` → `tsumind-standards`,
  `tsudev` → `tsumind`, `tsudev-ui-flutter` → `tsumind-ui-flutter`, `TsuGameLabs/tsudev-*` → `tsumind-*`.
- `sync-standards.sh` mặc định `REPO=tsumind-org/tsumind-standards`. Repo con `MUST` nâng lên `>= v10.7.0` trước bước 5
  (`TSUMIND_MIGRATION.md` mục 0.6) - sau bước 5 URL cũ không còn chuyển hướng.
- Đổi địa chỉ đang dùng sang tên mới: README, `docs/SYNC.md`, `AGENTS.md`, `$id` schema token, mẫu issue, PACKAGING, KNOWLEDGE_BASE.
- Mục 0.7: token Cloudflare cần thêm Zone WAF Edit, Transform Rules Edit (header bảo mật, rule chặn dò quét); Bot Fight Mode
  gói Free phải bật kèm `enable_js`.

## 10.6.1 - 30/11/2026

- `docs/PLAN.md` TM4/TM8: ghi tiến độ - repo `tsumind-infra` dựng xong (IaC zone `tsumind.com`, chuyển hướng `tsudev.com`,
  công cụ đổi tên org D-18), bước 1 của quy trình đổi tên org đã làm; IaC chọn JSON + script (ADR-0001 của `tsumind-infra`).
- `docs/TSUMIND_MIGRATION.md` mục 0.7: token Cloudflare thêm quyền tuỳ chọn Bot Management.

---

## 10.6.0 - 30/11/2026

Chủ dự án 30/11/2026: **mọi tên `tsudev` đổi thành `tsumind`, kể cả org `tsudev-org` → `tsumind-org`** (D-18, thay D-17).

- `docs/TSUMIND_MIGRATION.md`: D-18; mục 0.6 MỚI quy trình 6 bước đổi tên org/repo an toàn (giữ tên đích bằng org tạm, đổi tên
  org, cùng ngày đổi repo + mọi URL, bật lại bảo mật, chiếm lại tên cũ bằng org trống để chặn kẻ chiếm tên); mục 0.7 MỚI token
  chủ dự án cấp ở `~/.config/tsumind/` (tệp, khoá, quyền tối thiểu).
- `scripts/sync-standards.sh`: tìm thư mục tarball theo `*-standards-*` (không gãy khi repo đổi tên `tsumind-standards`);
  **đồng bộ cả `check-naming.sh`** (bản trước không chép xuống repo con dù phiếu TM7 dùng nó).
- `AGENTS.md` mục 2 và 4, `docs/PLAN.md` TM8, `templates/env.example` (`TSUMIND_STANDARDS_REF`), `docs/SYNC.md`.
- Mẫu phiếu TM7 bản 3 (B11: repo con không tự đổi tên org/repo, đổi URL GitHub khi điều phối báo); phát lại cho 26 repo.
- Hướng dẫn nâng cấp: `./scripts/sync-standards.sh --ref v10.6.0` hai lượt, rồi `cp .standards/scripts/sync-standards.sh scripts/`.

---

## 10.5.0 - 30/11/2026

Chủ dự án 30/11/2026: đổi tên TsuDEV → TsuMIND trên **mọi repo** (phiếu `20261130-TM7R`), đổi **toàn bộ tên miền** và **định
danh app/gói đã phát hành**, ủy quyền toàn phần cho phiên điều phối. (Gộp bản 10.4.0 chưa phát hành.)

- `docs/TSUMIND_MIGRATION.md` mục 0.4 MỚI: quyết định D-14 (ủy quyền toàn phần), D-15 (`*.tsudev.com` → `*.tsumind.com`, cũ chỉ
  còn 301 vĩnh viễn), D-16 (`com.tsudev.<x>` → `com.tsumind.<x>`, winget `tsumind.<TênChuẩn>`, gói theo slug; khoá ký/updater
  KHÔNG đổi), D-17 (chuyển repo sang `tsumind-org`, giữ `tsudev-org` vĩnh viễn, không đổi tên org). Mục 0.5 MỚI: cách chuyển
  định danh theo từng nền tảng (Android, iOS, Windows, winget, Scoop, Homebrew, APT/RPM, web). D-11 phần định danh bị thay.
- `docs/NAMING_CONVENTION.md`: mục 3.4 cột định danh cũ → mới, mục 9/17 theo D-16. `AGENTS.md` mục 2 theo D-15..D-17.
- `scripts/check-naming.sh`: `NAMING_LEGACY=full` quét mọi dạng tên cũ không phân biệt hoa/thường; luôn bỏ qua `.standards/`
  (trước đây repo con bị báo nhầm từ chính tài liệu quy ước); `allowlist-legacy.txt` nhận dòng có hoặc không có `^`; sửa lỗi
  dừng không in tổng khi có trên 50 dòng (SIGPIPE + `pipefail`).
- `docs/templates/TM7_PHIEU_REPO.md` MỚI (bản 2): bước B0-B13 gồm định danh app, tên miền một chỗ cấu hình, updater cầu nối,
  chuyển repo; danh sách không đổi; làm ngay/chờ; nghiệm thu.
- `logs/TM7_TRACKER.md` MỚI: 26 repo nhận phiếu TM7 bản 2; repo `tsudev` nhận thêm phiếu `TM56` (TM5/TM6/TM10 phần web).
  Dự án riêng/khách hàng không đổi; TsuGameLabs đổi phần TsuDEV.
- `docs/PLAN.md`: D-11..D-17, TM4 chặn ở [OWNER] cấp token Cloudflare mới, TM7/TM8 cập nhật.
- Hướng dẫn nâng cấp: `./scripts/sync-standards.sh --ref v10.5.0`, rồi làm theo phiếu `logs/handover/20261130-TM7_*` của repo.

---

## 10.3.0 - 28/11/2026

Phase TM3: hồ sơ pháp lý hệ sinh thái TsuMIND.

- `docs/LEGAL_COMPLIANCE.md` v1.0.0 MỚI: bảng văn bản hiện hành (ngày tra 28/11/2026, mức tin cậy A/B/C), cơ quan sau sáp nhập,
  nghĩa vụ theo Luật 91/2025/QH15 + NĐ 356/2025 (thay NĐ 13/2023), Luật TMĐT 122/2025 + NĐ 248/2026 (thay NĐ 52/2013, 85/2021),
  Luật ANM 116/2025; áp dụng cho chủ sở hữu **cá nhân** có gói Pro; việc [OWNER]; sai lệch của tệp đầu vào đã chỉnh (hạn phản hồi
  yêu cầu 2 ngày làm việc chứ không phải 72 giờ; trẻ em từ đủ 7 tuổi; UBND cấp tỉnh xác nhận thông báo TMĐT; 20 ngày làm việc
  khi đổi tên miền; hạn 24/3/6 giờ của Luật ANM).
- `templates/legal/` MỚI: 11 tệp (chân trang, thông tin chủ sở hữu, chính sách DLCN, điều khoản, an toàn thông tin, cookie, hồ sơ
  đánh giá tác động Mẫu 10/09/02a/02b, thông báo TMĐT, quy trình DSR, thông báo chuyển đổi thương hiệu).
- Sửa dẫn NĐ 13/2023 (đã hết hiệu lực) ở `SECURITY_BASELINE.md`, `AUTH_AND_ACCOUNT.md`, `EMAIL.md`.
- **Mục "cần xác minh"** (đọc được toàn văn qua trang thứ cấp; bản chính thức `vbpl.vn` và PDF Công báo chưa trích máy được): NĐ 330/2026
  (số hiệu, nguồn mâu thuẫn), NĐ 147/2024, nghị định hướng dẫn Luật ANM, nội dung từng khoản NĐ 248 Điều 4-16 và Luật ANM Điều 7.
- Không phải tư vấn pháp lý; chủ dự án ký, nộp, khai MST.
- Hướng dẫn nâng cấp: `sync-standards.sh --ref v10.3.0`; repo `tsudev` nhận phiếu `20261128-TM3b`.

---

## 10.2.0 - 28/11/2026

Chuẩn hoá lại bộ nhận diện TsuMIND từ **5 hình chủ dự án chốt** (thay bộ zip `v10.1.0`: biểu tượng, logo ngang, icon
ứng dụng bị xén mất nửa dưới con cú).

- `assets/brand/tsumind/` kiến trúc **ba tầng nguồn**: `source/original/` (5 hình gốc, bất biến), `source/master/` (PNG
  RGBA nền trong suốt), `source/text/` (SVG chữ). `tools/make_masters.py` MỚI: phóng x4 Real-ESRGAN (trọng số chính
  thức, kiểm SHA-256, `weights_only`), tách nền khử pha trộn giữ quầng sáng, logo ngang ghép từ cú master + chữ,
  squircle khớp siêu elip khử răng cưa 1024px; phụ thuộc ghim ở `tools/requirements.txt`. `MANIFEST.json` băm cả
  `tools/`.
- `build.mjs` viết lại: 122 tệp - logo/biểu tượng/logo ngang/dải chữ AVIF + WebP + PNG; logo ngang và dải chữ **bản nền
  sáng** (`-light`, chữ Midnight Navy); favicon `.ico` + PNG + `head-snippet.html`; iOS/cửa hàng nền liền; **macOS
  `.icns`** (lưới Apple 824/1024); Windows `.ico` 7 cỡ; **Linux hicolor**; Android adaptive + **themed monochrome**;
  ảnh chia sẻ AVIF/WebP/PNG; `--check` bắt thêm tệp rỗng.
- **Bảo mật:** `sharp` 0.34.5 → **0.35.5** (libvips 8.18.7), vá 3 cảnh báo Dependabot mức cao (librsvg CVE-2026-96889,
  libheif GHSA-g89c-p67h-r497 / GHSA-2jg2-4ch7-h545, libvips CVE-2026-33327/33328/35590/35591); `npm audit` 0 lỗ hổng.
  PNG sinh lại giống hệt từng điểm ảnh; bộ mã hoá AVIF mới chấm `quality` khác nên nâng 70 → 88 (92 cho cạnh ≤ 128px)
  để không tệp nào kém độ trung thực bản cũ (PSNR TB 42,2 → 44,4 dB).
- `BRAND_ASSETS.md` **v4.5.0** mục 16 viết lại (16.1 ba tầng nguồn + quy trình đổi hình, 16.2 bảng dùng + mẫu
  `<picture>`); `BRAND_GUIDELINES.md` **v1.1.0** (tên tệp, tỷ lệ, icon đa nền tảng); `ECOSYSTEM_IDENTITY.md` mục 4.4
  dùng `240w` / `-light-240w`; token `tsumind.json` trỏ hình gốc mới.

**Hướng dẫn nâng cấp:** `./scripts/sync-standards.sh --ref v10.2.0`. Tên tệp `dist/` đổi (cỡ mới, thêm `-light`); repo
con chưa dùng bộ TsuMIND nên không phải sửa gì - áp dụng ở Phase TM6/TM7.

---

## 10.1.0 - 28/11/2026

Phase TM2 (`docs/PLAN.md`): bộ logo chính thức + sổ tay thương hiệu TsuMIND + quy chuẩn bố cục chung.

- `assets/brand/tsumind/`: thay bộ thử TM1 bằng **bộ logo chính thức chủ dự án giao 27/11/2026** (logo chính, biểu
  tượng thu gọn, dải chữ, logo ngang, icon ứng dụng, nền trong suốt). `build.mjs` viết lại: chỉ thu nhỏ, AVIF/WebP/PNG,
  favicon + PWA + maskable từ icon ứng dụng, Android adaptive, og-image 1200x630 có tuyên ngôn, `MANIFEST.json` băm cả
  nguồn; gỡ `svg/` và `dist/emblem|mark|app|svg/`.
- `docs/BRAND_GUIDELINES.md` **v1.0.0** MỚI: sổ tay nhận diện (ý nghĩa, biến thể, vùng an toàn, cỡ tối thiểu, hệ màu +
  bảng WCAG đo được, phông Exo 2/Inter/JetBrains Mono, giọng văn, điều cấm, bảo hộ, đa nền tảng). Chủ dự án chốt:
  văn bản giữ `TsuMIND` (dải chữ in hoa của logo là đồ hoạ).
- `tokens/products/tsumind.json` MỚI (`data-product="tsumind"`, hue 249 Electric Blue, font tiêu đề Exo 2); trường
  schema `supersededBy` (cặp cũ/kế nhiệm miễn kiểm cách sắc độ, trùng hoạ tiết); `tsudev.json` giữ nguyên bảng màu,
  `supersededBy: tsumind`, gỡ ở Phase TM6. `fontDisplay` thêm `Exo 2`. Tên hiển thị viết liền: `TsuContact`,
  `TsuSwico`, `TsuTramon`, `TsuCwico`.
- `DESIGN_SYSTEM.md` **v4.3.0** mục 3.1: khung bố cục chung (header, nội dung, chân trang, nút), overlay một lớp, thang
  `z-index` chỉ từ token, không chồng lấn. `ECOSYSTEM_IDENTITY.md` **v4.2.0** mục 4.4: khối "Thuộc hệ sinh thái TsuMIND".
- `BRAND_ASSETS.md` **v4.4.0** mục 16; `AGENTS.md`, `00-INDEX.md` thêm lối vào sổ tay.

**Hướng dẫn nâng cấp:** `./scripts/sync-standards.sh --ref v10.1.0`. Repo con không phải đổi gì ngay; logo/khối
TsuMIND chỉ áp khi nhận phiếu `TM6`/`TM7`. Repo `tsudev` tiếp tục đọc `products/tsudev.json` (không đổi giá trị).

---

## 10.0.0 - 27/11/2026

Chủ dự án 27/11/2026: hệ sinh thái đổi tên **TsuDEV → TsuMIND**, tên miền chính `tsumind.com` (đã đăng ký tại Cloudflare).
Chuyển đổi làm NGAY theo Phase vì mọi sản phẩm hiện chỉ do chủ dự án dùng (D-08).

- `docs/NAMING_CONVENTION.md` **v1.1.0** MỚI (bắt buộc): tên chuẩn `TsuMIND`, ma trận dạng viết theo ngữ cảnh (hiển thị,
  slug, PascalCase `TsuMind`, env `TSUMIND_`, reverse-DNS `com.tsumind.*`), biến thể cấm, danh mục mọi sản phẩm (mục 3.4,
  sản phẩm có `Tsu` viết liền: `TsuCwico`), ngoại lệ `TMNC-EXCEPTION`, checklist PR.
- `docs/TSUMIND_MIGRATION.md` **v1.1** MỚI: đặc tả chuyển đổi (R-01..R-12, cổng phê duyệt G1-G10, Phần A cấu hình
  `tsumind.com` 0 đồng, P0-P11) + mục 0.3 quyết định D-08..D-12 và đối chiếu hạ tầng thật.
- `docs/PLAN.md` MỚI: Phase TM1-TM11. TM1 xong trong bản này.
- `scripts/check-naming.sh` MỚI: quét biến thể tên cấm; cảnh báo mặc định, `NAMING_STRICT=1` chặn, `NAMING_LEGACY=1`
  quét thêm tên cũ (miễn qua `allowlist-legacy.txt`).
- `assets/brand/tsumind/` MỚI: bộ logo TsuMIND một nguồn + `build.mjs` (tách nền giả và watermark, AVIF/WebP/PNG,
  favicon 7 lớp + SVG, PWA + maskable, icon app, og-image, avatar) + `MANIFEST.json`; CI chạy `build.mjs --check`.
- `BRAND_ASSETS.md` **v4.3.0** mục 16; `AGENTS.md` **v4.2.0**; `00-INDEX.md`.

**Vì sao MAJOR:** đổi tên thương hiệu mẹ và đặt quy ước đặt tên bắt buộc cho mọi tên mới.

**Hướng dẫn nâng cấp:** `./scripts/sync-standards.sh --ref v10.0.0`. Repo con CHƯA phải đổi gì ngay: chạy thử
`.standards/scripts/check-naming.sh` (chỉ cảnh báo), mọi tên MỚI theo `NAMING_CONVENTION.md`; việc rebrand đến qua
phiếu `TM7`. KHÔNG đổi định danh đã phát hành, KHÔNG thay logo tsudev trước khi chủ dự án duyệt bộ TsuMIND (TM2).

---

## 9.1.0 - 27/11/2026

Chủ dự án 27/11/2026: máy dùng nhiều tài khoản Claude (mỗi tài khoản một hạn mức) nên có lệnh `cc` chuyển tài khoản
tức thì bằng profile `CLAUDE_CONFIG_DIR`, thay cho `/logout` + `/login` + dán mã.

- `AGENT_PROTOCOL.md` **v2.5.0**: mục 4.4 MỚI "Nhiều tài khoản Claude trên một máy: lệnh `cc`" (mục đích, cơ chế dùng chung
  hook/quy ước qua symlink, token + lịch sử riêng từng tài khoản; agent không tự đổi/xoay tài khoản, không đụng
  `~/.claude-*`, chốt tiến độ vào tệp vì phiên có thể bị cắt ngang khi hết hạn mức).
  Có thêm `cc ls` hiện hạn mức 5 giờ/tuần và gói/gia hạn từ `rate_limits` của status line (không dùng token).
- `AGENTS.md` **v4.1.0**: thêm một đoạn tóm tắt ở mục 2.

**Hướng dẫn nâng cấp** (MINOR, không bắt buộc sửa repo con): chạy `./scripts/sync-standards.sh --ref v9.1.0`.
Không có thay đổi mã hay cổng kiểm.

---

## 9.0.0 - 27/11/2026

Chủ dự án 27/11/2026: mọi sản phẩm TsuDEV chỉ đăng nhập qua một cổng của `tsudev.com`; app cài đặt không có cơ chế
nhập tài khoản trực tiếp.

- `AUTH_AND_ACCOUNT.md` **v5.0.0**: mục 2.1 MỚI "Một cổng đăng nhập duy nhất" (website sản phẩm không trang đăng nhập;
  app/CLI không ô nhập, không nút/SDK nhà cung cấp, không WebView; phiên về app qua trình duyệt hệ thống + PKCE hoặc
  device code; xoá tài khoản trong app; agent tự kiểm, tự sửa). Bỏ quyền tạm dùng xác thực cục bộ. Mục 3, 4, 13, 14.4,
  16, 17 sửa theo.
- `CONTROL_PLANE.md` **v2.0.0**, `CROSS_DEVICE_LOGIN.md` **v1.2.0** (mã khớp chỉ gõ trên trang cổng),
  `AGENT_PROTOCOL.md` **v2.4.0**, `AGENTS.md` **v4.0.0**.
- MỚI `scripts/check-central-login.sh` (+ test) - cổng kiểm repo con gọi ở chế độ cảnh báo;
  `docs/templates/RA_SOAT_DANG_NHAP.md`.

**Hướng dẫn nâng cấp** (MAJOR, repo sản phẩm):

1. Chạy `./scripts/sync-standards.sh --ref v9.0.0`, rồi chạy lại một lần nữa (lượt đầu dùng script cũ nên chưa chép
   `check-central-login.sh` vào `.standards/scripts/`).
2. Chạy `.standards/scripts/check-central-login.sh`, lập phiếu từ `.standards/docs/templates/RA_SOAT_DANG_NHAP.md`.
3. Đăng ký `client_id` OIDC + `redirect_uri` với tsudev.com nếu chưa có; thay màn đăng nhập bằng hai nút mục 2.1; gỡ
   SDK nhà cung cấp, trang đăng nhập, bảng mật khẩu (di trú tài khoản trước).
4. Ngoại lệ hợp lệ (khoá cục bộ, thông tin đăng nhập LAN...) khai vào `.central-login-allow` kèm lý do.
5. Chạy `check-central-login.sh --strict` và đưa vào CI của repo.

---

## 8.3.0 - 26/11/2026

Chủ dự án 26/11/2026: mọi tệp/thư mục chứa bí mật phải được bảo vệ tuyệt đối khi lưu trữ; phát hiện nguy cơ lộ thì báo
ngay để xoay; kiến trúc bảo mật là ràng buộc của mọi task/phase.

- `SECURITY_BASELINE.md` **v3.3.0**: mục 12.2 MỚI "Bảo vệ bí mật lúc lưu trữ" (quyền 600/700, không bản rõ trên ổ
  Windows/đám mây, `KEY=VALUE`, sao lưu mã hoá `age`, token tối thiểu quyền + có hạn, OIDC cho CI); 12.3 MỚI "Phát hiện -
  báo - xoay" (báo ngay + phiếu `XK`, hook nhắc mọi phiên, agent chỉ tự xoay khi được ủy quyền rõ, không bao giờ tự xoay
  khoá ký phát hành); 12.4 MỚI "Kiến trúc bảo mật là ràng buộc của mọi task/phase" (thay đổi làm yếu bảo mật -> ADR +
  chủ dự án duyệt).
- `docs/templates/XOAY_KHOA.md` MỚI: mẫu phiếu xoay khoá.
- `scripts/agent-hooks/`: `noleak-guard.py` tự `chmod 600` tệp bí mật vừa ghi; `phase-context.py` rà bảo mật repo khi mở
  phiên + nhắc phiếu `*-XK*` còn MỞ; `noleaklib.py` nhận diện thêm `*.env`, `.envrc`, `*.jwk`, `~/.config/tsudev/`,
  `secrets-local/`, bỏ qua khoá công khai và tệp build Flutter; `noleak-inspect.py --to-env` không thêm dòng chú thích,
  chỉ đặt nháy khi cần. Kiểm thử 52 ca.
- `AGENTS.md` **v3.5.0** mục 4: quy tắc cứng bí mật lúc lưu trữ + xoay khoá.

**Hướng dẫn nâng cấp** (MINOR): cài lại hook (`scripts/agent-hooks/README.md`); chuyển bản rõ bí mật khỏi ổ Windows/đám
mây; tạo phiếu `XK` cho bí mật từng lộ.

---

## 8.2.1 - 26/11/2026

- `SECURITY_BASELINE.md` **v3.2.1** mục 12.1-4a: khi chủ dự án ủy quyền rõ, agent đổi tệp token thô sang `KEY=VALUE`
  bằng `noleak-inspect.py --to-env` sau khi đã sửa mọi nơi đọc tệp.
- `scripts/agent-hooks/`: `noleak-inspect.py --to-env` (ghi nguyên tử, quyền 600, đặt giá trị trong nháy đơn, nạp lại
  bằng bash so sha256, không in giá trị); sửa lỗi in khoá tệp JSON; `noleaklib.py` nhận diện khoá bọc base64
  (`*.keystore.b64`, `*.pem.base64`). Kiểm thử thêm 6 ca.

---

## 8.2.0 - 26/11/2026

Chủ dự án 26/11/2026: khắc phục triệt để việc agent làm lộ token/secret trong lúc làm việc (ví dụ `cut -d= -f1` trên
tệp chỉ chứa token thô in nguyên token) - quy tắc **Zero Secret Exposure** áp cho mọi phiên, subagent, `claude -p`, và
**thi hành bằng hook**, không chỉ bằng chữ.

- `SECURITY_BASELINE.md` **v3.2.0**: mục 12.1 MỚI "Zero Secret Exposure - HARD STOP": cấm xuất giá trị bí mật ở mọi
  đầu ra; cấm lệnh đọc/xử lý chuỗi trên tệp/biến bí mật (cả ngoài dự án); chỉ xem tên khoá + siêu dữ liệu; bảng 4 tình
  huống bắt buộc dừng và báo chủ dự án (a: tệp bí mật không theo `KEY=VALUE`; b: output lộ chuỗi giống bí mật; c: bí
  mật đã vào git/log; d: task cần xem giá trị); máy phát triển `MUST` cài bộ hook.
- `scripts/agent-hooks/` MỚI (bản gốc): `noleak-guard.py` (PreToolUse chặn + PostToolUse phát hiện), `noleak-inspect.py`,
  `noleaklib.py`, `phase-context.py`, `statusline.py` (của v8.1.0), kiểm thử `test-noleak-guard.py` (42 ca, dữ liệu giả),
  `README.md` cách cài.
- `AGENTS.md` **v3.4.0** mục 4: thêm quy tắc cứng Zero Secret Exposure.

**Hướng dẫn nâng cấp** (MINOR - siết quy tắc agent, không đổi API sản phẩm): máy phát triển cài hook theo
`scripts/agent-hooks/README.md`; chuyển mọi tệp bí mật tự tạo sang `KEY=VALUE`, quyền `600`.

---

## 8.1.0 - 26/11/2026

Chủ dự án 26/11/2026: chuẩn hoá cách mọi phiên agent trên máy phát triển **chọn mô hình, chia Phase và giữ ngữ cảnh
gọn** để chạy nhiều dự án song song với chi phí thấp nhất mà không hạ chất lượng (cấu hình máy: `opusplan`, tự nén ở
300K, hook `SessionStart` nạp lại Phase đang mở, status line `ctx %`).

- `AGENT_PROTOCOL.md` **v2.3.0**: mục 4.1 MỚI "Chọn mô hình theo độ khó" (Sonnet thực thi; lên Opus cho kiến trúc,
  PLAN, lỗi chưa rõ nguyên nhân, xung đột/race, bảo mật, dữ liệu production, rà soát phát hành - qua `EnterPlanMode`
  hoặc subagent `model: "opus"`; `MUST NOT` hạ mô hình để tiết kiệm). Mục 4.2 MỚI "Chu trình Phase" (một ngữ cảnh một
  Phase; xong thì `[x]` -> STATE -> commit -> dừng chờ `/clear`). Mục 4.3 MỚI "Quản lý ngữ cảnh" (ngưỡng 300K,
  vàng 70%/đỏ 90%, `/compact` có chỉ dẫn, `CLAUDE.md`/`AGENTS.md` dưới 200 dòng, `.claude/rules` có `paths:`; tiết kiệm chỉ cắt lãng phí, `MUST NOT` cắt phạm vi/nghiệm thu/test/bảo mật).
- `docs/templates/PLAN.md` MỚI: mẫu kế hoạch Phase + checklist + nghiệm thu + mô hình.
- `AGENTS.md` **v3.3.0** mục 2: thêm gạch đầu dòng trỏ mục 4.1-4.3.

**Hướng dẫn nâng cấp** (MINOR - bổ sung, không phá vỡ): đồng bộ `.standards/`; kế hoạch mới viết theo
`templates/PLAN.md`; kế hoạch cũ dạng bảng/emoji chuyển dần khi sửa. Repo có `CLAUDE.md`/`AGENTS.md` trên 200 dòng lập
việc thu gọn theo mục 4.3.

---

## 8.0.0 - 26/11/2026

Chủ dự án 26/11/2026 (phiếu `20261126-LG4`, thay `20261126-LG3`): mục tiêu và định hướng của mọi sản phẩm TsuDEV là
**không quảng cáo, không thông báo làm phiền** - bỏ hẳn cơ chế tự hiện modal/thông báo nhắc đăng nhập để người dùng dùng
sản phẩm êm nhất có thể.

- `AUTH_AND_ACCOUNT.md` **v4.0.0**: mục 14.4 viết lại thành "Lối đăng nhập chủ động - không nhắc tự động": cấm N1-N6
  (modal/bottom sheet/màn chen ngang, toast/biểu ngữ, thông báo hệ điều hành/email/huy hiệu số, chấm đỏ thu hút, dòng gợi
  ý CLI, Google One Tap/Credential Manager tự hiện/`prompt=none` dò ngầm) cho mọi lối vào (TsuDEV, Google, GitHub,
  Apple, nhà cung cấp mục 3.0); bỏ R1-R6, nhịp 24 giờ/3 ngày/7 ngày, "Không nhắc 30 ngày", dòng gợi ý CLI 14.4.6; giữ lối
  vào cố định thụ động ở Cài đặt › Tài khoản + đăng nhập theo ngữ cảnh chỉ khi người dùng bấm; xoá khoá cục bộ
  `tsu.signin_reminder.*`; ca kiểm thử 17 và checklist đổi theo.
- `PRODUCT_POLICY.md` **v3.0.0**: mục 3.8 MỚI "Không thông báo làm phiền" - cấm tự hiện lời mời đăng nhập, Pro, Ủng hộ,
  đánh giá app (kể cả In-App Review API), hộp thoại "tính năng mới", mời theo dõi/khảo sát; không xin quyền thông báo lúc
  mở đầu. Ngoại lệ có chủ đích: modal khoá cập nhật/bản không chính thức (`APP_INTEGRITY.md`), trạng thái `suspended`
  trong mục Tài khoản, nhắc gia hạn/hết kỳ Pro mục 7.6. Mục 7.7 bỏ câu "MUST nhắc bằng modal".
- `AGENTS.md` mục 7.2: quy tắc nhắc đăng nhập đổi thành "không quảng cáo, không thông báo làm phiền".

**Hướng dẫn nâng cấp** (MAJOR - siết thành `MUST NOT`):

1. Flutter: KHÔNG gọi `TsuSignInReminder.maybeShow`; nâng `tsudev_ui` lên bản có `TsuAccountTile`/`TsuSignInSheet` khi
   phát hành (phiếu LG4 mục 1), gọi `removeLegacyLocalKeys` lúc khởi động để xoá `tsu.signin_reminder.*`.
2. Web: gỡ mọi `<tsu-signin-reminder>` đã gắn; dùng mục Tài khoản/ảnh đại diện thụ động.
3. Desktop/CLI: không dựng hộp thoại nhắc; CLI bỏ dòng gợi ý đăng nhập.
4. Rà mọi lời mời Pro/Ủng hộ/đánh giá app tự hiện ⇒ gỡ (mục 3.8); thêm ca kiểm thử 17 mới.

Chưa repo app nào gắn modal LG3 (26/11/2026) nên đa số repo chỉ cần đồng bộ `.standards` và không gắn thêm.

---

## 7.2.0 - 26/11/2026

Chủ dự án 26/11/2026: xây trạm điều hành tập trung cho mọi website/dữ liệu/tài nguyên của hệ sinh thái và cổng đăng
nhập/xác thực tập trung có tên miền con riêng, học kiến trúc đã chạy thật ở hệ `ubnd` (SSO `id.`, Cloudflare Access
trước trang quản trị + lớp kiểm JWT thứ hai, khoá origin bằng chữ ký biên, cảnh báo an ninh).

- `CONTROL_PLANE.md` v1.0.0 MỚI: ba vùng (`tsudev.com` công khai chỉ đọc, `id.tsudev.com` xác thực, `console.tsudev.com`
  điều hành); issuer OIDC và rpId passkey KHÔNG đổi; bảy lớp khoá của `console.` (Access, kiểm JWT Access, đăng nhập 2FA,
  vai trò từ DB, khẳng định danh tính `aud=console`, step-up cho thao tác nguy hiểm, nhật ký chuỗi băm); hợp đồng cho
  website sản phẩm (không trang quản trị riêng, `site.json`, lệnh điều hành ký + chống phát lại); khoá origin
  `X-Tsu-Edge`; cảnh báo; chuyển dần `ghi` → `chan` theo số đo; checklist. Cài đặt tham chiếu: tsudev ADR-0005.
- `ECOSYSTEM_IDENTITY.md` v4.1.0: ba vai của tsudev.com ánh xạ vào ba vùng tên miền.

**Hướng dẫn nâng cấp** (MINOR - không phá vỡ): repo website sản phẩm có trang quản trị riêng ⇒ mở phiếu chuyển sang
`console.` khi tsudev hoàn thành phase CP6 (sổ website + kênh lệnh ký); trước đó chỉ cần không thêm trang quản trị mới.

---

## 7.1.1 - 26/11/2026

- `LOCAL_SYNC.md` v1.0.2: so mã số có **cam kết nonce** (bên được gọi gửi SHA-256(`tsulink-sas-commit|` ‖ nonce) trước
  khi thấy nonce bên kia) - không có bước này kẻ đứng giữa thử được ~10⁶ nonce cho hai mã trùng. Công thức mã không đổi.
  Cài đặt tham chiếu: `tsudev-org/tsulink` 0.4.0, ADR-0003.

---

## 7.1.0 - 26/11/2026

Chủ dự án 26/11/2026: mọi sản phẩm TsuDEV nhắc người dùng đăng nhập (tài khoản TsuDEV hoặc Google/GitHub/Apple) khi
thiết bị có internet mà chưa đăng nhập, để khôi phục tài khoản/quyền lợi, báo cáo sự cố gắn tài khoản và để máy chủ đánh
giá trạng thái tài khoản (vi phạm điều khoản ⇒ `suspended`). Phiếu `20261126-LG3`.

- `AUTH_AND_ACCOUNT.md` v3.5.0: mục 14.4 MỚI - điều kiện hiện R1-R6 (internet theo tín hiệu hệ điều hành, không thăm dò
  mạng; không ở Chế độ ngoại tuyến hoàn toàn; điểm dừng tự nhiên; ≥ 30 giây sau khi sẵn sàng; không chồng modal khoá),
  nhịp 1 lần/phiên → 24 giờ → 3 ngày → 7 ngày + "Không nhắc trong 30 ngày" (lưu cục bộ, không gửi đi), modal nguyên văn
  vi/en, cấm mẫu giao diện lừa dối, trợ năng; luồng đăng nhập qua trình duyệt hệ thống + PKCE (không WebView, không ô mật
  khẩu trong modal); trạng thái tài khoản do máy chủ quyết; CLI một dòng gợi ý; ca kiểm thử 17 + checklist.
- `PRODUCT_POLICY.md` v2.1.0: mục 7.7 dẫn tới cơ chế nhắc; `/privacy` có neo `#dang-nhap`.

---

## 7.0.1 - 25/11/2026

- `LOCAL_SYNC.md` v1.0.1: sửa công thức mã so 6 chữ số - bản 1.0.0 ghi "20 bit đầu" (cho tới 1 048 575 = 7 chữ số) và
  thứ tự nonce mơ hồ. Nay: (4 byte đầu SHA-256, big-endian) mod 1 000 000, nonce xếp theo vân tay; vector ở
  `tsudev-org/tsulink` `conformance/sas-vector-1.txt` (tính độc lập bằng Python, khớp Rust).

---

## 7.0.0 - 25/11/2026

**Thay đổi phá vỡ.** Chủ dự án 25/11/2026: (1) dữ liệu người dùng KHÔNG lên internet hay tài khoản bên thứ ba - đồng bộ
chỉ trực tiếp giữa thiết bị qua Wi-Fi nội bộ/Bluetooth/mã QR; bỏ quyền lợi Pro Q3 "đồng bộ + sao lưu đám mây" và TsuDEV
Sync; (2) nguyên tắc vàng: có bản mới ⇒ bản cũ bị khoá ngay bằng modal (chỉ còn Cập nhật + Xuất dữ liệu); app bị sửa
không kết nối được hệ thống; (3) dự án PRIVATE làm rối mã mạnh, không hỏng tính năng, an toàn với antivirus; (4) đăng
nhập bên thứ ba chỉ để định danh, ghi nhận đóng góp/sản phẩm đã dùng, chống lạm dụng. Phiếu `20261125-SYN1`, `20261125-INT1`.

- `docs/APP_INTEGRITY.md` v1.0.0 (MỚI): luật I1-I7 (máy chủ tự quyết, cổng phiên bản, chứng thực, cập nhật đã ký, không
  gửi dữ liệu, dữ liệu là của người dùng, không né antivirus); bản kê phiên bản có chữ ký Ed25519 + chốt chặn theo kênh +
  `426`; modal khoá và modal "không chính thức" nguyên văn vi/en; Android Key Attestation (mọi kênh) + Play Integrity
  (Play) + App Attest (iOS sau H1) gắn với khoá DPoP; bảng làm rối mã/gia cố theo công nghệ, danh sách cấm, cổng kiểm
  bản PRIVATE (test trên bản đã làm rối, Defender/ClamAV cục bộ, VirusTotal chỉ tra hash).
- `docs/LOCAL_SYNC.md` v1.0.0 (MỚI): Tsu Link trên nền giao thức Lotus v2 - L1-L7 (không internet, ghép đôi bắt buộc,
  mTLS 1.3 ghim vân tay, chỉ nghe khi mở màn, cùng phiên bản, miễn phí, thư viện chung); ghép đôi QR 120 giây / so 6 chữ
  số / BLE; CRDT (Automerge, HLC); iOS PWA qua WebRTC host-only (thử nghiệm); sao lưu `.tsubak` dùng lại bộ mật mã cũ;
  thư viện `tsudev-org/tsulink`.
- `PRODUCT_POLICY.md` v2.0.0: mục 7 viết lại (N2 không gửi dữ liệu cho mọi gói; N3 Tsu Link); Q3 bỏ khỏi 3.7.1; 7.3
  "nhiều thiết bị" bỏ; 7.4 DPoP thành `MUST`, bỏ hợp đồng TsuDEV Sync; **điều khoản 7.5 và nhắc 7.6 đổi nguyên văn**;
  7.7 MỚI mục đích đăng nhập + bảng dữ liệu/hạn lưu theo Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15; checklist mục 8.
- `AUTH_AND_ACCOUNT.md` v3.4.0 (hạng B/C không gửi dữ liệu, mã cài đặt cho 7.7, chế độ ngoại tuyến + cổng phiên bản);
  `DISTRIBUTION_TRUST.md` v1.4.0 (làm rối chỉ PRIVATE theo APP_INTEGRITY, packer vẫn cấm); `FREE_TIER_STACK.md` v2.2.0
  mục 3.1; `SECURITY_BASELINE.md` v3.1.0 trỏ hai tài liệu mới; `00-INDEX.md`, `AGENTS.md`.

### Hướng dẫn nâng cấp

Mọi repo: đọc `APP_INTEGRITY.md` + `LOCAL_SYNC.md`, làm phiếu `20261125-INT1` và `20261125-SYN1` (bản sao ở
`logs/handover/`). Repo có đồng bộ đám mây (qulythuchi, sound-db): gỡ ở bản kế tiếp. Màn mua/nhắc gia hạn: đổi nguyên văn
7.5/7.6 (Flutter: `tsudev_ui` bản kế tiếp). tsudev.com: `/pro`, `/terms`, `/chinh-sach-thanh-toan`, `/privacy` theo mục 7.

---

## 6.6.0 - 25/11/2026

Chủ dự án duyệt 25/11/2026 câu định vị mới cho màn mua Pro (có dự án PRIVATE - mục 3.7.7).

- `PRODUCT_POLICY.md` v1.4.1 mục 3.7.3: vi "Ứng dụng TsuDEV miễn phí; dự án gắn nhãn OPEN công khai mã nguồn trên GitHub.
  TsuDEV Pro không bắt buộc: …"; en "TsuDEV apps are free; projects labelled OPEN publish their source code on GitHub.
  TsuDEV Pro is optional: …" (phần sau dấu hai chấm không đổi).

### Hướng dẫn nâng cấp

Nơi hiển thị câu định vị (tsudev.com `/pro`, `tsudev_ui` `ProPurchaseSheet`, màn mua tự viết): đổi sang nguyên văn mới.
Flutter: nâng `tsudev_ui` lên v0.7.1.

---

## 6.5.0 - 25/11/2026

Chủ dự án 25/11/2026: tsudev.com gắn nhãn **OPEN** cho dự án có repo GitHub công khai, **PRIVATE** cho repo riêng tư;
dự án private chỉ hiển thị để giới thiệu, không đính kèm mã nguồn, không nút tới repo GitHub. Phiếu `20261125-ECO2`.

- `PRODUCT_POLICY.md` v1.4.0 mục **3.7.7**: bảng OPEN/PRIVATE, nguồn sự thật = `visibility` của GitHub lúc build (không
  khai tay, test chặn lệch), chữ nhãn ≥ 4.5:1 trên mọi điểm của nền chuyển sắc/kính, tắt hiệu ứng theo
  `prefers-reduced-transparency/motion`, `prefers-contrast: more`; câu "miễn phí, mã nguồn mở" chỉ cho dự án OPEN.

### Hướng dẫn nâng cấp

Website/app có trang giới thiệu dự án: đối chiếu nhãn với `visibility` thật; dự án private bỏ mọi liên kết repo.

---

## 6.4.0 - 25/11/2026

Chủ dự án 25/11/2026 uỷ quyền chọn phương án cho bộ chủ đề Pro (quyền lợi **Q2**, `PRODUCT_POLICY` 3.7.1, phiếu
`20261125-PRO3`). Gỡ chặn `tsudev-ui-flutter` (Q2 cần token từ bộ quy ước, không tự chế).

- `tokens/pro-themes.json` v1.0.0 (MỚI): 5 chủ đề - **Hổ phách** (80), **Chàm đêm** (272), **Rừng thông** (150),
  **Hoa đào** (355), **Than chì** (255, gần đơn sắc). Mỗi chủ đề 18 vai trò × 2 chế độ: nền/viền ngả sắc nhẹ (giữ độ sáng
  OKLCH), 10 vai trò nhấn, `pro-ring-start`/`pro-ring-end` cho khung ảnh đại diện.
- `scripts/gen-pro-themes.mjs` (MỚI): sinh màu bằng thuật toán dò WCAG của `gen-product-palette.mjs` trên nền đã ngả, đo
  lại bằng đúng ngưỡng `check-contrast.mjs`; `--check` trong `check-standards.sh`. `tokens/pro-themes.css` (sinh) nằm trong
  `@media not (prefers-contrast: more)` - tương phản cao luôn thắng.
- `gen-product-palette.mjs`: `palette(H, C, base)` nhận lớp nền tuỳ chọn; `check-contrast.mjs` xuất `auditColors()` +
  bộ ngưỡng (không đổi kết quả với sản phẩm hiện có).
- `DESIGN_SYSTEM.md` v4.2.0 mục **1.3** (chủ đề Pro, quy tắc dùng, biểu tượng app thay thế, cách dùng web/Flutter), mục 7;
  `PRODUCT_POLICY.md` 3.7.1 dòng Q2 trỏ tới bộ chủ đề.

### Hướng dẫn nâng cấp

`tsudev-ui-flutter` / `@tsudev/ui`: thêm `TsuProTheme` + bộ chọn ở Cài đặt → Giao diện theo mục 1.3. App/website: chỉ
dùng qua thư viện chung khi có; web tự viết nạp `pro-themes.css` sau `products.css`. Không bắt buộc làm ngay.

---

## 6.3.0 - 25/11/2026

Chủ dự án 25/11/2026: Apple Developer Program đăng ký **tháng 02/2027**; tới lúc đó mọi project ưu tiên phương án tối ưu
chi phí nhưng app cho hệ Apple (đặc biệt iPhone/iPad) vẫn tải, cài, dùng được bình thường. Phiếu toàn hệ `20261125-AP3`.

- `docs/APPLE_CICD.md` v1.1.0: mục **3.1 giai đoạn chuyển tiếp** - iPhone/iPad dùng **PWA** tự host ("Thêm vào Màn hình
  chính", 0 đồng), Mac dùng PWA hoặc DMG ký ad-hoc; yêu cầu bản web cho mọi app có `ios/`, mục "iPhone / iPad" ở trang
  tải + README, chỉ khai tính năng chạy thật trên Safari, `storage.persist()`, Pro web qua `tsudev.com/pro`; bảng giới hạn
  web trên iOS (LAN/multicast, widget, chạy nền không có; la bàn cần xin quyền). R6 không đổi (vẫn cấm IPA/AltStore).
  Phụ lục A: PWA là kênh chính cho iPhone/iPad trước H1.

### Hướng dẫn nâng cấp

Repo có `ios/`: làm phiếu `20261125-AP3` (bản sao ở `logs/handover/` của repo) cùng lúc với phần repo của AP2. Repo không
có `ios/`: không phải làm gì.

---

## 6.2.0 - 25/11/2026

Chủ dự án yêu cầu 25/11/2026: một quy trình Apple thống nhất cho mọi project (phiếu toàn hệ `20261125-AP2`, kế tiếp
`20261119-AP1`). Hợp nhất ba tài liệu Apple CI/CD bên ngoài, gỡ 23 điểm xung đột với bộ quy ước (AltStore/IPA ngoài cửa
hàng, Bundle ID theo nhóm, tên bí mật khác hệ, `macos-latest`/Xcode beta, `altool`, `.p12` OpenSSL 3 mặc định...).

- `docs/APPLE_CICD.md` v1.0.0 (MỚI): luật cứng, ma trận thiết bị (iPhone 8 = iOS 16.7 ⇒ deployment target 15.0-16.0),
  hiện trạng 5 app iOS, kiến trúc L1 `apple.yml` (không ký) / L2 TestFlight / L3 macOS Developer ID, việc 👤 H1-H9,
  bí mật `APPLE_*` ở **environment `apple`** (chỉ `main` + `v*`), Team ID ghim trong workflow, phiên bản, chuẩn hoá cấu
  hình (PrivacyInfo, khai mã hoá theo từng app, StoreKit cho Pro), trình tự có cổng + Pilot, xử lý lỗi, bảo mật, bảo trì.
- `scripts/apple/setup_apple_signing.sh` (MỚI): OpenSSL + App Store Connect API (JWT ES256 bằng Python) cấp chứng chỉ
  Apple Distribution, `.p12` tương thích macOS, Developer ID qua CSR, đăng ký Bundle ID, đặt environment + bí mật hàng loạt
  bằng `gh`, kiểm, xem build, sao lưu `age`. `scripts/apple/apple-apps.tsv`: registry 5 app.
- `templates/apple/apple-testflight.yml` (tệp gọi) + bản sao `apple-ios-testflight.reusable.yml` của workflow dùng
  chung `tsudev-org/.github` (#6, #7; `179e771`).
- `VERSIONING.md` v3.1.0: `NN = 99` dành cho bản TestFlight liên tục. `DISTRIBUTION_TRUST.md` v1.3.0: cấm `.ipa` ngoài
  App Store/TestFlight, trỏ quy trình. `STORE_SUBMISSION.md` v1.3.0 mục 4.3 trỏ quy trình. `AGENTS.md`, `00-INDEX.md`.

### Hướng dẫn nâng cấp

Repo có `ios/`: làm theo phiếu `20261125-AP2` (bản sao ở `logs/handover/` của repo) - PrivacyInfo, khai mã hoá, `apple.yml`
nếu chưa có, thêm `.github/workflows/apple-testflight.yml` từ `templates/apple/` với `team-id-pin: ''`. Không cần tài
khoản Apple để làm các bước này. Repo không có `ios/`: không phải làm gì.

---

## 6.1.0 - 25/11/2026

Chủ dự án quyết 25/11/2026 (phiếu `20261125-PRO3`): mọi sản phẩm TsuDEV miễn phí, mã nguồn mở để cộng đồng dùng và
đóng góp; **giữ TsuDEV Pro 490.000 ₫/1 năm** nhưng định vị là **gói không bắt buộc để ủng hộ tác giả**.

- `PRODUCT_POLICY.md` v1.3.0, mục mới **3.7**: danh sách quyền lợi đóng Q1 huy hiệu Pro, Q2 giao diện Pro, Q3 đồng bộ
  + sao lưu đám mây; những gì `MUST` miễn phí mãi (tiếp cận, Sáng/Tối, xuất tệp, bảo mật); quy tắc mời mua không thao
  túng; màn mua bắt buộc câu định vị + điều khoản + ô xác nhận (vi/en nguyên văn); gọi Pro là "gói dịch vụ" trong văn
  bản pháp lý, cấm "phi lợi nhuận/non-profit" khi chưa có pháp nhân; chỉ tsudev.com nhận thanh toán web, thông báo Bộ
  Công Thương, logo BCT chỉ trên tên miền được duyệt; dự án tự bán sau này cần hồ sơ riêng; mã kiểm Pro không làm rối.
- Checklist mục 8 thêm một dòng cho 3.7.

### Hướng dẫn nâng cấp

Repo có màn Pro/website sản phẩm: làm theo phiếu `20261125-PRO3` (bản sao ở `logs/handover/` của repo). Không đổi giá,
mã cửa hàng, JWS hay hợp đồng mục 7.4.

---

## 6.0.0 - 25/11/2026

Chủ dự án yêu cầu 25/11/2026 (tsudev phiếu `20261125-UX2`, phiếu toàn hệ `20261125-UI2`): nền Sáng trắng nhìn lâu mỏi
mắt; trang "nhúng" khi Ctrl+F5; câu giới thiệu hệ sinh thái mới; font tiêu đề chuẩn tiếng Việt.

- **MAJOR - bảng Sáng "giấy" xám-xanh** (`design-tokens.json` 4.0.0): `bg-base` `#FAFAFA`→`#EEF1F5`, `bg-surface`
  `#FFFFFF`→`#F8FAFC`, `bg-subtle` `#F4F4F5`→`#E9EDF2`, `bg-hover` `#EBEBED`→`#E6EAF0`, `border` `#E4E4E7`→`#D5DBE3`,
  `border-strong` `#D4D4D8`→`#C3CBD6`, `border-control` `#71717A`→`#64748B`, `text-secondary` `#3F3F46`→`#334155`,
  `text-muted` `#52525B`→`#475569`, `accent` `#0E7490`→`#0D6E89` (giữ ≥ 4.5:1 trên nền hover mới). Bảng Tối không đổi.
  34/34 cặp màu đạt WCAG (`check-contrast.mjs`).
- **Lớp bản sắc**: sinh lại bảng Sáng của 10 sản phẩm theo nền mới (`gen-product-palette.mjs`, màu chính đậm thêm
  vài phần trăm để giữ AA); `tsudev.fontDisplay` `Inter`→`Be Vietnam Pro`; `trafficmonitor` đổi tên **Tsu Tramon**, repo
  `tsudev-org/tsutramon` (giữ `id`). Bố cục `cong` cho phép lưới danh mục ở đầu trang danh bạ.
- `ECOSYSTEM_IDENTITY.md` mục 1: mô tả chuẩn mới "TsuDEV là hệ sinh thái ứng dụng, tiện ích và công cụ số đa nền tảng".
- `DESIGN_SYSTEM.md`: mục 4 nạp font trên web (subset `vietnamese` `MUST`, preload + dự phòng đo thật `SHOULD`); mục
  5 "Màn đầu & thẻ" (không fade-in ở màn đầu `MUST`, không dải màu đầu thẻ, hoạ tiết theo thể loại, chuyển động
  icon tắt dưới reduced-motion).

### Hướng dẫn nâng cấp

1. `sync-standards.sh` lên `v6.0.0`, sinh lại token của repo (vd. `npm run tokens:sync`).
2. Tìm mã màu Sáng cắm cứng: `grep -rniE "#fafafa|#ffffff|#f4f4f5|#ebebed|#e4e4e7|#d4d4d8|#71717a|#3f3f46|#52525b|#0e7490"`
   - `<meta name="theme-color">` / `site.webmanifest` / script chống nháy chế độ Sáng: `#eef1f5`.
   - Ứng dụng desktop/di động đọc token lúc build: build lại; ảnh chụp màn hình cửa hàng chế độ Sáng chụp lại khi tiện.
3. Chạy test tương phản của repo (nếu có) ở cả hai chế độ.
4. Chỗ nào dùng `#FFFFFF` làm "nền thẻ" thì đổi sang `var(--bg-surface)`.

## 5.4.0 - 25/11/2026

Chủ dự án yêu cầu 24/11/2026 (phiếu điều phối `tsudev` `20261123-EM1`): thư gửi tới `contact@tsudev.com` không về hộp
thư, một số địa chỉ công khai bị trả thư.

- **Mới** `docs/EMAIL.md` v1.1.0 (v1.0.0 + DMARC Management đã bật, bộ lọc Gmail mục 6.1): kiến trúc nhận (Cloudflare Email Routing) / gửi (Resend), danh mục 18 địa chỉ chính
  thức đã gửi thử, quy trình thêm/bỏ địa chỉ, giá trị DNS chuẩn (SPF, DKIM, DMARC `p=reject; sp=reject`, MTA-STS,
  TLS-RPT, DNSSEC) chỉ phiên điều phối được sửa, `MUST NOT` trỏ `rua` DMARC vào địa chỉ chuyển tiếp về Gmail (lỗi
  `421 4.7.28`), quy tắc `From`/`Reply-To`, bảng lỗi đã gặp, checklist.
- **Mới** `templates/email/mta-sts-worker/`: Worker phục vụ chính sách MTA-STS (đang chạy ở `mta-sts.tsudev.com`);
  `templates/email/gmail-filters.xml`: bộ lọc Gmail nhập một lần cho hộp thư nhận chuyển tiếp.
- `00-INDEX.md`: thêm lối đọc "thư điện tử"; `SECURITY_BASELINE.md` mục 10.1: địa chỉ trong `SECURITY.md` theo danh mục.

## 5.3.0 - 24/11/2026

- `CROSS_DEVICE_LOGIN.md` v1.1.0 - khớp bản cài đặt tsudev (tsudev#374): kết quả là VÉ một lần đổi thành phiên
  tsudev.com (NextAuth `qr`) rồi OIDC + PKCE như cũ (IdP không tự đúc authorization code); bí mật thiết bị mới ở cookie
  HttpOnly (thay DPoP cho trình duyệt); lưu ở `OidcPayload` (không migration); app native mở URL đã quét trong trình
  duyệt hệ thống; bảng API theo hành động `/api/xd/*`; màn Đ1 ở `/settings/security#qr`.

## 5.2.0 - 24/11/2026

- `BRAND_ASSETS.md` v4.2.0 mục 15.4: logo dùng trên giao diện `MUST` nền trong suốt + SVG, hai bản Tối/Sáng (nét trắng
  đổi sang màu nền gốc ở bản Sáng), bản `adaptive` làm `favicon.svg`; thay quy tắc cũ "nét trắng trên ô tối thì giữ nền".
  Dây chuyền mẫu: `tsudev` `packages/brand/build-vector-marks.js` (tsudev#371). Icon ứng dụng hệ điều hành vẫn là ô nền đặc.

## 5.1.0 - 24/11/2026

Chủ dự án yêu cầu 24/11/2026 (phiếu điều phối `20261124-QR1`): màn đăng nhập thống nhất kiểu Quly Thu Chi + Lark,
đăng nhập chéo thiết bị bằng QR, sửa biểu tượng trắng khó thấy, Rust + ngân sách tốc độ, Clean Codebase.

- **Mới** `docs/CROSS_DEVICE_LOGIN.md` v1.0.0: hai luồng Đẩy/Kéo, mã khớp luôn hiện trên thiết bị đã đăng nhập và gõ
  trên thiết bị mới, mô hình đe doạ T1-T9 (QRLJacking, nhầm tài khoản, đoán mã, phát lại, rò CSDL), chỉ lưu băm,
  DPoP + PKCE, máy trạng thái một chiều, API `/api/xd`, chỉ IdP tsudev.com cài đặt.
- `AUTH_AND_ACCOUNT.md` v3.3.0: mục 3.0 lối vào bổ sung (khoá truy cập/passkey; SSO tổ chức OIDC có điều kiện; Quét để
  đăng nhập), bố cục 13.2 mới (chọn ngôn ngữ, lời chào, "Thêm tuỳ chọn đăng nhập", chế độ khách, dùng chung cho màn
  Ủng hộ), mục 13.4 ô đồng ý Điều khoản không tích sẵn + bảng "Đồng ý và tiếp tục" (Nghị định 13/2023).
- `DESIGN_SYSTEM.md` v4.1.0: ngưỡng 3:1 của biểu tượng đo trên nền thật ở MỌI trạng thái (viên chỉ báo đang chọn).
- `LANGUAGE_SELECTION.md` v2.1.0: mục 5.1 Rust cho mã mới + đường nóng, ngân sách tốc độ web/app/desktop.
- `PROJECT_STRUCTURE.md` v3.1.0: mục 3.1 Clean Codebase + cổng mã chết theo ngôn ngữ.
- `BRAND_ASSETS.md` v4.1.0: liên kết về tsudev.com phải kèm dấu hiệu TsuDEV.

## 5.0.0 - 21/11/2026

Bản MAJOR: **mỗi sản phẩm một bản sắc riêng** trên một lớp nền chung. Chủ dự án giao agent chọn phương án (21/11/2026)
với mục tiêu "mỗi dự án có đặc trưng nổi bật riêng - màu sắc, giao diện, bố cục". Đóng hai việc treo ở STATE: MAJOR
"gỡ `color.warm`, nhận bảng mục 4.2 làm token chuẩn" và TS-8 (chữ "dev" hai màu).

Đo trước khi làm (21/11/2026): 9 trong 11 sản phẩm dùng cùng một màu chính xanh (`#2563EB`/`#66A3F2` hoặc
`#38BDF8`), Lotus Share và TsuFiles dùng chung đúng mã tím `#A970FF`.

- **BREAKING** `tokens/design-tokens.json` v3.0.0 (lớp nền chung):
  - Gỡ khối `color.warm` (ngừng dùng từ v3.4.0); lược đồ chỉ còn `light` + `dark`; CSS không còn `[data-theme="warm"]`.
  - Giá trị chuẩn đổi sang nền **đen tuyền / trắng** của `ECOSYSTEM_IDENTITY.md` mục 4.2 (đã chạy ở tsudev.com từ
    v3.8.0). Mọi giá trị nền, viền, chữ đổi; `on-status` Tối `#0C1930` → `#0A0A0A`; bóng đổ bỏ sắc navy.
  - Thêm vai trò `accent`, `glow`, `icon-info`, `icon-nav` (đã dùng thật ở website, nay vào token chuẩn) và
    `radius-control` (bo góc của nút, tách khỏi `radius-md`); CSS thêm `--font-display`.
- **Mới** lớp bản sắc `tokens/products/<id>.json` (lược đồ `product.schema.json`) cho 11 sản phẩm, sinh ra
  `tokens/products.css` dùng qua `<html data-product="<id>">`. Mỗi tệp khai: màu đo từ logo (ảnh nguồn, ngày đo, lý
  do chọn), `hue`/`chroma` OKLCH, bố cục chữ ký, bộ bo góc, hoạ tiết hero, font tiêu đề. Danh bạ:
  `DESIGN_SYSTEM.md` mục 1.2.
- **Mới** `scripts/gen-product-palette.mjs`: sinh 10 vai trò nhấn cho Sáng + Tối từ `hue`/`chroma`, dò độ sáng tới
  khi đạt WCAG - không chọn mã màu tay. `scripts/color-lib.mjs`: tương phản WCAG, OKLCH, ΔE OKLab dùng chung.
- **Mới** cổng `scripts/check-products.mjs` (chạy trong `check-standards.sh` mục 6): đủ trường + đúng danh mục;
  WCAG của từng sản phẩm trên lớp nền; màu chính hai sản phẩm cách nhau ≥ 20° OKLCH và ΔE ≥ 0.045 ở CẢ hai chế độ;
  màu gần (ΔE < 0.08) thì phải khác cả bố cục lẫn bo góc; cách `danger` ≥ 15°; hoạ tiết không trùng; `colors` khớp
  bản sinh; danh bạ trong tài liệu khớp JSON. Đã thử ngược: đặt Lotus về tím TsuFiles, trùng hoạ tiết, màu chính sát
  đỏ, sửa tay `colors` - cả 5 ca đều đỏ.
- `scripts/check-contrast.mjs` đo thêm `accent`, `icon-info`, `icon-nav`, `on-primary`/`primary-active`.
- `docs/DESIGN_SYSTEM.md` v4.0.0: mục 1 viết lại thành 1.1 lớp nền chung + 1.2 lớp bản sắc (ràng buộc, cách dùng,
  6 kiểu bố cục, 4 bộ bo góc, 13 hoạ tiết); mục 2 thêm `radius-control`; mục 7 quy trình đổi màu hai lớp.
- `docs/BRAND_ASSETS.md` v4.0.0: mục 4-5 tả đúng logo hiện hành (13/11/2026 - một bản cho mọi nền, chữ "dev" **xanh**
  `#21B7F6`); gỡ bảng cam của logo cũ. **TS-8 đóng**: "dev" là xanh; dải `--color-dev-*` cam ở Tsu Cwico là di sản phải
  gỡ. Mục 12.3 đổi thành "thương hiệu mẹ là MỘT, bản sắc sản phẩm là RIÊNG".
- `docs/ECOSYSTEM_IDENTITY.md` v4.0.0: mục 4.2 là bản sắc của tsudev.com; hết khái niệm "ngoại lệ" màu - TsuFiles giữ
  bảng 4.2.1, Lotus Share chuyển sang tím ngả hồng cánh sen.
- `AGENTS.md` mục 7.2, `README.md`, `docs/ONBOARDING.md`, `docs/AUTH_AND_ACCOUNT.md` v3.2.2: cập nhật theo hai lớp.

### Hướng dẫn nâng cấp

Mỗi repo sản phẩm có phiếu `logs/handover/20261121-STD50_ban-sac-san-pham-v5.0.0.md` ghi đúng `data-product` và việc
riêng. Làm thành **hai PR** để mỗi phiên agent gọn ngữ cảnh:

1. **PR màu + hình (một phiên):** sync `.standards/` v5.0.0; nạp `tokens.css` rồi `products.css`; đặt
   `<html data-product="<id>">`; xoá bảng màu tự khai (`palette.css`, `extensions.*.json`, dải `--color-*` riêng);
   giá trị đã lưu `warm` đọc thành `light`; nút dùng `var(--radius-control)`, tiêu đề dùng `var(--font-display)` (tự
   host woff2 bộ ký tự `vietnamese`, tối đa 2 độ đậm). App desktop/di động gộp đè `products/<id>.json` lúc build.
   Ảnh chụp trước/sau ở Sáng và Tối đính vào PR.
2. **PR bố cục (phiên sau):** dựng phần thân trang chủ / màn hình đầu theo `layout`, thêm hoạ tiết `motif` tĩnh ở hero
   và `og-image`. Ảnh chụp trước/sau.
3. Repo chưa có trong danh bạ mà có giao diện: mở PR vào repo này thêm `tokens/products/<id>.json` (chạy
   `gen-product-palette.mjs` + `build-tokens.mjs`, cổng kiểm xanh) TRƯỚC khi làm bước 1.

---

## 4.5.0 - 21/11/2026

Bản MINOR (chỉ thêm, không phá vỡ): ví dụ và quy tắc theo tên repo mới sau đợt đổi tên 13-16/11/2026. Nhận đề xuất
issue #54 (tsuswico), mở rộng cho cả `tsucwico`, `tsucontact`, `tsufiles`.

- `AGENTS.md` mục 4: tên repo đã đổi **trong** `tsudev-org` (`tsudev-swico`, `tsudev-cwico`, `tsudev-contact`,
  `tsudev-files`) `MUST NOT` được tạo, fork hay đổi tên lại thành - cùng lý do với tên cũ dưới `tsudev-tsudev`.
  Ví dụ repo fork mục 7.1: `tsufiles` từ Filee.
- `docs/ECOSYSTEM_IDENTITY.md` v3.2.1: định danh máy đọc nhận tên thương hiệu đã duyệt (`tsuswico`, `tsucwico`,
  `tsucontact`, `tsufiles`) bên cạnh `tsudev-<san-pham>`; gỡ khối mục 3 cũ bị sót từ trước v3.8.0 (bảng cụt và quy tắc
  "luôn viết thường" mâu thuẫn với `TsuDEV`).
- Ví dụ tên repo: `docs/AUTH_AND_ACCOUNT.md` v3.2.1 (mục 1, sơ đồ, mục 14), `docs/BRAND_ASSETS.md` v3.6.1,
  `docs/DATA_TABLE.md` v3.0.1, `docs/SYNC.md` v3.1.2, `README.md`, comment `scripts/check-standards.sh`.
- `docs/PACKAGING.md` v1.2.1: tham chiếu quy tắc tên repo cũ trỏ đúng `AGENTS.md` mục 4 (trước ghi nhầm
  `GIT_WORKFLOW.md`). Tên gói đã công bố (`tsudev-files`, `tsudev.SWICO`, `tsudev.cwico`) giữ nguyên.

### Hướng dẫn nâng cấp

1. Repo con sync v4.5.0 trong PR kế tiếp của nó (KHÔNG mở PR sync riêng). Không có nghĩa vụ mới về mã.

---

## 4.4.0 - 21/11/2026

Bản MINOR (chỉ thêm, không phá vỡ): đưa văn bản khớp hạ tầng đang chạy thật và nhận đề xuất mẫu header/chân trang.
Phiếu: `20261113-01` (linux-packages), `20261114-01` hàng tsudev-standards; đề xuất PR #52 (tsudev, phiên 53).

- `docs/PACKAGING.md` v1.2.0:
  - Mục 3.1 (mới) **dựng gói tập trung** ở `tsudev-org/linux-packages` từ `products.json` + `packaging/package.json`;
    repo sản phẩm không giữ khóa ký kho hay token R2; kiểm bản mới mỗi giờ, xuất bản qua Environment `packages` có
    duyệt; repo private phát hành qua repo công khai `<org>/tsudev-<id>-releases`.
  - Mục 5: đẩy R2 qua API S3 bằng khóa phạm vi một bucket. Mục 5.1 (mới) **`catalog.json` schema 1** cho APT/RPM,
    Scoop, Homebrew (trường `name`, `version`, `homepage`, `arch`, `install`, `installFull`, `replacedBy`), sinh cùng lần
    với kho, tự đối chiếu, job đối chiếu kênh hằng ngày.
  - Mục 6: `install.sh`/`install.ps1` đọc `catalog.json` và so vân tay khóa với giá trị **ghi cứng trong script**,
    không tin vân tay tải về.
  - Mục 7: bỏ bước `wrangler r2 object put` ở repo sản phẩm; `verify-install` APT/RPM chạy ở kho gói trên Ubuntu
    22.04/24.04, Debian 12/13, Fedora (x64) + ARM64.
  - Mục 8.1 (mới) **lệnh "Cài bằng lệnh" sinh lúc build từ danh mục**, chọn theo `homepage`; cấm chép tay, cấm gọi
    danh mục lúc chạy; gói có `replacedBy` không hiện lệnh; cổng đỏ khi khai hệ điều hành mà không có kênh.
- `docs/ECOSYSTEM_IDENTITY.md` v3.2.0: mục 4.3 (mới) **khu vực tài khoản ở header** - một nút disclosure (ảnh đại
  diện + tên) mở "Hồ sơ tài khoản", "Đăng xuất"; cấm "Đăng xuất" trần, cấm `role="menu"`; Esc/bấm ngoài/rời focus thì
  đóng; vòng tròn trơn khi phiên chưa rõ. Mục 4: cột **"Tài khoản"** ở chân trang theo phiên (`SHOULD`). Checklist mục 9.

### Hướng dẫn nâng cấp

1. Repo con sync v4.4.0 trong PR kế tiếp của nó (KHÔNG mở PR sync riêng).
2. `tsudev`: đã đạt (header #251, chân trang #252, `pkg:catalog` + `installChannels.test.ts`). Không cần làm gì.
3. Site app có trang Tải về (tsucwico, tsuswico, tsucontact, tsufiles, lotus-share, trafficmonitor...): làm khối "Cài
   bằng lệnh" sinh lúc build theo mục 8.1 (phiếu `20261114-02` đã gửi); site có đăng nhập làm mục 4.3 khi thêm đăng nhập.
4. Repo sản phẩm còn bước đẩy R2 riêng (`wrangler`) trong workflow phát hành: gỡ bước đó và token R2 khỏi secret.

## 4.3.0 - 21/11/2026

Bản MINOR (chỉ thêm, không phá vỡ): xử lý hai phiếu đề xuất đang chờ duyệt, chủ dự án uỷ quyền chọn phương án
21/11/2026. Phiếu: `20261119-01` (qulythuchi), `20261112-02` (lotus-share).

- `docs/AUTH_AND_ACCOUNT.md` v3.2.0: mục 3.2 (mới) **Đăng nhập với Apple là lối vào có điều kiện** - `MUST` cho sản phẩm
  phát hành qua App Store (Guideline 4.8), `MAY` cho phần còn lại; không mua Apple Developer Program chỉ để có nút Apple;
  nút ẩn khi IdP chưa bật; cấu hình một lần ở IdP `tsudev.com` (`idp_hint=apple`). Bẫy bắt buộc xử lý: callback
  `form_post` liên trang (không có cookie `SameSite=Lax`), tên chỉ gửi lần đầu, `client_secret` ES256 hạn 6 tháng,
  `auth/revoke` khi xoá tài khoản, thông báo máy chủ tới máy chủ, đăng ký tên miền gửi thư cho email ẩn. Mục 3.1 phạm vi
  `name email`; mục 5 email `@privaterelay.appleid.com` coi là đã xác minh nhưng không gộp tự động; mục 15 thêm
  `GET /auth/providers`, callback POST và điểm nhận thông báo của Apple; mục 17 ca kiểm thử 16; mục 17 checklist.
- `docs/PACKAGING.md` v1.1.0: mục 2.1 (mới) tên gói theo **thương hiệu riêng** được duyệt (`tsuswico`, `tsucontact`,
  `lotus-share`...) - ghi đích danh `tenRieng`, không trùng gói bản phân phối/dự án gốc. Mục 2.2 (mới) **đổi tên gói đã
  công bố**: APT gói chuyển tiếp rỗng `oldlibs`, RPM `Provides` + `Obsoletes`, Homebrew giữ cask cũ `deprecate!` +
  `replacement_cask` (`cask_renames.json` không đủ với tap riêng), Scoop giữ manifest cũ kèm `notes`, winget đã duyệt
  không đổi mã, Android không đổi `applicationId`; CI kiểm đường nâng cấp từ bản cũ thật; tên cũ giữ tối thiểu 12 tháng
  và không bao giờ dùng lại. Ghi lại đúng cách kho gói đang làm từ 12/11/2026.

### Hướng dẫn nâng cấp

1. Repo con sync v4.3.0 trong PR kế tiếp của nó (KHÔNG mở PR sync riêng).
2. `tsudev` (IdP): khi chủ dự án quyết phát hành App Store - thêm provider Apple theo mục 3.2, `GET /api/v1/auth/providers`.
   Chưa phát hành App Store thì không cần làm gì.
3. RP có đăng nhập (qulythuchi...): dựng nút nhà cung cấp từ danh sách IdP trả về, nhận `apple` khi có.
4. `linux-packages`, `scoop-bucket`, `homebrew-tap`: đối chiếu mục 2.2 (kho đã làm đúng; thêm CI kiểm nâng cấp cho
   Scoop/Homebrew nếu chưa có).

## 4.2.0 - 20/11/2026

Bản MINOR (chỉ thêm): yêu cầu chủ dự án 20/11/2026 - **sản phẩm đứng tên chủ dự án, không ghi "do AI thực hiện"**.

- `docs/AGENT_PROTOCOL.md` v2.2.0: mục 6.1 - nội dung, dữ liệu, commit/PR (không trailer `Co-Authored-By` của AI, không
  "Generated with") và biểu mẫu nền tảng đứng tên chủ dự án; tệp điều phối nội bộ (`AGENTS.md`, AKB, `logs/`) không đổi.
- `docs/STORE_SUBMISSION.md` v1.2.0: mục 0.1 - điền biểu mẫu với tư cách chủ dự án, không chọn "do AI thực hiện"; câu
  hỏi về tính năng AI thật của app (chính sách nội dung AI tạo của Google Play) vẫn trả lời đúng mã; thêm dòng checklist
  mục 3.

## 4.1.0 - 20/11/2026

Bản MINOR (chỉ thêm, không phá vỡ): yêu cầu chủ dự án 20/11/2026 - **kho tri thức dùng chung cho agent (AKB)** và chuẩn
hoá **chuỗi tin cậy phát hành** từ hai tài liệu kỹ thuật 19/11/2026. Phiếu điều phối: `20261120-02`.

- `docs/KNOWLEDGE_BASE.md` v1.0.0 (mới): chuẩn hoá đặc tả AKB gốc theo hệ tsudev - kho `~/agent-kb` ngoài repo, remote
  private `tsudev-org/agent-kb`, bản sao ổ E:; slug theo tên repo GitHub (worktree dùng chung thư mục); ranh giới với
  `logs/handover` (việc đang làm ở repo, tri thức dùng lại ở AKB); schema, ID, liên kết chéo `applied_from`; CLI `akb`
  (start/new/set/close/search/reindex/lint/sync); lint L01-L11 (L07 bí mật chặn commit); nghiệm thu đạt (39 dự án,
  9 test).
- `docs/AGENT_PROTOCOL.md` v2.1.0: mở phiên thêm `akb start` + `akb search`; đóng phiên thêm bước AKB (`akb close`,
  `akb sync`), phiếu bàn giao trỏ ID AKB thay vì chép tri thức.
- `docs/DISTRIBUTION_TRUST.md` v1.2.0: nói rõ giới hạn của huy hiệu OpenSSF và cấm né antivirus; 3.1 gói hồ sơ báo nhầm
  chuẩn + hạn **48 giờ**, đủ danh sách hãng; 4.1 `docs/threat-model.md` (STRIDE) + `docs/incident-response.md`; 4.2 yêu
  cầu theo loại sản phẩm (Electron/Tauri, web, DNSSEC/CAA/DMARC, trusted publishing); mục 5 thêm OpenSSF Best Practices
  cho MỌI repo Public, Scorecard, WDSI, xác minh Search Console bằng DNS TXT; mục 8 checklist pháp luật Việt Nam (👤
  xác nhận văn bản hiện hành); mục 9 phiếu tin cậy từng sản phẩm + Definition of Done.
- `docs/STORE_SUBMISSION.md` v1.1.0: 1.1 **sổ định danh** `docs/store/IDENTITY.md` - một nguồn cho mọi biểu mẫu, kiểm
  chéo với mã trước khi điền; trình duyệt Edge hồ sơ riêng; định dạng tệp hồ sơ `docs/store/<kenh>.md`; lý do từ chối
  ghi thêm vào AKB; 4.4 thêm OpenSSF Best Practices và Search Console/Bing.
- `docs/templates/TRUST_TICKET.md` (mới): mẫu `logs/trust/TRUST.md` (mã `TSU-<slug>`).

### Hướng dẫn nâng cấp

1. Repo con sync v4.1.0 trong PR kế tiếp của nó (KHÔNG mở PR sync riêng).
2. Repo phát hành sản phẩm: lập `logs/trust/TRUST.md` từ mẫu và `docs/store/IDENTITY.md` - theo phiếu con TR1 của repo.
3. Máy phát triển: agent đã có `akb` trong `PATH`; phiên đầu tiên của mỗi repo sau v4.1.0 backfill `02_FEATURES.md`,
   `03_RUNBOOK.md`, DEC từ ADR, ISS/LES quan trọng từ phiếu bàn giao.

---

## 4.0.0 - 20/11/2026

Bản MAJOR: quyết định chủ dự án 20/11/2026 - **TsuDEV Pro theo kỳ 1 năm, không tự gia hạn**; bỏ định danh gói tháng;
thêm `MUST` mới về nhắc gia hạn, xoá có xác minh và JWS tươi. Phiếu điều phối: `20261120-PRO2`.

- `docs/PRODUCT_POLICY.md` v1.2.0:
  - Mục 3.2, 3.3, 3.5, 7.2: một gói **TsuDEV Pro 490.000 ₫ / 1 năm**, không tự gia hạn ở mọi kênh (Play gói **trả
    trước** `nam`, App Store Non-Renewing Subscription, web VietQR); gia hạn sớm cộng dồn
    (`pro_until = max(pro_until, bây giờ) + 1 năm`); hết kỳ ⇒ **trạng thái miễn phí ("khách mời")**, ngừng đồng bộ
    lên đám mây, dữ liệu trên thiết bị giữ nguyên; tsudev.com `SHOULD` gửi thư nhắc.
  - Mục 7.4: bỏ `thang` / `com.tsudev.pro.thang`; claim tuỳ chọn `cnf.jkt` + DPoP (`SHOULD`); máy chủ nhận JWS từ app
    chỉ nhận `iat` ≤ 24 giờ (`401 reason: "stale"`); **kênh trạng thái** `POST /api/rp/entitlements/status` (không phụ
    thuộc grant 30 ngày); **xoá dữ liệu vì hết Pro `MUST` hỏi kênh trạng thái ngay trước khi xoá**, lỗi ⇒ hoãn.
  - Mục 7.5: điều khoản trước nút mua (vi/en) viết lại cho kỳ 1 năm không tự gia hạn.
  - Mục 7.6 (mới): **nhắc gia hạn 7 ngày cuối, mỗi lần mở app** + báo hết kỳ một lần - nội dung vi/en nguyên văn,
    khoá `tsu.pro_expired.notified_until`, 6 test bắt buộc.
  - Mục 8: checklist cập nhật theo các ý trên.
- `docs/STORE_SUBMISSION.md`: Play chỉ gói trả trước `nam`; App Store Non-Renewing; mục 7.6 là ngoại lệ đã duyệt.
- `docs/FREE_TIER_STACK.md` mục 3.1: xoá có xác minh.

### Hướng dẫn nâng cấp

1. **Repo có màn mua Pro** (app, tsudev.com): bỏ gói tháng khỏi giao diện và mã nguồn; chỉ còn "1 năm"; thay điều
   khoản trước nút mua bằng nguyên văn mục 7.5 mới; test so nguyên văn.
2. **Play Console** (repo đã tạo sản phẩm `tsudev_pro`): lưu trữ gói cơ sở `thang`; tạo/đổi gói `nam` sang **trả trước**
   (prepaid, P1Y, cho phép nạp thêm). Chưa tạo thì tạo đúng như trên. App Store (2027): chỉ tạo Non-Renewing
   `com.tsudev.pro.nam`.
3. **Máy chủ quyền lợi tsudev.com**: tính `pro_until` theo công thức mục 7.2; thêm kênh trạng thái + `cnf.jkt` theo
   mục 7.4; thư nhắc (`SHOULD`).
4. **Máy chủ đồng bộ** (qulythuchi, sound-db, tsuscan, app-la-ban, TsuDEV Sync...): trước khi xoá vì hết Pro gọi kênh
   trạng thái; thêm test "gia hạn trên web mà không mở app ⇒ không xoá"; JWS do app gửi lên: `iat` ≤ 24 giờ.
5. **App**: hiện nhắc gia hạn + báo hết kỳ theo mục 7.6 (Flutter dùng `ProRenewalNotice` của `tsudev_ui` khi có bản
   mới); đủ 6 test.
6. Đồng bộ bộ quy ước lên `v4.0.0` trong cùng PR với các thay đổi trên (thay cho v3.9.1 ở phiếu PRO1).

---

## 3.9.1 - 20/11/2026

Bản PATCH: đính chính hợp đồng JWS quyền lợi cho khớp máy chủ thật (tsudev#336, ADR-0002), không thêm yêu cầu mới.

- `docs/PRODUCT_POLICY.md` v1.1.1 mục 7.4: `iss` = issuer OIDC `https://tsudev.com/oidc` (không phải
  `https://tsudev.com`), JWKS `https://tsudev.com/oidc/jwks` (không có `/.well-known/jwks.json`), header `typ`
  `tsu-ent+jwt`, thân trả về `{"jws": ...}`; cách gửi client assertion của kênh RP (`Bearer`, `aud`, `exp` ≤ 300 s,
  `jti` một lần) và mã lỗi `403 insufficient_scope` / `404 unknown_subject`.

---

## 3.9.0 - 20/11/2026

Bản MINOR: quyết định chủ dự án 19/11/2026 (phiếu `20261119-PRO1`, phase PRO-A + phần SVG của PRO-C). Thêm yêu cầu
mới - mọi repo sync lên 3.9.0 trước khi làm phần Pro/đồng bộ.

- `docs/PRODUCT_POLICY.md` v1.1.0 mục 7 (mới) **Lưu cục bộ mặc định - đồng bộ/sao lưu đám mây là Pro**: nguyên tắc
  N1-N8 (cục bộ trước, miễn phí không gửi dữ liệu lên mạng, máy chủ kiểm quyền bằng JWS, chịu tải, 0 đồng); gói chung
  **TsuDEV Pro 49.000 ₫/tháng, 490.000 ₫/năm**, Ủng hộ 20/50/100/200 nghìn; Pro hết hạn ⇒ chặn đẩy, kéo/xuất 90 ngày,
  dữ liệu trên thiết bị không bao giờ bị xoá; thông báo "nhiều thiết bị chưa có Pro" (nội dung vi/en nguyên văn, chu kỳ
  30 ngày, 5 test bắt buộc) - ngoại lệ có chủ đích của mục 3.2; **hợp đồng chung** (mã sản phẩm Play `tsudev_pro`
  `thang`/`nam`, `ung_ho_*`, App Store, JWS quyền lợi ES256, `/api/me/entitlements`, `/api/rp/entitlements/*`,
  `402 pro_required`, TsuDEV Sync `tsudev-org/tsusync` + mật mã); hạn mức 100 MiB + 1 GiB; điều khoản thuê bao nguyên
  văn. Checklist thành mục 8, thêm 7 dòng.
- `docs/AUTH_AND_ACCOUNT.md` v3.1.0 mục 14.3 (mới): **mã cài đặt** ngẫu nhiên 128 bit, cấm IMEI/MAC/vân tay, header
  `X-Tsu-Installation`, máy chủ chỉ lưu HMAC; ca kiểm thử 15; checklist thêm dòng.
- `docs/FREE_TIER_STACK.md` v2.1.0 mục 3.1 (mới): đồng bộ/sao lưu đám mây ở lại trong hạn mức miễn phí (người dùng miễn
  phí không tốn dung lượng, delta theo `rev`, không poll dày, lùi thử lại, giới hạn ở máy chủ).
- `docs/STORE_SUBMISSION.md` mục 4.1: mã sản phẩm Play cố định + ghi chú ngoại lệ thông báo Pro.
- `assets/badges/` (mới): SVG gốc huy hiệu Pro + Ủng hộ (Sáng/Tối, vi/en) kèm bảng màu và số đo tương phản (thấp nhất
  6.12:1).

---

## 3.8.3 - 19/11/2026

Bản PATCH: ghi quyết định chủ dự án 19/11/2026.

- `docs/ECOSYSTEM_IDENTITY.md` v3.1.2 mục 4.2 + 4.2.1 (mới): ngoại lệ TsuFiles mở rộng - website **files.tsudev.com**
  cũng dùng **đen tuyền + tím logo cú** như kiểu "Cú đêm" của app (thay ghi chú "website vẫn theo bảng xanh" của
  v3.8.2); bảng token tím lấy mẫu từ logo, dùng lại bảng đã kiểm AA của v3.4.0.

---

## 3.8.2 - 19/11/2026

Bản PATCH: ghi quyết định chủ dự án 19/11/2026 và sửa một dòng mâu thuẫn, không thêm yêu cầu mới.

- `docs/ECOSYSTEM_IDENTITY.md` v3.1.1 mục 4.2: kiểu giao diện "Cú đêm" của app TsuFiles giữ **tím** (khớp logo con cú)
  là ngoại lệ **đã chốt** thứ hai, cạnh tím hoa sen của lotus.tsudev.com.
- Mục 2.2: `og:site_name` là `TsuDEV` (dòng cũ còn ghi `tsudev`, mâu thuẫn mục 3 và khuôn thẻ ngay trên).

---

## 3.8.1 - 19/11/2026

Bản PATCH: ghi các quyết định chủ dự án 19/11/2026, không thêm yêu cầu mới.

- `docs/PRODUCT_POLICY.md` v1.0.1 mục 3.3, 4.3: ủng hộ trong bản Google Play **chốt** dùng Google Play Billing; bản Play
  không có liên kết ủng hộ ra web.
- `docs/ECOSYSTEM_IDENTITY.md` mục 4.2: lotus.tsudev.com giữ tím hoa sen là ngoại lệ **đã chốt**; logo ảnh không vẽ lại.

---

## 3.8.0 - 19/11/2026

Bản MINOR theo yêu cầu chủ dự án 19/11/2026. Thêm hai tài liệu, đổi mặc định giao diện, tên thương hiệu và bảng màu
website. Không có cổng kiểm mới; repo con đồng bộ được ngay, việc sửa sản phẩm làm theo kế hoạch toàn hệ.

### Thêm

- `docs/PRODUCT_POLICY.md` v1.0.0: lần chạy đầu dùng **ngôn ngữ hệ thống** (dự phòng EN → VI) và **giao diện Hệ
  thống**; thứ tự nền tảng + **iOS phát triển ngay, thử trên iPhone thật qua cáp** (Apple ID miễn phí, CI macOS), nộp
  App Store/notarize đầu 2027; **không quảng cáo** - chỉ gói **Pro tháng/năm** và **Ủng hộ**, thanh toán đúng kênh
  từng nền tảng, quyền lợi gắn tài khoản TsuDEV xác minh phía máy chủ; **huy hiệu Pro / Ủng hộ** (chọn hiển thị một,
  hai hoặc ẩn; thiết kế, kích thước, chuyển động, truy cập); website sản phẩm **bắt buộc có hình ảnh + video**; mức
  kiến trúc/bảo mật tối thiểu; checklist.
- `docs/STORE_SUBMISSION.md` v1.0.0: agent đề xuất chủ dự án mở **phiên nộp duyệt riêng**, agent tự mở trình duyệt và
  điền từng trường (Google Play Console, Microsoft Partner Center, App Store Connect 2027, cổng báo nhầm antivirus,
  SignPath, Flathub); chủ dự án chỉ đăng nhập và bấm gửi; tệp hồ sơ `docs/store/<kenh>.md`; kiểm trước khi nộp.

### Đổi

- `docs/ECOSYSTEM_IDENTITY.md` v3.1.0: tên hiển thị **`TsuDEV`** (định danh máy đọc giữ chữ thường); mục 3.1 trang
  Danh sách ứng dụng của tsudev.com; bảng màu website **đen tuyền + xanh logo** thay tím (nhận tsudev-standards#55),
  icon nền tảng/icon thông tin màu xanh; bộ chọn giao diện mặc định `system`.
- `docs/DESIGN_SYSTEM.md` mục 1: mặc định **Hệ thống** (trước là Tối).
- `docs/DISTRIBUTION_TRUST.md` v1.1.0: iOS từ `SHOULD` thành `MUST` phát triển ngay; thử nghiệm kín Play; không
  quảng cáo; hồ sơ mục 5 đi qua phiên điền biểu mẫu; `CompanyName` = `TsuDEV`.
- `AGENTS.md`, `docs/00-INDEX.md`: trỏ tới hai tài liệu mới.

### Hướng dẫn cho repo con

1. `./scripts/sync-standards.sh` lên `v3.8.0`.
2. Đổi chữ hiển thị `tsudev` → `TsuDEV` (không đổi định danh máy đọc); mặc định giao diện + ngôn ngữ theo hệ thống.
3. Repo có SDK quảng cáo: gỡ ở bản kế tiếp. Repo app: lập kế hoạch Pro/Ủng hộ/huy hiệu theo `PRODUCT_POLICY.md`
   (máy chủ quyền lợi dùng chung ở tsudev.com - làm một lần, không mỗi app một bản).
4. Kế hoạch theo từng repo: `~/projects/logs/handover/20261119-01_ke-hoach-toan-he-v3.8.0.md`.

---

## 3.7.0 - 17/11/2026

Bản MINOR: thêm tài liệu mới và chuẩn hoá khuôn thẻ/tên tệp cho bản phát hành KẾ TIẾP; cổng kiểm mới chỉ ở mức LƯU Ý.
Repo con đồng bộ được ngay, không cần sửa code. Thẻ đã phát hành giữ nguyên (VERSIONING.md mục 2.4).

### Thêm

- `docs/DISTRIBUTION_TRUST.md` v1.0.0: cài không bị hệ điều hành / trình duyệt / antivirus chặn - ma trận kênh theo
  nền tảng (Microsoft Store MSIX, Developer ID + notarize, APT/RPM ký GPG, Google Play + xác minh nhà phát triển
  Android, App Store đầu 2027), chuỗi cung ứng (SHA256SUMS + Sigstore, chứng thực nguồn gốc, SBOM), phòng và gỡ báo
  nhầm antivirus (VirusTotal trong CI, không packer, PyInstaller `--onedir`), kiến trúc bảo mật app phát hành, bảng hồ
  sơ phải đăng ký, thứ tự A-B-C-D, checklist mỗi bản phát hành. Trạng thái nền tảng đo 17/11/2026.
- `scripts/check-standards.sh` mục 5b: LƯU Ý khi thẻ phát hành mới nhất của repo có `packaging/package.json` lệch khuôn
  `vYY.M.DDNN`.

### Đổi

- `docs/VERSIONING.md` v3.0.0 (phiếu toàn hệ `20261117-V1`): mục 2 chuẩn hoá thẻ git `vYY.M.DDNN` (không tiền tố,
  không hậu tố), bản thử `-beta.N`/`-rc.N`, tiêu đề Release `{Tên sản phẩm} {phiên bản}`, tên tệp
  `{tên-gói}_{phiên bản}_{os}-{arch}[-{loại}].{ext}`, Android `versionCode` `YYMDDNN`, iOS, Windows/MSIX 4 phần, gói
  Linux, bản fork (phiên bản gốc chỉ ở Release notes), quy tắc chuyển khuôn an toàn, thẻ deploy website
  `deploy-YYYY.MM.DD.N`.
- `docs/DESIGN_SYSTEM.md` mục 6, `docs/ONBOARDING.md` câu lệnh (g), `docs/PACKAGING.md`, `docs/00-INDEX.md`, `AGENTS.md`
  mục 1: theo khuôn mới và trỏ tới tài liệu mới.

### Hướng dẫn cho repo con

1. `./scripts/sync-standards.sh` lên `v3.7.0`.
2. Repo app: bản phát hành kế tiếp theo `VERSIONING.md` mục 2.2 - đọc mục 2.4 (updater đã cài) TRƯỚC khi đổi khuôn.
3. Làm `DISTRIBUTION_TRUST.md` mục 6 theo thứ tự A-B-C-D; kế hoạch theo từng repo ở
   `~/projects/logs/handover/20261117-P2_ke-hoach-phan-phoi-tin-cay-da-nen-tang.md`.

## 3.6.0 - 13/11/2026

Bản MINOR: quy tắc mới ở mức `MAY` (logo sản phẩm riêng khi chủ dự án duyệt) và cập nhật mô tả logo tsudev theo thực
tế. Repo con đồng bộ được ngay; repo đã có logo riêng gỡ dòng "lệch chuẩn logo" ở `AGENTS.md` sau khi đồng bộ.

### Đổi

- `docs/BRAND_ASSETS.md` mục 1-2: logo tsudev là `logo-tsudev.png` (cú + chữ, nền đen), dùng NGUYÊN logo ở mọi cỡ kể cả
  favicon (chủ dự án chốt 13/11/2026); bỏ bộ logo-full / logo-mark / wordmark / `-dark` đã gỡ khỏi tsudev.com.
- `docs/AUTH_AND_ACCOUNT.md`: sơ đồ trang đăng nhập dùng logo tsudev thay `logo-mark`.

### Thêm

- `docs/BRAND_ASSETS.md` mục 15: logo sản phẩm riêng - một ảnh gốc, script sinh có `--check` trong CI, đủ bộ tài sản
  mục 12, quy tắc xoá nền, giữ liên kết hệ sinh thái. Nhận đề xuất `logs/handover/20261112-01` (trafficmonitor, Lotus
  Share, trò chơi, cwico / SWICO / contact).

## 3.5.0 - 11/11/2026

Bản MINOR: thêm tài liệu mới, mọi quy tắc mới ở mức `SHOULD` / `MAY` cho repo con (bắt buộc `MUST` chỉ áp dụng khi
repo đã chọn công bố một kênh). Repo con đồng bộ được ngay, không cần sửa code.

### Thêm

- `docs/PACKAGING.md` v1.0.0: mọi app/tool tsudev cài được bằng một lệnh terminal - kênh được duyệt (winget, Scoop
  bucket `tsudev-org/scoop-bucket`, kho APT/RPM ký GPG tại `pkg.tsudev.com` trên Cloudflare R2, Homebrew tap
  `tsudev-org/homebrew-tap`, F-Droid riêng, lệnh cài một dòng), khuôn tên gói, nguồn khai báo duy nhất
  `packaging/package.json`, chữ ký SHA-256 + chứng thực Sigstore, CI cài thử thật trên ba hệ điều hành, khối
  "Cài bằng lệnh" trên website.
- `docs/00-INDEX.md`: thêm `PACKAGING.md` vào lộ trình "sắp phát hành" và danh mục.

---

## 3.4.0 - 10/11/2026

Bản MINOR theo quyết định chủ project ngày 10/11/2026: toàn hệ sinh thái chỉ còn **Sáng / Tối / Hệ thống**,
mặc định Tối, website dùng **đen tuyền + tím** kiểu Supabase. Không đổi giá trị token nào (quy tắc cứng của
`VERSIONING.md` mục 1: đổi giá trị token màu là MAJOR) - bảng màu mới nằm ở tài liệu và repo con ghi đè ở tầng
riêng. Phiếu: `logs/handover/20261110-05_yeu-cau-giao-dien-den-tim-kieu-supabase.md`.

### Thay đổi

- `docs/DESIGN_SYSTEM.md` mục 1: bỏ chế độ Ấm (`SHOULD NOT` hiển thị; `warm` đã lưu đọc thành `light`); ba lựa
  chọn Sáng / Tối / Hệ thống, mặc định Tối, "Hệ thống" đổi ngay theo hệ điều hành.
- `docs/ACCESSIBILITY.md`, `docs/ONBOARDING.md`, `docs/RICH_TEXT_EDITOR.md`: kiểm tương phản ở hai chế độ Sáng / Tối.
- `docs/AUTH_AND_ACCOUNT.md` mục 1 (**TS-15**): `tsudev-contact` là **hạng C** (app ngoại tuyến), không phải hạng A.

### Thêm

- `docs/ECOSYSTEM_IDENTITY.md` mục 4.1 **bộ chọn giao diện** (khóa `tsudev-theme`, áp trước khi vẽ, radiogroup ở
  hàng cuối chân trang cạnh `© tsudev`, CSP không `'unsafe-inline'`) và mục 4.2 **bảng màu + ngôn ngữ thiết kế của
  website** (đen tuyền + tím, nền liền mạch, nút/thẻ kiểu Supabase); checklist mục 9 thêm hai dòng.
- `tokens/design-tokens.json` `meta.deprecated`: khối `color.warm` ngừng dùng, gỡ ở v4.0.0 (schema thêm trường).

### Hướng dẫn nâng cấp

```bash
./scripts/sync-standards.sh --ref v3.4.0
./scripts/check-standards.sh
```

Không bắt buộc sửa mã. Repo có website/app đang hiện lựa chọn Ấm: làm theo phiếu `20261110-05` của repo đó.

### Dự kiến v4.0.0 (MAJOR)

Gỡ khối `color.warm`, nhận bảng mục 4.2 làm giá trị chuẩn `light`/`dark` của `tokens/design-tokens.json`, nâng
`SHOULD` của mục 1 và 4.1 lên `MUST`. Cần chủ project duyệt vì mọi repo con đổi màu theo.

## 3.3.0 - 10/11/2026

Bản MINOR: thêm một ngoại lệ có kiểm soát cho quy tắc gạch ngang. Repo không phải
fork không bị ảnh hưởng; repo fork tự chọn bật bằng một file khai báo.

### Thêm

- `AGENTS.md` mục 7.1, **ngoại lệ 3**: dòng kế thừa nguyên văn từ upstream ở repo
  fork. Khai báo ở `.standards-upstream` (`repo=`, `ref=`); miễn theo dòng, đối
  chiếu nội dung với commit upstream; `ref` phải là tổ tiên của HEAD và, với
  `STANDARDS_VERIFY_UPSTREAM=1`, phải tải được từ chính repo upstream đã khai.
- `templates/standards-upstream.example`.
- `scripts/test-upstream-exempt.sh`: 7 ca (miễn đúng dòng kế thừa; trượt khi fork
  thêm dòng, sửa dòng kế thừa, thêm file mới, `ref` không phải tổ tiên, `ref` viết
  tắt, không khai báo). Chạy trong CI của repo trung tâm.

### Sửa

- Mục 4 của `check-standards.sh`: danh sách file có en-dash in dính vào dòng LƯU Ý
  kế tiếp (thiếu xuống dòng).

### Kiểm chứng ở repo con thật

- `tsudev-lotus` (fork LocalSend, `ref=8476c091`): 71 dòng kế thừa được miễn, đã
  xác minh trực tuyến với `github.com/localsend/localsend`; cổng kiểm bắt được
  một em-dash do chính fork thêm (`website/scripts/check-dist.mjs`, mẫu chép từ
  `tsudev-files`). Ca khai `ref` là commit của fork + xác minh trực tuyến: trượt.

### Hướng dẫn nâng cấp

```bash
./scripts/sync-standards.sh --ref v3.3.0
# Chỉ repo fork: khai upstream đã gộp gần nhất
printf 'repo=<owner>/<tên>\nref=%s\n' "$(git rev-parse <nhánh-upstream-đã-gộp>)" > .standards-upstream
STANDARDS_VERIFY_UPSTREAM=1 ./scripts/check-standards.sh
git add .standards .standards-version .standards-upstream scripts/sync-standards.sh scripts/check-standards.sh
```

## 3.2.0 - 09/11/2026

Repo chuyển sang Organization `tsudev-org`. Bản MINOR: không token nào đổi giá
trị, không repo con nào phải sửa mã.

### Thêm

- `AGENTS.md` mục 4: quy tắc cứng **tên repo GitHub cũ là bất khả xâm phạm** -
  không tạo/fork/đổi tên repo thành tên cũ dưới `tsudev-tsudev`, và bật lại secret
  scanning, push protection, CodeQL sau khi chuyển repo vào org. Repo con không
  phải sửa mã; quy tắc chỉ ràng buộc thao tác trên GitHub.

### Đổi

- Mọi URL `tsudev-tsudev/tsudev-standards` → `tsudev-org/tsudev-standards`, kể cả
  `REPO` mặc định của `scripts/sync-standards.sh`. URL cũ vẫn chạy nhờ chuyển hướng
  của GitHub, nên repo con chưa đồng bộ không gãy.

### Hướng dẫn nâng cấp

Từ gốc repo con (script `3.1.1` trở lên đã đi theo gói):

```bash
./scripts/sync-standards.sh --repo tsudev-org/tsudev-standards --ref v3.2.0
./scripts/check-standards.sh
git add .standards .standards-version scripts/sync-standards.sh scripts/check-standards.sh
```

Kiểm `.standards-version` ghi `repo=tsudev-org/tsudev-standards` và
`version=3.2.0`.

---

## 3.1.1 - 25/08/2026

Sửa hướng dẫn nâng cấp của `3.1.0`. Không đổi hành vi script, không đổi nội dung
quy ước.

### Sửa

- **Hướng dẫn nâng cấp lên `3.1.0` thiếu bước bắt buộc đầu tiên.** Bản `3.1.0`
  đưa cổng kiểm vào gói đồng bộ, nhưng thay đổi đó nằm **bên trong**
  `scripts/sync-standards.sh`. Repo con nâng cấp bằng chính script cũ của nó, nên
  script cũ chép gói cũ: `.standards-version` lên `3.1.0` mà `.standards/scripts/`
  vẫn trống và `scripts/check-standards.sh` vẫn nguyên bản cũ. Bản vá tự nó
  **không triển khai được chính nó**.

  Đã kiểm chứng bằng ca thật trên cả 4 repo con trước khi viết mục này, không
  phải suy đoán.

  Đây là chi phí một lần của riêng lần chuyển từ `3.0.x` lên `3.1.x`. Từ `3.1.1`
  trở đi repo con đã cầm script mới, `.standards/scripts/sync-standards.sh` đi
  theo gói, và `--check` canh giúp phần lệch.

### Hướng dẫn nâng cấp

**Bước 1 - bắt buộc, làm trước.** Lấy script đồng bộ của bản mới:

```bash
curl -fsSL https://raw.githubusercontent.com/tsudev-tsudev/tsudev-standards/v3.1.1/scripts/sync-standards.sh \
  -o scripts/sync-standards.sh
chmod +x scripts/sync-standards.sh
```

**Bước 2 - đồng bộ và kiểm.**

```bash
./scripts/sync-standards.sh --ref v3.1.1
./scripts/check-standards.sh
./scripts/sync-standards.sh --check
```

**Bước 3 - commit, nhớ đủ bốn đường dẫn.**

```bash
git add .standards .standards-version scripts/check-standards.sh scripts/sync-standards.sh
```

Cách tự kiểm đã làm đúng: `ls .standards/scripts/` phải ra **hai** file. Ra rỗng
nghĩa là bước 1 bị bỏ qua, và lúc đó `.standards-version` vẫn ghi `3.1.1` nên
nhìn số bản là không phát hiện được.

**Điều KHÔNG đổi:** không tài liệu quy ước nào đổi nội dung, không token nào đổi
giá trị, không script nào đổi hành vi so với `3.1.0`.

---

## 3.1.0 - 25/08/2026

Bản này vá **hai lỗ hổng của chính cơ chế đồng bộ**, cả hai đều lộ ra khi phát
hành `v3.0.0` xuống 4 repo con. Không tài liệu quy ước nào đổi nội dung, không
token nào đổi giá trị, không repo con nào phải sửa mã.

### Sửa

- **`scripts/sync-standards.sh` nay mang theo cổng kiểm** (`TS-16`).

  Trước bản này, gói đồng bộ gồm `AGENTS.md`, `VERSION`, `SECURITY.md`, `docs/`,
  `tokens/`, `templates/` - **không có `scripts/`**. Repo con lấy
  `check-standards.sh` bằng một lệnh `curl` đúng một lần lúc cài đặt, rồi không
  bao giờ lấy lại.

  Hậu quả đo được: `v3.0.0` mở cổng kiểm gạch ngang từ 10 lên 47 đuôi file, và
  cải tiến đó **không đến được repo con nào**. Cả bốn repo đồng bộ xong vẫn chạy
  script cũ, cổng kiểm xanh, và không ai biết là nó đang bỏ sót `.py`, `.cs`,
  `.html`, `.sql`, `.toml`. Cổng kiểm mà tự cũ đi trong im lặng thì tệ hơn không
  có cổng kiểm, vì nó phát ra tín hiệu "đạt chuẩn" sai.

  Nay `scripts/check-standards.sh` và `scripts/sync-standards.sh` nằm trong gói,
  được `MANIFEST.sha256` băm từng byte như mọi file quy ước khác. Sau khi chép
  vào `.standards/scripts/`, lần đồng bộ **ghi đè luôn `scripts/check-standards.sh`**
  ở gốc repo con - đó là bản thật sự được chạy. `make-manifest.sh` và
  `build-tokens.mjs` **không** đi theo: chúng là việc của repo trung tâm, gửi
  xuống chỉ tạo cơ hội chạy nhầm.

  Ghi đè bằng `mv` chứ không `cp`: `cp` cắt cụt rồi ghi lại đúng inode đang mở,
  mà bash đọc script theo từng đoạn, nên ghi đè inode của một script đang chạy là
  hỏng phiên chạy. `mv` thay inode, tiến trình đang chạy giữ nguyên inode cũ.

  `sync-standards.sh` **không tự ghi đè chính nó**, chỉ cảnh báo kèm lệnh chép
  tay. Đổi công cụ bootstrap ngay giữa lúc nó đang chạy là rủi ro không đáng đổi
  lấy chút tiện lợi.

- **`--check` đối chiếu với nhãn đang ghim, không phải với `main`** (`TS-17`).

  `docs/SYNC.md` mục 5.1 chạy `./scripts/sync-standards.sh --check` không kèm
  `--ref`, mà mặc định của script là `main`. Nghĩa là cổng chặn merge của repo
  con đang trả lời câu **"tôi đã nâng cấp chưa"** thay vì câu **"bản sao của tôi
  có bị sửa trộm không"**.

  Hậu quả đo được: 09:2x ngày 25/08/2026, `v3.0.0` vào `main` ở trung tâm. Ngay
  sau đó CI trên `main` của `tsudev` đỏ (run `32834615830`, 13 dòng `LỆCH`) dù
  repo đó đang ghim `v2.8.0` hoàn toàn hợp lệ và không làm gì sai. Nó chỉ xanh
  lại lúc 09:58 sau khi đồng bộ. Việc ghim theo nhãn ở `SYNC.md` mục 7 vì vậy
  **chưa bao giờ có tác dụng thật**: repo con buộc phải chạy theo `main` ngay
  lập tức, nếu không CI đỏ.

  Nay `--check` không kèm `--ref` sẽ đọc dòng `ref=` trong `.standards-version`
  và đối chiếu với đúng nhãn đó. Muốn hỏi "đã có bản mới hơn chưa" thì truyền tay
  `--ref main`, và đó là việc của PR nâng cấp định kỳ ở mục 5.2, không phải của
  cổng chặn merge.

- **`--check` nay bắt thêm hai ca** mà trước đây lọt hoàn toàn:
  `scripts/check-standards.sh` ở gốc repo khác bản trung tâm (đây chính là lỗ
  hổng `TS-16`), và file trong `.standards/scripts/` bị sửa. Repo đang ghim bản
  cũ hơn `v3.1.0` thì hai ca này ra **lưu ý**, không ra lỗi - gói đồng bộ của bản
  đó vốn không có `scripts/`, bắt lỗi là đỏ oan.

### Thay đổi

- **`docs/SYNC.md`** lên `v3.1.0`: mục 1 liệt kê rõ gói đồng bộ gồm những gì và
  vì sao cổng kiểm thuộc về nó; mục 3 bỏ bước `curl` cổng kiểm (nay thừa); mục 4
  nhắc `git add scripts/check-standards.sh`; mục 5 thêm bảng tách hai câu hỏi
  "bị sửa trộm chưa" và "đã nâng cấp chưa"; mục 8 thêm ba dòng xử lý sự cố mới.
- **`AGENTS.md` mục 8**: ghi rõ cổng kiểm thuộc bộ quy ước, và `--check` đối
  chiếu theo nhãn đang ghim.

### Hướng dẫn nâng cấp

> **THIẾU MỘT BƯỚC - đọc mục `3.1.1` thay cho mục này.** Hướng dẫn dưới đây không
> chạy được: repo con thực hiện nó bằng `scripts/sync-standards.sh` **cũ**, mà
> toàn bộ bản vá của `3.1.0` lại nằm trong chính script đó. Chạy đúng như viết ở
> đây thì `.standards-version` lên `3.1.0` trong khi gói vẫn là gói cũ, không có
> `.standards/scripts/`, và cổng kiểm ở gốc không được cập nhật. Phát hiện lúc
> đồng bộ thật, đã sửa ở `3.1.1`.

Bản MINOR, **không repo con nào phải sửa mã**. Ba bước:

```bash
./scripts/sync-standards.sh --ref v3.1.0
./scripts/check-standards.sh
git add .standards .standards-version scripts/check-standards.sh
```

**Nhớ `git add` cả `scripts/check-standards.sh`** - lần đồng bộ này ghi đè nó, và
đó là điểm khác duy nhất so với mọi lần nâng cấp trước. Đồng bộ có sửa file đó
thì in ra dòng `Đã cập nhật scripts/check-standards.sh theo bản trung tâm.`

Nếu thấy `CẢNH BÁO: scripts/sync-standards.sh khác bản trung tâm`, chép tay đúng
một lần theo lệnh mà script in ra. Từ lần sau `--check` sẽ canh giúp.

**Điều KHÔNG đổi ở bản này:** không tài liệu quy ước nào đổi nội dung, không token
màu nào đổi giá trị, không tài sản thương hiệu nào đổi. Ba việc `QU-STD-AUTH`,
`QU-STD-TABLE`, `QU-STD-BRAND` mở ở `v3.0.0` vẫn nguyên như cũ.

---

## 3.0.0 - 24/08/2026

**Thay đổi phá vỡ.** Bộ quy ước lần đầu bắt buộc về **chức năng sản phẩm**, không
chỉ về cách viết mã. Bốn nghĩa vụ mới, mỗi nghĩa vụ đều cần repo con sửa mã. Đọc
mục "Hướng dẫn nâng cấp" ở cuối trước khi chạy `sync-standards.sh`.

### Thêm mới

- **`docs/AUTH_AND_ACCOUNT.md`** - kiến trúc xác thực và tài khoản dùng chung.

  Vấn đề nó giải: bốn sản phẩm đang có bốn cách hiểu khác nhau về "đăng nhập", và
  chưa sản phẩm nào có khái niệm tài khoản đã xác minh hay chưa. Người dùng đăng
  nhập bằng Google ở website rồi mở app ra vẫn là người lạ.

  `tsudev.com` được định nghĩa là **Nhà cung cấp danh tính duy nhất** (OIDC).
  Google và GitHub nối vào IdP chứ không nối thẳng vào từng project - nhờ vậy một
  người là một tài khoản trên toàn hệ sinh thái. Ba lối vào bắt buộc và đúng thứ
  tự: Google, GitHub, tài khoản tsudev.

  **Cơ chế Xác minh tài khoản** (mục 8) là phần lớn nhất: định nghĩa trạng thái,
  hạn ân hạn **7 ngày** kể từ lúc tạo tài khoản, ba mức hạn chế, huy hiệu hiển thị
  có đủ màu-chữ-icon, và nhắc vào ngày 3, ngày 6, ngày hết hạn. Đăng nhập bằng
  Google/GitHub với `email_verified: true` được tính là Đã xác minh ngay, không
  bắt làm lại.

  Ghi lại vì nó là quyết định bảo mật chứ không phải thao tác: **chỉ gộp danh tính
  theo email khi nhà cung cấp khẳng định email đã xác minh** (mục 5). Bỏ điều kiện
  này là mở lỗ hổng chiếm tài khoản trước khi nạn nhân kịp đăng ký. Và mọi hạn chế
  `MUST` thi hành ở tầng máy chủ - ẩn nút không phải là phân quyền.

  Sản phẩm ngoại tuyến như `tsudev-swico` xếp **hạng C**: đăng nhập là tùy chọn,
  `MUST NOT` chặn chức năng lõi sau màn hình đăng nhập, `MUST NOT` gọi mạng ngầm
  khi chưa đăng nhập. Một phần mềm rà quét máy tính mà tự gọi ra ngoài là thứ đầu
  tiên bị công cụ bảo mật gắn cờ, và đúng ra phải như vậy.

- **`docs/DATA_TABLE.md`** - chuẩn vùng bản ghi và bộ chọn số bản ghi.

  Bộ mốc chuẩn `10 | 20 | 50 | 100 | 200`, mặc định `10`, đặt ở **góc dưới bên
  trái** vùng chứa bản ghi, kể cả khi vùng đó nằm trong modal và kể cả ở màn hình
  hẹp. Không có lựa chọn "Tất cả": đó là một truy vấn không có trần.

  Hai quy tắc hành vi đáng chú ý: đổi mốc `MUST` **giữ nguyên bản ghi đầu đang
  nhìn thấy** thay vì nhảy về trang 1, và `MUST` tải lại từ máy chủ thay vì tải
  sẵn 200 dòng rồi cắt ở máy khách - nếu cắt ở máy khách thì mốc `10` không tiết
  kiệm được gì.

- **`docs/ECOSYSTEM_IDENTITY.md`** - `tsudev.com`, ảnh đại diện, trang hồ sơ.

  Ba vai của `tsudev.com` (cổng sản phẩm, nhà cung cấp danh tính, nguồn nhận diện)
  và bản mô tả chuẩn dùng nguyên văn ở mọi repo. Siêu dữ liệu bắt buộc cho web,
  desktop và kho mã, trong đó `og:site_name` `MUST` là chuỗi `tsudev` ở mọi sản
  phẩm kể cả sản phẩm có tên miền riêng.

  Chuẩn ảnh đại diện dùng chung (mục 6): thứ tự nguồn, ràng buộc tải lên, và ba
  thao tác cùng tên gọi ở mọi sản phẩm - **Tải ảnh lên / Đổi ảnh / Xóa ảnh**.
  Phần bảo mật ảnh không thương lượng: kiểm kiểu thật bằng chữ ký byte đầu, giải
  mã và mã hóa lại phía máy chủ, **xóa EXIF** (ảnh điện thoại mang theo tọa độ GPS
  nhà người dùng), từ chối `SVG` và ảnh động. Không có ảnh thì sinh **ảnh chữ cái**
  tại chỗ, không phải hình bóng người xám và không gọi Gravatar.

  Trang hồ sơ có bố cục cố định: menu dọc `220px`, nội dung tối đa `720px`, mỗi
  nhóm một thẻ và **một nút Lưu riêng** - không có nút lưu chung cho cả trang, vì
  người dùng không biết mình vừa lưu những gì.

- **`docs/BRAND_ASSETS.md` mục 12** - bộ tài sản nhận diện **bắt buộc** theo loại
  sản phẩm, kèm cổng kiểm CI mẫu. Trước bản này tài liệu mô tả *có những tài sản
  nào* nhưng không nói *project nào phải có cái gì*; khoảng trống đó là lý do một
  sản phẩm phát hành ra mà tab trình duyệt trống trơn.

- **`docs/BRAND_ASSETS.md` mục 13** - phân biệt **kho lưu** và **kho dùng**. Ghi
  lại một ca đã xảy ra thật: file `logo-tsudev.png` đặt ở thư mục làm việc, tên
  nghe như bản chính thức, hóa ra là bản sao đúng từng byte của
  `assets/brand/variants/tsudev-badge-cyan.png` - biến thể `MUST NOT` dùng cho sản
  phẩm. Tên file không phải bằng chứng, chuỗi băm mới là bằng chứng.

### Thay đổi

- **`AGENTS.md` mục 7.1** - quy ước gạch ngang được tách thành mục riêng và siết
  lên mức bắt buộc rõ ràng. Phạm vi mở rộng sang tên nhánh, tiêu đề PR, nội dung
  issue và **cả câu trả lời của agent trong hội thoại**. Bỏ cách hiểu "comment
  dùng em-dash cũng được": agent đọc `-` không kém gì đọc em-dash, nên lý do đó
  không đứng vững. Vẫn đúng hai ngoại lệ cũ: file migration bất biến, và dòng
  trích dẫn chính ký tự đó kèm mã điểm.

- **`scripts/check-standards.sh` mục 4** - cổng kiểm gạch ngang mở từ **10 đuôi
  file lên 47**. Bản cũ chỉ quét `.md .json .css .ts .tsx .js .mjs .sh .yml .yaml`,
  nghĩa là em-dash đi tự do vào `.py`, `.cs`, `.html`, `.sql`, `.toml` - đúng
  những nơi `tsudev-swico` và `tsudev-cwico` sống. Thêm cảnh báo cho en-dash
  (U+2013) ở mức `SHOULD NOT`, in kèm số dòng vi phạm để sửa thẳng. Sửa tham
  chiếu sai "AGENTS.md mục 6" thành "mục 7.1".

- **`docs/SEARCH_AND_FILTER.md` mục 7** - trần cứng `page_size` **nâng từ 100 lên
  200** để khớp mốc lớn nhất của giao diện. Đây là nới lỏng, nên nó đi kèm hai
  ràng buộc bù bắt buộc: giới hạn tần suất chặt hơn cho `page_size` từ 100 trở
  lên, và bắt buộc phân trang con trỏ khi tập dữ liệu vượt 100.000 bản ghi. Cần
  nhiều hơn 200 bản ghi thì đi đường xuất tệp chạy nền, `MUST NOT` nới trần API.
  Ví dụ `page_size` trong tài liệu đổi từ `20` sang `10` cho khớp mặc định mới.

- **`docs/DESIGN_SYSTEM.md` mục 5** - thêm mục "Vùng bản ghi" vào nhóm Data
  Display, trỏ sang `DATA_TABLE.md`. Đồng thời thay hai en-dash còn sót ở mục 3
  và 4 bằng gạch ngang ngắn.

- **`docs/SECURITY_BASELINE.md` mục 6** - thêm dẫn nhập tách vai: tài liệu này giữ
  **ngưỡng kỹ thuật**, `AUTH_AND_ACCOUNT.md` giữ **kiến trúc**. Làm chức năng
  đăng nhập thì đọc cả hai.

- **`docs/PROJECT_STRUCTURE.md` mục 3.3** - thêm 5 vị trí bắt buộc: `assets/brand/`,
  `public/` (sản phẩm sinh ra, `MUST NOT` sửa tay), thư mục luồng xác thực, thư
  mục trang tài khoản, và component bảng dùng chung.

- **`docs/BRAND_ASSETS.md` mục 10** - bảng nợ đã biết nay trống. Cả hai món nợ
  (nguồn sinh icon dưới chuẩn, bản logo cho nền tối) đã trả xong ở `v2.7.0` và
  `v2.8.0`.

- `AGENTS.md`, `docs/00-INDEX.md`, `templates/AGENTS.downstream.md` - đăng ký ba
  tài liệu mới vào bản đồ quy ước và thêm ba lối đọc theo vai trò.

### Hướng dẫn nâng cấp

Repo con `MUST` làm theo thứ tự này. Bỏ qua bước nào thì cổng kiểm sẽ đỏ ở bước
sau, hoặc tệ hơn, không đỏ mà sản phẩm sai.

**Bước 1 - trước khi đồng bộ, dọn gạch ngang.** Cổng kiểm mới quét rộng gấp gần
năm lần, nên repo đang xanh vẫn có thể đỏ ngay sau khi đồng bộ.

```bash
# Xem pham vi anh huong truoc
git grep -lP '\x{2014}' -- . | grep -v '^migrations/'
```

Sửa từng file. `migrations/` giữ nguyên, không đụng. Dòng nào phải trích chính ký
tự đó thì ghi kèm mã điểm `U+2014` trên cùng dòng.

**Bước 2 - đồng bộ và chạy cổng kiểm.**

```bash
./scripts/sync-standards.sh
./scripts/check-standards.sh
```

**Bước 3 - mở việc trong `logs/STATE.md` của repo mình.** Ba nghĩa vụ dưới đây là
thay đổi mã nguồn, `MUST NOT` làm vội trong cùng PR đồng bộ. Liệt kê trước, sửa
sau, đúng theo `docs/ONBOARDING.md` mục 2.4.

| Việc | Áp cho | Đọc |
| --- | --- | --- |
| `QU-STD-AUTH` Rà luồng đăng nhập theo chuẩn mới, cài cơ chế Xác minh tài khoản | Hạng A và B | `AUTH_AND_ACCOUNT.md` mục 17 |
| `QU-STD-TABLE` Thêm bộ chọn số bản ghi vào mọi bảng và mọi modal có bản ghi | Mọi repo có giao diện | `DATA_TABLE.md` mục 12 |
| `QU-STD-BRAND` Bổ sung tài sản nhận diện còn thiếu và siêu dữ liệu `tsudev.com` | Mọi repo | `BRAND_ASSETS.md` mục 14 và `ECOSYSTEM_IDENTITY.md` mục 9 |

**Bước 4 - máy chủ trước, giao diện sau.** Nâng trần `page_size` lên 200 kèm giới
hạn tần suất **trước khi** mở mốc 200 trên giao diện. Mở giao diện trước là tự
tạo một đường cạn tài nguyên trong khoảng thời gian ở giữa.

**Điều KHÔNG đổi ở bản này:** không token màu nào đổi giá trị, không tài sản
thương hiệu nào đổi, `logo-tsudev.png` cyan **vẫn là biến thể không dùng cho sản
phẩm**. Giao diện đang chạy không phải vẽ lại.

---

## 2.8.0 - 24/08/2026

Bổ sung thuần. Trả xong món nợ ghi ở `v2.7.0` mục 10.

### Thêm mới

- `docs/BRAND_ASSETS.md` mục 2 và 4 - **bản cho nền tối**. Hai file
  `brand/logo-full-dark.png` và `brand/logo-wordmark-dark.png` nay tồn tại thật ở
  repo `tsudev` (PR #66), sinh ra bởi chính dây chuyền `packages/brand/build-assets.js`.

  Vấn đề chúng giải: chữ navy `#11355A` của logo chỉ đạt **1.38:1** trên nền Tối
  `#0F1B2D` - dưới mọi ngưỡng WCAG. Giao diện web lách được vì dựng chữ bằng text
  ăn theo token, nhưng **ảnh in, ảnh chia sẻ và slide nền tối thì không lách được**.

  Cách làm, ghi lại vì nó là quyết định chứ không phải thao tác: đổi mực navy sang
  trắng (**17.28:1**) và **giữ nguyên chữ cam** `#FE7B2E`, vốn đã đạt **6.66:1**
  trên cùng nền đó. Bản dark vì vậy vẫn là nhận diện tsudev chứ không phải một bảng
  màu khác. Hình con cú không bị đụng tới - nó đủ tương phản trên cả hai nền.

  Quy tắc mới: trên nền tối `MUST NOT` dùng bản thường; nơi dựng được chữ bằng text
  thì vẫn `SHOULD` dùng `logo-mark.png` kèm chữ text, vì cách đó tự đúng ở cả ba
  chế độ nền mà không phải chọn file.

  Giới hạn đã ghi thẳng vào tài liệu: quầng sáng của con cú được vẽ để tan vào nền
  trắng, nên ở cỡ rất lớn trên nền tối phần đáy thân cú vẫn hơi lộ vệt sáng. Dưới
  300px không nhận ra. Sửa hết hẳn là việc của khâu thiết kế.

---

## 2.7.0 - 24/08/2026

**Sửa lỗi quan trọng về nội dung.** `v2.4.0` và `v2.6.0` mô tả sai bộ nhận diện
của hệ sinh thái. Bản này sửa lại theo bằng chứng đo được. Không repo nào kịp làm
theo phần sai, nên không có bước di trú nào.

### Chuyện đã xảy ra

`v2.4.0` dựng chuẩn thương hiệu từ mã nguồn của `tsudev-cwico`. `v2.6.0` phát hiện
file `logo-tsudev.png` trên máy cá nhân khác hẳn con cú của `cwico`, và kết luận
**sai** rằng file đó là bản gốc chính thức còn `cwico` mới là bên lệch chuẩn.

Sự thật, kiểm chứng bằng đo đạc:

- Con cú của `tsudev-cwico` và `logo-mark.png` đang chạy trên tsudev.com là **cùng
  một tác phẩm**: IoU hình dạng **0.957**, màu trung bình `[83,130,159]` so với
  `[84,131,161]`.
- Repo `tsudev` đã có sẵn dây chuyền thương hiệu hoàn chỉnh từ **02/08/2026**:
  `packages/brand/source/logo.jpeg` `2048x2048`, `build-assets.js` sinh
  `logo-full` / `logo-mark` / `logo-wordmark` / favicon / avatar.
- `logo-tsudev.png` tạo ngày **23/08/2026** và **chưa từng được dùng ở repo nào**.

Nói cho gọn: `tsudev-cwico` chưa bao giờ lệch chuẩn. Nó dùng đúng dấu hiệu chính
thức. Huy hiệu xanh cyan mới là file lạc, và `v2.6.0` đã phong nhầm nó làm bản gốc.

### Sửa lỗi

- `docs/BRAND_ASSETS.md` viết lại theo bộ nhận diện thật:
  - **Mục 1** trỏ bản gốc về `tsudev/packages/brand/source/logo.jpeg`, kèm SHA-256
    và cách chạy lại dây chuyền. Repo quy ước **không giữ bản sao** - hai bản gốc
    song song là hai bản gốc sẽ trôi khỏi nhau.
  - **Mục 2** - dấu hiệu thu gọn (`logo-mark.png`) **đã tồn tại**, là dấu hiệu mặc
    định trên giao diện và bắt buộc cho mọi icon. Logo đầy đủ có tagline nên chỉ
    dùng từ **160px** trở lên. Việc `TS-5` (tạo dấu hiệu thu gọn) vì vậy **không
    còn cần làm**.
  - **Mục 4** - chữ navy `#11355A` chỉ đạt **1.38:1** trên nền Tối, nên `MUST NOT`
    dùng `logo-full.png` và `logo-wordmark.png` trên nền tối.
  - **Mục 5** - bảng màu đo lại từ bản gốc thật (navy `#11355A`, cam `#FE7B2E`).
    Chữ dựng bằng text `MUST` lấy màu từ token `text-primary` và `text-link` - hai
    token này đã qua cổng canh nên luôn đạt chuẩn, không phải đo lại. Cam trong ảnh
    chỉ đạt **2.35:1** trên nền sáng, `MUST NOT` dùng cho chữ.
  - **Mục 7** ghi cả hai dây chuyền đang chạy thật: `build-assets.js` cho web,
    `gen_icons.py` cho desktop.
  - **Mục 11** mới - `assets/brand/variants/tsudev-badge-cyan.png`, có nhãn rõ là
    **không dùng cho sản phẩm**. Giữ lại để không mất, không phải để dùng.
- `assets/brand/tsudev-logo.png` chuyển thành
  `assets/brand/variants/tsudev-badge-cyan.png`. Vẫn nằm ngoài bộ đồng bộ.
- `docs/00-INDEX.md` cập nhật theo.

### Bài học ghi lại

`v2.4.0` viết chuẩn thương hiệu **mà chưa từng mở file ảnh ra xem**, chỉ đọc mã
nguồn và chú thích rồi suy ra. `v2.6.0` mở ảnh ra xem nhưng **chỉ xem một ảnh**,
không đi tìm xem hệ sinh thái đã có bộ nhận diện nào chưa. Quy tắc rút ra: tài sản
hình ảnh `MUST` mở ra xem và đo, và `MUST` tìm hết các nơi đang dùng nó trước khi
kết luận cái nào là chuẩn.

---

## 2.6.0 - 24/08/2026

Bổ sung thuần, kèm một chỗ **sửa lại nội dung sai của chính `v2.4.0`**. Đồng bộ
được ngay, không cần sửa mã.

### Thêm mới

- `assets/brand/tsudev-logo.png` - **bản gốc chính thức của dấu hiệu**, `1024x1024`,
  nền trong suốt. Trước bản này, bản gốc chỉ tồn tại trên **một máy cá nhân**, ngoài
  mọi repo. Mã nguồn mất thì viết lại được; bản gốc thiết kế thì không.

  File nằm **ngoài bộ đồng bộ**: `make-manifest.sh` chỉ băm `AGENTS.md`, `VERSION`,
  `SECURITY.md`, `docs`, `tokens`, `templates`, `scripts`, và `sync-standards.sh`
  cũng chỉ chép đúng bộ đó. Repo con **không** tải thêm 1.7MB nào khi đồng bộ; repo
  nào cần thì lấy riêng một lần và đối chiếu SHA-256 ghi trong tài liệu.

  Tên file cũ `logo-tsudev.png` sai quy ước đặt tên của chính `BRAND_ASSETS.md`
  mục 3, đã đổi thành `tsudev-logo.png` khi đưa vào.

### Sửa lỗi

- `docs/BRAND_ASSETS.md` - **`v2.4.0` mô tả sai bộ nhận diện**. Bản đó dựng chuẩn
  từ `tsudev-cwico` và giả định file `1024x1024` nằm rời trên máy cá nhân là bản độ
  phân giải cao của cùng một logo. **Không phải.** Kiểm chứng bằng số liệu cho thấy
  đó là hai thiết kế khác hẳn nhau:

  | | Huy hiệu chính thức | Con cú ở `tsudev-cwico` |
  | --- | --- | --- |
  | Kích thước | `1024x1024` | `222x280` |
  | Bố cục | Cú trên vòng mạch, **có chữ "tsudev" nướng sẵn** | Chỉ hình cú, không chữ |
  | Mắt | Xanh cyan `#49EBFF` | Cam hổ phách |
  | Màu `dev` | Xanh `#14AAFA` | Cam `#d2540e` |

  Hệ quả đã sửa trong tài liệu:

  1. **Tách hai dấu hiệu** (mục 2): huy hiệu đầy đủ dùng từ **96px** trở lên, dấu
     hiệu thu gọn cho mọi cỡ nhỏ hơn và mọi icon. Chữ chiếm khoảng 1/8 chiều cao
     ảnh, nên ở favicon 32px chữ còn 4px - một vệt xám. `MUST NOT` thu nhỏ huy hiệu
     đầy đủ xuống cỡ icon, và `MUST NOT` tự cắt hình cú ra khỏi huy hiệu vì chữ đè
     lên vòng mạch.
  2. **Bảng màu đo lại từ ảnh thật** (mục 5), thay cho bảng cũ lấy từ `cwico`.
  3. **Cặp màu cho wordmark dựng bằng chữ có kiểm chứng tương phản**: `#14AAFA` chỉ
     đạt **2.32:1** trên nền sáng, trượt cả ngưỡng chữ lớn, nên nền sáng dùng
     `#0B6FA8` (**4.92**) và nền tối dùng `#14AAFA` (**6.72**). Cả hai vượt 4.5:1.
  4. **Mục nợ viết lại** (mục 10): bản nhận diện chính thức **chưa có dấu hiệu thu
     gọn**, và `tsudev-cwico` đang chạy một bộ nhận diện riêng cả về hình lẫn dải
     màu. Ba việc liên quan nhau, `MUST` giải quyết cùng một lượt.
- `docs/00-INDEX.md`: thêm `assets/brand/tsudev-logo.png` vào bảng "Ngoài thư mục docs".

---

## 2.5.0 - 24/08/2026

Bổ sung thuần và một chỗ sửa tài liệu đang lệch cấu hình thật. Đồng bộ được ngay,
không cần sửa mã.

### Sửa lỗi

- `docs/GIT_WORKFLOW.md` **mục 2 và mục 4.4 - số người duyệt PR**. Checklist bảo
  vệ nhánh ghi "tối thiểu 1 người duyệt" mà không phân biệt quy mô đội. GitHub
  **không cho tự duyệt PR của chính mình**, nên repo một người đặt `1` là **tự
  khóa hoàn toàn**: PR không bao giờ đủ điều kiện merge, và cách duy nhất đi tiếp
  là tắt bảo vệ nhánh - tức là mất luôn cả phần chặn thật.

  Chính repo này đang phải đặt `required_approving_review_count = 0` để không bế
  tắc, tức là tài liệu và cấu hình thật đã lệch nhau từ `v2.0.0`.

  Nay mục 4.4 có bảng rõ ràng: từ 2 người trở lên thì **1** duyệt, một người thì
  **0** duyệt. Kèm điều kiện: đặt `0` `MUST NOT` hiểu là bỏ rà soát - vẫn bắt buộc
  mở PR, cổng kiểm xanh, giải quyết hết thảo luận, và **áp cả với admin**. Và khi
  repo có người thứ hai ghi được thì `MUST` nâng lại thành `1` ngay trong ngày cấp
  quyền.

  Ghi chú trung thực: hàng đợi mô tả lỗi này nằm ở mục 4.4, nhưng câu sai thật sự
  nằm ở checklist mục 2. Đã sửa cả hai chỗ cho khớp nhau.

### Thêm mới

- `templates/gitignore/go.gitignore` và `templates/gitignore/java.gitignore`.
  `LANGUAGE_SELECTION.md` mục 2.1 xếp Java (Spring Boot) mức ⭐ và Go mức ✅ nhưng
  bộ mẫu chưa có - cùng loại thiếu sót với `rust.gitignore` đã vá ở `v2.1.0`.

  Hai điểm đáng chú ý trong bản mẫu Go: Go build ra **file không có đuôi nằm ngay
  cạnh mã nguồn**, không mẫu chung nào bắt được chúng mà không bắt oan, nên bản
  mẫu chốt quy ước `go build -o bin/...` thay vì cố liệt kê; và `go.work` là cấu
  hình **cục bộ từng máy**, `MUST NOT` commit.

  Bản mẫu Java giữ lại `mvnw`, `maven-wrapper.properties` và `gradle-wrapper.jar`
  (chúng ghim phiên bản build cho mọi máy và cho CI), chặn
  `application-{local,dev,prod}.*` nhưng chừa `application-*.example.*`.

  Cả hai đã qua cổng kiểm mục 6b - không bản mẫu nào chặn file bắt buộc.
- `docs/GITIGNORE_POLICY.md` mục 2: thêm hai dòng ghép cho Go và Java.

---

## 2.4.0 - 24/08/2026

Bổ sung thuần. Đồng bộ được ngay, không cần sửa mã.

### Thêm mới

- `docs/BRAND_ASSETS.md` - tài sản thương hiệu lần đầu thuộc bộ quy ước: bộ file
  tối thiểu, quy tắc đặt tên, biến thể theo nền sáng/tối, màu thương hiệu, kích
  thước tối thiểu, vùng an toàn, cách sinh bộ icon, điều cấm, và checklist.

  Chuẩn được rút ra từ bộ tài sản đang chạy thật của `tsudev-cwico`
  (`assets/brand/`, `tools/gen_icons.py`, `ui/src/components/Brand.tsx`), không
  phải nghĩ ra từ đầu.

  Ba quyết định đáng chú ý:

  1. **Wordmark dựng bằng chữ thật, không phải ảnh** (`SHOULD`). Hai `span` màu
     khác nhau co giãn theo cỡ chữ hệ thống, sắc nét ở mọi DPI, chọn và tìm kiếm
     được, tự đổi màu theo chế độ nền. PNG chỉ dành cho nơi không chạy được chữ.
  2. **Màu thương hiệu KHÔNG phải token giao diện** (`MUST NOT` ghi đè token ngữ
     nghĩa). Xanh `tsu` và cam `dev` chỉ dùng cho phần nhận diện; nút bấm, liên
     kết, trạng thái vẫn đọc `tokens/design-tokens.json` như mọi nơi khác.
  3. **Bộ quy ước trung tâm không giữ file ảnh.** `MANIFEST.sha256` băm từng byte
     và repo con tải toàn bộ về, nên thêm ảnh vào đây là bắt bốn repo tải một thứ
     chúng không dùng.

  Tài liệu ghi kèm hai món nợ đã biết ở mục 11: bản gốc của `tsudev-cwico` chỉ
  `222x280` (đang bị phóng to lên 512 để sinh icon), và bản gốc `1024x1024` đúng
  chất lượng thì nằm rời ngoài mọi repo với tên sai quy ước.

### Sửa kèm

- `AGENTS.md` mục 1, `docs/00-INDEX.md`, `docs/DESIGN_SYSTEM.md` phần đầu: thêm
  lối vào tài liệu mới.
- `docs/PROJECT_STRUCTURE.md` hình trạng A: `assets/` nay ghi rõ có `brand/`.

---

## 2.3.2 - 24/08/2026

Bản vá tài liệu. Không đổi mã.

### Thêm mới

- `docs/SYNC.md` mục **3.1 - loại `.standards/` khỏi mọi công cụ tự sửa file**
  (Prettier, ESLint `--fix`, Black, `dotnet format`, `rustfmt`, và cả "format on
  save" của IDE).

  `MANIFEST.sha256` băm từng byte. Một lần Prettier chạy qua là đủ đổi dấu cách
  và xuống dòng, làm lệch băm, khiến `sync-standards.sh --check` báo lệch **vĩnh
  viễn**. Tệ hơn: cổng kiểm CI đỏ vì lý do không liên quan gì tới nội dung công
  việc, và người ta bắt đầu học cách bỏ qua nó.

  Lỗi có thật, gặp ngay ở repo `tsudev` khi áp bộ quy ước v2 - Prettier báo 26
  file "sai định dạng", trong đó 25 file là bản sao chỉ-đọc mà lẽ ra không ai
  được chạm vào.

---

## 2.3.1 - 24/08/2026

Bản vá **quan trọng cho repo .NET**.

### Sửa lỗi

- `templates/gitignore/dotnet.gitignore` có dòng `[Ll]ogs/` chặn **cả thư mục**
  `logs/` - đúng thư mục điều phối phiên mà `AGENT_PROTOCOL.md` bắt buộc phải
  commit. Bản mẫu của chính bộ quy ước mắc đúng lỗi mà `GITIGNORE_POLICY.md`
  mục 5 cảnh báo.

  Repo `swico` áp bản mẫu này và mất `.standards/templates/logs/*` khỏi bản sao
  quy ước mà không có cảnh báo nào - cho tới khi cổng kiểm mục 3b của v2.3.0 chỉ
  ra. Nay đổi thành `[Ll]ogs/*.log` và `[Ll]ogs/*.txt`.

### Thêm mới

- **Cổng kiểm mục 6b** (chỉ ở repo trung tâm): dựng thử một repo cho **từng** bản
  mẫu `.gitignore`, xác nhận không bản nào chặn `logs/STATE.md`, `logs/LOCKS.md`,
  hay file trong `.standards/`. Cổng canh để lỗi trên không tái diễn khi ai đó
  thêm bản mẫu mới.

  Đã chạy trên cả 7 bản mẫu hiện có: đều sạch.

### Repo .NET cần làm gì

```bash
./scripts/sync-standards.sh --ref v2.3.1
```

Rồi kiểm `.gitignore` của repo còn dòng `[Ll]ogs/` không; nếu còn thì thu hẹp
thành `[Ll]ogs/*.log`.

---

## 2.3.0 - 24/08/2026

Bổ sung một cổng canh cho lỗi im lặng nguy hiểm nhất tìm được cho tới nay.

### Thêm mới

- **Cổng kiểm mục 3b: file bắt buộc phải được commit.**

  Quy tắc `.gitignore` riêng của repo có thể nuốt mất chính những file mà bộ quy
  ước bắt buộc phải commit, và nuốt **hoàn toàn im lặng**. Hai ca có thật, cả hai
  đều lọt qua cổng kiểm cũ:

  | Repo | Chuyện gì xảy ra |
  | --- | --- |
  | `tsudev-cwico` | Dòng `/logs/` (vốn dành cho nhật ký chạy của ứng dụng) chặn luôn **toàn bộ** thư mục điều phối phiên. `logs/STATE.md` và `logs/LOCKS.md` có trên đĩa nhưng không bao giờ được commit - `AGENT_PROTOCOL.md` mất nền tảng mà không ai biết |
  | `swico` | Một quy tắc cũ chặn `.standards/templates/logs/*`, khiến **bản sao quy ước bị khuyết 3 file** so với bản trung tâm |

  Cổng kiểm nay xác minh: `logs/STATE.md` và `logs/LOCKS.md` tồn tại **và** thực
  sự nằm trong chỉ mục git; toàn bộ file trong `.standards/` không bị quy tắc nào
  chặn. Khi thất bại, nó in ra **đúng dòng `.gitignore` gây ra** và gợi ý cách thu
  hẹp quy tắc.

### Sửa lỗi

- Repo trung tâm bắt mọi repo phải có `logs/` theo `PROJECT_STRUCTURE.md` nhưng
  bản thân lại không có. Nay đã có, và chính cổng kiểm mới là thứ phát hiện ra.

---

## 2.2.2 - 24/08/2026

Bản vá tài liệu. Không đổi mã.

### Sửa lỗi

- `docs/SYNC.md` mục 3 hướng dẫn `cp` file mẫu từ `.standards/templates/logs/`
  ra `logs/`, nhưng file trong `.standards/` là chỉ-đọc và `cp` **giữ nguyên
  quyền đó**. Repo làm đúng theo hướng dẫn sẽ có `logs/STATE.md` không ghi được
  - tức là agent không cập nhật được trạng thái ở cuối phiên, và phiên sau mất
  toàn bộ ngữ cảnh bàn giao. Đây là hỏng đúng cơ chế mà `AGENT_PROTOCOL.md`
  dựa vào.

  Bổ sung `chmod u+w logs/STATE.md logs/LOCKS.md` vào quy trình, kèm cảnh báo ở
  `docs/ONBOARDING.md` mục 1.3 và một dòng xử lý sự cố ở `docs/SYNC.md` mục 8.

Phát hiện khi đồng bộ xuống repo `tsudev-cwico`.

---

## 2.2.1 - 24/08/2026

Bản vá **quan trọng**. Nên nâng cấp ngay nếu đã đồng bộ bằng bản 2.0.0 đến 2.2.0.

### Sửa lỗi

- `scripts/sync-standards.sh` đặt chỉ-đọc cho **cả thư mục** `.standards/`, không
  chỉ cho file. Thư mục không có quyền ghi thì git không unlink được file bên
  trong, nên `git checkout` sang nhánh khác **báo thành công nhưng bỏ sót file**:

  ```
  warning: unable to unlink '.standards/docs/a.md': Permission denied
  Switched to branch 'main'
  ```

  Hậu quả: cây làm việc lệch với nhánh mà không ai được báo lỗi, và file sót lại
  thành rác chặn mọi lần checkout sau. `git clean` và `rm -rf` cũng hỏng theo.

  Nay chỉ đặt chỉ-đọc cho file (`find -type f -exec chmod a-w`).

### Nói lại cho đúng

Quyền chỉ-đọc chỉ là **rào chắn nhẹ**: git trả lại quyền ghi sau mỗi lần
checkout. Cơ chế phát hiện sửa trộm thật sự là `sync-standards.sh --check` và
`check-standards.sh`, không phải quyền file. `docs/SYNC.md` mục 8 đã bổ sung
cách xử lý cho cây đã lỡ đồng bộ bằng bản cũ.

### Nếu đã đồng bộ bằng bản 2.0.0 đến 2.2.0

```bash
chmod -R u+w .standards
./scripts/sync-standards.sh --ref v2.2.1
```

---

## 2.2.0 - 24/08/2026

Bổ sung thuần. Đồng bộ được ngay, không cần sửa mã.

### Thêm mới

- **`.standards-allow` - miễn trừ có ghi chép cho cổng kiểm file nhạy cảm.**

  Cổng kiểm cấm mọi file khớp mẫu nhạy cảm nằm trong chỉ mục git. Quy tắc đó
  đúng trong hầu hết trường hợp, nhưng có ngoại lệ hợp lệ: `.env.production`
  của một app Next.js chỉ mang biến `NEXT_PUBLIC_*` vốn được biên dịch thẳng
  vào bundle trình duyệt, tức đã công khai theo thiết kế.

  Trước bản này, repo gặp tình huống đó chỉ có hai lối: để cổng kiểm đỏ vĩnh
  viễn, hoặc nới mẫu chặn cho cả hệ sinh thái. Cả hai đều tệ hơn vấn đề.

  Cơ chế mới đòi **đủ ba cột** `<đường dẫn> | <lý do> | <hạn>`; thiếu lý do
  hoặc thiếu hạn thì vẫn chặn. Mỗi lần chạy, dòng miễn trừ được in ra dạng
  `LƯU Ý` nên không bao giờ trở nên vô hình. Chi tiết và cảnh báo rủi ro:
  `docs/GITIGNORE_POLICY.md` mục 6. Mẫu: `templates/standards-allow.example`.

Phát hiện khi đồng bộ bộ quy ước xuống repo `tsudev`.

---

## 2.1.0 - 24/08/2026

Bổ sung thuần. Đồng bộ được ngay, không cần sửa mã.

### Thêm mới

- `templates/gitignore/rust.gitignore`. `LANGUAGE_SELECTION.md` mục 2.3 xếp Rust
  ở mức ⭐ cho đồ họa, kỹ thuật và game engine, nhưng bộ mẫu `.gitignore` lại
  chưa có bản cho Rust - repo Rust chỉ ghép được phần nền.
  Bản mới che thêm: tạo phẩm Cargo, thông tin đăng nhập `.cargo/credentials`,
  dữ liệu đo phủ và hiệu năng, thư mục build của Tauri, và **khóa ký bản cập
  nhật Tauri** (`*.tauri.key`) - lộ khóa này là mất quyền kiểm soát kênh cập
  nhật của ứng dụng đã cài trên máy người dùng.

Phát hiện khi chuẩn bị đồng bộ bộ quy ước xuống repo `tsudev-cwico`.

---

## 2.0.1 - 24/08/2026

Bản vá. Đồng bộ được ngay, không cần sửa mã.

### Sửa lỗi

- `scripts/check-standards.sh` báo nhầm file mẫu dạng `.env.<môi-trường>.example`
  là file nhạy cảm. Biểu thức cũ chỉ miễn trừ đúng `.env.example`, nên
  `.env.production.example` bị chặn oan. Cổng kiểm báo sai làm người dùng mất
  niềm tin vào cổng kiểm, và đó là cách nhanh nhất để cả nhóm học thói quen bỏ
  qua màu đỏ.
- `.gitignore` chuẩn bổ sung hai dòng miễn trừ `!.env.*.example` và
  `!.env.*.sample`, để file mẫu theo từng môi trường commit được.

Phát hiện khi chạy cổng kiểm lần đầu trên repo `tsudev`.

---

## 2.0.0 - 24/08/2026

Tái cấu trúc toàn diện. Bộ quy ước chuyển từ 6 file rời sang một hệ có cổng kiểm
tự động, cơ chế đồng bộ, và chuẩn bảo mật đầy đủ.

### Thêm mới

**Bảo mật (yêu cầu trọng tâm của bản này):**

- `SECURITY.md` - chính sách, kênh báo lỗ hổng riêng tư, cam kết thời hạn phản hồi,
  phân mức CVSS.
- `docs/SECURITY_BASELINE.md` - chuẩn bảo mật kỹ thuật bắt buộc: phân loại dữ liệu
  D0-D3, quản lý secret, 4 lớp cổng kiểm mã nguồn, chuỗi cung ứng phần mềm, xác thực
  và phân quyền, đối chiếu OWASP Top 10, header HTTP, quy trình ứng phó sự cố,
  checklist theo giai đoạn, bộ công cụ 0 đồng, và ranh giới riêng cho agent AI.
- `docs/GITIGNORE_POLICY.md` - quy tắc duy trì `.gitignore`, 10 nhóm bảo vệ, bốn
  sai lầm hay gặp.
- `.gitleaks.toml` - cấu hình quét secret, có luật riêng cho chuỗi kết nối và dữ
  liệu cá nhân Việt Nam.
- `docs/templates/SECURITY_REVIEW.md` - phiếu rà soát bảo mật đính kèm PR.

**Cơ chế đồng bộ (repo con luôn ở bản mới nhất):**

- `VERSION` và `MANIFEST.sha256` - repo con biết mình đang ở bản nào và phát hiện
  được file bị sửa tay.
- `scripts/sync-standards.sh` - đồng bộ xuống repo con, **không cần token**, tự xác
  minh toàn vẹn theo MANIFEST trước khi ghi.
- `scripts/check-standards.sh` - cổng kiểm quy ước, chạy được ở cả repo trung tâm
  lẫn repo con.
- `docs/SYNC.md` - mô hình, cài đặt lần đầu, phát hiện lệch tự động, xử lý sự cố.

**Cổng canh tự động:**

- `scripts/build-tokens.mjs` - sinh `tokens.css` từ `design-tokens.json`, có chế độ
  `--check` cho CI. Xóa hẳn khả năng hai file lệch nhau.
- `scripts/check-contrast.mjs` - kiểm 39 cặp màu đạt ngưỡng WCAG ở cả ba chế độ.
- `scripts/make-manifest.sh`.
- Workflow CI: cổng kiểm quy ước, gitleaks, CodeQL.

**Tài liệu mới:**

- `docs/00-INDEX.md` - bản đồ đọc theo vai trò.
- `docs/AGENT_PROTOCOL.md` - quy trình phiên làm việc, tách khỏi `AGENTS.md`.
- `docs/LANGUAGE_SELECTION.md` - chọn ngôn ngữ và framework theo loại project.
- `docs/FREE_TIER_STACK.md` - nhà cung cấp và hạn mức 0 đồng, ưu tiên vùng Singapore.
- `docs/RICH_TEXT_EDITOR.md` - chuẩn trình soạn thảo nội dung ngang Microsoft Word.
- `docs/SEARCH_AND_FILTER.md` - chuẩn tìm kiếm và lọc tối ưu tiếng Việt.
- `docs/GIT_WORKFLOW.md`, `docs/TESTING_QUALITY.md`, `docs/ACCESSIBILITY.md`,
  `docs/VERSIONING.md`, `docs/ONBOARDING.md`.
- `docs/templates/ADR.md`.
- `templates/gitignore/` - bản chuẩn cùng phần bổ sung cho Node, Python, .NET, C++, Mobile.
- `templates/logs/` và `templates/AGENTS.downstream.md`.
- `LICENSE` (MIT), `CONTRIBUTING.md`, `.gitattributes`, `.editorconfig`, `.env.example`.

### Thay đổi phá vỡ

1. **Giá trị `text-muted` đổi ở cả ba chế độ** để đạt WCAG AA. Bảng v1.0.0 trượt
   ngưỡng 4.5:1 ở cả ba chế độ (thấp nhất 3.69 / 4.43 / 3.89) - vi phạm chính quy
   tắc của `DESIGN_SYSTEM.md` mục 1.

   | Chế độ | Từ | Thành | Thấp nhất sau khi sửa |
   | --- | --- | --- | --- |
   | Sáng | `#5F7891` | `#52627A` | 4.99 |
   | Ấm | `#6E6552` | `#5E5646` | 5.57 |
   | Tối | `#8298B2` | `#9BB0C9` | 5.19 |

2. **Thêm token `border-control`**, `border-strong` **thu hẹp** về vai trò trang
   trí. Hai vai trò khác nhau đang bị gộp vào một token: ranh giới trang trí không
   cần đạt 3:1, ranh giới vùng tương tác thì bắt buộc. Giá trị mới:
   `#74899F` (Sáng) / `#8E8064` (Ấm) / `#6E88AE` (Tối), thấp nhất 3.05 / 3.18 / 3.73.

3. **`tokens/tokens.css` trở thành file sinh tự động.** Không sửa tay nữa. Kéo
   theo ba thay đổi tên:

   | Nơi | Trước | Sau |
   | --- | --- | --- |
   | Biến CSS | `--easing` | `--motion-easing` |
   | Biến CSS | (chưa xuất ra CSS) | `--ls-body`, `--ls-heading`, `--ls-caps-label` |
   | Khóa JSON | `typography.line-height.long-text` | `typography.line-height.long` |

   Đổi khóa JSON ảnh hưởng tới mọi nơi **đọc thẳng `design-tokens.json`** (C#,
   Python, C++), không chỉ Web.

4. **`docs/PROJECT_STRUCTURE.md` nhận hình trạng thứ hai (monorepo).** Repo phải
   tự khai mình theo hình trạng A hay B trong `AGENTS.md` phần B.

5. **`AGENTS.md` rút gọn thành điểm vào.** Nội dung chi tiết chuyển sang các tài
   liệu chuyên đề trong `docs/`. Repo con tham chiếu tài liệu, không chép nội dung.

### Hướng dẫn nâng cấp từ 1.x

```bash
# 1. Đồng bộ bản mới
./scripts/sync-standards.sh --ref v2.0.0

# 2. Tìm mọi chỗ đang ghi đè text-muted hoặc border-strong cục bộ
grep -rn "text-muted\|border-strong" src/ packages/ --include="*.css" --include="*.ts"
```

- [ ] Xóa mọi bản ghi đè cục bộ của `text-muted` - giá trị chuẩn nay đã đạt AA.
- [ ] Rà soát mọi chỗ dùng `border-strong` cho **viền nút phụ hoặc viền ô nhập**,
      đổi sang `border-control`. Giữ `border-strong` cho đường chia khối và nét
      mảnh của card.
- [ ] Chạy lại test tương phản và cập nhật ảnh chụp giao diện - màu đã đổi.
- [ ] Đổi `var(--easing)` thành `var(--motion-easing)` nếu có dùng.
- [ ] Nếu đọc thẳng `design-tokens.json` (C#, Python, C++): đổi khóa
      `line-height.long-text` thành `line-height.long`.
- [ ] Khai hình trạng A hay B trong `AGENTS.md` phần B.
- [ ] Bật cổng kiểm CI theo `docs/SYNC.md` mục 5.1.
- [ ] Chạy `./scripts/check-standards.sh` và xử lý hết vi phạm.

### Sửa lỗi

- `docs/PROJECT_STRUCTURE.md` trước đây trỏ repo trung tâm là
  `tsudev-design-tokens` - tên sai, nguồn chân lý thật là `tsudev-standards`.
- `.gitignore` và `logs/` được quy ước v1.0.0 tham chiếu nhưng **chưa bao giờ tồn
  tại trong repo**. Nay có đủ, dưới dạng bản chuẩn trong `templates/`.
- Hai đề xuất treo trong `proposals/` từ 20/08/2026 đã được nhận vào bản này.

### Vận hành

- Repo chuyển từ **Private sang Public**. Lý do đầy đủ ở `README.md`.

---

## 1.0.1 - 22/08/2026

- Thêm quy ước gạch ngang vào `AGENTS.md` mục 6: chỉ dùng hyphen `-` (U+002D)
  trong mọi văn bản, không dùng em-dash (U+2014); en-dash chỉ cho khoảng số.
  Thay toàn bộ em-dash trong repo thành hyphen (10 file, 46 chỗ).

## 1.0.0 - 19/08/2026

- Khởi tạo bộ quy ước trung tâm: `AGENTS.md`, `docs/DESIGN_SYSTEM.md`,
  `docs/PROJECT_STRUCTURE.md`, `docs/templates/HANDOVER.md`, `tokens/`.
