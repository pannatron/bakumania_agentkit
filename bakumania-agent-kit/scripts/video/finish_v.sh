#!/bin/bash
# finish one version: punch FX on the first segment, concat, mix, mux.  usage: finish_v.sh <dir> <W> <H> <out name>
set -e
cd ~/work/villain/$1
read FIRST T < <(python3 -c "import json;s=json.load(open('plan.json'));print(s[0]['id'],s[0]['punch'])")
python3 - <<P
import json
segs=json.load(open('plan.json'))
open('all_fx.txt','w').write(''.join(f"file '{s['id']}_fin{'_fx' if s['id']=='$FIRST' else ''}.mp4'\n" for s in segs))
P
python3 ~/work/shun/fx.py ${FIRST}_fin.mp4 ${FIRST}_fin_fx.mp4 $T $2 $3 >/dev/null
ffmpeg -v error -y -f concat -safe 0 -i all_fx.txt -c copy video.mp4
python3 ~/work/villain/mix_villain.py "$PWD" | tail -1
F="$HOME/mnt/Downloads/Bakumania footage/$4"
ffmpeg -v error -y -i video.mp4 -i mix_vo.m4a -filter_complex "[1:a]apad[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$F"
echo "$4 $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F")"
