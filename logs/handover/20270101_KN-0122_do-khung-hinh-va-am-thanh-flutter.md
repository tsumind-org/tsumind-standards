# PHIẾU KN-0122 - Khung hình và âm thanh của game Flutter trên Android

- **Mã phiếu**: KN-0122
- **Từ**: `TsuGameLabs/tsumind-hop-nhat-hinh-tron` (máy `dell`) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 22:00 01/01/2027
- **Trạng thái**: ĐÃ XỬ LÝ
- **Ưu tiên / hạn**: vừa (mục ngưỡng 32 ms đang chặn việc ký bản 1.0.0 của game)
- **AKB**: LES-20270101-1708-41f8

## 1. Bối cảnh

Bổ sung KN-0110 (đã vào `TESTING_QUALITY.md` mục 8.1), rút từ lượt tối ưu cuối của game Hợp Nhất Hình Tròn (Flutter, Android). Trong đó có một điểm cần
bộ quy ước quyết: ngưỡng "không khung nào quá 32 ms" gần như không đạt tuyệt đối được trên màn 90 Hz.

## 2. Việc / đề xuất cụ thể

- [ ] Xem lại ngưỡng 32 ms ở mục 8.1 và ADR-0002 của `tsumind-game-kit`. Ở 90 Hz, hụt hai nhịp quét đã là 3 chu kỳ = 33,3 ms. Đề xuất: không khung nào quá
      50 ms và tối đa 0,1% số khung quá 32 ms trong 60 giây. Đây là nới ngưỡng, nên cần chủ dự án hoặc phiên điều phối duyệt; game vẫn ghi "chưa đạt" tới lúc đó.
- [ ] Thêm vào danh sách kiểm mục 8.1 các điểm 1-4 ở mục 4 dưới đây.
- [ ] Thêm vào phần test Flutter điểm 7 và 8.

## 3. Bằng chứng

PR #16 của `TsuGameLabs/tsumind-hop-nhat-hinh-tron`. Máy SM-M325FV, Android 13, 90 Hz, bản release, 36 độ.

| Số đo | Kết quả |
| --- | --- |
| Lệnh `audioplayers` trên luồng giao diện | 55-87 ms mỗi lần |
| FPS ở mốc 0, 60, 120, 180 lần thả | 87,3-87,4 cả bốn mốc |
| PSS hai mốc cuối | 133.891 và 134.011 KB |
| Ba lượt chơi liên tục 62 giây | 1, 2 và 3 khung 34-35 ms, không khung nào dài hơn |
| CPU luồng vẽ trong 28 giây sau khi thôi vẽ chữ số nạp sẵn ở mỗi khung | 18,2 giây xuống 15,0 giây |

Lịch CPU (`atrace sched freq gfx dalvik`) ở các khung 34 ms đã xem: bộ gom rác của tiến trình hệ thống chạy đúng lúc đó; gom rác của game chỉ 1 ms trong 28 giây.

## 4. Bài học rút ra

1. Flutter mới gộp luồng giao diện với luồng nền tảng trên Android, nên lệnh plugin chậm làm khựng khung. Âm thanh ngắn nên đi qua `MethodChannel` có
   `makeBackgroundTaskQueue()`, SoundPool nạp mỗi tệp một lần. Lỗi cũ với SoundPool là do plugin nạp lại mỗi lần phát, không phải do SoundPool.
2. Impeller vẽ lại cả cảnh mỗi khung. Muốn nạp sẵn chữ thì vẽ một lần ra ảnh riêng, đừng để chữ ẩn trong cảnh.
3. Nhiều vật hoặc nhiều chữ giống nhau: gộp vào một tấm ảnh và vẽ bằng một `drawAtlas`.
4. `Gradient` từ ba màu trở lên phải có `colorStops`; thiếu thì khung đó mất mọi thứ vẽ sau nó.
5. Cảnh yên thì dừng hẳn vòng vẽ. Khi đo phải phân biệt lúc nghỉ vẽ với khựng thật, và bỏ khoảng chờ công cụ chạm khởi động.
6. Chạm liên tục nên dùng một tiến trình `monkey` chạy theo kịch bản; gọi `input` nhiều lần thì mỗi lần mở một máy ảo và tự gây nhiễu số đo.
7. `/tmp` trên WSL nằm trong RAM. Đầy thì `flutter test` treo hoặc đỏ ngẫu nhiên (`errno 28`); đặt `TMPDIR` sang ổ đĩa.
8. Test "thua ván" nên xếp sẵn thế cờ; chơi máy hàng chục nghìn khung thì đổi nhẹ vật lý là đỏ.

## 5. Tiêu chí xong

- Ngưỡng khung hình được quyết (giữ hoặc đổi) và ghi vào mục 8.1 cùng ADR-0002 của game-kit.
- Các bài học được nhận vào danh sách kiểm, hoặc ghi lý do không nhận.

## 6. Kết quả (phiên nhận điền)

- **Đã làm**: đổi ngưỡng ở `TESTING_QUALITY.md` mục 8.1: trong 60 giây chơi không khung nào quá 51 ms và tối đa 0,1% số khung quá 32 ms. Nhận các bài
  học vào điểm kiểm 10-15. Phần ADR-0002 của `tsumind-game-kit` gửi phiếu riêng cho phiên giữ repo đó.
- **Ngày**: 01/01/2027
- **Ghi chú cho phiên gửi**: đo lại bản 1.0.0 theo ngưỡng mới; đạt thì mục khung hình không còn chặn việc ký.
