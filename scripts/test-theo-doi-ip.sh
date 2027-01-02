#!/usr/bin/env bash
# Kiểm thử theo-doi-ip.py bằng IP mẫu và thư mục tạm, không gọi mạng.
set -uo pipefail
cd "$(dirname "$0")" || exit 1
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
export THEO_DOI_IP_HOME="$T" THEO_DOI_IP_GIA=8.8.8.8
dat=0; truot=0
kt() { # <tên> <mã mong đợi> <chuỗi phải có> <lệnh...>; mọi đầu ra đều không được chứa IP mẫu
  local ten=$1 ma=$2 chuoi=$3 ra rc; shift 3
  ra=$("$@" 2>&1); rc=$?
  if [[ $rc == "$ma" && $ra == *"$chuoi"* && $ra != *8.8.8.8* && $ra != *9.9.9.9* ]]; then
    dat=$((dat + 1))
  else
    truot=$((truot + 1)); echo "TRƯỢT $ten (mã $rc): $ra"
  fi
}
P=(python3 -I theo-doi-ip.py)
kt "ghi không in IP" 0 "đã ghi" "${P[@]}" ghi
kt "sổ quyền 600" 0 "600" stat -c %a "$T/.local/share/tsumind/ip-nguon.tsv"
kt "xem không ở terminal thì che" 0 "mạng 1" "${P[@]}" xem
printf '8.8.8.8\n' >> "$T/.local/share/tsumind/ip-nguon.tsv"
kt "dòng hỏng không lộ IP" 0 "bỏ qua 1 dòng" "${P[@]}" xem
printf '2026-12-24T10:00\t8.8.8.8\n2026-12-24T11:00+07:00\t8.8.8.8' >> "$T/.local/share/tsumind/ip-nguon.tsv"
kt "ghi sau dòng dở" 0 "đã ghi" env THEO_DOI_IP_GIA=9.9.9.9 "${P[@]}" ghi
kt "thiếu múi giờ thì bỏ, dòng dở không nối" 0 "bỏ qua 2 dòng" "${P[@]}" xem
kt "đếm số lần đổi" 0 ", 1 lần đổi" "${P[@]}" xem
export THEO_DOI_IP_HOME="$T/v6"
kt "ghi IPv6" 0 "đã ghi" env THEO_DOI_IP_GIA=2606:4700::1 "${P[@]}" ghi
kt "ghi IPv6 tạm khác" 0 "đã ghi" env THEO_DOI_IP_GIA=2606:4700::abcd "${P[@]}" ghi
kt "IPv6 gộp theo /64" 0 " 0 lần đổi" env THEO_DOI_IP_GIA=2606:4700::1 "${P[@]}" xem
export THEO_DOI_IP_HOME="$T"
kt "pty của agent vẫn che" 0 "mạng 1" env -u CLAUDECODE CLAUDE_CODE_ENTRYPOINT=cli script -qec "python3 -I theo-doi-ip.py xem" /dev/null
kt "lỗi lạ không lộ giá trị" 2 "lỗi ValueError" env THEO_DOI_IP_GIA=8.8.8.8x IP_NHA=1.1.1.1 IP_CO_QUAN=1.1.1.1 "${P[@]}" kiem
kt "go không chạm bộ hẹn giờ thật" 1 "không chạy với" "${P[@]}" go
kt "mất mạng" 2 "không đo được" env THEO_DOI_IP_GIA= "${P[@]}" ghi
kt "IP trong danh sách" 0 "HỢP LỆ, thuộc IP_NHA" env IP_NHA=8.8.8.8/32 IP_CO_QUAN="9.9.9.9, 1.1.1.0/24" "${P[@]}" kiem
kt "IP ngoài danh sách" 1 "KHÔNG nằm" env IP_NHA=1.1.1.1 IP_CO_QUAN=9.9.9.9 "${P[@]}" kiem
kt "mở cho mọi IP" 1 "quá rộng" env IP_NHA=0.0.0.0/0 IP_CO_QUAN=8.8.8.8 "${P[@]}" kiem
kt "IP nội bộ" 1 "nội bộ" env IP_NHA=192.168.1.5 IP_CO_QUAN=8.8.8.8 "${P[@]}" kiem
kt "gõ sai" 1 "không đúng dạng" env IP_NHA=8.8.8 IP_CO_QUAN=8.8.8.8 "${P[@]}" kiem
kt "thiếu biến" 1 "IP_CO_QUAN chưa có" env IP_NHA=8.8.8.8 "${P[@]}" kiem
kt "agent không chép được IP" 2 "chỉ chủ dự án" env -u CLAUDECODE CLAUDE_CODE_ENTRYPOINT=cli script -qec "python3 -I theo-doi-ip.py chep" /dev/null
mkdir -p "$T/bin"; printf '#!/bin/sh\ncat > "%s/clip"\n' "$T" > "$T/bin/clip.exe"; chmod +x "$T/bin/clip.exe"
kt "chủ dự án chép, không hiện IP" 0 "Đã chép" env -u CLAUDECODE -u CLAUDE_CODE_ENTRYPOINT PATH="$T/bin:$PATH" script -qec "python3 -I theo-doi-ip.py chep" /dev/null
kt "bộ nhớ tạm nhận đúng IP" 0 "đúng" bash -c 'grep -qx 8.8.8.8 "$1" && echo đúng' _ "$T/clip"
che() { printf '%s\n' "$1" | "${P[@]}" che; }
kt "che IPv4 trong lỗi" 0 "from location: <IP> [code: 9109]" che "from location: 8.8.8.8 [code: 9109]"
kt "che IPv4 cuối câu" 0 "từ <IP>." che "từ 8.8.8.8."
kt "che IPv6, giữ giờ" 0 "12:34:56 [<IP>]" che "12:34:56 [2606:4700:1:2::9]"
kt "che IPv6 có dấu hai chấm sau" 0 "ip <IP>: hỏng" che "ip 2606:4700:1:2::9: hỏng"
kt "chữ thường giữ nguyên" 0 "std::move 14.3.0" che "std::move 14.3.0"
kt "sai cách dùng" 2 "theo-doi-ip.py" "${P[@]}" la
echo "đạt $dat, trượt $truot"
[[ $truot == 0 ]]
