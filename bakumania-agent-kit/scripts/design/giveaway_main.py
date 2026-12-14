from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
F='/mnt/user-data/uploads/Downloads/Bakumania footage/_assets/fonts/'
fb=lambda s: ImageFont.truetype(F+'Kanit-Bold.ttf',s); fs=lambda s: ImageFont.truetype(F+'Kanit-SemiBold.ttf',s)
W,H=1080,1350
PU=(164,139,255); WH=(245,245,250); YE=(255,214,64); GR=(190,186,210)
# background: dark purple gradient + blurred hero photo
bgp=Image.open('/mnt/user-data/uploads/1e417e94-image.jpg').convert('RGB')
bg=ImageOps.fit(bgp,(W,H)).filter(ImageFilter.GaussianBlur(40))
dark=Image.new('RGB',(W,H),(14,10,26)); bg=Image.blend(bg,dark,0.86)
img=bg.copy(); d=ImageDraw.Draw(img)
# top glow
gl=Image.new('L',(W,H),0); ImageDraw.Draw(gl).ellipse((140,180,940,820),fill=150); gl=gl.filter(ImageFilter.GaussianBlur(120))
img.paste(Image.new('RGB',(W,H),(110,70,230)),(0,0),gl)
d=ImageDraw.Draw(img)
def ctext(y,t,f,fill,stroke=0,sf=(0,0,0)):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill,stroke_width=stroke,stroke_fill=sf)
# badge
b=Image.open('/mnt/user-data/uploads/Downloads/Bakumania footage/_top10/logo_badge.png').convert('RGBA').resize((120,120),Image.LANCZOS)
img.paste(b,(40,34),b)
d.text((176,52),'BAKU MANIA',font=fb(40),fill=WH); d.text((178,100),'GIVEAWAY · 12–13 ธ.ค.',font=fs(24),fill=PU)
kt='กิจกรรม BAKU MANIA'; kf=fs(30); kw=d.textlength(kt,font=kf)
d.rounded_rectangle((W/2-kw/2-28,160,W/2+kw/2+28,210),25,fill=(230,40,70)); d.text((W/2-kw/2,164),kt,font=kf,fill=WH)
ctext(204,'แจกบาคุกัน 4 ตัว!',fb(88),YE,5,(40,20,70))
ctext(316,'Tặng miễn phí 4 Bakugan!',fb(40),WH,3,(40,20,70))
# hero photo
def card(path,box,r,border,bw):
    x0,y0,x1,y1=box; ph=ImageOps.fit(Image.open(path).convert('RGB'),(x1-x0,y1-y0),centering=(0.5,0.72))
    m=Image.new('L',ph.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,ph.size[0]-1,ph.size[1]-1),r,fill=255)
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x0-10,y0-10,x1+10,y1+10),r+10,fill=200); sh=sh.filter(ImageFilter.GaussianBlur(22))
    img.paste(Image.new('RGB',(W,H),border),(0,0),sh)
    img.paste(ph,(x0,y0),m); ImageDraw.Draw(img).rounded_rectangle(box,r,outline=border,width=bw)
card('/mnt/user-data/uploads/1e417e94-image.jpg',(50,410,630,990),34,PU,6)
ps=['/mnt/user-data/uploads/13a5094e-image.jpg','/mnt/user-data/uploads/aebcf22a-image.jpg','/mnt/user-data/uploads/f03d0af7-image.jpg']
for i,p in enumerate(ps):
    y=410+i*198; card(p,(664,y,1030,y+184),22,(120,100,200),3)
d=ImageDraw.Draw(img)
def pill(cx,y,t,f,bgc,fg,pad=26,h=None):
    w=d.textlength(t,font=f); h=h or f.size+22
    d.rounded_rectangle((cx-w/2-pad,y,cx+w/2+pad,y+h),h//2,fill=bgc); d.text((cx-w/2,y+(h-f.size)/2-f.size*0.18),t,font=f,fill=fg)
pill(340,382,'รางวัลใหญ่ 1 รางวัล',fs(28),(230,40,70),WH)
pill(847,382,'สุ่มแจก 3 รางวัล',fs(28),(90,70,170),WH)
pill(340,958,'Percival Spin · หมุนได้!',fb(34),YE,(20,14,30),pad=28,h=62)
for i in range(3):
    y=410+i*198; d.rounded_rectangle((678,y+142,760,y+174),16,fill=(20,14,30)); d.text((690,y+141),'#'+str(i+2),font=fb(24),fill=YE)
ctext(1045,'Percival Spin สำหรับ 1 คอมเมนต์ที่โดนใจแอดมินที่สุด · อีก 3 ตัวสุ่มแจก',fs(26),WH)
def ic_yt(x,y,h):
    w=int(h*1.42); d.rounded_rectangle((x,y,x+w,y+h),int(h*0.28),fill=(255,0,0))
    cx,cy=x+w/2+2,y+h/2; t=h*0.24; d.polygon([(cx-t,cy-t*1.15),(cx-t,cy+t*1.15),(cx+t*1.25,cy)],fill=(255,255,255)); return w
def ic_tt(x,y,h):
    d.rounded_rectangle((x,y,x+h,y+h),int(h*0.24),fill=(0,0,0))
    def note(dx,dy,col):
        sx=x+h*0.52+dx; top=y+h*0.18+dy; bot=y+h*0.66+dy; sw=max(2,h*0.11); r=h*0.15
        d.rectangle((sx,top,sx+sw,bot),fill=col)
        d.ellipse((sx+sw-2*r-sw*0.2-r*0.9,bot-r*1.2,sx+sw-sw*0.2+r*0.2-r*0.9,bot+r*0.8),outline=col,width=int(sw))
        d.arc((sx+sw-h*0.02,top-h*0.02,sx+sw+h*0.26,top+h*0.26),180,270,fill=col,width=int(sw))
    note(-2,-2,(37,244,238)); note(2,2,(254,44,85)); note(0,0,(255,255,255)); return h
f=fs(26); y0=1082; ih=32
parts=[('t','1. คอมเมนต์คลิปไหนก็ได้ของช่อง BAKU MANIA บน '),('tt',None),('t',' TikTok  หรือ  '),('yt',None),('t',' YouTube')]
tot=sum(d.textlength(p,font=f) if k=='t' else (ih if k=='tt' else int(ih*1.42)) for k,p in parts)
x=(W-tot)/2
for k,p in parts:
    if k=='t': d.text((x,y0),p,font=f,fill=GR); x+=d.textlength(p,font=f)
    elif k=='tt': x+=ic_tt(int(x),y0+3,ih)
    else: x+=ic_yt(int(x),y0+3,ih)

ctext(1124,'2. แคปคอมเมนต์มาลงใต้โพสต์นี้ด้วยนะ!',fb(32),YE,3,(40,20,70))
fk=fb(36); t='ปิดรับคอมเมนต์ 13 ธ.ค. เวลา 08:00 น.'; w=d.textlength(t,font=fk)
d.rounded_rectangle((60,1190,1020,1266),38,fill=(36,26,64),outline=PU,width=2); d.text(((W-w)/2,1201),t,font=fk,fill=WH)
img.save('post1_giveaway.png'); img.resize((540,675)).save('q1.jpg',quality=85)
