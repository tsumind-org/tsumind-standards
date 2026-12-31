# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - cổng 5e chưa nhận đường nâng bản kê bằng OIDC

- **Mã phiếu**: KN-0107
- **Từ**: TsuGameLabs/tsumind-game-kit (máy `lm`) - **Đến**: tsumind-org/tsumind-standards
- **Thời điểm**: 31/12/2026
- **Trạng thái**: XONG
- **Ưu tiên / hạn**: cao, trước 01/01/2027 (mục `version_raise` chuyển từ LƯU Ý sang TRƯỢT)
- **AKB**: không

## 1. Bối cảnh

Năm repo trò chơi nâng bản kê bằng OIDC (hướng của XD-0113), không giữ bí mật dài hạn. Cổng 5e chỉ nhận workflow chứa `nang-ban-ke.py` hoặc
`/api/versions/raise/`, nên làm đúng vẫn bị báo "chưa gọi". Từ 01/01/2027 mọi PR của năm repo này sẽ trượt. Issue: #650.

Phiếu chỉ gửi đề xuất, không sửa mã, vì máy `dell` đang giữ repo (ADR-0055 mục 2.1).

## 2. Việc / đề xuất cụ thể

- [x] Áp bản vá ở mục 3: cổng nhận thêm `/api/versions/raise-oidc/`, vẫn đòi `environment: versions`; kèm ba ca kiểm thử.
- [x] `APP_INTEGRITY.md` mục 2.1.3 điểm 7: ghi thêm đường OIDC; tăng số bản, CHANGELOG, manifest.
- [ ] Việc sau, không gấp (chuyển sang `BG-0050`): `nang-ban-ke.py` nhận số bản `a.b.c` (máy chủ nhận `^\d{1,4}\.\d{1,4}\.\d{1,6}$`, script chỉ nhận `YY.M.DDNN`), url do repo
      khai và OIDC theo XD-0113.

## 3. Bằng chứng

Thử trên bản sao của `13.185.1`: có vá thì `test-check-app-integrity.sh` đạt hết; bỏ vá ở cổng thì ca "đường OIDC raise-oidc được nhận" trượt.
Chưa chạy các bộ test khác. Bản vá:

```diff
diff --git a/scripts/check-standards.sh b/scripts/check-standards.sh
index 66ef9b2..c1fe3ca 100755
--- a/scripts/check-standards.sh
+++ b/scripts/check-standards.sh
@@ -579,8 +579,8 @@ else:
     s = "\n".join(l for l in s.splitlines() if not l.lstrip().startswith("#"))
     if not re.search(r"(?m)^\s*environment:\s*['\"]?versions['\"]?\s*(#.*)?$|^\s*environment:\s*(#.*)?\n\s+name:\s*['\"]?versions['\"]?\s*(#.*)?$", s):
         loi.append(f"{wf} chưa có job khai environment: versions")
-    if "nang-ban-ke.py" not in s and "/api/versions/raise/" not in s:
-        loi.append(f"{wf} chưa gọi .standards/scripts/nang-ban-ke.py (hoặc /api/versions/raise/)")
+    if "nang-ban-ke.py" not in s and not re.search(r"/api/versions/raise(-oidc)?/", s):
+        loi.append(f"{wf} chưa gọi .standards/scripts/nang-ban-ke.py (hoặc /api/versions/raise/, /api/versions/raise-oidc/)")
 ch = d.get("channels") if isinstance(d.get("channels"), list) else []
 if "winget" in ch and not re.fullmatch(r"[A-Za-z0-9]+(\.[A-Za-z0-9]+)+", str(vr.get("winget", ""))):
     loi.append('"channels" có winget mà thiếu/sai "version_raise.winget" (vd. tsumind.TsuDisk)')
diff --git a/scripts/test-check-app-integrity.sh b/scripts/test-check-app-integrity.sh
index bca94bb..a57b56f 100755
--- a/scripts/test-check-app-integrity.sh
+++ b/scripts/test-check-app-integrity.sh
@@ -107,6 +107,12 @@ expect "url releases/latest bị bắt, lời gọi API GitHub không" luu-y "na
 out_rl="$(section5e)"; if grep -q 'nang-sai.yml:7' <<< "$out_rl"; then echo "  SAI   gh api repos/.../releases/latest bị bắt nhầm"; FAILED=1; else echo "  ĐÚNG gh api repos/.../releases/latest không bị bắt"; fi
 printf 'on: push\njobs:\n  n:\n    environment:\n      name: versions # Environment riêng\n    steps:\n      - run: python3 -I .standards/scripts/nang-ban-ke.py --channel github --version 26.12.0101\n      - run: echo "Tải bản mới nhất https://github.com/o/x/releases/latest/download/x.exe" >> notes.md\n' > .github/workflows/nang-sai.yml
 expect "environment dạng name: có chú thích + link releases/latest trong ghi chú không bị bắt" dat "Environment versions"
+printf 'on: push\njobs:\n  n:\n    environment: versions\n    steps:\n      - run: curl -X POST https://tsumind.com/api/versions/raise-oidc/x/github -d "$than"\n' > .github/workflows/nang-sai.yml
+expect "đường OIDC raise-oidc được nhận" dat "Environment versions"
+printf 'on: push\njobs:\n  n:\n    environment: versions\n    steps:\n      # /api/versions/raise-oidc/x/github\n      - run: echo chưa nâng\n' > .github/workflows/nang-sai.yml
+expect "raise-oidc chỉ nằm trong chú thích không tính" luu-y "chưa gọi"
+printf 'on: push\njobs:\n  n:\n    environment: versions\n    steps:\n      - run: curl -X POST https://tsumind.com/api/versions/raise-oidc/x/github -d "{\\"url\\":\\"https://github.com/o/x/releases/latest\\"}"\n' > .github/workflows/nang-sai.yml
+expect "đường OIDC cũng cấm url releases/latest" luu-y "nang-sai.yml:6 dùng releases/latest"
 rm .github/workflows/nang-sai.yml
 printf '%s,"version_raise":{"environment":"versions","workflow":".github/workflows/kenh-phat-hanh.yml"}}\n' "$BASE_WS" > app-integrity.json
 expect "channels winget+scoop thiếu khai" luu-y "version_raise.winget"
```

## 4. Bài học rút ra

- Cổng tìm theo chuỗi phải thêm chuỗi mới cùng lúc với việc máy chủ mở đường mới.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**: `v13.185.2` áp nguyên bản vá và ba ca kiểm thử, `test-check-app-integrity.sh` đạt. Năm repo trò chơi phải đồng bộ bản này trước 01/01/2027. Việc sau về `nang-ban-ke.py` chưa làm.
- **Ngày**: 31/12/2026
