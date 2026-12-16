# PHIẾU LO-0045 - codeql-bad-html-regexp-check-lien-ket-github

- **Mã phiếu**: LO-0045
- **Trạng thái**: ĐÓNG (16/12/2026, `v13.100.1`)
- **Từ**: repo `tsutmylink` (`agent-tsutmylink`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 16/12/2026
- **Liên quan**: HD-0220, PR TsuTmyLINK/tsutmylink#94

## 1. Lỗi
`scripts/check-lien-ket-github.py:204` (v13.99.3, commit `ee44666`), CodeQL báo **high** "Bad HTML filtering regexp":
`This regular expression only parses --> and not --!> as a HTML comment end tag.`

```python
ly_do = re.sub(r"(-->|\*/|\}|#>)\s*$", "", m.group(1)).strip()
```

## 2. Tác động
Repo con bật CodeQL cho Python sẽ đỏ check `CodeQL` ở PR đồng bộ >= v13.99.x (đo ở tsutmylink PR #94, commit `2d6fc8a`). Repo con không sửa được
(bản sao chỉ-đọc). Theo mã, biểu thức chỉ cắt đuôi chú thích khỏi lý do của `GHLINK-MAY`, không lọc HTML => khả năng cao là dương tính giả.

## 3. Đề xuất
Nhận cả `--!>` (vd. `(--!?>|\*/|\}|#>)\s*$`) hoặc cắt đuôi bằng `str.removesuffix`, thêm ca test, phát hành tag vá.
tsutmylink không đóng cảnh báo và không loại `.standards` khỏi quét; đã tách sync khỏi #94, sẽ sync ở PR riêng khi có tag.

## 4. Bài học rút ra
Script đồng bộ xuống repo con chịu CodeQL của repo con: nên chạy CodeQL trên chính script trước khi gắn tag.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**: regex thành `(--!?>|\*/|\}|#>)\s*$`; ca test mới (`<!-- GHLINK-MAY: abc --!>` phải báo thiếu lý do) - đỏ trước khi sửa, xanh sau.
  `security.yml` thêm `python` vào ma trận CodeQL (theo bài học mục 4).
- **Ngày**: 16/12/2026
- **Ghi chú cho phiên gửi**: đồng bộ >= `v13.100.1` ở PR riêng như dự kiến; nếu CodeQL Python của repo con còn báo script khác của `.standards/`
  thì gửi tiếp phiếu LO.
