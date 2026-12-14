# usage: assemble.py <lang> <trfile> [keys]  -> el_<lang>/vo_<key>.mp3 time-fitted to the Thai chunk timings
import sys, json, os, hashlib, subprocess
sys.path.insert(0, os.path.dirname(__file__)); from common import *
lang, trf = sys.argv[1], sys.argv[2]
tr = json.load(open(trf)); keys = sys.argv[3:] or list(tr); C = json.load(open(f"{DUB}/chunks.json"))
OUT = f"{DUB}/el_{lang}"; os.makedirs(OUT, exist_ok=True)
for f in os.listdir(EL):
    if not f.startswith("vo_") and not os.path.exists(f"{OUT}/{f}"): os.symlink(f"{EL}/{f}", f"{OUT}/{f}")
MAXT = 1.22
rep = {}
import hashlib as _h
for k in keys:
    sig = _h.md5(json.dumps(tr[k]).encode()).hexdigest()[:10]; o = f"{OUT}/vo_{k}.mp3"
    if os.path.exists(o) and os.path.exists(o + ".sig") and open(o + ".sig").read() == sig: continue
    ch = C[k]["chunks"]; D = C[k]["dur"]; inp, fc, lab = [], [], []; end = 0.0; worst = 0
    for i, t in enumerate(tr[k]):
        h = hashlib.md5(t.encode()).hexdigest()[:8]; p = f"{DUB}/takes/{lang}/{k}_{i}_{h}.mp3"
        # trim leading/trailing silence
        L = dur(p); t0 = ch[i]["t0"]; t1 = ch[i]["t1"]
        st = max(t0, end + 0.06); slot = max(0.3, t1 - st) if i + 1 < len(ch) else max(0.3, t1 - st + 1.0)
        sp = 1.0
        if L * 1.0 > slot: sp = min(MAXT, L / slot)
        L2 = L / sp; end = st + L2; worst = max(worst, (L / slot))
        inp += ["-i", p]; j = len(lab)
        fc.append(f"[{j}:a]silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo={sp:.3f},adelay={int(st*1000)}|{int(st*1000)}[a{j}]"); lab.append(f"[a{j}]")
    fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0[o]")
    o = f"{OUT}/vo_{k}.mp3"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", "[o]", "-ac", "1", "-b:a", "160k", o], capture_output=True, text=True)
    open(o + ".sig", "w").write(sig)
    rep[k] = (round(D, 1), round(dur(o), 1), round(worst, 2))
    print(k, "thai", round(D, 1), "dub", round(dur(o), 1), "worst ratio", round(worst, 2), r.stderr[-200:], flush=True)
