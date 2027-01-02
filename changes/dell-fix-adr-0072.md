muc: minor

- Cổng mạng (`check-network-egress.sh`): trò chơi khai `game_cloud_save` bị chặn khi xin `openid` hay ID token, dùng thư viện đăng nhập web của Google, ghi mã truy cập hoặc email vào `localStorage`, cookie, `SharedPreferences`, tệp thường, hoặc gọi miền con của `tsumind.com` chưa khai (kể cả trong `assets` và tệp sinh). Dòng mã nén rất dài không làm cổng chậm.
- ADR-0072, ADR-0070: bản chạy trên trình duyệt chưa làm đăng nhập; Drive trống mà máy còn kho của tài khoản thì phải hỏi người chơi; nhóm tuổi theo chính sách Gia đình của Google Play; xác minh Nghị định 147/2024 trước lần phát hành đầu có nút đăng nhập tại Việt Nam.
- `PLAN.md`: Phase TC0 và TC1 có dòng nghiệm thu, thời hạn lưu, xoay khoá, giới hạn tần suất.
