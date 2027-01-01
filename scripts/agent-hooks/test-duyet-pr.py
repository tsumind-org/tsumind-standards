#!/usr/bin/env python3
"""test-duyet-pr.py - kiểm thử duyet-pr.py bằng dữ liệu giả (không gọi GitHub, không đọc token).

Thay hàm `chay` của mô-đun bằng bộ giả trả kết quả theo lệnh. Chạy: python3 scripts/agent-hooks/test-duyet-pr.py
"""
import base64
import importlib.util
import json
import os
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("duyet_pr", os.path.join(HERE, "duyet-pr.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.NHAT_KY = os.path.join(tempfile.mkdtemp(), "duyet-pr.log")
m.ngu = lambda _giay: None  # không chờ thật khi chờ cổng bản quyền
m.KIEM = os.path.join(os.path.dirname(HERE), "kiem-tai-khoan-may.sh")  # phân loại tệp thật (không cần mạng)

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


def diff_cua(tep: dict) -> str:
    out = []
    for p, (them, bo) in tep.items():
        out.append(f"diff --git a/{p} b/{p}\n--- a/{p}\n+++ b/{p}\n@@ -1 +1 @@")
        out += [f"-{d}" for d in bo] + [f"+{d}" for d in them]
    return "\n".join(out) + "\n"


def ca(ten, mong, *, may=0, pr_may=0, pr=None, runs=None, statuses=None, tep=None, ghim=None, da_ra="", reviews_rc=0, reviews_out="{}", merge_out=None, ra_doc_lap="", gop=False, merge_rc=0, so_sanh="identical",
       cfg_bq=None, sau_chay_lai="success", rerun_rc=0, tep_api=None, cfg_loi=False, sha_doi=False, cong_trung=False, commits=None,
       kiem=None, than_co=None, approve_roi_truot=False, diff_rc=0, rules=None, the=None, bang_loi=False, tung_co=False):
    so = os.path.join(os.path.dirname(m.NHAT_KY), m.REPO_CO_BANG)
    with open(so, "w", encoding="utf-8") as f:
        f.write("tsumind-org/x\n" if tung_co else "")
    pr = pr or {"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "clean",
                "head": {"sha": SHA}, "base": {"repo": {"default_branch": "main"}}}
    runs = [{"name": "build", "status": "completed", "conclusion": "success"}] if runs is None else runs
    tep = {"src/a.ts": (["x"], ["y"])} if tep is None else tep
    goi = []
    da_chay_lai = []
    doc_pr = []
    run_bq = [{"id": 2, "name": m.CHECK_BAN_QUYEN, "status": "completed", "conclusion": sau_chay_lai,
               "details_url": "https://github.com/tsumind-org/x/actions/runs/123/job/9"}]
    if tep_api is None:
        tep_api_ = [{"filename": k, "status": "modified",
                     "patch": "@@ -1 +1 @@\n" + "\n".join([f"-{d}" for d in b] + [f"+{d}" for d in t])} for k, (t, b) in tep.items()]
    else:
        tep_api_ = tep_api
    kiem_that = m.chay.__wrapped__ if hasattr(m.chay, "__wrapped__") else None

    def gia(cmd, token_user=None, nhap=None):
        goi.append((cmd, token_user))
        if cmd[:2] == ["bash", m.KIEM]:
            if len(cmd) == 2:
                return may, ""
            if cmd[2] == "--pr":
                return pr_may, ""
            return kiem_that(cmd, nhap=nhap)
        if cmd == ["gh", "api", "user"]:
            return 0, json.dumps(USER_AGENT)
        if cmd[:2] == ["gh", "api"] and "-X" not in cmd:
            path = cmd[-1]
            if path.endswith(f"/pulls/7"):
                doc_pr.append(1)
                if sha_doi and len(doc_pr) > 1:
                    return 0, json.dumps(dict(pr, head={"sha": "c" * 40}))
                return 0, json.dumps(pr)
            if "/rules/branches/" in path:
                return 0, json.dumps(rules or [])
            if "/pulls/7/commits" in path:
                return 0, json.dumps(commits or [])
            if "/pulls/7/files" in path:
                return 0, json.dumps(tep_api_)
            if "/check-runs" in path and "check_name=" in path:
                if da_chay_lai:
                    return 0, json.dumps({"check_runs": run_bq})
                return 0, json.dumps({"check_runs": [dict(r, id=1, details_url="https://github.com/tsumind-org/x/actions/runs/123/job/1")
                                                     for r in runs if r["name"] == m.CHECK_BAN_QUYEN]})
            if "/check-runs" in path:
                return 0, json.dumps({"check_runs": runs + ([dict(runs[-1])] if cong_trung else [])})
            if "config/ban-quyen.json" in path:
                if cfg_loi:
                    return 1, ""
                if cfg_bq is None:
                    return 1, json.dumps({"message": "Not Found", "status": "404"})
                return 0, json.dumps({"content": base64.b64encode(json.dumps(cfg_bq).encode()).decode()})
            if "ref=refs/tsumind/dieu-phoi" in path:
                if bang_loi:
                    return 1, ""
                if the is None:
                    return 1, json.dumps({"message": "No commit found for the ref", "status": "404"})
                return 0, json.dumps({"content": base64.b64encode(json.dumps({"the": None if the == "trống" else the}).encode()).decode()})
            if path.endswith("/status"):
                return 0, json.dumps({"statuses": statuses or []})
            if "check-ghim-duyet.txt" in path:
                if ghim is None:
                    return 1, ""
                return 0, json.dumps({"content": base64.b64encode(ghim.encode()).decode()})
        if cmd[:3] == ["gh", "pr", "diff"]:
            return (diff_rc, "") if diff_rc else (0, diff_cua(tep))
        if cmd[:4] == ["gh", "api", "-X", "POST"] and cmd[4].endswith("/actions/runs/123/rerun"):
            assert token_user == "tsumind-tsudev", "chạy lại cổng bằng tài khoản agent"
            da_chay_lai.append(1)
            return rerun_rc, ""
        if cmd[:4] == ["gh", "api", "-X", "POST"]:
            return reviews_rc, reviews_out
        if cmd[:4] == ["gh", "api", "-X", "PUT"]:
            return merge_rc, merge_out if merge_out is not None else json.dumps({"sha": "b" * 40})
        if cmd[:2] == ["gh", "api"] and "/compare/" in cmd[-1]:
            return 0, json.dumps({"status": so_sanh})
        if cmd[:4] == ["gh", "api", "-X", "DELETE"]:
            return 0, ""
        if cmd[:2] == ["gh", "api"] and cmd[-1] == "repos/tsumind-org/x":
            return 0, json.dumps({"allow_squash_merge": False, "allow_merge_commit": True})
        raise AssertionError(f"lệnh lạ {cmd}")

    goc = m.chay
    goc_kiem = m.KIEM
    m.chay = gia
    if kiem:
        m.KIEM = kiem
    try:
        rc = m.main(["--repo", "tsumind-org/x", "--pr", "7"] + (["--da-ra", da_ra] if da_ra else [])
                    + (["--ra-doc-lap", ra_doc_lap] if ra_doc_lap else []) + (["--gop"] if gop else []))
    finally:
        m.chay = goc
        m.KIEM = goc_kiem
    approve = [g for g in goi if g[0][:4] == ["gh", "api", "-X", "POST"] and g[0][4].endswith("/reviews")]
    if rc == 0:
        assert approve and approve[0][1] == "nguyentrangtinhsu" and f"commit_id={SHA}" in approve[0][0], "Approve phải dùng nhãn người duyệt + đúng SHA"
        if than_co:
            assert any(than_co in x for x in approve[0][0]), f"nội dung Approve thiếu `{than_co}`"
    elif not approve_roi_truot and not reviews_rc and not merge_rc and so_sanh == "identical" and sau_chay_lai == "success" and not rerun_rc:
        assert not approve, "trượt mà vẫn gọi Approve"
    if rc != 0 and (sau_chay_lai != "success" or rerun_rc):
        assert not gop_goi_truoc(goi), "cổng bản quyền chưa xanh lại mà vẫn gộp"
    gop_goi = [g for g in goi if g[0][:4] == ["gh", "api", "-X", "PUT"]]
    if (the or bang_loi or tung_co) and rc != 0:
        assert approve and not gop_goi, "thẻ gộp không cho phép mà vẫn gộp"
    if da_chay_lai:
        assert approve, "chạy lại cổng mà chưa Approve"
    if gop_goi and any(r["name"] == m.CHECK_BAN_QUYEN and r.get("conclusion") == "failure" for r in runs):
        assert da_chay_lai and sau_chay_lai == "success", "gộp khi cổng bản quyền chưa xanh lại"
    if gop_goi:
        assert gop and approve, "gộp mà chưa Approve hoặc không có --gop"
        assert gop_goi[0][1] == "tsumind-tsudev" and f"sha={SHA}" in gop_goi[0][0] and "merge_method=merge" in gop_goi[0][0], \
            "gộp phải bằng tài khoản agent, ghim SHA, theo cài đặt repo"
        assert not any("--admin" in x for g in goi for x in g[0]), "không bao giờ --admin"
    elif gop and rc == 0:
        raise AssertionError("có --gop, Approve đạt mà không gộp")
    return ten, rc == mong, rc, mong


def gop_goi_truoc(goi):
    return [g for g in goi if g[0][:4] == ["gh", "api", "-X", "PUT"]]


def chay_that(cmd, token_user=None, nhap=None):
    import subprocess
    r = subprocess.run(cmd, capture_output=True, text=True, input=nhap)
    return r.returncode, r.stdout


m.chay.__wrapped__ = chay_that

BQ_DO = [{"name": "build", "status": "completed", "conclusion": "success"},
         {"name": "Bảo vệ bản quyền", "status": "completed", "conclusion": "failure"}]
WF = {".github/workflows/ci.yml": (["      run: npm test"], ["      run: npm t"])}
RA = "đã rà toàn diff: không nới quyền, không bí mật, không shell ghép chuỗi"
PR_DEP = {"state": "open", "draft": False, "user": {"login": "dependabot[bot]"}, "mergeable_state": "clean",
          "head": {"sha": SHA, "repo": {"full_name": "tsumind-org/x"}}, "base": {"repo": {"default_branch": "main"}}}
KY = {"verified": True, "reason": "valid"}
MSG_VA = "Bump x\n---\nupdated-dependencies:\n- dependency-name: x\n  dependency-version: 1.2.4\n  update-type: version-update:semver-patch\n"
MSG_MAJOR = MSG_VA.replace("semver-patch", "semver-major").replace("1.2.4", "2.0.0")
CM_DEP = {"sha": SHA, "author": {"login": "dependabot[bot]"}, "committer": {"login": "web-flow"},
          "commit": {"message": MSG_VA, "verification": KY}}
CM_DEP_MAJOR = dict(CM_DEP, commit={"message": MSG_MAJOR, "verification": KY})
CAC_CA = [
    ca("PR thường, check xanh ⇒ Approve", 0),
    ca("máy sai tài khoản ⇒ trượt", 1, may=1),
    ca("PR ngoài máy ⇒ báo ngay (4)", 4, pr_may=1),
    ca("PR nháp ⇒ trượt", 1, pr={"state": "open", "draft": True, "user": {"login": "tsumind-tsudev"}, "head": {"sha": SHA}}),
    ca("PR xung đột ⇒ trượt", 1, pr={"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "dirty", "head": {"sha": SHA}}),
    ca("tác giả là người duyệt ⇒ trượt", 1, pr={"state": "open", "draft": False, "user": {"login": "nguyentrangtinhsu"}, "head": {"sha": SHA}}),
    ca("check đỏ ⇒ trượt", 1, runs=[{"name": "build", "status": "completed", "conclusion": "failure"}]),
    ca("check đang chạy ⇒ trượt", 1, runs=[{"name": "build", "status": "in_progress"}]),
    ca("không có check ⇒ trượt", 1, runs=[]),
    ca("status cũ đỏ ⇒ trượt", 1, statuses=[{"context": "ci/x", "state": "failure"}]),
    ca("check ghim khác bản quyền đỏ, có trong danh sách main ⇒ Approve", 0,
       runs=[{"name": "build", "status": "completed", "conclusion": "success"},
             {"name": "Duyệt đúng SHA", "status": "completed", "conclusion": "failure"}], ghim="# ghim\nDuyệt đúng SHA\n"),
    ca("bản quyền trong danh sách ghim vẫn phải qua làn bản quyền (thiếu rà độc lập ⇒ trượt)", 1,
       runs=[{"name": "build", "status": "completed", "conclusion": "success"},
             {"name": "Bảo vệ bản quyền", "status": "completed", "conclusion": "failure"}], ghim="# ghim\nBảo vệ bản quyền\n", da_ra=RA),
    ca("check ghim duyệt đỏ, KHÔNG có danh sách ⇒ trượt", 1,
       runs=[{"name": "Bảo vệ bản quyền", "status": "completed", "conclusion": "failure"}]),
    ca("script cổng (làn B) thiếu --da-ra ⇒ trượt", 1, tep={"scripts/check-x.sh": (["a"], [])}),
    ca("script cổng (làn B) có --da-ra ⇒ Approve", 0, tep={"scripts/check-x.sh": (["a"], [])}, da_ra=RA),
    ca("--da-ra quá ngắn ⇒ trượt", 1, tep={"scripts/check-x.sh": (["a"], [])}, da_ra="ok"),
    ca("CODEOWNERS thiếu rà độc lập ⇒ trượt", 1, tep={".github/CODEOWNERS": (["* @x"], [])}, da_ra=RA),
    ca("ruleset thiếu rà độc lập ⇒ trượt", 1, tep={".github/rulesets/main.json": (["{}"], [])}, da_ra=RA),
    ca("khoá ký thiếu rà độc lập ⇒ trượt", 1, tep={"keys/release.pfx": (["x"], [])}, da_ra=RA),
    ca("tauri.conf.json (updater) thiếu rà độc lập ⇒ trượt", 1, tep={"src-tauri/tauri.conf.json": (["x"], [])}, da_ra=RA),
    ca("hook agent (gồm duyet-pr.py) thiếu rà độc lập ⇒ trượt", 1, tep={"scripts/agent-hooks/duyet-pr.py": (["x"], [])}, da_ra=RA),
    ca("cấu hình quyền Claude thiếu rà độc lập ⇒ trượt", 1, tep={".claude/settings.json": (["x"], [])}, da_ra=RA),
    ca("tài liệu phát hành .md ⇒ không DỪNG", 0, tep={"docs/RELEASE.md": (["x"], [])}, da_ra=RA),
    ca("workflow đổi bước thường ⇒ Approve (làn B)", 0, tep={".github/workflows/ci.yml": (["      run: npm test"], ["      run: npm t"])}, da_ra=RA),
    ca("workflow thêm permissions thiếu rà độc lập ⇒ trượt", 1, tep={".github/workflows/ci.yml": (["permissions:", "  contents: write"], [])}, da_ra=RA),
    ca("workflow dùng secrets thiếu rà độc lập ⇒ trượt", 1, tep={".github/workflows/ci.yml": (["  TOKEN: ${{ secrets.X }}"], [])}, da_ra=RA),
    ca("workflow pull_request_target thiếu rà độc lập ⇒ trượt", 1, tep={".github/workflows/ci.yml": (["on: pull_request_target"], [])}, da_ra=RA),
    ca("workflow action mới thiếu rà độc lập ⇒ trượt", 1, tep={".github/workflows/ci.yml": (["      - uses: evil/act@0123456789abcdef"], [])}, da_ra=RA),
    ca("workflow nâng SHA action cũ ⇒ Approve", 0,
       tep={".github/workflows/ci.yml": (["      - uses: actions/checkout@1111"], ["      - uses: actions/checkout@0000"])}, da_ra=RA),
    ca("GitHub từ chối Approve ⇒ lỗi 2", 2, reviews_rc=1),
    ca("làn C CODEOWNERS có rà độc lập ⇒ Approve", 0, tep={".github/CODEOWNERS": (["* @x"], [])}, da_ra=RA, ra_doc_lap=RA),
    ca("làn C workflow secrets có rà độc lập + gộp ⇒ gộp", 0,
       tep={".github/workflows/ci.yml": (["  TOKEN: ${{ secrets.X }}"], [])}, da_ra=RA, ra_doc_lap=RA, gop=True),
    ca("làn C chỉ có --da-ra ⇒ trượt", 1, tep={"keys/release.pfx": (["x"], [])}, da_ra=RA),
    ca("làn C rà độc lập quá ngắn ⇒ trượt", 1, tep={"keys/release.pfx": (["x"], [])}, da_ra=RA, ra_doc_lap="ok"),
    ca("PR thường + gộp ⇒ gộp", 0, gop=True),
    ca("thẻ gộp ở nhánh khác ⇒ không gộp", 1, gop=True, approve_roi_truot=True, the={"may": "dell", "nhanh": "dell/a", "het": time.time() + 600}),
    ca("thẻ vừa hết hạn dưới 5 phút ⇒ vẫn không gộp", 1, gop=True, approve_roi_truot=True, the={"may": "dell", "nhanh": "dell/a", "het": time.time() - 60}),
    ca("thẻ máy khác hết hạn hẳn, nhánh PR chưa cầm ⇒ không gộp", 1, gop=True, approve_roi_truot=True, the={"may": "dell", "nhanh": "dell/a", "het": time.time() - 900}),
    ca("thẻ của chính nhánh PR ⇒ gộp", 0, gop=True, the={"may": "asus", "nhanh": "asus/b", "het": time.time() + 600},
       pr={"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "clean",
           "head": {"sha": SHA, "ref": "asus/b"}, "base": {"repo": {"default_branch": "main"}}}),
    ca("có bảng, thẻ trống ⇒ không gộp", 1, gop=True, approve_roi_truot=True, the="trống"),
    ca("thẻ của chính nhánh PR đã hết hạn ⇒ không gộp", 1, gop=True, approve_roi_truot=True, the={"may": "asus", "nhanh": "asus/b", "het": time.time() - 1},
       pr={"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "clean",
           "head": {"sha": SHA, "ref": "asus/b"}, "base": {"repo": {"default_branch": "main"}}}),
    ca("máy tự đặt tên nhánh dependabot/, thẻ trống ⇒ không gộp", 1, gop=True, approve_roi_truot=True, the="trống",
       pr={"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "clean",
           "head": {"sha": SHA, "ref": "dependabot/x"}, "base": {"repo": {"default_branch": "main"}}}),
    ca("nhánh Dependabot, máy khác cầm thẻ ⇒ không gộp", 1, gop=True, approve_roi_truot=True, the={"may": "dell", "nhanh": "dell/a", "het": time.time() + 600},
       pr={"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "clean",
           "head": {"sha": SHA, "ref": "dependabot/x"}, "base": {"repo": {"default_branch": "main"}}}),
    ca("thẻ sai khuôn ⇒ lỗi 2, không gộp", 2, gop=True, approve_roi_truot=True, the={"may": "dell"}),
    ca("không đọc được bảng ⇒ lỗi 2, không gộp", 2, gop=True, approve_roi_truot=True, bang_loi=True),
    ca("bảng từng có nay mất ⇒ lỗi 2, không gộp", 2, gop=True, approve_roi_truot=True, tung_co=True),
    ca("GitHub từ chối gộp ⇒ trượt 1", 1, gop=True, merge_rc=1),
    ca("PR ngoài máy + gộp ⇒ 4, không Approve, không gộp", 4, pr_may=1, gop=True),
    ca("PR xếp chồng (base khác main) + gộp ⇒ trượt, không Approve", 1, gop=True,
       pr={"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "clean", "head": {"sha": SHA},
           "base": {"ref": "chore/x", "repo": {"default_branch": "main"}}}),
    ca("PR xếp chồng không --gop ⇒ Approve", 0,
       pr={"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "clean", "head": {"sha": SHA},
           "base": {"ref": "chore/x", "repo": {"default_branch": "main"}}}),
    ca("gộp xong commit không nằm trong main ⇒ trượt 1", 1, gop=True, so_sanh="diverged"),
    # Làn bản quyền (ADR-0023, XD-0009)
    ca("BQ: workflow thường, cổng đỏ, đủ rà ⇒ Approve + chạy lại cổng", 0, runs=BQ_DO, tep=WF, da_ra=RA, ra_doc_lap=RA),
    ca("BQ: + gộp, cổng xanh lại ⇒ gộp", 0, runs=BQ_DO, tep=WF, da_ra=RA, ra_doc_lap=RA, gop=True),
    ca("BQ: + gộp, cổng vẫn đỏ ⇒ không gộp", 1, runs=BQ_DO, tep=WF, da_ra=RA, ra_doc_lap=RA, gop=True, sau_chay_lai="failure"),
    ca("BQ: chạy lại cổng lỗi ⇒ không gộp", 1, runs=BQ_DO, tep=WF, da_ra=RA, ra_doc_lap=RA, gop=True, rerun_rc=1),
    ca("BQ: thiếu --ra-doc-lap ⇒ trượt", 1, runs=BQ_DO, tep=WF, da_ra=RA),
    ca("BQ: cổng đang chạy ⇒ trượt (chờ)", 1, runs=[{"name": "Bảo vệ bản quyền", "status": "in_progress"}], tep=WF, da_ra=RA, ra_doc_lap=RA),
    ca("BQ: LICENSE ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep={"LICENSE": (["x"], ["y"])}, da_ra=RA, ra_doc_lap=RA),
    ca("BQ: NOTICE.md ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep={"NOTICE.md": (["x"], [])}, da_ra=RA, ra_doc_lap=RA),
    ca("BQ: chính cổng ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep={"scripts/bao-ve-ban-quyen.mjs": (["x"], [])}, da_ra=RA, ra_doc_lap=RA),
    ca("BQ: cấu hình cổng (nguoi_duyet) ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep={"config/ban-quyen.json": (['"a"'], [])}, da_ra=RA, ra_doc_lap=RA),
    ca("BQ: workflow cổng ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep={".github/workflows/bao-ve-ban-quyen.yml": (["x"], [])}, da_ra=RA, ra_doc_lap=RA),
    ca("BQ: FUNDING.yml (kênh ủng hộ) ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep={".github/FUNDING.yml": (["x"], [])}, da_ra=RA, ra_doc_lap=RA),
    ca("BQ: xoá dòng Copyright ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep={"src/a.ts": ([""], ["// Copyright 2026 TsuMIND"])}, da_ra=RA, ra_doc_lap=RA),
    ca("BQ: thêm dòng © ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep={"web/index.html": (["<p>© TsuMIND</p>"], [])}, da_ra=RA, ra_doc_lap=RA),
    ca("BQ: dấu hiệu riêng của repo (nhánh mặc định) ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO,
       tep={"README.md": (["Một sản phẩm của TsuMIND"], [])}, da_ra=RA, ra_doc_lap=RA,
       cfg_bq={"dau_hieu_bao_ve": ["sản phẩm của TsuMIND"]}),
    ca("BQ: LICENSE + gộp, cổng xanh lại ⇒ gộp (ADR-0024)", 0, runs=BQ_DO, tep={"LICENSE": (["x"], [])},
       da_ra=RA, ra_doc_lap=RA, gop=True),
    # Ca lọt rào do rà độc lập opus tìm ra (05/12/2026)
    ca("BQ: đổi tên LICENSE đi chỗ khác (không dòng +/-) ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep=WF, da_ra=RA, ra_doc_lap=RA,
       tep_api=[{"filename": "docs/giay-phep.txt", "previous_filename": "LICENSE", "status": "renamed", "patch": ""}]),
    ca("BQ: đổi tên cấu hình cổng ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep=WF, da_ra=RA, ra_doc_lap=RA,
       tep_api=[{"filename": "config/x.json", "previous_filename": "config/ban-quyen.json", "status": "renamed", "patch": ""}]),
    ca("BQ: xoá dòng `-- Copyright` (Lua/SQL) ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep={"db/a.sql": ([], ["-- Copyright 2026 TsuMIND"])},
       da_ra=RA, ra_doc_lap=RA),
    ca("BQ: đường dẫn có dấu tiếng Việt/khoảng trắng ⇒ vẫn soi dấu hiệu (làn C) ⇒ Approve", 0, runs=BQ_DO,
       tep={"docs/bản quyền b/x.md": (["© TsuMIND"], [])}, da_ra=RA, ra_doc_lap=RA),
    ca("BQ: tệp không có patch (nhị phân) ⇒ làn C (ADR-0024), đủ rà ⇒ Approve", 0, runs=BQ_DO, tep=WF, da_ra=RA, ra_doc_lap=RA,
       tep_api=[{"filename": "assets/logo.png", "status": "modified"}]),
    ca("BQ: lỗi đọc cấu hình (không phải 404) ⇒ lỗi 2, không Approve", 2, runs=BQ_DO, tep=WF, da_ra=RA, ra_doc_lap=RA, cfg_loi=True),
    ca("BQ: head SHA đổi giữa lúc kiểm và Approve ⇒ trượt", 1, runs=BQ_DO, tep=WF, da_ra=RA, ra_doc_lap=RA, sha_doi=True),
    ca("BQ: hai check trùng tên cổng ⇒ trượt", 1, runs=BQ_DO, tep=WF, da_ra=RA, ra_doc_lap=RA, cong_trung=True),
    ca("đổi tên workflow (không dòng +/-) thiếu --da-ra ⇒ trượt (làn B theo tên cũ)", 1,
       tep_api=[{"filename": "docs/ci.yml", "previous_filename": ".github/workflows/ci.yml", "status": "renamed", "patch": ""}]),
    ca("tệp ngoặc kép git bỏ sót nhưng API có (CODEOWNERS) thiếu rà độc lập ⇒ trượt", 1, tep={}, da_ra=RA,
       tep_api=[{"filename": ".github/CODEOWNERS", "status": "modified", "patch": "@@ -1 +1 @@\n+* @x"}]),
    # ADR-0024 (BG-0004): phần của chủ dự án đi làn C, Dependabot tự duyệt + gộp
    ca("ADR-0024: LICENSE (không cổng) chỉ --da-ra ⇒ trượt (làn C)", 1, tep={"LICENSE": (["x"], ["y"])}, da_ra=RA),
    ca("ADR-0024: LICENSE (không cổng) đủ rà ⇒ Approve", 0, tep={"LICENSE": (["x"], ["y"])}, da_ra=RA, ra_doc_lap=RA),
    ca("ADR-0024: FUNDING.yml (không cổng) chỉ --da-ra ⇒ trượt (làn C)", 1, tep={".github/FUNDING.yml": (["x"], [])}, da_ra=RA),
    ca("ADR-0024: nội dung Approve liệt kê phần của chủ dự án", 0, runs=BQ_DO, tep={"NOTICE": (["x"], [])}, da_ra=RA, ra_doc_lap=RA,
       than_co="phần của chủ dự án (ADR-0024)"),
    ca("Dependabot vá, đủ --da-ra ⇒ Approve + gộp", 0, pr_may=3, gop=True, da_ra=RA, pr=dict(PR_DEP, title="Bump x from 1.2.3 to 1.2.4"),
       commits=[CM_DEP], than_co="PR Dependabot"),
    ca("PR của Dependabot, có bảng, thẻ trống ⇒ gộp", 0, pr_may=3, gop=True, da_ra=RA, the="trống", pr=dict(PR_DEP, title="Bump x from 1.2.3 to 1.2.4"),
       commits=[CM_DEP]),
    ca("Dependabot thiếu --da-ra ⇒ trượt", 1, pr_may=3, pr=dict(PR_DEP, title="Bump x from 1.2.3 to 1.3.0"), commits=[CM_DEP]),
    ca("Dependabot MAJOR chỉ --da-ra ⇒ trượt (cần rà độc lập)", 1, pr_may=3, da_ra=RA, pr=dict(PR_DEP, title="Bump x from 1.2.3 to 2.0.0"),
       commits=[CM_DEP]),
    ca("Dependabot 0.x đổi minor = MAJOR ⇒ trượt khi thiếu rà độc lập", 1, pr_may=3, da_ra=RA,
       pr=dict(PR_DEP, title="Bump x from 0.4.1 to 0.5.0"), commits=[CM_DEP]),
    ca("Dependabot nhóm (không đọc được phiên bản) ⇒ coi là MAJOR", 1, pr_may=3, da_ra=RA,
       pr=dict(PR_DEP, title="Bump the npm group with 3 updates"), commits=[CM_DEP]),
    ca("Dependabot MAJOR đủ rà + gộp ⇒ gộp", 0, pr_may=3, gop=True, da_ra=RA, ra_doc_lap=RA,
       pr=dict(PR_DEP, title="Bump x from 1.2.3 to 2.0.0"), commits=[dict(CM_DEP, commit={"message": MSG_MAJOR, "verification": KY})], than_co="Dependabot MAJOR"),
    ca("Dependabot có commit của người lạ ⇒ 4", 4, pr_may=3, da_ra=RA, ra_doc_lap=RA, pr=dict(PR_DEP, title="Bump x from 1.0.0 to 1.0.1"),
       commits=[{"sha": "d" * 40, "author": {"login": "evil"}, "committer": {"login": "web-flow"}, "commit": {"verification": KY}}, CM_DEP]),
    # Ca do rà độc lập opus lần 1 (05/12/2026) tìm ra
    ca("Dependabot tiêu đề báo vá nhưng metadata commit báo MAJOR ⇒ trượt khi thiếu rà độc lập", 1, pr_may=3, da_ra=RA,
       pr=dict(PR_DEP, title="Bump x from 1.2.3 to 1.2.4"), commits=[CM_DEP_MAJOR]),
    ca("Dependabot commit thiếu metadata update-type ⇒ coi là MAJOR", 1, pr_may=3, da_ra=RA,
       pr=dict(PR_DEP, title="Bump x from 1.2.3 to 1.2.4"), commits=[dict(CM_DEP, commit={"message": "Bump x", "verification": KY})]),
    ca("Dependabot tiêu đề hai cặp, cặp sau MAJOR ⇒ trượt khi thiếu rà độc lập", 1, pr_may=3, da_ra=RA,
       pr=dict(PR_DEP, title="Bump a from 1.0.0 to 1.0.1 and b from 1.0.0 to 2.0.0"), commits=[CM_DEP]),
    ca("Dependabot commit giả email (không chữ ký GitHub) ⇒ 4", 4, pr_may=3, da_ra=RA, ra_doc_lap=RA,
       pr=dict(PR_DEP, title="Bump x from 1.2.3 to 1.2.4"),
       commits=[dict(CM_DEP, commit={"message": MSG_VA, "verification": {"verified": False, "reason": "unsigned"}})]),
    ca("Dependabot committer là bot thay vì web-flow ⇒ 4", 4, pr_may=3, da_ra=RA, ra_doc_lap=RA,
       pr=dict(PR_DEP, title="Bump x from 1.2.3 to 1.2.4"), commits=[dict(CM_DEP, committer={"login": "dependabot[bot]"})]),
    ca("cờ Dependabot nhưng tác giả PR khác ⇒ 4", 4, pr_may=3, da_ra=RA, commits=[CM_DEP]),
    ca("Dependabot head khác commit cuối đã kiểm ⇒ trượt", 1, pr_may=3, da_ra=RA, pr=dict(PR_DEP, title="Bump x from 1.2.3 to 1.2.4"),
       commits=[dict(CM_DEP, sha="f" * 40)]),
    ca("gộp khi PR `behind` (admin vượt ruleset ngầm) ⇒ không gộp", 1, gop=True,
       pr={"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "behind", "head": {"sha": SHA},
           "base": {"repo": {"default_branch": "main"}}}, approve_roi_truot=True),
    ca("workflow release chỉ nâng SHA action, chỉ --da-ra ⇒ trượt (làn C)", 1,
       tep={".github/workflows/release.yml": (["      - uses: actions/checkout@1111"], ["      - uses: actions/checkout@0000"])}, da_ra=RA),
    ca("dòng © ở repo không có cổng, chỉ --da-ra ⇒ trượt (làn C)", 1, tep={"web/index.html": (["<p>© TsuMIND</p>"], [])}, da_ra=RA),
    ca("ảnh nhị phân ở repo không cổng ⇒ không bắt làn C", 0,
       tep_api=[{"filename": "assets/logo.png", "status": "modified"}]),
    ca("kiem-tai-khoan-may.sh --pr lỗi đọc ⇒ 2 (không coi là ngoài máy)", 2, pr_may=2),
    ca("thiếu kiem-tai-khoan-may.sh cạnh công cụ ⇒ lỗi 2, báo rõ", 2, kiem="/khong/co/kiem-tai-khoan-may.sh"),
    ca("check đỏ + gộp ⇒ không gộp", 1, gop=True, runs=[{"name": "build", "status": "completed", "conclusion": "failure"}]),
]



def ca_ly_do_ngoai_may():
    """LO-0020: thoát 4 phải nêu dòng NGOÀI MÁY/GỢI Ý của kiem-tai-khoan-may.sh --pr (stderr + nhật ký)."""
    import contextlib, io, tempfile
    out_kiem = ("NGOÀI MÁY: commit abc123 tác giả '(email không gắn tài khoản GitHub)' (ngoai) committer "
                "'(email không gắn tài khoản GitHub)' (ngoai)\nGỢI Ý: email commit không gắn tài khoản GitHub - ...\n"
                "kiem-tai-khoan-may: PR #7 là PR NGOÀI MÁY - KHÔNG Approve\n")

    def gia(cmd, token_user=None, nhap=None):
        if cmd[:2] == ["bash", m.KIEM]:
            return (1, out_kiem) if "--pr" in cmd else (0, "")
        if cmd == ["gh", "api", "user"]:
            return 0, json.dumps(USER_AGENT)
        raise AssertionError(f"lệnh lạ {cmd}")

    goc, goc_nk = m.chay, m.NHAT_KY
    with tempfile.TemporaryDirectory() as d:
        m.chay, m.NHAT_KY = gia, os.path.join(d, "duyet-pr.log")
        err = io.StringIO()
        try:
            with contextlib.redirect_stderr(err):
                rc = m.main(["--repo", "tsumind-org/x", "--pr", "7", "--da-ra", RA])
            nk = open(m.NHAT_KY, encoding="utf-8").read()
        finally:
            m.chay, m.NHAT_KY = goc, goc_nk
    e = err.getvalue()
    ok = (rc == 4 and "commit abc123" in e and "email không gắn tài khoản GitHub" in e and "GỢI Ý:" in e
          and "commit abc123" in nk and nk.count("\n") == 1)
    return "PR ngoài máy ⇒ thông điệp + nhật ký nêu sha, email không gắn tài khoản, gợi ý (LO-0020)", ok, rc, 4


CAC_CA.append(ca_ly_do_ngoai_may())


def ca_diff_qua_lon(so_tep, mong_chu):
    """KN-0036: `gh pr diff` lỗi (HTTP 406 khi > 300 tệp) ⇒ mã 2, không Approve, thông điệp nêu số tệp + cách tách PR."""
    import contextlib
    import io
    pr = {"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "clean",
          "head": {"sha": SHA}, "base": {"repo": {"default_branch": "main"}}, "changed_files": so_tep}
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        ten, ok, rc, mong = ca(f"diff lỗi, PR {so_tep} tệp", 2, pr=pr, diff_rc=1, da_ra=RA)
    e = err.getvalue()
    return f"{ten} ⇒ mã 2 + thông điệp {'tách PR' if so_tep > m.GIOI_HAN_DIFF_TEP else 'chung'} (KN-0036)", ok and (mong_chu in e) and \
        (("tách" in e.lower()) == (so_tep > m.GIOI_HAN_DIFF_TEP)), rc, mong


CAC_CA.append(ca_diff_qua_lon(366, "366 tệp > 300"))
CAC_CA.append(ca_diff_qua_lon(12, "không đọc được diff PR"))


def ca_chu_ky(ten, mong, mong_chu, khong_chu=(), **kw):
    """XD-0049: ruleset `required_signatures` + commit chưa Verified ⇒ trượt TRƯỚC Approve, nêu sha + lý do GitHub."""
    import contextlib
    import io
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        _, ok, rc, mong_ = ca(ten, mong, **kw)
    e = err.getvalue()
    ok = ok and all(c in e for c in mong_chu) and not any(c in e for c in khong_chu)
    return ten + " (XD-0049)", ok, rc, mong_


KY = [{"type": "required_signatures"}, {"type": "pull_request"}]


def cm(sha, ok, ly_do):
    return {"sha": sha * 40, "commit": {"verification": {"verified": ok, "reason": ly_do}}}


CAC_CA += [
    ca_chu_ky("bắt buộc ký, commit unknown_key ⇒ trượt 1 trước Approve", 1, ("required_signatures", "bbbbbbb unknown_key", "ADR-0032 mục 2.4"),
              rules=KY, commits=[cm("b", False, "unknown_key"), cm("a", True, "valid")]),
    ca_chu_ky("bắt buộc ký, commit unsigned + gộp ⇒ trượt, không gộp", 1, ("ccccccc unsigned",),
              rules=KY, commits=[cm("c", False, "unsigned"), cm("a", True, "valid")], gop=True),
    ca_chu_ky("bắt buộc ký, mọi commit Verified ⇒ đạt", 0, (), rules=KY, commits=[cm("a", True, "valid")]),
    ca_chu_ky("không bắt buộc ký, commit unsigned ⇒ đạt (không đọc commit)", 0, (), ("unsigned",),
              rules=[{"type": "pull_request"}], commits=[cm("c", False, "unsigned")]),
    ca_chu_ky("head đổi giữa chừng (commit cuối khác head) ⇒ không kết luận ở rào 4b", 0, (), ("unknown_key",),
              rules=KY, commits=[cm("b", False, "unknown_key")]),
    ca_chu_ky("gộp blocked + đọc luật lỗi ⇒ nêu không xác định (không nói 'không do chữ ký')", 1, ("không xác định được nguyên nhân",),
              ("không do chữ ký",), gop=True, approve_roi_truot=True, rules={"message": "lỗi"},
              pr={"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "blocked",
                  "head": {"sha": SHA}, "base": {"ref": "main", "repo": {"default_branch": "main"}}}),
    ca_chu_ky("gộp gặp blocked không do chữ ký ⇒ trượt, nêu không do chữ ký", 1, ("`blocked`", "không do chữ ký"), gop=True, approve_roi_truot=True,
              pr={"state": "open", "draft": False, "user": {"login": "tsumind-tsudev"}, "mergeable_state": "blocked",
                  "head": {"sha": SHA}, "base": {"ref": "main", "repo": {"default_branch": "main"}}}),
]

CAC_CA += [
    ca_chu_ky("Approve bị từ chối ⇒ in lý do GitHub (LO-0062)", 2, ("GitHub từ chối lượt Approve", "422", "Review cannot be requested"),
              reviews_rc=1, reviews_out=json.dumps({"message": "Unprocessable Entity", "status": "422",
                                                    "errors": ["Review cannot be requested from pull request author."]})),
    ca_chu_ky("lý do có chuỗi giống token ⇒ che (LO-0062)", 2, ("<che>",), ("ghp_",),
              reviews_rc=1, reviews_out=json.dumps({"message": "Bad credentials ghp_" + "A" * 36, "status": "401"})),
    ca_chu_ky("Approve lỗi không có nội dung ⇒ nói rõ", 2, ("không trả nội dung",), reviews_rc=1, reviews_out=""),
    ca_chu_ky("errors không phải danh sách ⇒ không văng (LO-0062)", 2, ("chỉ một lỗi",), reviews_rc=1,
              reviews_out=json.dumps({"message": "x", "errors": "chỉ một lỗi"})),
    ca_chu_ky("errors kiểu số ⇒ không văng (LO-0062)", 2, ("GitHub từ chối lượt Approve",), reviews_rc=1,
              reviews_out=json.dumps({"message": "x", "errors": 3})),
    ca_chu_ky("thân không phải JSON ⇒ in thô đã che (LO-0062)", 2, ("Bad Gateway",), reviews_rc=1, reviews_out="502 Bad Gateway"),
    ca_chu_ky("gộp bị từ chối ⇒ in lý do GitHub (LO-0062)", 1, ("từ chối gộp", "Required status check"), gop=True, merge_rc=1,
              merge_out=json.dumps({"message": "Required status check \"build\" is expected.", "status": "405"})),
]

dat = sum(1 for c in CAC_CA if c[1])
for ten, ok, rc, mong in CAC_CA:
    print(("  ok   " if ok else "  HỎNG ") + ten + ("" if ok else f" (mong {mong}, được {rc})"))
print(f"{dat}/{len(CAC_CA)} dat")
sys.exit(0 if dat == len(CAC_CA) else 1)
