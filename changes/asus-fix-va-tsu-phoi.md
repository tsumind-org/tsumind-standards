muc: patch

- `tsu-phoi`: vùng quá dài không còn làm hỏng bảng của mọi máy; cấp số ADR đúng khi chạy từ thư mục con và khi tên tệp có dấu; `giu --cho` báo thiếu vùng ngay, chịu được mất mạng ngắn; vùng nhiều dấu sao bị từ chối.
- `tsu-phoi nhan`: vùng là thư mục tự thành `thư-mục/**`; từ chối vùng ngăn bằng dấu cách, nhắc khi vùng chưa khớp tệp nào. `cai` nhắc khi hook trỏ vào worktree phụ.
- `tsu-phoi kiem`: repo chưa bật bảng thì cho qua. Repo đã bật bảng thì bước CI dùng `kiem --bat-buoc`: mất bảng là lỗi (ADR-0066).
- `thay-doi.py gom --ghi` in sẵn lệnh nhận vùng cho các tệp vừa điền số bản.
