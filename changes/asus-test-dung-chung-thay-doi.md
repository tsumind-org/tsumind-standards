muc: patch

- `thay-doi.py gom --ghi` không in tệp dùng chung (kể cả tệp khoá phụ thuộc) vào lệnh `tsu-phoi nhan`; có ca test giữ khớp với `tsu-phoi.py`
- `tsu-phoi nhan` chuẩn hoá vùng dạng `docs/.`, `a//b` (trước đó nhận được mà không giữ tệp nào)
