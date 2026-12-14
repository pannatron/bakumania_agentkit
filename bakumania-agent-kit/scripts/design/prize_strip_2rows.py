import random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
KF='/mnt/user-data/uploads/Downloads/Bakumania footage/_assets/fonts/'
FB=lambda s: ImageFont.truetype(KF+'Kanit-Bold.ttf',int(s))
SM='/mnt/user-data/uploads/Downloads/bakugan board /_sm/'
CARD=Image.open('/mnt/user-data/uploads/Downloads/s-l1200.jpg').convert('RGB').crop((80,80,850,1125))
# reproduce mapping
loose=['IMG_5502','IMG_5503','IMG_5504','IMG_5505','IMG_5507','IMG_5508','IMG_5509','IMG_5510','IMG_5511','IMG_5512','IMG_5513','IMG_5514','IMG_5515']
packs=['IMG_5496','IMG_5495','IMG_5500','IMG_5494']
items=[('L',n) for n in loose]+[('P',n) for n in packs]
rr2=random.Random(13); rr2.shuffle(items); nums=rr2.sample(range(5,100),len(items))
keep=[i for i,(k,n) in enumerate(items) if n not in ('IMG_5494','IMG_5496')]; items=[items[i] for i in keep]; nums=[nums[i] for i in keep]
j=nums.index(21); items[0],items[j]=items[j],items[0]; nums[0],nums[j]=nums[j],nums[0]
i92=nums.index(92); i60=nums.index(60); it92=items.pop(i92); nums.pop(i92); items.insert(i60,it92); nums.insert(i60,92)
_g=random.Random(2026); bins=[(int(1+i*180/19),int((i+1)*180/19)) for i in range(19)]; NUM=[_g.randint(a,b) for a,b in bins]; _g.shuffle(NUM)
nums=NUM[4:4+len(items)]
E=[(NUM[0],'K','IMG_5498_2','15,000',(255,190,50)),(NUM[1],'K','IMG_5497','10,000',(214,220,236)),(NUM[2],'K','IMG_5524','4,000',(255,140,60)),(NUM[3],'K','IMG_5499','1,500',(150,120,255)),(nums[0],items[0][0],items[0][1],'1,000',(150,120,255))]
for (k,n),num in zip(items[1:],nums[1:]): E.append((num,k,n,None,(150,120,255)))
E.sort(key=lambda e:e[0]); print([(e[0],e[2]) for e in E])
def panel(kind,n,w,h):
  if kind=='L': return ImageOps.fit(Image.open(SM+n+'.JPG').convert('RGB'),(w,h),centering=(0.5,0.88))
  my=int(h*0.76); im=Image.new('RGB',(w,h),(26,24,30)); im.paste(ImageOps.fit(CARD,(w,my+int(h*0.06)),centering=(0.5,0.42)),(0,0)); ImageDraw.Draw(im).rectangle((0,my,w,h),fill=(26,24,30))
  it=Image.open(f'cut/{n}_k.png').convert('RGBA'); f=min(w*0.92/it.width,h*0.92/it.height); it=it.resize((int(it.width*f),int(it.height*f)),Image.LANCZOS)
  im.paste(it,((w-it.width)//2,h-it.height-int(h*0.03)),it); return im
tw,ih,gap,pad=104,70,10,20; th=ih+58; cols=10
rows=2; W=pad*2+cols*tw+(cols-1)*gap; H=pad*2+rows*th+(rows-1)*24+10
img=Image.new('RGB',(W,H),(16,8,26)); d=ImageDraw.Draw(img)
d.rounded_rectangle((3,3,W-4,H-4),20,outline=(150,120,255),width=4)
for i,(num,kind,n,price,col) in enumerate(E):
  r_,c_=divmod(i,cols); cnt=min(cols,len(E)-r_*cols); off=(cols-cnt)*(tw+gap)/2
  x=pad+off+c_*(tw+gap); y=pad+10+r_*(th+24)
  bw=5 if price else 3
  d.rounded_rectangle((x,y,x+tw,y+th),12,fill=(244,242,250),outline=col,width=bw)
  p=panel(kind,n,tw-12,ih); m=Image.new('L',p.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),8,fill=255); img.paste(p,(int(x+6),int(y+6)),m)
  t=str(num); f=FB(40); f2=FB(15); w1=d.textlength('No.',font=f2); w2=d.textlength(t,font=f); x0=x+(tw-(w1+3+w2))/2
  d.text((x0,y+ih+28),'No.',font=f2,fill=(60,50,80)); d.text((x0+w1+3,y+ih+2),t,font=f,fill=(20,14,30))
  if price:
    f3=FB(17); pw=d.textlength(price,font=f3); d.rounded_rectangle((x+tw/2-pw/2-8,y-12,x+tw/2+pw/2+8,y+12),11,fill=(226,32,48),outline=(255,214,110),width=2)
    d.text((x+tw/2-pw/2,y-12),price,font=f3,fill=(255,255,255))
img.save('board_strip2.png'); print(img.size)
