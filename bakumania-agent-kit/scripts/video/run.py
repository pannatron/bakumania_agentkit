#!/usr/bin/env python3
# Run pending steps until the time budget runs out (each device call is time-limited).
import json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
W = os.path.expanduser(sys.argv[2] if len(sys.argv) > 2 else "~/work/villain/build")
budget = float(sys.argv[1]) if len(sys.argv) > 1 else 150
t0 = time.time()
steps = json.load(open(f"{W}/steps.json"))
pending = [(o, c) for o, c in steps if not os.path.exists(o)]

def run(oc):
    o, c = oc
    if "_fin" in o and "fade=" not in c: c = c.replace("-loop 1 -i", "-i").replace(":shortest=1", "")  # fastpng
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    return o, r.returncode, r.stderr[-400:]

done = 0
# shots can run in parallel; raw/fin depend on earlier steps, so run in order with a small pool for shots only
i = 0
while i < len(pending) and time.time() - t0 < budget:
    batch = []
    while i < len(pending) and len(batch) < 4 and "_s" in os.path.basename(pending[i][0]):
        batch.append(pending[i]); i += 1
    if not batch:
        batch = [pending[i]]; i += 1
    with ThreadPoolExecutor(4) as ex:
        for o, rc, err in ex.map(run, batch):
            done += 1
            if rc: print("FAIL", o, err); sys.exit(1)
left = len([1 for o, c in steps if not os.path.exists(o)])
print(f"done {done}, left {left}, {time.time()-t0:.0f}s")
