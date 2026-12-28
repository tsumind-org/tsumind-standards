#!/usr/bin/env bash
# projects-inventory.sh - kiểm kê CHỈ ĐỌC ~/projects theo PROJECTS_LAYOUT.md / ADR-0049.
#
# Không ghi, không di chuyển, không đọc tệp bí mật: chỉ đọc siêu dữ liệu git (remote rút gọn owner/repo, nhánh,
# số tệp thay đổi), sự có mặt của tệp điều hướng agent và .tsu/project.json.
#
# Cách dùng:
#   projects-inventory.sh                      bảng TSV mọi mục (cả bố cục cũ phẳng lẫn bố cục <owner>/<repo>)
#   projects-inventory.sh --tom-tat            đếm theo loại mục + số mục sai quy ước; thoát 1 nếu còn mục sai
#   projects-inventory.sh --kiem-ten <owner>/<repo>   kiểm tên trước khi TẠO repo: thoát 0 nếu đúng quy ước, 1 nếu sai (in lý do)
#   projects-inventory.sh --tim <từ khoá>      tìm theo tên thư mục, remote, aliases trong .tsu/project.json và bản đồ máy
# Biến: TSU_PROJECTS_ROOT (mặc định ~/projects), TSU_PROJECTS_MAP (mặc định ~/.local/share/tsumind/projects-map.tsv)
set -euo pipefail

ROOT="${TSU_PROJECTS_ROOT:-$HOME/projects}"
MAP="${TSU_PROJECTS_MAP:-$HOME/.local/share/tsumind/projects-map.tsv}"
RE_OWNER='^[A-Za-z0-9]([A-Za-z0-9-]{0,37}[A-Za-z0-9])?$'
RE_REPO='^[a-z0-9]+(-[a-z0-9]+)*$'
CAM_REPO='-(v[0-9]+|pro[0-9]*|a[0-9]+|mh[0-9]+|old|new|copy|final|backup|test|tong|wt|tmp)(-|$)'
TEP_GOC="CLAUDE.md AGENTS.md README.md"

kiem_ten() {  # $1 = <owner>/<repo> sắp tạo; in lý do sai ra stdout, trả 0/1. Repo đã có thì giữ tên GitHub, không kiểm ở đây.
  local ten="$1" owner repo
  owner="${ten%%/*}"; repo="${ten#*/}"
  [[ "$owner" != "$ten" ]] || { echo "thiếu owner: dùng <owner>/<repo>"; return 1; }
  [[ "$owner" =~ $RE_OWNER ]] || { echo "owner '$owner' không phải tên tài khoản GitHub"; return 1; }
  [[ "$repo" == .github ]] && return 0
  [[ "$repo" =~ $RE_REPO ]] || { echo "'$repo' phải là chữ thường ASCII, gạch nối"; return 1; }
  (( ${#repo} >= 3 && ${#repo} <= 40 )) || { echo "'$repo' dài ${#repo} ký tự (cho phép 3-40)"; return 1; }
  [[ "$repo" =~ $CAM_REPO ]] && { echo "'$repo' chứa phiên bản/thiết bị/hậu tố trạng thái bị cấm"; return 1; }
  return 0
}

remote_ngan() {  # owner/repo, bỏ scheme, thông tin đăng nhập và .git - không bao giờ in URL thô
  local u; u=$(git -C "$1" remote get-url origin 2>/dev/null || true)
  [[ -z "$u" ]] && return 0
  u="${u%.git}"; u="${u#*://}"; u="${u#*@}"; u="${u#*[:/]}"
  printf '%s' "$u"
}

mo_ta_muc() {  # $1 đường dẫn tuyệt đối, $2 tên tương đối với ROOT
  local d="$1" rel="$2" loai rem="" nh="" thay="" ok="khong" ag="" cl="" dc="" tj="" sv="" nhap=""
  if [[ -L "$d" ]]; then loai="symlink"
  elif [[ ! -d "$d" ]]; then loai="tep"
  elif [[ -f "$d/.git" ]]; then loai="worktree"
  elif [[ -d "$d/.git" ]]; then loai="repo"
  elif find "$d" -mindepth 2 -maxdepth 3 -name .git -print -quit 2>/dev/null | grep -q .; then loai="chua-repo"
  else loai="khong-phai-du-an"; fi
  if [[ "$loai" == repo || "$loai" == worktree ]]; then
    rem=$(remote_ngan "$d"); nh=$(git -C "$d" branch --show-current 2>/dev/null || true)
    thay=$(git -C "$d" status --porcelain 2>/dev/null | wc -l | tr -d ' ')
  fi
  [[ -f "$d/AGENTS.md" ]] && ag=y; [[ -f "$d/CLAUDE.md" ]] && cl=y; [[ -d "$d/.claude" ]] && dc=y
  [[ -f "$d/.tsu/project.json" ]] && tj=y
  # ADR-0061: có AGENTS.md thì CLAUDE.md phải nhập nó, thiếu là Claude Code không nạp quy tắc của repo. Dò sơ bộ; kiểm chính xác: check-claude-md.sh.
  if [[ -n "$ag" ]]; then nhap=khong; grep -qsE '^@(\./)?AGENTS\.md[[:space:]]*$' "$d/CLAUDE.md" && nhap=y; fi
  [[ -f "$d/.standards/VERSION" ]] && sv=$(head -c 20 "$d/.standards/VERSION" | tr -d '\n')
  # Đúng chỗ = đường dẫn dưới ROOT trùng từng ký tự (kể cả hoa/thường) với owner/repo của remote.
  if [[ "$loai" == repo && -n "$rem" && "$rel" == "$rem" ]]; then ok="dung"; fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$rel" "$loai" "$ok" "$rem" "$nh" "$thay" "$ag" "$cl" "$dc" "$tj" "$sv" "$nhap"
}

kiem_ke() {
  printf 'muc\tloai\tquy_uoc\tremote\tnhanh\tso_thay_doi\tagents_md\tclaude_md\tdot_claude\ttsu_project\tstandards\tclaude_nhap_agents\n'
  local d n x
  shopt -s nullglob dotglob
  for d in "$ROOT"/*; do
    n="${d##*/}"
    # Thư mục owner = thư mục thường có ít nhất một repo ngay bên trong.
    if [[ -d "$d" && ! -L "$d" && ! -e "$d/.git" ]] && find "$d" -mindepth 2 -maxdepth 2 -name .git -print -quit | grep -q .; then
      for x in "$d"/*; do
        case "${x##*/}" in CLAUDE.md|AGENTS.md) continue ;; esac
        mo_ta_muc "$x" "$n/${x##*/}"
      done
    else
      [[ " $TEP_GOC " == *" $n "* ]] && continue
      mo_ta_muc "$d" "$n"
    fi
  done
}

case "${1:-}" in
  --kiem-ten)
    [[ -n "${2:-}" ]] || { echo "dùng: $0 --kiem-ten <owner>/<repo>" >&2; exit 2; }
    if ly_do=$(kiem_ten "$2"); then echo "ĐÚNG quy ước: $2"; exit 0; else echo "SAI quy ước: $2 - $ly_do"; exit 1; fi ;;
  --tom-tat)
    bang=$(kiem_ke)
    echo "Gốc: $ROOT"
    awk -F'\t' 'NR>1{print $2}' <<<"$bang" | sort | uniq -c | sed 's/^/  /'
    sai=$(awk -F'\t' 'NR>1 && $3!="dung"' <<<"$bang" | wc -l | tr -d ' ')
    tong=$(( $(wc -l <<<"$bang") - 1 ))
    echo "Đúng quy ước <owner>/<repo>: $(( tong - sai ))/$tong; còn sai: $sai"
    (( sai == 0 )) ;;
  --tim)
    [[ -n "${2:-}" ]] || { echo "dùng: $0 --tim <từ khoá>" >&2; exit 2; }
    tk="${2,,}"; co_ket_qua=0
    while IFS=$'\t' read -r muc loai _ rem _; do
      [[ "$muc" == muc ]] && continue
      j="$ROOT/$muc/.tsu/project.json"; al=""
      [[ -f "$j" ]] && al=$(python3 -c 'import json,sys;d=json.load(open(sys.argv[1]));print(" ".join(d.get("aliases",[])+[d.get("name",""),d.get("id","")]))' "$j" 2>/dev/null || true)
      if [[ "${muc,,} ${rem,,} ${al,,}" == *"$tk"* ]]; then printf '%s\t%s\t%s\n' "$ROOT/$muc" "$loai" "$rem"; co_ket_qua=1; fi
    done < <(kiem_ke)
    if [[ -f "$MAP" ]]; then
      grep -v '^#' "$MAP" | grep -i -F -- "$2" | awk -F'\t' '{print "bản đồ máy: " $1 "  " $2 " -> " $3 "  (" $8 ")"}' && co_ket_qua=1
    fi
    (( co_ket_qua )) || { echo "không thấy '$2'" >&2; exit 1; } ;;
  ""|--bang) kiem_ke ;;
  -h|--help) sed -n '2,13p' "$0" ;;
  *) echo "tham số lạ: $1 (xem --help)" >&2; exit 2 ;;
esac
