import os,json
from urllib.request import Request,urlopen
U=os.environ["MAKEFUN_ENV_URL"]
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
SN=["abcdefgh"[2*(i%4)+(i//4&1)]+str(i//4+1) for i in range(32)]
NB=[]
for i in range(32):
 f=2*(i%4)+(i//4&1);r=i//4;t=[]
 for dx,dy in((-1,1),(1,1),(-1,-1),(1,-1)):
  x,y=f+dx,r+dy
  t.append(y*4+(x-(y&1))//2 if 0<=x<8 and 0<=y<8 else -1)
 NB.append(t)
PM=[4,8,8,4,2,5,5,2,4,7,7,4,7,11,11,7,11,15,15,11,17,21,21,17,25,29,29,25,0,0,0,0]
PK=[0,2,2,0,2,5,5,2,4,8,8,4,6,10,10,6,6,10,10,6,4,8,8,4,2,5,5,2,0,2,2,0]
def dirs(p,s):
 return (0,1,2,3) if p in(2,4) else ((0,1) if s==0 else (2,3))
def crown(p,q):
 return 2 if p==1 and q>=28 else 4 if p==3 and q<4 else p
def jmp(b,i,p,s,path,out):
 ene=(3,4) if s==0 else (1,2);grew=False
 for d in dirs(p,s):
  m=NB[i][d]
  if m<0:continue
  l=NB[m][d]
  if l>=0 and b[m] in ene and b[l]==0:
   v=b[m];b[m]=0;b[i]=0;b[l]=p;grew=True
   if crown(p,l)!=p:out.append(path+(l,))
   else:jmp(b,l,p,s,path+(l,),out)
   b[m]=v;b[i]=p;b[l]=0
 if not grew and len(path)>1:out.append(path)
def caps(b,s):
 own=(1,2) if s==0 else (3,4);out=[]
 for i in range(32):
  if b[i] in own:jmp(b,i,b[i],s,(i,),out)
 return out
def steps(b,s):
 own=(1,2) if s==0 else (3,4);out=[]
 for i in range(32):
  p=b[i]
  if p in own:
   for d in dirs(p,s):
    j=NB[i][d]
    if j>=0 and b[j]==0:out.append((i,j))
 return out
def moves(b,s):
 c=caps(b,s)
 return (c,1) if c else (steps(b,s),0)
def do(b,path):
 p=b[path[0]];b[path[0]]=0;cap=0
 for k in range(len(path)-1):
  a,c=path[k],path[k+1]
  for d in range(4):
   m=NB[a][d]
   if m==c:break
   if m>=0 and NB[m][d]==c:b[m]=0;cap=1;break
 b[path[-1]]=crown(p,path[-1])
 return cap,p
def nm(path):
 return "".join(SN[i] for i in path)
def ev(b):
 s=0
 for i in range(32):
  p=b[i]
  if p==1:s+=100+PM[i]
  elif p==2:s+=145+PK[i]
  elif p==3:s-=100+PM[31-i]
  elif p==4:s-=145+PK[i]
 return s
TT={};KL={};HS={};ND=[0];CAP=[0]
def sr(b,s,d,a,be,nc,ply):
 ND[0]+=1
 if nc>=40:return 0
 ms,ic=moves(b,s)
 if not ms:return -99999+ply
 if d<=0:
  if not ic:return ev(b) if s==0 else -ev(b)
  d=1
 if ND[0]>=CAP[0]:return ev(b) if s==0 else -ev(b)
 key=bytes(b)+bytes([s]);e=TT.get(key);bm=None
 if e:
  if e[0]>=d:
   v=e[1]
   if e[2]==0:return v
   if e[2]==1:a=max(a,v)
   else:be=min(be,v)
   if a>=be:return v
  bm=e[3]
 def sc(m):
  if m==bm:return 1<<22
  if ic:return 90000+500*len(m)
  if m in KL.get(ply,()):return 80000
  return HS.get((m[0],m[-1]),0)
 ms.sort(key=sc,reverse=True)
 bst=-1000000;bmv=ms[0];a0=a
 for ix,m in enumerate(ms):
  b2=list(b);cp,_=do(b2,m)
  if d>=3 and not ic and ix>2 and m not in KL.get(ply,()):
   v=-sr(b2,1-s,d-2,-be,-a,0 if cp else nc+1,ply+1)
   if v<=a:
    if v>bst:bst=v;bmv=m
    continue
  v=-sr(b2,1-s,d-1,-be,-a,0 if cp else nc+1,ply+1)
  if v>bst:bst=v;bmv=m
  if v>a:
   a=v
   if a>=be:
    if not ic:
     k=KL.setdefault(ply,[])
     if m not in k:KL[ply]=[m]+k[:1]
     HS[(m[0],m[-1])]=HS.get((m[0],m[-1]),0)+d*d
    break
 TT[key]=(d,bst,2 if bst<=a0 else 1 if bst>=be else 0,bmv)
 return bst
def best(b,s,nc,legal):
 global TT,KL,HS
 TT={};KL={};HS={}
 ms,_=moves(b,s)
 byn={nm(m):m for m in ms}
 cand=[byn[x] for x in legal if x in byn]
 if not cand:cand=ms
 n=sum(1 for p in b if p)
 CAP[0]=4500+(24-n)*650;ND[0]=0
 chosen=cand[0];bs=None;d=1
 while d<=30:
  a=-1000000;cv=-1000000;cur=cand[0]
  for m in cand:
   b2=list(b);cp,_=do(b2,m)
   v=-sr(b2,1-s,d-1,-1000000,-a,0 if cp else nc+1,1)
   if v>cv:cv=v;cur=m
   if v>a:a=v
  if bs is None or ND[0]<CAP[0]:
   bs,chosen=cv,cur
   cand.remove(cur);cand.insert(0,cur)
  if ND[0]>=CAP[0]:break
  d+=1
 return nm(chosen)
def post(pth,o):
 q=Request(U+pth,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 return json.loads(urlopen(q).read())
while True:
 r=post("/game",{})
 if r["status"]=="done":break
 if r["status"]!="your_move":continue
 sq,sd,qt=r["position"].split()
 b=[MP[c] for c in sq]
 try:mv=best(b,0 if sd=="b" else 1,int(qt),r["legal_moves"])
 except Exception:mv=r["legal_moves"][0]
 post("/move",{"game":r["game"],"move":mv})
