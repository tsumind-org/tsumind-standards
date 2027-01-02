muc: minor

- **Khuôn bộ cài Windows và cổng kiểm 5y (HD-0339, ADR-0074)**: `templates/bo-cai/` có khuôn Inno Setup, cấu hình và hook NSIS cho Tauri. Cổng
  `check-bo-cai.py` bắt ảnh mặc định của bộ cài, màn thừa làm quá 3 lần bấm, màn cuối không mở phần mềm và hook dùng sai biến của Tauri. Cổng chỉ nhắc tới
  hết 28/02/2027, chặn gộp từ 01/03/2027.
