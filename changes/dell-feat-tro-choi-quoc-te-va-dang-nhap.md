muc: minor

- ADR-0069 mới (chủ dự án duyệt 01/01/2027): trò chơi có tên trong ADR được có bản quốc tế với quảng cáo có thưởng do người chơi tự bấm. Bản quốc tế là gói app riêng, không mở ở Việt Nam, không dùng mã quảng cáo, không cá nhân hoá. Bản Việt Nam vẫn cấm mọi SDK quảng cáo.
- ADR-0070 mới (chủ dự án duyệt 01/01/2027): trò chơi có tên trong ADR được đăng nhập Google tuỳ chọn để sao lưu ván chơi vào Google Drive của chính người chơi. Chưa làm đăng nhập Facebook.
- `check-network-egress.sh`: hai khối khai mới `rewarded_ads`, `game_cloud_save`; cấm thêm các gói hoà giải quảng cáo và gói Facebook; soi cả `pubspec.lock`; bắt quyền mã quảng cáo trong `AndroidManifest.xml`.
- App dùng `google_sign_in` mà không có ngoại lệ ADR-0070 thì cổng trượt.
- `PRODUCT_POLICY.md` v8.4.0, `AUTH_AND_ACCOUNT.md` v5.2.0 và các tài liệu liên quan ghi hai ngoại lệ trên.
- Cổng mạng siết thêm cho mọi repo: không khai máy chủ của Google ở các danh sách chung, quét cả tệp có tên tiếng Việt và `pubspec_overrides.yaml`, bắt `googleapis`, `googleapis_auth`; `www.googleapis.com` trong `server/` chỉ được là tên phạm vi quyền gửi FCM.
- `check-store-declarations.py`: có `game_cloud_save` thì hồ sơ phải khai có thu thập dữ liệu; có `rewarded_ads` thì phải có dòng khai "Có" cho bản quốc tế.
