# tsb - agent điều khiển Edge ở hồ sơ riêng để nộp duyệt

Dùng cho Play Console, Partner Center, Search Console, Bing Webmaster, trang cài đặt GitHub trên máy Windows + WSL. Quy trình nộp: [`STORE_SUBMISSION.md`](../../docs/STORE_SUBMISSION.md)
mục 2-3. Điều kiện của hồ sơ trình duyệt và cổng gỡ lỗi: [`SECURITY_BASELINE.md`](../../docs/SECURITY_BASELINE.md) mục 12.14.

## 1. Cài (một lần mỗi máy)

Cần Node.js bản Windows (`winget install OpenJS.NodeJS.LTS`), rồi:

```bash
scripts/trinh-duyet-nop/tsb.sh cai-dat
```

Lệnh cài `playwright-core` đúng bản trong `package-lock.json` vào `%LOCALAPPDATA%\tsumind-nop-duyet`, không tải trình duyệt.
Kiểm rào chắn trên Edge thật, chỉ với hồ sơ `agent` trống, chưa đăng nhập (`close` xoá hồ sơ; dòng kết quả phải là `ĐẠT`):

```bash
cd scripts/trinh-duyet-nop
./tsb.sh open agent search --as thu
./tsb.sh run agent ./thu-rao-chan.cjs --as thu
./tsb.sh close agent --as thu
```

## 2. Dùng

```bash
tsb.sh open chu-so-huu search --as <phiên>      # mở Edge, 👤 tự đăng nhập
tsb.sh fields chu-so-huu --as <phiên>           # liệt kê ô nhập đang hiện
tsb.sh run chu-so-huu <bước.cjs> --as <phiên>   # chạy một tệp bước
tsb.sh close chu-so-huu --as <phiên>            # 👤 đăng xuất xong: đóng Edge, xoá hồ sơ
tsb.sh status
```

Còn hồ sơ `chu-so-huu` của phiên trước thì `open` từ chối: chạy `close` trước (được khi khoá đã quá 45 phút).

Tệp bước:

```js
module.exports = async ({ page, ctx, tsb }) => {
  await page.getByRole('textbox', { name: 'Tên ứng dụng' }).fill('TsuLich');
  return { log: await tsb.fields() }; // đọc lại để đối chiếu với tệp hồ sơ
};
```

- Tài khoản: `chu-so-huu`, `agent`. Nền tảng: `play`, `partner`, `search`, `bing`, `github`, `wdsi` (nộp báo nhầm Microsoft Defender). Sửa danh sách ở `profiles.json`.
- Mỗi tài khoản một phiên một lúc (khoá 45 phút, gia hạn mỗi lần chạy). Phiên khác đang giữ thì nhắn phiên đó.
- Nhật ký và ảnh chụp ở `%LOCALAPPDATA%\tsumind-nop-duyet\logs`. Ảnh có thể chứa thông tin cá nhân: không đưa vào repo khi chưa che.
  `close` xoá ảnh quá 7 ngày, nhật ký quá 90 ngày, tệp bước quá 1 ngày.
- Mã thoát: `0` xong, `1` bước lỗi, `2` sai cách gọi hoặc bị khoá, `3` có nút bị chặn.

## 3. Rào chắn

- Chặn nút, liên kết (chuột và phím Enter, phím cách, kể cả trong iframe) gửi duyệt, phát hành, xoá, mời người dùng, thanh toán, tạo khoá, thu hồi, chuyển quyền sở hữu. Được phép bấm theo `STORE_SUBMISSION.md` mục 3.2
  thì thêm `--allow "<nhãn nguyên văn>"` cho đúng lần chạy đó.
- Chặn theo chữ đầu của nhãn nên có lúc chặn nhầm mục thường, ví dụ "Phát hành có quản lý": xem lại rồi dùng `--allow`.
- Chỉ mở `https` và tên miền đã khai của nền tảng đang làm; bị máy chủ chuyển hướng ra ngoài thì về trang trống.
- Ở trang đăng nhập của Google, Microsoft, GitHub: từ chối `run`, `fields`, `shot`. Trang khác có ô mật khẩu, hoặc ô khai báo là mã xác minh (`one-time-code`), hoặc không kiểm được: không đọc, không chụp.
- Nhật ký và thông báo lỗi bỏ tham số của địa chỉ.
- Từ chối tệp bước đọc cookie, bộ nhớ trình duyệt, tự chụp ảnh (dùng `tsb.shot()`), nạp tệp bước khác hoặc tắt rào chắn.
- `close` luôn xoá hồ sơ. `--giu` chỉ nhận tài khoản `agent`, khi đủ mọi điều kiện ở mục 12.14 điểm 3.

Đây là lưới an toàn cho sai sót, không chặn được người cố tình phá: đọc tệp bước trước khi chạy, và chỉ chạy tệp do phiên mình viết.

## 4. Kinh nghiệm

- Ô chọn của Play: đưa con trỏ vào ô rồi nhấn phím cách, vì `check()` có lúc không ăn.
- Chờ trang bằng độ dài chữ đứng yên, không dựa vào `progressbar`.
- Nút "Gửi" ở mục Sơ đồ trang web của Search Console chỉ nhận chuột thật: `page.bringToFront()` rồi `click()`, đóng khung báo, đọc lại bảng.
- Trang còn thay đổi chưa lưu thì chặn điều hướng: nhận hộp thoại `beforeunload`.
