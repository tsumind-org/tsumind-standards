muc: minor

- ADR-0056 được chấp nhận, phương án B: app Android, Windows, Linux dừng khi có trình gỡ lỗi đang gắn vào app hoặc Frida nằm trong tiến trình; máy đã root hoặc có Xposed chỉ cảnh báo một lần. Kiểm tại máy, không gửi kết quả đi, màn chặn luôn có Xuất dữ liệu (`APP_INTEGRITY.md` mục 2.3.1).
- `check-install-update.sh` luật K: `update_gate.tamper_test`, thiếu thì chỉ LƯU Ý, khai sai thì TRƯỢT. Repo sản phẩm chưa phải làm gì cho tới khi mô-đun chung phát hành.
