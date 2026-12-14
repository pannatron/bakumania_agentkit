import os
H = os.path.expanduser("~/work")
# (youtube id, label, build dir, mix script, mix takes dir arg, reference mp4 in Bakumania footage)
V = [
 ("0XbBkbFC9QU", "ท็อปแรงกิ้งภาค1_แนวนอน", f"{H}/rank/build", f"{H}/haos/mix_haos.py", True, "bakugan_ท็อปแรงกิ้งภาค1_16x9.mp4"),
 ("zfLlHGz3aFU", "ท็อปแรงกิ้งภาค1_คลิปสั้น", f"{H}/rank/vert", f"{H}/haos/mix_haos.py", True, "bakugan_ท็อปแรงกิ้งภาค1_9x16.mp4"),
 ("md3ePtWVSsw", "ตัวร้ายธาตุแสง_แนวนอน", f"{H}/haos/build", f"{H}/haos/mix_haos.py", True, "bakugan_ตัวร้ายธาตุแสง_16x9.mp4"),
 ("wZ2lGziK2c8", "ตัวร้ายธาตุแสง_คลิปสั้น", f"{H}/haos/vert", f"{H}/haos/mix_haos.py", True, "bakugan_ตัวร้ายธาตุแสง_9x16.mp4"),
 ("p0RP14m1j40", "ชุน_แนวนอน", f"{H}/shun/build", f"{H}/shun/mix_shun.py", False, "bakugan_ชุน_top10_16x9.mp4"),
 ("PhQlICf96a4", "ชุน_คลิปสั้น", f"{H}/shun/vert", f"{H}/shun/mix_vert.py", False, "bakugan_ชุน_top10_9x16.mp4"),
 ("iMFYKQRY2TY", "มารุโจ_แนวนอน", f"{H}/maru/build", f"{H}/maru/mix_maru.py", False, "bakugan_มารุโจ_top10_16x9.mp4"),
 ("meNO475FWYw", "มารุโจ_คลิปสั้น", f"{H}/maru/vert", f"{H}/maru/mix_mv.py", False, "bakugan_มารุโจ_top10_9x16.mp4"),
 ("LpSDTQuPfsQ", "Top10ภาค1_แนวนอน", f"{H}/top10/build", f"{H}/top10/mix.py", False, "bakugan_top10_ภาค1_16x9_v6.mp4"),
 ("QSUgY-EFHTg", "Top10ภาค1_คลิปสั้น", f"{H}/top10/vert", f"{H}/top10/mix_v.py", False, "bakugan_top10_ภาค1_9x16_short.mp4"),
 ("BxUy47SnSbc", "ฝ่ายต่อต้านภาค2_แนวนอน", f"{H}/resist/build", f"{H}/haos/mix_haos.py", True, "bakugan_ฝ่ายต่อต้านภาค2_16x9_bi.mp4"),
 ("8x4QrOMEYAI", "ฝ่ายต่อต้านภาค2_คลิปสั้น", f"{H}/resist/vert", f"{H}/haos/mix_haos.py", True, "bakugan_ฝ่ายต่อต้านภาค2_9x16_bi.mp4"),
 ("9MIOdX0qHc4", "สิบสองออร์เดอร์ภาค3_แนวนอน", f"{H}/twelve/build", f"{H}/haos/mix_haos.py", True, "bakugan_สิบสองออร์เดอร์ภาค3_16x9_bi.mp4"),
 ("wgnRmikU-Mo", "สิบสองออร์เดอร์ภาค3_คลิปสั้น", f"{H}/twelve/vert", f"{H}/haos/mix_haos.py", True, "bakugan_สิบสองออร์เดอร์ภาค3_9x16_bi.mp4"),
 ("NPySKx8XZk0", "ตัวประกอบภาค4_แนวนอน", f"{H}/ms4/build", f"{H}/haos/mix_haos.py", True, "bakugan_ตัวประกอบภาค4_16x9_bi.mp4"),
 ("f4R1heY2fYs", "ตัวประกอบภาค4_คลิปสั้น", f"{H}/ms4/vert", f"{H}/haos/mix_haos.py", True, "bakugan_ตัวประกอบภาค4_9x16_bi.mp4"),
 ("OhzpBWT5sj8", "ตัวร้ายTOP8_แนวนอน", f"{H}/villain/build", f"{H}/villain/mix_villain.py", True, "bakugan_ตัวร้าย_top8_16x9_bi.mp4"),
 ("P6i7bS27TKs", "ตัวร้ายTOP8_คลิปสั้น", f"{H}/villain/vert", f"{H}/villain/mix_villain.py", True, "bakugan_ตัวร้าย_top8_9x16_bi.mp4"),
 ("T-jA8KjJb6A", "ดราโก้_แนวนอน", f"{H}/dan/build", f"{H}/haos/mix_haos.py", True, "bakugan_ดัน_ดราโก้_16x9.mp4"),
 ("jnPZFujEghY", "ดราโก้_คลิปสั้น", f"{H}/dan/vert", f"{H}/haos/mix_haos.py", True, "bakugan_ดัน_ดราโก้_9x16.mp4"),
 ("XX0QTKgzKe4", "รูโน่_แนวนอน", f"{H}/runo/build", f"{H}/haos/mix_haos.py", True, "bakugan_รูโน่_ไทเกรร่า_16x9.mp4"),
 ("M2Qlzc485HI", "รูโน่_คลิปสั้น", f"{H}/runo/vert", f"{H}/haos/mix_haos.py", True, "bakugan_รูโน่_ไทเกรร่า_9x16.mp4"),
 ("MUPPEOnNbww", "จูลี่_แนวนอน", f"{H}/julie/build", f"{H}/haos/mix_haos.py", True, "bakugan_จูลี่_โกเลม_16x9.mp4"),
 ("8si0qTRRWsA", "จูลี่_คลิปสั้น", f"{H}/julie/vert", f"{H}/haos/mix_haos.py", True, "bakugan_จูลี่_โกเลม_9x16.mp4"),
 ("jcM46hKPjEY", "อลิซ_แนวนอน", f"{H}/alice/build", f"{H}/haos/mix_haos.py", True, "bakugan_อลิซ_มาสเคอเรด_16x9.mp4"),
 ("l6q9JtZ9azM", "อลิซ_คลิปสั้น", f"{H}/alice/vert", f"{H}/haos/mix_haos.py", True, "bakugan_อลิซ_มาสเคอเรด_9x16.mp4"),
 ("EFrEmCKmNXY", "เซ็ตน่าเก็บภาค1_แนวนอน", f"{H}/sets/build", f"{H}/haos/mix_haos.py", True, "bakugan_เซ็ตน่าเก็บภาค1_16x9.mp4"),
 ("TpUNmCzgbj0", "สกายเรสB2ลม_แนวนอน", f"{H}/px/build", f"{H}/haos/mix_haos.py", True, "bakugan_สกายเรสB2ลม_16x9.mp4"),
 ("98Z1DBVmQhc", "เซ็ตน่าเก็บภาค3_แนวนอน", f"{H}/sets3/build", f"{H}/haos/mix_haos.py", True, "bakugan_เซ็ตน่าเก็บภาค3_16x9.mp4"),
 ("Qfskp2o0A2Y", "เซ็ตน่าเก็บภาค3_คลิปสั้น", f"{H}/sets3/vert", f"{H}/sets3/mix_vert.py", False, "bakugan_เซ็ตน่าเก็บภาค3_9x16.mp4"),
 ("o1unicBnunQ", "เซ็ตน่าเก็บภาค2_แนวนอน", f"{H}/sets2/build", f"{H}/haos/mix_haos.py", True, "bakugan_เซ็ตน่าเก็บภาค2_16x9.mp4"),
 ("HeyCAWDYgro", "เซ็ตน่าเก็บภาค4_แนวนอน", f"{H}/sets4/build", f"{H}/haos/mix_haos.py", True, "bakugan_เซ็ตน่าเก็บภาค4_16x9.mp4"),
 ("xISj5NAFpz8", "เซ็ตน่าเก็บภาค4_คลิปสั้น", f"{H}/sets4/vert", f"{H}/sets4/mix_vert.py", False, "bakugan_เซ็ตน่าเก็บภาค4_9x16.mp4"),
]
def keys(d):
    import json
    p = json.load(open(f"{d}/plan.json")); segs = p["segs"] if isinstance(p, dict) else p
    out = []
    for s in segs:
        v = s.get("vo")
        if isinstance(v, list): out += [k for k, _ in v]
        elif v is not None: out.append(s["id"])
    return list(dict.fromkeys(out))
