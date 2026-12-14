import re
D="〇一二三四五六七八九"
def kan(n):
    if n==0: return "ゼロ"
    if n==1000: return "せん"
    out=""
    man, rest = divmod(n,10000)
    def under(x):
        s=""
        for v,u in [(1000,"千"),(100,"百"),(10,"十")]:
            q,x=divmod(x,v)
            if q: s+=("" if q==1 else D[q])+u
        if x: s+=D[x]
        return s
    if man: out+=under(man)+"万"
    out+=under(rest)
    return out
def norm(t):
    t=t.replace("爆丸","バクガン")
    for a,b in [("十位","じゅうい"),("一位","いちい"),("二位","にい"),("三位","さんい"),("四位","よんい"),("五位","ごい"),("六位","ろくい"),("七位","ななi".replace("i","い")),("八位","はちい"),("九位","きゅうい"),("約","やく")]: t=t.replace(a,b)
    t=re.sub(r"(?<![A-Za-z])(\d{1,3}(?:,\d{3})+|\d+)(?![A-Za-z0-9])", lambda m: kan(int(m.group(1).replace(",",""))), t)
    return t
if __name__=="__main__":
    print(norm("約2,300バーツ、8,000から15,000、レア度10、B2、30,000から50,000、200から800"))
