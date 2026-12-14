# Wrap too-wide Cap/DB/Price lines in vert_full/*.ass; print changed segment ids.  usage: capwrap.py <dir>
import sys, glob, os, re
from PIL import ImageFont
FB = os.path.expanduser("~/.fonts/Kanit-Bold.ttf"); SZ = {"Cap": 40, "DB": 34, "Price": 56, "En": 44}; MAXW = 980
fonts = {k: ImageFont.truetype(FB, v) for k, v in SZ.items()}
def split2(t, f):
    best = None
    for sep in [" · ", " + ", " / ", " "]:
        idx = [m.start() for m in re.finditer(re.escape(sep), t)]
        for i in idx:
            a, b = t[:i].strip(), t[i + len(sep):].strip() if sep == " " else t[i:].lstrip(" ").strip()
            if sep != " ": b = t[i + len(sep):].strip()
            w = max(f.getlength(a), f.getlength(b))
            if best is None or w < best[0]: best = (w, a, b)
        if best and best[0] <= MAXW: break
    return best
changed = []
for fn in sorted(glob.glob(f"{sys.argv[1]}/*.ass")):
    out, ch = [], False
    for line in open(fn):
        m = re.match(r"(Dialogue: [^,]*,[^,]*,[^,]*,(\w+),,0,0,0,,)(\{[^}]*\})?(.*)", line.rstrip("\n"))
        if m and m.group(2) in SZ and "\\N" not in m.group(4):
            st, tag, txt = m.group(2), m.group(3) or "", m.group(4)
            f = fonts[st]
            if f.getlength(txt.strip()) > MAXW:
                r = split2(txt.strip(), f)
                if r:
                    w, a, b = r; extra = "" if w <= MAXW else "\\fs" + str(int(SZ[st] * MAXW / w))
                    tag2 = tag[:-1] + extra + "}" if tag else ("{" + extra + "}" if extra else "")
                    lead = " " if txt.startswith(" ") else ""; trail = " " if txt.endswith(" ") else ""
                    line = m.group(1) + tag2 + lead + a + trail + "\\N" + lead + b + trail + "\n"; ch = True
        out.append(line if line.endswith("\n") else line + "\n")
    if ch:
        open(fn, "w").write("".join(out)); changed.append(os.path.basename(fn)[:-4])
print(" ".join(changed))
