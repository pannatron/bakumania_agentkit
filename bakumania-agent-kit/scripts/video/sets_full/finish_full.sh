#!/bin/bash
# usage: finish_full.sh <abs dir> <out name>   (no punch FX)
set -e
cd "$1"
python3 -c "
import json
segs=json.load(open('plan.json'))
open('all_fx.txt','w').write(''.join(f\"file '{s['id']}_fin.mp4'\n\" for s in segs))"
ffmpeg -v error -y -f concat -safe 0 -i all_fx.txt -c copy video.mp4
python3 ~/work/haos/mix_haos.py "$PWD" | tail -1
F="$HOME/mnt/Downloads/Bakumania footage/$2"
ffmpeg -v error -y -i video.mp4 -i mix_vo.m4a -filter_complex "[1:a]apad[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$F"
echo "$2 $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F")"
