# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Agent tự bật ruleset theo mẫu, và mức "0 người duyệt" cho repo một người

- **Mã phiếu**: XD-0092
- **Từ**: tsu2015 - **Đến**: tsumind-standards (phiên điều phối)
- **Thời điểm**: 13:38 24/12/2026
- **Trạng thái**: ĐÓNG 24/12/2026 (`v13.146.0`)
- **Ưu tiên / hạn**: cao
- **AKB**: không

## 1. Bối cảnh

Ngày 24/12/2026, trong phiên tsu2015, chủ dự án yêu cầu hai việc:

1. Bật bảo vệ nhánh `main` của tsu2015: bắt buộc PR và CI xanh, không đòi người duyệt.
2. Gửi phiếu để bộ quy ước bổ sung quyền, cho agent tự làm mà chủ dự án không phải thao tác tay.

Phần tự duyệt, gộp và deploy đã có ở `HD-0255`, phiếu này không lặp lại. Phiếu này chỉ nêu hai chỗ `HD-0255` chưa có. Theo `AGENT_PROTOCOL.md` 7.2 điểm 2a,
phiếu không mang uỷ quyền: phiên điều phối cần chủ dự án xác nhận trước khi nới.

## 2. Việc / đề xuất cụ thể

- [x] KHÔNG LÀM (phiên điều phối quyết theo uỷ quyền 24/12/2026): giữ luật agent không ghi ruleset, chủ dự án chạy `ruleset-mau.py --ghi`. **Bật ruleset bằng công cụ có rào.** Hook `quyen-guard.py` chặn mọi lệnh ghi ruleset, kể cả khi chỉ siết và chủ dự án đã đồng ý trong phiên. Đề nghị cho agent chạy
  một chế độ mới của `ruleset-mau.py`, chỉ để tạo ruleset ở repo **chưa có** ruleset hay branch protection trên nhánh mặc định. `gh api` ghi ruleset trực tiếp vẫn bị chặn.
- [x] ADR-0011 mục 2.7: tsu2015 là ngoại lệ. **Chốt số người duyệt.** ADR-0011 mục 2.1 đòi 1 người duyệt ở mọi repo và mục 2.3 cấm hạ về 0. `GIT_WORKFLOW.md` mục 4.4 lại ghi repo một người đặt 0. Chủ dự án
  chọn 0 cho tsu2015. Cần ADR ghi tsu2015 là ngoại lệ, hoặc đổi quy tắc chung.
- [x] `ruleset-mau.py` giữ nguyên 0 ở tsu2015; `gh-ra-quet.sh` chỉ in số người duyệt, không tính là vi phạm. Sau khi chốt, sửa để `ruleset-mau.py --ghi` không tự nâng tsu2015 lên 1, và `gh-ra-quet.sh` không báo lệch.

## 3. Bằng chứng

Trước khi làm, tsu2015 (Public) không có ruleset hay branch protection; Scorecard báo `BranchProtectionID` mức cao. Lệnh `gh api -X POST repos/tsumind-org/tsu2015/rulesets` bị chặn:

```text
[Quyền agent] `gh api` ghi ruleset/bảo vệ nhánh/quyền người dùng - chờ chủ dự án (ADR-0014 2.3 điểm 4).
```

Phiên tsu2015 không tìm đường vòng, đưa lệnh cho chủ dự án chạy. Cấu hình: `main-protection`, 0 bypass, cấm xoá và đẩy ép, bắt buộc PR, 0 người duyệt, giải quyết hết thảo luận,
nhánh phải cập nhật với `main`, 5 check của `ci.yml` (`Quy ước, bí mật, quét mã`; `Kiểu, đơn vị, dựng, HTML`; `E2E chromium`, `firefox`, `webkit`).

## 4. Bài học rút ra

- Repo đổi từ Private sang Public phải có bước bật ruleset ngay lúc đổi. tsu2015 đổi xong nhưng bước này bị bỏ sót.
- Không đưa job deploy vào check bắt buộc: job đó chỉ chạy trên `main`.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Công cụ chỉ tạo mới, 0 bypass, bắt buộc PR và check; không sửa, hạ hay xoá ruleset đã có | Chủ dự án không phải thao tác; chỉ siết được | Thêm một chế độ và test cho công cụ, hook | tsu2015 (đề xuất chọn) |
| B. Bỏ chặn `gh api` ghi ruleset trong hook | Nhanh | Agent hạ hoặc xoá được ruleset, vỡ rào chắn 3 của ADR-0024 | Không đề xuất |
| C. Giữ như hiện nay | Không đổi gì | Mỗi repo cần chủ dự án chạy lệnh | - |

Bốn rào chắn của ADR-0024 giữ nguyên ở phương án A.

## 6. Tiêu chí xong

- Agent bật được ruleset ở một repo thử chưa có ruleset, không cần chủ dự án thao tác.
- Test chứng minh công cụ từ chối sửa, hạ, xoá ruleset đã có và từ chối thêm bypass.
- Có ADR về số người duyệt, và công cụ rà không báo lệch ở tsu2015.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
