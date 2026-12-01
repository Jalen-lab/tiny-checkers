import json,os,urllib.request as u,zlib
E=os.environ["MAKEFUN_ENV_URL"]
SD=os.environ.get("MAKEFUN_TRIAL_SEED","1")
F="abcdefgh"
R=[i//4 for i in range(32)]
C=[(i%4)*2+(i//4)%2 for i in range(32)]
NB=[];JP=[]
for i in range(32):
 r,c=R[i],C[i];n=[];j=[]
 for dr,dc in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,c1=r+dr,c+dc;m=l=-1
  if 0<=r1<8 and 0<=c1<8:
   m=r1*4+(c1-(r1&1))//2
   r2,c2=r+2*dr,c+2*dc
   if 0<=r2<8 and 0<=c2<8:l=r2*4+(c2-(r2&1))//2
  n.append(m);j.append((m,l))
 NB.append(n);JP.append(j)
MP={".":0,"b":1,"B":2,"w":3,"W":4}
DT=((0,1),(0,1,2,3),(2,3),(0,1,2,3))
def cp(b,i,p,pt,o):
 en=(3,4)if p<3 else(1,2);row=JP[i]
 for d in DT[p-1]:
  m,l=row[d]
  if l>=0 and b[l]==0 and b[m]in en:
   q=b[m];b[m]=0;b[i]=0;b[l]=p
   if p in(1,3)and R[l]in(0,7):o.append(pt+[l])
   else:
    n=len(o);cp(b,l,p,pt+[l],o)
    if len(o)==n:o.append(pt+[l])
   b[m]=q;b[i]=p;b[l]=0
def cv(b,pt):
 t=0
 for a,c in zip(pt,pt[1:]):
  if abs(R[c]-R[a])==2:
   rm=(R[a]+R[c])//2;cm=(C[a]+C[c])//2
   t+=3 if b[rm*4+(cm-(rm&1))//2]in(2,4)else 1
 return t
def gen(b,s,caponly=0):
 o=[];own=[]
 for i in range(32):
  p=b[i]
  if p and (p-1)//2==s:own.append(i);cp(b,i,p,[i],o)
 if o:o.sort(key=lambda pt:-cv(b,pt));return o
 if caponly:return o
 for i in own:
  p=b[i]
  for d in DT[p-1]:
   n=NB[i][d]
   if n>=0 and b[n]==0:o.append([i,n])
 return o
def do(b,pt):
 p=b[pt[0]];cap=[];b[pt[0]]=0
 for a,c in zip(pt,pt[1:]):
  if abs(R[c]-R[a])==2:
   rm=(R[a]+R[c])//2;cm=(C[a]+C[c])//2;m=rm*4+(cm-(rm&1))//2
   cap.append((m,b[m]));b[m]=0
 b[pt[-1]]=p+1 if p in(1,3)and R[pt[-1]]in(0,7)else p
 return cap,p
def un(b,pt,cap,p):
 b[pt[-1]]=0;b[pt[0]]=p
 for m,q in cap:b[m]=q
def ev(b,s):
 t=0;n=0
 for i in range(32):
  p=b[i]
  if not p:continue
  n+=1;g=7-abs(R[i]*2-7)-abs(C[i]*2-7);a=6 if 2<=C[i]<=5 else 0
  if p==1:t+=100+R[i]*6+a
  elif p==2:t+=150+g
  elif p==3:t-=100+(7-R[i])*6+a
  else:t-=150+g
 if n<=10:t+=t//6
 if n<=6:t+=t//6
 return t if s==0 else -t
TT={};ND=[0];KL={}
class TO(Exception):pass
def qs(b,s,a,be):
 ND[0]+=1
 if ND[0]>28000:raise TO
 ms=gen(b,s,1)
 if not ms:return ev(b,s)
 o=1-s;v=-999999
 for pt in ms:
  cap,p=do(b,pt);w=-qs(b,o,-be,-a);un(b,pt,cap,p)
  if w>v:v=w
  if v>a:a=v
  if a>=be:break
 return v
def sr(b,s,d,a,be,nc):
 if nc>=40:return 0
 if d==0:return qs(b,s,a,be)
 ND[0]+=1
 if ND[0]>28000:raise TO
 k=bytes(b)+bytes((s,));h=TT.get(k)
 if h and h[0]>=d:
  g=h[3]
  if g==0 or(g==1 and h[1]>=be)or(g==2 and h[1]<=a):return h[1]
 ms=gen(b,s)
 if not ms:return-90000-d
 o=1-s;a0=a;kk=KL.get(d)
 if kk:
  for x in ms:
   if x==kk:ms.remove(x);ms.insert(0,x);break
 if h and h[2]:
  for x in ms:
   if x==h[2]:ms.remove(x);ms.insert(0,x);break
 v=-999999;bm=None
 for pt in ms:
  cap,p=do(b,pt);w=-sr(b,o,d-1,-be,-a,0 if cap else nc+1);un(b,pt,cap,p)
  if w>v:v=w;bm=pt
  if v>a:a=v
  if a>=be:
   if not cap:KL[d]=pt
   break
 TT[k]=(d,v,bm,1 if v>=be else 2 if v<=a0 else 0)
 return v
def nm(pt):
 return "".join(F[C[x]]+str(R[x]+1)for x in pt)
def best(b,s,nc,legal):
 ms=gen(b,s)
 mp={nm(pt):pt for pt in ms}
 cand=[mp[m]for m in legal if m in mp]or ms
 if len(cand)==1:return nm(cand[0])
 o=1-s;bm=cand[0];ND[0]=0
 for D in range(4,13):
  bv=-999999;bh=-1;cm=None;sc=[]
  try:
   for pt in cand:
    cap,p=do(b,pt);w=-sr(b,o,D-1,-999999,999999,0 if cap else nc+1)
    hh=zlib.crc32((SD+bytes(b).hex()).encode());un(b,pt,cap,p)
    sc.append((w,pt))
    if w>bv or(w==bv and hh>bh):bv=w;bh=hh;cm=pt
  except TO:break
  bm=cm;cand=[pt for w,pt in sorted(sc,key=lambda x:-x[0])]
 return nm(bm)
def post(pth,body):
 r=u.Request(E+pth,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r)as x:return json.load(x)
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:
   f=g["position"].split()
   mv=best([MP[ch]for ch in f[0]],0 if f[1]=="b"else 1,int(f[2]),g["legal_moves"])
  except Exception:
   mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
