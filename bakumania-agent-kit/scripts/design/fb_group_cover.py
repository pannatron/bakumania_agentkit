import cv2, numpy as np, glob, random
W,H=1640,856
DALPHA=0.5
base=cv2.imread('/mnt/user-data/uploads/b9a123b7-image.png'); base=cv2.resize(base,(W,H),interpolation=cv2.INTER_AREA)
mk=np.zeros((H,W),np.uint8); cv2.rectangle(mk,(150,238),(510,612),255,-1); cv2.rectangle(mk,(592,516),(1132,578),255,-1)
small=cv2.resize(base,(W//4,H//4)); ms=cv2.resize(mk,(W//4,H//4),interpolation=cv2.INTER_NEAREST)
fill=cv2.resize(cv2.inpaint(small,ms,9,cv2.INPAINT_TELEA),(W,H),interpolation=cv2.INTER_CUBIC)
fill=cv2.GaussianBlur(fill,(0,0),6)
base[mk>0]=fill[mk>0]
S=0.8; C=(820,440); C2=(820,470)
P=lambda x,y:(int((x-C[0])*S+C2[0]),int((y-C[1])*S+C2[1]))
big=cv2.GaussianBlur(cv2.resize(base,(W//8,H//8)),(0,0),3); big=cv2.resize(big,(W,H))
M=np.float32([[S,0,C2[0]-C[0]*S],[0,S,C2[1]-C[1]*S]])
sm=cv2.warpAffine(base,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0))
msk=cv2.warpAffine(np.full((H,W),255,np.uint8),M,(W,H)); msk=cv2.GaussianBlur(msk,(0,0),8).astype(np.float32)[...,None]/255
base=(sm*msk+big*(1-msk)).astype(np.uint8)
fs=sorted(glob.glob('/mnt/user-data/uploads/Downloads/Bakumania footage/cover_*_16x9.jpg')); random.seed(7); random.shuffle(fs)
CW,CH=2600,1800; col=np.zeros((CH,CW,3),np.uint8)
tw,th,g=440,248,14; i=0
for r in range(CH//(th+g)+1):
  off=(r%2)*(tw//2)
  for c in range(-1,CW//(tw+g)+1):
    im=cv2.resize(cv2.imread(fs[i%len(fs)]),(tw,th),interpolation=cv2.INTER_AREA); i+=1
    x=c*(tw+g)+off; y=r*(th+g)
    x0,y0=max(x,0),max(y,0); x1,y1=min(x+tw,CW),min(y+th,CH)
    if x1>x0 and y1>y0: col[y0:y1,x0:x1]=im[y0-y:y1-y,x0-x:x1-x]
M=cv2.getRotationMatrix2D((CW/2,CH/2),-10,1.0); col=cv2.warpAffine(col,M,(CW,CH))
col=col[(CH-H)//2:(CH-H)//2+H,(CW-W)//2:(CW-W)//2+W]
# desaturate + purple tint
gray=cv2.cvtColor(col,cv2.COLOR_BGR2GRAY); gray3=cv2.merge([gray]*3)
col=cv2.addWeighted(col,0.45,gray3,0.55,0)
tint=np.full_like(col,(200,90,120))  # BGR purple
col=cv2.addWeighted(col,0.75,tint,0.25,0)
col=cv2.GaussianBlur(col,(0,0),1.8)
# fade mask: stronger at edges / around, weaker behind text block
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
m=0.27*np.ones((H,W),np.float32)
cx,cy=1020,460; d=np.sqrt(((xx-cx)/620)**2+((yy-cy)/330)**2)
m*=np.clip(0.35+0.65*(d-0.4),0.35,1.0)   # dim center-text area
m*=np.clip(1-((yy-H*0.5)/(H*0.75))**2,0.5,1)
bg=(col.astype(np.float32)*m[...,None]).astype(np.uint8)
# big anime Drago, right side
d=cv2.imread('/mnt/user-data/uploads/Downloads/Bakumania footage/_assets/fbdrago/d04.jpg')[:,0:500]
d=cv2.flip(d,1); sc=H*1.02/360; d=cv2.resize(d,(int(500*sc),int(360*sc)),interpolation=cv2.INTER_CUBIC)[:H]
X0=880; dw=min(d.shape[1],W-X0); d=d[:,:dw]
xs=np.arange(dw,dtype=np.float32); ramp=np.clip(xs/(dw*0.5),0,1)**1.6
ys=np.arange(H,dtype=np.float32); vr=np.clip(1.15-np.abs(ys-H*0.45)/(H*0.6),0,1)
am=(ramp[None,:]*vr[:,None])[...,None]
dg=cv2.cvtColor(d,cv2.COLOR_BGR2GRAY); d=cv2.addWeighted(d,0.85,cv2.merge([dg]*3),0.15,0)
sub=bg[:,X0:X0+dw].astype(np.float32)*(1-am*0.85)
bg[:,X0:X0+dw]=np.clip(sub+d.astype(np.float32)*am*DALPHA,0,255).astype(np.uint8)
out=np.maximum(base,bg)
# subtle vignette
v=np.clip(1.08-0.35*np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2),0.7,1)[...,None]
out=np.clip(out.astype(np.float32)*v,0,255).astype(np.uint8)
# keep text/logo crisp: re-max with base
out=np.maximum(out,(base.astype(np.float32)*0.98).astype(np.uint8))

# glow + round badge
cx,cy=P(330,425); D=int(400*S)
glow=np.zeros((H,W,3),np.uint8); cv2.circle(glow,(cx,cy),D//2+6,(255,90,130),-1,cv2.LINE_AA)
glow=cv2.GaussianBlur(cv2.resize(glow,(W//4,H//4)),(0,0),9); glow=cv2.resize(glow,(W,H))
out=cv2.add(out,(glow*0.55).astype(np.uint8))
b=cv2.imread('/mnt/user-data/uploads/Downloads/Bakumania footage/_top10/logo_badge.png',cv2.IMREAD_UNCHANGED)
b=cv2.resize(b,(D,D),interpolation=cv2.INTER_AREA); a=b[...,3:4].astype(np.float32)/255
x0,y0=cx-D//2,cy-D//2; roi=out[y0:y0+D,x0:x0+D].astype(np.float32)
out[y0:y0+D,x0:x0+D]=(b[...,:3]*a+roi*(1-a)).astype(np.uint8)
cv2.imwrite('baku_fb_group_cover.png',out); cv2.imwrite('prev.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,85])

from PIL import Image, ImageDraw, ImageFont
F='/mnt/user-data/uploads/Downloads/Bakumania footage/_assets/fonts/'
img=Image.open('baku_fb_group_cover.png').convert('RGB'); dr=ImageDraw.Draw(img)
WH=(240,240,248); PU=(164,139,255); LG=(200,196,220)
f1=ImageFont.truetype(F+'Kanit-SemiBold.ttf',40)
# multilingual line
fl=ImageFont.truetype(F+'Kanit-SemiBold.ttf',23)
CJ='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
fc=ImageFont.truetype(CJ,22,index=2); fj=ImageFont.truetype(CJ,22,index=0)
items=[[('爆丸',fc),(' 买卖 ',fc),('·',fl),(' 交换',fc)],[('Mua · Bán · Trao đổi',fl)],[('爆丸',fj),(' 売買 ',fj),('·',fl),(' 交換',fj)],[('Buy · Sell · Trade',fl)]]
x,y=P(601,528)
for i,segs in enumerate(items):
  if i:
    cx=x+14; cy=y+17; dr.polygon([(cx,cy-6),(cx+6,cy),(cx,cy+6),(cx-6,cy)],fill=PU); x+=28
  for t,f in segs:
    dr.text((x,y+(1 if f is fl else 1)),t,font=f,fill=LG); x+=dr.textlength(t,font=f)
print('end x',x)
img.save('baku_fb_group_cover.png'); img.save('prev.jpg',quality=88)
