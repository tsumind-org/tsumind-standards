# Kho khoá ký, token, cấu hình trên OneDrive (`tsu-kho`)

Quyết định và ranh giới: [ADR-0060](../../docs/adr/0060-kho-khoa-ma-hoa-tren-onedrive.md). Quy tắc bắt buộc: `docs/SECURITY_BASELINE.md` mục 12.15.

## 1. Cài một lần mỗi máy

Cần `age` và `ssh-keygen`. `<age1...>` là khoá **công khai** của bản sao lưu, `sao-luu-khoa-ky.sh --cai-dat` in ra; chủ dự án giữ khoá riêng của nó ở ngoài máy.

```bash
bash scripts/kho/cai-kho.sh
tsu-kho cai-dat --goc "/mnt/c/Users/<user>/OneDrive/TsuMIND-kho-khoa" --chu <age1...>
```

Máy thứ hai trở đi: lệnh trên in khoá công khai của máy. Ở **mỗi** máy kia chạy `tsu-kho them-may <tên> "<khoá công khai>"`, và ngược lại. Lấy khoá công khai từ chính phiên trên máy đó;
`MUST NOT` lấy từ tệp để sẵn trên OneDrive. Mục cất trước khi tin nhau thì máy mới chưa mở được: cất lại bằng `--ban-moi`.

## 2. Dùng hằng ngày

Tên mục: `<owner>/<repo>/<loại>/<tên>`; loại là `ky-phat-hanh`, `ky-cap-nhat`, `token`, `cau-hinh`, `du-lieu`.

```bash
# Xem đã có gì trước khi tạo mới
tsu-kho liet-ke tsumind-org/tsulich

# Tạo khoá mới và cất ngay: lệnh ghi khoá vào $KHO_RA (bộ nhớ tạm), công cụ mã hoá rồi xoá
tsu-kho tao tsumind-org/tsulich/ky-cap-nhat/tauri-updater -- bash tools/tao-khoa-updater.sh

# Cất tệp có sẵn (tệp gốc giữ nguyên)
tsu-kho cat tsumind-org/tsulich/ky-phat-hanh/android-upload upload.jks key.properties

# Cất một token từ stdin
<lệnh in token ra stdout> | tsu-kho cat tsumind-org/tsulich/token/cloudflare-pages --bien CLOUDFLARE_API_TOKEN

# Dùng: tệp nằm ở $KHO_VAO, biến trong tệp .env của mục được nạp vào môi trường
tsu-kho chay tsumind-org/tsulich/ky-phat-hanh/android-upload -- bash tools/ky-apk.sh
```

- Lệnh sau `--` phải là công cụ thật (ký, dựng, triển khai). Lệnh chỉ để xem nội dung bị từ chối.
- Mục đã có thì `tao` và `cat` từ chối, để không ai vô tình thay khoá. Thay thật thì thêm `--ban-moi`; khoá của sản phẩm đã phát hành thì chủ dự án quyết.
- Ghi tên mục (không ghi giá trị) vào `AGENTS.md` của repo để phiên sau biết.

## 3. Kiểm và khôi phục

- `tsu-kho kiem`: mọi mục còn chữ ký đúng, giải mã được, không có tệp rõ hay tệp lạ trong kho. Lệnh chỉ thấy thư mục trên máy; biểu tượng OneDrive cho biết tệp đã tải lên chưa.
- 👤 Mất máy: ở máy mới, chủ dự án mở bằng khoá khôi phục, trong terminal riêng, không bung ra ổ Windows:

  ```bash
  mkdir -m 700 ~/khoi-phuc && age -d -i <tệp khoá khôi phục> <tệp .tar.age> | tar -xf - -C ~/khoi-phuc
  ```

- Chỉ cần `age` và khoá khôi phục, không cần `tsu-kho`.
