# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Bảng màu sản phẩm `swico` lệch logo mới

- **Mã phiếu**: XD-0058
- **Từ**: `tsumind-org/tsuswico` (phiên tsuswico-41) - **Đến**: `tsumind-org/tsumind-standards`
- **Thời điểm**: 19:45 12/12/2026
- **Trạng thái**: ĐÃ XONG
- **Ưu tiên**: thường

## 1. Bối cảnh

Chủ dự án giao logo mới cho TsuSwico 12/12/2026: chú cú **xanh dương** (màu chủ đạo đo trên master trong suốt: `#046FCE`).
`tokens/products/swico.json` vẫn gieo từ logo CŨ (`seed.hex #2A323B`, `source: assets/brand/source/logo-swico.png` - tệp đã gỡ,
ghi chú "chọn vàng hổ phách của con dấu bản quyền", `hue 68`). Website `swico.tsumind.com` và og-image vì thế dùng nhấn **hổ phách**
cạnh logo xanh.

## 2. Việc đề nghị (repo bộ quy ước - repo sản phẩm KHÔNG sửa `.standards/`)

- [ ] Gieo lại `tokens/products/swico.json` từ logo mới: `seed.source` = `assets/brand/source/logo-tsuswico.png`, `seed.hex` ~ `#046FCE`
      (hoặc chủ dự án chọn giữ hổ phách làm màu nhấn bổ trợ - khi đó chỉ sửa `seed.source` + ghi chú).
- [ ] Phát hành bản vá; repo tsuswico đồng bộ ở Phase đồng bộ bộ quy ước kế tiếp (đang ở 10.7.0, phiếu HD-0099/HD-0120/HD-0156).

## 3. Bằng chứng

- Repo tsuswico nhánh `brand/logo-cu-tsuswico`: `assets/brand/README.md`, ảnh chụp `docs/brand/anh-chup/dau-trang-1280-toi.png`
  (logo xanh, nút + chữ nhấn hổ phách).

## 4. Bài học rút ra

- Bảng màu sản phẩm gieo từ logo ⇒ đổi logo phải kéo theo gieo lại màu; nên có dòng kiểm `seed.source` tồn tại trong repo sản phẩm.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**: Gieo lại `swico` từ logo xanh `#046FCE` (hue 253,5), phát hành 13.88.1; tsuswico đồng bộ ở Phase kế.
- **Ngày**: 12/12/2026
