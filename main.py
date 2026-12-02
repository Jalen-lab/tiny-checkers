import os,zlib,json
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
D4=((1,1),(1,-1),(-1,1),(-1,-1))
def ix(r,f,dr,df,k):
 rr,ff=r+k*dr,f+k*df;return rr*4+(ff-(rr&1))//2 if 0<=rr<8 and 0<=ff<8 and ff%2==(rr&1) else -1
def MD(a,c):
 mr=(RK[a]+RK[c])//2;mf=(FL[a]+FL[c])//2;return mr*4+(mf-(mr&1))//2
RK=[i//4 for i in range(32)];FL=[(i%4)*2+(i//4&1) for i in range(32)]
SQ=[chr(97+f)+str(r+1) for r,f in zip(RK,FL)]
NB=[[ix(r,f,dr,df,1) for dr,df in D4] for r,f in zip(RK,FL)]
JB=[[NB[m][d] if m>=0 else -1 for d,m in enumerate(row)] for row in NB]
ADV=[0,3,6,10,15,21,28]
CTR=[0,1,2,3,3,2,1,0]
INF=10**7;MATE=100000;BUD=28000
TT={};KL={};ND=[0];QN=[0]
def nm(pt):
 return ''.join(SQ[x] for x in pt)
def DR(p,s):
 return range(4) if p%2==0 else (0,1) if s==0 else (2,3)
def jc(b,i,p,s,path,out):
 elo=3-2*s;n0=len(out)
 for d in DR(p,s):
  m=NB[i][d];l=JB[i][d]
  if l>=0 and b[l]==0 and elo<=b[m]<=elo+1:
   q=b[m];b[i]=0;b[m]=0;b[l]=p;path.append(l)
   if p%2 and RK[l] in (0,7): out.append(list(path))
   elif not jc(b,l,p,s,path,out): out.append(list(path))
   path.pop();b[i]=p;b[m]=q;b[l]=0
 return len(out)>n0
def gen(b,s):
 lo=1+2*s;out=[];qui=[]
 for i,p in enumerate(b):
  if lo<=p<=lo+1:
   jc(b,i,p,s,[i],out)
   for d in DR(p,s):
    j=NB[i][d]
    if j>=0 and b[j]==0: qui.append([i,j])
 return out or qui
def do(b,pt):
 p=b[pt[0]];cap=False;b[pt[0]]=0
 for a,c in zip(pt,pt[1:]):
  if abs(a-c)>5: b[MD(a,c)]=0;cap=True
 e=pt[-1]
 if p%2 and RK[e] in (0,7): p+=1
 b[e]=p
 return cap,p
def ev(b,s):
 sc=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   v=100+ADV[RK[i] if p==1 else 7-RK[i]]+CTR[FL[i]] if p%2 else 165+2*(CTR[FL[i]]+CTR[RK[i]])
   sc+=v if p<3 else -v
 if n<13: sc=sc*(26-n)//14
 return sc if s==0 else -sc
def qs(b,s,nc,a,be,ply):
 QN[0]+=1
 if QN[0]>10000: raise TimeoutError
 if nc>=40: return 0
 ms=gen(b,s)
 if not ms: return -MATE+ply
 if abs(ms[0][1]-ms[0][0])<6: return ev(b,s)
 bv=-INF
 for pt in ms:
  c=b[:];do(c,pt);v=-qs(c,1-s,0,-be,-a,ply+1)
  bv=max(bv,v);a=max(a,v)
  if a>=be: break
 return bv
def order(b,ms,tm,kl):
 def sc(pt):
  v=0;t=tuple(pt)
  v+=10**6 if t==tm else 900000 if t==kl else 0
  v+=20*sum(3-2*(b[MD(a,c)]&1) for a,c in zip(pt,pt[1:]) if abs(a-c)>5)
  return v
 return sorted(ms,key=sc,reverse=True)
def ng(b,s,nc,d,a,be,ply):
 if nc>=40: return 0
 if d<=0: return qs(b,s,nc,a,be,ply)
 ND[0]+=1
 if ND[0]>BUD: raise TimeoutError
 key=bytes(b+[s]);e=TT.get(key);tm=e[3] if e else None
 if e and e[0]>=d:
  v=e[1]
  if e[2]==0 or (e[2]==1 and v>=be) or (e[2]==2 and v<=a): return v
 ms=gen(b,s)
 if not ms: return -MATE+ply
 a0=a;bv=-INF;bm=None
 for pt in order(b,ms,tm,KL.get(ply)):
  c=b[:];cap,_=do(c,pt)
  v=-ng(c,1-s,0 if cap else nc+1,d-1,-be,-a,ply+1)
  if v>bv: bv=v;bm=pt
  if v>a: a=v
  if a>=be:
   if not cap: KL[ply]=tuple(pt)
   break
 TT[key]=(d,bv,2 if bv<=a0 else 1 if bv>=be else 0,tuple(bm))
 return bv
def best(b,s,nc,legal):
 ms=gen(b,s)
 if not ms: return legal[0]
 cand=[(n,pt) for pt in ms if (n:=nm(pt)) in legal]
 if not cand: return legal[0]
 if len(cand)==1: return cand[0][0]
 ND[0]=0;QN[0]=0
 if len(TT)>150000: TT.clear()
 sb=os.getenv('MAKEFUN_TRIAL_SEED','').encode()+bytes(b)
 bm=cand[0][0];bp=None
 for d in range(4,13):
  try:
   a=-INF;res=[]
   for pt in order(b,[p for _,p in cand],bp,None):
    c=b[:];cap,_=do(c,pt)
    v=-ng(c,1-s,0 if cap else nc+1,d-1,-INF,-a,1)
    res.append((v,pt))
    if v>a: a=v
  except TimeoutError: break
  mx=max(r[0] for r in res)
  pt=min([p for v,p in res if v==mx],key=lambda t:zlib.crc32(sb+nm(t).encode()))
  bm=nm(pt);bp=tuple(pt)
 return bm
from urllib.request import Request,urlopen
def post(p,d):
 return json.loads(urlopen(Request(U+p,json.dumps(d).encode(),{'Content-Type':'application/json'})).read())
U=os.getenv('MAKEFUN_ENV_URL')
g={}
while g.get('status')!='done':
 g=post('/game',{})
 while g.get('status')=='your_move':
  f=g['position'].split();bb=[MP[c] for c in f[0]]
  try: mv=best(bb,0 if f[1]=='b' else 1,int(f[2]),g['legal_moves'])
  except: mv=g['legal_moves'][0]
  g=post('/move',{'game':g['game'],'move':mv})