#!/usr/bin/env python3
"""dieu-phoi.py - bộ điều phối máy chạy CI dự phòng (ADR-0064). Chạy bằng tài khoản chủ máy, KHÔNG sudo.

  dieu-phoi.py --cai              ghi và bật dịch vụ systemd của người dùng
  dieu-phoi.py --mot-vong         quét một lượt rồi thoát
  dieu-phoi.py                    quét liên tục

Danh sách repo: ~/.local/share/tsumind/ci-runner-repos.tsv, mỗi dòng `owner/repo<TAB>nhãn tài khoản gh`.
Với mỗi job đang chờ mang nhãn `tsu-ci`, xin GitHub một cấu hình JIT (dùng một lần, một job) và đặt vào hàng chờ của dịch vụ hệ
thống `tsu-ci`. Token của gh ở lại phía này, job không bao giờ thấy.
"""
import json
import os
import pathlib
import subprocess
import sys
import time

NHAN = "tsu-ci"
HANG = pathlib.Path("/srv/tsu-ci/hang/jit")
DS = pathlib.Path.home() / ".local/share/tsumind/ci-runner-repos.tsv"
CHO_TOI_DA = 300  # giây một runner được nằm không trước khi gỡ
NHO = pathlib.Path.home() / ".local/state/tsumind/ci-runner.json"


def gh(tk, *args, nhap=None):
    token = subprocess.run(["gh", "auth", "token", "--user", tk], capture_output=True, text=True, check=True).stdout.strip()
    r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, input=nhap, timeout=60,
                       env=dict(os.environ, GH_TOKEN=token))
    if r.returncode:
        raise RuntimeError(r.stderr.strip().splitlines()[-1][:200] if r.stderr.strip() else f"gh api mã {r.returncode}")
    return json.loads(r.stdout) if r.stdout.strip() else None


def doc_ds(noi_dung):
    ra = []
    for d in noi_dung.splitlines():
        p = d.split("#")[0].split()
        if len(p) == 2 and p[0].count("/") == 1:
            ra.append((p[0], p[1]))
    return ra


def an_toan(thong_tin):
    """Chỉ repo Private còn hoạt động và KHÔNG cho fork: PR từ fork là mã của người ngoài, và nó sửa được cả workflow."""
    return thong_tin.get("private") is True and thong_tin.get("allow_forking") is False and not thong_tin.get("archived")


def job_cho(repo, tk, api):
    """id của một job đang chờ mà runner của ta nhận được, hoặc None.

    Phép lọc thẻ và release ở đây KHÔNG phải rào chắn: GitHub giao cho runner bất kỳ job nào khớp nhãn. Rào là sandbox và workflow."""
    for tt in ("queued", "in_progress"):
        for run in api(tk, f"repos/{repo}/actions/runs?status={tt}&per_page=20")["workflow_runs"]:
            # Lượt phát hành theo thẻ không bao giờ chạy trên máy (ADR-0064 mục 2.3).
            if run.get("event") == "release" or str(run.get("head_branch", "")).startswith("v2"):
                continue
            for j in api(tk, f"repos/{repo}/actions/runs/{run['id']}/jobs?per_page=50")["jobs"]:
                nhan = {x.lower() for x in j["labels"]}
                if j["status"] == "queued" and NHAN in nhan and nhan <= {"self-hosted", NHAN}:
                    return j["id"]
    return None


HONG_TOI_DA = 5
_hong = 0  # số lần liền nhau dịch vụ ở trạng thái failed lúc sắp giao job


def trang_thai():
    return subprocess.run(["systemctl", "is-active", "tsu-ci.service"], capture_output=True, text=True).stdout.strip()


def ban(tt=None, hang_con=None):
    """Một lượt `failed` không khoá máy (unit path khởi động lại được); hỏng HONG_TOI_DA lần liền mới dừng giao."""
    tt = trang_thai() if tt is None else tt
    if tt in ("active", "activating", "deactivating") or (HANG.exists() if hang_con is None else hang_con):
        return True
    if tt == "failed" and _hong >= HONG_TOI_DA:
        print("LỖI tsu-ci.service hỏng liên tiếp: xem journalctl -u tsu-ci, chạy lại cai-dat.sh rồi khởi động lại bộ điều phối", flush=True)
        return True
    return False


def cap(repo, tk, job, api):
    global _hong
    _hong = _hong + 1 if trang_thai() == "failed" else 0
    if _hong:
        print(f"LƯU Ý: lượt trước của tsu-ci kết thúc lỗi ({_hong}/{HONG_TOI_DA}), xem journalctl -u tsu-ci", flush=True)
    ten = f"tsu-ci-{os.uname().nodename.lower()}-{int(time.time())}"
    kq = api(tk, "-X", "POST", f"repos/{repo}/actions/runners/generate-jitconfig", "--input", "-",
             nhap=json.dumps({"name": ten, "runner_group_id": 1, "labels": ["self-hosted", NHAN], "work_folder": "_work"}))
    tam = HANG.with_name("jit.tam")
    fd = os.open(tam, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(kq["encoded_jit_config"])
    os.replace(tam, HANG)
    print(f"giao job {job} của {repo} cho {ten}", flush=True)
    return kq["runner"]["id"]


def mot_vong(dang_cho, api=gh, dang_ban=ban, giao=cap, bay_gio=time.time):
    """dang_cho: [repo, tk, runner_id, lúc giao] hoặc []. Một máy, một job một lúc."""
    if dang_ban():
        if dang_cho and bay_gio() - dang_cho[3] > CHO_TOI_DA:
            repo, tk, rid, _ = dang_cho
            try:
                if not api(tk, f"repos/{repo}/actions/runners/{rid}").get("busy"):
                    api(tk, "-X", "DELETE", f"repos/{repo}/actions/runners/{rid}")
                    print(f"gỡ runner nằm không ở {repo}", flush=True)
            except RuntimeError:
                pass  # đã tự gỡ sau khi xong job
        return
    ds = doc_ds(DS.read_text(encoding="utf-8"))
    # Quét xoay vòng: repo vừa được giao xuống cuối để repo đầu danh sách không chiếm hết máy.
    if dang_cho:
        i = next((n + 1 for n, (r, _) in enumerate(ds) if r == dang_cho[0]), 0)
        ds = ds[i:] + ds[:i]
    for repo, tk in ds:
        try:
            job = job_cho(repo, tk, api)
            if job is None:
                continue
            if not an_toan(api(tk, f"repos/{repo}")):
                print(f"BỎ QUA {repo}: không phải repo Private đang hoạt động", flush=True)
                continue
            dang_cho[:] = [repo, tk, giao(repo, tk, job, api), bay_gio()]
            return
        except (RuntimeError, subprocess.SubprocessError, KeyError, ValueError) as e:
            print(f"LỖI {repo}: {e}", flush=True)


def cai():
    d = pathlib.Path.home() / ".config/systemd/user"
    d.mkdir(parents=True, exist_ok=True)
    dich = pathlib.Path.home() / ".local/bin/tsu-ci-dieu-phoi"
    dich.parent.mkdir(parents=True, exist_ok=True)
    dich.write_bytes(pathlib.Path(__file__).read_bytes())
    dich.chmod(0o755)
    (d / "tsu-ci-dieu-phoi.service").write_text(
        "[Unit]\nDescription=Bộ điều phối máy chạy CI tsu-ci (ADR-0064)\n\n[Service]\n"
        f"# gh cài tay ở ~/.local/bin mới hơn bản của hệ điều hành; bản cũ không đọc được nhiều tài khoản.\nEnvironment=PATH=%h/.local/bin:/usr/local/bin:/usr/bin:/bin\nExecStart=/usr/bin/python3 -I {dich}\nRestart=always\nRestartSec=60\n\n[Install]\nWantedBy=default.target\n", encoding="utf-8")
    subprocess.run(["systemctl", "--user", "daemon-reload"], check=True)
    subprocess.run(["systemctl", "--user", "enable", "--now", "tsu-ci-dieu-phoi.service"], check=True)
    subprocess.run(["systemctl", "--user", "restart", "tsu-ci-dieu-phoi.service"], check=True)
    print(f"đã bật; danh sách repo ở {DS}")


def main():
    if sys.argv[1:] == ["--cai"]:
        return cai()
    if sys.argv[1:] not in ([], ["--mot-vong"]):
        sys.exit(__doc__)
    if not HANG.parent.is_dir():
        sys.exit("chưa cài dịch vụ hệ thống: sudo bash scripts/runner-ci/cai-dat.sh")
    try:
        dang_cho = json.loads(NHO.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        dang_cho = []
    while True:
        try:
            mot_vong(dang_cho)
            NHO.parent.mkdir(parents=True, exist_ok=True)
            NHO.write_text(json.dumps(dang_cho), encoding="utf-8")
        except OSError as e:
            print(f"LỖI {e}", flush=True)
        if sys.argv[1:]:
            return
        time.sleep(60)


if __name__ == "__main__":
    main()
