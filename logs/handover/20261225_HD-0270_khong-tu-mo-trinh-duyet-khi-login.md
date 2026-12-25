# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Lệnh login trong WSL không tự mở trình duyệt

- **Mã phiếu**: HD-0270
- **Từ**: phiên máy DELL (chủ dự án giao) - **Đến**: phiên điều phối `tsumind-org/tsumind-standards`
- **Thời điểm**: 25/12/2026
- **Trạng thái**: ĐANG XỬ LÝ
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Máy DELL có `export BROWSER="/mnt/c/Windows/explorer.exe"` trong `~/.bashrc`. Mỗi lần `gh auth login` hay `claude login`, Windows mở thư mục Documents thay vì trang đăng nhập.
Chủ dự án muốn lệnh login chỉ đưa liên kết, rồi tự dán vào đúng trình duyệt của tài khoản. Điều này khớp với việc tách trình duyệt theo tài khoản (HD-0260, HD-0262):
trình duyệt mặc định của Windows chỉ có một, nên tự mở rất dễ đăng nhập nhầm tài khoản.

## 2. Việc / đề xuất cụ thể

- [x] Thêm `scripts/mo-trinh-duyet` (mã ở mục 3) kèm test: liên kết có `?`/`&` giữ nguyên; từ chối `file:`, `javascript:`, chuỗi rỗng, khoảng trắng, xuống dòng; clipboard hỏng vẫn hiện liên kết.
- [x] `docs/MACHINE_REBUILD.md`: thêm bước cài script vào `~/.local/bin` (755) và đặt `BROWSER` trong `~/.bashrc` **trước** bước 4 (`gh auth login`); nhắc lại ở mục 14 và mục 20.
- [x] Quy ước: `MUST NOT` dùng `explorer.exe` làm `BROWSER` hoặc để mở liên kết. `scripts/mau-giao-dien.sh` dùng nó để mở **tệp** thì không bị lỗi này.
- [x] Quy ước: khi hướng dẫn chủ dự án đăng nhập, agent ghi rõ dán liên kết vào trình duyệt nào, theo danh sách hồ sơ trên máy.
- [ ] Kiểm `BROWSER` ở `TSUMIND-DEV` và laptop LM; máy nào đặt `explorer.exe` thì đổi như máy DELL.

## 3. Bằng chứng

Đo trên máy DELL 25/12/2026, đếm cửa sổ Explorer mới sau mỗi lần gọi:

| Gọi `explorer.exe` với | Kết quả |
|---|---|
| `https://example.com/` | không mở Documents |
| `https://example.com/?a=1` | mở Documents |
| `https://example.com/?a=1&b=2` | mở Documents |

Sau khi đổi: `gh search repos thu --web` hiện và chép đúng liên kết, không cửa sổ Explorer nào mở. Chưa thử một lượt `gh auth login` hay `claude login` trọn vẹn.

`~/.bashrc`:

```bash
export BROWSER="$HOME/.local/bin/mo-trinh-duyet"  # chỉ hiện + chép liên kết login, không tự mở trình duyệt
```

`~/.local/bin/mo-trinh-duyet`:

```bash
#!/usr/bin/env bash
# mo-trinh-duyet <liên kết> - dùng làm $BROWSER trong WSL.
# KHÔNG tự mở trình duyệt: hiện liên kết và chép vào clipboard Windows, để người dùng dán vào đúng trình duyệt của tài khoản.
# Không dùng explorer.exe làm $BROWSER: địa chỉ có "?a=b" làm nó mở thư mục Documents.
# Thông báo ra stderr để không lẫn vào kết quả của lệnh gọi. Mã thoát: 0 đã hiện liên kết, 2 tham số không phải http(s).
set -u
CLIP=${TSU_CLIP:-/mnt/c/Windows/System32/clip.exe}
url=${1:-}
case "$url" in
  http://?*|https://?*) ;;
  *) echo "mo-trinh-duyet: chỉ nhận liên kết http:// hoặc https://" >&2; exit 2 ;;
esac
if [[ $# -ne 1 || $url =~ [[:space:][:cntrl:]] ]]; then
  echo "mo-trinh-duyet: liên kết có khoảng trắng hoặc ký tự lạ, không nhận" >&2; exit 2
fi
if printf '%s' "$url" | timeout 5 "$CLIP" >/dev/null 2>&1; then
  ghi="Đã chép liên kết. Dán vào trình duyệt của đúng tài khoản:"
else
  ghi="Chưa chép được vào clipboard. Tự sao chép liên kết này:"
fi
printf '\n%s\n%s\n\n' "$ghi" "$url" >&2
```

## 4. Bài học rút ra

- An toàn: không tự mở thì không kém an toàn hơn, và bớt nguy cơ cấp quyền nhầm tài khoản. Bước đăng nhập vẫn diễn ra trên trang của nhà cung cấp.
- Chỉ dán liên kết do lệnh **mình vừa chạy** in ra, và nhìn tên miền trước khi đăng nhập. Không mở liên kết hay nhập mã do người khác gửi. Không gửi liên kết đăng nhập đang dở cho ai.
- Giới hạn: chỉ có tác dụng với công cụ đọc `BROWSER`. Công cụ tự gọi PowerShell để mở trình duyệt (một số CLI Node) có thể vẫn mở trình duyệt mặc định.
- Script ghi đè clipboard hiện có, và liên kết nằm lại trong lịch sử Win+V nếu tính năng đó bật.
- Terminal đang mở giữ giá trị cũ: phải mở lại, kể cả phiên trong tmux.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Hiện và chép liên kết (chọn) | Đúng tài khoản; dùng chung cho mọi trình duyệt | Thêm một lần dán | Chủ dự án |
| Mở trình duyệt mặc định đúng cách | Ít thao tác | Luôn vào một tài khoản, dễ cấp quyền nhầm | Loại |
| Hỏi chọn trình duyệt mỗi lần | Không phải dán | Lệnh gọi thường không cho nhập; phải giữ danh sách hồ sơ ở hai nơi | Loại |
| Bỏ trống `BROWSER` | Không cần script | Mỗi công cụ xử lý một kiểu, có thể báo lỗi hoặc tự tìm trình duyệt khác | Loại |

## 6. Tiêu chí xong

- Script và test nằm trong bộ quy ước, `MACHINE_REBUILD.md` có bước cài trước bước đăng nhập đầu tiên.
- Ba máy không còn đặt `BROWSER` là `explorer.exe`.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: `v13.157.0`, script kèm 16 ca test, chỉ nhận ASCII in được (bản ở mục 3 để lọt U+202E, U+009B: máy `dell` cài lại từ `scripts/`), mục 20.1. `TSUMIND-DEV` không đặt `BROWSER` nên không có gì phải đổi.
- **Còn lại**: laptop LM kiểm `BROWSER` và cài script.
- **Ngày**: 25/12/2026
- **Ghi chú cho phiên gửi**:
