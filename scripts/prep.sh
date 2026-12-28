#!/bin/bash
S="${VLOG_WORK:-$(cd "$(dirname "$0")/.." && pwd)/work}/bm"; f="$S/raw/$1"; b="${1%.MOV}"; mkdir -p $S/wav $S/strip $S/kf
[ -s "$S/strip/$b.jpg" ] && exit 0
ffmpeg -v error -y -i "$f" -map 0:a:0 -ac 1 -ar 16000 "$S/wav/$b.wav" 2>>$S/prep.err
d=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 "$f" | tr -d ',')
n=$(python3 -c "print(max(3,min(10,int(float('$d')/5)+1)))")
in=()
for i in $(seq 0 $((n-1))); do t=$(python3 -c "print(round(float('$d')*($i+0.5)/$n,2))"); ffmpeg -v error -y -ss $t -noaccurate_seek -i "$f" -map 0:v:0 -frames:v 1 -vf "scale=-2:300" "$S/kf/$b.$i.jpg" 2>>$S/prep.err; done
ffmpeg -v error -y -i "$S/kf/$b.%d.jpg" -vf "tile=${n}x1" -frames:v 1 "$S/strip/$b.jpg" 2>>$S/prep.err
echo -e "$b\t$d\t$n" >> $S/dur.tsv
