#!/usr/bin/env python3
# Full-length vertical 9:16 of a "Bakugan sets" video, reusing the 16:9 builder's data.  usage: build_mv_setsfull.py <sets|sets2|sets3|sets4>
import json, os, subprocess, sys
HOME = os.path.expanduser("~"); P = sys.argv[1]
SN = {"sets": 1, "sets2": 2, "sets3": 3, "sets4": 4, "px": 1}[P]; PX = P == "px"
src = open(f"{HOME}/work/{P}/build_{P}.py").read().split("# ==== SEGMENTS")[0]
g = {"__name__": "mv"}; exec(src, g)
HCH, vsrc, dims, big_photo, EL, LG, COL, A, T, G, anchored = [g[k] for k in ["HCH", "vsrc", "dims", "big_photo", "EL", "LG", "COL", "A", "T", "G", "anchored"]]
SEASON = g["SEASON"]; RANK = g.get("RANK", []); RANK_T = g.get("RANK_T", [])
def _rel(s):
    if s and s[0] == "T" and str(s[1]).startswith("/"): return (s[0], os.path.relpath(s[1], COL)) + tuple(s[2:])
    return s
for c in HCH: c["items"] = [(a, _rel(b)) for a, b in c["items"]]
g["INTRO_ITEMS"] = [(a, _rel(b)) for a, b in g["INTRO_ITEMS"]]
WB = f"{HOME}/work/{P}/build"; W = f"{HOME}/work/{P}/vert_full"; os.makedirs(W, exist_ok=True)
SHUN = open(f"{HOME}/work/shun/build_mv_shun.py").read()
_h = SHUN[SHUN.index('HDR = """'):SHUN.index("# ---------- hook")].replace('W = f"{HOME}/work/shun/vert"', '')
FPS = 30; PY = 235
def adur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
exec(_h)
_SX = json.load(open(f"{LG}/vo_sections.json"))
PF = HCH[0]["vo"].rsplit("_", 1)[0]          # st / st2 / st3 / st4
TOT = {"sets": [("ถ้าเก็บครบทั้งห้าเซ็ต", "รวม 5 เซ็ตตรงอนิเมะ ≈ ฿42,000–96,000")],
       "sets2": [("ถ้าเก็บครบทั้งห้าเซ็ต", "รวม 5 เซ็ตตรงอนิเมะ ≈ ฿24,000–58,000")],
       "sets3": [],
       "px": [],
       "sets4": [("ถ้าเก็บครบทั้งเจ็ดเซ็ต", "รวม 7 เซ็ต ≈ ฿350,000–559,000"), ("แต่ถ้าจะเอาสีตรงอนิเมะ", "สีตรงอนิเมะครบ (รวมตัวไม่เคยวางขาย)\\N≈ ฿830,000–1,470,000")]}[P]
sname = SEASON[SN]
# ---------- intro
HK = f"{PF}_intro"; v = adur(f"{EL}/vo_{HK}.mp3"); D = round(0.3 + v + 1.5, 2)
shots = anchored(HK, D, g["INTRO_ITEMS"], 0.3)
T1, T2 = ("สกายเรส B2\\Nสีทึบ ธาตุลม", "ทำไมแพง\\Nหลักหมื่น?") if PX else ("เซ็ตบาคุกันน่าเก็บ\\Nภาค " + str(SN), "เก็บครบ\\Nต้องใช้กี่บาท?")
ass = HDR + ev(0.2, D * 0.5, "Title", "{\\pos(540,1330)" + POP + "}" + T1)
ass += ev(D * 0.5, D, "Title", "{\\pos(540,1330)" + POP + "}" + T2)
ass += ev(0.4, D, "Small", "{\\pos(540,1740)\\fad(200,0)}" + sname)
seg("hook", shots, D, ass)
segs.append(dict(id="hook", dur=D, vo=[(HK, 0.3)], punch=-1))
# ---------- chapters
for n, c in enumerate(HCH, 1):
    v = adur(f"{EL}/vo_{c['vo']}.mp3"); D = round(0.25 + v + 1.4, 2)
    nm = c["name"]; fs = 112 if len(nm) <= 14 else 92 if len(nm) <= 19 else 72
    ass = HDR + ev(0.0, D, "Chip", "{\\pos(540,1076)\\fad(120,0)} " + (c["role"] if PX else "เซ็ตที่ " + f"{n}/{len(HCH)} · " + sname) + " ", 2)
    ass += ev(0.1, D, "Name", "{\\pos(540,1132)\\fs" + str(fs) + POP + "}" + nm)
    ass += ev(0.2, D, "En", "{\\pos(540,1262)\\fad(150,0)}" + c["en"] + (" · " + c["tag"] if c.get("tag") else ""))
    pr = c["price"]; ass += ev(0.35, D, "Price", "{\\pos(540,1350)\\fad(150,0)} " + (("ราคาอ้างอิง ≈ " if PX else "งบครบเซ็ต ≈ ") if pr.startswith("฿") else "") + pr + " ")
    ass += ev(0.45, D, "DB", "{\\pos(540,1450)\\fad(150,0)} " + c["chain"] + " ")
    spans = seg(c["id"], anchored(c["vo"], D, c["items"], 0.25), D, "", ())
    for a, b, s in spans:
        if s[0] in ("T", "G") and s[2]:
            ass += ev(a + 0.1, b, "Cap", "{\\pos(540,1560)\\fad(120,80)}" + s[2])
    open(f"{W}/{c['id']}.ass", "w").write(ass)
    segs.append(dict(id=c["id"], dur=D, vo=[(c["vo"], 0.25)]))
# ---------- rank
if not PX:
    from PIL import Image
    RK = f"{PF}_rank"; v = adur(f"{EL}/vo_{RK}.mp3"); vo_at = 0.6; D = round(vo_at + v + 3.6, 2)
    nR = len(RANK); step = 136 if nR > 5 else 170
    ovs = []
    for j in range(nR):
        im = Image.open(f"{WB}/png/jrank_j{j:02d}.png"); 
        if im.width > 880: im = im.resize((880, round(im.height * 880 / im.width)), Image.LANCZOS)
        p = f"{W}/rk{j}.png"; im.save(p); ovs.append((p, (1080 - im.width) // 2, 180 + (nR - 1 - j) * step, vo_at + RANK_T[j] - 0.05, D))
    yb = 180 + nR * step + 10
    if os.path.exists(f"{WB}/png/jrank_big.png") and 1640 - yb > 380:
        im = Image.open(f"{WB}/png/jrank_big.png"); sc = min(0.9, (1640 - yb) / im.height); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
        p = f"{W}/rbig.png"; im.save(p); ovs.append((p, (1080 - im.width) // 2, yb, vo_at + RANK_T[-1] + 1.0, D))
    ass = HDR + ev(0.1, D, "Chip", "{\\pos(540,110)\\fad(150,0)} สรุปอันดับ · งบเก็บเซ็ตภาค " + str(SN) + " ", 2)
    _rt = _SX[RK]
    for k, (anc, txt) in enumerate(TOT):
        t0 = vo_at + v * _rt.find(anc) / len(_rt)
        ass += ev(t0, D, "Price", "{\\pos(540," + str(1690 + k * 95) + ")\\fad(200,0)} " + txt + " ")
    ch0 = HCH[0]["items"]; bg = [s for _, s in ch0 if s[0] == "A"][:3] or [A(f"ss{SN}", 1, 600)]
    seg("rank", bg, D, ass, ovs, full=True)
    segs.append(dict(id="rank", dur=D, vo=[(RK, vo_at)]))
# ---------- outro + contact
CK = f"{PF}_outro"; v = adur(f"{EL}/vo_{CK}.mp3"); D = round(0.3 + v + 2.6, 2)
_f = _SX[CK].find("และใครสนใจซื้อ"); TC = 0.3 + v * _f / len(_SX[CK]) if _f >= 0 else round(D * 0.55, 2)
ass = HDR + ev(0.1, TC, "Title", "{\\pos(540,1250)" + POP + "}" + ("ใครมีตัวนี้บ้าง?" if PX else "เก็บเซ็ตไหน\\Nครบแล้ว?"))
ass += ev(0.4, TC, "Red", "{\\pos(540,1480)" + POP + "}คอมเมนต์เลย!")
ass += ev(TC, D, "Title", "{\\pos(540,1200)\\fad(150,0)}สนใจซื้อ · ขาย · แลก\\Nเช็กของแท้ + ตีราคา")
ass += ev(TC + 0.2, D, "Red", "{\\pos(540,1400)\\fs96\\fad(150,0)}Facebook: Baku Mania")
ass += ev(TC + 0.4, D, "Red", "{\\pos(540,1520)\\fs96\\fad(150,0)}LINE: @bakumania")
ass += ev(0.6, D, "Chip", "{\\pos(540,1630)\\fad(150,0)} กดติดตาม BAKU MANIA ")
ass += ev(0.4, D, "Small", "{\\pos(540,1760)\\fad(200,0)}ช่วงราคาอ้างอิงคร่าวๆ · ภาพของเล่น: BakuganDB (Bakucolle/Yukimo)")
bgo = [s for _, s in HCH[-1]["items"] if s[0] == "A"][:2] or [s for _, s in HCH[0]["items"] if s[0] == "A"][:2]
seg("cta", bgo, D, ass)
segs.append(dict(id="cta", dur=D, vo=[(CK, 0.3)]))
json.dump(cmds, open(f"{W}/steps.json", "w"), ensure_ascii=False)
json.dump(segs, open(f"{W}/plan.json", "w"), ensure_ascii=False, indent=1)
print(len(cmds), "steps; total", round(sum(s["dur"] for s in segs), 1), "s")
