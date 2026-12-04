import os,struct,zlib,math
W=H=1024
px=bytearray(W*H*3)
def P(x,y,c):
 x=int(x);y=int(y)
 if 0<=x<W and 0<=y<H:
  i=(y*W+x)*3;px[i:i+3]=bytes(c)
def R(x,y,w,h,c):
 x=int(x);y=int(y);w=int(w);h=int(h)
 for yy in range(max(0,y),min(H,y+h)):
  for xx in range(max(0,x),min(W,x+w)):
   i=(yy*W+xx)*3;px[i:i+3]=bytes(c)
def C(cx,cy,r,c):
 cx=int(cx);cy=int(cy);r=int(r)
 for dy in range(-r,r+1):
  dx=int(math.sqrt(max(0,r*r-dy*dy)));R(cx-dx,cy+dy,dx*2+1,1,c)
def T(x0,y0,x1,y1,x2,y2,c):
 pts=sorted([(int(y0),int(x0)),(int(y1),int(x1)),(int(y2),int(x2))])
 (ya,xa),(yb,xb),(yc,xc)=pts
 def ed(xa,ya,xb,yb,y):return xa+(xb-xa)*(y-ya)/(yb-ya) if yb!=ya else xa
 for y in range(ya,yc+1):
  xl=ed(xa,ya,xb,yb,y) if y<yb else ed(xb,yb,xc,yc,y)
  xr=ed(xa,ya,xc,yc,y)
  if xl>xr:xl,xr=xr,xl
  R(int(xl),y,int(xr)-int(xl)+1,1,c)
def save():
 o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(o,exist_ok=True)
 raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
 def ch(t,d):return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
 open(os.path.join(o,"entry.png"),"wb").write(b"\x89PNG\r\n\x1a\n"+ch(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))+ch(b"IDAT",zlib.compress(raw))+ch(b"IEND",b""))
F={}
F['A']=[14,17,17,31,17,17,17]
F['B']=[30,17,17,30,17,17,30]
F['C']=[14,17,16,16,16,17,14]
F['D']=[28,18,17,17,17,18,28]
F['E']=[31,16,16,30,16,16,31]
F['F']=[31,16,16,30,16,16,16]
F['G']=[14,17,16,23,17,17,15]
F['H']=[17,17,17,31,17,17,17]
F['I']=[14,4,4,4,4,4,14]
F['J']=[7,2,2,2,2,18,12]
F['K']=[17,18,20,24,20,18,17]
F['L']=[16,16,16,16,16,16,31]
F['M']=[17,27,21,21,17,17,17]
F['N']=[17,25,21,19,17,17,17]
F['O']=[14,17,17,17,17,17,14]
F['P']=[30,17,17,30,16,16,16]
F['Q']=[14,17,17,17,21,18,13]
F['R']=[30,17,17,30,20,18,17]
F['S']=[15,16,16,14,1,1,30]
F['T']=[31,4,4,4,4,4,4]
F['U']=[17,17,17,17,17,17,14]
F['V']=[17,17,17,17,17,10,4]
F['W']=[17,17,17,21,21,21,10]
F['X']=[17,17,10,4,10,17,17]
F['Y']=[17,17,10,4,4,4,4]
F['Z']=[31,1,2,4,8,16,31]
F['0']=[14,17,19,21,25,17,14]
F['1']=[4,12,4,4,4,4,14]
F['2']=[14,17,1,6,8,16,31]
F['3']=[31,2,4,2,1,17,14]
F['4']=[2,6,10,18,31,2,2]
F['5']=[31,16,30,1,1,17,14]
F['6']=[6,8,16,30,17,17,14]
F['7']=[31,1,2,4,8,8,8]
F['8']=[14,17,17,14,17,17,14]
F['9']=[14,17,17,15,1,2,12]
F[' ']=[0,0,0,0,0,0,0]
F['.']=[0,0,0,0,0,12,12]
F[',']=[0,0,0,0,12,4,8]
F[':']=[0,12,12,0,12,12,0]
F[';']=[0,12,12,0,12,4,8]
F['-']=[0,0,0,14,0,0,0]
F['/']=[1,2,2,4,8,8,16]
F['(']=[2,4,8,8,8,4,2]
F[')']=[8,4,2,2,2,4,8]
F["'"]=[4,4,8,0,0,0,0]
F['&']=[12,18,20,8,21,18,13]
F['\u00b7']=[0,0,0,0,12,12,0]
F['\u2014']=[0,0,0,31,0,0,0]
F['+']=[0,4,4,31,4,4,0]
F['%']=[25,26,2,4,8,11,19]
F['!']=[4,4,4,4,4,0,4]
F['?']=[14,17,1,6,4,0,4]
BG=(11,14,19);PAN=(22,27,34);WH=(245,245,245);GR=(201,209,217);GD=(232,185,60);RD=(214,38,61);TE=(42,157,143);GN=(46,158,91);BL=(58,123,255);DK=(16,20,28)
def TW(s,sc):return len(s)*6*sc
def TX(s,x,y,sc,c):
 s=s.upper();x=int(x);y=int(y)
 for ch in s:
  g=F.get(ch)
  if g:
   for r in range(7):
    b=g[r]
    for col in range(5):
     if b>>(4-col)&1:R(x+col*sc,y+r*sc,sc,sc,c)
  x+=6*sc
def WR(t,mw,sc):
 ls=[];cur=""
 for w in t.split():
  t2=cur+" "+w if cur else w
  if TW(t2,sc)<=mw:cur=t2
  else:
   if cur:ls.append(cur)
   cur=w
 if cur:ls.append(cur)
 return ls
def DW(t,x,y,mw,sc,ld,c):
 for ln in WR(t,mw,sc):TX(ln,x,y,sc,c);y+=ld
 return y
def PIL(t,x,y,bg,fg):
 w=len(t)*6+10;R(x,y,w,14,bg);TX(t,x+5,y+4,1,fg);return x+w
def NUM(n,x,y):
 C(x+9,y+7,9,RD);TX(str(n),x+9-TW(str(n),1)//2,y+4,1,WH)
def BDG(n,lb,x,y):
 w=max(TW(n,3),TW(lb,1))+16;R(x,y,w,40,RD)
 TX(n,x+8,y+4,3,WH);TX(lb,x+8,y+28,1,WH);return w
def sc_exp(x,y,w,h):
 x=int(x);y=int(y);w=int(w);h=int(h)
 R(x,y,w,h,(16,20,28))
 for sx,sy in [(30,20),(90,34),(150,14),(330,26),(380,60),(60,60)]:
  R(x+sx,y+sy,3,3,(120,130,150))
 cx=x+int(w*0.38);cy=y+int(h*0.42)
 C(cx,cy,62,(214,60,30));C(cx,cy,46,(232,120,30));C(cx,cy,30,(240,180,60));C(cx,cy,16,(255,240,200))
 for bx,bw,bh in [(8,54,74),(70,40,52),(w-96,74,56),(w-46,44,40)]:
  R(x+bx,y+h-bh,bw,bh,(26,34,48))
 for wx in range(14,58,10):
  for wy in range(y+h-68,y+h-8,10):R(x+wx,wy,4,5,(232,185,60))
 for wx in range(x+w-90,x+w-36,10):
  for wy in range(y+h-50,y+h-8,10):R(wx,wy,4,5,(232,185,60))
 R(x,y+h-8,w,8,(10,12,16))
def sc_flood(x,y,w,h):
 x=int(x);y=int(y);w=int(w);h=int(h)
 R(x,y,w,int(h*0.45),(20,32,52))
 R(x,y+int(h*0.45),w,h-int(h*0.45),(27,58,92))
 for wy in [int(h*0.55),int(h*0.7),int(h*0.85)]:
  R(x+14,y+wy,70,3,(120,170,210));R(x+w-90,y+wy+4,64,3,(90,140,190))
 hx=x+int(w*0.2);hy=y+int(h*0.32)
 T(hx+30,hy-14,hx,hy+6,hx+60,hy+6,(150,70,50))
 R(hx,hy+6,60,28,(120,90,60));R(hx+24,hy+18,12,16,(60,40,30))
def sc_parl(x,y,w,h):
 x=int(x);y=int(y);w=int(w);h=int(h)
 R(x,y,w,h,(18,24,38))
 cx=x+w//2
 C(cx,y+10,7,GD);R(cx-1,y+2,2,4,GD)
 T(cx,y+16,cx-70,y+30,cx+70,y+30,(220,220,220))
 R(cx-70,y+30,140,6,(220,220,220))
 for i in range(5):
  R(cx-62+i*26,y+36,8,18,(220,220,220))
 R(cx-72,y+54,144,5,(220,220,220));R(cx-76,y+59,152,5,(200,200,200))
def sc_chip(x,y,w,h):
 x=int(x);y=int(y);w=int(w);h=int(h)
 R(x,y,w,h,(14,20,30))
 for ly in [10,22,44,54]:
  R(x+12,y+ly,w-24,2,TE)
 for lx in [20,50,w-56,w-26]:
  R(x+lx,y+10,2,44,TE);C(x+lx,y+10,3,TE)
 cx=x+w//2;cy=y+h//2
 R(cx-28,cy-18,56,36,GD)
 R(cx-20,cy-10,40,20,(120,90,20))
 for i in range(4):
  R(cx-34,cy-14+i*9,6,4,GD);R(cx+28,cy-14+i*9,6,4,GD)
def sc_flags(x,y,w,h):
 x=int(x);y=int(y);w=int(w);h=int(h)
 R(x,y,w,h,(18,26,44))
 for px in [x+int(w*0.3),x+int(w*0.62)]:
  R(px,y+8,3,h-16,(180,180,180))
 fx=x+int(w*0.3)+3
 R(fx,y+10,14,20,BL);R(fx+14,y+10,14,20,WH);R(fx+28,y+10,14,20,RD)
 gx=x+int(w*0.62)+3
 R(gx,y+10,42,20,RD);R(gx+14,y+10,6,20,WH);R(gx,y+17,42,6,WH)
 R(x,y+h-8,w,8,(10,12,16))
def sc_sun(x,y,w,h):
 x=int(x);y=int(y);w=int(w);h=int(h)
 R(x,y,w,h,(20,26,40))
 sx=x+int(w*0.22);sy=y+int(h*0.5)
 C(sx,sy,16,GD);C(sx,sy,10,(240,200,80))
 for dx,dy in [(-24,0),(24,0),(0,-24),(0,24),(-17,-17),(17,-17),(-17,17),(17,17)]:
  R(sx+dx-2,sy+dy-2,4,4,GD)
 R(x+int(w*0.5),y+36,44,10,(140,140,150));R(x+int(w*0.66),y+30,36,9,(120,120,130))
 R(x,y+h-6,w,6,(232,120,30))
def sc_ship(x,y,w,h):
 x=int(x);y=int(y);w=int(w);h=int(h)
 R(x,y,w,int(h*0.55),(16,24,38))
 R(x,y+int(h*0.55),w,h-int(h*0.55),(24,48,76))
 hx=x+int(w*0.15);hy=y+int(h*0.42)
 for i,cc in enumerate([RD,TE,GD,BL]):
  R(hx+8+i*34,hy-16,30,16,cc)
 R(hx,hy,int(w*0.55),int(h*0.16),(40,48,60))
 T(hx+int(w*0.55),hy,hx+int(w*0.55),hy+int(h*0.16),hx+int(w*0.68),hy+int(h*0.08),(40,48,60))
 R(hx+int(w*0.6),hy-26,14,26,(30,36,46))
 for wy in [int(h*0.65),int(h*0.8)]:
  R(x+12,y+wy,60,3,(120,170,210));R(x+w-80,y+wy+4,66,3,(90,140,190))
def MR(*sp):
 r=[0]*96
 for a,b in sp:
  for i in range(a,b+1):r[i]=1
 return r
MAP=[MR((16,24),(33,41),(72,78),(84,90)),MR((3,41),(42,44),(49,95)),MR((4,31),(33,37),(47,95)),MR((7,33),(45,95)),MR((14,33),(45,86)),MR((15,30),(45,81),(83,86)),MR((15,28),(45,81),(83,85)),MR((16,28),(46,81),(83,85)),MR((17,27),(46,64),(66,81)),MR((19,28),(44,64),(66,80)),MR((20,25),(44,62),(68,69),(74,77)),MR((24,27),(45,62),(73,79)),MR((27,32),(46,62),(77,81)),MR((26,36),(50,59),(75,87)),MR((26,39),(51,59),(77,88)),MR((27,39),(51,59),(60,61),(83,86)),MR((29,38),(51,57),(60,61),(78,88)),MR((29,37),(51,57),(79,88)),MR((29,35),(52,57),(79,88)),MR((29,33),(53,56),(79,88),(93,95)),MR((29,31),(87,87),(93,94)),MR((28,31),(93,94)),MR((28,30)),MR((30,30))]
PINS=[(1,56,4),(2,71,8),(3,57,8),(4,27,6),(5,49,5),(6,63,9),(7,79,6)]
def draw_map(ox,oy):
 for r in range(24):
  for c in range(96):
   if MAP[r][c]:R(ox+c*6,oy+r*6,3,3,(80,140,190))
 for n,c,r in PINS:
  px=ox+c*6+1;py=oy+r*6+1
  C(px,py,8,RD);TX(str(n),px-TW(str(n),1)//2,py-3,1,WH)
R(0,0,1024,1024,BG)
TX("THE WORLD TODAY",16,8,5,WH)
TX("THURSDAY, 3 DECEMBER 2026",1008-TW("THURSDAY, 3 DECEMBER 2026",2),20,2,GD)
R(16,54,992,2,GD)
sc_exp(16,64,420,224)
BDG("4 KILLED","12 WOUNDED",436-160-6,70)
NUM(1,456,72)
xp=PIL("CONFLICT",478,72,TE,WH);xp=PIL("CONFIRMED",xp+4,72,GN,WH)
TX("REUTERS",xp+8,76,1,GR)
DW("RUSSIAN STRIKE ON KYIV MALL KILLS FOUR",456,94,552,3,29,WH)
DW("A RUSSIAN STRIKE HIT A KYIV MALL ON THURSDAY, KILLING FOUR AND WOUNDING 12; A FIFTH DIED ELSEWHERE IN THE CAPITAL.",456,162,552,2,20,GR)
R(456,232,552,56,BG)
R(456,232,552,2,GD);R(456,286,552,2,GD);R(456,232,2,56,GD);R(1006,232,2,56,GD)
TX("WHY IT MATTERS",468,240,1,GD)
TX("A STRIKE ON A KYIV MALL SHOWS THE WAR REACHING INTO DAILY LIFE AS WINTER DEEPENS.",468,256,1,WH)
CARDS=[
(2,"CLIMATE","CONFIRMED","REUTERS","NEPAL: 3,915 FLOOD DEAD","NEPAL DECLARES 3,915 MISSING DEAD.","3,915","DECLARED DEAD",sc_flood),
(3,"POLITICS","CONFIRMED","","SIX MPS QUIT BENNETT","WILL NEGOTIATE WITH EISENKOT.","6 MPS","QUIT BENNETT",sc_parl),
(4,"TECH","CONFIRMED","AP","NVIDIA CHIEF GRILLED","SENATE PRESSES HUANG ON SMUGGLED CHIPS.","CHIP","SMUGGLING",sc_chip),
(5,"POLITICS","OFFICIAL","REUTERS","DENMARK JOINS FRENCH PACT","DENMARK, FRANCE SIGN NUCLEAR PACT.","NUCLEAR","DETERRENCE PACT",sc_flags),
(6,"CLIMATE","CONFIRMED","","WMO: STRONGEST EL NINO","STRONGEST EVER, RUNS INTO 2027.","RECORD","EL NINO",sc_sun),
(7,"CONFLICT","CONFIRMED","REUTERS","TANKER HITS MINE","IRGC: TANKER HIT MINE IN HORMUZ.","MINE","STRIKE",sc_ship)]
XS=[16,350,684];YS=[296,478]
for i,cd in enumerate(CARDS):
 n,top,st,src,hl,sm,bn,bl,sc=cd
 cx=XS[i%3];cy=YS[i//3]
 R(cx,cy,322,172,PAN)
 sc(cx,cy,322,64)
 BDG(bn,bl,cx+322-max(TW(bn,3),TW(bl,1))-22,cy+6)
 NUM(n,cx+10,cy+72)
 q=PIL(top,cx+32,cy+72,TE,WH)
 q=PIL(st,q+4,cy+72,GN if st=="CONFIRMED" else BL,WH)
 if src:TX(src,q+8,cy+76,1,GR)
 TX(hl,cx+10,cy+96,2,WH)
 DW(sm,cx+10,cy+120,302,1,14,GR)
draw_map(40,664)
TX("WHERE IT HAPPENED",640,658,2,GD)
for i,loc in enumerate(["1 KYIV","2 NEPAL","3 ISRAEL","4 WASHINGTON","5 PARIS","6 HORMUZ","7 BEIJING"]):
 TX(loc,640,682+i*18,2,WH)
TX("THE REST OF THE DAY \u2014 15 MORE \u00b7 22 STORIES IN ALL",16,814,2,GD)
R(16,832,992,2,RD)
LST=["GAZA STORMS FLOOD 20,000 TENTS (REUTERS)","BITCOIN HITS TWO-YEAR LOW","US ARMY REVIEW OF KUWAIT ATTACK (AP)","NVIDIA CHIPS TRAINED IRAN-LINKED SATELLITE AI (CNBC)","US CUTS OFF UBL UAE BRANCHES","RUSSIA HIT TWO ARMS SHIPS FOR UKRAINE","GERMANY SUMMONS RUSSIAN ENVOY","NOBEL PEACE CHAIR REMOVED; TRUMP PRAISED MOVE","UKRAINE HIT TANECO REFINERY IN TATARSTAN","MISSILE DEBRIS HITS RIYADH TOWER","500 GAZA TROOPS IN 60 DAYS (REUTERS)","CHINA PATROLS AMID JAPAN TENSIONS","KIM ENDS STATE VISIT TO CHINA","INDIA PASSES SEAT-EXPANSION BILLS","BOUGAINVILLE BID REJECTED 81-25"]
for i,it in enumerate(LST):
 lx=16 if i<8 else 524;ly=838+(i%8)*17
 TX(str(8+i),lx,ly,1,RD);TX(it,lx+20,ly,1,WH)
TX("ALL STORIES REPORTED 3 DECEMBER 2026 \u00b7 SOURCES: AP \u00b7 REUTERS \u00b7 AFP \u00b7 BBC \u00b7 SCMP \u00b7 CNBC",16,988,1,GD)
TX("HOW SURE: CONFIRMED = REPORTED FACT \u00b7 OFFICIAL = OFFICIAL STATEMENT \u00b7 CLAIM = ONE SIDE SAYS SO",16,1004,1,GR)
save()
