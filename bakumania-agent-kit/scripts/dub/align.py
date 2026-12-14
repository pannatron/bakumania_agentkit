# Align each Thai VO section to its audio and cut it into ~4-7 s chunks at phrase (space) boundaries.
import sys, json, os, difflib
sys.path.insert(0, os.path.dirname(__file__)); from common import *
norm = lambda s: re.sub(r"[^0-9a-z฀-๿]", "", s.lower())
out = json.load(open(f"{DUB}/chunks.json")) if os.path.exists(f"{DUB}/chunks.json") else {}
for k in sys.argv[1:]:
    if k in out: continue
    mp = f"{EL}/vo_{k}.mp3"; D = dur(mp)
    cache = f"{DUB}/align/{k}.json"
    if not os.path.exists(cache): json.dump(stt_words(mp), open(cache, "w"), ensure_ascii=False)
    words = [w for w in json.load(open(cache))["words"] if w.get("type") == "word"]
    # transcript char -> time
    tc, tt = "", []
    for w in words:
        n = norm(w["text"]); L = max(1, len(n))
        for j, c in enumerate(n): tc += c; tt.append(w["start"] + (w["end"] - w["start"]) * j / L)
    phrases = S[k].split()
    sc, pidx = "", []
    for ph in phrases: pidx.append(len(sc)); sc += norm(ph)
    m = difflib.SequenceMatcher(None, sc, tc, autojunk=False)
    smap = {}
    for a, b, n in m.get_matching_blocks():
        for j in range(n): smap[a + j] = tt[b + j]
    def t_at(i):
        for j in range(i, len(sc)):
            if j in smap: return smap[j] - (0.0)
        return D
    pt = [t_at(i) for i in pidx]
    for i in range(1, len(pt)): pt[i] = max(pt[i], pt[i-1])
    chunks, cur = [], None
    for i, ph in enumerate(phrases):
        brk = cur is None or (pt[i] - cur["t0"] >= 4.0) or ph.startswith("อันดับ")
        if cur is not None and pt[i] - cur["t0"] < 1.6 and not ph.startswith("อันดับ"): brk = False
        if brk:
            cur = {"t0": round(max(0, pt[i] - 0.08), 2), "th": ph}; chunks.append(cur)
        else: cur["th"] += " " + ph
    for i, c in enumerate(chunks): c["t1"] = chunks[i+1]["t0"] if i + 1 < len(chunks) else round(D, 2)
    cov = sum(n for _, _, n in m.get_matching_blocks()) / max(1, len(sc))
    out[k] = {"dur": round(D, 2), "cov": round(cov, 3), "chunks": chunks}
    json.dump(out, open(f"{DUB}/chunks.json", "w"), ensure_ascii=False, indent=1)
    print(k, round(D, 1), "cov", round(cov, 2), "chunks", len(chunks), flush=True)
