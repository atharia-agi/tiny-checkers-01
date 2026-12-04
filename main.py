# rewrite-3+FIX-2, Elo 1198 vs 1182.5, live 313.6s, spare 1621.5, verified 2026-12-04
import json,os,sys,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(0)
H={"content-type":"application/json"}
def p(u,b):
 r=U.Request(E+u,data=json.dumps(b).encode(),headers=H)
 return json.load(U.urlopen(r))
N="abcdefgh"
def nm(s):
 r=s>>2;return N[s%4*2+r%2]+str(r+1)
R=[1,1,-1,-1];F=[-1,1,-1,1];S=[-1]*128;J=[-1]*128
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d in range(4):
  a=r+R[d];b=f+F[d]
  if 0<=a<8 and 0<=b<8:S[s*4+d]=a*4+(b>>1)
  a+=R[d];b+=F[d]
  if 0<=a<8 and 0<=b<8:J[s*4+d]=a*4+(b>>1)
VM=[0]*32;VK=[0]*32
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 VM[s]=100+5*r+8*(r<1)+10*(r>5)
 VK[s]=175+3*(7-abs(f-3.5)-abs(r-3.5))
def parse(pos):
 c=pos[:32];s=pos[33]>"c";q=int(pos[35:]or 0)
 g=lambda t:int(''.join('1' if ch==t else '0' for ch in c[::-1]),2)
 return g('b'),g('B'),g('w'),g('W'),s,q
def dr(k,s):return(0,3)if k else((0,1)if s==0 else(2,3))
def jr(sq,ik,us,them,s,path,capt,out):
 y=0;d0,d1=dr(ik,s)
 for d in range(d0,d1+1):
  l=J[sq*4+d]
  if l<0 or us>>l&1 or them>>l&1:continue
  m=S[sq*4+d]
  if not them>>m&1:continue
  y=1
  if not ik and(s==0 and l>=28 or s==1 and l<4):out.append((path+(l,),capt+(m,),1))
  else:jr(l,ik,us,them&~(1<<m),s,path+(l,),capt+(m,),out)
 if not y and capt:out.append((path,capt,0))
 return y
def gen(BM,BK,WM,WK,s):
 us=BM|BK if s==0 else WM|WK;them=WM|WK if s==0 else BM|BK
 cap=[];qui=[];x=us
 while x:
  l=x&-x;x^=l;sq=l.bit_length()-1
  ik=(BK,WK)[s]>>sq&1
  if not jr(sq,ik,us&~(1<<sq),them,s,(sq,),(),cap):
   d0,d1=dr(ik,s)
   for d in range(d0,d1+1):
    t=S[sq*4+d]
    if t>=0 and not(us>>t&1 or them>>t&1):qui.append(((sq,t),(),1 if not ik and(s==0 and t>=28 or s==1 and t<4)else 0))
 return cap or qui
def mk(bd,s,m):
 p,c,cr=m;i=s*2;j=2-i
 k=bd[i+1]>>p[0]&1
 bd[i]&=~(1<<p[0]);bd[i+1]&=~(1<<p[0])
 if cr or k:bd[i+1]|=1<<p[-1]
 else:bd[i]|=1<<p[-1]
 z=0
 for q in c:
  if bd[j]>>q&1:z|=1<<q
  bd[j]&=~(1<<q);bd[j+1]&=~(1<<q)
 return z
def um(bd,s,m,z):
 p,c,cr=m;i=s*2;j=2-i
 k=bd[i+1]>>p[-1]&1 and not cr
 bd[i]&=~(1<<p[-1]);bd[i+1]&=~(1<<p[-1])
 if k:bd[i+1]|=1<<p[0]
 else:bd[i]|=1<<p[0]
 for q in c:bd[j+1-(z>>q&1)]|=1<<q
def ev(BM,BK,WM,WK,s,n):
 z=0
 for X,T,o,g in((BM,VM,0,1),(BK,VK,0,1),(WM,VM,28,-1),(WK,VK,0,-1)):
  while X:
   l=X&-X;X^=l;q=l.bit_length()-1;z+=g*T[q^o]
 return(z if s==0 else-z)+n*2
M=10**9;TT={};BD=[0]
class X(Exception):pass
def nmx(bd,s,d,a,b,q):
 BD[0]-=1
 if BD[0]<0:raise X
 if q>=40:return 0
 k=(*bd,s,q);e=TT.get(k)
 if e and e[0]>=d and(e[2]==0 or e[2]==1 and e[1]>=b or e[2]==2 and e[1]<=a):return e[1]
 mv=gen(*bd,s)
 if not mv:return-M
 cap=[m for m in mv if m[1]]
 if d<=0:
  if not cap:return ev(*bd,s,len(mv))
  mv=cap
 mv.sort(key=lambda m:(len(m[1]),m[2]),reverse=1)
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 best=-M;bm=mv[0];a0=a
 for m in mv:
  z=mk(bd,s,m)
  v=-nmx(bd,s^1,d-1,-b,-a,0 if m[1]else q+1)
  um(bd,s,m,z)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=b:break
 TT[k]=(d,best,2 if best<=a0 else 1 if best>=b else 0,bm)
 return best
def text(m):return"".join(nm(s)for s in m[0])
NODES=8000
def choose(pos,el):
 bd=list(parse(pos));mv=gen(*bd[:5])
 if not mv:return el[0]
 if len(mv)==1:return text(mv[0])
 BM,BK,WM,WK,s,q=bd;bd=bd[:4]
 TT.clear();best=text(mv[0])
 mv.sort(key=lambda m:(len(m[1]),m[2]),reverse=1)
 cur=mv[0]
 for d in range(1,13):
  BD[0]=NODES;a=-M;ok=1
  mv.sort(key=lambda m:(m==cur,len(m[1]),m[2]),reverse=1)
  try:
   for m in mv:
    z=mk(bd,s,m)
    v=-nmx(bd,s^1,d-1,-M,-a,0 if m[1]else q+1)
    um(bd,s,m,z)
    if v>a:a=v;cur=m
  except X:ok=0;break
  if ok:best=text(cur)
  if not ok:break
 if best not in el:best=el[0]
 return best
while 1:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=p("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print("game %d: %s by %s"%(g["game"],g["outcome"],g["reason"]),file=sys.stderr)
print("done: %s won, %s drawn, %s lost"%(g.get("wins"),g.get("draws"),g.get("losses")),file=sys.stderr)
