#!/bin/bash
# usage: dl.sh name size url outdir
o="$4/$1"; [ -f "$o" ] && [ "$(stat -c%s "$o")" = "$2" ] && exit 0
for a in 1 2 3 4 5; do
  curl -sSL --fail --max-time 900 -o "$o.part" "$3" 2>>"$4/../dl.err" && [ "$(stat -c%s "$o.part")" = "$2" ] && mv "$o.part" "$o" && echo "ok $1" && exit 0
  sleep $((a*20))
done; echo "FAIL $1"
