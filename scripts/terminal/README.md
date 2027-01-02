# Terminal và tải máy cho máy WSL (`da`, `nang`, tmux)

Bản gốc của bộ công cụ ở `docs/DISK_AND_WSL_SAFETY.md` mục 5. Nguồn: phiếu `KN-0012` (lý do chọn, phản biện) và `BG-0001` (chạy thử
A, B đạt 04/12/2026). Sửa công cụ thì sửa ở đây rồi cài lại; KHÔNG sửa tay bản đã cài trong `~/.local/bin`.

| Tệp | Cài vào | Vai trò |
| --- | --- | --- |
| `nang` | `~/.local/bin/nang` | Hàng đợi build/test nặng: mỗi lúc một lệnh trên cả máy (`flock`), hạ ưu tiên CPU (`CPUWeight=30`), trần RAM (mặc định 7G, `-r`) |
| `da` | `~/.local/bin/da` | Chọn dự án trong `~/projects` bằng `fzf`, mỗi dự án một phiên tmux (● = đang mở) |
| `tmux.conf` | `~/.config/tmux/tmux.conf` | F9 chọn dự án, F8 quay lại, tiền tố `Ctrl+Space` (để `Ctrl+B` cho Claude Code), `Ctrl+Space r` nạp lại; thanh tối giản không màu nền, chỉ báo cửa sổ cần xem |
| `can-xem` | `~/.local/bin/can-xem` | Gọi từ Claude Code: đánh dấu cửa sổ tmux "cần xem" (● vàng), `can-xem xoa` gỡ |
| `ccx` | `~/.local/bin/ccx` | Chạy Claude Code theo tài khoản (`ccx <số|tên>`, `ccx ls`, `login`, `add`...); danh sách `~/.config/cc/accounts.list` do chủ dự án tự thêm (`ccx add <email>`), repo KHÔNG chứa email. `cc` là trình biên dịch C nên lệnh tên `ccx` |
| `cc-ls` | `~/.local/bin/cc-ls` | Bảng tài khoản + hạn mức 5 giờ/tuần cho `ccx ls`; đọc cache do `statusline.py` ghi |
| `ten-phien` | `~/.local/bin/ten-phien` | In tên phiên chuẩn `<Vai> <Dự án> <MÁY>` theo repo và nhãn máy, nhắc khi phiên điều phối ở ngoài tmux (ADR-0068): `t=$(ten-phien dieu-phoi) && claude -n "$t"` (ADR-0065) |
| `cai-may.sh` | - | Cài + `--kiem` cho máy mới (hook, tmux, `da`, `nang`, `can-xem`, `ccx`, `cc-ls`, `ten-phien`, `tsu-phieu`, `tsu-kenh`, `tsu-phoi`); báo tệp LỆCH bản gốc trước khi đè, `--de` sao lưu rồi đè |
| `giao-dien.py` | - | Đặt và kiểm dấu nhắc chung (mục 1.1), `--kiem` mở thử một cửa sổ mới; kiểm thử `test-giao-dien.py` |
| `test-cai-may.sh` | - | Kiểm `cai-may.sh` (kèm `ccx rm`) trên thư mục tạm |
| `test-tmux.sh` | - | 19 ca: nạp `tmux.conf`, tuỳ chọn bảo mật, đếm/gỡ "cần xem"; chạy trên máy chủ tmux riêng |
| `test-nang.sh` | - | 8 ca của `KN-0012` mục 8; cần systemd `--user`, thiếu thì BỎ QUA |

## 1. Cài đặt (không cần sudo)

Máy mới hoặc cập nhật: `bash scripts/terminal/cai-may.sh --kiem` (chỉ đọc: ĐỦ/THIẾU/LỆCH), rồi `bash scripts/terminal/cai-may.sh` (cài tệp thiếu; gặp LỆCH thì dừng và báo), `--de` (sao lưu `.bak-<giờ>` rồi đè). Script cài cả hook agent vào thư mục hook của Claude Code, nên do chủ dự án chạy. Các bước dưới là cách thủ công tương đương cho riêng phần terminal.

```bash
cd ~/projects/tsumind-org/tsumind-standards   # hoặc .standards/ của repo con
command -v tmux flock systemd-run                  # tmux >= 3.3, bắt buộc (ADR-0068); thiếu tmux ⇒ việc 👤: sudo apt install tmux

# fzf từ gói Ubuntu, giải nén vào ~/.local/bin (không cần sudo)
d=$(mktemp -d) && (cd "$d" && apt-get download fzf && dpkg -x fzf_*.deb x) && install -m 755 "$d"/x/usr/bin/fzf ~/.local/bin/fzf && rm -rf "$d"

# Sao lưu cấu hình tmux cũ nếu có, rồi cài
[ -e ~/.config/tmux/tmux.conf ] && cp ~/.config/tmux/tmux.conf ~/.config/tmux/tmux.conf.bak-$(date +%Y%m%d)
install -d ~/.local/bin ~/.config/tmux
install -m 755 scripts/terminal/nang scripts/terminal/da scripts/terminal/can-xem scripts/terminal/ccx scripts/terminal/cc-ls scripts/terminal/ten-phien ~/.local/bin/
install -m 644 scripts/terminal/tmux.conf ~/.config/tmux/tmux.conf
tmux source-file ~/.config/tmux/tmux.conf 2>/dev/null || true   # nếu tmux đang chạy

bash scripts/terminal/test-nang.sh                 # phải 0 trượt
bash scripts/terminal/test-tmux.sh                 # phải 0 trượt
```

**Hook "cần xem" (👤 chủ dự án tự thêm, agent không sửa cấu hình hook của Claude Code):** gõ `/hooks` trong Claude Code, hoặc thêm vào
`~/.claude/settings.json` mục `hooks` (giữ nguyên các hook đang có):

```json
"Notification":     [{ "hooks": [{ "type": "command", "command": "$HOME/.local/bin/can-xem" }] }],
"Stop":             [{ "hooks": [{ "type": "command", "command": "$HOME/.local/bin/can-xem" }] }],
"UserPromptSubmit": [{ "hooks": [{ "type": "command", "command": "$HOME/.local/bin/can-xem xoa" }] }]
```

Ba hook này không nằm trong mẫu quyền chung: chúng chỉ báo hiệu và phụ thuộc terminal của từng máy.

Chưa thêm hook thì vẫn có báo qua chuông: trong Claude Code `/config` ⇒ kênh thông báo `terminal_bell`.

`~/.local/bin` phải nằm trong `PATH` (Ubuntu tự thêm khi thư mục tồn tại lúc đăng nhập).

**Việc 👤 của chủ dự án (một lần mỗi máy):**

1. `sudo loginctl enable-linger "$USER"` - phiên tmux sống khi đóng mọi cửa sổ (máy không có polkit nên agent không tự bật được).
2. Sửa `%UserProfile%\.wslconfig` theo `DISK_AND_WSL_SAFETY.md` mục 5.3 (`instanceIdleTimeout` ở `[general]`, `vmIdleTimeout` ở `[wsl2]`), rồi `wsl --shutdown` khi MỌI phiên đã bàn giao.

**tmux hiện chữ có dấu thành `_`** (máy cài hệ điều hành bằng giao diện tiếng Việt, `LANG=vi_VN` không có đuôi): tmux nhận UTF-8 theo tên locale. Thêm vào cuối `~/.profile`
và `~/.bashrc` dòng dưới, rồi mở lại tmux. `cai-may.sh --kiem` in LƯU Ý khi gặp ca này.

```bash
case "${LANG:-}" in *[Uu][Tt][Ff]-8*|*[Uu][Tt][Ff]8*) ;; *) export LANG=vi_VN.UTF-8 ;; esac
```

### 1.1. Giao diện chung (bắt buộc, ADR-0068 mục 2 điểm 4)

Mọi máy dùng dấu nhắc hai dòng kiểu Kali Linux, có thêm nhánh git:

```text
┌──(người㉿máy)-[~/thư-mục]-[nhánh]
└─$
```

Chỉ đổi ký tự của dấu nhắc. `MUST NOT` đặt màu, phông, cỡ chữ hay thiết lập khác của cửa sổ terminal: những thứ đó người dùng tự chọn.
`giao-dien.py` và `cai-may.sh` chép `starship.toml`, báo phần còn thiếu hoặc khác tệp chuẩn.

1. `starship`: `sudo apt install starship` (Ubuntu từ 25.04). Không có `sudo` thì lấy từ kho Ubuntu, `apt` tự kiểm chữ ký:

   ```bash
   d="$(mktemp -d)" && cd "$d" && apt-get download starship && dpkg -x starship_*.deb . && install -m 755 usr/bin/starship ~/.local/bin/starship
   ```

   Ubuntu 24.04 trở về trước không có gói này. Lấy bản chính thức đã ghim mã băm (x86_64); `sha256sum` báo lỗi thì dừng, không cài:

   ```bash
   d="$(mktemp -d)" && cd "$d" && t=starship-x86_64-unknown-linux-musl.tar.gz \
     && curl -fsSLO "https://github.com/starship/starship/releases/download/v1.22.1/$t" \
     && echo "62c91b5ecc7f8c8c6ea7ffea42a98bd2e6a2d29daf61562fac04daece18a6461  $t" | sha256sum -c - \
     && tar xzf "$t" && mkdir -p ~/.local/bin && install -m 755 starship ~/.local/bin/starship
   ```

2. `python3 -I scripts/terminal/giao-dien.py --ghi` đặt dòng nạp vào `~/.bashrc`. Cửa sổ đang mở vẫn giữ dấu nhắc cũ: mở cửa sổ mới hoặc gõ
   `exec bash -l`. Máy đã cài bằng bản `v13.200.0` đến `v14.2.0` thì chạy lại `--ghi`: dòng nạp cũ không thấy `~/.local/bin` ở cửa sổ mới (trên Ubuntu,
   `~/.profile` nạp `~/.bashrc` trước khi thêm thư mục đó vào PATH). Lệnh tự thay dòng cũ rồi mở thử một cửa sổ mới để kiểm.
3. Máy từng chạy `--ghi` của bản `v13.200.0` đến `v14.1.0` đã bị đổi màu, phông, cỡ chữ của Windows Terminal. Chạy một lần
   `python3 -I scripts/terminal/giao-dien.py --hoan-mau` để trả về như trước; thiết lập bạn tự đổi sau đó được giữ nguyên.

## 2. Dùng

```bash
da                  # mở danh sách dự án; trong tmux bấm F9
da tsulink          # nhảy thẳng nếu chỉ một dự án khớp
nang cargo build --release          # build nặng: xếp hàng, mã thoát giữ nguyên
nang -r 10G ./gradlew assembleRelease   # build Android/liên kết Rust lớn: nới trần RAM
nang -c 600 flutter test            # chờ lượt tối đa 600 giây (mặc định 1800)
```

| Mã thoát | Nghĩa |
| --- | --- |
| mã của lệnh | Lệnh đã chạy xong, mã giữ nguyên |
| `75` | Hết hạn chờ lượt - lệnh **CHƯA chạy**, không phải build lỗi |
| `137` | Bị giết, thường do vượt trần RAM - chạy lại với `-r` lớn hơn |
| `2` | Sai cú pháp `nang` |

Gọi lồng (`nang` trong script đã chạy qua `nang`) tự chạy thẳng nhờ biến `NANG_GIU`. KHÔNG dùng `nang` cho lệnh chờ mạng (`ci-cho.sh`,
`gh`, `git push`, `akb sync`) và KHÔNG gắn vào git hook.

Xem build nào đang giữ lượt: `cat "$XDG_RUNTIME_DIR/nang.lock"`; đơn vị đang chạy: `systemctl --user list-units 'nang-*'`.

## 3. Hoàn tác

```bash
rm -f ~/.local/bin/nang ~/.local/bin/da ~/.local/bin/fzf
rm -f ~/.config/tmux/tmux.conf
b=$(ls -t ~/.config/tmux/tmux.conf.bak-* 2>/dev/null | head -1); [ -n "$b" ] && mv "$b" ~/.config/tmux/tmux.conf
tmux kill-server     # chỉ khi chắc không còn phiên nào cần giữ (tắt MỌI phiên tmux)
```

👤 Chủ dự án: `sudo loginctl disable-linger "$USER"`; khôi phục `.wslconfig` từ bản sao (`.wslconfig.bak-<ngày>`) rồi `wsl --shutdown` khi mọi
phiên đã bàn giao.

## 4. Bẫy đã gặp

- `tmux.conf` đặt `WSL_INTEROP=/run/WSL/1_interop` để lệnh `.exe` còn chạy sau khi cửa sổ mở tmux đầu tiên đã đóng.
- Windows khởi động lại ⇒ mất mọi phiên tmux (giới hạn, không phải lỗi). Vào lại: `da`, rồi `claude --continue`; thư mục không còn tệp
  hội thoại thì `--continue` báo "No conversation found" ⇒ mở `claude` mới.
- `git clone --local` sang `/tmp` báo "Invalid cross-device link" (khác hệ tệp) ⇒ thêm `--no-hardlinks`.
