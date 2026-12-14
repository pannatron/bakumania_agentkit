from PIL import Image, ImageDraw, ImageFont, ImageFilter
KF='/mnt/user-data/uploads/Downloads/Bakumania footage/_assets/fonts/'
fb=lambda s: ImageFont.truetype(KF+'Kanit-Bold.ttf',s); fs=lambda s: ImageFont.truetype(KF+'Kanit-SemiBold.ttf',s)
W,H=1080,1350; PU=(164,139,255); WH=(245,245,250); YE=(255,214,64); GR=(170,166,190)
img=Image.new('RGB',(W,H),(14,10,26))
gl=Image.new('L',(W,H),0); ImageDraw.Draw(gl).ellipse((120,-240,960,420),fill=130); gl=gl.filter(ImageFilter.GaussianBlur(120))
img.paste(Image.new('RGB',(W,H),(100,60,210)),(0,0),gl); d=ImageDraw.Draw(img)
b=Image.open('/mnt/user-data/uploads/Downloads/Bakumania footage/_top10/logo_badge.png').convert('RGBA').resize((96,96),Image.LANCZOS); img.paste(b,(40,34),b)
d.text((156,36),'ตัวอย่างการร่วมกิจกรรม',font=fb(50),fill=YE); d.text((158,98),'แคปคอมเมนต์ของคุณ แล้วมาลงใต้โพสต์แบบนี้!',font=fs(27),fill=PU)
def step(x,y,n,t):
    d.ellipse((x,y,x+52,y+52),fill=(230,40,70)); w=d.textlength(n,font=fb(32)); d.text((x+26-w/2,y+3),n,font=fb(32),fill=WH)
    d.text((x+68,y+4),t,font=fb(34),fill=WH)
step(70,172,'1','คอมเมนต์ในคลิป แล้ว "แคปหน้าจอ" ไว้')
# phone screenshot
card=Image.open('cm_part.png').crop((44,726,1040,1012))
pw=700; sc=(pw-40)/card.width; card=card.resize((pw-40,int(card.height*sc)),Image.LANCZOS)
px=(W-pw)//2; py=262; ph=card.height+170
d.rounded_rectangle((px,py,px+pw,py+ph),40,fill=(15,15,15),outline=(90,90,100),width=4)
d.rounded_rectangle((px+pw//2-60,py+14,px+pw//2+60,py+30),8,fill=(40,40,45))
# youtube bar
yx,yy=px+30,py+50; d.rounded_rectangle((yx,yy,yx+46,yy+32),9,fill=(255,0,0)); d.polygon([(yx+18,yy+9),(yx+18,yy+23),(yx+31,yy+16)],fill=WH)
d.text((yx+56,yy-2),'YouTube',font=fb(30),fill=WH)
d.text((px+30,py+96),'ความคิดเห็น',font=fs(26),fill=(200,200,200))
img.paste(card,(px+20,py+140)); d=ImageDraw.Draw(img)
# screenshot corner marks
m=24; L=60; col=YE; x0,y0,x1,y1=px-m,py-m,px+pw+m,py+ph+m; t=8
for (cx,cy,dx,dy) in [(x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)]:
    d.line((cx,cy,cx+dx*L,cy),fill=col,width=t); d.line((cx,cy,cx,cy+dy*L),fill=col,width=t)
# label
lt='ภาพแคปหน้าจอ'; f=fb(30); w=d.textlength(lt,font=f)
d.rounded_rectangle((x1-w-70,y0-26,x1-10,y0+26),26,fill=YE)
cx,cy=x1-w-48,y0; d.rounded_rectangle((cx-16,cy-10,cx+16,cy+13),5,fill=(20,14,30)); d.ellipse((cx-7,cy-5,cx+7,cy+9),fill=YE); d.rectangle((cx-6,cy-15,cx+4,cy-10),fill=(20,14,30))
d.text((x1-w-26,y0-22),lt,font=f,fill=(20,14,30))
# arrow
ay=py+ph+44; d.polygon([(W/2-34,ay),(W/2+34,ay),(W/2,ay+40)],fill=PU)
step(70,ay+56,'2','โพสต์รูปแคปนั้น ใต้โพสต์กิจกรรมนี้')
# fb comment mock
fy=ay+130; d.ellipse((90,fy,154,fy+64),fill=(80,90,120)); d.ellipse((108,fy+12,136,fy+38),fill=(160,170,200)); d.pieslice((96,fy+36,148,fy+86),180,360,fill=(160,170,200))
d.rounded_rectangle((170,fy,800,fy+92),28,fill=(48,44,64)); d.text((196,fy+8),'ชื่อของคุณ',font=fb(26),fill=WH); d.text((196,fy+44),'ร่วมกิจกรรมครับ ขอ Percival ด้วยนะแอด!',font=fs(26),fill=(225,222,235))
th=card.resize((420,int(card.height*420/card.width))); tx,ty=190,fy+106
d.rounded_rectangle((tx-6,ty-6,tx+426,ty+th.height+6),14,fill=(60,56,80)); img.paste(th,(tx,ty)); d=ImageDraw.Draw(img)
d.text((tx+450,ty+th.height//2-36),'← แนบรูปแคป',font=fb(34),fill=YE); d.text((tx+450,ty+th.height//2+8),'ในคอมเมนต์ใต้โพสต์',font=fs(26),fill=GR)
end=ty+th.height+30
fk=fb(34); t='ปิดรับ 13 ธ.ค. เวลา 08:00 น.'; w=d.textlength(t,font=fk)
d.rounded_rectangle((60,max(end,H-110),1020,max(end,H-110)+72),36,fill=(36,26,64),outline=PU,width=2); d.text(((W-w)/2,max(end,H-110)+10),t,font=fk,fill=WH)
print(end)
img.save('post3_how_to.png'); img.resize((540,675)).save('q3.jpg',quality=85)
