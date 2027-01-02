#!/usr/bin/env bash
# test-check-network-egress.sh - test cổng egress (ADR-0008) bằng repo giả. Chạy: ./scripts/test-check-network-egress.sh
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
GATE="$HERE/check-network-egress.sh"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
PASS=0; FAILN=0

mk() { # mk <tên> ; tạo repo giả với tệp khai mặc định
  local d="$T/$1"; rm -rf "$d"; mkdir -p "$d/src" "$d/docs/adr"
  cat > "$d/network-egress.json" <<'J'
{"v":1,"product":"gia","update_hosts":["tsumind.com","github.com"],"local_network":false,
 "allow_open_in_browser":["gia.tsumind.com"],"exceptions":[],"scan_exclude":[]}
J
  echo "$d"
}
expect() { # expect <mã mong đợi> <mô tả> <thư mục> [chuỗi phải có trong thông báo - chứng minh trượt đúng lý do]
  local want="$1" name="$2" d="$3" ly="${4:-}" got ra
  ra="$("$GATE" --root "$d" 2>&1)"; got=$?
  if [[ "$got" == "$want" && "$ra" == *"$ly"* ]]; then PASS=$((PASS+1)); echo "  ok   $name"
  else FAILN=$((FAILN+1)); echo "  HỎNG $name (mong $want, được $got)"; "$GATE" --root "$d" 2>&1 | tail -3; fi
}

d=$(mk sach); echo 'const u = "https://tsumind.com/.well-known/tsumind/versions.json";' > "$d/src/a.ts"
expect 0 "chỉ máy chủ bản kê đã khai" "$d"

d=$(mk mien-con); echo 'fetch("https://objects.github.com/x")' > "$d/src/a.js"
expect 0 "miền con của miền đã khai" "$d"

d=$(mk la); echo 'fetch("https://api.analytics-la.io/v1/track")' > "$d/src/a.ts"
expect 1 "máy chủ lạ trong mã" "$d"

d=$(mk ws); echo 'new WebSocket("wss://relay.ngoai.net/s")' > "$d/src/a.js"
expect 1 "websocket ra ngoài" "$d"

d=$(mk xmlns); printf '<svg xmlns="http://www.w3.org/2000/svg"/>\n<a href="http://schemas.android.com/apk/res/android"/>\n' > "$d/src/a.html"
expect 0 "không gian tên XML không phải đường mạng" "$d"

d=$(mk winget-schema); printf 'HEAD = "# yaml-language-server: $schema=https://aka.ms/winget-manifest.version.1.10.0.schema.json"\n' > "$d/src/sinh.py"
expect 0 "URL lược đồ winget trên aka.ms (KN-0004)" "$d"

d=$(mk aka-khac); echo 'u = "https://aka.ms/tai-ve-gi-do"' > "$d/src/a.py"
expect 1 "aka.ms đường dẫn khác vẫn trượt" "$d"

d=$(mk aka-gia); echo 'u = "https://aka.ms/winget-manifest.version.1.10.0.schema.json.x/y"' > "$d/src/a.py"
expect 1 "aka.ms giả đuôi lược đồ vẫn trượt" "$d"

d=$(mk vidu); echo '// xem https://example.com/doc' > "$d/src/a.rs"
expect 0 "tên miền ví dụ RFC 2606" "$d"

d=$(mk bo-docs); mkdir -p "$d/docs"; echo 'https://ngoai.net' > "$d/docs/x.html"; mkdir -p "$d/test"; echo 'fetch("https://ngoai.net")' > "$d/test/a.ts"
echo 'fetch("https://ngoai.net")' > "$d/src/a.test.ts"
expect 0 "bỏ qua docs/, test/, *.test.*" "$d"

d=$(mk lan); echo 'connect("http://192.168.1.5:8443/pair")' > "$d/src/a.dart"
expect 1 "IP nội bộ khi chưa khai local_network" "$d"
sed -i 's/"local_network":false/"local_network":true/' "$d/network-egress.json"
expect 0 "IP nội bộ khi đã khai local_network (E4)" "$d"

d=$(mk firebase); echo '{"dependencies":{"react":"18.0.0","firebase":"10.0.0"}}' > "$d/package.json"
expect 1 "SDK Firebase trong package.json" "$d"

d=$(mk sentry); printf 'dependencies:\n  flutter:\n    sdk: flutter\n  sentry_flutter: ^8.0.0\n' > "$d/pubspec.yaml"
expect 1 "SDK Sentry trong pubspec.yaml" "$d"

d=$(mk appcenter); echo '<PackageReference Include="Microsoft.AppCenter.Crashes" Version="5.0.0" />' > "$d/src/App.csproj"
expect 1 "AppCenter trong csproj" "$d"

d=$(mk gradle); echo 'implementation("com.google.firebase:firebase-analytics:22.0.0")' > "$d/src/build.gradle.kts"
expect 1 "Firebase trong gradle" "$d"

d=$(mk csp-ok); printf '/*\n  Content-Security-Policy: default-src '"'"'self'"'"'; connect-src '"'"'self'"'"' https://tsumind.com\n' > "$d/src/_headers"
expect 0 "CSP connect-src chỉ miền đã khai" "$d"

d=$(mk csp-tran); printf '/*\n  Content-Security-Policy: connect-src '"'"'self'"'"' https:\n' > "$d/src/_headers"
expect 1 "CSP connect-src có https: trần" "$d"

d=$(mk csp-la); echo "<meta http-equiv=\"Content-Security-Policy\" content=\"connect-src 'self' https://plausible.io\">" > "$d/src/i.html"
expect 1 "CSP connect-src miền phân tích lạ" "$d"

d=$(mk android); mkdir -p "$d/app/src/main"
echo '<manifest><application android:label="x"/></manifest>' > "$d/app/src/main/AndroidManifest.xml"
expect 1 "Android thiếu allowBackup=false" "$d"
echo '<manifest><application android:allowBackup="false"/></manifest>' > "$d/app/src/main/AndroidManifest.xml"
expect 0 "Android allowBackup=false" "$d"
echo '<manifest><uses-permission android:name="android.permission.CHANGE_WIFI_MULTICAST_STATE"/><application android:allowBackup="false"/></manifest>' > "$d/app/src/main/AndroidManifest.xml"
expect 1 "quyền multicast Wi-Fi khi không khai E4" "$d"

d=$(mk e5); echo '# ADR E5' > "$d/docs/adr/0001-kiem-truy-cap.md"
cat > "$d/network-egress.json" <<'J'
{"v":1,"product":"gia","update_hosts":["tsumind.com"],"exceptions":[{"adr":"docs/adr/0001-kiem-truy-cap.md","methods":["HEAD"],"hosts":["dichvu.gov.vn"]}]}
J
echo 'head("https://dichvu.gov.vn/")' > "$d/src/a.kt"
expect 0 "ngoại lệ E5 có ADR" "$d"
sed -i 's#0001-kiem-truy-cap.md","methods#khong-co.md","methods#' "$d/network-egress.json"
expect 2 "ngoại lệ E5 trỏ ADR không tồn tại ⇒ fail-closed" "$d"

d=$(mk post); cat > "$d/network-egress.json" <<'J'
{"v":1,"product":"gia","update_hosts":["tsumind.com"],"exceptions":[{"adr":"docs/adr/x.md","methods":["POST"],"hosts":"user-provided"}]}
J
echo x > "$d/docs/adr/x.md"
expect 2 "E5 không cho POST" "$d"

d=$(mk hong); echo '{"v":1,' > "$d/network-egress.json"
expect 2 "JSON hỏng ⇒ thoát 2" "$d"

d=$(mk thieu); rm "$d/network-egress.json"
expect 2 "thiếu tệp khai ⇒ thoát 2" "$d"

d=$(mk rong); echo '{"v":1,"product":"gia","update_hosts":[]}' > "$d/network-egress.json"
expect 2 "update_hosts rỗng ⇒ thoát 2" "$d"

d=$(mk scheme); echo '{"v":1,"product":"gia","update_hosts":["https://tsumind.com"]}' > "$d/network-egress.json"
expect 2 "tên miền kèm scheme ⇒ thoát 2" "$d"

d=$(mk chuthich); printf '// Tài liệu: https://developer.apple.com/x\n/// xem https://ngoai.net\nconst ns = "x";\n' > "$d/src/a.dart"
expect 0 "liên kết trong dòng chú thích bỏ qua" "$d"
echo 'final u = Uri.parse("https://ngoai.net/api"); // gọi thật' >> "$d/src/a.dart"
expect 1 "URL thật kèm chú thích cuối dòng vẫn bắt" "$d"

d=$(mk sinhma); echo 'fetch("https://ngoai.net")' > "$d/src/frb_generated.dart"; echo 'x("https://ngoai.net")' > "$d/src/m.g.dart"
expect 0 "bỏ qua tệp sinh mã" "$d"

d=$(mk nsrieng); echo 'const OPF_NS = "http://www.idpf.org/2007/opf";' > "$d/src/a.rs"; echo 'let x = r#"<a xmlns:hp="http://www.hancom.co.kr/hwpml/2011/paragraph">"#;' >> "$d/src/a.rs"
expect 0 "hằng/xmlns không gian tên" "$d"
echo 'let u = "https://www.idpf.org/feed";' >> "$d/src/a.rs"
expect 1 "cùng máy chủ nhưng là lượt gọi thật" "$d"
sed -i 's/"scan_exclude":\[\]}/"scan_exclude":[],"neutral_hosts":["www.idpf.org"]}/' "$d/network-egress.json"
expect 0 "neutral_hosts khai tường minh" "$d"

d=$(mk csp-ma); echo 'const h = `connect-src ${'"'"'self'"'"'} ${x}`; const f = (a) => a === b;' > "$d/src/h.ts"
expect 0 "connect-src trong mã JS không bị đọc nhầm" "$d"
echo "const csp = \"connect-src 'self' https://plausible.io\";" >> "$d/src/h.ts"
expect 1 "connect-src thật trong mã JS vẫn bắt" "$d"

d=$(mk userinfo); printf '%s\n' 'let a = "https://user:tok@GitHub.com/o/r.git";' 'let b = "https://u:secret@tsumind.com/x";' 'let c = format!("https://x-access-token:${TOKEN}@github.com/o/r");' > "$d/src/a.rs"
expect 0 "userinfo@ không bị lấy nhầm làm máy chủ" "$d"
echo 'let d = "https://u:p@ngoai.net/api";' >> "$d/src/a.rs"
expect 1 "máy chủ sau userinfo@ vẫn bị kiểm" "$d"

d=$(mk rusttest); mkdir -p "$d/src/model"; echo 'let u = "https://ngoai.net/x";' > "$d/src/model/tests.rs"
printf '%s\n' 'fn f() {}' '#[cfg(test)]' 'mod tests {' '    #[test]' '    fn t() { let u = "https://ngoai.net/a"; if true { } }' '}' > "$d/src/a.rs"
expect 0 "test Rust: tests.rs + #[cfg(test)] mod nội tuyến" "$d"
echo 'fn g() { let u = "https://ngoai.net/that"; }' >> "$d/src/a.rs"
expect 1 "mã sau khối test Rust vẫn bị kiểm" "$d"
printf '%s\n' '#[cfg(test)]' 'fn h() { let u = "https://ngoai.net/fn"; }' > "$d/src/b.rs"; sed -i '$d' "$d/src/a.rs"
expect 1 "#[cfg(test)] trên hàm (không phải mod) vẫn bị kiểm" "$d"

d=$(mk duoi-vidu); echo 'fetch("https://api.example.com/x"); fetch("https://a.b.test/y")' > "$d/src/a.ts"
expect 0 "tên miền ví dụ RFC 2606 (miền con) bỏ qua" "$d"
echo 'fetch("https://evilexample.com/track")' >> "$d/src/a.ts"
expect 1 "evilexample.com không lọt vì đuôi chuỗi example.com" "$d"

d=$(mk thu-vien); sed -i 's/"update_hosts":\["tsumind.com","github.com"\]/"kind":"library","update_hosts":[]/' "$d/network-egress.json"
echo 'pub fn f() {}' > "$d/src/lib.rs"
expect 0 "kind library: update_hosts rỗng được phép (LO2)" "$d"
echo 'let u = "https://ngoai.net/x";' >> "$d/src/lib.rs"
expect 1 "kind library vẫn kiểm máy chủ lạ" "$d"
sed -i 's/"kind":"library"/"kind":"plugin"/' "$d/network-egress.json"
expect 2 "kind lạ ⇒ thoát 2" "$d"

# Thành phần HĐH - WebView2 (ADR-0008 mục 2.7, phiếu KN6)
os_khai() { # os_khai <thư mục> <json mảng os_components>
  python3 -I - "$1/network-egress.json" "$2" <<'P'
import json, sys
p = sys.argv[1]; m = json.load(open(p)); m["os_components"] = json.loads(sys.argv[2]); json.dump(m, open(p, "w"))
P
}
OK_WV='[{"name":"webview2","when":"window-open","adr":"docs/adr/0014-webview.md","disclosed_in":"PRIVACY.md"}]'
CO='"additionalBrowserArgs":"--disable-background-networking --no-pings"'
d=$(mk tauri-thieu-khai); mkdir -p "$d/src-tauri"; echo "{\"app\":{\"windows\":[{\"create\":false,$CO}]}}" > "$d/src-tauri/tauri.conf.json"
expect 1 "Tauri dùng WebView2 mà không khai os_components" "$d"
echo '# adr' > "$d/docs/adr/0014-webview.md"; echo '# privacy' > "$d/PRIVACY.md"; os_khai "$d" "$OK_WV"
expect 0 "Tauri + os_components webview2 + cờ làm cứng" "$d"
echo '{"app":{"windows":[{"create":false}]}}' > "$d/src-tauri/tauri.conf.json"
expect 1 "Tauri thiếu cờ --disable-background-networking" "$d"
mkdir -p "$d/src-tauri/src"; echo 'b.additional_browser_args("--disable-background-networking");' > "$d/src-tauri/src/main.rs"
expect 0 "cờ làm cứng đặt trong mã Rust" "$d"
os_khai "$d" '[{"name":"webview2","when":"window-open","adr":"docs/adr/khong-co.md","disclosed_in":"PRIVACY.md"}]'
expect 2 "os_components.adr trỏ tệp không có ⇒ thoát 2" "$d"
os_khai "$d" '[{"name":"webview2","when":"luon-luon","adr":"docs/adr/0014-webview.md","disclosed_in":"PRIVACY.md"}]'
expect 2 "os_components.when lạ ⇒ thoát 2" "$d"
os_khai "$d" '[{"name":"chrome","when":"window-open","adr":"docs/adr/0014-webview.md","disclosed_in":"PRIVACY.md"}]'
expect 2 "os_components.name lạ ⇒ thoát 2" "$d"
os_khai "$d" '[{"name":"webview2","when":"window-open","adr":"docs/adr/0014-webview.md"}]'
expect 2 "thiếu disclosed_in ⇒ thoát 2" "$d"
os_khai "$d" '{"name":"webview2"}'
expect 2 "os_components không phải danh sách ⇒ thoát 2" "$d"

d=$(mk csproj-wv2); echo '<PackageReference Include="Microsoft.Web.WebView2" Version="1.0.2903.40" />' > "$d/src/App.csproj"
expect 1 "WinUI/WPF Microsoft.Web.WebView2 mà không khai" "$d"
echo '# adr' > "$d/docs/adr/0014-webview.md"; echo '# privacy' > "$d/PRIVACY.md"; os_khai "$d" "$OK_WV"
expect 0 "csproj WebView2 đã khai (không phải Tauri ⇒ không đòi cờ Tauri)" "$d"

d=$(mk flutter-wv2); printf 'dependencies:\n  webview_windows: ^0.4.0\n' > "$d/pubspec.yaml"
expect 1 "Flutter webview_windows mà không khai" "$d"

d=$(mk wry); printf '[dependencies]\nwry = "0.47"\n' > "$d/Cargo.toml"
expect 1 "Rust wry mà không khai" "$d"

# URL có nội suy ngay sau phần máy chủ (LES-20261204-2132-0ef3, qulythuchi)
d=$(mk noi-suy-da-khai); echo 'const u = `https://gia.${ECOSYSTEM_DOMAIN}/tai`;' > "$d/src/a.ts"
expect 0 "nội suy sau tiền tố của miền đã khai (\${...})" "$d"

d=$(mk noi-suy-dart); echo "final u = 'https://gia.\$domain/tai';" > "$d/src/a.dart"
expect 0 "nội suy Dart \$x sau tiền tố đã khai" "$d"

d=$(mk noi-suy-la); echo 'const u = `https://track.${DOMAIN}/v1`;' > "$d/src/a.ts"
expect 1 "nội suy sau tiền tố không khớp miền nào - vẫn chặn" "$d"

d=$(mk noi-suy-tron); echo 'const u = `https://gia${SUFFIX}`;' > "$d/src/a.ts"
expect 1 "nội suy dính liền nhãn (không có dấu chấm) - vẫn chặn" "$d"

# kind "event-web" + server_egress (ADR-0028, phiếu XD-0026)
ev() { # ev <tên> <server_egress JSON> [kind] [adr]
  local d; d=$(mk "$1"); echo "Web sự kiện riêng tư theo ADR-0028." > "$d/docs/ARCHITECTURE.md"
  printf '{"v":1,"product":"%s","kind":"%s","adr":"%s","update_hosts":[],"allow_open_in_browser":[],"server_egress":%s}\n' \
    "${5:-wedding-sumy}" "${3:-event-web}" "${4:-docs/ARCHITECTURE.md}" "$2" > "$d/network-egress.json"
  echo 'await fetch("https://api.resend.com/emails")' > "$d/src/mail.ts"; echo "$d"
}
SE='[{"hosts":["api.resend.com"],"from":"server","purpose":"gửi mã đăng nhập quản trị"}]'
d=$(ev ev-dat "$SE"); expect 0 "event-web: đích server_egress có mục đích được phép" "$d"
echo 'fetch("https://api.la.io/x")' > "$d/src/b.ts"; expect 1 "event-web: máy chủ chưa khai vẫn trượt" "$d"
d=$(ev ev-app "$SE" app); sed -i 's/"update_hosts":\[\]/"update_hosts":["tsumind.com"]/' "$d/network-egress.json"; expect 2 "server_egress ở kind app bị từ chối" "$d" '"server_egress" chỉ hợp lệ'
d=$(ev ev-khong-adr "$SE" event-web docs/khong-co.md); expect 2 "event-web thiếu tệp adr" "$d"
d=$(ev ev-adr-khac "$SE"); echo "Kiến trúc chung." > "$d/docs/ARCHITECTURE.md"; expect 2 "event-web: adr không nhắc ADR-0028" "$d"
d=$(ev ev-thoat "$SE" event-web ../ngoai.md); expect 2 "event-web: adr ra ngoài repo" "$d"
d=$(ev ev-std "$SE" event-web .standards/docs/adr/0028-x.md); mkdir -p "$d/.standards/docs/adr"; echo "ADR-0028" > "$d/.standards/docs/adr/0028-x.md"
expect 2 "event-web: adr trỏ bản sao .standards bị từ chối" "$d"
d=$(ev ev-muc-dich '[{"hosts":["api.resend.com"],"from":"server","purpose":"  "}]'); expect 2 "server_egress thiếu mục đích" "$d"
d=$(ev ev-from '[{"hosts":["api.resend.com"],"from":"may","purpose":"x"}]'); expect 2 "server_egress from sai" "$d"
d=$(ev ev-sao '[{"hosts":["*"],"from":"server","purpose":"x"}]'); expect 2 "server_egress cấm ký tự đại diện" "$d"
d=$(ev ev-rong '[{"hosts":[],"from":"server","purpose":"x"}]'); expect 2 "server_egress hosts rỗng" "$d"
d=$(ev ev-chua-duyet "$SE" event-web docs/ARCHITECTURE.md gia); expect 2 "event-web: product chưa có trong bảng mục 4 ADR-0028" "$d"
d=$(ev ev-cham-std "$SE" event-web ./.standards/docs/adr/0028-x.md); mkdir -p "$d/.standards/docs/adr"; echo "ADR-0028" > "$d/.standards/docs/adr/0028-x.md"
expect 2 "event-web: adr ./.standards bị từ chối" "$d"
d=$(ev ev-symlink "$SE" event-web docs/a.md); mkdir -p "$d/.standards"; echo "ADR-0028" > "$d/.standards/x.md"; ln -s ../.standards/x.md "$d/docs/a.md"
expect 2 "event-web: adr symlink vào .standards bị từ chối" "$d"
d=$(ev ev-symlink-ngoai "$SE" event-web docs/a.md); echo "ADR-0028" > "$T/ngoai-adr.md"; ln -s "$T/ngoai-adr.md" "$d/docs/a.md"
expect 2 "event-web: adr symlink ra ngoài repo bị từ chối" "$d"
d=$(ev ev-adr-so "$SE"); echo "Xem ADR-00281." > "$d/docs/ARCHITECTURE.md"; expect 2 "event-web: ADR-00281 không tính là ADR-0028" "$d"
d=$(ev ev-tld '[{"hosts":["com"],"from":"server","purpose":"x"}]'); expect 2 "server_egress cấm tên miền một nhãn (mở cả vùng)" "$d"
d=$(ev ev-cach '[{"hosts":["a b.com"],"from":"server","purpose":"x"}]'); expect 2 "server_egress cấm dấu cách trong host" "$d"
d=$(ev ev-acong '[{"hosts":["x@y.com"],"from":"server","purpose":"x"}]'); expect 2 "server_egress cấm @ trong host" "$d"
d=$(ev ev-cham-cuoi '[{"hosts":["api.resend.com."],"from":"server","purpose":"x"}]'); expect 0 "server_egress chấp nhận dấu chấm cuối" "$d"
d=$(mk tld-cu); sed -i 's/"gia.tsumind.com"/"io"/' "$d/network-egress.json"; expect 2 "allow_open_in_browser cấm tên miền một nhãn" "$d"
d=$(ev ev-sdk "$SE"); echo '{"dependencies":{"@sentry/nextjs":"8.0.0"}}' > "$d/package.json"; expect 1 "event-web vẫn cấm SDK telemetry" "$d"

# kind "hub-web" (ADR-0054, phiếu XD-0094): duyệt từng máy chủ
hw() { # hw <tên> <server_egress JSON> [product] [update_hosts JSON] [trường thêm]
  local d upd='["tsumind.com"]'; d=$(mk "$1"); echo "Đường mạng theo ADR-0054." > "$d/docs/ARCHITECTURE.md"; mkdir -p "$d/test"; echo "// Telegram" > "$d/test/notify.test.ts"; echo "// Telegram" > "$d/test/test-ghi-chu.md"; echo "//" > "$d/test/rong.test.ts"
  printf '{"v":1,"product":"%s","kind":"hub-web","adr":"docs/ARCHITECTURE.md","update_hosts":%s,"allow_open_in_browser":[],"server_egress":%s%s}\n' \
    "${3:-tsumind}" "${4:-$upd}" "$2" "${5:-}" > "$d/network-egress.json"
  echo 'await fetch("https://api.resend.com/emails")' > "$d/src/mail.ts"; echo "$d"
}
HR='{"hosts":["api.resend.com"],"from":"server","purpose":"thư"}'
tg() { printf '[%s,{"hosts":["api.telegram.org"],"from":"server","purpose":"báo động"%s}]' "$HR" "$1"; }
d=$(hw hw-dat "[$HR]"); expect 0 "hub-web: máy chủ đã duyệt" "$d"
echo 'fetch("https://api.la.io/x")' > "$d/src/b.ts"; expect 1 "hub-web: máy chủ chưa khai vẫn trượt" "$d"
d=$(hw hw-sp "[$HR]" gia); expect 2 "hub-web: product chưa duyệt" "$d"
d=$(hw hw-la '[{"hosts":["api.la.io"],"from":"server","purpose":"x"}]'); expect 2 "hub-web: khai máy chủ không có trong bảng duyệt" "$d"
d=$(hw hw-from '[{"hosts":["api.resend.com"],"from":"browser","purpose":"x"}]'); expect 2 "hub-web: from khác bảng duyệt" "$d"
d=$(hw hw-con '[{"hosts":["x.api.resend.com"],"from":"server","purpose":"x"}]'); expect 2 "hub-web: tên miền con không có dòng riêng" "$d"
d=$(hw hw-upd "[$HR]" tsumind '["api.la.io"]'); expect 2 "hub-web: update_hosts ngoài hệ" "$d"
d=$(hw hw-gan "[$HR]" tsumind '["eviltsumind.com"]'); expect 2 "hub-web: update_hosts chỉ giống đuôi tên miền" "$d"
d=$(hw hw-exc "[$HR]" tsumind '["tsumind.com"]' ',"exceptions":[{"adr":"docs/ARCHITECTURE.md","methods":["GET"],"hosts":"user-provided"}]'); expect 2 "hub-web: không nhận exceptions" "$d"
d=$(hw hw-adr "[$HR]"); echo "Chung." > "$d/docs/ARCHITECTURE.md"; expect 2 "hub-web: adr không nhắc ADR-0054" "$d"
d=$(hw hw-tg-thieu "$(tg '')"); expect 2 "hub-web: Telegram thiếu redaction_test" "$d"
d=$(hw hw-tg-khong "$(tg ',"redaction_test":"test/khong.test.ts"')"); expect 2 "hub-web: redaction_test không tồn tại" "$d"
d=$(hw hw-tg-sai "$(tg ',"redaction_test":"src/mail.ts"')"); expect 2 "hub-web: redaction_test không phải tệp kiểm thử" "$d"
d=$(hw hw-tg-dat "$(tg ',"redaction_test":"test/notify.test.ts"')"); expect 0 "hub-web: Telegram có redaction_test" "$d"
d=$(hw hw-tg-md "$(tg ',"redaction_test":"test/test-ghi-chu.md"')"); expect 2 "hub-web: redaction_test không phải mã nguồn" "$d"
d=$(hw hw-tg-rong "$(tg ',"redaction_test":"test/rong.test.ts"')"); expect 2 "hub-web: redaction_test không nhắc Telegram" "$d" "không nhắc Telegram"
d=$(hw hw-tg-std "$(tg ',"redaction_test":".standards/a.test.ts"')"); mkdir -p "$d/.standards"; echo "// Telegram" > "$d/.standards/a.test.ts"; expect 2 "hub-web: redaction_test trong .standards bị từ chối" "$d" "bản sao bộ quy ước"
for k in allow_open_in_browser neutral_hosts; do
  d=$(hw "hw-$k" "[$HR]"); sed -i "s/\"allow_open_in_browser\":\[\]/\"$k\":[\"api.telegram.org\"]/" "$d/network-egress.json"; expect 2 "hub-web: $k không mở được đích" "$d" "không dùng"
done
d=$(hw hw-lan "[$HR]" tsumind '["tsumind.com"]' ',"local_network":true'); expect 2 "hub-web: không nhận local_network" "$d" "không dùng"
for g in '*' 'apps/*' 'services/x.ts' 'packages/*'; do
  d=$(hw hw-loai "[$HR]" tsumind '["tsumind.com"]' ",\"scan_exclude\":[\"$g\"]"); expect 2 "hub-web: scan_exclude $g bị từ chối" "$d" "scan_exclude"
done
d=$(hw hw-loai-ok "[$HR]" tsumind '["tsumind.com"]' ',"scan_exclude":["scripts/*"]'); mkdir -p "$d/scripts"; echo 'fetch("https://api.la.io/x")' > "$d/scripts/a.js"; expect 0 "hub-web: loại được công cụ dựng" "$d"
d=$(hw hw-quet-con "[$HR]"); echo 'fetch("https://x.api.resend.com/a")' > "$d/src/b.ts"; expect 1 "hub-web: tên miền con trong mã vẫn trượt" "$d" "x.api.resend.com"
d=$(hw hw-quet-nha "[$HR]"); echo 'fetch("https://id.tsumind.com/a")' > "$d/src/b.ts"; expect 0 "hub-web: tên miền con của hệ được phép" "$d"
d=$(hw hw-noi-suy "[$HR]"); echo 'const u = `https://api.${X}/a`;' > "$d/src/b.ts"; expect 1 "hub-web: tiền tố máy chủ rồi nội suy vẫn trượt" "$d" "máy chủ động"
d=$(hw hw-http "[$HR]"); echo 'fetch("http://api.resend.com/a")' > "$d/src/b.ts"; expect 1 "hub-web: http tới máy chủ duyệt vẫn trượt" "$d" "không mã hoá"
d=$(hw hw-csp-sao "[$HR]"); echo "const c = \"connect-src 'self' https://*.api.resend.com\";" > "$d/src/csp.ts"; expect 1 "hub-web: CSP ký tự đại diện quanh máy chủ duyệt" "$d" "rộng hơn"
for k in org_identity signed_feed org_workspace map_tiles rewarded_ads game_cloud_save; do
  d=$(hw "hw-$k" "[$HR]" tsumind '["tsumind.com"]' ",\"$k\":{}"); expect 2 "hub-web: không nhận $k" "$d" "chỉ hợp lệ"
done
d=$(hw hw-sdk "[$HR]"); echo '{"dependencies":{"@sentry/nextjs":"8.0.0"}}' > "$d/package.json"; expect 1 "hub-web vẫn cấm SDK telemetry" "$d"
d=$(hw hw-csp "[$HR]"); echo "const c = \"connect-src 'self' https:\";" > "$d/src/csp.ts"; expect 1 "hub-web vẫn cấm nguồn CSP trần" "$d"

# kind "class-web" (ADR-0071, phiếu XD-0122): cùng khuôn hub-web, bảng duyệt riêng
cw() { # cw <tên> [server_egress JSON] [product] [trường thêm] [nội dung adr]
  local d; d=$(mk "$1"); echo "${5:-Tài khoản giáo viên theo ADR-0071.}" > "$d/docs/ARCHITECTURE.md"
  printf '{"v":1,"product":"%s","kind":"class-web","adr":"docs/ARCHITECTURE.md","update_hosts":["tsumind.com"],"allow_open_in_browser":[],"server_egress":%s%s}\n' \
    "${3:-tsuclass}" "${2:-$CW}" "${4:-}" > "$d/network-egress.json"
  printf '%s\n' 'const u = new URL("https://accounts.google.com/o/oauth2/v2/auth");' 'await fetch("https://oauth2.googleapis.com/token")' 'await fetch("https://api.resend.com/emails")' > "$d/src/auth.ts"; echo "$d"
}
CW='[{"hosts":["accounts.google.com"],"from":"browser","purpose":"trang đăng nhập Google"},{"hosts":["oauth2.googleapis.com","api.resend.com"],"from":"server","purpose":"đổi mã, gửi mã"}]'
d=$(cw cw-dat); expect 0 "class-web: ba máy chủ đã duyệt" "$d"; expect 0 "class-web: in lưu ý" "$d" "class-web - cổng tĩnh"
echo 'fetch("https://api.la.io/x")' > "$d/src/b.ts"; expect 1 "class-web: máy chủ chưa khai vẫn trượt" "$d" "api.la.io"
d=$(cw cw-sp "$CW" gia); expect 2 "class-web: product chưa duyệt" "$d" "ADR-0071"
d=$(cw cw-hub "$CW" tsumind); expect 2 "class-web: product của bảng ADR-0054 không dùng được" "$d" "ADR-0071"
d=$(cw cw-nguoc); sed -i 's/class-web/hub-web/' "$d/network-egress.json"; expect 2 "hub-web: product của bảng ADR-0071 không dùng được" "$d" "ADR-0054"
d=$(cw cw-tg '[{"hosts":["api.telegram.org"],"from":"server","purpose":"x"}]'); expect 2 "class-web: máy chủ chỉ có ở bảng ADR-0054" "$d" "ADR-0071"
d=$(cw cw-from '[{"hosts":["api.resend.com"],"from":"browser","purpose":"x"}]'); expect 2 "class-web: from khác bảng duyệt" "$d"
d=$(cw cw-con '[{"hosts":["x.api.resend.com"],"from":"server","purpose":"x"}]'); expect 2 "class-web: tên miền con không có dòng riêng" "$d"
d=$(cw cw-adr "$CW" tsuclass "" "Theo ADR-0054."); expect 2 "class-web: adr không nhắc ADR-0071" "$d" "ADR-0071"
d=$(cw cw-loai "$CW" tsuclass ',"scan_exclude":["packages/ui/.storybook/*"]'); expect 2 "class-web: scan_exclude chỉ nhận scripts/" "$d" "scan_exclude"
d=$(cw cw-loai-ok "$CW" tsuclass ',"scan_exclude":["scripts/*"]'); expect 0 "class-web: loại được scripts/" "$d"
d=$(cw cw-nt "$CW" tsuclass ',"neutral_hosts":["api.la.io"]'); expect 2 "class-web: neutral_hosts không mở được đích" "$d" "không dùng"
d=$(cw cw-gsi); echo 's.src = "https://accounts.google.com/gsi/client";' > "$d/src/b.ts"; expect 1 "class-web: cấm nhúng script Google" "$d" "script đăng nhập"
d=$(cw cw-csp); echo "const c = \"connect-src 'self' https://api.resend.com\";" > "$d/src/csp.ts"; expect 1 "class-web: trang không gọi thẳng máy chủ đã duyệt" "$d" "không gọi thẳng"
d=$(cw cw-noi); echo 'env.STORE.fetch("https://kho.internal/x")' > "$d/src/b.ts"; expect 0 "class-web: service binding .internal" "$d"
printf '%s\n' 'env.STORE.fetch(`https://kho.internal${path}`)' > "$d/src/b.ts"; expect 1 "class-web: nối chuỗi liền sau .internal vẫn trượt" "$d" "máy chủ động"
for m in 'fetch("https://kho.internal" + duong)' 'fetch("https://api.resend.com" + ".evil.com/x")' "fetch('https://kho.internal'.concat(d))" \
  'fetch(("https://kho.internal") + d)' 'fetch("https://kho.internal:443" + d)' 'fetch(["https://kho.internal", d].join(""))'; do
  printf '%s\n' "$m" > "$d/src/b.ts"; expect 1 "class-web: nối sau dấu nháy vẫn trượt ($m)" "$d" "máy chủ động"
done
echo 'fetch("https://kho.internal/" + duong)' > "$d/src/b.ts"; expect 0 "class-web: nối sau dấu / thì đạt" "$d"
echo 'const a = "http://localhost" + duong, b = ["https://kho.internal/", d].join("");' > "$d/src/b.ts"; expect 0 "class-web: máy cục bộ và join sau dấu / thì đạt" "$d"
echo 's.src = "//accounts.google.com/gsi/client";' > "$d/src/b.ts"; expect 1 "class-web: script Google dạng //" "$d" "script đăng nhập"
echo 's.src = "https://accounts.google.com:443/./gsi/client";' > "$d/src/b.ts"; expect 1 "class-web: script Google có cổng" "$d" "script đăng nhập"
echo 'const ok = 1;' > "$d/src/b.ts"
while IFS= read -r m; do
  printf '%s\n' "$m" > "$d/src/csp.tsx"; expect 1 "class-web CSP trượt: $m" "$d" "chỉ dùng 'self'"
done <<'CSP_XAU'
const c = "connect-src 'self' https://api.resend.com.";
const c = { "connect-src": ["'self'", "https://api.resend.com"] };
const c = ["connect-src", "'self'", "https://api.resend.com"].join(" ");
const c = "connect-src 'self' https://id.tsumind.com";
const c = "connect-src 'self' https://x.internal";
const c = "connect-src 'self' api.resend.com";
const c = "default-src *; connect-src 'self'";
const c = "default-src 'self'; script-src 'self' https://cdn.la.io";
const c = `connect-src 'self' ${them}`;
const c = { "connect-src": "https://api.resend.com" };
const c = "connect-src 'self' wss:";
const c = { connectSrc: ["'self'", "https://api.resend.com"] };
const c = { scriptSrc: ["'self'", "https://cdn.la.io"] };
const c = { scriptSrcElem: ["'self'", 'cdn.la.io'] };
const c = { defaultSrc: "'self' https://cdn.la.io" };
const c = "connect-src 'self' 203.0.113.9";
const c = "connect-src 'self' my_host.evil.com";
const c = "connect-src 'self' localhost:3000";
const c = "connect-src 'self' [2001:db8::1]";
const c = "script-src 'self' 'unsafe-inline'";
const c = "script-src 'self' 'unsafe-eval'";
const c = "script-src 'self' data:";
const c = { scriptSrc: ["'self'", "blob:"] };
const c = { scriptSrc: ["'self'", "'unsafe-inline'"] };
const c = "default-src 'self' 'unsafe-inline'";
const c = `script-src 'self' ${dev ? "'unsafe-eval'" : ""}`;
const c = `script-src 'self' ${dev ? "x" : ""} https://cdn.la.io`;
const c = 'script-src \'self\' \'unsafe-inline\'';
const c = 'connect-src \'self\' api.resend.com';
CSP_XAU
while IFS= read -r m; do
  printf '%s\n' "$m" > "$d/src/csp.tsx"; expect 0 "class-web CSP đạt: $m" "$d"
done <<'CSP_TOT'
const c = "default-src 'self'; connect-src 'self'; img-src 'self' data:";
const c = { "connect-src": ["'self'"], "img-src": ["data:"] }; a.b(c * 2);
const c = ["connect-src 'self'", `script-src ${["'self'"].concat(bam).join(" ")}`, "frame-ancestors 'none'"];
const c = `script-src 'self' 'nonce-${n}' 'strict-dynamic'`;
if (/script-src[^;]*unsafe-inline/.test(policy)) loi.push("script-src có unsafe-inline");
const c = { connectSrc: ["'self'"], scriptSrc: ["'self'", "'nonce-abc'"], imgSrc: ["data:"] };
const c = { scriptSrc: cfg.them }; const scriptSrc = policy.value;
const c = { "script-src": [nguon.self, "'self'"] };
const c = 'connect-src \'self\''; const d = foo.bar;
const c = 1; // connect-src xem README.md
const c = "script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:";
const c = policy.split("connect-src")[1].trim().value;
CSP_TOT
rm "$d/src/csp.tsx"; mkdir -p "$d/public"
printf "/*\n  Content-Security-Policy: default-src 'self'; script-src 'self' https://cdn.la.io\n" > "$d/public/_headers"; expect 1 "class-web: script-src lạ trong _headers" "$d" "chỉ dùng 'self'"
for m in 203.0.113.9 my_host.evil.com localhost:3000; do
  printf "/*\n  Content-Security-Policy: default-src 'self'; connect-src 'self' $m\n" > "$d/public/_headers"; expect 1 "class-web: connect-src $m trong _headers" "$d" "chỉ dùng 'self'"
done
for m in "script-src 'self' 'inline-speculation-rules' https://cdn.la.io" "script-src 'trusted-types-eval' https://cdn.la.io" "script-src 'sha1-abc' https://cdn.la.io" "connect-src 'sefl' https://api.resend.com"; do
  printf "/*\n  Content-Security-Policy: $m\n" > "$d/public/_headers"; expect 1 "class-web: từ khoá CSP lạ che máy chủ: $m" "$d" "chỉ dùng 'self'"
done
printf "/*\n  Content-Security-Policy: default-src 'self'; script-src 'self'; connect-src 'self'\n" > "$d/public/_headers"; expect 0 "class-web: _headers đúng" "$d"
d=$(mk app-noi); echo 'fetch("https://kho.internal/x")' > "$d/src/b.ts"; expect 1 "app thường: .internal vẫn trượt" "$d" "kho.internal"
d=$(cw cw-http); echo 'fetch("http://api.resend.com/a")' > "$d/src/b.ts"; expect 1 "class-web: http tới máy chủ duyệt vẫn trượt" "$d" "không mã hoá"
d=$(cw cw-sdk); echo '{"dependencies":{"@sentry/nextjs":"8.0.0"}}' > "$d/package.json"; expect 1 "class-web vẫn cấm SDK telemetry" "$d"
for k in org_identity org_workspace game_cloud_save; do
  d=$(cw "cw-$k" "$CW" tsuclass ",\"$k\":{}"); expect 2 "class-web: không nhận $k" "$d" "chỉ hợp lệ"
done

# "org_identity" - app công vụ dùng định danh đơn vị (ADR-0035, phiếu XD-0068)
oi() { # oi <tên> [org_identity JSON] [product] [kind] [nội dung adr]
  local d; d=$(mk "$1"); echo "${5:-Ngoại lệ theo ADR-0035 của bộ quy ước.}" > "$d/docs/adr/0015-ubnd.md"
  printf '{"v":1,"product":"%s","kind":"%s","update_hosts":["tsumind.com"],"allow_open_in_browser":[],"org_identity":%s}\n' \
    "${3:-tsutmylink}" "${4:-app}" "${2:-$OI}" > "$d/network-egress.json"
  echo 'const u = "https://id.xanuicam.vn/api/oidc/token";' > "$d/src/a.rs"; echo "$d"
}
EG='[{"hosts":["id.xanuicam.vn","api.xanuicam.vn"],"purpose":"đăng nhập OIDC + việc được giao"}]'
OI='{"adr":"docs/adr/0015-ubnd.md","issuer":"id.xanuicam.vn","egress":'"$EG"'}'
# Bảng thật của ADR-0035 không còn sản phẩm nào (ADR-0037): các ca dưới chạy với bảng GIẢ.
GATE_GOC="$GATE"; STDO="$T/std-oi"; mkdir -p "$STDO/scripts" "$STDO/docs/adr"; cp "$GATE" "$STDO/scripts/"; GATE="$STDO/scripts/check-network-egress.sh"
printf '## 4. Duyệt\n\n| `x/tsutmylink` | `tsutmylink` | `xanuicam.vn` | nay | - |\n\n## 5. X\n' > "$STDO/docs/adr/0035-x.md"
d=$(oi oi-dat); expect 0 "org_identity: sản phẩm + miền con đã duyệt" "$d"
echo 'fetch("https://quantri.xanuicam.vn/x")' > "$d/src/b.ts"; expect 1 "org_identity: miền con chưa khai vẫn trượt" "$d"
d=$(oi oi-sp "$OI" gia); expect 2 "org_identity: sản phẩm chưa duyệt" "$d"
d=$(oi oi-mien "${OI//xanuicam.vn/donvi-khac.vn}"); expect 2 "org_identity: miền chưa duyệt" "$d"
d=$(oi oi-tran "${OI//api.xanuicam.vn/xanuicam.vn}"); expect 2 "org_identity: khai trần cả miền đơn vị" "$d"
d=$(oi oi-giong "${OI//api.xanuicam.vn/api.gia-xanuicam.vn}"); expect 2 "org_identity: miền giống đuôi (gia-xanuicam.vn)" "$d"
d=$(oi oi-hau-to "${OI//api.xanuicam.vn/api.xanuicam.vn.la.io}"); expect 2 "org_identity: miền đã duyệt nằm giữa tên khác" "$d"
d=$(oi oi-lib "$OI" tsutmylink library); expect 2 "org_identity: kind library" "$d"
d=$(oi oi-adr "$OI" tsutmylink app "Không nhắc ngoại lệ."); expect 2 "org_identity: adr không nhắc ADR-0035" "$d"
d=$(oi oi-std "${OI//docs\/adr\/0015-ubnd.md/.standards/docs/adr/0035-x.md}"); mkdir -p "$d/.standards/docs/adr"; echo "ADR-0035" > "$d/.standards/docs/adr/0035-x.md"
expect 2 "org_identity: adr trỏ bản sao .standards" "$d"
d=$(oi oi-iss "${OI/\"issuer\":\"id.xanuicam.vn\"/\"issuer\":\"khac.xanuicam.vn\"}"); expect 2 "org_identity: issuer không có trong egress" "$d"
d=$(oi oi-thieu-iss '{"adr":"docs/adr/0015-ubnd.md","egress":'"$EG"'}'); expect 2 "org_identity: thiếu issuer" "$d"
d=$(oi oi-muc-dich "${OI/đăng nhập OIDC + việc được giao/ }"); expect 2 "org_identity: thiếu mục đích" "$d"
d=$(oi oi-rong '{"adr":"docs/adr/0015-ubnd.md","issuer":"id.xanuicam.vn","egress":[]}'); expect 2 "org_identity: egress rỗng" "$d"
d=$(oi oi-la "${OI/\{/\{\"domain\":\"x.vn\",}"); expect 2 "org_identity: trường lạ" "$d"
d=$(oi oi-la2 "${OI/\"purpose\"/\"methods\":[\"GET\"],\"purpose\"}"); expect 2 "org_identity: trường lạ trong egress" "$d"
d=$(oi oi-nul "${OI/0015-ubnd.md/0015\\u0000.md}"); expect 2 "org_identity: adr có ký tự NUL" "$d"
d=$(oi oi-http); echo 'fetch("http://id.xanuicam.vn/t")' > "$d/src/b.ts"; expect 1 "org_identity: http:// tới máy chủ đơn vị" "$d"
d=$(oi oi-ws); echo 'new WebSocket("ws://api.xanuicam.vn/t")' > "$d/src/b.ts"; expect 1 "org_identity: ws:// tới máy chủ đơn vị" "$d"
d=$(oi oi-http-hoa); echo 'fetch("HTTP://id.xanuicam.vn/t")' > "$d/src/b.ts"; expect 1 "org_identity: HTTP:// viết hoa" "$d"
d=$(oi oi-http-ns); echo 'fetch(`http://id.${D}/t`)' > "$d/src/b.ts"; expect 1 "org_identity: http:// + nội suy sau tiền tố máy chủ đơn vị" "$d"
d=$(oi oi-https-ns); echo 'fetch(`https://id.${D}/t`)' > "$d/src/b.ts"; expect 0 "org_identity: https:// + nội suy vẫn đạt" "$d"
d=$(oi oi-csp-h); printf "/*\n  Content-Security-Policy: connect-src 'self' http://id.xanuicam.vn\n" > "$d/src/_headers"; expect 1 "CSP _headers http:// tới máy chủ đơn vị" "$d"
d=$(oi oi-csp-t); echo "csp = \"connect-src 'self' ws://api.xanuicam.vn\"" > "$d/src/x.toml"; expect 1 "CSP toml ws:// tới máy chủ đơn vị" "$d"
d=$(oi oi-csp-ok); printf "/*\n  Content-Security-Policy: connect-src 'self' https://id.xanuicam.vn wss://api.xanuicam.vn\n" > "$d/src/_headers"; expect 0 "CSP https/wss tới máy chủ đơn vị đạt" "$d"
d=$(oi oi-bro-http); sed -i 's/"allow_open_in_browser":\[\]/"allow_open_in_browser":["quantri.xanuicam.vn"]/' "$d/network-egress.json"; echo 'open("http://quantri.xanuicam.vn")' > "$d/src/b.ts"; expect 1 "mở trình duyệt http:// tới trang đơn vị" "$d"
d=$(oi oi-bro); sed -i 's/"allow_open_in_browser":\[\]/"allow_open_in_browser":["quantri.xanuicam.vn"]/' "$d/network-egress.json"; expect 0 "sản phẩm đã duyệt mở trang quản trị bằng trình duyệt" "$d"
d=$(oi oi-bro-tran); sed -i 's/"allow_open_in_browser":\[\]/"allow_open_in_browser":["xanuicam.vn"]/' "$d/network-egress.json"; expect 2 "khai trần miền đơn vị ở allow_open_in_browser" "$d"
d=$(mk dv-up); sed -i 's/"github.com"/"id.xanuicam.vn"/' "$d/network-egress.json"; expect 2 "sản phẩm khác khai miền đơn vị ở update_hosts" "$d"
d=$(mk dv-bro); sed -i 's/"gia.tsumind.com"/"quantri.xanuicam.vn"/' "$d/network-egress.json"; expect 2 "sản phẩm khác khai miền đơn vị ở allow_open_in_browser" "$d"
d=$(mk dv-trung); sed -i 's/"exceptions"/"neutral_hosts":["xanuicam.vn"],"exceptions"/' "$d/network-egress.json"; expect 2 "miền đơn vị ở neutral_hosts" "$d"
d=$(oi oi-null null); expect 2 "org_identity: null" "$d"
d=$(oi oi-sdk); printf 'dependencies:\n  firebase_core: ^3.0.0\n' > "$d/pubspec.yaml"; expect 1 "org_identity vẫn cấm SDK mạng bên thứ ba" "$d"

GATE="$GATE_GOC"

# "signed_feed" - dữ liệu dùng chung có chữ ký (ADR-0037, phiếu XD-0075), bảng duyệt THẬT
SF='{"adr":"docs/adr/0019-danh-ba.md","hosts":["danhba-tmylink.tsumind.com"],"purpose":"tải danh bạ đã ký"}'
sf() { # sf <tên> [signed_feed JSON] [product] [kind] [nội dung adr]
  local d; d=$(mk "$1"); echo "${5:-Ngoại lệ theo ADR-0037 của bộ quy ước.}" > "$d/docs/adr/0019-danh-ba.md"; mkdir -p "$d/admin/src"
  printf '{"v":1,"product":"%s","kind":"%s","update_hosts":["tsumind.com"],"allow_open_in_browser":[],"signed_feed":%s}\n' \
    "${3:-tsutmylink}" "${4:-app}" "${2:-$SF}" > "$d/network-egress.json"
  echo 'const u = "https://danhba-tmylink.tsumind.com/v1/danh-ba.json";' > "$d/src/a.rs"; echo "$d"
}
d=$(oi oi-that "$OI"); expect 2 "org_identity: tsutmylink hết hiệu lực ở bảng thật (ADR-0037)" "$d"
d=$(sf sf-dat); expect 0 "signed_feed: sản phẩm + máy chủ phát đã duyệt" "$d"
echo 'fetch("https://la.example-khac.io/x")' > "$d/src/b.ts"; expect 1 "signed_feed: máy chủ lạ vẫn trượt" "$d"
d=$(sf sf-sp "$SF" gia); expect 2 "signed_feed: sản phẩm chưa duyệt" "$d"
d=$(sf sf-lib "$SF" tsutmylink library); expect 2 "signed_feed: kind library" "$d"
d=$(sf sf-may "${SF/danhba-tmylink/khac-tmylink}"); expect 2 "signed_feed: máy chủ phát chưa duyệt" "$d"
d=$(sf sf-con "${SF/danhba-tmylink/x.danhba-tmylink}"); expect 2 "signed_feed: miền con của máy chủ phát" "$d"
d=$(sf sf-cha "${SF/danhba-tmylink.tsumind.com/tsumind.com}"); expect 2 "signed_feed: khai miền cha" "$d"
d=$(sf sf-qt "${SF/danhba-tmylink/quantri-tmylink}"); expect 2 "signed_feed: khai máy chủ quản trị làm nơi phát" "$d"
d=$(sf sf-rong "${SF/\"danhba-tmylink.tsumind.com\"/}"); expect 2 "signed_feed: hosts rỗng" "$d"
d=$(sf sf-md "${SF/tải danh bạ đã ký/ }"); expect 2 "signed_feed: thiếu mục đích" "$d"
d=$(sf sf-la "${SF/\{/\{\"methods\":[\"POST\"],}"); expect 2 "signed_feed: trường lạ" "$d"
d=$(sf sf-adr "$SF" tsutmylink app "Không nhắc ngoại lệ."); expect 2 "signed_feed: adr không nhắc ADR-0037" "$d"
d=$(sf sf-null null); expect 2 "signed_feed: null" "$d"
d=$(sf sf-http); echo 'fetch("http://danhba-tmylink.tsumind.com/x")' > "$d/src/b.ts"; expect 1 "signed_feed: http:// tới máy chủ phát" "$d"
d=$(sf sf-sdk); printf 'dependencies:\n  firebase_core: ^3.0.0\n' > "$d/pubspec.yaml"; expect 1 "signed_feed vẫn cấm SDK mạng bên thứ ba" "$d"
d=$(sf sf-app-qt); echo 'fetch("https://quantri-tmylink.tsumind.com/api/x")' > "$d/src/b.ts"; expect 1 "app gọi máy chủ quản trị (miền cha đã khai)" "$d"
d=$(sf sf-app-qt2); echo "final u = Uri.https('Quantri-tmylink.tsumind.com', '/api');" > "$d/src/b.dart"; expect 1 "app gọi máy chủ quản trị không qua chuỗi URL" "$d"
d=$(sf sf-admin); echo 'export const O = "https://quantri-tmylink.tsumind.com";' > "$d/admin/src/b.ts"; expect 0 "mã trong admin/ nhắc máy chủ quản trị" "$d"
echo 'export const O = "http://quantri-tmylink.tsumind.com";' > "$d/admin/src/b.ts"; expect 1 "admin/ dùng http:// tới máy chủ quản trị" "$d"
d=$(sf sf-admin-sau); mkdir -p "$d/apps/admin"; echo 'export const O = "https://quantri-tmylink.tsumind.com";' > "$d/apps/admin/b.ts"; expect 1 "admin/ không ở gốc repo không được miễn" "$d"
d=$(sf sf-csp); printf "/*\n  Content-Security-Policy: connect-src 'self' https://quantri-tmylink.tsumind.com\n" > "$d/src/_headers"; expect 1 "CSP website trỏ máy chủ quản trị" "$d"
d=$(sf sf-up); sed -i 's/"update_hosts":\["tsumind.com"\]/"update_hosts":["tsumind.com","danhba-tmylink.tsumind.com"]/' "$d/network-egress.json"; expect 2 "máy chủ phát khai ở update_hosts" "$d"
d=$(mk sf-bro); sed -i 's/"gia.tsumind.com"/"quantri-tmylink.tsumind.com"/' "$d/network-egress.json"; expect 2 "sản phẩm khác khai máy chủ quản trị" "$d"
d=$(mk sf-ngoai); echo 'fetch("https://danhba-tmylink.tsumind.com/x")' > "$d/src/a.ts"; expect 1 "sản phẩm khác tải từ máy chủ phát" "$d"
d=$(mk sf-ten); echo 'fetch("https://danhba-tmylink2.tsumind.com/x")' > "$d/src/a.ts"; expect 0 "tên gần giống không bị bắt nhầm" "$d"

# "map_tiles" - ô bản đồ từ máy chủ riêng (ADR-0057), bảng duyệt THẬT
MT='{"adr":"docs/adr/0005-ban-do.md","hosts":["compass-map.tsumind.com"],"purpose":"tải ô bản đồ"}'
bd() { # bd <tên> [map_tiles JSON] [product] [kind] [nội dung adr]
  local d; d=$(mk "$1"); echo "${5:-Ngoại lệ theo ADR-0057 của bộ quy ước.}" > "$d/docs/adr/0005-ban-do.md"
  printf '{"v":1,"product":"%s","kind":"%s","update_hosts":["tsumind.com"],"allow_open_in_browser":[],"map_tiles":%s}\n' \
    "${3:-compass}" "${4:-app}" "${2:-$MT}" > "$d/network-egress.json"
  echo "const goc = 'https://compass-map.tsumind.com';" > "$d/src/a.dart"; echo "$d"
}
d=$(bd bd-dat); expect 0 "map_tiles: sản phẩm + máy chủ đã duyệt" "$d"
echo 'fetch("https://la.example-khac.io/x")' > "$d/src/b.ts"; expect 1 "map_tiles: máy chủ lạ vẫn trượt" "$d"
d=$(bd bd-sp "$MT" gia); expect 2 "map_tiles: sản phẩm chưa duyệt" "$d" "ADR-0057"
d=$(bd bd-lib "$MT" compass library); expect 2 "map_tiles: kind library" "$d" "chỉ hợp lệ"
d=$(bd bd-may "${MT/compass-map/compass-khac}"); expect 2 "map_tiles: máy chủ chưa duyệt" "$d" "đã duyệt"
d=$(bd bd-con "${MT/compass-map/x.compass-map}"); expect 2 "map_tiles: miền con" "$d" "đã duyệt"
d=$(bd bd-cha "${MT/compass-map.tsumind.com/tsumind.com}"); expect 2 "map_tiles: khai miền cha" "$d" "đã duyệt"
d=$(bd bd-rong "${MT/\"compass-map.tsumind.com\"/}"); expect 2 "map_tiles: hosts rỗng" "$d" "khác rỗng"
d=$(bd bd-md "${MT/tải ô bản đồ/ }"); expect 2 "map_tiles: thiếu mục đích" "$d" "mục đích"
d=$(bd bd-la "${MT/\{/\{\"methods\":[\"POST\"],}"); expect 2 "map_tiles: trường lạ" "$d" "trường lạ"
d=$(bd bd-adr "$MT" compass app "Không nhắc ngoại lệ."); expect 2 "map_tiles: adr không nhắc ADR-0057" "$d" "phải nhắc"
d=$(bd bd-null null); expect 2 "map_tiles: null" "$d" "đối tượng"
d=$(bd bd-http); echo 'fetch("http://compass-map.tsumind.com/x")' > "$d/src/b.ts"; expect 1 "map_tiles: http:// tới máy chủ bản đồ" "$d" "không mã hoá"
d=$(bd bd-uri); echo "final u = Uri.http('compass-map.tsumind.com', '/x');" > "$d/src/b.dart"; expect 1 "map_tiles: Uri.http" "$d" "không mã hoá"
d=$(bd bd-xml); mkdir -p "$d/res"; echo '<a href="http://compass-map.tsumind.com/x"/>' > "$d/res/a.xml"; expect 1 "map_tiles: http:// trong tệp cấu hình" "$d" "không mã hoá"
d=$(bd bd-msub); echo 'fetch("https://x.compass-map.tsumind.com/x")' > "$d/src/b.ts"; expect 1 "map_tiles: mã gọi miền con" "$d" "miền con"
d=$(bd bd-up); sed -i 's/"update_hosts":\["tsumind.com"\]/"update_hosts":["tsumind.com","compass-map.tsumind.com"]/' "$d/network-egress.json"; expect 2 "máy chủ bản đồ khai ở update_hosts" "$d" "map_tiles"
d=$(bd bd-br); sed -i 's/"allow_open_in_browser":\[\]/"allow_open_in_browser":["compass-map.tsumind.com"]/' "$d/network-egress.json"; expect 2 "máy chủ bản đồ khai ở allow_open_in_browser" "$d" "map_tiles"
d=$(mk bd-ngoai); echo 'fetch("https://compass-map.tsumind.com/x")' > "$d/src/a.ts"; expect 1 "sản phẩm khác gọi máy chủ bản đồ" "$d" "chưa khai map_tiles"
d=$(mk bd-ten); echo 'fetch("https://compass-map2.tsumind.com/x")' > "$d/src/a.ts"; expect 0 "tên gần giống máy chủ bản đồ không bị bắt nhầm" "$d"
d=$(bd bd-sdk); printf 'dependencies:\n  firebase_core: ^3.0.0\n' > "$d/pubspec.yaml"; expect 1 "map_tiles vẫn cấm SDK mạng bên thứ ba" "$d" "SDK"

# "rewarded_ads" - quảng cáo có thưởng ở bản quốc tế của trò chơi (ADR-0069), bảng duyệt THẬT
QC='{"adr":"docs/adr/0009-tro.md","dir":"app-quoc-te","purpose":"quảng cáo có thưởng"}'
GO='<uses-permission android:name="com.google.android.gms.permission.AD_ID" tools:node="remove"/>
<uses-permission android:name="android.permission.ACCESS_ADSERVICES_AD_ID" tools:node="remove"/>
<uses-permission android:name="android.permission.ACCESS_ADSERVICES_ATTRIBUTION" tools:node="remove"/>
<uses-permission android:name="android.permission.ACCESS_ADSERVICES_TOPICS" tools:node="remove"/>'
tro() { # tro <tên> <"khoá":JSON> [product] [kind] [nội dung adr]
  local d; d=$(mk "$1"); echo "${5:-Ngoại lệ theo ADR-0069 và ADR-0070 của bộ quy ước.}" > "$d/docs/adr/0009-tro.md"
  printf '{"v":1,"product":"%s","kind":"%s","update_hosts":["tsumind.com"],"allow_open_in_browser":[],"exceptions":[],"scan_exclude":[],%s}\n' \
    "${3:-hop-nhat-hinh-tron}" "${4:-app}" "$2" > "$d/network-egress.json"
  mkdir -p "$d/app/lib"; printf 'name: app\ndependencies:\n  flutter:\n    sdk: flutter\n' > "$d/app/pubspec.yaml"; echo "$d"
}
qc() { # qc <tên> [rewarded_ads JSON] [product] [kind] [nội dung adr]
  local d q; d=$(tro "$1" "\"rewarded_ads\":${2:-$QC}" "${@:3}"); q="$d/app-quoc-te"; mkdir -p "$q/lib" "$q/android/app/src/main"
  printf 'name: app_quoc_te\ndependencies:\n  google_mobile_ads: ^7.0.0\n' > "$q/pubspec.yaml"
  printf 'packages:\n  google_mobile_ads:\n    dependency: "direct main"\n' > "$q/pubspec.lock"
  printf 'android {\n  defaultConfig {\n    applicationId = "com.tsumind.hopnhat.global"\n  }\n}\n' > "$q/android/app/build.gradle.kts"
  printf '<manifest>\n%s\n<application android:allowBackup="false"><meta-data android:name="com.google.android.gms.ads.APPLICATION_ID" android:value="gia"/></application>\n</manifest>\n' "$GO" > "$q/android/app/src/main/AndroidManifest.xml"
  printf "import 'package:google_mobile_ads/google_mobile_ads.dart';\nvoid f() => RewardedAd.load(\n  request: const AdRequest(\n    nonPersonalizedAds: true,\n  ),\n);\n" > "$q/lib/qc.dart"
  echo "$d"
}
MF=app-quoc-te/android/app/src/main/AndroidManifest.xml
d=$(qc qc-dat); expect 0 "rewarded_ads: đủ điều kiện" "$d" "LƯU Ý: rewarded_ads"
d=$(qc qc-sp "$QC" gia); expect 2 "rewarded_ads: sản phẩm chưa duyệt" "$d" "mục 4 ADR-0069"
d=$(qc qc-lib "$QC" hop-nhat-hinh-tron library); expect 2 "rewarded_ads: kind library" "$d" "chỉ hợp lệ"
d=$(qc qc-la "${QC/\{/\{\"hosts\":[],}"); expect 2 "rewarded_ads: trường lạ" "$d" "trường lạ"
d=$(qc qc-adr "$QC" hop-nhat-hinh-tron app "Không nhắc ngoại lệ."); expect 2 "rewarded_ads: adr không nhắc ADR-0069" "$d" "phải nhắc"
d=$(qc qc-null null); expect 2 "rewarded_ads: null" "$d" "đối tượng"
d=$(qc qc-md "${QC/quảng cáo có thưởng/ }"); expect 2 "rewarded_ads: thiếu mục đích" "$d" "mục đích"
for k in khong-co . .. ../app /app app-quoc-te/../app app-quoc-te/ ""; do
  d=$(qc qc-dir "${QC/app-quoc-te/$k}"); expect 2 "rewarded_ads: dir '$k'" "$d" "rewarded_ads.dir"
done
d=$(qc qc-goc); printf 'dependencies:\n  google_mobile_ads: ^7.0.0\n' > "$d/app/pubspec.yaml"; expect 1 "SDK quảng cáo ở bản Việt Nam" "$d" "app/pubspec.yaml"
d=$(qc qc-khoa); cp "$d/app-quoc-te/pubspec.lock" "$d/app/"; expect 1 "SDK bị kéo vào pubspec.lock bản Việt Nam" "$d" "app/pubspec.lock:2"
d=$(qc qc-nhap); echo "import 'package:google_mobile_ads/google_mobile_ads.dart';" > "$d/app/lib/a.dart"; expect 1 "import SDK ngoài dir" "$d" "ngoài gói app quốc tế"
for k in BannerAd InterstitialAd RewardedInterstitialAd AppOpenAd NativeAd AdManagerInterstitialAd AdWidget; do
  d=$(qc qc-kieu); echo "final x = $k;" > "$d/app-quoc-te/lib/b.dart"; expect 1 "kiểu quảng cáo $k" "$d" "'$k' bị cấm"
done
d=$(qc qc-npa); sed -i 's/nonPersonalizedAds: true/nonPersonalizedAds: false/' "$d/app-quoc-te/lib/qc.dart"; expect 1 "AdRequest cá nhân hoá" "$d" "nonPersonalizedAds"
d=$(qc qc-npa2); echo "final r = AdRequest(); final t = AdRequest(nonPersonalizedAds: true);" > "$d/app-quoc-te/lib/b.dart"; expect 1 "một trong hai AdRequest thiếu cờ" "$d" "b.dart:1"
d=$(qc qc-loai); sed -i 's/"scan_exclude":\[\]/"scan_exclude":["app-quoc-te\/"]/' "$d/network-egress.json"; echo "final x = BannerAd;" > "$d/app-quoc-te/lib/b.dart"; expect 1 "scan_exclude không che được dir" "$d" "BannerAd"
for q in com.google.android.gms.permission.AD_ID ACCESS_ADSERVICES_AD_ID ACCESS_ADSERVICES_ATTRIBUTION ACCESS_ADSERVICES_TOPICS; do
  d=$(qc qc-go); sed -i "/$q\"/d" "$d/$MF"; expect 1 "thiếu dòng gỡ $q" "$d" "thiếu <uses-permission"
done
d=$(qc qc-go-chu); sed -i 's/^<uses-permission.*AD_ID.*/<!-- & -->/' "$d/$MF"; expect 1 "dòng gỡ quyền nằm trong chú thích" "$d" "thiếu <uses-permission"
d=$(qc qc-adid); mkdir -p "$d/app/android"; echo '<manifest><uses-permission android:name="com.google.android.gms.permission.AD_ID"/></manifest>' > "$d/app/android/AndroidManifest.xml"; expect 1 "bản Việt Nam xin AD_ID" "$d" "quyền com.google"
d=$(qc qc-ma); mkdir -p "$d/app/android"; echo '<manifest><meta-data android:name="com.google.android.gms.ads.APPLICATION_ID"/></manifest>' > "$d/app/android/AndroidManifest.xml"; expect 1 "mã AdMob ở bản Việt Nam" "$d" "mã ứng dụng AdMob"
for k in gma_mediation_unity applovin_max unity_ads_plugin; do
  d=$(qc qc-hg); echo "  $k: ^1.0.0" >> "$d/app-quoc-te/pubspec.yaml"; expect 1 "gói hoà giải $k trong dir" "$d" "$k"
done
for k in update_hosts allow_open_in_browser; do
  d=$(qc qc-may); sed -i "s/\"$k\":\[/&\"googleads.g.doubleclick.net\",/; s/,\]/]/" "$d/network-egress.json"; expect 2 "máy chủ quảng cáo khai ở $k" "$d" "máy chủ quảng cáo"
done
# Các lỗ do rà độc lập 01/01/2027 tìm ra
d=$(qc qc-goi); sed -i 's/\.global//' "$d/app-quoc-te/android/app/build.gradle.kts"; expect 2 "dir trỏ vào bản Việt Nam" "$d" ".global"
d=$(qc qc-goi2); rm "$d/app-quoc-te/android/app/build.gradle.kts"; expect 2 "dir không có applicationId" "$d" ".global"
d=$(qc qc-lock); rm "$d/app-quoc-te/pubspec.lock"; expect 2 "dir thiếu pubspec.lock" "$d" "pubspec.lock"
d=$(qc qc-che); sed -i 's/"scan_exclude":\[\]/"scan_exclude":["app\/*"]/' "$d/network-egress.json"; printf 'dependencies:\n  google_mobile_ads: ^7.0.0\n' > "$d/app/pubspec.yaml"; expect 1 "scan_exclude không che được bản Việt Nam" "$d" "app/pubspec.yaml"
d=$(qc qc-dau); git -C "$d" init -q; echo "const a = 'https://gia-la-tsu.com/x';" > "$d/app/lib/trò_chơi.dart"; expect 1 "tệp có dấu trong repo git" "$d" "gia-la-tsu.com"
d=$(qc qc-mot-dong); echo 'dependencies: {google_mobile_ads: ^7.0.0}' > "$d/app/pubspec.yaml"; expect 1 "SDK khai trên một dòng" "$d" "app/pubspec.yaml"
d=$(qc qc-de); printf 'dependency_overrides:\n  google_mobile_ads: ^7.0.0\n' > "$d/app/pubspec_overrides.yaml"; expect 1 "SDK trong pubspec_overrides.yaml" "$d" "pubspec_overrides.yaml"
d=$(qc qc-duong); printf '  quoc_te:\n    path: ../app-quoc-te\n' >> "$d/app/pubspec.yaml"; expect 1 "bản Việt Nam phụ thuộc gói quốc tế" "$d" "phụ thuộc vào gói app quốc tế"
d=$(qc qc-vn-lock); mkdir -p "$d/app/android"; expect 1 "bản Việt Nam thiếu pubspec.lock" "$d" "thiếu pubspec.lock"
for k in FluidAdManagerBannerAd FluidAdWidget; do
  d=$(qc qc-kieu2); echo "final x = $k();" > "$d/app-quoc-te/lib/b.g.dart"; expect 1 "kiểu $k trong mã sinh" "$d" "'$k' bị cấm"
done
d=$(qc qc-kt); echo 'val x = InterstitialAd.load(c)' > "$d/app-quoc-te/android/app/src/main/A.kt"; expect 1 "InterstitialAd trong Kotlin" "$d" "'InterstitialAd' bị cấm"
d=$(qc qc-vendor); mkdir -p "$d/app-quoc-te/lib/vendor"; echo 'final x = BannerAd();' > "$d/app-quoc-te/lib/vendor/b.dart"; expect 1 "BannerAd trong lib/vendor" "$d" "lib/vendor/b.dart"
d=$(qc qc-ten-thu); echo 'final x = BannerAd();' > "$d/app-quoc-te/lib/b_test.dart"; expect 1 "BannerAd trong lib/b_test.dart" "$d" "lib/b_test.dart"
d=$(qc qc-lib-test); mkdir -p "$d/app-quoc-te/lib/test"; echo 'final x = BannerAd();' > "$d/app-quoc-te/lib/test/b.dart"; expect 1 "BannerAd trong lib/test" "$d" "lib/test/b.dart"
d=$(qc qc-test); mkdir -p "$d/app-quoc-te/test"; echo 'final x = BannerAd();' > "$d/app-quoc-te/test/b_test.dart"; expect 0 "tệp thử ngoài lib/ không tính" "$d" "LƯU Ý: rewarded_ads"
while IFS= read -r k; do
  d=$(qc qc-npa3); printf '%s\n' "$k" > "$d/app-quoc-te/lib/b.dart"; expect 1 "AdRequest: $k" "$d" "nonPersonalizedAds"
done <<'HET'
final a = [AdRequest(), AdRequest(nonPersonalizedAds: true)];
final a = AdRequest(/* nonPersonalizedAds: true */);
final a = AdRequest.new();
final a = AdRequest.new;
HET
d=$(qc qc-sel); sed -i 's/AD_ID" tools:node="remove"/AD_ID" tools:node="remove" tools:selector="com.x"/' "$d/$MF"; expect 1 "gỡ quyền kèm tools:selector" "$d" "quyền com.google"
d=$(qc qc-sdk23); sed -i 's/<uses-permission /<uses-permission-sdk-23 /' "$d/$MF"; expect 1 "gỡ nhầm bằng uses-permission-sdk-23" "$d" "thiếu <uses-permission"
for k in com.google.android.libraries.ads.mobile.sdk:ads-mobile-sdk:1 com.vungle:vungle-ads:7 com.inmobi.monetization:inmobi-ads:10; do
  d=$(qc qc-gr); echo "dependencies { implementation(\"$k\") }" > "$d/app-quoc-te/android/build.gradle.kts"; expect 1 "SDK gốc $k" "$d" "build.gradle.kts"
done
d=$(tro qc-chua '"local_network":false'); printf 'dependencies:\n  google_mobile_ads: ^7.0.0\n' > "$d/app/pubspec.yaml"; expect 1 "chưa khai rewarded_ads mà có SDK" "$d" "google_mobile_ads"

# "game_cloud_save" - sao lưu ván chơi vào Google Drive của người chơi (ADR-0070), bảng duyệt THẬT
GD='{"adr":"docs/adr/0009-tro.md","hosts":["accounts.google.com","oauth2.googleapis.com","www.googleapis.com"],"purpose":"sao lưu ván chơi"}'
gd() { # gd <tên> [game_cloud_save JSON] [product] [kind] [nội dung adr]
  local d; d=$(tro "$1" "\"game_cloud_save\":${2:-$GD}" "${@:3}")
  printf "const q = 'https://www.googleapis.com/auth/drive.appdata';\nconst g = 'https://www.googleapis.com/drive/v3/files';\nconst t = 'https://oauth2.googleapis.com/token';\n" > "$d/app/lib/kho.dart"
  printf 'dependencies:\n  google_sign_in: ^7.0.0\n' > "$d/app/pubspec.yaml"; echo "$d"
}
d=$(gd gd-dat); expect 0 "game_cloud_save: đủ điều kiện" "$d" "LƯU Ý: game_cloud_save"
d=$(gd gd-sp "$GD" gia); expect 2 "game_cloud_save: sản phẩm chưa duyệt" "$d" "mục 4 ADR-0070"
d=$(gd gd-lib "$GD" hop-nhat-hinh-tron library); expect 2 "game_cloud_save: kind library" "$d" "chỉ hợp lệ"
d=$(gd gd-la "${GD/\{/\{\"scopes\":[],}"); expect 2 "game_cloud_save: trường lạ" "$d" "trường lạ"
d=$(gd gd-adr "$GD" hop-nhat-hinh-tron app "Không nhắc ngoại lệ."); expect 2 "game_cloud_save: adr không nhắc ADR-0070" "$d" "phải nhắc"
d=$(gd gd-null null); expect 2 "game_cloud_save: null" "$d" "đối tượng"
d=$(gd gd-md "${GD/sao lưu ván chơi/ }"); expect 2 "game_cloud_save: thiếu mục đích" "$d" "mục đích"
for k in graph.facebook.com x.accounts.google.com google.com; do
  d=$(gd gd-may "${GD/\"accounts.google.com\"/\"$k\"}"); expect 2 "game_cloud_save: máy chủ $k" "$d" "không phải máy chủ đã duyệt"
done
d=$(gd gd-rong '{"adr":"docs/adr/0009-tro.md","hosts":[],"purpose":"x"}'); expect 2 "game_cloud_save: hosts rỗng" "$d" "khác rỗng"
d=$(gd gd-thieu "${GD/\"oauth2.googleapis.com\",/}"); expect 1 "mã gọi máy chủ Google chưa liệt kê" "$d" "chưa khai ở game_cloud_save.hosts"
for k in www.googleapis.com googleapis.com google.com; do
  d=$(gd gd-noi); sed -i "s/\"update_hosts\":\[/&\"$k\",/" "$d/network-egress.json"; m="chỉ khai ở"; [ "$k" = googleapis.com ] && m="chỉ mở qua"; expect 2 "khai $k ở update_hosts" "$d" "$m"
done
d=$(gd gd-con); echo "const a = 'https://x.www.googleapis.com/a';" > "$d/app/lib/b.dart"; expect 1 "miền con máy chủ Google" "$d" "miền con"
d=$(gd gd-http); echo "const a = 'http://www.googleapis.com/a';" > "$d/app/lib/b.dart"; expect 1 "http tới máy chủ Google" "$d" "không mã hoá"
d=$(gd gd-uri); echo "final a = Uri.http('www.googleapis.com', '/a');" > "$d/app/lib/b.dart"; expect 1 "Uri.http tới máy chủ Google" "$d" "không mã hoá"
for k in 'final a = g.authorizeScopes(<String>[\n  kDrive,\n  '"'email'"',\n]);' 'const scopes = <String>[\n  "a",\n  "profile",\n];' 'g.authenticate(scopeHint: [\n  "openid",\n]);' 'g.authenticate(scopeHint: ["email"]);'; do
  d=$(gd gd-pv-dong); printf "$k\n" > "$d/app/lib/b.dart"; expect 1 "phạm vi ngoài drive.appdata: ${k:0:30}" "$d" "phạm vi quyền Google"
done
d=$(gd gd-pv-lanh); printf 'final w = PopScope(\n  child: Text("email"),\n);\nfinal s = <String>[\n  // scopes: [\n  "profile",\n];\n' > "$d/app/lib/b.dart"; expect 0 "chữ email ngoài danh sách phạm vi" "$d" "LƯU Ý: game_cloud_save"
for k in drive drive.file drive.appdata.readonly userinfo.email; do
  d=$(gd gd-pv); echo "const a = 'https://www.googleapis.com/auth/$k';" > "$d/app/lib/b.dart"; expect 1 "phạm vi quyền $k" "$d" "ngoài drive.appdata"
done
# ADR-0072: trò đã duyệt sao lưu vẫn không được lấy định danh, nạp script Google, lưu mã ra nơi thường, gọi miền con của hệ
g72() { local d; d=$(gd "$1"); printf '%s\n' "$3" > "$d/app/lib/$2"; echo "$d"; }
d=$(g72 g72-rank b.dart "final u = Uri.parse('https://rank.tsumind.com/score');"); expect 1 "miền con tsumind.com chưa khai" "$d" "rank.tsumind.com"
d=$(g72 g72-rank2 b.dart "final u = Uri.https('rank.tsumind.com', '/score');"); expect 1 "Uri.https tới miền con chưa khai" "$d" "chưa khai game_leaderboard"
d=$(g72 g72-rank3 b.dart "final u = 'https://' + ten + '.tsumind.com/score';"); expect 1 "ghép tên miền con" "$d" "ADR-0072 mục 2.4"
d=$(g72 g72-goc b.dart "final u = Uri.parse('https://tsumind.com/versions/hop-nhat-hinh-tron.json');"); expect 0 "miền đã khai vẫn đạt" "$d" "LƯU Ý: game_cloud_save"
d=$(g72 g72-pv b.dart "const s = 'openid https://www.googleapis.com/auth/drive.appdata';"); expect 1 "openid ghép chung chuỗi phạm vi" "$d" "định danh Google"
d=$(g72 g72-pv2 b.dart "const s = 'https://www.googleapis.com/auth/drive.appdata openid';"); expect 1 "openid đứng sau trong chuỗi" "$d" "định danh Google"
d=$(g72 g72-id b.dart "final t = tk.authentication.idToken;"); expect 1 "đọc ID token" "$d" "định danh Google"
d=$(g72 g72-gsi b.html '<script src="https://accounts.google.com/gsi/client" async></script>'); expect 1 "nạp script GIS" "$d" "ADR-0072 mục 2.3"
d=$(g72 g72-tap b.js "google.accounts.id.prompt();"); expect 1 "One Tap" "$d" "One Tap"
d=$(g72 g72-luu b.js "localStorage.setItem('g', r.access_token);"); expect 1 "lưu mã vào localStorage" "$d" "mã truy cập Google"
d=$(g72 g72-luu2 b.js "localStorage.setItem('diem', 12);"); expect 0 "lưu điểm khách vào localStorage" "$d" "LƯU Ý: game_cloud_save"
# Các cách viết thường gặp (rà #701): lưu mã, định danh, tên miền con.
g72x() { d=$(g72 "$2" "$3" "$4"); expect "$1" "$5" "$d" "${6:-}"; }
g72x 1 g72-l1 b.dart "_prefs.setString('t', a.accessToken);" "prefs có dấu gạch dưới" "mã truy cập Google"
g72x 1 g72-l2 b.dart "prefs.setString(
  'g',
  auth.accessToken,
);" "lưu mã viết nhiều dòng" "mã truy cập Google"
g72x 1 g72-l3 b.dart "File('t').writeAsString(a.accessToken);" "ghi mã ra tệp" "mã truy cập Google"
g72x 1 g72-l4 b.kt 'p.edit().putString("access_token", t)' "putString của Kotlin" "mã truy cập Google"
g72x 1 g72-l5 b.dart "prefs.setString('e', account.email);" "lưu email người chơi" "email của người chơi"
g72x 0 g72-l6 b.js "localStorage.removeItem('access_token');" "dọn mã cũ không bị báo" "LƯU Ý: game_cloud_save"
g72x 0 g72-l7 b.dart "await secure.write(key: 'g', value: a.accessToken);" "lưu bằng kho khoá" "LƯU Ý: game_cloud_save"
g72x 0 g72-l8 b.dart "FlutterSecureStorage(aOptions: AndroidOptions(encryptedSharedPreferences: true))
  .write(key: 'access_token', value: t);" "kho khoá dùng encryptedSharedPreferences" "LƯU Ý: game_cloud_save"
g72x 0 g72-l9 b.kt 'val p = EncryptedSharedPreferences.create(c, "access_token", k, a, b)' "EncryptedSharedPreferences của Kotlin" "LƯU Ý: game_cloud_save"
g72x 0 g72-l10 b.dart "await prefs.setInt('diem', d); final h = a.accessToken;" "hai câu lệnh không liên quan" "LƯU Ý: game_cloud_save"
g72x 0 g72-l11 b.dart "void f(SharedPreferences prefs,
  String accessToken) {}" "tham số không phải lệnh lưu" "LƯU Ý: game_cloud_save"
g72x 1 g72-l12 b.dart "(await SharedPreferences.getInstance()).setString('g', a.accessToken);" "lưu qua getInstance" "mã truy cập Google"
g72x 1 g72-x1 b.dart "await dio.delete('https://rank.tsumind.com/diem');" "lệnh delete tới miền chưa khai" "rank.tsumind.com"
g72x 1 g72-x2 b.dart "api.delete(a.idToken);" "gửi ID token bằng delete" "định danh Google"
g72x 1 g72-d1 b.kt 'b.requestIdToken(cid)' "requestIdToken" "định danh Google"
g72x 1 g72-d2 b.kt 'GoogleIdTokenCredential.createFrom(x)' "GoogleIdTokenCredential" "định danh Google"
g72x 1 g72-d3 b.dart "const s = 'scope=a%20openid';" "openid sau %20" "định danh Google"
g72x 1 g72-d4 b.dart "const s = 'https://www.googleapis.com/auth/drive.appdata email profile';" "email ghép chuỗi phạm vi" "ngoài drive.appdata"
g72x 0 g72-d5 b.dart "final a = f(); // không lấy idToken" "chú thích cuối dòng" "LƯU Ý: game_cloud_save"
g72x 0 g72-d6 b.dart "final invalidToken = android_token;" "invalidToken không phải ID token" "LƯU Ý: game_cloud_save"
g72x 1 g72-t1 b.g.dart "const u = 'https://rank.tsumind.com/score';" "miền con trong tệp sinh" "rank.tsumind.com"
g72x 1 g72-t2 b.dart "final u = Uri.https('rank.gia-la.workers.dev', '/score');" "Uri.https tới máy chủ lạ" "chưa khai 'rank.gia-la.workers.dev'"
g72x 0 g72-t3 b.dart "const t = 'Trang web:\\ntsumind.com https%3A%2F%2Ftsumind.com';" "ký tự mã hoá trước miền đã khai" "LƯU Ý: game_cloud_save"
g72x 1 g72-t4 b.dart "const t = 'a\\nrank.tsumind.com';" "ký tự mã hoá trước miền chưa khai" "'rank.tsumind.com'"
d=$(gd g72-t5); mkdir -p "$d/app/assets"; echo '{"u":"https://rank.tsumind.com/score"}' > "$d/app/assets/c.json"; expect 1 "miền con trong assets" "$d" "rank.tsumind.com"
d=$(gd g72-t6); echo 'x "https://rank.tsumind.com/v1"' > "$d/app/.env.md"; expect 1 "miền con trong .env.md" "$d" "chưa khai game_leaderboard"
# Một dòng .js nén rất dài không được làm cổng treo.
d=$(gd g72-dai); python3 -c 'print("const a=\"" + "A" * 200000 + "\";" + "localStorage.a=1;acc_tok=2;" * 6000 + "\n" + "// " * 60000 + "\"x\"")' > "$d/app/lib/b.js"
t0=$SECONDS; expect 0 "dòng rất dài vẫn đạt" "$d" "LƯU Ý: game_cloud_save"
if [ $((SECONDS - t0)) -gt 60 ]; then echo "  HỎNG  dòng rất dài mất $((SECONDS - t0)) giây"; exit 1; fi
d=$(gd gd-pvt); echo 'final a = DriveApi.driveFileScope;' > "$d/app/lib/b.dart"; expect 1 "hằng DriveApi.driveFileScope" "$d" "ngoài drive.appdata"
d=$(gd gd-pvd); echo 'final a = DriveApi.driveAppdataScope;' > "$d/app/lib/b.dart"; expect 0 "hằng DriveApi.driveAppdataScope" "$d"
for k in "scopes: ['email']" "scopes = <String>['openid', 'x']" "CalendarApi.calendarScope"; do
  d=$(gd gd-pvn); echo "final a = f($k);" > "$d/app/lib/b.dart"; expect 1 "phạm vi $k" "$d" "ngoài drive.appdata"
done
for k in graph.facebook.com people.googleapis.com; do
  d=$(gd gd-ngoai); sed -i "s/\"exceptions\":\[\]/\"exceptions\":[{\"adr\":\"docs\/adr\/0009-tro.md\",\"methods\":[\"GET\"],\"hosts\":[\"$k\"]}]/" "$d/network-egress.json"; expect 2 "sao lưu Drive kèm $k ở exceptions" "$d" "không gọi thêm"
done
d=$(gd gd-chuyen); echo "const a = 'https://accounts.google.com/o/oauth2/v2/auth?redirect_uri=http://127.0.0.1:80/';" > "$d/app/lib/b.dart"; expect 0 "redirect_uri về 127.0.0.1 không bị báo oan" "$d"
d=$(tro gd-ngoaile '"local_network":false'); sed -i 's/"exceptions":\[\]/"exceptions":[{"adr":"docs\/adr\/0009-tro.md","methods":["GET"],"hosts":["www.googleapis.com"]}]/' "$d/network-egress.json"; expect 2 "máy chủ Google ở exceptions khi chưa khai" "$d" "chỉ khai ở"
d=$(tro gd-urihttps '"local_network":false'); echo "final a = Uri.https('www.googleapis.com', '/drive/v3/files');" > "$d/app/lib/b.dart"; expect 1 "Uri.https tới Drive mà chưa khai" "$d" "chưa khai game_cloud_save"
d=$(gd gd-fb); echo '  flutter_facebook_auth: ^7.0.0' >> "$d/app/pubspec.yaml"; expect 1 "gói Facebook vẫn cấm" "$d" "flutter_facebook_auth"
d=$(tro gd-chua '"local_network":false'); printf 'dependencies:\n  google_sign_in: ^7.0.0\n' > "$d/app/pubspec.yaml"; expect 1 "google_sign_in mà chưa khai" "$d" "chưa khai game_cloud_save"
d=$(tro gd-keo '"local_network":false'); printf 'packages:\n  google_sign_in_android:\n    dependency: transitive\n' > "$d/app/pubspec.lock"; expect 1 "google_sign_in bị kéo theo qua pubspec.lock" "$d" "google_sign_in_android"
d=$(tro gd-goi '"local_network":false'); echo "const a = 'https://www.googleapis.com/drive/v3/files';" > "$d/app/lib/b.dart"; expect 1 "gọi Drive mà chưa khai" "$d" "ngoài network-egress.json"

# Rà độc lập XD-0075: miền đơn vị đã gỡ vẫn bị cấm (TB1)
for k in update_hosts allow_open_in_browser neutral_hosts; do
  d=$(mk "go-$k"); printf '{"v":1,"product":"tsutmylink","update_hosts":["tsumind.com"],"neutral_hosts":[],"allow_open_in_browser":[]}\n' > "$d/network-egress.json"
  sed -i "s/\"$k\":\[/&\"id.xanuicam.vn\",/; s/,\]/]/" "$d/network-egress.json"; expect 2 "miền UBND đã gỡ khai ở $k" "$d" "miền đơn vị xanuicam.vn"
done
# Máy chủ quản trị trong tệp không phải mã (TB2)
for f in assets/config.json config.yaml .env.production lib/app_vi.arb res/strings.xml site/_redirects site/wrangler.jsonc site/a.css site/b.mdx src/x.g.dart; do
  d=$(sf sf-tep); mkdir -p "$d/$(dirname "$f")"; echo 'x https://quantri-tmylink.tsumind.com/ y' > "$d/$f"; expect 1 "máy chủ quản trị trong $f" "$d" "nhắc máy chủ quản trị"
done
d=$(sf sf-md-ok); echo 'https://quantri-tmylink.tsumind.com' > "$d/README.md"; echo '{"o":"https://quantri-tmylink.tsumind.com"}' > "$d/admin/wrangler.json"; expect 0 "README và admin/ được nhắc máy chủ quản trị" "$d"
d=$(sf sf-json-http); echo '{"u":"http://danhba-tmylink.tsumind.com/x"}' > "$d/src/c.json"; expect 1 "http:// tới máy chủ phát trong JSON" "$d" "không mã hoá"
d=$(sf sf-csp-cham); printf "/*\n  Content-Security-Policy: default-src https://quantri-tmylink.tsumind.com.\n" > "$d/src/_headers"; expect 1 "CSP default-src máy chủ quản trị, dấu chấm cuối" "$d" "nhắc máy chủ quản trị"
d=$(mk csp-cham); printf "/*\n  Content-Security-Policy: connect-src 'self' https://evil_la.io.\n" > "$d/src/_headers"; expect 1 "CSP connect-src máy chủ lạ có gạch dưới + dấu chấm cuối" "$d" "ngoài network-egress.json"
d=$(sf sf-con-ma); echo 'fetch("https://x.danhba-tmylink.tsumind.com/a")' > "$d/src/b.ts"; expect 1 "miền con của máy chủ phát trong mã" "$d" "miền con"
d=$(sf sf-uri-http); echo "final u = Uri.http('danhba-tmylink.tsumind.com', '/a');" > "$d/src/b.dart"; expect 1 "Uri.http tới máy chủ phát" "$d" "Uri.http"
# admin_egress chỉ áp cho admin/ (TB4)
AE='"admin_egress":[{"hosts":["nhom-gia.cloudflareaccess.com"],"purpose":"khoá kiểm JWT Access"}]'
SFA="${SF%\}},$AE}"
d=$(sf ae-dat "$SFA"); echo 'fetch("https://nhom-gia.cloudflareaccess.com/cdn-cgi/access/certs")' > "$d/admin/src/b.ts"; expect 0 "admin_egress: mã admin/ gọi đích đã khai" "$d"
echo 'fetch("https://nhom-gia.cloudflareaccess.com/x")' > "$d/src/b.ts"; expect 1 "admin_egress không mở cho mã app" "$d" "src/b.ts:1: máy chủ 'nhom-gia"
d=$(sf ae-http "$SFA"); echo 'fetch("http://nhom-gia.cloudflareaccess.com/x")' > "$d/admin/src/b.ts"; expect 1 "admin_egress: http:// trong mã" "$d" "không mã hoá"
d=$(sf ae-http-csp "$SFA"); printf "/*\n  Content-Security-Policy: connect-src 'self' http://nhom-gia.cloudflareaccess.com\n" > "$d/admin/_headers"; expect 1 "admin_egress: http:// trong CSP" "$d" "không mã hoá"
d=$(sf nhay-qt); printf "const a = [\n  'https://quantri-tmylink.tsumind.com',\n];\n" > "$d/src/b.ts"; expect 1 "dòng mở đầu bằng nháy đơn: máy chủ quản trị" "$d" "nhắc máy chủ quản trị"
d=$(mk nhay-la); printf "final u =\n    'https://evil-la.io/x';\n" > "$d/src/b.dart"; expect 1 "dòng mở đầu bằng nháy đơn: máy chủ lạ" "$d" "evil-la.io"
d=$(sf ae-chua); echo 'fetch("https://nhom-gia.cloudflareaccess.com/x")' > "$d/admin/src/b.ts"; expect 1 "admin/ gọi đích chưa khai" "$d" "ngoài network-egress.json"
d=$(sf ae-md "${SFA/khoá kiểm JWT Access/ }"); expect 2 "admin_egress: thiếu mục đích" "$d" "admin_egress[0].purpose"
d=$(sf ae-dv "${SFA/nhom-gia.cloudflareaccess.com/id.xanuicam.vn}"); expect 2 "admin_egress: miền đơn vị" "$d" "là miền đơn vị"
d=$(sf ae-la "${SFA/\"purpose\":\"khoá/\"x\":1,\"purpose\":\"khoá}"); expect 2 "admin_egress: trường lạ" "$d" "admin_egress[0]"

# "org_workspace" - hệ thống làm việc nhóm của tổ chức (ADR-0044, phiếu XD-0088), bảng duyệt THẬT
OW='{"adr":"docs/adr/0022-he-thong.md","hosts":["api-tmylink.tsumind.com","api-thu-tmylink.tsumind.com"],"purpose":"dữ liệu công việc của đơn vị"}'
OWP="${OW%\}},\"push_wake\":{\"provider\":\"fcm\",\"purpose\":\"mã đánh thức\"}}"
ow() { # ow <tên> [org_workspace JSON] [product] [kind] [nội dung adr]
  local d; d=$(mk "$1"); echo "${5:-Theo ADR-0044 của bộ quy ước.}" > "$d/docs/adr/0022-he-thong.md"; mkdir -p "$d/server/src"
  printf '{"v":1,"product":"%s","kind":"%s","update_hosts":["tsumind.com"],"allow_open_in_browser":[],"org_workspace":%s}\n' \
    "${3:-tsutmylink}" "${4:-app}" "${2:-$OW}" > "$d/network-egress.json"
  echo 'const G: &str = "https://api-tmylink.tsumind.com";' > "$d/src/a.rs"; echo "$d"
}
d=$(ow ow-dat); expect 0 "org_workspace: sản phẩm + máy chủ API đã duyệt" "$d" "hệ thống tổ chức ADR-0044"
echo 'fetch("https://la.example-khac.io/x")' > "$d/src/b.ts"; expect 1 "org_workspace: máy chủ lạ vẫn trượt" "$d" "la.example-khac.io"
d=$(mk ow-chua); echo 'fetch("https://api-tmylink.tsumind.com/v1/lenh")' > "$d/src/a.ts"; expect 1 "gọi máy chủ API mà chưa khai (miền cha đã khai)" "$d" "chưa khai org_workspace"
d=$(mk ow-chua-json); echo '{"api":"https://api-tmylink.tsumind.com"}' > "$d/src/a.json"; expect 1 "máy chủ API trong tệp cấu hình, chưa khai" "$d" "chưa khai org_workspace"
d=$(ow ow-mot "${OW/,\"api-thu-tmylink.tsumind.com\"/}"); echo 'x("https://api-thu-tmylink.tsumind.com")' > "$d/src/b.ts"; expect 1 "máy chủ thử không khai mà mã gọi" "$d" "chưa khai org_workspace"
d=$(ow ow-sp "$OW" gia); expect 2 "org_workspace: sản phẩm chưa duyệt" "$d" "chưa có trong bảng mục 4 ADR-0044"
d=$(ow ow-lib "$OW" tsutmylink library); expect 2 "org_workspace: kind library" "$d"
d=$(ow ow-may "${OW/api-tmylink/api2-tmylink}"); expect 2 "org_workspace: máy chủ chưa duyệt" "$d" "không phải máy chủ API đã duyệt"
d=$(ow ow-cha "${OW/api-tmylink.tsumind.com/tsumind.com}"); expect 2 "org_workspace: khai miền cha" "$d"
d=$(ow ow-md "${OW/dữ liệu công việc của đơn vị/ }"); expect 2 "org_workspace: thiếu mục đích" "$d" "mục đích"
d=$(ow ow-la "${OW/\{/\{\"x\":1,}"); expect 2 "org_workspace: trường lạ" "$d" "trường lạ"
d=$(ow ow-adr "$OW" tsutmylink app "Không nhắc."); expect 2 "org_workspace: adr không nhắc ADR-0044" "$d"
d=$(ow ow-null null); expect 2 "org_workspace: null" "$d"
d=$(ow ow-up); sed -i 's/"update_hosts":\["tsumind.com"\]/"update_hosts":["tsumind.com","api-tmylink.tsumind.com"]/' "$d/network-egress.json"; expect 2 "máy chủ API khai ở update_hosts" "$d" "chỉ khai ở"
d=$(ow ow-http); echo 'x("http://api-tmylink.tsumind.com/v1")' > "$d/src/b.ts"; expect 1 "http:// tới máy chủ API" "$d" "không mã hoá"
d=$(ow ow-ws); echo 'x("ws://api-tmylink.tsumind.com/v1/ws")' > "$d/src/b.ts"; expect 1 "ws:// tới máy chủ API" "$d" "không mã hoá"
d=$(ow ow-uri); echo "final u = Uri.http('api-tmylink.tsumind.com', '/v1');" > "$d/src/b.dart"; expect 1 "Uri.http tới máy chủ API" "$d" "Uri.http"
d=$(ow ow-con); echo 'x("https://a.api-tmylink.tsumind.com/v1")' > "$d/src/b.ts"; expect 1 "miền con của máy chủ API" "$d" "miền con"
d=$(ow ow-csp); printf "/*\n  Content-Security-Policy: connect-src 'self' https://api-tmylink.tsumind.com\n" > "$d/src/_headers"; expect 1 "CSP website trỏ máy chủ API" "$d" "chưa cho trang web nào gọi API"
FB='dependencies:\n  firebase_core: ^3.0.0\n  firebase_messaging: ^15.0.0\n'
d=$(ow fcm-chua); printf "$FB" > "$d/pubspec.yaml"; expect 1 "FCM khi chưa khai push_wake" "$d" "firebase_messaging"
d=$(ow fcm-dat "$OWP"); printf "$FB" > "$d/pubspec.yaml"; echo 'implementation("com.google.firebase:firebase-messaging:24.0.0")' > "$d/build.gradle.kts"
echo 'fetch("https://fcm.googleapis.com/v1/projects/x/messages:send")' > "$d/server/src/day.ts"; expect 0 "push_wake: gói nhắn tin + máy chủ gửi FCM" "$d" "FCM đánh thức"
echo 'fetch("https://fcm.googleapis.com/v1/x")' > "$d/src/b.ts"; expect 1 "app không được gọi thẳng máy chủ FCM" "$d" "ngoài server/"
d=$(ow fcm-pv "$OWP"); sed -i '0,/"v":1,/s//"v":1,"neutral_hosts":["www.googleapis.com"],/' "$d/network-egress.json"
echo "const s = 'https://www.googleapis.com/auth/firebase.messaging';" > "$d/server/src/pv.ts"; expect 0 "push_wake: tên phạm vi quyền FCM trong server/" "$d" "FCM đánh thức"
for k in https://www.googleapis.com/drive/v3/files https://www.googleapis.com/auth/firebase.messaging.x www.googleapis.com; do
  echo "const s = '$k';" > "$d/server/src/pv2.ts"; expect 1 "push_wake: server/ nhắc $k" "$d" "chỉ được là tên phạm vi"
done
rm "$d/server/src/pv2.ts"
echo "const s = 'https://www.googleapis.com/drive/v3/files';" > "$d/src/pv.ts"; expect 1 "push_wake: app không được gọi www.googleapis.com" "$d" "ngoài server/"
d=$(ow fcm-pvk); sed -i '0,/"v":1,/s//"v":1,"neutral_hosts":["www.googleapis.com"],/' "$d/network-egress.json"; expect 2 "không khai push_wake thì không khai www.googleapis.com ở neutral_hosts" "$d" "game_cloud_save"
d=$(ow fcm-dart "$OWP"); echo "final u = Uri.https('fcm.googleapis.com', '/v1/x');" > "$d/src/b.dart"; expect 1 "Uri.https tới FCM trong app" "$d" "ngoài server/"
d=$(ow fcm-json "$OWP"); echo '{"u":"https://fcm.googleapis.com/v1/x"}' > "$d/src/b.json"; expect 1 "FCM trong tệp cấu hình của app" "$d" "ngoài server/"
d=$(ow fcm-tt "$OWP"); echo 'x("http://fcm.googleapis.com/v1")' > "$d/server/src/b.ts"; expect 1 "http:// tới FCM trong server/" "$d"
d=$(mk fcm-exc); echo '{"v":1,"product":"x","update_hosts":["tsumind.com","googleapis.com"],"allow_open_in_browser":[]}' > "$d/network-egress.json"; expect 2 "khai miền cha googleapis.com để lọt FCM" "$d" "chỉ mở qua"
d=$(mk fcm-lam); echo 'x("fcm.googleapis.com")' > "$d/src/a.ts"; expect 1 "repo không khai push_wake nhắc FCM" "$d" "ngoài server/"
d=$(ow ow-dong); printf 'const u = `https://${t}.api-tmylink.tsumind.com/x`;\n' > "$d/src/b.ts"; expect 1 "miền con ghép động của máy chủ API" "$d" "miền con"
d=$(ow ow-scheme); echo "Uri(scheme: 'http', host: 'api-tmylink.tsumind.com')" > "$d/src/b.dart"; expect 1 "scheme http tách phần tới máy chủ API" "$d" "không mã hoá"
d=$(ow ow-csps); printf "/*\n  Content-Security-Policy: connect-src 'self' https://*.tsumind.com\n" > "$d/src/_headers"; expect 1 "CSP *.tsumind.com phủ máy chủ API" "$d" "phủ cả máy chủ API"
d=$(ow fcm-cp "$OWP"); echo 'classpath("com.google.gms:google-services:4.4.2")' > "$d/build.gradle.kts"; expect 0 "push_wake: plugin google-services dạng classpath" "$d"
d=$(mk sdk-admin); echo '{"dependencies":{"firebase-admin":"13.0.0"}}' > "$d/package.json"; expect 1 "npm firebase-admin" "$d" "firebase-admin"
d=$(ow fcm-nhay "$OWP"); printf 'dependencies:\n  "firebase_analytics": ^11.0.0\n' > "$d/pubspec.yaml"; expect 1 "khoá pubspec có nháy" "$d" "firebase_analytics"
d=$(mk sdk-xam); echo '<PackageReference Include="Xamarin.Firebase.Analytics" Version="1" />' > "$d/a.csproj"; expect 1 "csproj Xamarin.Firebase" "$d" "Firebase"
d=$(ow fcm-ana "$OWP"); printf "$FB  firebase_analytics: ^11.0.0\n" > "$d/pubspec.yaml"; expect 1 "push_wake không mở Analytics" "$d" "firebase_analytics"
d=$(ow fcm-gr "$OWP"); echo 'implementation("com.google.firebase:firebase-crashlytics:19.0.0")' > "$d/build.gradle.kts"; expect 1 "push_wake không mở Crashlytics" "$d" "com.google.firebase"
d=$(ow fcm-gr2 "$OWP"); echo 'implementation("com.google.firebase:firebase-messaging-directboot:1.0")' > "$d/build.gradle.kts"; expect 1 "tên gói gần giống nhắn tin" "$d" "com.google.firebase"
d=$(ow fcm-npm "$OWP"); echo '{"dependencies":{"firebase":"10.0.0"}}' > "$d/package.json"; expect 1 "push_wake không mở SDK web" "$d" "firebase"
d=$(ow fcm-nha "${OWP/\"fcm\"/\"onesignal\"}"); expect 2 "push_wake: nhà cung cấp khác" "$d" "push_wake"
d=$(ow fcm-thieu "${OWP/,\"purpose\":\"mã đánh thức\"/}"); expect 2 "push_wake: thiếu mục đích" "$d" "push_wake"

STDG="$T/std"; mkdir -p "$STDG/scripts" "$STDG/docs/adr"; cp "$GATE" "$STDG/scripts/"; GATE_THAT="$GATE"; GATE="$STDG/scripts/check-network-egress.sh"
DONG='| `x/gia` | `gia` | `donvi.vn` | nay | - |'
OIG='{"adr":"docs/adr/0015-ubnd.md","issuer":"id.donvi.vn","egress":[{"hosts":["id.donvi.vn","id.xanuicam.vn"],"purpose":"x"}]}'
OIG="${OIG/,\"id.xanuicam.vn\"/}"
d=$(oi bg "$OIG" gia); echo 'const a = 1;' > "$d/src/a.rs"
printf '## 4. Duyệt\n\n%s\n\n## 5. X\n' "$DONG" > "$STDG/docs/adr/0035-x.md"; expect 0 "bảng giả: dòng duyệt thật" "$d"
printf '## 4. Duyệt\n\n```text\n%s\n```\n\n## 5. X\n' "$DONG" > "$STDG/docs/adr/0035-x.md"; expect 2 "dòng duyệt trong khối mã không tính" "$d"
printf '## 4. Duyệt\n\n<!--\n%s\n-->\n\n## 5. X\n' "$DONG" > "$STDG/docs/adr/0035-x.md"; expect 2 "dòng duyệt trong chú thích không tính" "$d"
printf '## 4. Giả\n\n%s\n\n## 4. Duyệt\n\n## 5. X\n' "$DONG" > "$STDG/docs/adr/0035-x.md"; expect 2 "hai mục 4 ⇒ từ chối" "$d"
printf '## 4. Duyệt\n\n```text\n%s\n\n## 5. X\n' "$DONG" > "$STDG/docs/adr/0035-x.md"; expect 2 "khối mã không đóng ⇒ từ chối" "$d"
printf '## 4. Duyệt\n\n<!--\n%s\n\n## 5. X\n' "$DONG" > "$STDG/docs/adr/0035-x.md"; expect 2 "chú thích không đóng ⇒ từ chối" "$d"
printf '## 4. Duyệt\n\n    %s\n\n## 5. X\n' "$DONG" > "$STDG/docs/adr/0035-x.md"; expect 2 "bảng thụt lề (khối mã) ⇒ từ chối" "$d"
printf '## 4. Duyệt\n\n| `x/gia2` | `gia2` | `xa.gov.vn` | nay | - |\n\n## 5. X\n' > "$STDG/docs/adr/0035-x.md"
d=$(mk dv-cha); sed -i 's/"github.com"/"gov.vn"/' "$d/network-egress.json"; expect 2 "khai miền cha của miền đơn vị" "$d"
printf '## 4. Duyệt\n\n| A | B | C | D |\n| - | - | - | - |\n| `x/gia` | `gia` | `phat.vidu.vn` | quantri.vidu.vn |\n\n## 5. X\n' > "$STDG/docs/adr/0037-x.md"
d=$(mk b37); expect 2 "bảng ADR-0037 có dòng sai khuôn ⇒ từ chối" "$d" "sai khuôn"
rm "$STDG/docs/adr/0037-x.md"
printf '## 4. Duyệt\n\n| A | B | C | D |\n| - | - | - | - |\n| `x/gia` | `gia` | ban-do.vidu.vn | nay |\n\n## 5. X\n' > "$STDG/docs/adr/0057-x.md"
d=$(mk b57); expect 2 "bảng ADR-0057 có dòng sai khuôn ⇒ từ chối" "$d" "sai khuôn"
rm "$STDG/docs/adr/0057-x.md"
WS4() { printf '## 4. Duyệt\n\n| A | B | C | D | E | F |\n| - | - | - | - | - | - |\n| `x/gia` | `tsutmylink` | `api-tmylink.tsumind.com` | `api-thu-tmylink.tsumind.com` | %s | nay |\n\n## 5. X\n' "$1" > "$STDG/docs/adr/0044-x.md"; }
WS4 '`khong`'; d=$(ow ws-khong "$OWP"); expect 2 "push_wake khi bảng không cho đẩy" "$d" "chưa được duyệt đẩy"
WS4 'co'; d=$(mk ws-sai); expect 2 "bảng ADR-0044 có dòng sai khuôn ⇒ từ chối" "$d" "sai khuôn"
# "game_leaderboard" (ADR-0075): bảng thật chưa có trò chơi nào nên dùng bảng giả ở bộ quy ước giả.
rm -f "$STDG"/docs/adr/*; cp "$HERE"/../docs/adr/00{35,37,44,57,70}-*.md "$STDG/docs/adr/"
printf '## 4. Duyệt\n\n| A | B | C |\n| - | - | - |\n| Trò | `hop-nhat-hinh-tron` | nay |\n\n## 5. X\n' > "$STDG/docs/adr/0075-x.md"
XH='{"adr":"docs/adr/0009-tro.md","hosts":["rank.tsumind.com"],"audience":"13+","purpose":"xếp hạng"}'
xh() { # xh <tên> [game_leaderboard JSON] [dòng mã Dart]
  local d; d=$(tro "$1" "\"game_cloud_save\":$GD,\"game_leaderboard\":${2:-$XH}" hop-nhat-hinh-tron app "Áp dụng ADR-0070 và ADR-0075.")
  printf '%s\n' "${3:-final a = 1;}" > "$d/app/lib/b.dart"; echo "$d"
}
d=$(xh xh-dat "$XH" "final u = Uri.https('rank.tsumind.com', '/v1/scores');"); expect 0 "game_leaderboard: đủ điều kiện" "$d" "LƯU Ý: game_leaderboard"
d=$(xh xh-tuoi "${XH/13+/all}"); expect 2 "game_leaderboard: trò chơi có trẻ em" "$d" "13+"
d=$(xh xh-thieu-tuoi "${XH/\"audience\":\"13+\",/}"); expect 2 "game_leaderboard: thiếu nhóm tuổi" "$d" "13+"
d=$(xh xh-may "${XH/rank.tsumind.com/diem.tsumind.com}"); expect 2 "game_leaderboard: máy chủ khác" "$d" "phải đúng là"
d=$(xh xh-la "${XH/\{/\{\"x\":1,}"); expect 2 "game_leaderboard: trường lạ" "$d" "trường lạ"
d=$(xh xh-rong "${XH/\"rank.tsumind.com\"/}"); expect 2 "game_leaderboard: hosts rỗng" "$d" "phải đúng là"
d=$(tro xh-le "\"game_leaderboard\":$XH" hop-nhat-hinh-tron app "ADR-0075"); expect 2 "game_leaderboard: thiếu game_cloud_save" "$d" "khai kèm"
d=$(tro xh-adr "\"game_cloud_save\":$GD,\"game_leaderboard\":$XH" hop-nhat-hinh-tron app "Chỉ ADR-0070."); expect 2 "game_leaderboard: adr không nhắc ADR-0075" "$d" "phải nhắc ADR-0075"
d=$(xh xh-noi); sed -i 's/"update_hosts":\[/&"rank.tsumind.com",/' "$d/network-egress.json"; expect 2 "khai máy chủ xếp hạng ở update_hosts" "$d" "chỉ khai ở"
d=$(xh xh-noi2); sed -i 's/"allow_open_in_browser":\[/&"rank.tsumind.com",/; s/,\]/]/' "$d/network-egress.json"; expect 2 "khai máy chủ xếp hạng ở allow_open_in_browser" "$d" "chỉ khai ở"
d=$(xh xh-noi3); sed -i 's/"update_hosts":\[/&"a.rank.tsumind.com",/' "$d/network-egress.json"; expect 2 "khai miền con của máy chủ xếp hạng" "$d" "chỉ khai ở"
d=$(xh xh-thua "${XH/\"rank.tsumind.com\"/\"rank.tsumind.com\",\"vidu.com\"}"); expect 2 "game_leaderboard: thừa máy chủ" "$d" "phải đúng là"
xhm() { d=$(xh "$2" "$XH" "$3"); expect "$1" "$4" "$d" "$5"; }
xhm 0 xh-id "final t = tk.authentication.idToken;" "ID token khi đã khai" "LƯU Ý: game_leaderboard"
xhm 0 xh-pv "g.authenticate(scopeHint: ['openid']);" "openid khi đã khai" "LƯU Ý: game_leaderboard"
xhm 1 xh-pv2 "g.authenticate(scopeHint: ['openid', 'email']);" "email vẫn cấm" "ngoài drive.appdata"
xhm 1 xh-pv3 "const s = 'openid email';" "openid email trong một chuỗi" "ngoài drive.appdata"
xhm 1 xh-pv4 "const s = 'profile https://www.googleapis.com/auth/drive.appdata openid';" "profile trong chuỗi phạm vi" "ngoài drive.appdata"
xhm 1 xh-pv5 "const scopes = <String>[
  'openid',
  'profile',
];" "profile trong danh sách nhiều dòng" "phạm vi quyền Google"
xhm 1 xh-luu "prefs.setString('t', a.idToken);" "lưu ID token ra nơi thường" "mã truy cập Google"
xhm 1 xh-luu2 "prefs.setString(
  't',
  a.idToken,
);" "lưu ID token viết nhiều dòng" "mã truy cập Google"
xhm 1 xh-con "const u = 'https://x.rank.tsumind.com/a';" "miền con máy chủ xếp hạng" "miền con của máy chủ xếp hạng"
xhm 1 xh-dong "const u = 'http://rank.\$d/v1';" "http tới tên ghép động" "không mã hoá"
xhm 1 xh-uri2 "final u = Uri.http(
  'rank.tsumind.com',
  '/a',
);" "Uri.http viết nhiều dòng" "không mã hoá"
xhm 1 xh-uri3 "final u = Uri(
  scheme: 'http',
  host: 'rank.tsumind.com',
);" "scheme http viết nhiều dòng" "không mã hoá"
xhm 0 xh-uri4 "final u = Uri(
  scheme: 'https',
  host: 'rank.tsumind.com',
  port: 443,
);" "scheme https viết nhiều dòng" "LƯU Ý: game_leaderboard"
xhm 1 xh-cong "HttpClient().post('rank.tsumind.com', 80, '/v1');" "HttpClient.post đi http" "không mã hoá"
xhm 1 xh-cong2 "HttpClient().post(
  'rank.tsumind.com',
  443,
);" "HttpClient.post nhiều dòng" "không mã hoá"
xhm 1 xh-pv6 "const s = 'email openid';" "email đứng trước openid" "ngoài drive.appdata"
xhm 1 xh-pv7 "const quyen = ['openid', 'email'];" "email trong biến không tên scope" "openid kèm email"
xhm 1 xh-pv10 "const quyen = ['email', 'openid'];" "email đứng trước openid trong danh sách" "openid kèm email"
xhm 1 xh-luu6 "prefs.setString('t', myIDToken);" "lưu myIDToken" "mã truy cập Google"
xhm 1 xh-pv8 "final q = <String>[
  'openid',
  'email',
];" "danh sách nhiều dòng không tên scope" "openid kèm email"
xhm 1 xh-pv9 "final q = 'openid' + ' email';" "ghép chuỗi openid và email" "openid kèm email"
xhm 0 xh-chu "const t = 'Chỉ dùng openid, không lấy email';" "câu giao diện nhắc openid và email" "LƯU Ý: game_leaderboard"
xhm 1 xh-luu3 "prefs.setString('t', rawIdToken);" "lưu rawIdToken" "mã truy cập Google"
xhm 1 xh-luu4 "prefs.setString('t', googleidtoken);" "lưu googleidtoken" "mã truy cập Google"
xhm 0 xh-luu5 "prefs.setString('t', gridToken + androidToken + ValidToken);" "tên chỉ giống ID token" "LƯU Ý: game_leaderboard"
for f in assets/c.json lib/c.g.dart; do
  d=$(xh xh-tep); mkdir -p "$d/app/assets"; echo "{'u':'http://rank.tsumind.com/v1'}" > "$d/app/$f"; expect 1 "http tới máy chủ xếp hạng trong $f" "$d" "không mã hoá"
done
# Chuỗi lặp dài không được làm biểu thức phạm vi chạy theo bình phương.
d=$(xh xh-dai); python3 -c 'print("const a=\"" + "email x " * 40000 + "\";" + "const b=\"" + "openid x " * 40000 + "\";\n" + "var email = 1, " * 20000 + "\n" + "\"openid\", " * 20000)' > "$d/app/lib/b.js"
t0=$SECONDS; expect 0 "chuỗi lặp dài vẫn đạt" "$d" "LƯU Ý: game_leaderboard"
if [ $((SECONDS - t0)) -gt 20 ]; then echo "  HỎNG  chuỗi lặp dài mất $((SECONDS - t0)) giây"; exit 1; fi
xhm 1 xh-http "const u = 'http://rank.tsumind.com/a';" "http tới máy chủ xếp hạng" "không mã hoá"
xhm 1 xh-uri "final u = Uri.http('rank.tsumind.com', '/a');" "Uri.http tới máy chủ xếp hạng" "không mã hoá"
xhm 1 xh-khac "const u = 'https://diem.tsumind.com/a';" "miền con khác của hệ" "ADR-0072 mục 2.4"
GATE="$GATE_THAT"
d=$(xh xh-that); expect 2 "game_leaderboard: bảng thật chưa có trò chơi" "$d" "mục 4 ADR-0075"
d=$(mk xh-cha); echo "const u = 'https://rank.tsumind.com/v1';" > "$d/src/a.ts"; expect 1 "chưa khai mà nhắc máy chủ xếp hạng, đã khai miền cha" "$d" "chưa khai game_leaderboard"
for f in assets/c.json src/c.g.dart res/strings.xml build.gradle lib/vi.arb src/generated/c.ts _headers; do
  d=$(mk xh-cau); mkdir -p "$d/$(dirname "$f")"; echo "x 'https://rank.tsumind.com/v1' y" > "$d/$f"; expect 1 "chưa khai mà nhắc máy chủ xếp hạng trong $f" "$d" "chưa khai game_leaderboard"
done
for k in google_sign_in googleapis googleapis_auth; do
  d=$(mk goi-google); mkdir -p "$d/app"; printf "dependencies:\n  $k: ^7.0.0\n" > "$d/app/pubspec.yaml"; expect 1 "gói $k khi chưa khai game_cloud_save" "$d" "chưa khai game_cloud_save"
done
d=$(mk yaml-chu-thich); mkdir -p "$d/app"; printf 'dependencies:\n  a: ^1.0.0 # bo, firebase_core: cu\n# {google_sign_in: cu}\n' > "$d/app/pubspec.yaml"; expect 0 "tên gói chỉ nằm trong chú thích" "$d" ""
d=$(mk yaml-chu-thich2); mkdir -p "$d/app"; printf 'dependencies:\n  # bo\n  firebase_core: ^1.0.0 # that\n' > "$d/app/pubspec.yaml"; expect 1 "gói thật cạnh chú thích" "$d" "pubspec.yaml:3"

echo "Kết quả: $PASS đạt, $FAILN hỏng"
[[ $FAILN == 0 ]]
