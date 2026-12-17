from PIL import Image,ImageDraw,ImageFilter
import numpy as np,os
W,H,SS=1024,1024,2
y=np.linspace(0,1,H*SS)[:,None]; c=np.zeros((H*SS,W*SS,3))
for i,(a,b) in enumerate(zip((255,238,214),(250,205,160))): c[:,:,i]=a+(b-a)*y
img=Image.fromarray(c.astype('uint8')); d=ImageDraw.Draw(img,'RGBA'); s=SS
d.rectangle([0,760*s,W*s,H*s],fill=(196,138,96,255))          # table
d.rounded_rectangle([300*s,180*s,724*s,560*s],90*s,fill=(226,232,238,255),outline=(90,100,118,255),width=8*s)  # head
d.rounded_rectangle([360*s,250*s,664*s,430*s],60*s,fill=(40,48,66,255))  # face screen
for ex in (445,579): d.ellipse([(ex-34)*s,300*s,(ex+34)*s,368*s],fill=(140,230,255,255))
d.arc([455*s,340*s,569*s,430*s],15,165,fill=(140,230,255,255),width=10*s)  # smile
for ex in (330,660): d.ellipse([ex*s,360*s,(ex+44)*s,404*s],fill=(255,170,150,180))  # cheeks
d.line([(512*s,180*s),(512*s,110*s)],fill=(90,100,118,255),width=8*s); d.ellipse([488*s,78*s,536*s,126*s],fill=(255,190,90,255))
d.rounded_rectangle([392*s,560*s,632*s,790*s],50*s,fill=(206,216,226,255),outline=(90,100,118,255),width=8*s)  # body
d.polygon([(430*s,600*s),(594*s,600*s),(560*s,790*s),(464*s,790*s)],fill=(255,250,240,255))  # apron
d.ellipse([486*s,640*s,538*s,692*s],fill=(255,150,130,255))
for x0,x1 in [(392,250),(632,774)]:  # arms to tray
 d.line([(x0*s,620*s),(x1*s,720*s)],fill=(120,132,150,255),width=42*s)
 d.ellipse([(x1-34)*s,692*s,(x1+34)*s,760*s],fill=(226,232,238,255),outline=(90,100,118,255),width=6*s)
d.rounded_rectangle([270*s,735*s,754*s,775*s],18*s,fill=(150,104,70,255))  # tray
d.polygon([(372*s,745*s),(372*s,680*s),(470*s,632*s),(600*s,648*s),(652*s,700*s),(652*s,745*s)],fill=(232,164,92,255),outline=(176,110,58,255))  # lopsided sourdough
for bx in (440,512,584): d.arc([(bx-34)*s,648*s,(bx+34)*s,706*s],200,340,fill=(176,110,58,255),width=8*s)
import random; random.seed(7)
for _ in range(90):  # flour dust on head, apron and table
 fx=random.uniform(320,704)*s; fy=random.uniform(200,780)*s; r=random.uniform(2,6)*s
 d.ellipse([fx-r,fy-r,fx+r,fy+r],fill=(255,255,255,150))
for sx in (440,512,584):  # steam curls
 pts=[(sx*s+np.sin(t/22)*16*s,(620-t)*s) for t in range(0,110,4)]; d.line(pts,fill=(255,255,255,190),width=9*s)
img=img.filter(ImageFilter.GaussianBlur(1)).resize((W,H),Image.LANCZOS)
try:
 os.makedirs('/output',exist_ok=True); img.save('/output/entry.png')
except OSError:
 img.save('entry.png')
print(img.size)
