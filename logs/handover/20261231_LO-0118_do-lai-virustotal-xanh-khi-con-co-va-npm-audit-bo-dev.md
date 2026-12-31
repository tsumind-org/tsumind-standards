# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Đo lại VirusTotal xanh dù còn cờ; npm audit bỏ sót gói dev

- **Mã phiếu**: LO-0118
- **Từ**: tsumind-org/tsufiles - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 08:23 31/12/2026
- **Trạng thái**: XONG
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Hai cổng kiểm cho kết quả yên tâm hơn thực tế, gặp khi tsufiles làm HD-0322 và xử lý lượt rà sâu 31/12.

## 2. Việc / đề xuất cụ thể

- [x] `DISTRIBUTION_TRUST.md` mục 3.2 viết workflow `virustotal-do-lai.yml` "đỏ khi còn cờ", nhưng mã ở `f212c03f` chỉ cảnh báo và đặt `flagged=true`,
      job vẫn xanh. Chọn một: sửa câu trong chuẩn, hoặc cho job đỏ khi còn cờ. Đề xuất cho job đỏ, vì lượt chạy tay ít người đọc bảng.
- [x] Website tĩnh khai mọi gói là `devDependencies` thì `npm audit --omit=dev` không soát gói nào mà vẫn xanh. Đề xuất chuẩn yêu cầu bỏ
      `--omit=dev` khi `dependencies` rỗng, hoặc báo đỏ khi số gói được soát bằng 0.

## 3. Bằng chứng

- Chú thích đầu `virustotal-do-lai.yml` cũng ghi "Job XANH nghĩa là đo xong, KHÔNG có nghĩa là hết cờ"; cuối script chỉ `exit 1` khi có tệp chưa đo được.
- tsufiles `.github/workflows/website.yml:42` chạy `npm audit --omit=dev --audit-level=high` và xanh, trong khi `ws` 8.23.1 có lỗ hổng, chỉ lượt rà sâu
  `gh-ra-quet.sh` mới thấy (đã vá ở tsufiles #475).

## 4. Bài học rút ra

- Cổng soát phải in số đối tượng đã soát; soát 0 đối tượng không được coi là đạt.

## 5. Phương án và lý do

Không áp dụng (không xung đột).

## 6. Tiêu chí xong

- Chuẩn và workflow đo lại nói cùng một điều; chuẩn nêu rõ cách soát website chỉ có `devDependencies`.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `virustotal-do-lai.yml` đỏ khi còn cờ hoặc đo hỏng (`tsumind-org/.github` #26); `DISTRIBUTION_TRUST.md` mục 3.2 khớp theo. `SECURITY_BASELINE.md` mục 4.3: soát 0 gói không coi là đạt,
  bỏ `--omit=dev` khi `dependencies` rỗng (`v13.185.2`). `tsufiles` cần nâng SHA ghim của workflow đo lại và sửa `website.yml:42`.
- **Ngày**: 31/12/2026
