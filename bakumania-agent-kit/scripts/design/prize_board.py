import random, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
S=2; W,H=1080*S,1920*S
KF='/mnt/user-data/uploads/Downloads/Bakumania footage/_assets/fonts/'
FB=lambda s: ImageFont.truetype(KF+'Kanit-Bold.ttf',int(s*S)); FS=lambda s: ImageFont.truetype(KF+'Kanit-SemiBold.ttf',int(s*S))
SM='/mnt/user-data/uploads/Downloads/bakugan board /_sm/'
WH=(248,246,252); YE=(255,206,58); GOLD=(255,190,50); RED=(226,32,48); DK=(22,12,34)
P=lambda *v: tuple(int(round(x*S)) for x in v)
BX,BY=540,1085   # ball center
# ---------- background: purple/red rays from ball
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
cx,cy=BX*S,BY*S; ang=np.arctan2(yy-cy,xx-cx); r=np.hypot(xx-cx,yy-cy)
t=np.clip(yy/H,0,1)[...,None]
base=np.array((58,14,36),np.float32)*(1-t)+np.array((40,10,26),np.float32)*t   # BGR deep purple
ray=(np.sin(ang*22)>0).astype(np.float32)
base=base+ray[...,None]*np.array((40,14,30),np.float32)*np.clip(1-r/(H*0.9),0.25,1)[...,None]
glow=np.clip(1-r/(H*0.33),0,1)**2
base+=glow[...,None]*np.array((30,40,200),np.float32)*0.9
vg=np.clip(1.2-0.6*np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2)),0.45,1)[...,None]
bg=np.clip(base*vg,0,255).astype(np.uint8)
img=Image.fromarray(cv2.cvtColor(bg,cv2.COLOR_BGR2RGB))
rd=random.Random(5); dr=ImageDraw.Draw(img)
for _ in range(120):
  x,y=rd.uniform(0,W),rd.uniform(0,H); s=rd.choice([1,1,2,2,3])*S*0.8
  dr.ellipse((x-s,y-s,x+s,y+s),fill=(255,255,255) if rd.random()<0.6 else (210,190,255))

# ---- fill: anime drago head right + left, embers, hex outlines, diamonds
dg=cv2.imread('d04.jpg')[:,0:520]
def put_drago(flip,cxu,cyu,hu,alpha,mirror_fade):
  im=cv2.flip(dg,1) if flip else dg.copy(); sc=hu*S/360; im=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC); im=cv2.GaussianBlur(im,(0,0),2)
  h_,w_=im.shape[:2]; x0=int(cxu*S-w_/2); y0=int(cyu*S-h_/2)
  fx=np.clip(np.arange(w_)/(w_*0.5),0,1)**1.5; fx=fx if mirror_fade else fx[::-1]
  fy=np.clip(1-np.abs(np.arange(h_)-h_/2)/(h_/2),0,1)**0.8
  m=(fx[None,:]*fy[:,None]*alpha)
  global img
  arr=np.array(img).astype(np.float32); rgb=cv2.cvtColor(im,cv2.COLOR_BGR2RGB).astype(np.float32)
  xs,xe=max(x0,0),min(x0+w_,W); ys,ye=max(y0,0),min(y0+h_,H)
  mm=m[ys-y0:ye-y0,xs-x0:xe-x0][...,None]; arr[ys:ye,xs:xe]=rgb[ys-y0:ye-y0,xs-x0:xe-x0]*mm+arr[ys:ye,xs:xe]*(1-mm)
  img=Image.fromarray(np.clip(arr,0,255).astype(np.uint8))
put_drago(True,820,330,560,0.8,True)
dr=ImageDraw.Draw(img)
emb=random.Random(9)
for _ in range(90):
  x=emb.uniform(0,W); y=emb.uniform(H*0.12,H*0.72); s_=emb.uniform(1.5,4.5)*S
  dr.ellipse((x-s_,y-s_,x+s_,y+s_),fill=(255,emb.randint(120,200),60))
for (hx_,hy_,hr,col) in [(120,760,70,(140,110,255)),(980,250,60,(140,110,255)),(60,1250,40,(255,180,80)),(1030,1240,46,(140,110,255))]:
  pts=[((hx_+hr*math.cos(math.radians(60*k+30)))*S,(hy_+hr*math.sin(math.radians(60*k+30)))*S) for k in range(6)]
  dr.line(pts+[pts[0]],fill=col,width=int(2*S))
for (x,y,sz) in [(470,260,14),(1000,820,12),(40,880,12),(700,770,10)]:
  dr.polygon([P(x,y-sz*1.6),P(x+sz,y),P(x,y+sz*1.6),P(x-sz,y)],fill=(150,120,255))

def gl(box,col,rad,blur,a=1.0,ell=False):
  m=Image.new('L',(W,H),0); dd=ImageDraw.Draw(m)
  (dd.ellipse if ell else (lambda b,fill: dd.rounded_rectangle(b,rad,fill=fill)))(box,fill=int(255*a)); m=m.filter(ImageFilter.GaussianBlur(blur))
  img.paste(Image.new('RGB',(W,H),col),(0,0),m)
def tc(d,cx,y,t,f,fill,stroke=0,sf=(0,0,0)):
  w=d.textlength(t,font=f); d.text((cx-w/2,y),t,font=f,fill=fill,stroke_width=stroke,stroke_fill=sf)
def star(cx,cy,r,txt,f,rot=-12):
  n=16; pts=[(cx+(r if k%2==0 else r*0.78)*math.cos(math.radians(k*180/n+rot)),cy+(r if k%2==0 else r*0.78)*math.sin(math.radians(k*180/n+rot))) for k in range(2*n)]
  sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).polygon([(x+4*S,y+6*S) for x,y in pts],fill=170); sh=sh.filter(ImageFilter.GaussianBlur(6*S)); img.paste((0,0,0),(0,0),sh)
  d=ImageDraw.Draw(img); d.polygon(pts,fill=RED); d.line(pts+[pts[0]],fill=(255,214,110),width=int(3*S))
  tl=Image.new('RGBA',(int(r*2.4),int(r*1.2)),(0,0,0,0)); td=ImageDraw.Draw(tl); w=td.textlength(txt,font=f)
  td.text(((tl.width-w)/2,(tl.height-f.size*1.25)/2),txt,font=f,fill=WH,stroke_width=int(4*S),stroke_fill=(90,10,20))
  tl=tl.rotate(-rot,resample=Image.BICUBIC,expand=True); img.paste(tl,(int(cx-tl.width/2),int(cy-tl.height/2)),tl)
mini=Image.open('cut/emblem.png').convert('RGBA')

CARD=Image.open('/mnt/user-data/uploads/Downloads/s-l1200.jpg').convert('RGB').crop((80,80,850,1125))
def poster(w,h):
  w,h=int(w),int(h); my=int(h*0.76)
  art=ImageOps.fit(CARD,(w,my+int(h*0.06)),centering=(0.5,0.42)); im=Image.new('RGB',(w,h),(26,24,30)); im.paste(art,(0,0))
  dd=ImageDraw.Draw(im); dd.rectangle((0,my,w,h),fill=(26,24,30))
  for k in range(1,5):
    rr_=w*0.18*k; dd.ellipse((w/2-rr_,my+(h-my)*0.6-rr_*0.28,w/2+rr_,my+(h-my)*0.6+rr_*0.28),outline=(190,190,200),width=max(1,int(w/260)))
  dd.line((0,my,w,my),fill=(10,10,14),width=max(2,int(h/150)))
  return im
# ---------- slab frame that fits the item
def slab(cx,top,item,maxw,maxh,num,rim,big=False,photo=None):
  hh=(64 if big else 50) if maxw>200 else 34; pad=14 if maxw>200 else 7; bw=8 if big else (6 if maxw>200 else 4)
  if photo is not None: iw,ih=maxw-2*pad,maxh-hh-2*pad
  else:
    ar=item.width/item.height; ih=maxh-hh-2*pad; iw=ih*ar
    if iw>maxw-2*pad: iw=maxw-2*pad; ih=iw/ar
  fw=iw+2*pad; fh=hh+ih+2*pad; x0=cx-fw/2; y0=top
  box=P(x0,y0,x0+fw,y0+fh)
  gl(box,rim,int(22*S),(18 if big else 10)*S,0.75 if big else 0.5)
  d=ImageDraw.Draw(img)
  d.rounded_rectangle(box,int((20 if maxw>200 else 12)*S),fill=(244,242,250),outline=rim,width=int(bw*S))
  # header: logo box + number box
  hb=P(x0+pad,y0+pad*0.8,x0+fw-pad,y0+pad*0.8+hh-6)
  lw=(hb[3]-hb[1])*1.0
  d.rounded_rectangle((hb[0],hb[1],hb[0]+lw,hb[3]),int(6*S),fill=DK,outline=rim,width=int(2*S))
  m_=mini.resize((int(lw*0.9),int(lw*0.9)),Image.LANCZOS); img.paste(m_,(int(hb[0]+lw*0.05),int(hb[1]+lw*0.05)),m_)
  d=ImageDraw.Draw(img); nb=(hb[0]+lw+int(6*S),hb[1],hb[2],hb[3])
  d.rounded_rectangle(nb,int(6*S),fill=(255,255,255),outline=(30,20,40),width=int(3*S if maxw>200 else 2*S))
  fs_=(hb[3]-hb[1])/S*0.86; f1=FB(fs_*0.5); f2=FB(fs_)
  t1='No.'; w1=d.textlength(t1,font=f1); w2=d.textlength(str(num),font=f2); xc=(nb[0]+nb[2])/2-(w1+w2+4*S)/2
  d.text((xc,nb[1]+(nb[3]-nb[1])*0.44),t1,font=f1,fill=(20,14,30)); d.text((xc+w1+4*S,nb[1]-fs_*S*0.12),str(num),font=f2,fill=(20,14,30))
  # image area
  ib=P(x0+pad,y0+pad+hh,x0+pad+iw,y0+pad+hh+ih); iw_,ih_=ib[2]-ib[0],ib[3]-ib[1]
  ar_=np.zeros((ih_,iw_,3),np.float32); g=np.mgrid[0:ih_,0:iw_]; rr=np.hypot(g[1]-iw_/2,g[0]-ih_*0.55)/max(iw_,ih_)
  ar_[...]=np.array((70,30,110))*(1-rr[...,None])+np.array((20,10,34))*rr[...,None]
  panel=poster(iw_,ih_)
  if photo is not None: panel=ImageOps.fit(photo,(iw_,ih_),centering=(0.5,0.88))
  else:
    it=item.resize((int(iw_*0.94),int(ih_*0.94)),Image.LANCZOS); panel.paste(it,((iw_-it.width)//2,ih_-it.height-int(ih_*0.02)),it)
  mk=Image.new('L',(iw_,ih_),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,iw_-1,ih_-1),int(8*S),fill=255); img.paste(panel,ib[:2],mk)
  d=ImageDraw.Draw(img); d.rounded_rectangle(ib,int(8*S),outline=(200,196,215),width=int(2*S))
  return (x0,y0,x0+fw,y0+fh)
L=lambda n: Image.open('cut/'+n).convert('RGBA')
# ---------- header
d=ImageDraw.Draw(img)
tf=FB(150); txt='BAKUGAN'
tw=int(d.textlength(txt,font=tf))+60*S; th=int(200*S)
lay=Image.new('RGBA',(tw,th),(0,0,0,0)); ld=ImageDraw.Draw(lay)
ld.text((30*S,-10*S),txt,font=tf,fill=(40,20,70),stroke_width=int(16*S),stroke_fill=(18,8,30))
ld.text((30*S,-10*S),txt,font=tf,fill=(220,220,230),stroke_width=int(7*S),stroke_fill=(110,80,210))
# gradient on fill
mask=Image.new('L',lay.size,0); ImageDraw.Draw(mask).text((30*S,-10*S),txt,font=tf,fill=255)
gr=np.zeros((th,tw,3),np.uint8); g=np.linspace(0,1,th)[:,None]
gg=g[:,0]; stops=[(0,255),(0.38,238),(0.52,150),(0.60,205),(1.0,250)]
vals=np.interp(gg,[a for a,b in stops],[b for a,b in stops])[:,None]
gr[...,0]=np.clip(vals,0,255); gr[...,1]=np.clip(vals,0,255); gr[...,2]=np.clip(vals+12,0,255)
lay.paste(Image.fromarray(gr),(0,0),mask)
lay=lay.transform(lay.size,Image.AFFINE,(1,0.12,-14*S,0,1,0),resample=Image.BICUBIC)
img.paste(lay,(int(W/2-lay.width/2),int(18*S)),lay)
d=ImageDraw.Draw(img)
def chip(x,y,t,f,bgc,fg,out):
  w=d.textlength(t,font=f); h=f.size*1.5; d.rounded_rectangle((x,y,x+w+40*S,y+h),int(h/2),fill=bgc,outline=out,width=int(4*S)); d.text((x+20*S,y+f.size*0.12),t,font=f,fill=fg); return x+w+40*S
em=Image.open('cut/emblem.png').convert('RGBA'); em=em.resize((int(96*S),int(96*S*em.height/em.width)),Image.LANCZOS)
img.paste(em,(int(36*S),int(36*S)),em); img.paste(em,(W-int(36*S)-em.width,int(36*S)),em); d=ImageDraw.Draw(img)
chip(int(80*S),int(200*S),'19 HITS',FB(30),RED,WH,(255,230,230))
tc(d,W/2,int(207*S),'P R I Z E   B O A R D',FB(28),WH)
xr=W-int(80*S); f=FB(28); w=d.textlength('BY BAKU MANIA',font=f)
chip(int(xr-w-40*S),int(201*S),'BY BAKU MANIA',f,GOLD,(40,14,10),(255,240,180))
# ---------- main prizes
import random as _r
_g=_r.Random(2026); bins=[(int(1+i*180/19),int((i+1)*180/19)) for i in range(19)]; NUM=[_g.randint(a,b) for a,b in bins]; _g.shuffle(NUM)
p1=slab(262,270,L('IMG_5498_2_k.png'),420,600,NUM[0],GOLD,big=True)
p2=slab(640,440,L('IMG_5497_k.png'),262,430,NUM[1],(214,220,236))
p3=slab(912,440,L('IMG_5524_k.png'),262,430,NUM[2],(255,140,60))
p4=slab(172,930,L('IMG_5499_k.png'),300,380,NUM[3],(150,120,255))
p5=slab(915,830,L('IMG_5515.png' if False else 'IMG_5524_c.png'),1,1,0,(0,0,0)) if False else None
def metal(xu,yu,sc=1.0,rot=-8):
  f=FB(26*sc); t='METAL'; tw=int(ImageDraw.Draw(img).textlength(t,font=f)); w=tw+int(36*S*sc); h=int(46*S*sc)
  st=Image.new('RGBA',(w+20,h+20),(0,0,0,0)); sd=ImageDraw.Draw(st)
  g=np.linspace(0,1,h)[:,None]; v=np.interp(g[:,0],[0,0.45,0.55,1],[245,200,150,215])
  grad=np.zeros((h,w,4),np.uint8); grad[...,0]=v[:,None]; grad[...,1]=v[:,None]; grad[...,2]=np.clip(v[:,None]+10,0,255); grad[...,3]=255
  m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),int(10*S*sc),fill=255)
  gi=Image.fromarray(grad); st.paste(gi,(10,10),m)
  sd.rounded_rectangle((10,10,10+w-1,10+h-1),int(10*S*sc),outline=(40,30,60),width=int(3*S*sc))
  sd.text((10+(w-tw)/2,10+h*0.08),t,font=f,fill=(30,20,45))
  st=st.rotate(rot,resample=Image.BICUBIC,expand=True)
  sh=Image.new('L',st.size,0); sh.paste(st.split()[3],(0,0)); sh=sh.filter(ImageFilter.GaussianBlur(5*S))
  img.paste((0,0,0),(int(xu*S)+int(4*S),int(yu*S)+int(6*S)),sh.point(lambda v:int(v*0.6)))
  img.paste(st,(int(xu*S),int(yu*S)),st)
metal(p1[0]+20,p1[1]+90,1.15)
metal(p2[0]+12,p2[1]+68,0.9)
star((p1[2]-20)*S,(p1[3]-60)*S,95*S,'15,000',FB(42))
# ---------- ball
gl(P(BX-240,BY-240,BX+240,BY+240),(255,90,40),0,40*S,0.9,ell=True)
d=ImageDraw.Draw(img)
for rr_,wd,col in [(222,5,(255,200,90)),(236,2,(255,150,80))]:
  d.ellipse(P(BX-rr_,BY-rr_,BX+rr_,BY+rr_),outline=col,width=int(wd*S))
ball=L('ballart.png'); bd=int(400*S); ball=ball.resize((bd,int(ball.height*bd/ball.width)),Image.LANCZOS)
img.paste(ball,(int(BX*S-ball.width/2),int(BY*S-ball.height/2)),ball)
d=ImageDraw.Draw(img)
# plate across ball: price
pb=P(BX-225,BY+92,BX+225,BY+250); gl(pb,(0,0,0),int(30*S),12*S,0.6); d=ImageDraw.Draw(img)
d.rounded_rectangle(pb,int(30*S),fill=(24,12,36),outline=GOLD,width=int(5*S))
f1=FB(28); f2=FB(84); f3=FB(30)
t1='START'; t2='299'; t3='THB'
w1=d.textlength(t1,font=f1); w2=d.textlength(t2,font=f2); w3=d.textlength(t3,font=f3); x=BX*S-(w1+w2+w3+28*S)/2
d.text((x,int((BY+136)*S)),t1,font=f1,fill=WH)
d.text((x+w1+14*S,int((BY+86)*S)),t2,font=f2,fill=YE,stroke_width=int(3*S),stroke_fill=(90,20,20))
d.text((x+w1+w2+28*S,int((BY+136)*S)),t3,font=f3,fill=WH)
cp=P(BX-205,BY+198,BX+205,BY+238); d.rounded_rectangle(cp,int(20*S),fill=RED)
tc(d,BX*S,int((BY+199)*S),'180 GATE CARDS · STEPS UP · MAX 999',FB(22),WH)
# ---------- featured right (clear drago)
fx=slab(905,1000,None,290,360,0,(120,220,255),photo=Image.open(SM+'IMG_5515.JPG').convert('RGB')) if False else None
def packpanel(n,w,h):
  w,h=int(w*S),int(h*S); g=np.mgrid[0:h,0:w]; rr=np.hypot(g[1]-w/2,g[0]-h*0.55)/max(w,h)
  pn=poster(w,h)
  it=L(n+'_k.png'); f=min(w*0.92/it.width,h*0.92/it.height); it=it.resize((int(it.width*f),int(it.height*f)),Image.LANCZOS)
  pn.paste(it,((w-it.width)//2,h-it.height-int(h*0.03)),it); return pn
def guar(w,h):
  w,h=int(w*S),int(h*S); pn=poster(w,h).filter(ImageFilter.GaussianBlur(2)); dd=ImageDraw.Draw(pn)
  dd.rounded_rectangle((int(w*0.06),int(h*0.30),int(w*0.94),int(h*0.70)),int(10*S),fill=(30,12,40),outline=GOLD,width=int(3*S))
  f=FB(14.5); t='GUARANTEE'; tw=dd.textlength(t,font=f); dd.text(((w-tw)/2,h*0.345),t,font=f,fill=YE)
  f2=FB(15); t2='การันตี'; tw2=dd.textlength(t2,font=f2); dd.text(((w-tw2)/2,h*0.50),t2,font=f2,fill=WH)
  return pn
# ---------- others grid
loose=['IMG_5502','IMG_5503','IMG_5504','IMG_5505','IMG_5507','IMG_5508','IMG_5509','IMG_5510','IMG_5511','IMG_5512','IMG_5513','IMG_5514','IMG_5515']
packs=['IMG_5496','IMG_5495','IMG_5500','IMG_5494']
items=[('L',n) for n in loose]+[('P',n) for n in packs]
rr2=random.Random(13); rr2.shuffle(items); nums=rr2.sample(range(5,100),len(items))
keep=[i for i,(k,n) in enumerate(items) if n not in ('IMG_5494','IMG_5496')]; items=[items[i] for i in keep]; nums=[nums[i] for i in keep]
j=nums.index(21); items[0],items[j]=items[j],items[0]; nums[0],nums[j]=nums[j],nums[0]
i92=nums.index(92); i60=nums.index(60); it92=items.pop(i92); nums.pop(i92); items.insert(i60,it92); nums.insert(i60,92)
nums=NUM[4:4+len(items)]
# first item goes to right-middle slot as featured
fk,fn=items[0]
kw=dict(photo=Image.open(SM+fn+'.JPG').convert('RGB')) if fk=='L' else dict(photo=packpanel(fn,290-28,360-64-28))
p5=slab(908,930,L(fn+'_k.png') if fk=='P' else None,290,360,nums[0],(150,120,255),**kw)
for bx_,pr,ax in [(p2,'10,000',-40),(p3,'4,000',-62),(p4,'1,500',None),(p5,'1,000',-62)]:
  cxs=(bx_[0]+60) if ax is None else (bx_[2]+ax)
  star(cxs*S,(bx_[3]-30)*S,64*S,pr,FB(29))
rest=list(zip(items[1:],nums[1:]))
cols=8; tw_=122; th_=172; gx=(1080-cols*tw_)/(cols+1); y0=1338
for k,((kind,n),num) in enumerate(rest):
  r_,c_=divmod(k,cols); cnt=min(cols,len(rest)-r_*cols); off=(cols-cnt)*(tw_+gx)/2; x=gx+off+c_*(tw_+gx)+tw_/2; y=y0+r_*(th_+16)
  if kind=='L': slab(x,y,None,tw_,th_,num,(150,120,255),photo=Image.open(SM+n+'.JPG').convert('RGB'))
  elif kind=='G': slab(x,y,None,tw_,th_,num,GOLD,photo=guar(tw_-14,th_-34-14))
  else: slab(x,y,None,tw_,th_,num,(150,120,255),photo=packpanel(n,tw_-14,th_-34-14))
d=ImageDraw.Draw(img)
yb=y0+2*(th_+16)+16
gb=P(40,yb,1040,yb+186); gl(gb,(255,190,60),int(30*S),14*S,0.6); d=ImageDraw.Draw(img)
d.rounded_rectangle(gb,int(28*S),fill=(30,12,40),outline=GOLD,width=int(5*S))
pk=L('IMG_5494_c.png').rotate(0,expand=True); ph=int(250*S); pk=pk.resize((int(pk.width*ph/pk.height),ph),Image.LANCZOS)
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((int(64*S),int((yb-64)*S),int(70*S)+pk.width,int((yb-64)*S)+ph),int(8*S),fill=170); sh=sh.filter(ImageFilter.GaussianBlur(10*S)); img.paste((0,0,0),(0,0),sh)
img.paste(pk,(int(56*S),int((yb-72)*S)),pk); d=ImageDraw.Draw(img)
xt=int(62*S)+pk.width+int(26*S)
chip(xt,int((yb+30)*S),'NO EMPTY GATE',FB(40),GOLD,(40,14,10),(255,240,180))
d.text((xt,int((yb+98)*S)),'ไม่มีพลาด! การันตีซองการ์ดบาคุกัน',font=FB(42),fill=WH)
ex=W-int(60*S); f=FB(26); t='BY BAKUMANIA'; tw=d.textlength(t,font=f); d.text((ex-tw,int((yb+52)*S)),t,font=f,fill=YE)
print('bottom',yb+130)
img.save('board_v18.png'); img.crop((0,250*S,W,900*S)).resize((1080,650)).save('z17.jpg'); img.crop((300*S,1000*S,780*S,1350*S)).save('z15.png'); img.crop((0,1700*S,W,H)).resize((1080,220)).save('y14.jpg')
