import os,struct,zlib
W=H=1024
IMG=bytearray(b'\x00'*W*H*3)
CREAM=(247,241,222);CARDBG=(255,253,245);INK=(26,26,26);GREY=(68,68,68)
NAVY=(27,42,74);GOLD=(232,185,60);RED=(215,38,61);TEAL=(42,157,143)
GRN=(46,158,91);BLU=(58,123,255);ORG=(180,83,9);LCRM=(250,246,230)
MAPB=(46,90,136);WHT=(255,255,255);ORA=(255,140,0);YEL=(255,220,90)
def P(x,y,c):
 if 0<=x<W and 0<=y<H:
  i=(y*W+x)*3;IMG[i:i+3]=bytes(c)
def R(x,y,w,h,c):
 for yy in range(int(y),int(y+h)):
  for xx in range(int(x),int(x+w)):P(xx,yy,c)
def C(cx,cy,r,c):
 for yy in range(int(cy-r),int(cy+r)+1):
  for xx in range(int(cx-r),int(cx+r)+1):
   if (xx-cx)**2+(yy-cy)**2<=r*r:P(xx,yy,c)
def TR(x1,y1,x2,y2,x3,y3,c):
 xs=[x1,x2,x3];ys=[y1,y2,y3]
 for yy in range(int(min(ys)),int(max(ys))+1):
  xp2=[]
  for k in range(3):
   xa,ya=xs[k],ys[k];xb,yb=xs[(k+1)%3],ys[(k+1)%3]
   if ya!=yb and min(ya,yb)<=yy<=max(ya,yb):xp2.append(xa+(yy-ya)*(xb-xa)/(yb-ya))
  if len(xp2)>=2:
   for xx in range(int(min(xp2)),int(max(xp2))+1):P(xx,yy,c)
def LN(x1,y1,x2,y2,c):
 n=int(max(abs(x2-x1),abs(y2-y1)))+1
 for k in range(n+1):P(int(x1+(x2-x1)*k/n),int(y1+(y2-y1)*k/n),c)
def PNG(path):
 raw=b''.join(b'\x00'+bytes(IMG[y*W*3:(y+1)*W*3]) for y in range(H))
 def ck(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
 open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ck(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+ck(b'IDAT',zlib.compress(raw,6))+ck(b'IEND',b''))
F={'A':'01110/10001/10001/11111/10001/10001/11011','B':'11110/10001/10001/11110/10001/10001/11110','C':'01110/10001/10000/10000/10000/10001/01110','D':'11110/10001/10001/10001/10001/10001/11110','E':'11111/10000/10000/11110/10000/10000/11111','F':'11111/10000/10000/11110/10000/10000/10000','G':'01110/10001/10000/10111/10001/10001/01111','H':'10001/10001/10001/11111/10001/10001/11011','I':'111/010/010/010/010/010/111','J':'0011/0001/0001/0001/0001/1001/0110','K':'10001/10010/10100/11000/10100/10010/10001','L':'1000/1000/1000/1000/1000/1000/1111','M':'100001/110011/101101/101101/100001/100001/110011','N':'10001/11001/10101/10011/10001/10001/11011','O':'01110/10001/10001/10001/10001/10001/01110','P':'11110/10001/10001/11110/10000/10000/10000','Q':'01110/10001/10001/10001/10101/10010/01101','R':'11110/10001/10001/11110/10100/10010/10001','S':'01111/10000/10000/01110/00001/00001/11110','T':'11111/00100/00100/00100/00100/00100/00100','U':'10001/10001/10001/10001/10001/10001/01110','V':'10001/10001/10001/10001/10001/01010/00100','W':'100001/100001/100001/101101/101101/110011/011110','X':'10001/10001/01010/00100/01010/10001/10001','Y':'10001/10001/01010/00100/00100/00100/00100','Z':'11111/00001/00010/00100/01000/10000/11111'}
F.update({'a':'//0110/0001/0111/1001/0111/','b':'1000/1000/1110/1001/1001/1001/1110/','c':'//0110/1001/1000/1001/0110/','d':'0001/0001/0111/1001/1001/1001/0111/','e':'//0110/1001/1111/1000/0110/','f':'011/100/111/100/100/100/100/','g':'//0111/1001/1001/0111/0001/0110','h':'1000/1000/1110/1001/1001/1001/1001/','i':'/10//10/10/10/11/','j':'/10//10/10/10/10/01','k':'1000/1000/1010/1100/1010/1001/1001/','l':'10/10/10/10/10/10/11/','m':'//11011/10101/10101/10101/10101/','n':'//1110/1001/1001/1001/1001/','o':'//0110/1001/1001/1001/0110/','p':'//1110/1001/1001/1110/1000/1000','q':'//0111/1001/1001/0111/0001/0001','r':'//110/101/100/100/100/','s':'//0111/1000/0110/0001/1110/','t':'010/010/111/010/010/010/011/','u':'//1001/1001/1001/1001/0111/','v':'//1001/1001/1001/1001/0110/','w':'//10001/10001/10101/10101/01110/','x':'//1001/1001/0110/1001/1001/','y':'//1001/1001/1001/0111/0001/0110','z':'//1111/0001/0110/1000/1111/'})
F.update({'0':'01110/10001/10011/10101/11001/10001/01110','1':'00100/01100/00100/00100/00100/00100/01110','2':'01110/10001/00001/00110/01000/10000/11111','3':'11110/00001/00001/01110/00001/00001/11110','4':'00010/00110/01010/10010/11111/00010/00010','5':'11111/10000/11110/00001/00001/10001/01110','6':'01110/10000/10000/11110/10001/10001/01110','7':'11111/00001/00010/00100/01000/01000/01000','8':'01110/10001/10001/01110/10001/10001/01110','9':'01110/10001/10001/01111/00001/00001/01110','.':'//////11/',',':'//////11/10',':':'//11///11//',';':'//11///11//10',"'":'10/10//////','(':'001/010/100/100/100/010/001/',')':'100/010/001/001/001/010/100/','-':'///1111////','—':'///111111////','·':'///11////','/':'0001/0010/0010/0100/0100/1000/1000/','%':'11001/11010/00010/00100/01000/01011/10011','!':'11/11/11/11/11//11/','?':'0110/1001/0001/0010/0100/0000/0100/','&':'01100/10010/10100/01000/10101/10010/01101'})
def GW(ch):
 if ch==' ':return 3
 g=F.get(ch)
 return max((len(r) for r in g.split('/')),default=0) if g else 0
def TW(s,sc):
 return sum(GW(c)*sc+sc for c in s)-sc if s else 0
def TX(x,y,s,sc,c):
 xp=x
 for ch in s:
  if ch==' ':xp+=3*sc;continue
  g=F.get(ch)
  if not g:continue
  for ri,row in enumerate(g.split('/')):
   for bi,b in enumerate(row):
    if b=='1':R(xp+bi*sc,y+ri*sc,sc,sc,c)
  xp+=(max(len(r) for r in g.split('/'))+1)*sc
 return xp-x
def WRAP(s,sc,mw):
 ls=[];cur=''
 for w in s.split(' '):
  t=(cur+' '+w) if cur else w
  if TW(t,sc)<=mw:cur=t
  else:
   if cur:ls.append(cur)
   cur=w
 if cur:ls.append(cur)
 return ls
def TB(x,y,s,sc,c,mw,lh):
 yy=y
 for ln in WRAP(s,sc,mw):
  TX(x,yy,ln,sc,c);yy+=lh
 return yy
def PIL(x,y,t,bg):
 w=TW(t,1)+8
 R(x,y,w,12,bg);TX(x+4,y+2,t,1,WHT)
 return x+w
def BDG(x,y,big,lab):
 w=max(TW(big,2),TW(lab,1))+16
 R(x,y,w,44,RED);TX(x+8,y+4,big,2,WHT);TX(x+8,y+26,lab,1,WHT)
 return w
def SC_EXP(x,y,w,h):
 R(x,y,w,h,(13,17,30))
 for sx,sy in [(30,20),(90,12),(350,26),(380,60),(60,50)]:P(x+sx,y+sy,WHT)
 for bx,bw,bh in [(0,90,80),(100,110,110),(220,90,70),(320,80,95)]:
  R(x+bx,y+h-bh,bw,bh,(24,28,44))
  for wy in range(y+h-bh+10,y+h-8,12):
   for wx in range(x+bx+8,x+bx+bw-6,10):R(wx,wy,3,5,GOLD)
 C(x+250,y+30,14,(90,90,96));C(x+270,y+22,11,(90,90,96));C(x+235,y+24,9,(90,90,96))
 TR(x+215,y+78,x+235,y+18,x+255,y+78,ORA)
 TR(x+255,y+82,x+275,y+30,x+295,y+82,ORA)
 cx,cy=x+250,y+80
 C(cx,cy,52,RED);C(cx,cy,40,ORA);C(cx,cy,28,GOLD);C(cx,cy,16,YEL)
def SC_FLOOD(x,y,w,h):
 R(x,y,w,h,(18,42,74))
 R(x,y+h-42,w,42,(32,80,140))
 R(x,y+h-28,w,10,(60,120,180))
 R(x,y+58,150,10,(60,120,180))
 R(x+85,y+52,60,44,(120,72,40))
 TR(x+80,y+52,x+115,y+26,x+150,y+52,(90,50,28))
 R(x+108,y+72,14,24,(60,36,18))
def SC_PARL(x,y,w,h):
 R(x,y,w,h,(18,42,74))
 R(x+20,y+h-18,w-40,18,(240,236,220))
 for cx in range(x+45,x+w-45,42):R(cx,y+44,14,44,WHT)
 TR(x+20,y+44,x+w//2,y+8,x+w-20,y+44,(240,236,220))
 C(x+w//2,y+22,12,GOLD)
def SC_CHIP(x,y,w,h):
 R(x,y,w,h,(18,42,74))
 for ly in [20,45,70,90]:LN(x+8,y+ly,x+w-8,y+ly,TEAL)
 R(x+88,y+28,54,44,GOLD)
 R(x+100,y+40,30,20,NAVY)
 for px in range(92,140,12):R(x+px,y+20,4,8,GOLD);R(x+px,y+72,4,8,GOLD)
 for py in range(32,68,12):R(x+80,y+py,8,4,GOLD);R(x+142,y+py,8,4,GOLD)
def SC_FLAG(x,y,w,h):
 R(x,y,w,h,(18,42,74))
 R(x+30,y+20,8,56,(240,240,240))
 R(x+38,y+20,26,34,(40,60,160));R(x+64,y+20,26,34,WHT);R(x+90,y+20,26,34,RED)
 R(x+150,y+20,8,56,(240,240,240))
 R(x+158,y+20,56,34,RED);R(x+178,y+20,10,34,WHT);R(x+158,y+32,56,10,WHT)
def SC_SUN(x,y,w,h):
 R(x,y,w,h,(18,42,74))
 C(x+70,y+50,34,GOLD);C(x+70,y+50,20,YEL)
 C(x+160,y+30,12,(150,150,155));C(x+180,y+36,15,(150,150,155));C(x+145,y+38,10,(150,150,155))
 C(x+170,y+72,11,(120,120,126));C(x+190,y+76,9,(120,120,126))
 R(x+30,y+88,w-60,4,GOLD)
def SC_SHIP(x,y,w,h):
 R(x,y,w,h,(18,42,74))
 R(x,y+h-30,w,30,(32,80,140))
 R(x+30,y+52,170,18,(40,44,60))
 R(x+40,y+30,40,22,RED);R(x+84,y+30,40,22,GOLD);R(x+128,y+30,40,22,TEAL)
 R(x+30,y+70,170,6,(90,90,96))
def SC_STORM(x,y,w,h):
 R(x,y,w,h,(18,42,74))
 C(x+80,y+30,18,(120,120,126));C(x+105,y+24,14,(120,120,126));C(x+60,y+36,12,(120,120,126))
 for rx in range(40,200,18):LN(x+rx,y+48,x+rx-6,y+66,(140,180,220))
 TR(x+140,y+62,x+190,y+96,x+90,y+96,RED)
 R(x+136,y+96,58,4,(120,40,40))
def SC_CHART(x,y,w,h):
 R(x,y,w,h,(18,42,74))
 for i,bh in enumerate([52,44,36,26]):R(x+30+i*36,y+82-bh,22,bh,(60,120,200))
 LN(x+24,y+22,x+210,y+78,RED)
 TR(x+210,y+78,x+192,y+70,x+196,y+86,RED)
def _mrow(*sp):
 r=[0]*96
 for a,b in sp:
  for i in range(a,b+1):r[i]=1
 return r
MAP=[_mrow((16,24),(33,41),(72,78),(84,90)),_mrow((3,41),(42,44),(49,95)),_mrow((4,31),(33,37),(47,95)),_mrow((7,33),(45,95)),_mrow((14,33),(45,86)),_mrow((15,30),(45,81),(83,86)),_mrow((15,28),(45,81),(83,85)),_mrow((16,28),(46,81),(83,85)),_mrow((17,27),(46,64),(66,81)),_mrow((19,28),(44,64),(66,80)),_mrow((20,25),(44,62),(68,69),(74,77)),_mrow((24,27),(45,62),(73,79)),_mrow((27,32),(46,62),(77,81)),_mrow((26,36),(50,59),(75,87)),_mrow((26,39),(51,59),(77,88)),_mrow((27,39),(51,59),(60,61),(83,86)),_mrow((29,38),(51,57),(60,61),(78,88)),_mrow((29,37),(51,57),(79,88)),_mrow((29,35),(52,57),(79,88)),_mrow((29,33),(53,56),(79,88),(93,95)),_mrow((29,31),(87,87),(93,94)),_mrow((28,31),(93,94)),_mrow((28,30)),_mrow((30,30))]
PINS=[(56,4,'1'),(71,8,'2'),(57,8,'3'),(27,6,'4'),(49,5,'5'),(64,9,'6'),(59,9,'7'),(62,8,'8'),(79,6,'9')]
R(0,0,1024,1024,CREAM)
R(0,0,1024,70,NAVY)
TX(16,16,'The World Today',4,WHT)
TX(1024-16-TW('THURSDAY',2),8,'THURSDAY',2,GOLD)
TX(1024-16-TW('3 December 2026',2),34,'3 December 2026',2,WHT)
R(0,70,1024,4,RED)
SC_EXP(16,76,400,180)
BDG(24,84,'4 KILLED','12 WOUNDED')
nx=432
C(nx+6,88,7,RED);TX(nx+4,84,'1',1,WHT)
px=PIL(nx+30,82,'CONFLICT',RED)
px=PIL(px+4,82,'CONFIRMED',GRN)
TX(px+4,84,'REUTERS',1,GREY)
TB(432,100,'Russian strike on Kyiv mall kills four',3,INK,576,26)
TB(432,158,'A Russian strike hit a Kyiv shopping mall on Thursday, killing four people and wounding 12; a fifth civilian died elsewhere in the capital.',2,INK,576,20)
R(432,224,576,38,LCRM)
R(432,224,576,2,GOLD);R(432,260,576,2,GOLD)
TX(440,230,'Why it matters',1,ORG)
TB(440,242,'A strike on a Kyiv mall shows the war reaching into daily life as winter deepens.',1,INK,560,11)
def KCARD(x,y,num,topic,st,stc,src,hl,sm,scene,big,lab):
 R(x,y,242,225,CARDBG)
 C(x+7,y+7,7,RED);TX(x+5,y+3,str(num),1,WHT)
 px=PIL(x+18,y+1,topic,TEAL)
 px=PIL(px+4,y+1,st,stc)
 if src:TX(px+4,y+3,src,1,GREY)
 scene(x+6,y+20,230,100)
 BDG(x+14,y+28,big,lab)
 yy=TB(x+6,y+128,hl,2,INK,230,18)
 TB(x+6,yy+2,sm,1,GREY,230,11)
KCARD(16,274,2,'CLIMATE','CONFIRMED',GRN,'REUTERS','Nepal declares nearly 4,000 flood missing dead','Nepal declares nearly 4,000 flood-missing people legally dead.',SC_FLOOD,'4,000','DECLARED DEAD')
KCARD(266,274,3,'POLITICS','CONFIRMED',GRN,'',"Six MPs quit Bennett to back Eisenkot","Bennett's six MPs will negotiate directly with Eisenkot.",SC_PARL,'6 MPS','QUIT BENNETT')
KCARD(516,274,4,'TECH','CONFIRMED',GRN,'AP','Nvidia chief faces Senate grilling on chip smuggling','Senators press Huang on chips smuggled to China; records ordered kept.',SC_CHIP,'CHIP','SMUGGLING')
KCARD(766,274,5,'POLITICS','OFFICIAL',BLU,'REUTERS','Denmark joins French nuclear deterrence pact','Denmark and France sign a nuclear deterrence declaration in Paris.',SC_FLAG,'NUCLEAR','DETERRENCE PACT')
KCARD(16,499,6,'CLIMATE','CONFIRMED',GRN,'','WMO declares strongest El Nino on record','WMO calls this El Nino the strongest on record.',SC_SUN,'RECORD','EL NINO')
KCARD(266,499,7,'CONFLICT','CONFIRMED',GRN,'REUTERS','Tanker hits mine in Strait of Hormuz','IRGC Navy: oil tanker exploded after hitting a sea mine.',SC_SHIP,'MINE','STRIKE')
KCARD(516,499,8,'SOCIETY','CONFIRMED',GRN,'REUTERS','Gaza storms flood 20,000 tents','Winter storms flooded and damaged more than 20,000 tents.',SC_STORM,'20,000','TENTS')
KCARD(766,499,9,'MARKETS','CONFIRMED',GRN,'','Bitcoin crashes to two-year low','Crash after US warnings that AI could break crypto encryption.',SC_CHART,'2-YEAR','LOW')
ox,oy=16,740
for ri,row in enumerate(MAP):
 for ci,v in enumerate(row):
  if v:R(ox+ci*5,oy+ri*5,4,4,MAPB)
for pc,pr,num in PINS:
 cx,cy=ox+pc*5+2,oy+pr*5+2
 C(cx,cy,7,CREAM);C(cx,cy,6,RED);TX(cx-2,cy-4,num,1,WHT)
TX(540,740,'Where it happened',2,INK)
LOCS=[('1','Kyiv'),('2','Nepal'),('3','Israel'),('4','Washington'),('5','Paris'),('6','Hormuz'),('7','Gaza'),('8','Kuwait'),('9','Beijing')]
for i,(n,nm) in enumerate(LOCS):
 lx=540 if i<5 else 770;ly=772+(i%5)*18
 TX(lx,ly,n,1,RED);TX(lx+12,ly,nm,1,INK)
TX(16,870,'The rest of the day — 27 more · 36 stories in all',2,INK)
R(16,890,992,2,RED)
ITEMS=['US cuts off UBL UAE branches','Russia hit two arms ships for Ukraine','Germany summons Russian envoy','Nobel peace chair removed; Trump praised move','Ukraine hit Taneco refinery in Tatarstan','Missile debris hits Riyadh tower','500 Gaza troops in 60 days (Reuters)','China patrols amid Japan tensions','Kim ends state visit to China','India passes seat-expansion bills','Bougainville bid rejected 81-25','Tokyo student faces murder charge',"UNESCO lists India's mehendi",'Top US court split on gun bans','Canada hit by AI cyberattack','US defines ultra-processed foods','UN warns of famine in three nations','UAE quits Sudan peace group','US Army review: Kuwait attack','Nvidia chips trained satellite AI (CNBC)','Spotify Wrapped: Bad Bunny top artist','Migrant boat sinks off Mauritania; 100 feared dead','Rubio warns Russia war may spread','Russian petrol output fell 24%','Pentagon confirms Chinese space-weapons test','Trump orders probe of air-traffic outage','UK grid boss resigns']
for k,it in enumerate(ITEMS):
 col=k//9;row=k%9
 lx=16+col*336;ly=895+row*11
 TX(lx,ly,str(10+k),1,RED);TX(lx+22,ly,it,1,INK)
TX(16,1000,'Date check — every story here was reported on 3 December 2026',1,INK)
TX(16,1008,'Sources: AP · Reuters · AFP · BBC · SCMP · CNBC',1,INK)
TX(16,1016,'How sure: CONFIRMED = reported fact · OFFICIAL = official statement · CLAIM = one side says so',1,INK)
od=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(od,exist_ok=True)
PNG(od+'/entry.png')
