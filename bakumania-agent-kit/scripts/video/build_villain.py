#!/usr/bin/env python3
# Landscape "Villains TOP 8": partner Bakugan of each season's main/secondary villain, ranked by price x rarity.
import json, os, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HOME = os.path.expanduser("~")
DL = f"{HOME}/mnt/Downloads"
VR = f"{DL}/youtube_2026-11-30/videos"
COL = f"{DL}/Bakugan Collection"
EL = f"{DL}/Bakumania footage/_top10/el"; LG = f"{DL}/Bakumania footage/_top10"
W = f"{HOME}/work/villain/build"; os.makedirs(f"{W}/png", exist_ok=True)
FPS = 30; FB = f"{HOME}/.fonts/Kanit-Bold.ttf"
F = lambda s: ImageFont.truetype(FB, s)

def adur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
def vsrc(s, i):
    return f"{VR}/{s}/" + [f for f in os.listdir(f"{VR}/{s}") if f.startswith(f"{i:02d}_")][0]
_dims = {}
def dims(p):
    if p not in _dims:
        o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.split(",")
        _dims[p] = (int(o[0]), int(o[1]))
    return _dims[p]

BB, NV, GI, MS = "01 - Battle Brawlers/01 - Bakugan", "02 - New Vestroia/01 - Bakugan", "03 - Gundalian Invaders/01 - Bakugan", "04 - Mechtanium Surge/01 - Bakugan"
UNR = "02 - New Vestroia/04 - Unreleased"
A = lambda s, i, t, *w: ("A", s, i, t, *w)
T = lambda path, cap, *w: ("T", path, cap, *w)

def grid_png(name, title, items, cols):
    out = f"{W}/png/grid_{name}.png"
    Wd, Ht, top, pad, lab = 1240, 930, 78, 14, 38
    rows = math.ceil(len(items) / cols)
    w = min((Wd - pad * (cols + 1)) / cols, ((Ht - top - pad * (rows + 1)) / rows - lab) / 0.75); w = int(w); h = int(w * 0.75)
    im = Image.new("RGB", (Wd, Ht), (20, 18, 32)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, Wd, top - 8), fill=(255, 229, 0)); d.text((Wd // 2, (top - 8) // 2), title, font=F(40), fill=(20, 20, 20), anchor="mm")
    gx = (Wd - (cols * w + (cols - 1) * pad)) // 2
    gy = top + pad + max(0, (Ht - top - pad - rows * (h + lab + pad)) // 2)
    for k, (rel, label) in enumerate(items):
        r, c = divmod(k, cols)
        x = gx + c * (w + pad); y = gy + r * (h + lab + pad)
        if r == rows - 1 and len(items) % cols: x += (cols - len(items) % cols) * (w + pad) // 2
        ph = Image.open(f"{COL}/{rel}").convert("RGB").resize((w, h), Image.LANCZOS)
        im.paste(ph, (x, y)); d.rectangle((x, y + h, x + w, y + h + lab), fill=(12, 10, 22))
        d.text((x + w // 2, y + h + lab // 2), label, font=F(26 if len(label) < 22 else 22), fill=(255, 255, 255), anchor="mm")
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2)); im.save(out)
    return out
G = lambda png, cap, *w: ("G", png, cap, *w)
def GR(name, title, base, pairs, cols, cap, w=1.4):
    return G(grid_png(name, title, [(f"{base}/{f}.jpg", l) for f, l in pairs], cols), cap, w)

def unreleased_png():
    out = f"{W}/png/unreleased.png"; Wd, Ht, top = 1240, 930, 78
    im = Image.new("RGB", (Wd, Ht), (20, 18, 32)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, Wd, top - 8), fill=(255, 229, 0)); d.text((Wd // 2, (top - 8) // 2), "บาคุกันของบอสภาค 2 · มีแค่ต้นแบบ", font=F(40), fill=(20, 20, 20), anchor="mm")
    for k, (f, lab) in enumerate([("01 - Farbros", "ฟาร์บรอส · เซโนเฮลด์"), ("05 - Dryoid", "ดรายออยด์ · ไฮดรอน")]):
        x = 24 + k * 608; y = top + 40; cw = 584; ch = 584
        ph = Image.open(f"{COL}/{UNR}/{f}.jpg").convert("RGB"); sc_ = min(cw / ph.width, ch / ph.height); ph = ph.resize((int(ph.width * sc_), int(ph.height * sc_)), Image.LANCZOS)
        im.paste(ph, (x + (cw - ph.width) // 2, y + (ch - ph.height) // 2))
        d.rectangle((x, y + ch + 10, x + cw, y + ch + 70), fill=(12, 10, 22)); d.text((x + cw // 2, y + ch + 40), lab, font=F(38), fill=(255, 255, 255), anchor="mm")
    st = Image.new("RGBA", (900, 200), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((6, 6, 894, 194), 26, outline=(232, 40, 40, 255), width=14)
    sd.text((450, 100), "ไม่เคยวางขาย", font=F(116), fill=(232, 40, 40, 255), anchor="mm")
    st = st.rotate(-9, expand=True, resample=Image.BICUBIC)
    im = im.convert("RGBA"); im.alpha_composite(st, ((Wd - st.width) // 2, (Ht - st.height) // 2 + 10))
    im.convert("RGB").save(out); return out

def silent_png():
    out = f"{W}/png/silent_naga.png"; Wd, Ht, top = 1240, 930, 78
    im = Image.new("RGB", (Wd, Ht), (20, 18, 32)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, Wd, top - 8), fill=(255, 229, 0)); d.text((Wd // 2, (top - 8) // 2), "Silent Naga (ไซเลนต์นากา) · ร่างบอสในอนิเมะ", font=F(40), fill=(20, 20, 20), anchor="mm")
    for k, t in enumerate((900, 960)):
        p = f"{W}/png/sn_{t}.png"
        if not os.path.exists(p): subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", vsrc("ss1", 50), "-frames:v", "1", p])
        ph = Image.open(p).convert("RGB"); sc_ = 600 / ph.width; ph = ph.resize((600, int(ph.height * sc_)), Image.LANCZOS)
        im.paste(ph, (14 + k * 612, top + 30))
    d.rectangle((14, 600, Wd - 14, 680), fill=(12, 10, 22)); d.text((Wd // 2, 640), "ร่างลูกบอลโผล่ในอนิเมะ · แต่ไม่เคยผลิตเป็นของเล่น", font=F(36), fill=(255, 255, 255), anchor="mm")
    st = Image.new("RGBA", (1000, 190), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((6, 6, 994, 184), 26, fill=(232, 40, 40, 235), outline=(255, 255, 255, 255), width=10)
    sd.text((500, 95), "มีแต่งานรีคาสต์ / คัสตอม", font=F(78), fill=(255, 255, 255, 255), anchor="mm")
    st = st.rotate(-4, expand=True, resample=Image.BICUBIC)
    im = im.convert("RGBA"); im.alpha_composite(st, ((Wd - st.width) // 2, 700)); im.convert("RGB").save(out); return out

RC = f"{DL}/Bakumania footage/_villain/recast"
def recast_png():
    out = f"{W}/png/grid_recast.png"; Wd, Ht, top, pad, lab = 1240, 930, 78, 14, 44
    im = Image.new("RGB", (Wd, Ht), (20, 18, 32)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, Wd, top - 8), fill=(255, 229, 0)); d.text((Wd // 2, (top - 8) // 2), "ไซเลนต์นากา · งานรีคาสต์ / คัสตอม (ไม่ใช่ของทางการ)", font=F(38), fill=(20, 20, 20), anchor="mm")
    items = [("naga_8cd4daac", "ร่างเปิด · สีตรงอนิเมะ"), ("naga_4c851249", "ร่างลูกบอล"), ("naga_75447b7b", "อีกเจ้าหนึ่ง · ลายคล้ายกัน"), ("naga_1e06f6aa", "เทียบขนาดกับบาคุกันตัวอื่น")]
    cw = (Wd - 3 * pad) // 2; ch = (Ht - top - 3 * pad) // 2 - lab
    for k, (f, l) in enumerate(items):
        r, c = divmod(k, 2); x = pad + c * (cw + pad); y = top + pad + r * (ch + lab + pad)
        d.rectangle((x, y, x + cw, y + ch), fill=(8, 6, 14))
        ph = Image.open(f"{RC}/{f}.png").convert("RGB"); sc_ = min(cw / ph.width, ch / ph.height)
        ph = ph.resize((int(ph.width * sc_), int(ph.height * sc_)), Image.LANCZOS)
        im.paste(ph, (x + (cw - ph.width) // 2, y + (ch - ph.height) // 2))
        d.rectangle((x, y + ch, x + cw, y + ch + lab), fill=(12, 10, 22)); d.text((x + cw // 2, y + ch + lab // 2), l, font=F(28), fill=(255, 255, 255), anchor="mm")
    im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=50, threshold=2)).save(out); return out

def recast_hero_png():
    out = f"{W}/png/recast_hero.png"; Wd, Ht = 1240, 930
    ph = Image.open(f"{RC}/naga_8cd4daac.png").convert("RGB")
    bg = ph.resize((Wd, Wd), Image.LANCZOS).crop((0, (Wd - Ht) // 2, Wd, (Wd - Ht) // 2 + Ht)).filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.45)
    fg = ph.resize((Ht, Ht), Image.LANCZOS); bg.paste(fg, ((Wd - Ht) // 2, 0))
    bg.save(out); return out

SEASON = {1: "ภาค 1 · BATTLE BRAWLERS", 2: "ภาค 2 · NEW VESTROIA", 3: "ภาค 3 · GUNDALIAN INVADERS", 4: "ภาค 4 · MECHTANIUM SURGE"}
PV = f"{NV}/28 - Premo Vulcan"; NG = f"{BB}/054 - Naga"; LU = f"{GI}/20 - Lumagrowl"; DH = f"{GI}/23 - Dharak"; PD = f"{GI}/24 - Phantom Dharak"
HY = f"{BB}/013 - Hydranoid"; DU = f"{BB}/014 - Dual Hydranoid"; AL = f"{BB}/015 - Alpha Hydranoid"
RZ = f"{MS}/13 - Razenoid"; HR = f"{MS}/12 - Horridian"; MK = f"{NV}/20 - Helios MK2"
CH = [
 dict(id="c8", vo="vl_c8", ss=2, name="กัส + วัลแคน", en="Gus Grav · Vulcan", tag="มือขวาของสเปกตร้า", reform=True, price="฿150 – 500", db="BakuganDB: พรีโมวัลแคน 2–4/10 · เร็กซ์วัลแคน ไม่เคยวางขาย",
      shots=[A("ss2", 7, 1000.0, 0.8), A("ss2", 7, 769.0), T(f"{PV}/01 - JP Subterra.jpg", "พรีโมวัลแคน Sega ธาตุดิน · ตรงอนิเมะ"),
             GR("pv_all", "Premo Vulcan · สเปเชียลแอทแทค", PV, [("01 - JP Subterra", "Sega ดิน · 2/10"), ("02 - Pyrus", "ไฟ · 3/10"), ("03 - Haos", "แสง"), ("04 - Ventus", "ลม · 3/10"), ("05 - Subterra", "ดิน · 3/10"), ("06 - Darkus", "มืด · 3/10")], 3, "ทอยแล้วหมุนได้ · หาง่าย ฿150–500"),
             A("ss2", 14, 1172.3, 0.9), T(f"{UNR}/11 - Rex Vulcan.jpg", "เร็กซ์วัลแคน · มีแค่ต้นแบบ ไม่เคยวางขาย"), A("ss2", 7, 759.9, 0.5)]),
 dict(id="c7", vo="vl_c7", ss=1, name="นากา", en="Naga", tag="บอสใหญ่ภาค 1", price="฿150 – 800", db="BakuganDB: ส่วนใหญ่ 1–3/10 · มืดยุโรป 3/10 · สีใส ยังไม่ยืนยัน",
      shots=[A("ss1", 50, 897), A("ss1", 50, 1008, 0.6), T(f"{NG}/07 - Darkus.jpg", "นากะธาตุมืด ล็อตยุโรป · ≈ ฿800"),
             GR("ng_all", "Naga · BakuSwap (ภาค 1 เวฟ 5)", NG, [("01 - JP Haos", "Sega แสง · 3/10"), ("02 - Pyrus", "ไฟ · 1/10"), ("03 - Aquos", "น้ำ · 2/10"), ("04 - Haos", "แสง · 3/10"), ("05 - Ventus", "ลม · 5/10"), ("06 - Subterra", "ดิน · 1/10"), ("07 - Darkus", "มืด · 3/10"), ("08 - White", "สีขาว (DS) · 2/10"), ("09 - Haos-Subterra", "BakuSwap · 3/10")], 3, "ส่วนใหญ่ราคาหลักร้อย"),
             GR("ng_tr", "นากะสีใส · ของจริงหรือรีคาสต์?", NG, [("11 - Trans Pyrus", "ใส ไฟ"), ("12 - Trans Ventus", "ใส ลม"), ("13 - Trans Subterra", "ใส ดิน"), ("14 - Trans Darkus", "ใส มืด")], 2, "ไม่เคยวางขายทางการ · ยังยืนยันไม่ได้", 1.2),
             A("ss1", 50, 960)]),
 dict(id="c6", vo="vl_c6", ss=3, name="คาซาริน่า + ลูมาโกรว์", en="Kazarina · Lumagrowl", tag="ทเวลฟ์ออร์เดอร์", price="฿300 – 2,800", db="BakuganDB: ธาตุดินยุโรป 8/10 · ที่เหลือ 4–5/10",
      shots=[A("ss3", 7, 234), A("ss3", 31, 506), T(f"{LU}/01 - JP Haos.jpg", "ลูมาโกรว์ Sega ธาตุแสง · ตรงอนิเมะ"),
             GR("lu_all", "Lumagrowl · หมาป่าธาตุแสง", LU, [("02 - Pyrus", "ไฟ"), ("03 - Aquos", "น้ำ"), ("04 - Haos", "แสง"), ("05 - Ventus", "ลม · 4/10"), ("06 - Subterra", "ดิน ยุโรป · 8/10"), ("07 - Darkus", "มืด · 4/10"), ("08 - Clear", "ใส · 4/10"), ("09 - Trans Ventus", "ใส ลม · 5/10"), ("10 - Camo Haos", "Camo · 4/10")], 3, "ตัวหายากคือธาตุดิน ≈ ฿2,800"),
             T(f"{LU}/06 - Subterra.jpg", "ลูมาโกรว์ธาตุดิน ล็อตยุโรป · 8/10"), A("ss3", 12, 285)]),
 dict(id="c5", vo="vl_c5", ss=3, name="บาโรเดียส + ดารัค", en="Barodius · Dharak", tag="จักรพรรดิแกนดาลเลีย", price="฿300 – 2,600+", db="BakuganDB: แฟนทอมดารัคใส 10/10 · แดง 9/10 · Evolutions 7/10",
      shots=[A("ss3", 42, 445), A("ss3", 12, 406), T(f"{DH}/16 - Evolutions Diecast.jpg", "ดารัค BakuEvolutions (ภาค 4) · ≈ ฿2,600"),
             GR("dh_all", "Dharak · หลายเวอร์ชัน", DH, [("01 - JP Pyrus", "Sega ไฟ"), ("02 - JP Darkus", "Sega มืด"), ("03 - JP Blue", "Sega BakuBlue · 7/10"), ("09 - Darkus", "มืด"), ("10 - Clear", "ใส · 5/10"), ("11 - Trans Darkus", "ใส มืด · 6/10"), ("12 - Crimson Pyrus", "Crimson · 5/10"), ("16 - Evolutions Diecast", "Evo เหล็ก · 7/10"), ("17 - Evolutions Plastic", "Evo พลาสติก · 7/10")], 3, "ทั่วไปหลักร้อย · Evolutions ≈ ฿2,600"),
             A("ss3", 42, 495), T(f"{PD}/07 - Trans Darkus.jpg", "แฟนทอมดารัคใส ธาตุมืด · 10/10 ยังไม่มีราคาอ้างอิง"),
             GR("pd_all", "Phantom Dharak", PD, [("01 - Pyrus", "ไฟ · 9/10"), ("02 - Aquos", "น้ำ · 5/10"), ("03 - Haos", "แสง · 4/10"), ("04 - Ventus", "ลม · 4/10"), ("05 - Subterra", "ดิน · 4/10"), ("06 - Darkus", "มืด · 5/10"), ("07 - Trans Darkus", "ใส มืด · 10/10"), ("08 - Evolutions UNR", "Evo · ไม่วางขาย")], 4, "แดง 9/10 · ใสมืด 10/10"),
             A("ss3", 42, 537)]),
 dict(id="c4", vo="vl_c4", ss=1, name="มาสเคอเรด + ไฮดรานอยด์", en="Masquerade · Hydranoid", tag="ที่แท้คืออลิซ", reform=True, price="฿500 – 5,800", db="BakuganDB: ไฮดรานอยด์ใส 5–6/10 · ดูอัล Sega B1 8/10",
      shots=[A("ss1", 37, 1238), A("ss1", 37, 374, 0.7), T(f"{HY}/02 - Trans Darkus.jpg", "ไฮดรานอยด์ร่างแรก · มีแค่สีใส ≈ ฿5,800"),
             G(grid_png("hy_line", "สายวิวัฒนาการไฮดรานอยด์", [(f"{HY}/01 - Trans Pyrus.jpg", "ไฮดรานอยด์ใส ไฟ · 6/10"), (f"{HY}/02 - Trans Darkus.jpg", "ไฮดรานอยด์ใส มืด · 5/10"), (f"{DU}/B1/01 - JP Darkus.jpg", "ดูอัล Sega B1 · 8/10"),
                                                       (f"{DU}/B2/01 - JP Trans Darkus.jpg", "ดูอัล Sega B2 ใส · 4/10"), (f"{AL}/03 - JP Trans Darkus.jpg", "อัลฟ่า Sega ใส · 3/10"), (f"{AL}/11 - Evolutions Diecast.jpg", "อัลฟ่า Evo · 7/10")], 3), "ไฮดรานอยด์ → ดูอัล → อัลฟ่า"),
             A("ss1", 2, 963),
             GR("du_b1", "Dual Hydranoid B1 · หลายเวอร์ชัน", f"{DU}/B1", [("12 - Darkus", "มืด · 5/10"), ("07 - Pyrus", "ไฟ · 4/10"), ("19 - Clear Pyrus", "Clear ไฟ · 5/10"), ("15 - Pearl Darkus", "Pearl มืด · 3/10"), ("18 - Flip Darkus", "Flip มืด · 4/10"), ("06 - KR Darkus", "เกาหลี มืด · 4/10")], 3, "ดูอัลไฮดรานอยด์ · ทั่วไปหลักร้อย"),
             T(f"{DU}/B1/01 - JP Darkus.jpg", "ดูอัลไฮดรานอยด์ Sega B1 ธาตุมืด · 8/10 ≈ ฿2,500"), A("ss1", 39, 93)]),
 dict(id="c3", vo="vl_c3", ss=4, name="แม็กเมล + เรเซนอยด์", en="Mag Mel · Razenoid", tag="ที่แท้คือบาโรเดียส", price="฿500 – 6,600", db="BakuganDB: มืดใส Sega 8/10 · น้ำทอง 8/10 · ทั่วไป 2–3/10",
      shots=[A("ss4", 20, 94), A("ss4", 15, 981), T(f"{RZ}/14 - Trans Darkus.jpg", "เรเซนอยด์ใส ธาตุมืด (Sega) · 8/10 ≈ ฿6,600"),
             GR("rz_all", "Razenoid · หลายเวอร์ชัน", RZ, [("01 - JP Darkus", "Sega มืด"), ("06 - Darkus Diecast", "มืด เหล็ก · 2/10"), ("11 - Darkus Plastic", "มืด พลาสติก"), ("02 - Aquos Diecast", "น้ำ เหล็ก · 3/10"), ("12 - Aquos Gold", "น้ำทอง · 8/10"), ("13 - Darkus Gold", "มืดทอง · 6/10"), ("14 - Trans Darkus", "ใส มืด · 8/10"), ("15 - Surge Aquos", "Surge น้ำ"), ("16 - Surge Darkus UNR", "Surge มืด · ไม่วางขาย")], 3, "ทั่วไปไม่กี่ร้อย · ตัวท็อปหลายพัน"),
             A("ss4", 26, 840), T(f"{RZ}/12 - Aquos Gold.jpg", "เรเซนอยด์ธาตุน้ำแบบทอง · 8/10"), A("ss4", 26, 1128)]),
 dict(id="c2", vo="vl_c2", ss=4, name="อนูเบียส + ฮอร์ริเดียน", en="Anubias · Horridian", tag="ถูกแม็กเมลสร้างขึ้น", reform=True, price="฿1,000 – 6,600", db="BakuganDB: มืดเหล็ก 9/10 · มืดพลาสติก 9/10 · Sega 7/10",
      shots=[A("ss4", 5, 1200), A("ss4", 5, 1188), T(f"{HR}/06 - Darkus Diecast.jpg", "ฮอร์ริเดียนธาตุมืด ขาเหล็ก · 9/10 ≈ ฿6,600"),
             GR("hr_all", "Horridian · เวฟ 7 ท้ายภาค 4", HR, [("02 - JP Darkus", "Sega มืด · 7/10"), ("01 - JP Ventus", "Sega ลม"), ("06 - Darkus Diecast", "มืด เหล็ก · 9/10"), ("10 - Darkus Plastic", "มืด พลาสติก · 9/10"), ("03 - Pyrus Diecast", "ไฟ เหล็ก · 8/10"), ("04 - Haos Diecast", "แสง เหล็ก · 6/10"), ("11 - Haos Gold", "ทอง · 5/10"), ("15 - Lava Storm Ventus", "Lava Storm"), ("17 - Aquos Diecast UNR", "น้ำ · ไม่วางขาย")], 3, "ออกช่วงท้ายภาค 4 · ผลิตน้อย"),
             A("ss4", 20, 112), T(f"{HR}/02 - JP Darkus.jpg", "ฮอร์ริเดียน Sega ธาตุมืด · ≈ ฿5,000+"), A("ss4", 5, 1242, 0.7), A("ss4", 5, 1230, 0.6)]),
 dict(id="c1", vo="vl_c1", ss=2, name="สเปกตร้า + เฮลิออส MK2", en="Spectra · Helios MK2", tag="หัวหน้าเว็กซอส", reform=True, price="฿1,000 – 100,000+", db="MK2 ใสจับฉลาก 9/10 · มิวแทนท์เฮลิออสมืด 9/10 หลักแสน",
      shots=[A("ss2", 40, 1190), A("ss2", 40, 168.5), T(f"{MK}/08 - Lotto Trans.jpg", "เฮลิออส MK2 ใส · แคมเปญจับฉลาก Sega · 9/10 ≈ ฿15,000"),
             GR("mk_all", "Helios MK2 · ขายแค่ญี่ปุ่น (Sega)", MK, [("01 - Pyrus", "ไฟ · 4/10"), ("02 - Aquos", "น้ำ · 5/10"), ("03 - Ventus", "ลม · 6/10"), ("04 - Darkus", "มืด · 6/10"), ("06 - Pyrus Black", "ไฟ ดำ · 5/10"), ("07 - Combat Set", "Combat · 7/10"), ("05 - Clear", "ใส อีเวนต์ · 8/10"), ("09 - Trans Ventus", "ใส ลม · 7/10"), ("10 - Trans Darkus", "ใส มืด DVD · 8/10")], 3, "ทั่วไป ≈ ฿1,000–1,700 · สีใสหลายพันถึงหมื่น"),
             A("ss2", 52, 264), T(f"{MK}/05 - Clear.jpg", "ใสจากงานอีเวนต์ · ≈ ฿8,000"), T(f"{MK}/10 - Trans Darkus.jpg", "ใสธาตุมืด แถม DVD · ≈ ฿7,000"), A("ss2", 40, 172)]),
]
RANK = [("c8", "กัส + วัลแคน", "฿150–500"), ("c7", "นากา", "฿150–800"), ("c6", "คาซาริน่า + ลูมาโกรว์", "฿300–2,800"), ("c5", "บาโรเดียส + ดารัค", "฿300–2,600+"),
        ("c4", "มาสเคอเรด + ไฮดรานอยด์", "฿500–5,800"), ("c3", "แม็กเมล + เรเซนอยด์", "฿500–6,600"), ("c2", "อนูเบียส + ฮอร์ริเดียน", "฿1,000–6,600"), ("c1", "สเปกตร้า + เฮลิออส", "฿1,000–100,000+")]
RANK_T = [0.98, 3.32, 4.98, 7.4, 9.76, 12.42, 14.9, 17.52]      # word times in vo_vx_rank
MUT_T = 20.82

# ---------- v2: story order, every form of each partner Bakugan
VH = f"{NV}/17 - Viper Helios"; CY = f"{NV}/18 - Cyborg Helios"; TB = f"{NV}/19 - Turbine Helios"; MX = f"{NV}/63 - Maxus Helios"
IH = f"{MS}/06 - Infinity Helios"; MH = f"{MS}/23 - Mutant Helios"; DC = f"{GI}/65 - Dharak Colossus"; BD = f"{GI}/04 - Brawlacus Dharak"
MG = "04 - Mechtanium Surge/04 - Mechtogan"
CH2 = [
 dict(id="m1", vo="vx_m1", ss=1, role="ตัวร้ายรอง", name="มาสเคอเรด", en="Masquerade · Hydranoid (ญี่ปุ่น: Hydra)", tag="ที่แท้คืออลิซ", reform=True, price="฿500 – 5,800",
      chain="ไฮดรานอยด์ → ดูอัล → อัลฟ่า",
      shots=[A("ss1", 2, 963), A("ss1", 37, 1238, 0.8),
             G(grid_png("hy_evo", "ชุด Brawlers Evolution 3 ตัว · เวอร์ชันมาสเคอเรด", [(f"{HY}/01 - Trans Pyrus.jpg", "ไฮดรานอยด์ใส ไฟ · 6/10"), (f"{DU}/B2/06 - Trans Pyrus.jpg", "ดูอัลใส ไฟ · 6/10"), (f"{AL}/09 - Trans Pyrus.jpg", "อัลฟ่าใส ไฟ · 6/10"),
                                                                   (f"{HY}/02 - Trans Darkus.jpg", "ไฮดรานอยด์ใส มืด · 5/10"), (f"{DU}/B2/07 - Trans Darkus.jpg", "ดูอัลใส มืด · 5/10"), (f"{AL}/10 - Trans Darkus.jpg", "อัลฟ่าใส มืด · 5/10")], 3), "ครบ 3 ร่างในชุดเดียว · มีชุดไฟกับชุดมืด", 1.5),
             T(f"{HY}/02 - Trans Darkus.jpg", "ร่าง 1 · ไฮดรานอยด์ · มีแค่สีใส ≈ ฿5,800"),
             GR("du_b1", "ร่าง 2 · Dual Hydranoid B1 · หลายเวอร์ชัน", f"{DU}/B1", [("12 - Darkus", "มืด · 5/10"), ("07 - Pyrus", "ไฟ · 4/10"), ("19 - Clear Pyrus", "Clear ไฟ · 5/10"), ("15 - Pearl Darkus", "Pearl มืด · 3/10"), ("18 - Flip Darkus", "Flip มืด · 4/10"), ("22 - Clear Darkus", "Clear มืด · 5/10")], 3, "บีวัน · บีทู · เพิร์ล · ฟลิป · เคลียร์"),
             GR("du_kr", "Dual Hydranoid · Sonokong (เกาหลี)", f"{DU}/B1", [("02 - KR Pyrus", "เกาหลี ไฟ · 6/10"), ("03 - KR Aquos", "เกาหลี น้ำ · 3/10"), ("04 - KR Haos", "เกาหลี แสง · 6/10"), ("05 - KR Subterra", "เกาหลี ดิน · 5/10"), ("06 - KR Darkus", "เกาหลี มืด · 4/10")], 3, "สีและเนื้อพลาสติกต่างจากที่อื่น", 1.1),
             T(f"{DU}/B1/01 - JP Darkus.jpg", "ดูอัล Sega B1 มืด · ขายแค่คันโต/คันไซ · 8/10 ≈ ฿2,500", 1.4), A("ss1", 37, 374, 0.8),
             GR("al_all", "ร่าง 3 · Alpha Hydranoid", AL, [("02 - JP Darkus", "Sega มืด · 3/10"), ("03 - JP Trans Darkus", "Sega ใส · 3/10"), ("01 - JP Subterra", "Sega ดิน · 3/10"), ("04 - Pyrus", "ไฟ · 3/10"), ("08 - Darkus", "มืด · 3/10"), ("11 - Evolutions Diecast", "Evo เหล็ก (Walmart) · 7/10"), ("12 - Evolutions Plastic", "Evo พลาสติก (ยุโรป) · 7/10")], 4, "ตัวทั่วไปหาง่าย"),
             T(f"{AL}/11 - Evolutions Diecast.jpg", "อัลฟ่า BakuEvolutions · ขาเหล็กขายแค่ Walmart · 7/10 ≈ ฿2,800"), A("ss1", 39, 93)]),
 dict(id="m2", vo="vx_m2", ss=1, role="ตัวร้ายหลัก", name="นากา", en="Naga", tag="บอสใหญ่ภาค 1", price="฿150 – 800", chain="BakuSwap · สลับชิ้นส่วนได้",
      shots=[A("ss1", 50, 897), A("ss1", 50, 960),
             GR("ng_all", "Naga · BakuSwap (ภาค 1 เวฟ 5)", NG, [("01 - JP Haos", "Sega แสง · 3/10"), ("02 - Pyrus", "ไฟ · 1/10"), ("03 - Aquos", "น้ำ · 2/10"), ("04 - Haos", "แสง · 3/10"), ("05 - Ventus", "ลม · 5/10"), ("06 - Subterra", "ดิน · 1/10"), ("07 - Darkus", "มืด · 3/10"), ("08 - White", "สีขาว (DS) · 2/10"), ("09 - Haos-Subterra", "BakuSwap · 3/10")], 3, "ครบ 6 ธาตุ · ส่วนใหญ่หลักร้อย"),
             T(f"{NG}/01 - JP Haos.jpg", "นากา Sega ธาตุแสง · ตรงอนิเมะ (ซองบูสเตอร์)", 1.0), T(f"{NG}/08 - White.jpg", "นากาสีขาว · แถมเกม Nintendo DS", 1.0), T(f"{NG}/07 - Darkus.jpg", "ธาตุมืด ล็อตยุโรป · ≈ ฿800", 1.0),
             GR("ng_tr", "นากาสีใส · ของจริงหรือรีคาสต์?", NG, [("11 - Trans Pyrus", "ใส ไฟ"), ("12 - Trans Ventus", "ใส ลม"), ("13 - Trans Subterra", "ใส ดิน"), ("14 - Trans Darkus", "ใส มืด")], 2, "ไม่เคยวางขายทางการ · ยังยืนยันไม่ได้", 1.58),
             A("ss1", 50, 903, 1.13), G(silent_png(), "ไซเลนต์นากา · ร่างบอสในเรื่อง · ไม่เคยผลิตเป็นของเล่น", 1.39), A("ss1", 50, 1008, 1.05),
             G(recast_png(), "ทุกวันนี้มีแต่งานรีคาสต์/คัสตอม · ทำสีตรงอนิเมะ", 1.03), G(recast_hero_png(), "งานคัสตอมไซเลนต์นากา · บางตัวตั้งขายเกินหมื่นบาท", 0.86)]),
 dict(id="m3", vo="vx_m3", ss=2, role="ตัวร้ายรอง → กลับใจ", name="สเปกตร้า", en="Spectra · Helios (ภาค 2 ตอนที่ 1)", tag="หัวหน้าเว็กซอส", reform=True, price="฿100 – หลายพัน",
      chain="ไวเปอร์ → ไซบอร์ก → แม็กซัส",
      shots=[A("ss2", 40, 1190), A("ss2", 40, 172, 0.8),
             GR("vh_all", "ร่าง 1 · Viper Helios · เกือบ 40 แบบ", VH, [("01 - JP Pyrus", "Sega ไฟ · 4/10"), ("04 - GI Pyrus", "ล็อต GI · 5/10"), ("11 - Darkus", "มืด · 6/10"), ("12 - Core Pyrus", "Core ไฟ · 6/10"), ("19 - Neon Aquos", "Neon · 6/10"), ("34 - Crystal Darkus", "Crystal · 5/10"), ("29 - Solar Darkus", "Solar · 4/10"), ("24 - Flip Ventus", "Flip · 5/10"), ("39 - Evolutions UNR", "Evo · ไม่วางขาย")], 3, "ส่วนใหญ่ไม่ถึงพัน"),
             T(f"{VH}/03 - Hex Pyrus.jpg", "ไวเปอร์ Hex (Sega) · สีดำแดงตรงอนิเมะ · สุ่มจากซองบูสเตอร์", 1.4),
             T(f"{VH}/35 - EU Hex.jpg", "Hex หลุดไปยุโรป · ไม่มีตราประทับ · 8/10", 1.1),
             T(f"{VH}/36 - Reverse Hex.jpg", "รีเวิร์สเฮ็กซ์ สีสลับโทนฟ้า · ของผิดพลาดจากโรงงาน", 1.4),
             GR("cy_all", "ร่าง 2 · Cyborg Helios", CY, [("01 - JP Ventus", "Sega ลม · 3/10"), ("02 - JP Darkus", "Sega มืด · 3/10"), ("04 - JP Trans Haos", "Sega ใส (Jusco) · 4/10"), ("09 - Pyrus", "ไฟ · 1/10"), ("15 - Clear", "ใส · 5/10"), ("21 - Neon Aquos", "Neon น้ำ · 8/10"), ("22 - Neon Ventus", "Neon ลม · 8/10"), ("31 - Evolutions Diecast", "Evo เหล็ก · 7/10"), ("32 - Evolutions Plastic", "Evo พลาสติก · 7/10")], 3, "ตัวหายาก · Neon น้ำ/ลม 8/10"),
             G(grid_png("tb_all", "Turbine Helios · สเปเชียลแอทแทค (ดึงเชือก)", [(f"{TB}/01 - JP Pyrus.jpg", "Sega ไฟ · 2/10"), (f"{TB}/02 - Aquos.jpg", "น้ำ · 2/10"), (f"{TB}/03 - Haos.jpg", "แสง · 3/10"), (f"{TB}/04 - Ventus.jpg", "ลม · 2/10")], 2), "เทอร์ไบน์เฮลิออส · หาง่าย", 1.0),
             G(grid_png("mx_all", "Maxus Helios (ญี่ปุ่น: Ultimate Helios) · 7 in 1", [(f"{MX}/01 - JP Maxus.jpg", "ชุด Sega BAX-02 · 3/10"), (f"{MX}/02 - Maxus.jpg", "ชุด BakuCrystal · 3/10"), (f"{MX}/03 - Frost Maxus.jpg", "ชุด BakuFrost ยุโรป · 5/10")], 3), "ไซบอร์กเฮลิออส + กับดักกลไก 6 ตัว", 1.6),
             T(f"{MX}/01 - JP Maxus.jpg", "เฟนเซอร์ · ลีฟแรม · สปินเดิล · คลอว์กอร์ · สเครปเปอร์ · ฟ็อกซ์แบท", 1.4), A("ss2", 40, 132, 0.8)]),
 dict(id="m3b", vo="vx_m3b", ss=2, role="ตัวร้ายรอง → กลับใจ", name="เฮลิออส MK2", en="Spectra · Helios (ภาค 2 ตอนที่ 2)", tag="ขายแค่ญี่ปุ่น (Sega)", reform=True, price="฿2,000 – 100,000+",
      chain="MK2 → ภาค 4: อินฟินิตี้ / มิวแทนท์",
      shots=[A("ss2", 40, 168.5),
             GR("mk_all", "Helios MK2 · Sega ญี่ปุ่นเท่านั้น", MK, [("01 - Pyrus", "สีเทา · ฿2,000–4,000"), ("02 - Aquos", "น้ำ · ฿2,000–4,000"), ("03 - Ventus", "ลม · ฿2,000–4,000"), ("04 - Darkus", "มืด · ฿2,000–4,000"), ("06 - Pyrus Black", "ตรงอนิเมะ · ฿4,000–7,000"), ("07 - Combat Set", "Combat · ฿4,000–7,000"), ("09 - Trans Ventus", "ใสเขียว · ฿4,000–7,000"), ("10 - Trans Darkus", "ใส (แถม DVD) · ใกล้ ฿12,000+"), ("05 - Clear", "ใสขาว งานแข่ง · ฿12,000–15,000")], 3, "ตัวธรรมดา ≈ ฿2,000–4,000"),
             T(f"{MK}/06 - Pyrus Black.jpg", "MK2 สีตรงอนิเมะ · เคยพีค ≈ ฿15,000 · ตอนนี้ ≈ ฿4,000–7,000", 1.2), T(f"{MK}/07 - Combat Set.jpg", "MK2 Combat · ใส่แบทเทิลเกียร์ได้ · ≈ ฿4,000–7,000", 1.1),
             T(f"{MK}/09 - Trans Ventus.jpg", "MK2 ใสสีเขียว · สุ่มจากซองบูสเตอร์ · ≈ ฿4,000–7,000", 1.0), T(f"{MK}/10 - Trans Darkus.jpg", "MK2 ใส · แถมกล่อง DVD นิวเวสโทรเอีย เล่ม 3 · ราคาใกล้ตัวใสขาว", 1.1),
             T(f"{MK}/05 - Clear.jpg", "MK2 ใสขาว · ขายจำกัดในงานแข่ง · กล่องครบ ≈ ฿12,000–15,000", 1.2),
             T(f"{MK}/08 - Lotto Trans.jpg", "ชุด Clear Destructor · รุ่นลิมิตเฉพาะอีเวนท์ · จำนวนจำกัด · การ์ดเขียว + ใบแสดงความยินดี · ≈ ฿25,000–30,000", 2.4),
             GR("ih_all", "ภาค 4 · Infinity Helios", IH, [("02 - JP Darkus", "Sega มืด (ขายเอเชีย) · 7/10"), ("08 - Darkus Diecast", "มืด เหล็ก · 5/10"), ("14 - Darkus Plastic", "มืด พลาสติก · 5/10"), ("03 - Pyrus Diecast", "ไฟ · 3/10"), ("05 - Haos Diecast", "แสง · 5/10"), ("20 - Blaster Darkus UNR", "Blaster · หลุดโรงงาน")], 3, "แพ็กเกจเซก้า แต่ไม่ได้ขายในญี่ปุ่น"),
             GR("mh_all", "ภาค 4 · Mutant Helios (เวฟ 7)", MH, [("06 - Darkus Diecast", "มืด เหล็ก · 9/10"), ("12 - Darkus Plastic", "มืด พลาสติก · 9/10"), ("17 - Trans Darkus", "ใส มืด · 10/10"), ("01 - Pyrus Diecast", "ไฟ · 5/10"), ("13 - Trans Pyrus", "ใส ไฟ · 6/10"), ("16 - Trans Ventus", "ใส ลม · 10/10")], 3, "ผลิตน้อยมาก · ช่วงท้ายภาค 4"),
             T(f"{MH}/06 - Darkus Diecast.jpg", "มิวแทนท์เฮลิออสธาตุมืด · 9/10 · ราคาหลักแสน!", 1.6), A("ss2", 52, 264)]),
 dict(id="m4", vo="vn_m4", ss=2, role="ตัวร้ายรอง → กลับใจ", name="กัส", en="Gus Grav · Vulcan", tag="มือขวาของสเปกตร้า", reform=True, price="฿150 – 500", chain="พรีโมวัลแคน → เร็กซ์วัลแคน",
      shots=[A("ss2", 7, 1000.0, 0.8), A("ss2", 7, 769.0), T(f"{PV}/01 - JP Subterra.jpg", "พรีโมวัลแคน Sega ธาตุดิน · ตรงอนิเมะ"),
             GR("pv_all", "Premo Vulcan · สเปเชียลแอทแทค", PV, [("01 - JP Subterra", "Sega ดิน · 2/10"), ("02 - Pyrus", "ไฟ · 3/10"), ("03 - Haos", "แสง"), ("04 - Ventus", "ลม · 3/10"), ("05 - Subterra", "ดิน · 3/10"), ("06 - Darkus", "มืด · 3/10")], 3, "ทอยแล้วหมุนได้ · หาง่าย ฿150–500"),
             A("ss2", 14, 1172.3, 0.9), T(f"{UNR}/11 - Rex Vulcan.jpg", "เร็กซ์วัลแคน · มีแค่ต้นแบบ ไม่เคยวางขาย"), A("ss2", 7, 759.9, 0.5)]),
 dict(id="m5", vo="vn_m5", ss=2, role="บอสตัวจริง", name="เซโนเฮลด์ & ไฮดรอน", en="Zenoheld · Hydron", tag="ราชากับเจ้าชายแห่งเว็กซอส", price="ไม่เคยวางขาย", chain="ฟาร์บรอส · ดรายออยด์",
      shots=[A("ss2", 30, 150, 1.4), A("ss2", 52, 617, 0.8), T(f"{UNR}/01 - Farbros.jpg", "ฟาร์บรอส · ต้นแบบ ไม่เคยวางขาย"), A("ss2", 30, 986),
             T(f"{UNR}/05 - Dryoid.jpg", "ดรายออยด์ · ต้นแบบ ไม่เคยวางขาย"), A("ss2", 30, 710)]),
 dict(id="m6", vo="vx_m6", ss=3, role="ตัวร้ายรอง", name="คาซาริน่า", en="Kazarina · Lumagrowl (ญี่ปุ่น: วูแฟรง)", tag="ทเวลฟ์ออร์เดอร์", price="฿300 – 2,800", chain="ลูมาโกรว์ / วูแฟรง · หมาป่าขาวธาตุแสง",
      shots=[A("ss3", 7, 234), A("ss3", 31, 506, 0.45), T(f"{LU}/01 - JP Haos.jpg", "วูแฟรง Sega ธาตุแสง · เกมแพ็ก/ชุดคอมแบท · ตรงอนิเมะ"),
             GR("lu_all", "Lumagrowl (วูแฟรง) · Spin Master", LU, [("02 - Pyrus", "ไฟ"), ("03 - Aquos", "น้ำ"), ("04 - Haos", "แสง"), ("05 - Ventus", "ลม · 4/10"), ("06 - Subterra", "ดิน ยุโรป · 8/10"), ("07 - Darkus", "มืด · 4/10"), ("08 - Clear", "ใส · 4/10"), ("09 - Trans Ventus", "ใส ลม · 5/10"), ("10 - Camo Haos", "Camo · 4/10")], 3, "ส่วนใหญ่ไม่เกิน ฿800"),
             T(f"{LU}/06 - Subterra.jpg", "วูแฟรงธาตุดิน · ขายแค่ยุโรป/ละตินอเมริกา · 8/10 ≈ ฿2,800"), A("ss3", 12, 285)]),
 dict(id="m7", vo="vx_m7", ss=3, role="ตัวร้ายหลัก", name="บาโรเดียส", en="Barodius · Dharak", tag="จักรพรรดิแกนดาลเลีย", price="฿300 – 2,600+", chain="ดารัค → แฟนทอม → โคลอสซัส",
      shots=[A("ss3", 42, 445), A("ss3", 12, 406),
             GR("dh_all", "ร่าง 1 · Dharak", DH, [("01 - JP Pyrus", "Sega ไฟ"), ("02 - JP Darkus", "Sega มืด"), ("03 - JP Blue", "Sega BakuBlue · 7/10"), ("09 - Darkus", "มืด"), ("10 - Clear", "ใส · 5/10"), ("11 - Trans Darkus", "ใส มืด · 6/10"), ("12 - Crimson Pyrus", "Crimson · 5/10"), ("16 - Evolutions Diecast", "Evo เหล็ก · 7/10"), ("17 - Evolutions Plastic", "Evo พลาสติก · 7/10")], 3, "ทั่วไปหลักร้อย"),
             T(f"{DH}/03 - JP Blue.jpg", "ดารัค BakuBlue · ขายแค่ห้างเซยู ญี่ปุ่น · 7/10 ≈ ฿2,000", 1.1), T(f"{DH}/16 - Evolutions Diecast.jpg", "ดารัค BakuEvolutions (ภาค 4) · ≈ ฿2,600", 1.0), A("ss3", 42, 495),
             GR("pd_all", "ร่าง 2 · Phantom Dharak (ภาค 3 เวฟ 4)", PD, [("01 - Pyrus", "ไฟ · 9/10"), ("02 - Aquos", "น้ำ · 5/10"), ("03 - Haos", "แสง · 4/10"), ("04 - Ventus", "ลม · 4/10"), ("05 - Subterra", "ดิน · 4/10"), ("06 - Darkus", "มืด · 5/10"), ("07 - Trans Darkus", "ใส มืด · 10/10"), ("08 - Evolutions UNR", "Evo · หลุดไม่กี่ตัว")], 4, "แดง 9/10 · ใสมืด 10/10"),
             T(f"{PD}/07 - Trans Darkus.jpg", "แฟนทอมดารัคใส ธาตุมืด · 10/10 ยังไม่มีราคาอ้างอิง", 1.3),
             G(grid_png("dc_set", "ร่าง 3 · Dharak Colossus", [(f"{DC}/01 - JP Dharak Colossus.jpg", "Sega (Dharak Galliable)"), (f"{DC}/02 - Dharak Colossus.jpg", "ชุดรวมร่าง · 3/10"), (f"{BD}/02 - Darkus.jpg", "บรอลลาคัสดารัค")], 3), "บรอลลาคัสดารัค + สแมชทอร์ · ริปทอร์ · เอ็กโซคอร์ ≈ ฿1,200"),
             A("ss3", 42, 537)]),
 dict(id="m8", vo="vx_m8", ss=4, role="ตัวร้ายรอง → หันหลังให้เจ้านาย", name="อนูเบียส", en="Anubias · Horridian (ญี่ปุ่น: Kerberga)", tag="ถูกแม็กเมลสร้างขึ้น", reform=True, price="฿600 – 6,600", chain="ฮอร์ริเดียน + แอคเซลแลค",
      shots=[A("ss4", 5, 1200), A("ss4", 5, 1188), T(f"{HR}/06 - Darkus Diecast.jpg", "ฮอร์ริเดียนมืด ขาเหล็ก · เวฟ 7 · 9/10"),
             GR("hr_all", "Horridian · เวฟ 7 ท้ายภาค 4", HR, [("02 - JP Darkus", "Sega มืด (ขายเอเชีย) · 7/10"), ("01 - JP Ventus", "Sega ลม · 7/10"), ("06 - Darkus Diecast", "มืด เหล็ก · 9/10"), ("10 - Darkus Plastic", "มืด พลาสติก · 9/10"), ("03 - Pyrus Diecast", "ไฟ เหล็ก · 8/10"), ("04 - Haos Diecast", "แสง เหล็ก · 6/10"), ("11 - Haos Gold", "ทอง · 5/10"), ("15 - Lava Storm Ventus", "Lava Storm"), ("13 - Camo Surge Haos", "Camo Surge")], 3, "ไม่มีรหัส DNA · เกม Dimensions ปิดไปแล้ว"),
             T(f"{HR}/02 - JP Darkus.jpg", "ฮอร์ริเดียน Sega มืด · ไม่ได้ขายในญี่ปุ่น · ≈ ฿5,000+"),
             GR("hr_unr", "ตัวอย่างที่ไม่ได้วางขาย", HR, [("17 - Aquos Diecast UNR", "น้ำ · หลุดไม่กี่ตัว"), ("18 - Subterra Diecast UNR", "ดิน · หลุดไม่กี่ตัว"), ("19 - Surge Darkus UNR", "Surge มืด · ไม่วางขาย")], 3, "หลุดออกมาไม่กี่ตัว", 1.1),
             G(grid_png("ac_all", "เม็คโตแกน · Accelerak", [(f"{MG}/09 - Accelerak/01 - Haos.jpg", "แสง · 5/10"), (f"{MG}/09 - Accelerak/02 - Subterra.jpg", "ดิน · 5/10")], 2), "แอคเซลแลค ≈ ฿600", 1.0),
             A("ss4", 20, 112), A("ss4", 5, 1242, 0.7)]),
 dict(id="m9", vo="vx_m9", ss=4, role="ตัวร้ายหลัก", name="แม็กเมล", en="Mag Mel · Razenoid (ญี่ปุ่น: Raizen)", tag="ที่แท้คือบาโรเดียส", price="฿500 – 6,600", chain="เรเซนอยด์ + เม็คตาเวียส",
      shots=[A("ss4", 20, 94), A("ss4", 26, 840), A("ss4", 15, 981),
             GR("rz_all", "Razenoid · หลายเวอร์ชัน", RZ, [("01 - JP Darkus", "Sega มืด · 7/10"), ("06 - Darkus Diecast", "มืด เหล็ก · 2/10"), ("11 - Darkus Plastic", "มืด พลาสติก"), ("02 - Aquos Diecast", "น้ำ เหล็ก · 3/10"), ("12 - Aquos Gold", "น้ำโกลด์ · 8/10"), ("13 - Darkus Gold", "มืดโกลด์ · 6/10"), ("14 - Trans Darkus", "ใส มืด · 8/10"), ("15 - Surge Aquos", "Surge น้ำ"), ("16 - Surge Darkus UNR", "Surge มืด · ไม่วางขาย")], 3, "ส่วนใหญ่ไม่กี่ร้อย"),
             T(f"{RZ}/12 - Aquos Gold.jpg", "BakuGold · ขายแค่ยุโรป · บางตัวเป็นสีเงิน/ทองแดง · 8/10 ≈ ฿1,600"), T(f"{RZ}/14 - Trans Darkus.jpg", "เรเซนอยด์ใสมืด · เกมแพ็กเซก้า (ขายเอเชีย) · 8/10 ≈ ฿6,600", 1.3),
             T(f"{RZ}/16 - Surge Darkus UNR.jpg", "Surge มืด · คู่กับเดรดดีออน · ไม่เคยวางขาย", 1.0),
             T(f"{MG}/26 - Mechtavius Destroyer/01 - Darkus.jpg", "เม็คตาเวียสเดสทรอยเยอร์ · ชุดรวมร่าง ≈ ฿2,000"), A("ss4", 26, 1128)]),
]
RANK2 = [(f"{PV}/01 - JP Subterra.jpg", "กัส + วัลแคน", "฿150–500"), (f"{NG}/07 - Darkus.jpg", "นากา", "฿150–800"), (f"{LU}/06 - Subterra.jpg", "คาซาริน่า + วูแฟรง", "฿300–2,800"),
         (f"{PD}/07 - Trans Darkus.jpg", "บาโรเดียส + ดารัค", "฿300–2,600+"), (f"{HY}/02 - Trans Darkus.jpg", "มาสเคอเรด + ไฮดรานอยด์", "฿500–5,800"),
         (f"{RZ}/14 - Trans Darkus.jpg", "แม็กเมล + เรเซนอยด์", "฿500–6,600"), (f"{HR}/06 - Darkus Diecast.jpg", "อนูเบียส + ฮอร์ริเดียน", "฿600–6,600"), (f"{MH}/06 - Darkus Diecast.jpg", "สเปกตร้า + เฮลิออส", "฿1,000–100,000+")]
INTRO_D = [2.75, 2.75, 2.95, 2.95, 3.1, 2.7, 3.04, 1.24, 2.14, 2.42, 2.46, 2.06, 2.4, 1.36, 1.5, 2.96]   # synced to vo_vx_intro word times (+1.0 s)
_IS = [A("ss1", 2, 963), A("ss3", 12, 290), A("ss1", 50, 897), A("ss1", 50, 960), A("ss1", 37, 1238), A("ss1", 39, 93),
       A("ss2", 40, 1190), A("ss2", 7, 1000.0), A("ss2", 52, 264), A("ss2", 30, 150), A("ss2", 30, 986), G(unreleased_png(), ""),
       A("ss3", 42, 445), A("ss3", 7, 234), A("ss4", 20, 94), A("ss4", 5, 1200), T(f"{MK}/08 - Lotto Trans.jpg", ""), T(f"{MH}/06 - Darkus Diecast.jpg", ""), A("ss4", 15, 981)]

HDR = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Chip,Kanit,38,&H00151515,&H000000FF,&H0000E5FF,&H00000000,-1,0,0,0,100,100,1,0,3,10,0,7,0,0,0,1
Style: Name,Kanit,96,&H00FFFFFF,&H000000FF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,8,5,1,0,0,0,1
Style: En,Kanit,52,&H0000E5FF,&H000000FF,&H00101010,&H96000000,-1,0,0,0,100,100,1,0,1,5,3,1,0,0,0,1
Style: Info,Kanit,46,&H00FFFFFF,&H000000FF,&H002828D8,&H00000000,-1,0,0,0,100,100,0,0,3,12,0,7,0,0,0,1
Style: DB,Kanit,34,&H0000E5FF,&H000000FF,&H00301818,&H00000000,-1,0,0,0,100,100,0,0,3,9,0,7,0,0,0,1
Style: Cap,Kanit,44,&H00FFFFFF,&H000000FF,&HC0101010,&H00000000,-1,0,0,0,100,100,0,0,3,14,0,2,0,0,0,1
Style: Big,Kanit,170,&H0000E5FF,&H000000FF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,12,7,5,0,0,0,1
Style: Title,Kanit,96,&H00FFFFFF,&H000000FF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,8,5,5,0,0,0,1
Style: Ref,Kanit,40,&H00FFFFFF,&H000000FF,&H0040B028,&H00000000,-1,0,0,0,100,100,0,0,3,11,0,7,0,0,0,1
Style: Small,Kanit,34,&H00E0E0E0,&H000000FF,&H00101010,&H96000000,0,0,0,0,100,100,0,0,1,3,2,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def ts(t): t = max(0, t); return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
def ev(a, b, st, tx, layer=1): return f"Dialogue: {layer},{ts(a)},{ts(b)},{st},,0,0,0,,{tx}\n"
POP = r"\fscx106\fscy106\t(0,260,\fscx100\fscy100)"

def big_photo(rel):
    out = f"{W}/png/ph_" + "".join(c if c.isalnum() else "_" for c in rel)[-60:] + ".png"
    if not os.path.exists(out):
        im = Image.open(f"{COL}/{rel}").convert("RGB")
        im = im.resize((1240, round(im.height * 1240 / im.width)), Image.LANCZOS)
        if im.height > 930: im = im.crop((0, (im.height - 930) // 2, 1240, (im.height - 930) // 2 + 930))
        im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=90, threshold=2))
        im = ImageEnhance.Contrast(im).enhance(1.05)
        im.save(out)
    return out

cmds, segs = [], []
def anime_cmd(out, s, i, t, nfr, k):
    p = vsrc(s, i); sw, sh = dims(p); d = nfr / FPS
    pre = ""
    if s == "ss1" and sw < 600: pre = f"delogo=x={sw-76}:y={min(296, sh-52)}:w=46:h=50,"
    if s == "ss2" and sw == 640: pre = "delogo=x=20:y=20:w=148:h=40,"          # DVDFab watermark on some NV rips
    if s in ("ss3", "ss4"): pre = "crop=iw-110:trunc(ih*0.86/2)*2:0:0,"   # drop the site watermark (top-right) and burned subtitles
    px = f"40*t/{d:.3f}" if k % 2 == 0 else f"40-40*t/{d:.3f}"
    fc = (f"[0:v]{pre}fps={FPS},split[a][b];"
          f"[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:2,eq=brightness=-0.30:saturation=1.3[bg];"
          f"[b]scale=1760:940:force_original_aspect_ratio=decrease:flags=lanczos,crop=iw-40:ih-24:x='{px}':y=12,"
          f"unsharp=5:5:0.7,eq=saturation=1.15:contrast=1.04,pad=iw+12:ih+12:6:6:color=0xFFE500[fg];"
          f"[bg][fg]overlay=(W-w)/2:(H-h)/2-18,setsar=1[v]")
    cmds.append((out, f'ffmpeg -y -v error -ss {t} -i "{p}" -filter_complex "{fc}" -map "[v]" -frames:v {nfr} -an -r {FPS} '
                      f'-c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p "{out}.tmp.mp4" && mv "{out}.tmp.mp4" "{out}"'))

def toy_cmd(out, rel, nfr):
    ph = rel if rel.startswith("/") else big_photo(rel); d = nfr / FPS
    grid = "/png/grid_" in ph or "/png/unreleased" in ph
    sz, zz, ox = ("1160x870", 0.03, "W-w-28") if grid else ("1240x930", 0.07, "(W-w)/2")
    if "/png/unreleased" in ph: ox = "(W-w)/2"
    fc = (f"[0:v]fps={FPS},split[a][b];"
          f"[a]scale=1920:1440,crop=1920:1080,boxblur=26:2,eq=brightness=-0.38:saturation=1.25[bg];"
          f"[b]scale=1240:930:force_original_aspect_ratio=decrease,pad=1240:930:(ow-iw)/2:(oh-ih)/2:color=0x141220,"
          f"zoompan=z='1+{zz}*on/{nfr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={sz}:fps={FPS},"
          f"pad=iw+16:ih+16:8:8:color=0xFFE500[fg];[bg][fg]overlay={ox}:(H-h)/2-34,setsar=1[v]")
    cmds.append((out, f'ffmpeg -y -v error -loop 1 -framerate {FPS} -t {d + 0.2:.2f} -i "{ph}" -filter_complex "{fc}" -map "[v]" -frames:v {nfr} -an -r {FPS} '
                      f'-c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p "{out}.tmp.mp4" && mv "{out}.tmp.mp4" "{out}"'))

def weight(s):
    if s[0] == "A": return s[4] if len(s) > 4 else 1.0
    return s[3] if len(s) > 3 else 1.25

def shots_for(sid, shots, D):
    ft = int(round(D * FPS)); wts = [weight(s) for s in shots]; tot = sum(wts)
    acc = 0; spans = []; used = 0
    for k, (s, wgt) in enumerate(zip(shots, wts)):
        n = ft - used if k == len(shots) - 1 else int(round(wgt / tot * ft)); used += n
        out = f"{W}/{sid}_s{k:02d}.mp4"
        if s[0] == "A": anime_cmd(out, s[1], s[2], s[3], n, k)
        else: toy_cmd(out, s[1], n)
        spans.append((acc / FPS, (acc + n) / FPS, s)); acc += n
    open(f"{W}/{sid}_list.txt", "w").write("".join(f"file '{sid}_s{k:02d}.mp4'\n" for k in range(len(shots))))
    cmds.append((f"{W}/{sid}_raw.mp4", f'cd "{W}" && ffmpeg -y -v error -f concat -safe 0 -i {sid}_list.txt -c copy "{W}/{sid}_raw.mp4"'))
    return spans

def fin_cmd(sid, D, ass, layers=(), logo="s"):
    open(f"{W}/{sid}.ass", "w").write(ass)
    inputs = f'-i "{W}/{sid}_raw.mp4"'; fg = "[0:v]null[v0]"; last = "v0"; k = 1
    if logo == "s":
        inputs += f' -i "{LG}/logo_badge_s.png"'; fg += f";[v0][{k}]overlay=1700:16:eof_action=repeat[vl]"; last = "vl"; k += 1
    for j, L in enumerate(layers):
        png, x, y, a, fade = L[:5]
        inputs += f' -framerate {FPS} -loop 1 -t {D:.2f} -i "{png}"'
        fl = f"format=rgba,fade=in:st={a:.2f}:d={fade}:alpha=1" if fade else "format=rgba"
        if len(L) > 5: fl += f",fade=out:st={L[5]:.2f}:d=0.4:alpha=1"
        fg += f";[{k}]{fl}[l{j}];[{last}][l{j}]overlay=x={x}:y={y}[o{j}]"; last = f"o{j}"; k += 1
    fg += f";[{last}]ass={W}/{sid}.ass:fontsdir={HOME}/.fonts[vo]"
    out = f"{W}/{sid}_fin.mp4"
    cmds.append((out, f'ffmpeg -y -v error {inputs} -filter_complex "{fg}" -map "[vo]" -t {D:.2f} -r {FPS} -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p "{out}.tmp.mp4" && mv "{out}.tmp.mp4" "{out}"'))

# ---------- intro: villains of every season, who reformed, and the bosses whose Bakugan never released
VO_AT = 1.0
v = adur(f"{EL}/vo_vx_intro.mp3"); D = round(VO_AT + v + 1.5, 2)
_rest = (D - sum(INTRO_D)) / 3
INTRO = [s_[:4] + (w,) if s_[0] == "A" else s_[:3] + (w,) for s_, w in zip(_IS, INTRO_D + [_rest] * 3)]
spans = shots_for("intro", INTRO, D)
b = [a for a, _, _ in spans] + [D]          # shot boundaries
ass = HDR
for (a0, a1, lab) in [(b[2], b[6], 1), (b[6], b[12], 2), (b[12], b[14], 3), (b[14], b[16], 4)]:
    ass += ev(a0, a1, "Chip", "{\\pos(56,48)\\fad(120,0)} " + SEASON[lab] + " ")
for k, (nm, ref) in {2: ("นากา", None), 4: ("มาสเคอเรด", None), 5: ("= อลิซ", "กลับใจ ✓"), 6: ("สเปกตร้า", None), 7: ("กัส", None), 8: ("สเปกตร้า & กัส", "กลับใจ ✓"),
                     9: ("เซโนเฮลด์", None), 10: ("เจ้าชายไฮดรอน", None), 12: ("บาโรเดียส", None), 13: ("คาซาริน่า", None), 14: ("แม็กเมล", None), 15: ("อนูเบียส", "หันหลังให้แม็กเมล")}.items():
    e = b[k + 2] if k == 2 else b[k + 1]
    ass += ev(b[k] + 0.08, e - 0.05, "Name", "{\\pos(60,1000)\\fad(120,100)" + POP + "}" + nm)
    if ref: ass += ev(b[k] + 0.3, e - 0.05, "Ref", "{\\pos(64,840)\\fad(150,100)} " + ref + " ")
ass += ev(0.15, b[2] - 0.1, "Title", "{\\pos(960,880)" + POP + "}ตัวร้ายบาคุกัน ทุกภาค!")
PUNCH_T = round(b[11] + 0.05, 2)
ass += ev(b[11] + 0.05, b[12], "Big", "{\\pos(960,980)\\frz-3\\1c&H2828E8&" + POP + "}ไม่เคยวางขาย!!")
ass += ev(b[16] + 0.1, D, "Big", "{\\pos(960,330)\\frz-3" + POP + "}TOP 8")
ass += ev(b[16] + 0.3, D, "Title", "{\\pos(960,520)" + POP + "}บาคุกันของตัวร้าย")
ass += ev(b[16] + 0.6, D, "Chip", "{\\an5\\pos(960,650)\\fad(200,0)} ตัวร้ายหลัก + ตัวร้ายรอง 4 ภาค · จัดอันดับตามราคา × ความหายาก ")
fin_cmd("intro", D, ass, [(f"{LG}/logo_badge_l.png", 680, 180, 0.1, 0.5, 1.6)], logo=None)
segs.append(dict(id="intro", dur=D, vo=[("vx_intro", VO_AT)], punch=PUNCH_T))

# ---------- chapters (story order, every form)
for n, c in enumerate(CH2):
    v = adur(f"{EL}/vo_{c['vo']}.mp3"); D = math.ceil(0.6 + v + 2.0)
    spans = shots_for(c["id"], c["shots"], D)
    ass = HDR
    ass += ev(0.1, D, "Chip", f"{{\\pos(56,48)\\fad(150,0)}} {SEASON[c['ss']]} · {c['role']} ")
    ass += ev(0.2, 5.6, "Name", "{\\pos(60,930)\\fad(200,300)" + POP + "}" + c["name"])
    ass += ev(0.35, 5.6, "En", "{\\pos(66,1010)\\fad(200,300)}" + c["en"] + "  ·  " + c["tag"])
    if c.get("reform"): ass += ev(0.6, 5.6, "Ref", "{\\pos(64,760)\\fad(200,300)} " + ("หันหลังให้แม็กเมล ✓" if c["id"] == "m8" else "กลับใจ ✓") + " ")
    t_info = next((a for a, b2, s in spans if s[0] in ("T", "G")), D * 0.4)
    ass += ev(t_info, D, "Info", "{\\pos(56,118)\\fad(200,0)} " + ("ราคาอ้างอิง ≈ " if c["price"].startswith("฿") else "") + c["price"] + " ")
    ass += ev(t_info + 0.15, D, "DB", "{\\pos(58,196)\\fad(200,0)} " + c["chain"] + " ")
    for a, b2, s in spans:
        if s[0] in ("T", "G") and s[2]:
            ass += ev(max(a + 0.15, 5.7), b2 - 0.05, "Cap", "{\\an2\\pos(960,1050)\\fad(150,120)} " + s[2] + " ")
    fin_cmd(c["id"], D, ass)
    segs.append(dict(id=c["id"], dur=D, vo=[(c["vo"], 0.6)]))

# ---------- ranking board
v = adur(f"{EL}/vo_vx_rank.mp3"); vo_at = 1.0; D = round(vo_at + v + 4.0, 2)
shots_for("rank", [A("ss2", 40, 170), A("ss4", 15, 1014)], D)
chmap = {c["id"]: c for c in CH}
layers = []
for j, (first_toy, nm, pr) in enumerate(RANK2):
    r = 8 - j
    im = Image.new("RGBA", (880, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    hot = j >= 6
    d.rounded_rectangle((0, 0, 879, 169), 22, fill=(12, 10, 22, 225), outline=(232, 40, 40) if hot else (255, 229, 0), width=6 if hot else 4)
    d.text((70, 85), f"#{r}", font=F(66), fill=(255, 229, 0), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    ph = Image.open(f"{COL}/{first_toy}").convert("RGB").resize((184, 138), Image.LANCZOS)
    m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 184, 138), 12, fill=255); im.paste(ph, (140, 16), m)
    d.text((345, 58), nm, font=F(44 if len(nm) < 16 else 36), fill=(255, 255, 255), anchor="lm")
    d.text((345, 122), pr, font=F(40), fill=(255, 120, 120) if hot else (255, 229, 0), anchor="lm")
    p = f"{W}/png/rank_j{j:02d}.png"; im.save(p)
    col = 0 if j < 4 else 1; row = j if j < 4 else j - 4
    layers.append((p, 60 + col * 920, 200 + row * 196, vo_at + RANK_T[j] - 0.05, 0.3))
for k, (rel, label, x, tt) in enumerate([(f"{HR}/06 - Darkus Diecast.jpg", "#2 ฮอร์ริเดียน มืดเหล็ก", 130, RANK_T[6]),
                                          (f"{MH}/06 - Darkus Diecast.jpg", "#1 มิวแทนท์เฮลิออส มืด", 970, MUT_T - 0.5)]):
    im = Image.new("RGBA", (820, 740), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    gl = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).rounded_rectangle((16, 16, 804, 724), 28, fill=(232, 40, 40, 255))
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(12)))
    d.rounded_rectangle((26, 26, 794, 714), 26, fill=(255, 229, 0))
    ph = Image.open(f"{COL}/{rel}").convert("RGB").resize((728, 546), Image.LANCZOS); im.paste(ph, (46, 46))
    d.rounded_rectangle((46, 606, 774, 694), 16, fill=(232, 40, 40))
    d.text((410, 650), label, font=F(46), fill=(255, 255, 255), anchor="mm")
    p = f"{W}/png/rank_big{k}.png"; im.save(p); layers.append((p, x, 150, vo_at + tt + 0.5, 0.35))
ass = HDR + ev(0.2, D, "Chip", "{\\an8\\pos(960,52)\\fad(150,0)} สรุปอันดับ · ราคา × ความหายาก ")
fin_cmd("rank", D, ass, layers)
segs.append(dict(id="rank", dur=D, vo=[("vx_rank", vo_at)]))

# ---------- outro
v = adur(f"{EL}/vo_vl_outro.mp3"); D = round(0.4 + v + 2.6, 2)
shots_for("outro", [A("ss1", 37, 1238), A("ss3", 42, 455), A("ss4", 26, 1128)], D)
ass = HDR + ev(0.4, 7.4, "Title", "{\\pos(960,660)" + POP + "}เชียร์ตัวร้ายคนไหน?")
ass += ev(7.4, D, "Title", "{\\pos(960,660)" + POP + "}คลิปหน้าอยากดูอะไร? คอมเมนต์เลย!")
ass += ev(0.8, D, "Chip", "{\\an5\\pos(960,790)\\fad(150,0)} กดติดตาม BAKU MANIA ")
ass += ev(1.0, D, "Small", "{\\pos(960,880)\\fad(200,0)}ราคาอ้างอิงเบื้องต้นจากตลาดต่างประเทศ (bakugandb.com, ≈฿33/$) · ในไทยอาจต่างกัน ขึ้นอยู่กับสภาพ สี และธาตุ")
fin_cmd("outro", D, ass, [(f"{LG}/logo_badge_l.png", 680, 40, 0.1, 0.5)], logo=None)
segs.append(dict(id="outro", dur=D, vo=[("vl_outro", 0.4)]))

json.dump(cmds, open(f"{W}/steps.json", "w"), ensure_ascii=False)
json.dump(segs, open(f"{W}/plan.json", "w"), ensure_ascii=False, indent=1)
print(len(cmds), "steps; total", round(sum(s["dur"] for s in segs), 1), "s; punch", PUNCH_T)
