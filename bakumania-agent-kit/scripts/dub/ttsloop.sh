#!/bin/bash
# ttsloop.sh <budget> <lang...> : run tts.py for each lang in parallel (v4), sub tr files
B=$1; shift
for L in "$@"; do (export TTS_MODEL=eleven_v4 TTS_LANG=$L TTS_PAR=${PAR:-3}; timeout $B python3 tts.py $L tr/_sub_$L.json 2>&1 | tail -1 | sed "s/^/$L: /") & done; wait
