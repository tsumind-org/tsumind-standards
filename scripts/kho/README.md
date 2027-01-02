# Kho khoá ký, token, cấu hình trên OneDrive (`tsu-kho`)

Quyết định và ranh giới: [ADR-0060](../../docs/adr/0060-kho-khoa-ma-hoa-tren-onedrive.md). Quy tắc bắt buộc: `docs/SECURITY_BASELINE.md` mục 12.15.

## 1. Cài một lần mỗi máy

Cần `age`, `ssh-keygen` và `openssl`. `<age1...>` là khoá **công khai** của bản sao lưu, `sao-luu-khoa-ky.sh --cai-dat` in ra; chủ dự án giữ khoá riêng của nó ở ngoài máy.

```bash
bash scripts/kho/cai-kho.sh
tsu-kho cai-dat --goc "/mnt/c/Users/<user>/OneDrive/TsuMIND-kho-khoa" --chu <age1...>
```

Máy thứ hai trở đi: lệnh trên in khoá công khai của máy (in lại bất cứ lúc nào bằng `tsu-kho khoa-may`). Ở **mỗi** máy kia chạy `tsu-kho them-may <tên> "<khoá công khai>"`, và ngược lại. Lấy khoá công khai từ chính phiên trên máy đó;
`MUST NOT` lấy từ tệp để sẵn trên OneDrive.

`them-may` cho máy kia **mở được mọi mục** máy này cất từ lúc đó. Chỉ cần dùng mục máy kia ghi, không muốn cho nó mở mục của mình thì thêm `--chi-ky`. Chủ dự án chốt 02/01/2027: `dell` mở được mục của cả bốn máy; `lm`, `vp`, `asus` chỉ mở mục của mình và mục của dự án máy đó đang làm. Chưa có lệnh cho mở riêng từng mục, nên ở `dell` và giữa ba máy kia với nhau dùng `--chi-ky`.
`--chi-ky` chỉ có hiệu lực ở máy chạy lệnh: **mọi máy mở được mục đều phải đặt** cho máy đó, không thì `cat-lai` ở máy còn lại sẽ mở mục cho nó. Bản `tsu-kho` trước `v13.200.0` không có lựa chọn này: chạy lại `bash scripts/kho/cai-kho.sh` trước.

Mục do máy `--chi-ky` ghi thì sửa và `cat-lai` **ở chính máy đó**. Cất từ máy khác làm máy đó mất quyền mở mục của mình, nên lệnh từ chối; chỉ thêm `--thay-may` khi máy đó hỏng hoặc thôi dùng mục.

Đổi từ `--chi-ky` sang mở được: `go-may` rồi `them-may` lại; mục có bản mới nhất do máy đó ghi thì `cat-lai --thay-may` TRƯỚC khi gỡ. Mục cất trước khi tin nhau thì máy mới chưa mở được: ở máy mở được chạy `tsu-kho cat-lai <mục>`.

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

# Dùng: tệp nằm ở $KHO_VAO, biến cất bằng --bien hoặc trong tệp .env của mục được nạp vào môi trường
tsu-kho chay tsumind-org/tsulich/ky-phat-hanh/android-upload -- bash tools/ky-apk.sh
```

Trước khi nạp khoá vào CI hay ký lần đầu, đối chiếu với sản phẩm đã phát hành (`SECURITY_BASELINE.md` 12.15 điểm 13). Hai lệnh này chỉ in phần công khai:

```bash
# Dấu vân tay, suy từ khoá riêng trong mục
tsu-kho van-tay tsumind-org/tsulich/ky-cap-nhat/tauri-updater

# So với khoá công khai: 0 khớp, 1 lệch, 2 không kiểm được
tsu-kho doi-chieu tsumind-org/tsulich/ky-cap-nhat/tauri-updater --cong-khai app/src-tauri/tauri.conf.json
```

`--cong-khai` nhận tệp `.pub` của minisign, `tauri.conf.json`, chứng chỉ PEM, hoặc kết quả `keytool -printcert -jarfile` và `apksigner verify --print-certs` đã ghi ra tệp.
APK chỉ ký từ khuôn v2 trở lên thì dùng `apksigner`. Keystore kiểu JKS cũ và khoá riêng dạng PEM chưa đọc được (mã 2): kiểm bằng `keytool`, `openssl`.
Lệnh thấy khoá minisign, keystore PKCS12, JKS và PEM, kể cả khi ghi base64 trong `.env` hay JSON; mục có hai khoá khác nhau ra mã 2. Cách đóng gói khác (tệp nén, mã hoá riêng) thì lệnh không thấy, nên mỗi mục `SHOULD` chỉ chứa một khoá. Dòng `KHỚP` ghi tên tệp: phải ký bằng đúng tệp đó.

- Lệnh sau `--` phải là công cụ thật (ký, dựng, triển khai). Lệnh chỉ để xem nội dung bị từ chối.
- Mục đã có thì `tao` và `cat` từ chối, để không ai vô tình thay khoá. Thay thật thì thêm `--ban-moi`; khoá của sản phẩm đã phát hành thì chủ dự án quyết.
- Tệp `.env` được cất nguyên vẹn. Khi `chay`, biến điều khiển tiến trình (`*_BASE_URL`, `*_PROXY`, `*PATH`, `*_OPTIONS`...) và cách viết mơ hồ (nhiều dòng, chú thích cuối dòng, `$`, `\`, nháy lồng nhau) không được nạp vào môi trường, có báo tên hoặc số dòng;
  công cụ cần các biến đó thì đọc `$KHO_VAO/.env`.
- Ghi tên mục (không ghi giá trị) vào `AGENTS.md` của repo để phiên sau biết.

## 3. Kiểm và khôi phục

- `tsu-kho kiem`: mọi bản còn chữ ký đúng, không mục nào mất, không có tệp rõ, tệp lạ hay liên kết trong kho. Dòng LƯU Ý là bản cất trước khi máy này được tin. Lệnh chỉ thấy thư mục trên máy; biểu tượng OneDrive cho biết tệp đã tải lên chưa.
- **Máy hỏng, vẫn ở trong tay mình**: chờ OneDrive đồng bộ xong, ở các máy còn lại chạy `tsu-kho cat-lai <mục>` (máy đó là `--chi-ky` thì thêm `--thay-may`) cho mục có bản mới nhất do máy đó ghi (xem `liet-ke`), rồi `tsu-kho go-may <tên>`.
- **Máy bị mất, bị trộm hoặc không rõ ở đâu**: `tsu-kho go-may <tên>` **trước**. Bản máy đó ghi thì không dùng nữa, kể cả bản có vẻ đúng: lấy lại từ nguồn khác rồi `cat --ban-moi`, và xoay mọi token máy đó mở được.
  `MUST NOT` chạy `cat-lai` ở ca này, vì nó đổi bản do kẻ gian ghi thành bản có chữ ký của máy bạn.
- Sau khi gỡ mà bản cũ của máy đó mới đồng bộ về thì mục bị kẹt ("chưa được tin"). Chỉ khi chắc bản đó do máy thật ghi trước khi mất: `them-may` lại với **khoá công khai cũ**, rồi `go-may` lần nữa.
- **Khoá khôi phục** ([ADR-0073](../../docs/adr/0073-khoa-khoi-phuc-o-ngan-rieng.md)): lấy từ ngăn riêng trên Bitwarden, không được thì từ bản mã hoá trong kho. Agent tự chạy được; mỗi lần ghi vào `~/.local/state/tsumind/khoi-phuc-nhat-ky.tsv` trước khi lấy.

  ```bash
  tsu-kho dien-tap --ly-do "diễn tập tháng 01/2027"      # mở thử mọi mục trong bộ nhớ, không in nội dung, không đổi gì
  tsu-kho khoi-phuc <mục> --ly-do "..."                  # cất lại mục để máy này mở được bằng khoá của nó; --tat-ca cho cả kho
  tsu-kho cat-khoi-phuc --ly-do "..."                    # đưa bản mã hoá của khoá khôi phục vào kho, chỉ máy này mở được
  tsu-kho doi-chu <age1...> --ly-do "..."                # đổi khoá nhận, chỉ khi khớp khoá trong ngăn; sau đó `cat-lai` từng mục
  ```

  Thêm `--nguon bitwarden` hoặc `--nguon onedrive` để thử riêng một nơi. Mục của khách (`xanuicam`) chỉ mở khi gọi đích danh.
- **Máy mới khi không còn máy nào**, đúng thứ tự:
  1. 👤 Chủ dự án tạo access token `may-khoi-phuc` cho máy đó rồi chạy `tsu-kv dat-khoa may-khoi-phuc`. Agent cài `tsu-kho` (mục 1).
  2. `tsu-kho them-may <tên> "<khoá công khai>"` cho từng máy đã ghi vào kho, trừ máy bị mất, bị trộm hoặc nghi lộ: máy đó thì `them-may <tên> "<khoá công khai>" --chi-ky` rồi `go-may <tên>` ngay, trước khi cất mục nào. Máy mới `MUST NOT` lấy lại tên của máy đó. Nhờ vậy số bản đi tiếp được mà nội dung máy đó ghi không được dùng; mục có bản mới nhất do nó ghi thì lấy lại từ nguồn khác rồi `cat --ban-moi`. Khoá lấy ở `inventory/khoa-may.tsv` của `tsumind-infra` hoặc bản giấy, `MUST NOT` lấy từ OneDrive. Máy khác `dell` thì thêm `--chi-ky`, nếu không máy đó mở được mọi mục cất về sau (`SECURITY_BASELINE.md` mục 12.15 điểm 6). Thiếu máy nào thì `khoi-phuc` dừng và nêu tên. `--thieu-may` bỏ qua bước dừng này, nhưng mục có bất kỳ bản nào của máy chưa tin sẽ trượt; máy thôi dùng mà còn bản trong kho thì vẫn nên `them-may ... --chi-ky`.
  3. Máy mới dùng đúng tên của máy hỏng: `tsu-kho them-may <tên> "<khoá công khai CŨ>" --khoa-cu` để nhận các bản máy cũ đã ghi. Máy khác đang chạy: `go-may <tên>`, `them-may` với khoá mới (giữ `--chi-ky` nếu trước đó có), rồi cũng `--khoa-cu`. `MUST NOT` dùng khi máy bị mất, bị trộm hoặc nghi lộ.
  4. `tsu-kho khoi-phuc --tat-ca --ly-do "..."`. Mục do máy `--chi-ky` ghi sẽ trượt và đòi `--thay-may`: máy đó còn chạy thì để nó tự cất lại; chỉ thêm `--thay-may` khi máy đó hỏng hoặc thôi dùng mục. Còn máy `--chi-ky` nào đang chạy thì `MUST NOT` ghép `--tat-ca` với `--thay-may`, chạy `khoi-phuc <mục> --thay-may` cho từng mục. Máy mới không biết kho từng có bản nào mới hơn: mục có dấu `(*)` thì so số bản với `liet-ke` ở máy còn chạy, hoặc thùng rác OneDrive, trước khi dùng.
  5. Ở máy khác đang chạy: `them-may` khoá của máy mới (kèm `--chi-ky`, trừ khi máy mới là `dell`), nếu không thì không dùng được bản vừa cất lại.
- 👤 Bitwarden và kho cùng không dùng được: chủ dự án mở bằng bản giấy, trong terminal riêng, không bung ra ổ Windows:

  ```bash
  mkdir -m 700 ~/khoi-phuc && age -d -i <tệp khoá khôi phục> <tệp .tar.age> | tar -xf - -C ~/khoi-phuc
  ```

  Cách này chỉ cần `age` và khoá khôi phục, không cần `tsu-kho`.
