# usage: mixdub.py <lang|th> <mix script> <build dir> [extra args]  -> <build dir>/mix_<lang>.m4a
import sys, os, re
lang, script = sys.argv[1], sys.argv[2]
src = open(script).read()
el = 'f"{HOME}/mnt/Downloads/Bakumania footage/_top10/el"'
assert el in src, "EL line not found"
if lang != "th": src = src.replace(el, f'"{os.path.expanduser("~")}/work/dub/el_{lang}"', 1)
src = src.replace("mix_vo.m4a", f"mix_{lang}.m4a")
sys.argv = [script] + sys.argv[3:]
exec(compile(src, script, "exec"), {"__name__": "__main__"})
