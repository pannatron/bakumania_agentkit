from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
KF='/mnt/user-data/uploads/Downloads/Bakumania footage/_assets/fonts/'
FB=lambda s: ImageFont.truetype(KF+'Kanit-Bold.ttf',int(s)); FS=lambda s: ImageFont.truetype(KF+'Kanit-SemiBold.ttf',int(s))
W,H=720,1040; WH=(248,246,252); YE=(255,206,58); GOLD=(255,190,50); RED=(226,32,48); PU=(150,120,255)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); r=np.hypot(xx-W/2,yy-H*0.3)/H
bg=np.zeros((H,W,3),np.float32); bg[...]=np.array((26,12,42))*(1-np.clip(r,0,1)[...,None])+np.array((12,6,20))*np.clip(r,0,1)[...,None]
img=Image.fromarray(np.clip(bg,0,255).astype(np.uint8)); d=ImageDraw.Draw(img)
d.rounded_rectangle((6,6,W-7,H-7),28,outline=PU,width=4)
em=Image.open('cut/emblem.png').convert('RGBA'); em=em.resize((70,int(70*em.height/em.width)),Image.LANCZOS); img.paste(em,(30,26),em)
d.text((114,22),'BAKUGAN',font=FB(56),fill=(225,225,235),stroke_width=3,stroke_fill=(110,80,210))
d.text((116,92),'PRIZE BOARD · 19 HITS',font=FB(24),fill=PU)
big=[(117,'15,000','METAL'),(172,'10,000','METAL'),(75,'4,000',''),(94,'1,500',''),(166,'1,000','')]
y=150
for i,(n,p,tag) in enumerate(big):
  col=GOLD if i==0 else (214,220,236) if i==1 else (255,140,60) if i==2 else PU
  d.rounded_rectangle((30,y,W-30,y+76),20,fill=(34,18,50),outline=col,width=4)
  d.text((52,y+6),'No.',font=FB(26),fill=WH); d.text((104,y-14),str(n),font=FB(64),fill=col)
  if tag:
    tw=d.textlength(tag,font=FB(20)); d.rounded_rectangle((260,y+24,260+tw+24,y+54),12,fill=(210,212,222)); d.text((272,y+25),tag,font=FB(20),fill=(30,20,45))
  pw=d.textlength(p,font=FB(44)); d.text((W-52-pw,y+6),p,font=FB(44),fill=YE)
  y+=90
d.text((32,y+4),'รางวัลย่อย 14 ช่อง',font=FB(30),fill=WH); y+=56
small=sorted([27,153,15,82,124,112,51,39,66,37,102,144,2,142])
cols=5; cw=(W-60-(cols-1)*12)/cols
for k,n in enumerate(small):
  r_,c_=divmod(k,cols); x=30+c_*(cw+12); yy_=y+r_*84
  d.rounded_rectangle((x,yy_,x+cw,yy_+72),16,fill=(244,242,250),outline=PU,width=3)
  t=str(n); f=FB(44); tw=d.textlength(t,font=f); f2=FB(18); tw2=d.textlength('No.',font=f2)
  x0=x+(cw-(tw2+4+tw))/2; d.text((x0,yy_+30),'No.',font=f2,fill=(60,50,80)); d.text((x0+tw2+4,yy_+2),t,font=f,fill=(20,14,30))
y=y+3*84+14
d.rounded_rectangle((30,y,W-30,y+62),20,fill=(30,12,40),outline=GOLD,width=3)
t='ช่องอื่น · การันตีซองการ์ดบาคุกัน'; tw=d.textlength(t,font=FB(28)); d.text(((W-tw)/2,y+10),t,font=FB(28),fill=WH)
print(y+62)
img=img.crop((0,0,W,y+62+30)); d=ImageDraw.Draw(img); d.rounded_rectangle((6,6,W-7,img.height-7),28,outline=PU,width=4)
img.save('board_numbers.png')
