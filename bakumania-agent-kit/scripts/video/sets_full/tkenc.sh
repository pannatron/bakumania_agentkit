#!/bin/bash
# lighter TikTok copy: 1080x1920, ~1.1 Mbps video, original AAC audio. usage: tkenc.sh <in> <out> [start_chunk]
set -e
IN="$1"; OUT="$2"; T=$(mktemp -d ~/work/tkenc.XXXX 2>/dev/null || echo ~/work/tkenc_tmp); mkdir -p "$T"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN"); N=$(python3 -c "import math;print(math.ceil($D/90))")
echo "$T $N"
