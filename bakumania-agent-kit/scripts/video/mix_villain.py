#!/usr/bin/env python3
# Voice-over + music blocks (ducked under VO) + punchline SFX.  usage: mix_villain.py <build dir>
import json, os, subprocess, sys
HOME = os.path.expanduser("~")
W = sys.argv[1]
EL = f"{HOME}/mnt/Downloads/Bakumania footage/_top10/el"
SND = f"{HOME}/mnt/Downloads/bakumania-sounds"
segs = json.load(open(f"{W}/plan.json"))
start = {}; t = 0.0
for s in segs:
    start[s["id"]] = t; t += s["dur"]
TOTAL = t
ids = [s["id"] for s in segs]
first = ids[0]; chs = [i for i in ids if i[0] in "cm" and i[1:2].isdigit()]
groups = [chs[0:2], chs[2:6], chs[6:8], chs[8:]] if len(chs) == 10 else [chs[0:2], chs[2:5], chs[5:7], chs[7:]] if len(chs) == 9 else [chs[0:3], chs[3:5], chs[5:7], chs[7:]]
blocks = [("OPHOOK", 0.0, [first]), ("mysteryD", 1.0, groups[0]), ("duelB", 0.7, groups[1]), ("battleE", 0.5, groups[2]), ("climaxC", 1.2, groups[3])]
rest = [i for i in ids if i not in [first] + chs]
if "rank" in rest: blocks.append(("battleA", 0.8, ["rank"]))
blocks.append(("OPINTRO", 0.0, [rest[-1]]))
inputs, fc, mix = [], [], []
NIN = [0]
def add_input(p, loop=False):
    inputs.extend((["-stream_loop", "-1"] if loop else []) + ["-i", p]); NIN[0] += 1; return NIN[0] - 1
XF = 0.8
dur = {s["id"]: s["dur"] for s in segs}
for bi, (name, off, bid) in enumerate(blocks):
    b0 = start[bid[0]]; b1 = start[bid[-1]] + dur[bid[-1]]
    a = max(0.0, b0 - (XF if bi else 0)); L = b1 - a + (XF if bi < len(blocks) - 1 else 0)
    k = add_input({"OPHOOK": f"{SND}/bakugan-nv-op-hook.mp3", "OPINTRO": f"{SND}/bakugan-nv-op-intro.mp3"}.get(name, f"{EL}/music_{name}.mp3"), loop=True)
    fo = "afade=t=out:st=%.2f:d=%.2f" % (max(0, L - (XF if bi < len(blocks)-1 else 2.5)), XF if bi < len(blocks)-1 else 2.5)
    fc.append(f"[{k}:a]aresample=44100,aformat=channel_layouts=stereo,atrim={off}:{off+L},asetpts=PTS-STARTPTS,"
              f"afade=t=in:d={XF if bi else 0.3},{fo},adelay={int(a*1000)}|{int(a*1000)},volume=0.5[m{bi}]")
    mix.append(f"[m{bi}]")
fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0[mus]")
vo = []
for s in segs:
    for key, at in s["vo"]:
        k = add_input(f"{EL}/vo_{key}.mp3"); d = int((start[s["id"]] + at) * 1000)
        fc.append(f"[{k}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={d}|{d},volume=1.15[v{k}]"); vo.append(f"[v{k}]")
fc.append("".join(vo) + f"amix=inputs={len(vo)}:normalize=0,asplit=2[vo][vsc]")
P = segs[0]["punch"]
fc.append(f"[mus]volume='if(between(t,{P-0.35},{P+1.2}),0.1,1)':eval=frame[mus2]")
fc.append("[mus2][vsc]sidechaincompress=threshold=0.06:ratio=3:attack=40:release=500:makeup=1[duck]")
sfx = []
for p, at, vol in [(f"{EL}/sfx_scratch.mp3", P - 0.4, 1.1), (f"{EL}/sfx_bonk.mp3", P + 0.05, 1.0)]:
    k = add_input(p); d = int(at * 1000)
    fc.append(f"[{k}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={d}|{d},volume={vol}[s{k}]"); sfx.append(f"[s{k}]")
fc.append("[duck][vo]" + "".join(sfx) + f"amix=inputs={2+len(sfx)}:normalize=0:duration=longest,atrim=0:{TOTAL},alimiter=limit=0.95[a]")
cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + ["-filter_complex", ";".join(fc), "-map", "[a]", "-c:a", "aac", "-b:a", "192k", f"{W}/mix_vo.m4a"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("mix rc", r.returncode, r.stderr[-600:], "total", round(TOTAL, 2))
