#!/usr/bin/env bash
GH_TOKEN=$(gh auth token --user tsumind-dev); export GH_TOKEN
for x in "$@"; do r=${x%#*}; n=${x#*#}
  st=$(gh pr view $n -R $r --json state,mergeable -q '.state+" "+.mergeable')
  c=$(gh pr checks $n -R $r 2>/dev/null | awk -F'\t' '{print $2}' | sort | uniq -c | tr '\n' ' ')
  f=$(gh pr checks $n -R $r 2>/dev/null | awk -F'\t' '$2=="fail"{print $1}' | tr '\n' ';')
  echo "$r#$n | $st | $c| FAIL: $f"
done
