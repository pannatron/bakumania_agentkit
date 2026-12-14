# keep only steps whose output belongs to a segment without _fin.mp4.  usage: prune.py <vert_full dir>
import json, os, sys, re
d = sys.argv[1]; st = json.load(open(f"{d}/steps.json"))
if not os.path.exists(f"{d}/steps_all.json"): json.dump(st, open(f"{d}/steps_all.json", "w"), ensure_ascii=False)
st = json.load(open(f"{d}/steps_all.json"))
segs = [s["id"] for s in json.load(open(f"{d}/plan.json"))]
need = {s for s in segs if not os.path.exists(f"{d}/{s}_fin.mp4")}
def seg_of(p):
    b = os.path.basename(p)
    for s in sorted(segs, key=len, reverse=True):
        if b.startswith(s + "_"): return s
    return None
keep = [x for x in st if seg_of(x[0]) in need or seg_of(x[0]) is None and not os.path.exists(x[0])]
json.dump(keep, open(f"{d}/steps.json", "w"), ensure_ascii=False); print(d, sorted(need), len(keep), "/", len(st))
