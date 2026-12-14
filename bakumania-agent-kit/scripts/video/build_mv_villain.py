#!/usr/bin/env python3
# Vertical 9:16 of the villains TOP 8: short (<3 min, vls_* VO) or full (vl_* VO).  usage: build_mv_villain.py [full]
import json, os, subprocess, sys
HOME = os.path.expanduser("~")
src = open(f"{HOME}/work/villain/build_villain.py").read().split("cmds, segs = [], []")[0]
g = {"__name__": "mv"}; exec(src, g)
CH, vsrc, dims, big_photo, EL, LG, COL = g["CH"], g["vsrc"], g["dims"], g["big_photo"], g["EL"], g["LG"], g["COL"]
A, T, MK, RANK, RANK_T, SEASON, CH2, MUT_T, MH = g["A"], g["T"], g["MK"], g["RANK"], g["RANK_T"], g["SEASON"], g["CH2"], g["MUT_T"], g["MH"]
FULL = len(sys.argv) > 1 and sys.argv[1] == "full"
WB = f"{HOME}/work/villain/build"; W = f"{HOME}/work/villain/vert" + ("_full" if FULL else ""); os.makedirs(W, exist_ok=True)
FPS = 30; PY = 235
def adur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
chmap = {c["id"]: c for c in CH}
def first(cid, k): return next(s for s in chmap[cid]["shots"] if s[0] == k)
grid = lambda name, cap: ("G", f"{WB}/png/grid_{name}.png", cap)
VSH = {
 "c8": [first("c8", "A"), A("ss2", 7, 769.0), first("c8", "T")],
 "c7": [A("ss1", 50, 897), first("c7", "T"), grid("ng_tr", "นากะสีใส · ยังยืนยันไม่ได้")],
 "c6": [first("c6", "A"), T(f"{g['LU']}/06 - Subterra.jpg", "วูแฟรงธาตุดิน ยุโรป · 8/10 ≈ ฿2,800")],
 "c5": [first("c5", "A"), A("ss3", 12, 406), first("c5", "T"), T(f"{g['PD']}/07 - Trans Darkus.jpg", "แฟนทอมดารัคใส · 10/10")],
 "c4": [A("ss1", 37, 1238), first("c4", "T"), A("ss1", 39, 93)],
 "c3": [first("c3", "A"), A("ss4", 15, 981), first("c3", "T")],
 "c2": [first("c2", "A"), A("ss4", 5, 1188), first("c2", "T")],
 "c1": [first("c1", "A"), A("ss2", 40, 168.5), T(f"{MK}/08 - Lotto Trans.jpg", "MK2 ใส · รุ่นลิมิตเฉพาะอีเวนท์ · จำนวนจำกัด · ≈ ฿25,000–30,000"), T(f"{MH}/06 - Darkus Diecast.jpg", "มิวแทนท์เฮลิออสธาตุมืด · 9/10 · หลักแสน!")],
}
HDR = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Name,Kanit,104,&H00FFFFFF,&H000000FF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,8,5,8,0,0,0,1
Style: En,Kanit,44,&H0000E5FF,&H000000FF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,5,3,8,0,0,0,1
Style: Chip,Kanit,36,&H00151515,&H000000FF,&H0000E5FF,&H00000000,-1,0,0,0,100,100,1,0,3,10,0,8,0,0,0,1
Style: Price,Kanit,56,&H00FFFFFF,&H000000FF,&H002828D8,&H00000000,-1,0,0,0,100,100,0,0,3,14,0,8,0,0,0,1
Style: DB,Kanit,34,&H0000E5FF,&H000000FF,&H00301818,&H00000000,-1,0,0,0,100,100,0,0,3,9,0,8,0,0,0,1
Style: Cap,Kanit,40,&H00FFFFFF,&H000000FF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,5,3,8,0,0,0,1
Style: Ref,Kanit,44,&H00FFFFFF,&H000000FF,&H0040B028,&H00000000,-1,0,0,0,100,100,0,0,3,11,0,8,0,0,0,1
Style: Big,Kanit,190,&H0000E5FF,&H000000FF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,12,7,5,0,0,0,1
Style: Title,Kanit,92,&H00FFFFFF,&H000000FF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,8,5,5,0,0,0,1
Style: Red,Kanit,120,&H002828E8,&H000000FF,&H00FFFFFF,&H96000000,-1,0,0,0,100,100,0,0,1,9,5,5,0,0,0,1
Style: Small,Kanit,34,&H00DDDDDD,&H000000FF,&H00101010,&H96000000,0,0,0,0,100,100,0,0,1,4,2,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def ts(t): t = max(0, t); return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
def ev(a, b, st, tx, layer=1): return f"Dialogue: {layer},{ts(a)},{ts(b)},{st},,0,0,0,,{tx}\n"
POP = r"\fscx108\fscy108\t(0,220,\fscx100\fscy100)"
cmds, segs = [], []

def anime(out, s, i, t, n, k, full=False):
    p = vsrc(s, i); sw, sh = dims(p); d = n / FPS; pre = ""
    if s == "ss1" and sw < 600: pre = f"delogo=x={sw-76}:y={min(296, sh-52)}:w=46:h=50,"
    if s == "ss2" and sw == 640: pre = "delogo=x=20:y=20:w=148:h=40,"
    if s in ("ss3", "ss4"): pre = "crop=iw-110:trunc(ih*0.86/2)*2:0:0,"
    px = f"52*t/{d:.3f}" if k % 2 == 0 else f"52-52*t/{d:.3f}"
    if full:
        fc = f"[0:v]{pre}fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=22:2,eq=brightness=-0.42:saturation=1.3,setsar=1[v]"
    else:
        fc = (f"[0:v]{pre}fps={FPS},split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.30:saturation=1.3[bg];"
              f"[b]scale=1120:840:force_original_aspect_ratio=increase:flags=lanczos,crop=1120:840,crop=1068:801:x='{px}':y=20,"
              f"unsharp=5:5:0.6,pad=1080:813:6:6:color=0xFFE500[fg];[bg][fg]overlay=0:{PY},setsar=1[v]")
    cmds.append((out, f'ffmpeg -y -v error -ss {t} -i "{p}" -filter_complex "{fc}" -map "[v]" -frames:v {n} -an -r {FPS} '
                      f'-c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p "{out}.tmp.mp4" && mv "{out}.tmp.mp4" "{out}"'))
def still(out, ph, n, gridded):
    zz = 0.03 if gridded else 0.07
    fc = (f"[0:v]fps={FPS},split[a][b];[a]scale=2560:1920,crop=1080:1920,boxblur=26:2,eq=brightness=-0.38:saturation=1.25[bg];"
          f"[b]scale=1068:801:force_original_aspect_ratio=decrease,crop='min(iw,1068)':'min(ih,801)',pad=1068:801:(ow-iw)/2:(oh-ih)/2:color=0x141220,"
          f"zoompan=z='1+{zz}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1068x801:fps={FPS},"
          f"pad=1080:813:6:6:color=0xFFE500[fg];[bg][fg]overlay=0:{PY},setsar=1[v]")
    cmds.append((out, f'ffmpeg -y -v error -loop 1 -framerate {FPS} -t {n/FPS + 0.2:.2f} -i "{ph}" -filter_complex "{fc}" -map "[v]" -frames:v {n} -an -r {FPS} '
                      f'-c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p "{out}.tmp.mp4" && mv "{out}.tmp.mp4" "{out}"'))
def weight(s):
    if s[0] == "A": return s[4] if len(s) > 4 else 1.0
    return s[3] if len(s) > 3 else (1.35 if s[0] == "G" else 1.15)

def seg(sid, shots, D, ass, overlays=(), full=False):
    ft = round(D * FPS); wts = [weight(s) for s in shots]; acc = 0; spans = []; t = 0.0
    for i, s in enumerate(shots):
        n = ft - acc if i == len(shots) - 1 else round(wts[i] / sum(wts) * ft); acc += n
        out = f"{W}/{sid}_s{i:02d}.mp4"
        if s[0] == "A": anime(out, s[1], s[2], s[3], n, i, full)
        elif s[0] == "G": still(out, s[1], n, True)
        else: still(out, big_photo(s[1]), n, False)
        spans.append((t, t + n / FPS, s)); t += n / FPS
    open(f"{W}/{sid}_list.txt", "w").write("".join(f"file '{sid}_s{i:02d}.mp4'\n" for i in range(len(shots))))
    raw = f"{W}/{sid}_raw.mp4"
    cmds.append((raw, f'cd "{W}" && ffmpeg -y -v error -f concat -safe 0 -i {sid}_list.txt -c copy "{raw}"'))
    open(f"{W}/{sid}.ass", "w").write(ass)
    inputs = f'-i "{raw}" -loop 1 -i "{LG}/logo_badge_s.png"'; fg = "[0][1]overlay=440:22:shortest=1[v0]"; last = "v0"
    for j, (png, x, y, a, b) in enumerate(overlays):
        inputs += f' -loop 1 -i "{png}"'
        fg += f";[{2+j}]format=rgba,fade=in:st={a:.2f}:d=0.25:alpha=1[o{j}];[{last}][o{j}]overlay={x}:{y}:enable='gte(t,{a:.2f})':shortest=1[w{j}]"; last = f"w{j}"
    fg += f";[{last}]ass={W}/{sid}.ass:fontsdir={HOME}/.fonts[vo]"
    fin = f"{W}/{sid}_fin.mp4"
    cmds.append((fin, f'ffmpeg -y -v error {inputs} -filter_complex "{fg}" -map "[vo]" -t {D} -r {FPS} '
                      f'-c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p "{fin}.tmp.mp4" && mv "{fin}.tmp.mp4" "{fin}"'))
    return spans

UNRP = ("G", f"{WB}/png/unreleased.png", "")
LOT = T(f"{MK}/08 - Lotto Trans.jpg", "")
# ---------- hook
if FULL:
    HK = "vx_intro"; v = adur(f"{EL}/vo_{HK}.mp3"); D = round(0.3 + v + 1.5, 2)
    ID = list(g["INTRO_D"]); ID[0] -= 0.7; rest = (D - sum(ID)) / 3
    shots = [s_[:4] + (w,) if s_[0] == "A" else s_[:3] + (w,) for s_, w in zip(g["_IS"], ID + [rest] * 3)]
    b = [0.0]
    for s in shots: b.append(b[-1] + weight(s))
    PUNCH = round(b[11] + 0.05, 2)
    ass = HDR + ev(0.15, b[2] - 0.1, "Title", "{\\pos(540,1380)" + POP + "}ตัวร้ายบาคุกัน\\Nทุกภาค!")
    for (a0, a1, lab) in [(b[2], b[6], 1), (b[6], b[12], 2), (b[12], b[14], 3), (b[14], b[16], 4)]:
        ass += ev(a0, a1, "Chip", "{\\pos(540,1076)\\fad(120,0)} " + SEASON[lab] + " ", 2)
    for k, (nm, ref) in {2: ("นากา", None), 4: ("มาสเคอเรด", None), 5: ("= อลิซ", "กลับใจ ✓"), 6: ("สเปกตร้า", None), 7: ("กัส", None), 8: ("สเปกตร้า & กัส", "กลับใจ ✓"),
                         9: ("เซโนเฮลด์", None), 10: ("เจ้าชายไฮดรอน", None), 12: ("บาโรเดียส", None), 13: ("คาซาริน่า", None), 14: ("แม็กเมล", None), 15: ("อนูเบียส", "หันหลังให้แม็กเมล")}.items():
        e = b[k + 2] if k == 2 else b[k + 1]
        ass += ev(b[k] + 0.08, e - 0.05, "Name", "{\\pos(540,1150)\\fad(100,80)" + POP + "}" + nm)
        if ref: ass += ev(b[k] + 0.3, e - 0.05, "Ref", "{\\pos(540,1300)\\fad(150,100)} " + ref + " ")
    ass += ev(b[11] + 0.05, b[12], "Red", "{\\pos(540,1250)\\frz-4" + POP + "}ไม่เคย\\Nวางขาย!!")
    ass += ev(b[16] + 0.1, D, "Big", "{\\pos(540,1240)\\frz-3" + POP + "}TOP 8")
    ass += ev(b[16] + 0.3, D, "Title", "{\\pos(540,1430)" + POP + "}บาคุกันของตัวร้าย")
    ass += ev(b[16] + 0.6, D, "Small", "{\\pos(540,1570)\\fad(200,0)}ตัวร้ายหลัก + ตัวร้ายรอง 4 ภาค · ราคา × ความหายาก")
else:
    HK = "vls_hook"; v = adur(f"{EL}/vo_{HK}.mp3"); D = round(0.3 + v + 0.8, 2)
    PUNCH = round(0.3 + 8.88, 2)
    shots = [A("ss1", 2, 963, 1.9), A("ss2", 52, 264, 1.3), A("ss3", 42, 445, 1.6), LOT[:3] + (2.2,), A("ss2", 30, 150, 1.3), A("ss2", 30, 986, PUNCH - 8.3), UNRP + (D - PUNCH,)]
    ass = HDR + ev(0.3, 2.2, "Title", "{\\pos(540,1380)" + POP + "}ตัวร้ายบาคุกัน\\Nทุกภาค")
    ass += ev(2.2, 3.5, "Ref", "{\\pos(540,1300)" + POP + "} ใครกลับใจ? ")
    ass += ev(3.5, 5.1, "Title", "{\\pos(540,1380)" + POP + "}ใครร้ายจนจบ?")
    ass += ev(5.1, 7.0, "Big", "{\\pos(540,1240)\\frz-3" + POP + "}TOP 8")
    ass += ev(5.2, 7.0, "Red", "{\\pos(540,1480)" + POP + "}ของใครแพงสุด!?")
    ass += ev(7.0, PUNCH, "Title", "{\\pos(540,1380)" + POP + "}บอสภาค 2...")
    ass += ev(PUNCH, D, "Red", "{\\pos(540,1250)\\frz-4" + POP + "}ไม่เคย\\Nวางขาย!!")
seg("hook", shots, D, ass, full=False)
segs.append(dict(id="hook", dur=D, vo=[(HK, 0.3)], punch=PUNCH))

# ---------- chapters
for n, c in enumerate(CH2 if FULL else CH):
    key = c["vo"] if FULL else f"vls_{c['id']}"; v = adur(f"{EL}/vo_{key}.mp3"); D = round(0.25 + v + (1.4 if FULL else 0.6), 2)
    nm = c["name"]; fs = "" if len(nm) <= 12 else ("\\fs84" if len(nm) <= 18 else "\\fs72")
    chip = (SEASON[c["ss"]] + " · " + c["role"]) if FULL else ("อันดับ #" + f"{8 - n} · " + SEASON[c["ss"]])
    ass = HDR + ev(0.0, D, "Chip", "{\\pos(540,1076)\\fad(120,0)} " + chip + " ", 2)
    ass += ev(0.1, D, "Name", "{\\pos(540,1132)" + fs + POP + "}" + nm)
    ass += ev(0.2, D, "En", "{\\pos(540,1262)\\fad(150,0)}" + c["en"] + (" · " + c["tag"] if FULL else ""))
    ass += ev(0.35, D, "Price", "{\\pos(540,1350)\\fad(150,0)} " + ("ราคาอ้างอิง ≈ " if c["price"].startswith("฿") else "") + c["price"] + " ")
    ass += ev(0.45, D, "DB", "{\\pos(540,1450)\\fad(150,0)} " + (c["chain"] if FULL else c["db"]) + " ")
    if c.get("reform"): ass += ev(0.5, D, "Ref", "{\\pos(540,1800)\\fad(150,0)} " + ("หันหลังให้แม็กเมล ✓" if c["id"] == "m8" else "กลับใจ ✓") + " ")
    shots = c["shots"] if FULL else VSH[c["id"]]
    spans = seg(c["id"], shots, D, "", ())
    for a, b2, s in spans:
        if s[0] in ("T", "G") and s[2]:
            ass += ev(a + 0.1, b2, "Cap", "{\\pos(540,1560)\\fad(120,80)}" + s[2])
    open(f"{W}/{c['id']}.ass", "w").write(ass)
    segs.append(dict(id=c["id"], dur=D, vo=[(key, 0.25)]))

# ---------- rank
v = adur(f"{EL}/vo_vx_rank.mp3"); vo_at = 0.6; D = round(vo_at + v + 3.4, 2)
ovs = [(f"{WB}/png/rank_j{j:02d}.png", 100, 200 + j * 190, vo_at + RANK_T[j] - 0.05, D) for j in range(8)]
from PIL import Image
for k, (srcp, tt) in enumerate([(f"{WB}/png/rank_big0.png", RANK_T[6]), (f"{WB}/png/rank_big1.png", MUT_T - 1.1)]):
    im = Image.open(srcp); im = im.resize((round(im.width * 0.62), round(im.height * 0.62)), Image.LANCZOS); p = f"{W}/rbig{k}.png"; im.save(p)
    ovs.append((p, 20 + k * 530, 600, vo_at + tt + 0.6, D))
ass = HDR + ev(0.1, D, "Chip", "{\\pos(540,120)\\fad(150,0)} สรุปอันดับ · ราคา × ความหายาก ", 2)
seg("rank", [A("ss2", 40, 1190), A("ss4", 15, 981)], D, ass, ovs, full=True)
segs.append(dict(id="rank", dur=D, vo=[("vx_rank", vo_at)]))

# ---------- cta
CK = "vl_outro" if FULL else "vls_cta"; v = adur(f"{EL}/vo_{CK}.mp3"); D = round(0.3 + v + 2.0, 2)
ass = HDR + ev(0.1, D, "Title", "{\\pos(540,1250)" + POP + "}เชียร์ตัวร้าย\\Nคนไหน?")
ass += ev(0.4, D, "Red", "{\\pos(540,1480)" + POP + "}คอมเมนต์เลย!")
ass += ev(0.7, D, "Chip", "{\\pos(540,1600)\\fad(150,0)} กดติดตาม BAKU MANIA ")
ass += ev(0.8, D, "Small", "{\\pos(540,1740)\\fad(200,0)}ราคาอ้างอิงเบื้องต้นจากตลาดต่างประเทศ (bakugandb.com)\\Nในไทยอาจต่างกัน ขึ้นอยู่กับสภาพ สี และธาตุ")
if FULL:
    _o = json.load(open(f"{LG}/vo_sections.json"))[CK]; _f = _o.find("และใครสนใจซื้อ")
    TC = round(0.3 + v * _f / len(_o), 2) if _f >= 0 else round(D * 0.55, 2)
    ass = HDR + ev(0.7, D, "Chip", "{\\pos(540,1600)\\fad(150,0)} กดติดตาม BAKU MANIA ")
    ass += ev(0.1, TC, "Red", "{\\pos(540,1350)" + POP + "}คอมเมนต์เลย!")
    ass += ev(TC, D, "Title", "{\\pos(540,1080)\\fad(150,0)}สนใจซื้อ · ขาย · แลก\\Nเช็กของแท้ + ตีราคา")
    ass += ev(TC + 0.2, D, "Red", "{\\pos(540,1290)\\fad(150,0)}Facebook: Baku Mania")
    ass += ev(TC + 0.4, D, "Red", "{\\pos(540,1420)\\fad(150,0)}LINE: @bakumania")
    ass += ev(TC + 0.6, D, "Small", "{\\pos(540,1740)\\fad(200,0)}bakumania.com")
seg("cta", [A("ss1", 37, 1238), A("ss4", 26, 1128)] + ([A("ss3", 42, 455)] if FULL else []), D, ass)
segs.append(dict(id="cta", dur=D, vo=[(CK, 0.3)]))

json.dump(cmds, open(f"{W}/steps.json", "w"), ensure_ascii=False)
json.dump(segs, open(f"{W}/plan.json", "w"), ensure_ascii=False, indent=1)
print(len(cmds), "steps; total", round(sum(s["dur"] for s in segs), 1), "s; punch", PUNCH)
