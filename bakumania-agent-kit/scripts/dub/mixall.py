# usage: mixall.py <lang|th> [labels...]  mix each video; for th compare with the published mp4
import sys, os, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); from videos import V; from common import FOOT, dur
lang = sys.argv[1]; only = sys.argv[2:]
for yid, lab, d, mix, arg, ref in V:
    if only and lab not in only: continue
    cmd = ["python3", f"{os.path.dirname(__file__)}/mixdub.py", lang, mix] + ([d] if arg else [])
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=d)
    out = f"{d}/mix_{lang}.m4a"
    msg = r.stdout.strip().splitlines()[-1:] 
    if lang == "th":
        a = subprocess.run(["ffmpeg","-v","error","-i",f"{FOOT}/{ref}","-vn","-ac","1","-ar","4000","-f","s16le","-"],capture_output=True).stdout
        b = subprocess.run(["ffmpeg","-v","error","-i",out,"-ac","1","-ar","4000","-f","s16le","-"],capture_output=True).stdout
        a = np.frombuffer(a, np.int16).astype(float); b = np.frombuffer(b, np.int16).astype(float); n = min(len(a), len(b))
        msg.append(f"corr {np.corrcoef(a[:n], b[:n])[0,1]:.4f}")
    print(lab, msg, round(dur(out), 1), "ref", round(dur(f"{FOOT}/{ref}"), 1), flush=True)
