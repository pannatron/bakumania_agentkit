# usage: export.py <lang>: full-quality mp3 per video in Downloads + upload-size (<3.7MB) copy in ~/work/dub/up/<lang>
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__)); from videos import V; from common import FOOT, dur
lang = sys.argv[1]; only = sys.argv[2:]; NAME = {"en": "EN_อังกฤษ", "ja": "JA_ญี่ปุ่น", "es": "ES_สเปน", "vi": "VI_เวียดนาม", "id": "ID_อินโดนีเซีย"}[lang]
OUT = os.path.expanduser(f"~/mnt/Downloads/BAKU MANIA - เสียงพากย์หลายภาษา/{NAME}"); os.makedirs(OUT, exist_ok=True)
UP = os.path.expanduser("~/mnt/Downloads/BAKU MANIA - เสียงพากย์หลายภาษา/_สำหรับอัปโหลด")
for yid, lab, d, mix, arg, ref in V:
    if only and lab not in only: continue
    D = dur(f"{FOOT}/{ref}"); src = f"{d}/mix_{lang}.m4a"
    full = f"{OUT}/{lab}_{lang.upper()}.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", f"apad=whole_dur={D}", "-c:a", "libmp3lame", "-b:a", "320k", full], check=True)
    br = 192; ac = []
    up = f"{UP}/{yid}_{lang}.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", f"apad=whole_dur={D}"] + ac + ["-c:a", "libmp3lame", "-b:a", f"{br}k", up], check=True)
    print(lab, yid, round(D, 2), "full", round(dur(full), 2), "up", br, "kbps", os.path.getsize(up), flush=True)
