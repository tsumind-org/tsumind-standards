# Máy chạy CI dự phòng (ADR-0064)

1. 👤 Một lần trên mỗi máy: `sudo bash scripts/runner-ci/cai-dat.sh` (chạy từ bản mã đã gộp vào `main`). Dòng cuối phải là `XONG`.
2. Agent: ghi `~/.local/share/tsumind/ci-runner-repos.tsv` (`owner/repo<TAB>nhãn tài khoản gh` có quyền quản trị repo), rồi `python3 scripts/runner-ci/dieu-phoi.py --cai`.
3. Mỗi repo: sửa `runs-on` theo ADR-0064 mục 2.4, đặt biến `CI_RUNNER=tsu-ci`.

Bộ cài đổi thì chạy lại bước 1. Job cần `node` thì thêm `actions/setup-node` có điều kiện `runner.environment == 'self-hosted'`: máy CI không có sẵn như máy GitHub.

Xem: `systemctl status tsu-ci`, `journalctl --user -u tsu-ci-dieu-phoi -n 20`. Tắt: `systemctl --user disable --now tsu-ci-dieu-phoi`; 👤 `sudo systemctl disable --now tsu-ci.path`.
Nâng runner: sửa `PHIEN_BAN` và `SHA` trong `cai-dat.sh` rồi chạy lại. GitHub ngừng giao job cho bản cũ quá khoảng 30 ngày.
