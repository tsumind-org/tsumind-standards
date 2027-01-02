# Kho bí mật có CLI cho máy agent (ADR-0007)

Bitwarden Secrets Manager (gói Free, máy chủ US) giữ token nền tảng; agent chỉ dùng kho qua `tsu-kv`. Quyết định và lý do:
[`docs/adr/0007-kho-bi-mat-cli-may-agent.md`](../../docs/adr/0007-kho-bi-mat-cli-may-agent.md). Quy tắc: `SECURITY_BASELINE.md` 12.7.

| Tệp | Vai trò |
| --- | --- |
| `tsu-kv.py` | Cổng duy nhất của agent vào kho: `kiem`, `liet-ke`, `xac-minh`, `chay`, `nap`, `so-sanh`, `ghi` (không bao giờ in giá trị); `dat-khoa` cho chủ dự án; `tao-tep-nhap`/`xoa-tep-nhap` đưa tệp `.env` máy vào kho bằng Import data |
| `bws.sha256` | Ghim phiên bản + SHA-256 của gói và của tệp `bws` sau giải nén (đối chiếu 3 nguồn khi đổi) |
| `cai-kv.sh` | Cài `bws` (tải bằng `gh release download`, kiểm mã băm ghim + checksum bản phát hành), `tsu-kv`, `tsu-nhan-bi-mat`, cấu hình `bws` (US, không cache phiên) |
| `tsu-nhan-bi-mat`, `tsu-clip.ps1` | Đường dự phòng qua clipboard Windows (nhận access token lần đầu); trước đây nằm ngoài git và từng mất sau cài lại máy. Từ `13.39.1`: đọc cả lịch sử Win+V (chụp màn hình sau khi Copy không làm mất token), `--tu-phut N` nhận mục đã Copy trước khi bật, báo lý do bỏ qua bằng siêu dữ liệu (độ dài, tiền tố), PowerShell chờ 45 giây + thử lại 3 lần (`TSU_PS_GIAY`) |
| `dat-khoa-may.sh` | Chủ dự án nối một máy vào kho: in tên token cần tạo, nhận khoá, dọn clipboard, so quyền, ghi sổ hạn. Từ chối khi agent gọi |
| `lich-xac-minh.sh` | Máy điều phối kiểm mọi token mỗi thứ Hai (`cai`, `kiem`, `go`); kết quả nhắc ở đầu phiên điều phối. Chạy `cai-kv.sh` trước: từ chối khi `tsu-kv` đã cài khác bản trong repo |
| `test-tsu-kv.py`, `test-kv-may.py` | Kiểm thử bằng công cụ giả + dữ liệu giả |

## 1. Chủ dự án làm một lần (khoảng 15 phút)

**1.1 Tài khoản Bitwarden** (trình duyệt trên Windows)

1. Mở `https://vault.bitwarden.com/#/register` (máy chủ US - chỉ dùng địa chỉ này). Email: email làm việc của chủ dự án.
2. Mật khẩu chính: cụm >= 5 từ ngẫu nhiên, không dùng ở nơi khác. Ghi ra **bản giấy** cất riêng - không lưu trong chính Bitwarden (ADR-0058 mục 5).
3. Settings → Security → Two-step login: bật **Passkey/FIDO2** (khoá bảo mật hoặc Windows Hello) hoặc ứng dụng TOTP. Lưu **mã khôi phục
   2FA** ra bản giấy cất riêng, không để trong chính Bitwarden.
4. Settings → Preferences: Vault timeout 15 phút, hành động **Lock**.

**1.2 Tổ chức + Secrets Manager**

1. Thanh bên trái: **New organization** → tên `TsuMIND`, gói **Free**. Bật **Secrets Manager** cho tổ chức (Free: 2 người, 3 project,
   3 machine account - xác nhận lại con số trên màn hình; khác ⇒ báo agent cập nhật ADR-0007).
2. Chuyển sang sản phẩm **Secrets Manager** (biểu tượng ô lưới góc trên phải) → **Projects** → tạo 3 project:
   `tsumind-doc`, `tsumind-ghi`, `tsumind-khoi-phuc` (chỉ chứa khoá khôi phục, ADR-0073).
3. **Secrets** → New secret, cho từng biến của mỗi tệp token (tên theo ADR-0007 mục 3.3):
   - Name: `<BO>__<BIEN>`, vd. `CLOUDFLARE_TSUMIND_CHI_DOC__CLOUDFLARE_API_TOKEN`
   - Value: dán token TRỰC TIẾP từ trang nền tảng (không qua chat/terminal)
   - Notes: quyền tóm tắt + `han=YYYY-MM-DD` (không chứa giá trị)
   - Project: đúng tầng (tầng 3 chỉ đọc ⇒ `tsumind-doc`; tầng 1/2 và DNS/WAF/Access/ruleset ⇒ `tsumind-ghi`). Không thêm gì vào `tsumind-khoi-phuc`

   **Cách nhanh khi token đã nằm trong tệp `.env` máy** (KV1, đã dùng lần đầu 02/12/2026 cho 6 bí mật): agent tạo tệp nhập, chủ dự án nhập
   bằng giao diện web, agent xoá ngay - giá trị không qua chat/terminal/clipboard:

   ```bash
   tsu-kv tao-tep-nhap --ra ~/.config/tsumind/bws/nhap-kho-$(date +%Y%m%d).json \
       cloudflare-tsumind-chi-doc=tsumind-doc cloudflare-tsumind-pages=tsumind-ghi   # <bo>=<project>; bó = ~/.config/tsumind/<bo>.env
   # chủ dự án: Secrets Manager › Settings › Import data › chọn tệp trên (\\wsl$\... từ Windows) › Import
   tsu-kv xoa-tep-nhap ~/.config/tsumind/bws/nhap-kho-YYYYMMDD.json             # NGAY sau khi chủ dự án báo đã nhập
   tsu-kv so-sanh cloudflare-tsumind-chi-doc ~/.config/tsumind/cloudflare-tsumind-chi-doc.env   # kiểm lại: mọi biến "khớp"
   ```

   - Tệp nhập theo khuôn xuất/nhập của Secrets Manager (`projects[{id,name}]`, `secrets[{id,key,value,note,projectIds}]`), quyền 600, chỉ
     trên ổ Linux; công cụ chỉ in tên bí mật + độ dài. Agent KHÔNG mở tệp này bằng bất kỳ công cụ nào (12.1); ghi chú mỗi bí mật có
     `han=<điền>` - chủ dự án sửa trên web sau khi nhập.
   - Import luôn TẠO project theo tệp: kho đã có project cùng tên ⇒ sau khi nhập, chuyển bí mật mới sang project cũ (chọn bí mật › Edit ›
     Project) rồi xoá project thừa vừa tạo; machine account chỉ đọc project đã cấp nên bí mật nằm ở project thừa sẽ không đọc được.
   - Import thất bại vì Bitwarden đổi khuôn ⇒ xoá tệp ngay (`xoa-tep-nhap`), báo agent sửa công cụ; không sửa tệp bằng tay.
4. **Machine accounts** → tạo 3 tài khoản và cấp quyền **Can read** (chỉ `may-agent-ghi` ở `tsumind-ghi` chọn "Can read, write"):
   - `may-agent-doc` → `tsumind-doc`
   - `may-agent-ghi` → `tsumind-doc`, `tsumind-ghi`
   - `may-khoi-phuc` → **chỉ** `tsumind-khoi-phuc`
5. Mỗi machine account → tab **Access tokens** → New access token, tên `<tai-khoan>-<máy>-<YYYYMMDD>` (vd. `may-agent-doc-lm-20261226`; mỗi máy một token riêng, ADR-0052), **Expires: 90 ngày**. Token chỉ hiện MỘT lần.

**1.3 Đưa access token vào máy** - mở cửa sổ WSL RIÊNG (không phải phiên agent):

```bash
bash scripts/kv/dat-khoa-may.sh vp    # hoặc dell, lm, asus: làm lần lượt hai tài khoản, gồm cả bước 1.2 điểm 5, dọn clipboard và sổ hạn
```

Làm tay từng tài khoản:

```bash
tsu-kv dat-khoa may-agent-doc     # dán access token khi được hỏi (không hiện trên màn hình), tự kiểm đăng nhập
tsu-kv dat-khoa may-agent-ghi
tsu-kv dat-khoa may-khoi-phuc     # chỉ ở máy `dell`, hoặc máy thay thế khi khôi phục (ADR-0073)
```

Sau đó xoá token khỏi clipboard (Win+V → Clear all) và ghi sổ hạn (agent ghi được: `so-han.py them`, tên token, hạn 90 ngày).
Khuôn dòng sổ hạn: `tep=bws-<tk>.env`, `bien=BWS_ACCESS_TOKEN`, `nen_tang=bitwarden`, `du_an=may-<máy>`, `ten_hien_thi=<tên token>`.

Máy Linux gốc (laptop LM): dùng cửa sổ terminal thật (tmux hoặc terminal của màn hình nền), không dùng ô nhập của Claude Code hay tiền tố `!`. Xong thì chép đè một chữ bất kỳ
lên clipboard và đóng cửa sổ trình duyệt riêng tư.

Nối xong: `tsu-kv --tai-khoan <tk> kiem` mã 0 cho từng tài khoản đã đặt, rồi cập nhật dòng nối kho trong `logs/STATE.md`.
Không có terminal riêng: báo agent chạy `tsu-nhan-bi-mat` (clipboard, tự dọn Win+V) - đường dự phòng.

**1.4 Kho của khách** (ADR-0007 mục 3 điểm 9, phiếu XD-0012) - bí mật khách KHÔNG vào tổ chức TsuMIND. Ví dụ UBND (`xanuicam.vn`):

1. Thanh bên trái: **New organization** → tên `UBND`, gói **Free**, máy chủ US (cùng `vault.bitwarden.com`). Bật Secrets Manager.
2. **Projects** → tạo `ubnd-ha-tang`.
3. **Secrets** → nhập token Cloudflare của tài khoản UBND theo tên bó ở phiếu XD-0012 mục 2: `UBND_CLOUDFLARE_TEN_MIEN__CLOUDFLARE_API_TOKEN`,
   `UBND_CLOUDFLARE_BAO_VE__...`, `UBND_CLOUDFLARE_PAGES__...`, `UBND_CLOUDFLARE_CHI_DOC__...` (+ `__CLOUDFLARE_ACCOUNT_ID` nếu script cần),
   ghi chú `han=YYYY-MM-DD`.
4. **Machine accounts** → `may-ubnd`, quyền **Can read** project `ubnd-ha-tang`; access token hạn 90 ngày.
5. Terminal WSL riêng, đứng TRONG repo khách (bước tự kiểm cũng qua luật repo): `cd ~/projects/ubnd && tsu-kv dat-khoa may-ubnd`, rồi ghi sổ hạn.

Agent repo `xanuicam/ubnd` dùng: `tsu-kv --tai-khoan may-ubnd chay ubnd-cloudflare-ten-mien -- node scripts/cloudflare-chuan-hoa-ten-mien.mjs`.
`may-ubnd` gọi từ repo khác bị từ chối trước khi đọc access token.

**1.5 Danh sách IP hợp lệ** (ADR-0053) - chủ dự án nhập trên web, không gửi IP qua chat:

1. Lấy IP: đang ở mạng nào thì mở `https://www.cloudflare.com/cdn-cgi/trace` bằng trình duyệt ở mạng đó (tắt VPN/WARP), chép giá trị sau `ip=`.
2. Secrets Manager › **Secrets** › New secret, project `tsumind-ghi`, tạo hai mục:
   - Name `IP_TSUMIND_HOP_LE__IP_NHA`, Value: IP ở nhà
   - Name `IP_TSUMIND_HOP_LE__IP_CO_QUAN`, Value: các IP ở cơ quan, cách nhau bằng dấu phẩy
3. Không nhập IP mạng di động, IP nội bộ (`192.168.`, `10.`, `172.16.`-`172.31.`), hay dải rộng hơn `/24`.
   IP có dấu `:` là IPv6: giữ bốn nhóm đầu rồi thêm `::/64`, vd. `2606:4700:1:2::/64`.
4. Agent kiểm, không in IP: `tsu-kv --tai-khoan may-agent-ghi chay ip-tsumind-hop-le -- python3 -I scripts/theo-doi-ip.py kiem`.

**1.6 Token bị chặn vì mạng đổi IP** (Cloudflare mã `9109`) - chủ dự án làm, khoảng hai phút:

1. Ở máy đang bị chặn, mở terminal riêng ngoài Claude Code, tắt VPN/WARP, chạy
   `python3 -I ~/projects/tsumind-org/tsumind-standards/scripts/theo-doi-ip.py chep`. IP nằm trong bộ nhớ tạm, không hiện ra.
2. Cloudflare › đúng tài khoản › trang API Tokens › token agent đã nêu › Edit › **Client IP Address Filtering** › `Is in`: dán IP mới, xoá IP cũ không còn dùng.
   Giữ nguyên quyền và hạn rồi lưu. Giá trị token không đổi nên không phải nhập lại.
3. Token của TsuMIND: sửa cả mục IP tương ứng ở mục 1.5 để danh sách trong kho khớp.

Agent chạy lệnh có thể in IP: `set -o pipefail; <lệnh> 2>&1 | python3 -I <đường dẫn trên> che`.

**1.7 Bỏ quyền của tài khoản máy** - chỉ làm ở thẻ **Projects** của tài khoản hoặc thẻ **Machine accounts** bên trong một project.
`MUST NOT` dùng nút xoá ở danh sách **Machine accounts** chung: nút đó xoá hẳn tài khoản, mọi máy mất access token cùng lúc (đã xảy ra 02/01/2027).
Làm xong kiểm số ở cột trái vẫn là 3. Lỡ xoá: tạo lại theo mục 1.2 điểm 4, rồi chạy `dat-khoa-may.sh` ở từng máy. Bí mật trong kho không mất.

## 2. Agent cài và dùng

```bash
bash scripts/kv/cai-kv.sh                 # hoặc --kiem: chỉ kiểm bản đã cài đúng ghim
python3 scripts/kv/test-tsu-kv.py         # phải in "N/N dat"
tsu-kv kiem                               # tài khoản mặc định may-agent-doc; đổi: tsu-kv --tai-khoan may-agent-ghi ...
tsu-kv liet-ke                            # tên bó, biến, project, độ dài, ghi chú - không giá trị
tsu-kv chay cloudflare-tsumind-pages -- npx wrangler pages deploy dist     # ưu tiên: không ghi đĩa
tsu-kv chay cloudflare-tsumind-chi-doc -- bash -c 'curl -sS -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" https://api.cloudflare.com/client/v4/user/tokens/verify -o /dev/null -w "%{http_code}\n"'
tsu-kv chay cloudflare-tsumind-chi-doc --tep ENV_FILE -- bash -c 'cong-cu --env-file "$ENV_FILE"'   # công cụ chỉ đọc tệp: tệp trên tmpfs, tự xoá
tsu-kv --tai-khoan may-agent-ghi xac-minh # token từng bó còn sống không, hạn có khớp ghi chú và sổ hạn không (mã 3 khi có bó cần sửa, mã 1 khi không kiểm được kho)
tsu-kv nap cloudflare-tsumind-chi-doc     # chỉ khi chuyển đổi (ADR-0058); trước đây: khi công cụ chỉ đọc được tệp: ghi ~/.config/tsumind/<bo>.env (600), giữ biến khác
tsu-kv so-sanh cloudflare-tsumind-chi-doc ~/.config/tsumind/cloudflare-tsumind-chi-doc.env
```

- Ghi vào kho (ADR-0007 mục 3 điểm 10): giá trị đi qua stdin hoặc `--tu-tep`, không đặt trên dòng lệnh. Token con nên nối thẳng từ lệnh tạo sang:

  ```bash
  tsu-kv --tai-khoan may-agent-ghi ghi <bo> <BIEN> --tu-tep <tệp 600> --ghi-chu "<quyền>; han=YYYY-MM-DD"   # token gốc: han tối đa 30 ngày (API_ACCESS.md mục 8), tạo xong không sửa được
  lệnh-tạo-token | tsu-kv --tai-khoan may-agent-ghi ghi <bo> <BIEN> --ghi-chu "<quyền>; han=YYYY-MM-DD"   # thay giá trị cũ: thêm --ghi-de
  ```

- Biến trong lệnh `chay` phải được shell CON mở rộng: dùng `bash -c '...$BIEN...'` với nháy đơn (nháy kép ⇒ shell ngoài mở rộng thành rỗng).
- Hook `noleak-guard` chặn: `bws secret ...`, `bws run`, `bws -t/--access-token`, ghi project; `tsu-kv chay ... -- printenv/env/echo/
  bash` không `-c`/`/proc/*/environ`/`curl -v`; `tsu-kv dat-khoa` từ agent.
- Nhật ký cục bộ: `~/.local/state/tsumind/kv-nhat-ky.tsv` (giờ, tài khoản, lệnh, bó, thư mục, kết quả).
- Trạng thái gần nhất của `kiem` và `xac-minh`: `~/.local/state/tsumind/kv-trang-thai.json` (mốc giờ, kết luận, số bó cần sửa). Hook đầu phiên đọc tệp này nên không gọi mạng.

## 3. Sự cố

- Nghi lộ access token / máy nhiễm: Secrets Manager → Machine accounts → Access tokens → **Revoke** (mất quyền ngay) ⇒ phiếu XK, tạo token
  mới, `tsu-kv dat-khoa` lại. Xoay luôn các token nền tảng trong project mà token đó đọc được.
- `tsu-kv kiem` báo lỗi xác thực: token hết hạn/bị thu hồi - tạo mới (mục 1.2 bước 5).
- Nâng `bws`: PR sửa `bws.sha256` (đối chiếu checksum bản phát hành + digest GitHub API + tự tính), chạy test, cài lại.

## 4. Token gốc: tạo token con không lộ giá trị (ADR-0031)

Token gốc nằm trong bó `<nen-tang>-<tai-khoan>-tao-token`, project `tsumind-ghi`. Agent dùng nó qua `tsu-kv chay`, giá trị token con đi thẳng
qua stdin vào nơi dùng. Mẫu Cloudflare đã chạy thật ở tsutramon (HD-0114): tạo token CI chỉ `Pages Write` rồi đặt vào Environment secret.

```bash
tsu-kv --tai-khoan may-agent-ghi chay cloudflare-tsumind-tao-token -- \
  python3 -I tao_token_con.py tsutramon-ci-pages "Pages Write" 90 tsumind-org/tsutramon production CLOUDFLARE_API_TOKEN
```

```python
# tao_token_con.py <ten> <nhom-quyen> <so-ngay> <repo> <environment> <ten-secret> - chỉ in tên/id/quyền/hạn
# Đặt tệp ở scratchpad của phiên (ngoài repo). Xoay: dùng TÊN MỚI có hậu tố ngày (vd. tsutramon-ci-pages-20270301), kiểm chứng,
# rồi thu hồi token cũ theo id (DELETE /tokens/<id-cũ>) - script dừng khi trùng tên để không tạo trùng.
import datetime, json, os, subprocess, sys, urllib.error, urllib.request
ten, nhom, ngay, repo, env_gh, ten_secret = sys.argv[1:7]
TOK, ACC = os.environ.pop("CLOUDFLARE_API_TOKEN"), os.environ.pop("CLOUDFLARE_ACCOUNT_ID")
GOC = f"https://api.cloudflare.com/client/v4/accounts/{ACC}"

def call(m, path, body=None):
    rq = urllib.request.Request(GOC + path, method=m, data=json.dumps(body).encode() if body else None,
                                headers={"Authorization": f"Bearer {TOK}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(rq, timeout=30) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:                          # không in body/header
        sys.exit(f"HTTP {e.code} ở {m} {path.split('?')[0]}"
                 + (" - token gốc hết hạn/thiếu quyền/sai IP ⇒ ADR-0031 mục 2.4 (báo chủ dự án)" if e.code in (401, 403) else ""))
    if not d.get("success"):
        sys.exit(f"Cloudflare từ chối {m} {path.split('?')[0]}: {[e.get('message') for e in d.get('errors', [])]}")
    return d

def tat_ca(path):                                                # đọc đủ mọi trang
    kq, trang = [], 1
    while True:
        d = call("GET", f"{path}?per_page=50&page={trang}")
        kq += d["result"]
        if trang >= ((d.get("result_info") or {}).get("total_pages") or 1):
            return kq
        trang += 1

call("GET", "/tokens/verify")                                    # token gốc còn hiệu lực
if any(t["name"] == ten for t in tat_ca("/tokens")):
    sys.exit(f"Đã có token tên {ten} - xoay bằng tên mới (xem đầu tệp), không tạo trùng")
pg = [g for g in tat_ca("/tokens/permission_groups") if g["name"] == nhom]
if len(pg) != 1:
    sys.exit(f"Không thấy đúng một nhóm quyền {nhom!r}")
het = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=int(ngay))).strftime("%Y-%m-%dT%H:%M:%SZ")
res = call("POST", "/tokens", {"name": ten, "expires_on": het, "policies": [{"effect": "allow",
      "permission_groups": [{"id": pg[0]["id"]}], "resources": {f"com.cloudflare.api.account.{ACC}": "*"}}]})["result"]
gia_tri = res.pop("value")
env_con = {k: os.environ[k] for k in ("PATH", "HOME", "GH_TOKEN", "GH_CONFIG_DIR", "XDG_CONFIG_HOME", "DBUS_SESSION_BUS_ADDRESS")
           if k in os.environ}                                   # tiến trình con chỉ nhận biến cần (keyring cần DBUS)
r = subprocess.run(["gh", "secret", "set", ten_secret, "--env", env_gh, "-R", repo],
                   input=gia_tri, text=True, env=env_con, capture_output=True)
del gia_tri
if r.returncode != 0:                                            # không để token mồ côi
    ly_do = r.stderr.strip().splitlines()[-1:]                  # stderr của gh không chứa giá trị secret
    print(f"gh secret set lỗi (mã {r.returncode}): {ly_do} - thu hồi token vừa tạo {res['id']} (lỗi ở bước này ⇒ thu hồi tay)")
    call("DELETE", f"/tokens/{res['id']}")
    sys.exit(f"Đã thu hồi {res['id']}")
print(f"Đã tạo {ten} id={res['id']} quyền={nhom} hạn={het} ⇒ secret {ten_secret} ({repo}, {env_gh})")
```

Sau đó:
- Ghi sổ hạn: `so-han.py them`.
- Ghi một dòng STATE ở repo dùng token (tên, id, quyền, hạn, nơi dùng).
- Kiểm chứng: chạy workflow hoặc `--kiem`.
- Nếu là xoay: chạy với tên mới có hậu tố ngày, kiểm chứng, rồi thu hồi token cũ bằng `DELETE /tokens/<id-cũ>` và sửa sổ hạn.

Nền tảng khác làm theo cùng khuôn:
- `verify`.
- Kiểm trùng tên.
- Tạo với phạm vi và hạn.
- Đưa giá trị qua stdin.
- Chỉ in siêu dữ liệu.

### Xoay khoá R2 (S3) bằng token gốc (KN-0078)

Với token Cloudflare dùng cho S3, `Access Key ID` là id của token, `Secret Access Key` là SHA-256 (hex) của giá trị token. Vì vậy tạo được khoá mới qua API, không mở trang web:

1. Tìm nơi đang dùng: so `ACCESS_KEY` ở nền tảng với id các token, trong bộ nhớ, chỉ in tên token khớp.
2. Chép quyền từ token cũ, kiểm phạm vi đúng một bucket rồi mới tạo.
3. Thử khoá mới trước khi đặt: liệt kê 200, ghi 200, xoá 204, bucket khác 403. Khoá mới có thể cần vài giây, thử lại có giới hạn.
4. Đặt khoá, triển khai lại đúng commit đang chạy, kiểm trang sức khoẻ. Script giữ khoá cũ trong bộ nhớ để trả lại khi lỗi.
5. Chỉ thu hồi khoá cũ khi nơi dùng đã chạy với khoá mới. Đối chiếu cả tên lẫn ngày tạo trước khi thu hồi.
