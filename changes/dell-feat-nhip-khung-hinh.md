muc: minor

- `TESTING_QUALITY.md` mục 8.1 (KN-0122): trong 60 giây chơi, không khung nào quá 51 ms và tối đa 0,1% số khung quá 32 ms, thay cho "không khung nào quá 32 ms" vốn không đạt được ổn định trên màn 90 Hz. Ngưỡng này thay câu tương ứng ở ADR-0002 của `tsumind-game-kit`.
- Mục 8.1 thêm sáu điểm kiểm cho trò chơi Flutter: lệnh plugin chậm, vẽ lại cả cảnh, `drawAtlas`, `colorStops`, dừng vòng vẽ khi cảnh yên, cách chạm tự động khi đo.
