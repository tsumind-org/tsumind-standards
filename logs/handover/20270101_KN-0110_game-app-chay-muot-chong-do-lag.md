# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Trò chơi và app chạy mượt, không đơ/lag

- **Mã phiếu**: KN-0110
- **Từ**: TsuGameLabs/tsumind-giai-do-nui-cam (máy `dell`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 01/01/2027
- **Trạng thái**: XONG
- **Ưu tiên / hạn**: cao
- **AKB**: LES-20261231-2119-84cd

## 1. Bối cảnh

Chủ dự án báo Giải Đố Núi Cấm "càng chơi càng đơ/lag" và vật thả sát rìa bị khung che. Cả hai đã sửa và đo lại trên máy thật. Chủ dự án
yêu cầu đưa bài học vào bộ quy ước để mọi dự án chọn nền tảng, ngôn ngữ, mã nguồn theo tiêu chí nhanh và mượt, và để agent các game tự xử
lý được lỗi đang có, nhất là Núi Cấm 3D.

## 2. Việc / đề xuất cụ thể

- [ ] **`TESTING_QUALITY.md` mục 8**: thêm cổng "không chậm dần" cho game và app chạy lâu, đo trên máy thật, bản release: FPS và PSS lúc
      đầu, sau 60, 120, 180 lần thao tác, mỗi chặng đo 3 lần. Đề xuất ngưỡng đạt: FPS trung bình không giảm quá 5%, PSS đi ngang ở hai chặng cuối.
      Chỉ đo lúc mới mở là chưa đủ, và một lần đo lẻ dao động vài FPS.
- [ ] **Phụ lục "Chạy mượt"**: đưa danh sách kiểm ở mục 4 vào, bắt buộc với repo trò chơi.
- [ ] **`LANGUAGE_SELECTION.md` mục 5.2, dòng "Trò chơi"**: đang ghi TypeScript cho web, chưa khớp ADR-0002 của game-kit. Đề xuất:
      - 2D trên Android/Windows: Flutter, lõi luật chơi Dart thuần, `Ticker` + một `CustomPainter`; Flame chỉ khi cần nhiều thực thể.
      - 3D: giữ mã đang có nếu đo đạt; sửa hết lỗi đo được mà vẫn không đạt thì thử Godot 4 có hạn (HD-TZZDR). Không viết lại khi chưa có số đo.
      - Không bọc WebView cho game 2D mới.
- [ ] **Gói `tsumind_game_kit`**: đánh giá đưa vòng lặp bước cố định có nội suy và lớp phát âm thanh vào gói chung.
- [ ] Gửi phiếu con tới các repo trò chơi dùng `audioplayers`, vòng lặp tự viết hoặc WebGL. Núi Cấm 3D đã có phiếu riêng LO-0130.

## 3. Bằng chứng

Samsung SM-M325FV (90 Hz), bản release arm64:

| Trạng thái | FPS | PSS |
| --- | --- | --- |
| Bản lỗi, lúc đầu | 75,3 | 130 MB |
| Bản lỗi, sau khoảng 100 lần thả | 4,5 | 253 MB |
| Bản lỗi nhưng tắt âm thanh | 84-87 | 114-122 MB |
| Bản đã sửa (PR #6), lúc đầu | 85,3 (đo 1 lần) | 134 MB |
| Bản đã sửa, sau khoảng 60 lần thả | 81,4 (đo 1 lần), rồi trung bình 86,0 (đo 3 lần) | 152 MB |
| Bản đã sửa, sau khoảng 120 lần thả | trung bình 86,3 (đo 3 lần) | 151 MB |
| Bản đã sửa, sau khoảng 180 lần thả | trung bình 87,4 (đo 3 lần) | 154 MB |

- Nguyên nhân chính: phát lặp lại bằng `audioplayers` ở chế độ `PlayerMode.lowLatency`. Chỉ tắt âm thanh, cùng mã vẽ và vật lý, là hết lag;
  vì vậy đổi ngôn ngữ hay engine không phải cách chữa lỗi này.
- Mã: `TsuGameLabs/tsumind-giai-do-nui-cam`, PR #5 (lag) và PR #6 (vật lý, viền khung): `app/lib/loi/vat_ly.dart`,
  `app/lib/loi/van_choi.dart`, `app/lib/giao_dien/ve_vat.dart`, `app/lib/giao_dien/ve_bang.dart`.
- Chưa thử: các dòng máy khác, chơi liên tục trên 30 phút.

## 4. Bài học rút ra

**Tìm nguyên nhân**

- "Càng chơi càng chậm" thì nghi rò tài nguyên trước; "chậm ngay từ đầu" thì nghi quá tải. Hai loại cần cách đo khác nhau.
- Tắt từng phần (âm thanh, hiệu ứng, vật lý) rồi đo lại để khoanh vùng trước khi sửa.

**Danh sách kiểm chống đơ/lag** (mục 6-8 rút từ việc đọc mã Núi Cấm 3D, chưa đo)

1. Âm thanh: nạp một lần, dùng lại số trình phát cố định, giải phóng khi đóng màn.
2. Vật lý bước cố định, **giới hạn số bước mỗi khung** (chúng tôi dùng 3). Không giới hạn thì một khung chậm kéo khung sau chậm hơn.
3. Nội suy vị trí giữa hai bước: 120 bước/giây không chia hết cho màn 90 Hz.
4. Hình không đổi (nền, gradient, họa tiết) vẽ một lần ra ảnh rồi dùng lại. Tránh `saveLayer`, `clipPath`, tạo `TextPainter` mỗi khung.
5. Giao diện quanh bảng chơi chỉ dựng lại khi số liệu đổi.
6. Ngoại lệ trong một khung không được làm dừng vòng lặp. Lỗi phải vào nhật ký máy.
7. Màn tải: chia việc dài thành đoạn nhỏ và nhường luồng chính thật sự; `Promise.resolve()` không nhường cho trình duyệt vẽ.
8. WebGL: biên dịch shader trước khi vào màn, bắt đầu ở mức đồ họa thấp rồi nâng, có đường khôi phục khi mất ngữ cảnh.

**Vật lý và hình phải khớp**

- Viền, góc bo và hiệu ứng rung nằm ngoài vùng vật lý. Viền vẽ đè lên vùng chơi thì vật chạm tường trông như bị che.
- Góc bo của hình và của va chạm lấy từ cùng một hằng số.
- Muốn lăn thật thì cần vận tốc góc, ma sát tại điểm chạm và cản lăn. Cản lăn quá nhỏ thì chồng vật trôi chậm mãi.
- Test nên đo độ dịch nhìn thấy được trong 1 giây, không đo vận tốc tức thời.

## 5. Phương án và lý do

Không phải phiếu `XD`.

## 6. Tiêu chí xong

- Bộ quy ước có cổng "không chậm dần" và danh sách kiểm; dòng "Trò chơi" khớp ADR-0002 của game-kit.
- Các repo trò chơi nhận phiếu con và trả số đo máy thật.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: bộ quy ước `v13.187.0`: `TESTING_QUALITY.md` mục 8.1 (cổng và danh sách kiểm), `LANGUAGE_SELECTION.md` mục 5.2 (dòng "Trò chơi", điểm 7).
  Gói `tsumind_game_kit`: phiếu HD-0338. Quét mã 01/01/2027 chỉ game này dùng `audioplayers`, nên không gửi phiếu lẻ tới từng repo khác.
- **Ngày**: 01/01/2027
- **Ghi chú cho phiên gửi**: PSS lấy ngưỡng 5% giữa hai chặng cuối cho đo được. Mục 6-8 của danh sách kiểm ghi rõ chưa có số đo; Núi Cấm 3D đo xong thì gửi lại.
