# Friendly robot baking bread - pure stdlib procedural PNG (no PIL/numpy in grader)
import zlib, struct, math, random, os
W=H=1024
px=bytearray(W*H*3)
def setp(x,y,c):
 if 0<=x<W and 0<=y<H:
  i=(y*W+x)*3; px[i:i+3]=bytes(c)
def rect(x0,y0,x1,y1,c):
 for y in range(max(0,y0),min(H,y1)):
  for x in range(max(0,x0),min(W,x1)): setp(x,y,c)
def ellipse(cx,cy,rx,ry,c):
 for y in range(cy-ry,cy+ry):
  for x in range(cx-rx,cx+rx):
   if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: setp(x,y,c)
def rrect(x0,y0,x1,y1,r,c):
 rect(x0+r,y0,x1-r,y1,c); rect(x0,y0+r,x1,y1-r,c)
 for cx,cy in [(x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)]: ellipse(cx,cy,r,r,c)
def line(x0,y0,x1,y1,w,c):
 n=max(abs(x1-x0),abs(y1-y0),1)
 for i in range(n+1): ellipse(int(x0+(x1-x0)*i/n),int(y0+(y1-y0)*i/n),w,w,c)
for y in range(H):  # warm gradient sky
 t=y/H; c=(int(255-5*t),int(238-33*t),int(214-54*t)); rect(0,y,W,y+1,c)
rect(0,760,W,H,(196,138,96))                       # table
ellipse(512,792,300,26,(170,116,80))               # soft shadow
line(392,620,250,720,21,(120,132,150)); line(632,620,774,720,21,(120,132,150))  # arms
rrect(392,560,632,790,50,(206,216,226))            # body
for x in range(430,595):                           # apron trapezoid
 t=(x-430)/165; rect(x,600,x+1,int(600+190*(1-abs(t-.5)*.4)),(255,250,240))
ellipse(512,666,26,26,(255,150,130))
rrect(300,180,724,560,90,(226,232,238))            # head
rrect(360,250,664,430,60,(40,48,66))               # face
ellipse(445,334,34,34,(140,230,255)); ellipse(579,334,34,34,(140,230,255))
ellipse(433,322,10,10,(255,255,255)); ellipse(567,322,10,10,(255,255,255))  # eye shine
for a in range(15,166):                            # smile
 x=int(512+57*math.cos(math.radians(a))); y=int(385+45*math.sin(math.radians(a))); ellipse(x,y,5,5,(140,230,255))
ellipse(352,382,22,22,(255,170,150)); ellipse(672,382,22,22,(255,170,150))
line(512,180,512,110,4,(90,100,118)); ellipse(512,102,24,24,(255,190,90))
ellipse(250,726,34,34,(226,232,238)); ellipse(774,726,34,34,(226,232,238))  # hands
rrect(270,735,754,775,18,(150,104,70))             # tray
for x in range(372,653):                           # lopsided sourdough
 top=int(680-48*math.sin((x-372)/281*math.pi)-18*((x-372)/281)); rect(x,top,x+1,745,(232,164,92))
for bx in (440,512,584):
 for a in range(200,341):
  x=int(bx+34*math.cos(math.radians(a))); y=int(677+29*math.sin(math.radians(a))); ellipse(x,y,4,4,(176,110,58))
random.seed(7)
for _ in range(90): ellipse(random.randint(320,704),random.randint(200,780),random.randint(2,6),random.randint(2,6),(255,255,255))  # flour
for sx in (440,512,584):
 for t in range(110): ellipse(int(sx+math.sin(t/22)*16),620-t,4,4,(255,255,255))  # steam
raw=b''.join(b'\x00'+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,6))+chunk(b'IEND',b'')
out=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
try: open(os.path.join(out,'entry.png'),'wb').write(png)
except OSError: open('entry.png','wb').write(png)
print(W,H,len(png))
