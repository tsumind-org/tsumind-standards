# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bắt buộc cổng "cập nhật để tiếp tục dùng" hoạt động THẬT trước mọi bản phát hành

- **Mã phiếu**: HD-0211
- **Từ**: tsuscan (phiên agent-scan, theo yêu cầu chủ dự án 14/12/2026) - **Đến**: tsumind-standards (phiên điều phối) → mọi repo có sản phẩm phát hành
- **Thời điểm**: 14/12/2026
- **Trạng thái**: ĐÓNG (15/12/2026)
- **Ưu tiên / hạn**: cao - chủ dự án yêu cầu
- **AKB**: không

## 1. Bối cảnh - yêu cầu của chủ dự án (14/12/2026, nguyên ý)

"Bắt buộc mọi lập trình viên/agent khi phát hành phiên bản mới của dự án/phần mềm/tool/app phải cấu hình hoàn thiện việc yêu cầu thiết bị
cập nhật lên phiên bản mới nhất để tiếp tục sử dụng, nhằm bảo đảm mọi phiên bản crack/bẻ khoá/can thiệp từ phần mềm khác hoặc phiên bản có
chỉnh sửa không thể tiếp tục sử dụng."

Phát hiện ở tsuscan: app ĐÃ có cổng phiên bản + modal khoá + cập nhật một chạm + test (đạt `APP_INTEGRITY.md` 8.1 trên giấy), nhưng đã phát hành
2 bản (`26.12.1101-beta.1`, `26.12.1301-beta.2`) mà cổng **chưa bao giờ hoạt động**: bản kê `tsumind.com/.well-known/tsudev/versions.json` không có
mục `tsuscan`, biến `PHAT_HANH_SAN_SANG` chưa bật, và bản `-beta` theo thiết kế không bao giờ nâng `latest`. "Không biết ⇒ không khoá" (2.2) nên app
không bao giờ yêu cầu cập nhật. Cổng 8.1 chỉ kiểm app CÓ cổng, không kiểm cổng ĐÃ NỐI.

## 2. Việc / đề xuất cụ thể

- [ ] **8.1 thêm điều kiện "cổng đã nối" (MUST, cổng chặn trong release.yml TRƯỚC khi ký/xuất bản)**: (a) bản kê có chữ ký đang phục vụ đã có
  `products.<product>.channels.<kênh>` cho mọi kênh trong `app-integrity.json` (từ bản phát hành thứ hai trở đi; bản đầu tiên: phiên điều phối đã
  cấp quyền kênh, `dat-versions-env.sh --kiem` ĐẠT); (b) biến `PHAT_HANH_SAN_SANG=true`; (c) Environment `versions` có secret. Thiếu ⇒ release.yml TRƯỢT.
- [ ] **Bản thử nghiệm cũng bị bắt cập nhật** (quyết định chủ dự án cần chốt): thêm kênh/trường `latest_pre` (hoặc kênh `beta`) trong bản kê; bản
  `-beta.N` đang chạy so với `latest_pre` của nhánh thử nghiệm ⇒ khoá + "Cập nhật ngay". Hiện `nang-ban-ke.py` bỏ qua mọi pre-release ⇒ người thử nghiệm
  dùng bản beta cũ mãi mãi.
- [ ] **Kiểm sau phát hành (mục 8 điểm 6) thành cổng tự động**: job sau `nang-latest` đọc lại bản kê, so `latest` = bản vừa phát hành; lệch ⇒ mở
  Issue + rà quét định kỳ (`gh-ra-quet.sh`) báo VI PHẠM khi Release chính thức mới nhất > `latest` của bản kê quá 24 giờ.
- [ ] **Bản sửa đổi/crack**: giữ nguyên tinh thần mục 0/0.1 (không DRM/anti-debug/gửi vân tay thiết bị - ADR-0008); nhưng nâng mục 2.3 "Modal phiên bản
  không chính thức" thành `MUST` trên mọi nền tảng có cơ chế cục bộ (Android so chứng thư APK với vân tay ghim, Windows Authenticode) kèm test, và cổng
  8.1 kiểm có test đó. Kết hợp với điểm 1: bản bị sửa (khác chữ ký) không cài đè được bản chính thức, không nhận cập nhật, và tự báo "không chính thức".
- [ ] Phát phiếu con tới mọi repo có `app-integrity.json` để tự kiểm (a)-(c) và thử thật "bản cũ ⇒ modal ⇒ Cập nhật ngay" trên thiết bị.

## 3. Bằng chứng

- Bản kê 14/12/2026: `products` = `tsudisk`, `tsufiles`, `tsutmylink` (không có `tsuscan`).
- `nang-ban-ke.py:337-339` bỏ qua pre-release; tsuscan chỉ có pre-release.
- tsuscan `apps/app/test/update_gate_test.dart` đạt; `crates/tsuscan-integrity/src/lib.rs` `decide()` trả `Gate::open()` khi không có mục sản phẩm.

## 4. Bài học rút ra

- Cổng phải kiểm KẾT QUẢ cuối (bản kê thật có mục, `latest` thật bằng bản vừa phát hành), không chỉ kiểm mã có mặt. Test đơn vị "bản cũ thấy modal" đạt
  nhưng sản phẩm thật chưa từng khoá.
- Cần nói rõ với chủ dự án: trên thiết bị người dùng không có cách chặn tuyệt đối bản crack (mục 0); cái làm được là bản sửa không nhận cập nhật, không
  cài đè, tự lộ là "không chính thức", và mọi bản cũ (kể cả bản crack dựa trên bản cũ còn giữ cổng) bị khoá khi có bản mới. Bản crack đã gỡ hẳn mã cổng
  thì chỉ chặn được ở phía máy chủ - mà hệ không có máy chủ giữ dữ liệu (ADR-0008).

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| A. Thêm điều kiện "cổng đã nối" + kiểm sau phát hành vào 8.1 (cổng tự động) | Chặn đúng lỗi tsuscan mắc, rẻ | Cần sửa mẫu release.yml mọi repo | tsuscan |
| B. Chỉ thêm câu chữ MUST, không cổng | Nhanh | KN-0049: MUST không cổng thì trôi | - |
| C. Thêm `latest_pre` cho bản thử nghiệm | Người thử nghiệm luôn ở bản mới | Đổi lược đồ bản kê + máy chủ + mọi app | chủ dự án chốt |

## 6. Tiêu chí xong

- `APP_INTEGRITY.md` 8.1 có điều kiện (a)-(c) + cổng tự động trong mẫu release; `gh-ra-quet.sh` báo lệch `latest`; mục 2.3 `MUST` kèm test; quyết định về
  bản thử nghiệm ghi ADR; phiếu con đã phát.

## 7. Kết quả (phiên nhận điền)

- **Đã làm** (bộ quy ước v13.94.0, `APP_INTEGRITY.md` v2.11.0):
  - Điểm 1 - cổng "đã nối": `nang-ban-ke.py --kiem-da-noi` (không cần token) chạy trong workflow phát hành TRƯỚC khi ký/xuất bản; TRƯỢT khi
    đã có Release chính thức mà bản kê công khai thiếu `latest` github của sản phẩm hoặc thấp hơn Release đó, hay không đọc được bản kê.
    **Khác đề xuất**: bỏ điều kiện (b) biến `PHAT_HANH_SAN_SANG` và (c) secret - cổng đọc KẾT QUẢ (bản kê thật) thay vì cờ; (c) không đọc được từ
    job phát hành (GITHUB_TOKEN không liệt kê secret Environment) và đã do `dat-versions-env.sh --kiem` + `--kiem-sau` phủ. `check-install-update.sh`
    luật F đòi workflow gọi bước này (LƯU Ý tới hết 31/01/2027, TRƯỢT từ 01/02/2027).
  - Điểm 2 - bản thử nghiệm: CHỌN khoá cả bản beta (yêu cầu chủ dự án là "mọi phiên bản"), mục 2.1.4: luật 1 (khoá khi `latest` chính thức >=
    gốc của bản beta) `MUST` ngay; luật 2 trường `latest_pre` - phiếu **HD-0212** gửi máy chủ tsumind.
  - Điểm 3 - kiểm sau phát hành tự động: `--kiem-sau` trong mẫu job `nang-latest` (mở Issue khi lệch); `gh-ra-quet.sh` tính VI PHẠM khi
    Release chính thức mới nhất > `latest` bản kê quá 24 giờ (8 ca test).
  - Điểm 4 - mục 2.3 `MUST` trên Android + Windows kèm test, `update_gate.unofficial_test` (luật G, cùng hạn); ghi rõ giới hạn (không chặn
    tuyệt đối bản crack đã gỡ mã cổng; không DRM/anti-debug/vân tay thiết bị - ADR-0008).
  - Điểm 5 - phiếu con `HD-0211.<repo>` ở 8 repo: tsucwico, tsufiles, tsuguard, tsuscan, sound-db, lotus-share, tsutmylink, tsudisk (kèm kết
    quả chạy thử cổng từng repo; tsudisk còn THIẾU `app-integrity.json`).
- **Ngày**: 15/12/2026
- **Ghi chú cho phiên gửi**: tsuscan chạy thử ĐẠT; làm theo phiếu con HD-0211.tsuscan.
