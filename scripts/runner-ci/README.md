# Máy chạy CI dự phòng (ADR-0064)

1. 👤 Một lần trên mỗi máy: `sudo bash scripts/runner-ci/cai-dat.sh` (chạy từ bản mã đã gộp vào `main`). Dòng cuối phải là `XONG`.
2. Agent: ghi `~/.local/share/tsumind/ci-runner-repos.tsv` (`owner/repo<TAB>nhãn tài khoản gh` có quyền quản trị repo), rồi `python3 scripts/runner-ci/dieu-phoi.py --cai`.
3. Mỗi repo: sửa `runs-on` theo ADR-0064 mục 2.4, đặt biến `CI_RUNNER=tsu-ci`.

Bộ cài đổi thì chạy lại bước 1. Máy này khác máy GitHub: (1) Job gọi `node`, `npm`, `npx` thì thêm `actions/setup-node` có điều kiện `runner.environment == 'self-hosted'`: máy CI không có sẵn như máy GitHub. (2) Công cụ hệ điều hành mới hơn: `shellcheck` 0.11 báo thêm SC2329 với hàm gọi gián tiếp; ghi chú `# shellcheck disable=SC2329` kèm lý do ở đúng hàm đó, không tắt cả luật. (3) Máy chạy với ưu tiên thấp nên chậm hơn: test có hạn giờ sát thì dễ trượt, chạy lại một lần trước khi sửa mã.

Bộ nhớ: mỗi job có 4 GB RAM và 512 MB swap, chạm trần thì tiến trình ngốn nhất bị dừng (bước báo mã 137 hoặc Gradle báo daemon biến mất). Job dựng Android `MUST` đặt
`org.gradle.jvmargs` khoảng `-Xmx2g -XX:MaxMetaspaceSize=768m`, không để mặc định 8 GB của mẫu Flutter, và `kotlin.compiler.execution.strategy=in-process` (Kotlin daemon chạy riêng sẽ cộng thêm bộ nhớ); vẫn thiếu thì để job đó ở máy GitHub.

Xem: `systemctl status tsu-ci`, `journalctl --user -u tsu-ci-dieu-phoi -n 20`. Tắt: `systemctl --user disable --now tsu-ci-dieu-phoi`; 👤 `sudo systemctl disable --now tsu-ci.path`.
Nâng runner: sửa `PHIEN_BAN` và `SHA` trong `cai-dat.sh` rồi chạy lại. GitHub ngừng giao job cho bản cũ quá khoảng 30 ngày.
