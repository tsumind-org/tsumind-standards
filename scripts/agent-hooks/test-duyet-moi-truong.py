#!/usr/bin/env python3
"""test-duyet-moi-truong.py - kiểm thử duyet-moi-truong.py bằng dữ liệu giả (không gọi GitHub, không đọc token).

Chạy: python3 scripts/agent-hooks/test-duyet-moi-truong.py
"""
import base64
import importlib.util
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("duyet_moi_truong", os.path.join(HERE, "duyet-moi-truong.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.NHAT_KY = os.path.join(tempfile.mkdtemp(), "duyet-moi-truong.log")

DAU_DS = "# ghi chú\nlogin\tnhan_gh\tvai_tro\tpham_vi\tghi_chu\nnguyentrangtinhsu\tnguyentrangtinhsu\tnguoi-duyet\t-\t-\n"
DONG_AGENT = "tsumind-tsudev\ttsumind-tsudev\tagent\to\tx\n"
USER_AGENT = {"id": m.ID_AGENT, "login": "tsumind-tsudev"}


def tep_ds(nd):
    p = os.path.join(tempfile.mkdtemp(), "ds.tsv")
    with open(p, "wb") as f:
        f.write(nd if isinstance(nd, bytes) else nd.encode())
    return p


m.DS_TAI_KHOAN = tep_ds(DAU_DS + DONG_AGENT)  # không phụ thuộc danh sách của máy chạy test


def ca_nap_agent():
    """HD-0249: tài khoản agent lấy từ danh sách máy, đối chiếu ID thật; sai gì cũng dừng."""
    goc = (m.chay, m.DS_TAI_KHOAN, m.LOGIN_AGENT, m.TAI_KHOAN_AGENT)
    moi = "tsumind-dev\tnhan-cu\tagent\to\tx\n"
    ky = [("bình thường", DAU_DS + DONG_AGENT, USER_AGENT, 0, ("tsumind-tsudev", "tsumind-tsudev")),
          ("đã đổi tên, giữ nhãn cũ", DAU_DS + moi, {"id": m.ID_AGENT, "login": "tsumind-dev"}, 0, ("tsumind-dev", "nhan-cu")),
          ("nhãn trỏ tài khoản khác", DAU_DS + "tsumind-tsudev\tnguyentrangtinhsu\tagent\to\tx\n", {"id": 75172546, "login": "nguyentrangtinhsu"}, 0, 1),
          ("người lạ chiếm tên", DAU_DS + DONG_AGENT, {"id": 5, "login": "tsumind-tsudev"}, 0, 1),
          ("đã đổi tên, chưa sửa danh sách", DAU_DS + DONG_AGENT, {"id": m.ID_AGENT, "login": "tsumind-dev"}, 0, 1),
          ("hai dòng agent", DAU_DS + DONG_AGENT + moi, USER_AGENT, 0, 2), ("không có dòng agent", DAU_DS, USER_AGENT, 0, 2),
          ("nhãn trống", DAU_DS + "tsumind-tsudev\t\tagent\n", USER_AGENT, 0, 2), ("UTF-8 hỏng", (DAU_DS + DONG_AGENT).encode() + b"\xff\n", USER_AGENT, 0, 2),
          ("thiếu tệp", None, USER_AGENT, 0, 2), ("gh lỗi", DAU_DS + DONG_AGENT, USER_AGENT, 1, 2)]
    try:
        for ten, nd, u, rc, mong in ky:
            nhan = []

            def gia(cmd, token_user=None, nhap=None):
                assert cmd == ["gh", "api", "user"], cmd
                nhan.append(token_user)
                return rc, json.dumps(u)
            m.chay, m.LOGIN_AGENT, m.TAI_KHOAN_AGENT = gia, "", ""
            m.DS_TAI_KHOAN = tep_ds(nd) if nd is not None else "/khong/co"
            try:
                m.nap_agent()
                kq = (m.LOGIN_AGENT, m.TAI_KHOAN_AGENT)
                assert nhan == [kq[1]], "phải kiểm bằng đúng nhãn sẽ dùng"
            except m.TruotRaoChan as e:
                kq = e.ma
                assert m.TAI_KHOAN_AGENT == "", "trượt mà vẫn đặt nhãn"
            assert kq == mong, f"{ten}: {kq} != {mong}"
    finally:
        m.chay, m.DS_TAI_KHOAN, m.LOGIN_AGENT, m.TAI_KHOAN_AGENT = goc
    print(f"OK  nạp tài khoản agent, đối chiếu ID thật: {len(ky)} ca (HD-0249)")


ca_nap_agent()

SHA = "a" * 40
REPO = "tsumind-org/x"
WF = "name: deploy\non:\n  push:\n    branches: [main]\n  workflow_dispatch:\njobs: {}\n"
WF_INPUT = "on:\n  workflow_dispatch:\n    inputs:\n      sha256:\n        required: true\njobs: {}\n"
VAI = {"tsumind-tsudev": "agent", "nguyentrangtinhsu": "nguoi-duyet", "la": "ngoai"}
LY = "triển khai website sau PR đã gộp"
RA = "đã rà workflow + diff đã gộp: không đổi bước ký, không bí mật mới, không action mới"


def ca(ten, mong, *, may=0, run=None, ss="identical", prs=None, reviews=None, wf_cu=WF, wf_moi=None, cho=None, ly_do=LY,
       ra_doc_lap="", input_da_chot="", post_rc=0, thu=False, them_ky=(), the=None, nhanh=(), the_tag=None, refs_loi=False, env_cfg=None, loi_ra=None, secret=("CLOUDFLARE_API_TOKEN",)):
    r = {"status": "waiting", "event": "push", "head_branch": "main", "head_sha": SHA, "path": ".github/workflows/deploy.yml",
         "actor": {"login": "tsumind-tsudev"}, "triggering_actor": {"login": "tsumind-tsudev"},
         "head_repository": {"full_name": REPO}}
    r.update(run or {})
    prs = [{"number": 5, "merged_at": "2026-12-05T00:00:00Z", "base": {"ref": "main"}}] if prs is None else prs
    reviews = [{"state": "APPROVED"}] if reviews is None else reviews
    wf_moi = wf_cu if wf_moi is None else wf_moi
    cho = [{"environment": {"id": 11, "name": "production"}, "current_user_can_approve": True}] if cho is None else cho
    goi = []

    def gia(cmd, token_user=None, nhap=None):
        goi.append((cmd, token_user, nhap))
        if cmd[:2] == ["bash", m.KIEM]:
            if len(cmd) == 2:
                return may, ""
            if cmd[2] == "--vai-tro":
                return 0, VAI.get(cmd[3], "ngoai") + "\n"
        if cmd == ["gh", "api", "user"]:
            return 0, json.dumps(USER_AGENT)
        if cmd[:2] == ["gh", "api"] and "-X" not in cmd:
            p = cmd[-1]
            if "/git/matching-refs/" in p:
                assert p.endswith(f"/{r['head_branch']}?per_page=100"), f"URL matching-refs lạ {p}"
                if refs_loi:
                    return 1, ""
                if "/matching-refs/tags/" in p:
                    return 0, json.dumps(the or [])
                return 0, json.dumps([{"ref": f"refs/heads/{n}"} for n in nhanh])
            if "/git/tags/" in p:
                if callable(the_tag):
                    return 0, json.dumps(the_tag(p))
                return 0, json.dumps(the_tag or {})
            if p.endswith("/pending_deployments"):
                return 0, json.dumps(cho)
            if p.endswith("/secrets?per_page=100"):
                return (1, "") if secret is None else (0, json.dumps({"total_count": len(secret), "secrets": [{"name": n} for n in secret]}))
            if "/environments/" in p:
                if env_cfg is None:
                    return 1, ""
                return 0, json.dumps(env_cfg)
            if p.endswith("/actions/runs/9"):
                return 0, json.dumps(r)
            if p == f"repos/{REPO}":
                return 0, json.dumps({"default_branch": "main"})
            if "/compare/" in p:
                return 0, json.dumps({"status": ss})
            if p.endswith(f"/commits/{SHA}/pulls"):
                return 0, json.dumps(prs)
            if "/reviews" in p:
                return 0, json.dumps(reviews)
            if "/contents/" in p:
                nd = wf_cu if p.endswith(f"ref={SHA}") else wf_moi
                if nd is None:
                    return 1, ""
                return 0, json.dumps({"content": base64.b64encode(nd.encode()).decode()})
        if cmd[:4] == ["gh", "api", "-X", "POST"]:
            return post_rc, "{}"
        raise AssertionError(f"lệnh lạ {cmd}")

    goc = m.chay
    m.chay = gia
    import contextlib
    import io
    buf = io.StringIO()
    try:
        with contextlib.redirect_stderr(buf):
            rc = m.main(["--repo", REPO, "--run", "9"] + (["--ly-do", ly_do] if ly_do else [])
                    + (["--ra-doc-lap", ra_doc_lap] if ra_doc_lap else [])
                    + (["--input-da-chot", input_da_chot] if input_da_chot else []) + (["--thu"] if thu else [])
                    + [x for k in them_ky for x in ("--moi-truong-ky", k)])
    finally:
        m.chay = goc
    if loi_ra is not None:
        for mau in loi_ra:
            if mau.startswith("!"):
                assert mau[1:] not in buf.getvalue(), f"không được có `{mau[1:]}`: {buf.getvalue()}"
            else:
                assert mau in buf.getvalue(), f"thiếu `{mau}` trong: {buf.getvalue()}"
    post = [g for g in goi if g[0][:4] == ["gh", "api", "-X", "POST"]]
    if rc == 0 and not thu:
        assert post and post[0][1] == "tsumind-tsudev", "duyệt phải bằng tài khoản agent"
        than = json.loads(post[0][2])
        assert than["state"] == "approved" and than["environment_ids"] == [e["environment"]["id"] for e in cho]
    elif not post_rc:
        assert not post, "trượt (hoặc --thu) mà vẫn gọi duyệt"
    return ten, rc == mong, rc, mong


THE = "v26.12.0801"
THE_DUNG = [{"ref": f"refs/tags/{THE}", "object": {"type": "commit", "sha": SHA}}]
THE_ANN = [{"ref": f"refs/tags/{THE}", "object": {"type": "tag", "sha": "b" * 40}}]
PUSH_THE = {"head_branch": THE, "path": ".github/workflows/release.yml"}
KY = [{"environment": {"id": 12, "name": "packages"}, "current_user_can_approve": True}]
KHONG_QUYEN = [{"environment": {"id": 12, "name": "production"}, "current_user_can_approve": False}]
CAC_CA = [
    ca("push trên main, PR đã Approve ⇒ duyệt", 0),
    ca("--thu ⇒ đạt, không duyệt", 0, thu=True),
    ca("thiếu --ly-do ⇒ trượt", 1, ly_do=""),
    ca("máy sai tài khoản ⇒ trượt", 1, may=1),
    ca("actor ngoài máy ⇒ 4", 4, run={"actor": {"login": "la"}}),
    ca("triggering_actor ngoài máy ⇒ 4", 4, run={"triggering_actor": {"login": "la"}}),
    ca("actor là người duyệt trên máy ⇒ duyệt", 0, run={"triggering_actor": {"login": "nguyentrangtinhsu"}}),
    ca("không ở trạng thái chờ ⇒ trượt", 1, run={"status": "completed"}),
    ca("sự kiện pull_request_target ⇒ trượt", 1, run={"event": "pull_request_target"}),
    ca("sự kiện workflow_run ⇒ trượt", 1, run={"event": "workflow_run"}),
    ca("nhánh khác main ⇒ trượt", 1, run={"head_branch": "feat/x"}),
    ca("mã từ fork ⇒ trượt", 1, run={"head_repository": {"full_name": "la/x"}}),
    ca("head_sha không nằm trong main ⇒ trượt", 1, ss="diverged"),
    ca("head_sha không thuộc PR đã gộp ⇒ trượt", 1, prs=[]),
    ca("PR gộp vào nhánh khác ⇒ trượt", 1, prs=[{"number": 5, "merged_at": "x", "base": {"ref": "dev"}}]),
    ca("PR chưa có Approve ⇒ trượt", 1, reviews=[{"state": "COMMENTED"}]),
    ca("workflow đổi sau head_sha ⇒ trượt", 1, wf_moi=WF + "# đổi\n"),
    ca("workflow không đọc được ⇒ trượt", 1, wf_cu=None),
    ca("đường dẫn workflow lạ ⇒ trượt", 1, run={"path": "../x.yml"}),
    ca("dispatch có input thiếu --input-da-chot ⇒ trượt", 1, run={"event": "workflow_dispatch"}, wf_cu=WF_INPUT),
    ca("dispatch có input + --input-da-chot ⇒ duyệt", 0, run={"event": "workflow_dispatch"}, wf_cu=WF_INPUT,
       input_da_chot="sha256=abc theo phiếu XD-0003 mục 5"),
    ca("dispatch không input ⇒ duyệt", 0, run={"event": "workflow_dispatch"}),
    ca("không Environment nào chờ ⇒ trượt", 1, cho=[]),
    ca("agent không có quyền duyệt ⇒ trượt", 1, cho=[{"environment": {"id": 11, "name": "production"}, "current_user_can_approve": False}]),
    # KN-0038: trượt quyền duyệt ⇒ in cấu hình Environment (chỉ đọc) + điểm vướng
    ca("KN-0038: chỉ nguoi-duyet + prevent_self_review ⇒ gợi ý cả hai điểm vướng", 1, cho=KHONG_QUYEN,
       env_cfg={"protection_rules": [{"type": "required_reviewers", "prevent_self_review": True,
                                      "reviewers": [{"type": "User", "reviewer": {"login": "nguyentrangtinhsu"}}]}]},
       loi_ra=["Required reviewers = [nguyentrangtinhsu]", "prevent_self_review = true", "không có trong Required reviewers",
               "là người kích hoạt", "ADR-0022"]),
    ca("KN-0038: có agent, chỉ vướng self-review", 1, cho=KHONG_QUYEN,
       env_cfg={"protection_rules": [{"type": "required_reviewers", "prevent_self_review": True,
                                      "reviewers": [{"type": "User", "reviewer": {"login": "tsumind-tsudev"}}]}]},
       loi_ra=["là người kích hoạt", "!không có trong Required reviewers"]),
    ca("KN-0038: không đọc được cấu hình Environment ⇒ vẫn trượt 1, báo không gợi ý được", 1, cho=KHONG_QUYEN, env_cfg=None,
       loi_ra=["không đọc được cấu hình Environment"]),
    ca("KN-0038: cấu hình JSON lạ (list) ⇒ vẫn trượt 1 + báo không đọc được", 1, cho=KHONG_QUYEN, env_cfg=[1, 2],
       loi_ra=["không đọc được cấu hình Environment"]),
    ca("KN-0038: chỉ có team ⇒ ghi chưa kiểm thành viên team", 1, cho=KHONG_QUYEN,
       env_cfg={"protection_rules": [{"type": "required_reviewers", "prevent_self_review": False,
                                      "reviewers": [{"type": "Team", "reviewer": {"slug": "maintainers"}}]}]},
       loi_ra=["team:maintainers", "chưa kiểm thành viên team"]),
    ca("Environment tên thường nhưng chứa khoá ký ⇒ trượt", 1, secret=("ANDROID_KEYSTORE_BASE64",), loi_ra=["Environment KÝ (production)"]),
    ca("không đọc được tên secret ⇒ 2, không duyệt", 2, secret=None),
    ca("Environment ký, agent không có quyền ⇒ báo chủ dự án, không gợi ý thêm người duyệt", 1,
       cho=[{"environment": {"id": 12, "name": "release"}, "current_user_can_approve": False}],
       loi_ra=["Environment KÝ (release)", "actions/runs/9", "!Required reviewers"]),
    ca("Environment ký thiếu rà độc lập ⇒ trượt", 1, cho=KY),
    ca("Environment ký rà độc lập quá ngắn ⇒ trượt", 1, cho=KY, ra_doc_lap="ok"),
    ca("Environment ký dù có rà độc lập ⇒ vẫn trượt", 1, cho=KY, ra_doc_lap=RA),
    ca("hai Environment, một là ký, thiếu rà ⇒ trượt", 1,
       cho=[{"environment": {"id": 11, "name": "production"}, "current_user_can_approve": True}] + KY),
    ca("Environment `release-win` là ký ⇒ trượt khi thiếu rà", 1,
       cho=[{"environment": {"id": 13, "name": "release-win"}, "current_user_can_approve": True}]),
    ca("sự kiện release (head_branch là thẻ) ⇒ duyệt", 0, run={"event": "release", "head_branch": "v1.2.3"}),
    ca("sự kiện release, sha ngoài main ⇒ trượt", 1, run={"event": "release", "head_branch": "v1.2.3"}, ss="diverged"),
    ca("--moi-truong-ky `production` thiếu rà ⇒ trượt", 1, them_ky=("production",)),
    ca("--moi-truong-ky `production` dù có rà ⇒ vẫn trượt", 1, them_ky=("production",), ra_doc_lap=RA),
    ca("GitHub từ chối duyệt ⇒ 2", 2, post_rc=1),
    # XD-0030: push theo thẻ v* (khuôn phát hành chuẩn)
    ca("push thẻ trỏ head_sha thuộc main ⇒ duyệt", 0, run=PUSH_THE, the=THE_DUNG),
    ca("push thẻ + Environment ký dù có rà ⇒ vẫn trượt", 1, run=PUSH_THE, the=THE_DUNG, cho=KY, ra_doc_lap=RA),
    ca("push thẻ + Environment ký thiếu rà ⇒ trượt", 1, run=PUSH_THE, the=THE_DUNG, cho=KY),
    ca("push thẻ SemVer + beta ⇒ duyệt", 0, run={"head_branch": "v13.60.0-rc.1"},
       the=[{"ref": "refs/tags/v13.60.0-rc.1", "object": {"type": "commit", "sha": SHA}}]),
    ca("push thẻ annotated trỏ head_sha ⇒ duyệt", 0, run=PUSH_THE, the=THE_ANN, the_tag={"object": {"type": "commit", "sha": SHA}}),
    ca("push thẻ annotated trỏ commit khác ⇒ trượt", 1, run=PUSH_THE, the=THE_ANN, the_tag={"object": {"type": "commit", "sha": "c" * 40}}),
    ca("push thẻ trỏ commit ngoài main ⇒ trượt", 1, run=PUSH_THE, the=THE_DUNG, ss="diverged"),
    ca("push thẻ, commit không thuộc PR Approve ⇒ trượt", 1, run=PUSH_THE, the=THE_DUNG, prs=[]),
    ca("push thẻ đã bị dời sang commit khác ⇒ trượt", 1, run=PUSH_THE,
       the=[{"ref": f"refs/tags/{THE}", "object": {"type": "commit", "sha": "c" * 40}}]),
    ca("push tên khớp khuôn nhưng không có thẻ (chỉ khớp tiền tố) ⇒ trượt", 1, run=PUSH_THE,
       the=[{"ref": f"refs/tags/{THE}9", "object": {"type": "commit", "sha": SHA}}]),
    ca("push có nhánh trùng tên thẻ ⇒ trượt", 1, run=PUSH_THE, the=THE_DUNG, nhanh=(THE,)),
    ca("push nhánh tên khác khuôn thẻ ⇒ trượt", 1, run={"head_branch": "release/x"}, the=THE_DUNG),
    ca("push thẻ sai khuôn (tiền tố tên) ⇒ trượt", 1, run={"head_branch": "tsux-v26.12.0801"},
       the=[{"ref": "refs/tags/tsux-v26.12.0801", "object": {"type": "commit", "sha": SHA}}]),
    ca("workflow_dispatch trên thẻ ⇒ trượt", 1, run={"event": "workflow_dispatch", "head_branch": THE}, the=THE_DUNG),
    ca("push head_branch rỗng ⇒ trượt", 1, run={"head_branch": ""}),
    ca("matching-refs lỗi mạng ⇒ 2", 2, run=PUSH_THE, the=THE_DUNG, refs_loi=True),
    ca("thẻ annotated lồng quá 5 tầng ⇒ trượt", 1, run=PUSH_THE, the=THE_ANN,
       the_tag=lambda p: {"object": {"type": "tag", "sha": "d" * 40}}),
    ca("thẻ annotated trỏ SHA lạ ⇒ 2", 2, run=PUSH_THE, the=[{"ref": f"refs/tags/{THE}", "object": {"type": "tag", "sha": "xyz"}}]),
    ca("git/tags thiếu object ⇒ trượt", 1, run=PUSH_THE, the=THE_ANN, the_tag={"sha": "b" * 40}),
]

# Nhật ký không ghi được ⇒ không duyệt (fail-closed, ADR-0022 2.2.7): trỏ NHAT_KY vào thư mục con của một TỆP.
_cu = m.NHAT_KY
_tep = os.path.join(tempfile.mkdtemp(), "la-tep")
open(_tep, "w").close()
m.NHAT_KY = os.path.join(_tep, "khong-the", "log")
CAC_CA.append(ca("nhật ký không ghi được ⇒ 2, không duyệt", 2))
m.NHAT_KY = _cu

_nguon = open(os.path.join(HERE, "..", "cau-hinh-phat-hanh.py"), encoding="utf-8").read()
CAC_CA.append(("SECRET_KY trùng cau-hinh-phat-hanh.py", f'SECRET_KY = re.compile(r"{m.SECRET_KY.pattern}")' in _nguon, "lệch", "trùng"))

dat = sum(1 for c in CAC_CA if c[1])
for ten, ok, rc, mong in CAC_CA:
    print(("  ok   " if ok else "  HỎNG ") + ten + ("" if ok else f" (mong {mong}, được {rc})"))
print(f"{dat}/{len(CAC_CA)} dat")
sys.exit(0 if dat == len(CAC_CA) else 1)
