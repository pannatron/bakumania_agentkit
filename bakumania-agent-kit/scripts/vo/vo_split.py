# usage: vo_split.py <maxchars> keys...  — parallel TTS of sentence-split parts, concat, Scribe QC, keep if >=0.72
import os, sys, re, json, time, difflib, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor
PAR = int(os.environ.get("PAR", "2")); HOME = os.path.expanduser("~"); D = f"{HOME}/mnt/Downloads/Bakumania footage/_top10"
src = open(f"{D}/vo_qc.py").read().split("t0 = time.time()")[0].replace("timeout=120", "timeout=75").replace("timeout=60", "timeout=80")
sys.argv = [sys.argv[0]] + sys.argv[1:]; MAXC = int(sys.argv[1]); KEYS = sys.argv[2:]
exec(src)
def split(t, n):
    w = t.split(" "); parts, cur = [], ""
    target = len(t) / max(1, round(len(t) / n))
    for x in w:
        if cur and len(cur) + len(x) + 1 > target and len(parts) < round(len(t) / n) - 1: parts.append(cur); cur = x
        else: cur = (cur + " " + x).strip()
    parts.append(cur); return parts
def one(a):
    i, txt, out = a; _t = time.time()
    if os.path.exists(out) and os.path.getsize(out) > 1000: return out
    for tries in range(2):
        try: tts(txt, out, True); print("  part", i, len(txt), round(time.time() - _t, 1), flush=True); return out
        except Exception as e: err = e
    raise err
for k in KEYS:
    if os.path.exists(f"{EL}/vo_{k}.mp3"): print("exists", k); continue
    parts = split(secs[k], MAXC); n = len(log.get(k, []))
    outs = [f"{TK}/{k}_{n}_p{i}.mp3" for i in range(len(parts))]
    t0 = time.time()
    with ThreadPoolExecutor(PAR) as ex: list(ex.map(one, [(i, p, o) for i, (p, o) in enumerate(zip(parts, outs))]))
    lst = f"{TK}/{k}_{n}.txt"; open(lst, "w").write("".join(f"file '{o}'\n" for o in outs))
    out = f"{TK}/{k}_{n}.mp3"
    # trim tail/head silence of each part then join with 0.18 s gaps
    fc = "".join(f"[{i}:a]silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.18[a{i}];" for i in range(len(outs)))
    fc += "".join(f"[a{i}]" for i in range(len(outs))) + f"concat=n={len(outs)}:v=0:a=1[o]"
    cmd = ["ffmpeg", "-v", "error", "-y"] + sum([["-i", o] for o in outs], []) + ["-filter_complex", fc, "-map", "[o]", "-b:a", "128k", out]
    subprocess.run(cmd, check=True)
    with ThreadPoolExecutor(PAR) as ex: txt = " ".join(ex.map(stt, outs))
    score = difflib.SequenceMatcher(None, thai(secs[k]), thai(txt), autojunk=False).ratio()
    log.setdefault(k, []).append({"take": out, "score": round(score, 3), "lang": True, "stt": txt[:160], "parts": len(parts)})
    json.dump(log, open(f"{TK}/qc.json", "w"), ensure_ascii=False, indent=1)
    print(k, n, len(parts), "parts", round(score, 3), round(time.time() - t0), "s", flush=True)
    if score >= 0.72 or len(log[k]) >= 4:
        best = max(log[k], key=lambda x: x["score"]); os.system(f'cp "{best["take"]}" "{EL}/vo_{k}.mp3"'); print("KEEP", k, best["score"], flush=True)
