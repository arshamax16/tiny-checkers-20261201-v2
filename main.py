import json as j,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 return j.load(u.urlopen(U+p,j.dumps(b).encode()))
MO=[];JM=[];MD=[[0]*32 for _ in range(32)]
for s in range(32):
 r=s>>2;f=2*(s&3)+(r&1);m=[];jj=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;c=f+df
  if 0<=a<8 and 0<=c<8:
   t=a*4+c//2;m.append((dr,t));d=r+2*dr;e=f+2*df
   if 0<=d<8 and 0<=e<8:jj.append((dr,t,d*4+e//2));MD[s][d*4+e//2]=t
 MO.append(tuple(m));JM.append(tuple(jj))
K=130
BM=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
WM=BM[::-1]
KM=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
T={};H=[0]*1024;KL=[[]for _ in range(64)];ND=0;RB=None;FB=[0]
class AB(Exception):pass
def ev(b,B,w,W,sd):
 mat=100*(b.bit_count()-w.bit_count())+K*(B.bit_count()-W.bit_count())
 ps=0
 for x,t,g in((b,BM,1),(B,KM,1),(w,WM,-1),(W,KM,-1)):
  while x:
   l=x&-x;s=l.bit_length()-1;x^=l;ps+=g*t[s]
 pc=(b|B|w|W).bit_count();q=24-pc
 v=mat+ps+int(mat*q/96)
 return v*(1-2*sd)
def jp(b,B,w,W,sd,s,p):
 Z=(b,B,w,W);i=sd*2;mk=Z[i+1];fo=Z[2-i]|Z[3-i];oc=b|B|w|W
 fw=1-2*sd;kg=(mk>>s)&1;o=[];lr=7-7*sd
 for dr,mid,ld in JM[s]:
  if (kg or dr==fw) and (fo>>mid&1) and not (oc>>ld&1):
   X=list(Z);X[i]&=~(1<<s);X[i+1]&=~(1<<s);j=2-i
   X[j+(not(Z[j]>>mid&1))]&=~(1<<mid)
   if kg or ld>>2!=lr:
    X[i+kg]|=1<<ld
    q=jp(X[0],X[1],X[2],X[3],sd,ld,p+(ld,))
    o+=q if q else [p+(ld,)]
   else:
    X[i+1]|=1<<ld;o.append(p+(ld,))
 return o
def gen(b,B,w,W,sd):
 c=[];m=(b|B) if sd==0 else (w|W)
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;c+=jp(b,B,w,W,sd,s,(s,))
 if c:return c,1
 Z=(b,B,w,W);i=sd*2;mk=Z[i+1];oc=b|B|w|W;fw=1-2*sd;o=[];m=Z[i]|mk
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;kg=(mk>>s)&1
  for dr,d in MO[s]:
   if (kg or dr==fw) and not (oc>>d&1):o.append((s,d))
 return o,0
def domv(b,B,w,W,sd,p):
 Z=[b,B,w,W];i=sd*2;j=2-i;s=p[0];d=p[-1];kg=(Z[i+1]>>s)&1
 Z[i]&=~(1<<s);Z[i+1]&=~(1<<s)
 for a,d2 in zip(p,p[1:]):
  if abs((a>>2)-(d2>>2))==2:
   mid=MD[a][d2]
   Z[j+(not(Z[j]>>mid&1))]&=~(1<<mid)
 if kg or d>>2==7-7*sd:Z[i+1]|=1<<d
 else:Z[i]|=1<<d
 return Z[0],Z[1],Z[2],Z[3]
def ordr(b,B,w,W,sd,mv,tm,pl):
 return sorted(mv,key=lambda m:H[m[0]*32+m[-1]]+(m==tm)*1000000+(len(m)>2)*(10000+100*len(m))+(m in KL[pl])*5000,reverse=True)
def srch(b,B,w,W,sd,d,a,be,pl):
 global ND,RB
 ND+=1
 if ND>8000:raise AB
 if len(T)>2e5:T.clear()
 k=b|B<<32|w<<64|W<<96|sd<<128
 e=T.get(k);tm=None
 if e:
  if e[0]>=d:
   f,sc=e[1],e[2]
   if f==0 or (f==1 and sc>=be) or (f==2 and sc<=a):return sc
  tm=e[3]
 if d<=0:
  s=ev(b,B,w,W,sd)
  if s>=be:return be
  a=max(a,s)
  mv,cap=gen(b,B,w,W,sd)
  if not mv:return -99999+pl
  if not cap:return a
  for m2 in mv:
   nb,nB,nw,nW=domv(b,B,w,W,sd,m2)
   sc=-srch(nb,nB,nw,nW,1-sd,0,-be,-a,pl+1)
   a=max(a,sc)
   if a>=be:break
  return a
 mv,cap=gen(b,B,w,W,sd)
 if not mv:return -99999+pl
 a0=a;bm=None
 for i,m2 in enumerate(ordr(b,B,w,W,sd,mv,tm,pl)):
  nb,nB,nw,nW=domv(b,B,w,W,sd,m2)
  sc=-srch(nb,nB,nw,nW,1-sd,d-1,-be,-a,pl+1) if i==0 else -srch(nb,nB,nw,nW,1-sd,d-1,-a-1,-a,pl+1)
  if i and a<sc<be:sc=-srch(nb,nB,nw,nW,1-sd,d-1,-be,-a,pl+1)
  if sc>a:a=sc;bm=m2
  if pl==0:RB=bm
  if a>=be:break
 f=0 if a0<a<be else (1 if a>=be else 2)
 T[k]=(d,f,a,bm)
 if not cap and bm is not None and a>=be:
  KL[pl]=[bm];H[bm[0]*32+bm[-1]]+=d*d
 return a
def root(b,B,w,W,sd):
 global ND,RB
 mv,_=gen(b,B,w,W,sd)
 if len(mv)==1:return mv[0]
 best=ordr(b,B,w,W,sd,mv,None,0)[0];ND=0;RB=None
 for d in range(1,40):
  try:srch(b,B,w,W,sd,d,-999999,999999,0)
  except AB:break
  if RB:best=RB
 return best
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"].split()
  Z=[0,0,0,0]
  for i,c in enumerate(p[0]):
   if c in "bBwW":Z["bBwW".index(c)]|=1<<i
  b,B,w,W=Z;sd=p[1]!="b"
  mv=root(b,B,w,W,sd)
  ms="".join("abcdefgh"[2*(x&3)+((x>>2)&1)]+str((x>>2)+1) for x in mv)
  if ms not in g["legal_moves"]:
   FB[0]+=1;ms=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":ms})
print("fallbacks",FB[0])
