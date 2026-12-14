from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
N='/tmp/nf/package/files/'; R='/tmp/nf/r/package/files/'
KF='/mnt/user-data/uploads/Downloads/Bakumania footage/_assets/fonts/'
def F(w,s):
    return (ImageFont.truetype(f'{N}noto-sans-thai-thai-{w}-normal.woff',s), ImageFont.truetype(f'{R}roboto-latin-{min(w,500)}-normal.woff',s))
W=1080; BG=(15,15,15); WH=(241,241,241); GY=(170,170,170); PU=(164,139,255); YE=(255,214,64)
def isth(c): return '฀'<=c<='๿'
def runs(t):
    out=[]; 
    for c in t:
        k=isth(c) or (c==' ' and out and out[-1][0])
        if out and out[-1][0]==k: out[-1][1]+=c
        else: out.append([k,c])
    return out
def tw(d,t,ff): return sum(d.textlength(s,font=ff[0] if k else ff[1]) for k,s in runs(t))
def draw(d,xy,t,ff,fill):
    x,y=xy
    for k,s in runs(t):
        f=ff[0] if k else ff[1]; d.text((x,y+(0 if k else 2)),s,font=f,fill=fill); x+=d.textlength(s,font=f)
def wrap(d,t,ff,mw):
    lines=[];cur=''
    for ch in t:
        if tw(d,cur+ch,ff)>mw:
            k=cur.rfind(' ')
            if k>len(cur)*0.5: lines.append(cur[:k]); cur=cur[k+1:]+ch
            else: lines.append(cur); cur=ch
        else: cur+=ch
    lines.append(cur); return [l.strip() for l in lines]
C=[('ตัวร้ายบาคุกันทุกภาค TOP 8',[('av1','@suppachoklaoharoj227','15 ชั่วโมงที่ผ่านมา','เมื่อก่อนเคยมี เสียใจที่ขายมิวแทนเฮลิออสมืดใสขาเหล็กไปเมื่อ8-9ปีก่อน ยังเสียใจทุกวันนี้แต่ก็นะรู้ไรไม่เท่ารู้งี้')]),
   ('บาคุกัน ภาค 1 ตัวไหนแพงสุด',[('av2','@barldezaza','8 วันที่ผ่านมา','ตอนเด็กไปผมมีน้ะฟีนิกซ์เขียวอันดับ1อะ ไม่นึกว่าราคาจะขึ้นขนาดนี้พอผ่านมา20ปี'),('av3','@Introweird-g9l','4 วันที่ผ่านมา','ของปลอมครับ เค้าขายในเกาะ ซื้อเล่นกันตอนเด็กปลอมทั้งนั้น')]),
   ('Inside Bakugan EP3',[('av4','@Sommai5150','10 เดือนที่ผ่านมา','สมัยก่อนหน้ารร ลูกละ 50฿'),('av5','@Ttrspyk98','6 เดือนที่ผ่านมา','ของปลอมอ่ะดิลูกละ50 น็อตหัวแฉก')]),
]
H=1700; img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
gl=Image.new('L',(W,H),0); ImageDraw.Draw(gl).ellipse((150,-260,930,300),fill=120); gl=gl.filter(ImageFilter.GaussianBlur(110))
img.paste(Image.new('RGB',(W,H),(100,60,210)),(0,0),gl); d=ImageDraw.Draw(img)
b=Image.open('/mnt/user-data/uploads/Downloads/Bakumania footage/_top10/logo_badge.png').convert('RGBA').resize((96,96),Image.LANCZOS); img.paste(b,(40,34),b)
d.text((156,38),'ตัวอย่างคอมเมนต์จริง',font=ImageFont.truetype(KF+'Kanit-Bold.ttf',48),fill=YE)
d.text((158,98),'ปั่นแบบนี้แหละ! ยิ่งฮา ยิ่งมีลุ้น',font=ImageFont.truetype(KF+'Kanit-SemiBold.ttf',26),fill=PU)
fh=F(500,25); fb=F(400,31); fr=F(500,23); fv=ImageFont.truetype(KF+'Kanit-SemiBold.ttf',22)
y=168
def avatar(name,x,y,s):
    a=ImageOps.fit(Image.open(name+'.jpg').convert('RGB'),(s,s)); m=Image.new('L',(s,s),0); ImageDraw.Draw(m).ellipse((0,0,s-1,s-1),fill=255); img.paste(a,(x,y),m)
for vt,cs in C:
    y0=y; y+=16
    for j,(av,h,t,txt) in enumerate(cs):
        x=70 if j==0 else 150; s=64 if j==0 else 44
        avatar(av,x,y,s); tx=x+s+22; mw=1010-tx
        hw=tw(d,h,fh); draw(d,(tx,y-4),h+'  •  '+t,fh,GY)
        box=(int(tx-4),int(y-6),int(tx+hw+4),int(y+32)); reg=img.crop(box).resize((max(1,(box[2]-box[0])//14),2)).resize((box[2]-box[0],box[3]-box[1]),Image.NEAREST).filter(ImageFilter.GaussianBlur(3)); img.paste(reg,box[:2])
        ab=(x,y,x+s,y+s); ar=img.crop(ab).filter(ImageFilter.GaussianBlur(10)); img.paste(ar,ab[:2])
        ls=wrap(d,txt,fb,mw)
        for k,l in enumerate(ls): draw(d,(tx,y+34+k*44),l,fb,WH)
        y+=34+len(ls)*44+8
        draw(d,(tx,y),'ตอบกลับ',fr,GY); y+=44
    d.rounded_rectangle((44,y0,1036,y),22,outline=(60,60,70),width=2)
    vw=d.textlength('คลิป: '+vt,font=fv); d.rounded_rectangle((1036-vw-30,y0-16,1020,y0+16),16,fill=(40,30,70)); d.text((1036-vw-16,y0-15),'คลิป: '+vt,font=fv,fill=PU)
    y+=28
fk=ImageFont.truetype(KF+'Kanit-Bold.ttf',32)
img=img.crop((0,0,W,y)); d=ImageDraw.Draw(img); print(y+100)
img.save('cm_part.png')
